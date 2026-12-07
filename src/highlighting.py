import json
import re
from dataclasses import dataclass
from html import escape
from urllib.parse import urlsplit

from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexer import Lexer
from pygments.lexers import JsonLexer, MarkdownLexer, TextLexer, YamlLexer, guess_lexer
from pygments.util import ClassNotFound

HIGHLIGHT_STYLE = "nord-darker"
PLAIN_TEXT_LANGUAGE = "Plain text"
YAML_LANGUAGES = frozenset({"yaml", "yml"})

HTML_FORMATTER = HtmlFormatter(nowrap=True, style=HIGHLIGHT_STYLE)

# YAML document start / end markers (allow trailing spaces from pasted configs).
YAML_DOC_START = re.compile(r"^---\s*$")
YAML_DOC_MARKER = re.compile(r"^(---|\.\.\.)\s*$")
# Mapping key: name: / dotted.names: / "quoted":
YAML_KEY_LINE = re.compile(
    r'^\s*(?:[A-Za-z_][\w./-]*|"(?:\\.|[^"\\])+"|\'(?:\\.|[^\'\\])+\')\s*:'
    r"(?:\s*$|\s+[|>][+-]?\d*\s*$|\s+.+)"
)
YAML_BLOCK_SCALAR = re.compile(
    r'^\s*(?:[A-Za-z_][\w./-]*|"(?:\\.|[^"\\])+"|\'(?:\\.|[^\'\\])+\')\s*:\s*[|>][+-]?\d*\s*$'
)
YAML_LIST_ITEM = re.compile(r"^\s*-\s+\S")


@dataclass(frozen=True)
class HighlightedPaste:
    """Paste content rendered into syntax-highlighted, line-addressable HTML."""

    language: str
    lines: list[dict[str, int | str]]
    is_markdown: bool = False
    is_digitarea: bool = False


def normalize_newlines(content: str) -> str:
    return content.replace("\r\n", "\n").replace("\r", "\n")


def _safe_markdown_href(href: str) -> str | None:
    """Return a link target that is safe to expose in generated HTML."""
    candidate = href.strip()
    if not candidate:
        return None
    try:
        parsed = urlsplit(candidate)
    except ValueError:
        return None

    scheme = parsed.scheme.lower()
    if scheme and scheme not in {"http", "https", "mailto"}:
        return None
    if not scheme and not candidate.startswith(("/", "#", "?")):
        return None
    return candidate


def _render_markdown_inline(text: str) -> str:
    """Render a small, safe Markdown inline subset for non-JavaScript consumers."""

    rendered: list[str] = []
    cursor = 0
    for match in MARKDOWN_INLINE_TOKEN.finditer(text):
        rendered.append(escape(text[cursor : match.start()]))
        token = match.group(0)

        link_match = re.fullmatch(r"(!?)\[([^\]]+)\]\(([^\n]+?)\)", token)
        if link_match:
            label = _render_markdown_inline(link_match.group(2))
            href = _safe_markdown_href(link_match.group(3))
            if link_match.group(1) == "!":
                rendered.append(escape(link_match.group(2)))
            elif href is None:
                rendered.append(label)
            else:
                rendered.append(f'<a href="{escape(href, quote=True)}">{label}</a>')
        elif token.startswith("<") and token.endswith(">"):
            inner = token[1:-1]
            href = _safe_markdown_href(inner if ":" in inner else f"mailto:{inner}")
            if href:
                rendered.append(
                    f'<a href="{escape(href, quote=True)}">{escape(inner)}</a>'
                )
            else:
                rendered.append(escape(token))
        elif token.startswith("`"):
            rendered.append(f"<code>{escape(token.strip('`'))}</code>")
        elif token.startswith(("**", "__")):
            rendered.append(f"<strong>{_render_markdown_inline(token[2:-2])}</strong>")
        elif token.startswith("~~"):
            rendered.append(f"<del>{_render_markdown_inline(token[2:-2])}</del>")
        else:
            rendered.append(f"<em>{_render_markdown_inline(token[1:-1])}</em>")
        cursor = match.end()

    rendered.append(escape(text[cursor:]))
    return "".join(rendered)


