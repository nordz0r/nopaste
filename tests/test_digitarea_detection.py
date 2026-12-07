import html
import re
import json

import highlighting as highlighting_module


def scene_text() -> str:
    return '{\n  "type": "SceneRoot",\n  "components": [],\n  "children": [{"type": "Camera", "components": [], "children": []}]\n}'


def test_detects_digitarea_scene_without_validating_nested_schema():
    content = '{"type":"SceneRoot","components":[null],"children":[{"type":"Camera","components":"unchecked"}]}'

    paste = highlighting_module.build_highlighted_paste(content)

    assert paste.is_digitarea is True
    assert paste.is_markdown is False
    assert paste.language == "JSON"
    assert highlighting_module.is_digitarea_scene(content) is True


def test_scene_signature_requires_top_level_root_arrays_and_direct_camera():
    base = {"type": "SceneRoot", "components": [], "children": []}
    variants = [
        {**base, "type": "Entity"},
        {**base, "components": {}},
        {**base, "children": {}},
        {**base, "children": [{"type": "Entity", "children": [{"type": "Camera"}]}]},
        {"type": "SceneRoot", "children": [{"type": "Camera"}]},
        {"type": "SceneRoot", "components": "ignore", "children": [{"type": "Camera"}]},
    ]

    for value in variants:
        content = json.dumps(value)
        assert highlighting_module.is_digitarea_scene(content) is False
        assert (
            highlighting_module.build_highlighted_paste(content).is_digitarea is False
        )


def test_invalid_json_and_nonstandard_constants_are_not_scenes():
    for content in (
        '{"type":"SceneRoot","components":[],"children":[{"type":"Camera"}],}',
        '{"type":"SceneRoot","components":[NaN],"children":[{"type":"Camera"}]}',
        '{"type":"SceneRoot","components":[],"children":[{"type":"Camera","x":Infinity}]}',
    ):
        paste = highlighting_module.build_highlighted_paste(content)
        assert highlighting_module.is_digitarea_scene(content) is False
        assert paste.is_digitarea is False
        assert paste.is_markdown is False


def test_scene_detection_preserves_original_source_text():
    content = "  " + scene_text() + "  \r\n"

    paste = highlighting_module.build_highlighted_paste(content)

    assert paste.is_digitarea is True
    rendered = "\n".join(
        html.unescape(re.sub(r"<[^>]*>", "", line["html"])) for line in paste.lines
    )
    assert rendered == content.replace("\r\n", "\n")


def test_similar_regular_json_keeps_existing_non_markdown_behavior():
    content = '{"type":"SceneRoot","components":[],"children":[{"type":"Entity"}]}'

    paste = highlighting_module.build_highlighted_paste(content)

    assert paste.is_digitarea is False
    assert paste.is_markdown is False
    assert paste.language == "JSON"