def extract_markdown_title(content: str) -> str:
    """Return the first Markdown heading as plain text, if one exists."""
    for line in normalize_newlines(content).split("\n"):
        match = MARKDOWN_HEADING.match(line)
        if not match:
            continue
        title = match.group(2)
        title = re.sub(r"!?\[([^\]]+)\]\([^\n]+?\)", r"\1", title)
        title = re.sub(r"[`*_~]", "", title)
        return " ".join(title.split())
    return ""


def markdown_to_plain_text(content: str) -> str:
    """Remove common Markdown syntax while keeping readable preview text."""
    text = normalize_newlines(content)
    text = re.sub(r"!?\[([^\]]+)\]\([^\n]+?\)", r"\1", text)
    text = re.sub(r"^\s{0,3}#{1,6}\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s{0,3}(?:[-*+]|\d+[.)])\s+", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s{0,3}>\s?", "", text, flags=re.MULTILINE)
    text = re.sub(r"^\s{0,3}(?:`{3,}|~{3,}).*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"[`*_~]", "", text)
    return " ".join(text.split())


def _render_table_row(cells: list[str], tag: str, column_count: int) -> str:
    """Render a table row, padding short rows and truncating long rows."""
    cells = (cells + [""] * column_count)[:column_count]
    rendered = "".join(
        f"<{tag}>{_render_markdown_inline(c.strip())}</{tag}>" for c in cells
    )
    return f"<tr>{rendered}</tr>"


def _split_table_row(line: str) -> list[str]:
    """Split a GFM table row, honoring backslash-escaped pipes."""
    cells: list[str] = []
    current: list[str] = []
    for character in line.strip():
        if character == "|":
            # GFM removes the escaping backslash even inside code spans.
            if current and current[-1] == "\\":
                current[-1] = "|"
                continue
            cells.append("".join(current))
            current = []
        else:
            current.append(character)
    cells.append("".join(current))
    if len(cells) > 1 and not cells[0]:
        cells.pop(0)
    if len(cells) > 1 and not cells[-1]:
        cells.pop()
    return cells


def _is_table_header(line: str, separator: str) -> bool:
    return bool(
        "|" in line
        and MARKDOWN_TABLE_SEP.match(separator)
        and len(_split_table_row(line)) == len(_split_table_row(separator))
    )


def render_markdown_for_instant_view(
    content: str, *, omit_first_heading: bool = False
) -> str:
    """Render paste Markdown to safe semantic HTML for Telegram's IV parser.

    Implements the GFM block elements needed for Telegram Instant View:
    fenced code, ATX headings, setext headings, thematic breaks, blockquotes,
    ordered/unordered lists with task-list checkboxes, GFM tables, and
    paragraphs. Raw HTML is never passed through. All source text is escaped.
    """
    lines = normalize_newlines(content).split("\n")
    blocks: list[str] = []
    index = 0
    first_heading_seen = False

    while index < len(lines):
        line = lines[index]

        # Blank lines are block separators — skip them.
        if not line.strip():
            index += 1
            continue

        # Setext heading: plain text line followed by === (h1) or --- (h2).
        # Must be checked before HR since "---" is also a valid thematic break.
        if (
            index + 1 < len(lines)
            and MARKDOWN_SETEXT_HEADING.match(lines[index + 1])
            and not MARKDOWN_FENCE.match(line)
            and not MARKDOWN_HEADING.match(line)
            and not MARKDOWN_BLOCKQUOTE.match(line)
            and not MARKDOWN_LIST.match(line)
            and not MARKDOWN_HR.match(line)
            and line.strip()
        ):
            level = 1 if lines[index + 1].lstrip().startswith("=") else 2
            heading_text = line.strip()
            if omit_first_heading and not first_heading_seen:
                first_heading_seen = True
            else:
                first_heading_seen = True
                blocks.append(
                    f"<h{level}>{_render_markdown_inline(heading_text)}</h{level}>"
                )
            index += 2
            continue

        # Thematic break: ***, ---, ___ (3+ chars, nothing else on line).
        if MARKDOWN_HR.match(line) and not MARKDOWN_HEADING.match(line):
            blocks.append("<hr>")
            index += 1
            continue

        # Fenced code block.
        fence_match = MARKDOWN_FENCE.match(line)
        if fence_match:
            fence = fence_match.group(1)
            language = fence_match.group(2).strip()
            index += 1
            code_lines: list[str] = []
            while index < len(lines) and not re.match(
                rf"^\s{{0,3}}{re.escape(fence[0])}{{{len(fence)},}}\s*$", lines[index]
            ):
                code_lines.append(lines[index])
                index += 1
            if index < len(lines):
                index += 1
            language_attr = (
                f' data-language="{escape(language, quote=True)}"' if language else ""
            )
            blocks.append(
                f"<pre{language_attr}><code>{escape(chr(10).join(code_lines))}</code></pre>"
            )
            continue

        # ATX heading: # H1 … ###### H6
        heading_match = MARKDOWN_HEADING.match(line)
        if heading_match:
            if omit_first_heading and not first_heading_seen:
                first_heading_seen = True
                index += 1
                continue
            first_heading_seen = True
            level = len(heading_match.group(1))
            blocks.append(
                f"<h{level}>{_render_markdown_inline(heading_match.group(2))}</h{level}>"
            )
            index += 1
            continue

        # Blockquote.
        if MARKDOWN_BLOCKQUOTE.match(line):
            quote_lines: list[str] = []
            while index < len(lines):
                quote_match = MARKDOWN_BLOCKQUOTE.match(lines[index])
                if not quote_match:
                    break
                quote_lines.append(quote_match.group(1))
                index += 1
            inner = " ".join(q for q in quote_lines if q.strip())
            blocks.append(f"<blockquote>{_render_markdown_inline(inner)}</blockquote>")
            continue

        # GFM table: header row | sep row | body rows.
        if index + 1 < len(lines) and _is_table_header(line, lines[index + 1]):
            header_cells = _split_table_row(line)
            index += 2  # skip header + separator
            body_rows: list[str] = []
            while index < len(lines) and lines[index].strip():
                body_cells = _split_table_row(lines[index])
                if (
                    "|" not in lines[index]
                    or MARKDOWN_HEADING.match(lines[index])
                    or MARKDOWN_FENCE.match(lines[index])
                    or MARKDOWN_LIST.match(lines[index])
                    or MARKDOWN_BLOCKQUOTE.match(lines[index])
                ):
                    break
                body_rows.append(_render_table_row(body_cells, "td", len(header_cells)))
                index += 1
            thead = f"<thead>{_render_table_row(header_cells, 'th', len(header_cells))}</thead>"
            tbody = f"<tbody>{''.join(body_rows)}</tbody>" if body_rows else ""
            blocks.append(f"<table>{thead}{tbody}</table>")
            continue

        # List (ordered or unordered, with GFM task-list checkboxes).
        list_match = MARKDOWN_LIST.match(line)
        if list_match:
            ordered = list_match.group(1)[0].isdigit()
            tag = "ol" if ordered else "ul"
            items: list[str] = []
            while index < len(lines):
                task_match = MARKDOWN_TASK_ITEM.match(lines[index])
                item_match = MARKDOWN_LIST.match(lines[index])
                if not item_match or item_match.group(1)[0].isdigit() != ordered:
                    break
                if task_match:
                    checked = task_match.group(1).lower() == "x"
                    check_attr = ' checked=""' if checked else ""
                    items.append(
                        f'<li><input type="checkbox" disabled{check_attr}> '
                        f"{_render_markdown_inline(task_match.group(2))}</li>"
                    )
                else:
                    items.append(
                        f"<li>{_render_markdown_inline(item_match.group(2))}</li>"
                    )
                index += 1
            blocks.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue

        # Paragraph — consume lines until a blank or block-level element.
        paragraph_lines = [line.strip()]
        index += 1
        while index < len(lines) and lines[index].strip():
            next_line = lines[index]
            # Stop if next line starts a new block.
            if (
                MARKDOWN_FENCE.match(next_line)
                or MARKDOWN_HEADING.match(next_line)
                or MARKDOWN_BLOCKQUOTE.match(next_line)
                or MARKDOWN_LIST.match(next_line)
                or MARKDOWN_HR.match(next_line)
                or (
                    index + 1 < len(lines)
                    and _is_table_header(next_line, lines[index + 1])
                )
            ):
                break
            # Setext heading: underline of = or - on the *next* line promotes current
            # paragraph to a heading.
            if MARKDOWN_SETEXT_HEADING.match(next_line):
                level = 1 if next_line.lstrip().startswith("=") else 2
                heading_text = " ".join(paragraph_lines)
                if omit_first_heading and not first_heading_seen:
                    first_heading_seen = True
                else:
                    first_heading_seen = True
                    blocks.append(
                        f"<h{level}>{_render_markdown_inline(heading_text)}</h{level}>"
                    )
                paragraph_lines = []
                index += 1
                break
            paragraph_lines.append(next_line.strip())
            index += 1
        if paragraph_lines:
            blocks.append(
                f"<p>{_render_markdown_inline(' '.join(paragraph_lines))}</p>"
            )

    return "\n".join(blocks)


CODE_LINE_PATTERNS = (
    re.compile(r"^\s*[\w.-]+\s*\([^)]*\)\s*\{"),
    re.compile(r"^\s*(?:def|class|function)\s+[\w$.-]+\b", re.IGNORECASE),
    re.compile(r"^\s*(?:return|case|esac|local|unset|export)\b", re.IGNORECASE),
    re.compile(
        r"^\s*(?:systemctl|docker|chmod|chown|sudo|npm|git|pip|curl|wget|apt|yum)\s+",
        re.IGNORECASE,
    ),
    re.compile(
        r"^\s*(?:select|create\s+table|insert\s+into|update|alter\s+table|drop\s+table)\b",
        re.IGNORECASE,
    ),
)


MARKDOWN_HEADER = re.compile(r"^\s{0,3}#{1,6}\s+\S")
MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\([^\)]+\)")
MARKDOWN_LIST_ITEM = re.compile(r"^\s{0,3}(?:[-*+]|\d+[.)])\s+\S")
UNIFIED_DIFF_FILE_HEADER = re.compile(r"^---\s+\S")

MARKDOWN_FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})\s*([^ ]*)\s*$")
MARKDOWN_HEADING = re.compile(r"^\s{0,3}(#{1,6})\s+(.+?)\s*#*\s*$")
MARKDOWN_SETEXT_HEADING = re.compile(r"^\s{0,3}(=+|-+)\s*$")
MARKDOWN_LIST = re.compile(r"^\s{0,3}([-*+]|\d+[.)])\s+(.+?)\s*$")
MARKDOWN_TASK_ITEM = re.compile(r"^\s{0,3}(?:[-*+]|\d+[.)])\s+\[([ xX])\]\s+(.+?)\s*$")
MARKDOWN_BLOCKQUOTE = re.compile(r"^\s{0,3}>\s?(.*)$")
MARKDOWN_TABLE_SEP = re.compile(r"^\s*\|?(?:\s*:?-+:?\s*\|)+\s*:?-+:?\s*\|?\s*$")
MARKDOWN_HR = re.compile(r"^\s{0,3}(\*{3,}|-{3,}|_{3,})\s*$")
MARKDOWN_AUTOLINK = re.compile(
    r"<([a-zA-Z][a-zA-Z0-9+.\-]{1,31}:[^<>\s]+|[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,})>"
)
MARKDOWN_INLINE_TOKEN = re.compile(
    r"(!?\[[^\]]+\]\([^\n]+?\)|`+[^`\n]+?`+|\*\*[^*\n]+?\*\*|__[^_\n]+?__|"
    r"~~[^~\n]+?~~|\*[^*\n]+?\*|_[^_\n]+?_|" + MARKDOWN_AUTOLINK.pattern + r")"
)


def _is_digitarea_scene_value(value: object) -> bool:
    """Return whether a parsed JSON value has DigitArea's minimal scene shape."""
    return (
        isinstance(value, dict)
        and value.get("type") == "SceneRoot"
        and isinstance(value.get("components"), list)
        and isinstance(value.get("children"), list)
        and any(
            isinstance(child, dict) and child.get("type") == "Camera"
            for child in value["children"]
        )
    )


def is_digitarea_scene(content: str) -> bool:
    """Return whether strict JSON text has DigitArea's minimal scene shape."""
    trimmed = content.strip()
    parsed = _load_strict_json(trimmed) if _is_json_envelope(trimmed) else _INVALID_JSON
    return _is_digitarea_scene_value(parsed)


def _reject_json_constant(value: str) -> None:
    raise ValueError(f"Invalid JSON constant: {value}")


_INVALID_JSON = object()


def _load_strict_json(content: str) -> object:
    try:
        return json.loads(content, parse_constant=_reject_json_constant)
    except (json.JSONDecodeError, TypeError, ValueError):
        return _INVALID_JSON


_UNPARSED_JSON = object()


def _non_empty_lines(content: str) -> list[str]:
    return [line for line in content.splitlines() if line.strip()]


def _is_json_envelope(trimmed: str) -> bool:
    return (trimmed.startswith("{") and trimmed.endswith("}")) or (
        trimmed.startswith("[") and trimmed.endswith("]")
    )


def _is_unified_diff_header(first_line: str) -> bool:
    return bool(
        UNIFIED_DIFF_FILE_HEADER.match(first_line) or first_line.startswith("+++ ")
    )


def _count_yaml_signals(sample: list[str]) -> tuple[int, int, int, bool]:
    key_lines = 0
    list_items = 0
    block_scalars = 0
    has_doc_start = bool(YAML_DOC_START.match(sample[0]))

    for line in sample:
        if line.lstrip().startswith("#"):
            continue
        if YAML_BLOCK_SCALAR.match(line):
            block_scalars += 1
        if YAML_KEY_LINE.match(line):
            key_lines += 1
        if YAML_LIST_ITEM.match(line):
            list_items += 1

    return key_lines, list_items, block_scalars, has_doc_start


def _matches_yaml_signal_threshold(
    key_lines: int, list_items: int, block_scalars: int, has_doc_start: bool
) -> bool:
    return (
        (has_doc_start and key_lines >= 2)
        or (block_scalars >= 1 and key_lines >= 2)
        or (key_lines >= 3 and list_items >= 1)
        or key_lines >= 4
    )


def looks_like_yaml(content: str) -> bool:
    """Heuristic YAML detection for configs that Pygments often mislabels (Diff/Text)."""
    trimmed = content.strip()
    if not trimmed or _is_json_envelope(trimmed):
        return False

    # Unified diffs start with "--- a/..." / "+++ b/...", not a bare document marker.
    if _is_unified_diff_header(trimmed.splitlines()[0]):
        return False

    sample = _non_empty_lines(trimmed)[:100]
    if not sample:
        return False

    return _matches_yaml_signal_threshold(*_count_yaml_signals(sample))


def _markdown_body_signals(body_lines: list[str]) -> bool:
    has_headers = any(MARKDOWN_HEADER.match(line) for line in body_lines)
    has_fences = any(line.lstrip().startswith("```") for line in body_lines)
    has_links = any(MARKDOWN_LINK.search(line) for line in body_lines)
    return has_headers or has_fences or has_links


def has_markdown_after_yaml_front_matter(content: str) -> bool:
    """Detect Markdown documents that begin with YAML front matter."""
    lines = normalize_newlines(content).splitlines()
    if not lines or not YAML_DOC_START.match(lines[0]):
        return False

    close_idx = next(
        (
            index
            for index, line in enumerate(lines[1:], start=1)
            if YAML_DOC_MARKER.match(line)
        ),
        None,
    )
    if close_idx is None:
        return False

    body_lines = lines[close_idx + 1 :]
    if not "\n".join(body_lines).strip():
        return False

    return _markdown_body_signals(body_lines)


def _has_code_syntax(lines: list[str]) -> bool:
    return any(pattern.search(line) for line in lines for pattern in CODE_LINE_PATTERNS)


def _markdown_feature_flags(lines: list[str]) -> tuple[bool, bool, bool, bool, bool]:
    has_code_fences = any(line.lstrip().startswith("```") for line in lines)
    has_mermaid = any(line.strip().lower() == "mermaid" for line in lines)
    has_headers = any(MARKDOWN_HEADER.match(line) for line in lines)
    has_links = any(MARKDOWN_LINK.search(line) for line in lines)
    has_lists = sum(bool(MARKDOWN_LIST_ITEM.match(line)) for line in lines) >= 2
    return has_code_fences, has_mermaid, has_headers, has_links, has_lists


def _has_dominant_markdown_signals(content: str) -> bool:
    """Prefer Markdown when a YAML-like paste is actually a Markdown document.

    YAML configs share `# comments` and `- list` items with Markdown, but they
    almost never use ATX headings of level 2+, fenced code blocks, or
    `[text](url)` links. Those signals mean the YAML-looking `key: value`
    lines are examples embedded in a Markdown note.
    """
    lines = content.splitlines()
    has_code_fences, has_mermaid, has_headers, has_links, _has_lists = (
        _markdown_feature_flags(lines)
    )
    has_heading_level_2_plus = any(re.match(r"^#{2,6}\s+\S", line) for line in lines)
    return (
        has_code_fences
        or has_mermaid
        or has_heading_level_2_plus
        or (has_headers and has_links)
    )


def is_markdown_content(content: str, language: str) -> bool:
    lang_lower = (language or "").strip().lower()
    if "markdown" in lang_lower or lang_lower == "md":
        return True

    trimmed = content.strip()
    if not trimmed:
        return False

    # YAML configs often contain "# comments" and "- list" items that look like Markdown.
    # Treat YAML-like pastes as Markdown when they have front matter + a Markdown
    # body, or when Markdown structure clearly dominates embedded YAML snippets.
    if lang_lower in YAML_LANGUAGES or looks_like_yaml(trimmed):
        return has_markdown_after_yaml_front_matter(
            trimmed
        ) or _has_dominant_markdown_signals(trimmed)

    lines = trimmed.splitlines()
    has_code_fences, has_mermaid, has_headers, has_links, has_lists = (
        _markdown_feature_flags(lines)
    )

    if has_mermaid or has_code_fences:
        return True
    if _has_code_syntax(lines):
        return False
    if has_headers or has_links or (has_lists and "`" in trimmed):
        return True
    if lang_lower in (PLAIN_TEXT_LANGUAGE.lower(), "text only", "text"):
        return has_lists or "`" in trimmed
    return False


def guess_paste_lexer(content: str, *, parsed_json: object = _UNPARSED_JSON) -> Lexer:
    trimmed = content.strip()
    if not trimmed:
        return TextLexer()

    if _is_json_envelope(trimmed):
        value = (
            _load_strict_json(trimmed) if parsed_json is _UNPARSED_JSON else parsed_json
        )
        if value is not _INVALID_JSON:
            return JsonLexer()

    # Prefer YAML before Pygments: document markers like "---" are often labeled Diff.
    if looks_like_yaml(trimmed):
        return YamlLexer()

    try:
        return guess_lexer(content)
    except ClassNotFound:
        return TextLexer()


def get_lexer_display_name(lexer: Lexer) -> str:
    if isinstance(lexer, TextLexer) or getattr(lexer, "name", "") == "Text only":
        return PLAIN_TEXT_LANGUAGE
    return str(lexer.name)


def split_highlighted_lines(
    normalized_content: str, highlighted_html: str
) -> list[str] | None:
    if not normalized_content.endswith("\n") and highlighted_html.endswith("\n"):
        highlighted_html = highlighted_html[:-1]

    highlighted_lines = highlighted_html.split("\n")
    source_lines = normalized_content.split("\n")
    if len(highlighted_lines) != len(source_lines):
        return None

    return highlighted_lines


def build_plain_text_lines(normalized_content: str) -> list[str]:
    return [escape(line) for line in normalized_content.split("\n")]


def build_line_records(highlighted_lines: list[str]) -> list[dict[str, int | str]]:
    return [
        {
            "number": line_number,
            "anchor": f"L{line_number}",
            "html": line_html,
        }
        for line_number, line_html in enumerate(highlighted_lines, start=1)
    ]


def build_highlighted_paste(content: str) -> HighlightedPaste:
    normalized_content = normalize_newlines(content)
    trimmed = normalized_content.strip()
    parsed_json = _load_strict_json(trimmed) if _is_json_envelope(trimmed) else None
    is_digitarea = _is_digitarea_scene_value(parsed_json)
    lexer = guess_paste_lexer(normalized_content, parsed_json=parsed_json)
    language = get_lexer_display_name(lexer)
    is_md = is_markdown_content(normalized_content, language)
    if is_md:
        language = "Markdown"
        lexer = MarkdownLexer()

    highlighted_html = highlight(normalized_content, lexer, HTML_FORMATTER)
    highlighted_lines = split_highlighted_lines(normalized_content, highlighted_html)

    if highlighted_lines is None:
        highlighted_lines = build_plain_text_lines(normalized_content)
        if not is_md:
            language = PLAIN_TEXT_LANGUAGE

    return HighlightedPaste(
        language=language,
        lines=build_line_records(highlighted_lines),
        is_markdown=is_md,
        is_digitarea=is_digitarea,
    )
