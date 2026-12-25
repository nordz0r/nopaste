# Changelog

All notable changes to this project will be documented in this file.

<!-- version list -->

## v1.32.1 (2026-12-25)

### Bug Fixes

- **ui**: Keep editor submit button in viewport on short screens
  ([#29](https://github.com/nordz0r/nopaste/pull/29),
  [`4abfce3`](https://github.com/nordz0r/nopaste/commit/4abfce310ff268a1c8c1c344302ec8762237a626))


## v1.32.0 (2026-12-07)

### Features

- Render DigitArea scenes in paste previews
  ([`ea38102`](https://github.com/nordz0r/nopaste/commit/ea38102c62e3a81f430183c73c38a37f3d083b25))


## v1.31.3 (2026-10-17)

### Bug Fixes

- **ui**: Multi-select checkboxes and text search in table column filters
  ([`c98208d`](https://github.com/nordz0r/nopaste/commit/c98208df9a6c16c2eb05b40beba3fdec189c5533))


## v1.31.2 (2026-10-17)

### Bug Fixes

- **ui**: Excel-style per-column dropdown filters for tables
  ([`7cdb951`](https://github.com/nordz0r/nopaste/commit/7cdb95187fb85b241e3640d009f2eac76a5872bf))


## v1.31.1 (2026-10-17)

### Bug Fixes

- **ui**: Responsive markdown tables with horizontal scroll and search filter
  ([`dacfda0`](https://github.com/nordz0r/nopaste/commit/dacfda00f3fd09fcd14aba7761b181cded9285c3))


## v1.31.0 (2026-10-17)

### Features

- **agents**: Document formats and diagrams in llms.txt and WebMCP
  ([#28](https://github.com/nordz0r/nopaste/pull/28),
  [`05119df`](https://github.com/nordz0r/nopaste/commit/05119df11114b1dc891e0279445b19476ae5490a))


## v1.30.2 (2026-10-17)

### Bug Fixes

- **ui**: Add footer repo and release links, clean changelog modal and improve mobile auth badge
  ([#27](https://github.com/nordz0r/nopaste/pull/27),
  [`9901e6a`](https://github.com/nordz0r/nopaste/commit/9901e6abbc7b7c4ddf362a4d0a41bf2dd98563f7))

### Documentation

- README diagrams section (PR Lens, Mermaid) and animated architecture diagram
  ([`5456d9b`](https://github.com/nordz0r/nopaste/commit/5456d9bc7d7162d7567b2cdf35e54f853872372d))

- README.md на русском, README.en.md на английском, баннер
  ([#19](https://github.com/nordz0r/nopaste/pull/19),
  [`c80b823`](https://github.com/nordz0r/nopaste/commit/c80b8237ff9e8530535770cc2a709f14b210b665))

- README.md → RU, README.en.md → EN, баннер ([#19](https://github.com/nordz0r/nopaste/pull/19),
  [`c80b823`](https://github.com/nordz0r/nopaste/commit/c80b8237ff9e8530535770cc2a709f14b210b665))

- Полный русский README.md в паритете с README.en.md; pyproject readme → README.en.md
  ([#19](https://github.com/nordz0r/nopaste/pull/19),
  [`c80b823`](https://github.com/nordz0r/nopaste/commit/c80b8237ff9e8530535770cc2a709f14b210b665))


## v1.30.1 (2026-10-13)

### Bug Fixes

- **ci**: Correct major/minor image tags in release workflow
  ([#24](https://github.com/nordz0r/nopaste/pull/24),
  [`1e4346f`](https://github.com/nordz0r/nopaste/commit/1e4346f2ca1e993eefa6393cb7c51d0e1c80061c))


## v1.30.0 (2026-10-13)

### Features

- **markdown**: Theme-aware PR Lens-style mermaid diagrams
  ([#22](https://github.com/nordz0r/nopaste/pull/22),
  [`b9060fe`](https://github.com/nordz0r/nopaste/commit/b9060fec967b0ba867b40fdd5f0746f1e95930f5))


## v1.29.0 (2026-10-13)

### Documentation

- **prlens**: README RU/EN section and CHANGELOG; restore uv.lock
  ([#23](https://github.com/nordz0r/nopaste/pull/23),
  [`f58526b`](https://github.com/nordz0r/nopaste/commit/f58526b84cc5fed53839cd14a90eaa3fc030a655))

### Features

- **markdown**: Render PR Lens diagrams in markdown pastes
  ([#23](https://github.com/nordz0r/nopaste/pull/23),
  [`f58526b`](https://github.com/nordz0r/nopaste/commit/f58526b84cc5fed53839cd14a90eaa3fc030a655))

- **prlens**: Diagram palette from nopaste theme CSS variables
  ([#23](https://github.com/nordz0r/nopaste/pull/23),
  [`f58526b`](https://github.com/nordz0r/nopaste/commit/f58526b84cc5fed53839cd14a90eaa3fc030a655))

- **prlens**: Palette from nopaste theme CSS variables (stacked on #20)
  ([#23](https://github.com/nordz0r/nopaste/pull/23),
  [`f58526b`](https://github.com/nordz0r/nopaste/commit/f58526b84cc5fed53839cd14a90eaa3fc030a655))


## v1.28.0 (2026-10-13)

### Documentation

- **prlens**: README RU/EN section and CHANGELOG; restore uv.lock
  ([#20](https://github.com/nordz0r/nopaste/pull/20),
  [`4d3ab28`](https://github.com/nordz0r/nopaste/commit/4d3ab282009bf7c970a05d043a2d33088f788c99))

### Features

- **markdown**: PR Lens diagrams in markdown pastes
  ([#20](https://github.com/nordz0r/nopaste/pull/20),
  [`4d3ab28`](https://github.com/nordz0r/nopaste/commit/4d3ab282009bf7c970a05d043a2d33088f788c99))

- **markdown**: Render PR Lens diagrams in markdown pastes
  ([#20](https://github.com/nordz0r/nopaste/pull/20),
  [`4d3ab28`](https://github.com/nordz0r/nopaste/commit/4d3ab282009bf7c970a05d043a2d33088f788c99))


## v1.27.0 (2026-10-13)

### Bug Fixes

- **security**: Full Yandex.Metrika host list in CSP, no-store for HTML
  ([#21](https://github.com/nordz0r/nopaste/pull/21),
  [`96cb130`](https://github.com/nordz0r/nopaste/commit/96cb130927939e6094df68f5b8da0a254d9bc160))

### Features

- **security**: Nonce-based CSP and vendored @mcp-b/global 6.0.2
  ([#21](https://github.com/nordz0r/nopaste/pull/21),
  [`96cb130`](https://github.com/nordz0r/nopaste/commit/96cb130927939e6094df68f5b8da0a254d9bc160))

- **security**: Nonce-based CSP, vendor @mcp-b/global instead of unpkg @latest
  ([#21](https://github.com/nordz0r/nopaste/pull/21),
  [`96cb130`](https://github.com/nordz0r/nopaste/commit/96cb130927939e6094df68f5b8da0a254d9bc160))


## Unreleased

### Features

- **markdown**: PR Lens diagrams from ` ```prlens ` and graph ` ```json ` blocks, rendered client-side
  by the pinned `@coldtea/pr-lens-renderer` 0.3.2 bundle (built in the Dockerfile) and shown only
  through `<img src="blob:">`; lens tabs, theme follow, Download SVG, inline schema errors

### Security

- **csp**: Content-Security-Policy on HTML pages: per-request nonce for inline scripts, no
  `'unsafe-inline'`/`'unsafe-eval'` for scripts, `object-src 'none'`, `base-uri 'none'`,
  `img-src` allows `blob:`; Yandex.Metrika origins only when `YANDEX_METRIKA_ID` is set;
  IV editor keeps `frame-ancestors https://instantview.telegram.org`
- **csp**: Yandex.Metrika uses the full host list from Yandex's CSP docs (all `mc.yandex.*`
  mirrors, `mc.webvisor.*`, `yastatic.net`) in `script-src`/`img-src`/`connect-src`/`frame-src`,
  plus `wss://` hosts for Webvisor in `connect-src`; `blob:` in `frame-src` is for Metrika only.
  HTML responses send `Cache-Control: no-store` so a cached page never reuses a CSP nonce
- **webmcp**: `@mcp-b/global` 6.0.2 is vendored under `/static/js` instead of
  `unpkg.com/@mcp-b/global@latest`

## v1.26.1 (2026-09-22)

### Bug Fixes

- **telegram**: TG SSR og/twitter image on TELEGRAM_PUBLIC_BASE_URL
  ([#18](https://github.com/nordz0r/nopaste/pull/18),
  [`2b94889`](https://github.com/nordz0r/nopaste/commit/2b9488927ee19196b4381c300bf95e9444b0fb20))


## v1.26.0 (2026-09-22)

### Features

- **telegram**: TELEGRAM_PUBLIC_BASE_URL for Share/IV
  ([#17](https://github.com/nordz0r/nopaste/pull/17),
  [`342037a`](https://github.com/nordz0r/nopaste/commit/342037a2e557b1061172f7467a1f1f669dd2c67c))


## v1.25.0 (2026-09-22)

### Features

- **telegram**: Instant View via TELEGRAM_IV_RHASH share
  ([#16](https://github.com/nordz0r/nopaste/pull/16),
  [`ba3a785`](https://github.com/nordz0r/nopaste/commit/ba3a7855db57bf5993947ffab550d34e4bd3354a))


## v1.24.1 (2026-09-21)

### Bug Fixes

- Telegram share always uses canonical paste URL ([#15](https://github.com/nordz0r/nopaste/pull/15),
  [`31f2196`](https://github.com/nordz0r/nopaste/commit/31f2196896405e940460eeb5f2e517a9c4b58ba6))

### Chores

- Add patches for telegram share canonical URL fix
  ([#15](https://github.com/nordz0r/nopaste/pull/15),
  [`31f2196`](https://github.com/nordz0r/nopaste/commit/31f2196896405e940460eeb5f2e517a9c4b58ba6))

- Correct tests patch ending context blanks ([#15](https://github.com/nordz0r/nopaste/pull/15),
  [`31f2196`](https://github.com/nordz0r/nopaste/commit/31f2196896405e940460eeb5f2e517a9c4b58ba6))

- Fix malformed + prefix in tests patch ([#15](https://github.com/nordz0r/nopaste/pull/15),
  [`31f2196`](https://github.com/nordz0r/nopaste/commit/31f2196896405e940460eeb5f2e517a9c4b58ba6))

- Fix temporary apply workflow dispatch trigger
  ([`3ba6d37`](https://github.com/nordz0r/nopaste/commit/3ba6d37b1e710553a5f8ac19d0e3a52bb45a0f12))

- Fix tests patch context blank lines ([#15](https://github.com/nordz0r/nopaste/pull/15),
  [`31f2196`](https://github.com/nordz0r/nopaste/commit/31f2196896405e940460eeb5f2e517a9c4b58ba6))

- Re-trigger telegram-share apply after patch fix
  ([`7f5c578`](https://github.com/nordz0r/nopaste/commit/7f5c578f7aaff9e0d283158a0566d1afe14b2680))

- Re-trigger telegram-share apply workflow
  ([`1adb890`](https://github.com/nordz0r/nopaste/commit/1adb890d911b2348f1d8665cdbf4c19e987e81a6))

- Remove temporary telegram-share apply workflow
  ([`fe3bc83`](https://github.com/nordz0r/nopaste/commit/fe3bc831f8fc255f3f87dbe7e8c3ef1f10526dd4))

- Smoke test push_files (will delete) ([#15](https://github.com/nordz0r/nopaste/pull/15),
  [`31f2196`](https://github.com/nordz0r/nopaste/commit/31f2196896405e940460eeb5f2e517a9c4b58ba6))

- Temporary workflow to apply telegram share canonical fix
  ([#15](https://github.com/nordz0r/nopaste/pull/15),
  [`31f2196`](https://github.com/nordz0r/nopaste/commit/31f2196896405e940460eeb5f2e517a9c4b58ba6))

- Temporary workflow to apply telegram share canonical fix
  ([`5812fca`](https://github.com/nordz0r/nopaste/commit/5812fca1133fcc01ca2d829cccb030008e1ec71f))

- Trigger temporary telegram-share apply workflow
  ([`8f92819`](https://github.com/nordz0r/nopaste/commit/8f9281980bb2daf1f2c05f4fe467812fd5583de6))

- Trigger temporary telegram-share apply workflow (valid YAML)
  ([`a3b44c1`](https://github.com/nordz0r/nopaste/commit/a3b44c1c3106dfd11389411170677c7397651edc))

### Documentation

- Note Telegram share uses canonical paste URL for IV
  ([#15](https://github.com/nordz0r/nopaste/pull/15),
  [`31f2196`](https://github.com/nordz0r/nopaste/commit/31f2196896405e940460eeb5f2e517a9c4b58ba6))


## v1.24.0 (2026-09-21)

### Bug Fixes

- Fill main payload A ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Fill main payload B ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

### Chores

- Add temporary readable-main restore workflow ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Add temporary ruff formatting workflow ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Drop redundant llms_install hook (main payload already dynamic)
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Remove unused llms_install module ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Trigger readable-main restore workflow ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Trigger ruff formatting workflow ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

### Code Style

- Ruff format llms_txt and main ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Wrap long favorites CSS assertion
  ([`bcc6ae7`](https://github.com/nordz0r/nopaste/commit/bcc6ae7283f0104f3c0baf26f798a89a74d211eb))

### Documentation

- Explain compressed main.py MCP size workaround ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

### Features

- Dynamic llms.txt + WebMCP slug/update/delete tools
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Generate instance-specific /llms.txt from PUBLIC_BASE_URL
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Import llms_install so /llms.txt uses instance base URL
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Load main.py from compressed payloads (MCP size workaround)
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- Override /llms.txt with instance-aware builder via config import
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- **webmcp**: Add set_paste_slug, update_paste, and delete_paste tools
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

### Refactoring

- Restore readable main.py without payload loader
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

### Testing

- Cover dynamic llms.txt against PUBLIC_BASE_URL and shortener settings
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))

- **webmcp**: Cover set_paste_slug, update_paste, and delete_paste
  ([#14](https://github.com/nordz0r/nopaste/pull/14),
  [`7edb42f`](https://github.com/nordz0r/nopaste/commit/7edb42f895b917e2c4d71fbd9110964844199549))


## v1.23.3 (2026-09-17)

### Bug Fixes

- **list**: Stretch favorite paste cards on mobile
  ([`b9e801b`](https://github.com/nordz0r/nopaste/commit/b9e801b9b01cee868c2573c9dccc8a962dbcf126))


## v1.23.2 (2026-09-13)

### Bug Fixes

- Provide Telegram-compatible link preview image
  ([`b9552b4`](https://github.com/nordz0r/nopaste/commit/b9552b4f2b90fac6113f90babea537ebbc14f1b4))


## v1.23.1 (2026-09-13)

### Bug Fixes

- Normalize custom short links to lowercase
  ([`b2f4cc2`](https://github.com/nordz0r/nopaste/commit/b2f4cc26ac4822b0b597c90604d0cfe3ae325dc4))

### Documentation

- Describe WebMCP tools in llms.txt
  ([`ceabe35`](https://github.com/nordz0r/nopaste/commit/ceabe352c4f3220730b35d5079b451c5f2990fdd))

- Document HTTP fallback for paste workflows
  ([`85c78f2`](https://github.com/nordz0r/nopaste/commit/85c78f2005bf45869fd0a0ee48b2c595c2766a12))


## v1.23.0 (2026-09-13)

### Features

- Publish llms.txt agent guidance
  ([`653176c`](https://github.com/nordz0r/nopaste/commit/653176c3af77ad21d4a49256405cce31ab55d271))


## v1.22.2 (2026-09-12)

### Bug Fixes

- Restrict paste mutations to owners and harden preview trust
  ([`7e3b69e`](https://github.com/nordz0r/nopaste/commit/7e3b69e05c655c04f967f2ca4d1c1a7a5e690973))

### Continuous Integration

- Publish Docker images from the dev branch
  ([`03875e5`](https://github.com/nordz0r/nopaste/commit/03875e5a91a5a5dfa59d8383d973efef80a0586d))

- Run GitHub Actions CI on the dev branch
  ([`527c919`](https://github.com/nordz0r/nopaste/commit/527c919e59b79d195bb503ed6a4af48ac90f5086))


## v1.22.1 (2026-09-11)

### Bug Fixes

- Improve Telegram previews and WebMCP coverage
  ([`3802701`](https://github.com/nordz0r/nopaste/commit/38027014b3c13360677c3327dd24757cf61248de))


## v1.22.0 (2026-09-09)

### Features

- **paste**: Require available custom slug and expose short URL to WebMCP
  ([`6f139d9`](https://github.com/nordz0r/nopaste/commit/6f139d9fcb71f5c7675ea4104fa0b27fb885d158))


## v1.21.0 (2026-09-02)

### Chores

- Sync uv.lock project version with pyproject
  ([`fe1c357`](https://github.com/nordz0r/nopaste/commit/fe1c357c270a0620cfeeb939e2a40a33dc521122))

- **tests**: Satisfy ruff formatting
  ([`a5b2e41`](https://github.com/nordz0r/nopaste/commit/a5b2e418f5f24ffb449e8735151f0cc0cabb5522))

### Documentation

- Sync README and .env.example with current features
  ([`600a190`](https://github.com/nordz0r/nopaste/commit/600a19056cc34d792864687896dc59241f2ebd9d))

### Features

- **config**: Make analytics, OIDC discovery, and shortener host configurable
  ([`a5e7be4`](https://github.com/nordz0r/nopaste/commit/a5e7be476960f22c5a536f477becc724d53ff1b8))


## v1.20.3 (2026-09-02)

### Bug Fixes

- **markdown**: Constrain rendered content width
  ([`4d32d1e`](https://github.com/nordz0r/nopaste/commit/4d32d1eb929e8cba6eb17c7fda3a7bb247d79242))


## v1.20.2 (2026-09-02)

### Bug Fixes

- **paste**: Wrap long text lines in paste view
  ([`d092582`](https://github.com/nordz0r/nopaste/commit/d092582dba88bb0ab27f9fa5395cb04616748762))


## v1.20.1 (2026-09-01)

### Bug Fixes

- **assets**: Allow WebMCP CDN and Yandex.Metrika in external URL whitelist
  ([`7ecbc68`](https://github.com/nordz0r/nopaste/commit/7ecbc68f223e8059e8f7d4150fc8ee95c3c2f27c))


## v1.20.0 (2026-09-01)

### Features

- **analytics**: Add Yandex.Metrika counter and WebMCP tools
  ([`86bbca1`](https://github.com/nordz0r/nopaste/commit/86bbca166e70374c32d31c27f0c81f0b81131d71))


## v1.19.2 (2026-08-31)

### Bug Fixes

- **ui**: Use gray/red/broken heart states for favorites
  ([`7a3c020`](https://github.com/nordz0r/nopaste/commit/7a3c020f1a290adffc1cbd57f99ef3798522c227))


## v1.19.1 (2026-08-30)

### Bug Fixes

- **ui**: Restyle Save as a secondary button and drop icon backgrounds
  ([`7ceed1c`](https://github.com/nordz0r/nopaste/commit/7ceed1c7229fca2f23fa1d2940f77228370a851f))


## v1.19.0 (2026-08-30)

### Features

- Add favorites actions, 7-day list paging, and paste edit
  ([`db38aad`](https://github.com/nordz0r/nopaste/commit/db38aadbdff5086d796c80d9c5556cec1449664f))


## v1.18.3 (2026-08-30)

### Bug Fixes

- **nav**: Display user name inside logout button
  ([`2eece93`](https://github.com/nordz0r/nopaste/commit/2eece937ab5322fba2c919c9664485c4ec7c8f45))


## v1.18.2 (2026-08-30)

### Bug Fixes

- **nav**: Replace my list with favorites and star icon
  ([`207ffcc`](https://github.com/nordz0r/nopaste/commit/207ffccaf936403f54cece743dc466a537537d42))


## v1.18.1 (2026-08-30)

### Bug Fixes

- Repair OIDC login and action layout
  ([`45e3c91`](https://github.com/nordz0r/nopaste/commit/45e3c916a10cbbb4fc828022f63214fb05d0816b))


## v1.18.0 (2026-08-30)

### Features

- Add OIDC bookmarks and paste sharing improvements
  ([`0a84ccd`](https://github.com/nordz0r/nopaste/commit/0a84ccdad21a74208eeedc0a92b0bd7b21c4e7ff))


## v1.17.9 (2026-08-23)

### Bug Fixes

- **iv**: Serve compact telegram preview
  ([`7b49a55`](https://github.com/nordz0r/nopaste/commit/7b49a558ffee04a22d44ff2f44ecaa6040df5423))


## v1.17.8 (2026-08-23)

### Bug Fixes

- **iv**: Remove curl content negotiation
  ([`bbc618f`](https://github.com/nordz0r/nopaste/commit/bbc618f01117a01dfa5f73f4bd96739d05def2bd))


## v1.17.7 (2026-08-22)

### Bug Fixes

- **raw**: Serve canonical paste as raw for curl
  ([`5a4a5b1`](https://github.com/nordz0r/nopaste/commit/5a4a5b1d011e4a8eef719bf4caf2a8297506466a))

### Code Style

- Format Telegram preview renderer
  ([`0bfd280`](https://github.com/nordz0r/nopaste/commit/0bfd280486969db5de15dc197660cc15793d6c08))


## v1.17.6 (2026-08-22)

### Bug Fixes

- **iv**: Render Markdown in Telegram source
  ([`2717d80`](https://github.com/nordz0r/nopaste/commit/2717d80dda53f6a7adb55d9f7e1d4a886e145b6a))


## v1.17.5 (2026-08-22)

### Bug Fixes

- **iv**: Secure Telegram previews and raw delivery
  ([`21e598f`](https://github.com/nordz0r/nopaste/commit/21e598f658df59b121e71b63ec295dd7a4d12fa9))


## v1.17.4 (2026-08-17)

### Bug Fixes

- **iv**: Allow all Instant View editor requests
  ([`116b782`](https://github.com/nordz0r/nopaste/commit/116b782f479147f04afc8298bf227d4fbe003dc7))


## v1.17.3 (2026-08-16)

### Bug Fixes

- **iv**: Drop empty crawl headers and open paste robots
  ([`7b8ae6a`](https://github.com/nordz0r/nopaste/commit/7b8ae6aa4710d610fa2eca86c5ae99b5a440a26c))


## v1.17.2 (2026-08-16)

### Bug Fixes

- **iv**: Fetch paste URLs for Telegram Instant View
  ([`306e46d`](https://github.com/nordz0r/nopaste/commit/306e46d2a9640242f6d05c2195e463fc00ae791b))


## v1.17.1 (2026-08-16)

### Bug Fixes

- **highlighting**: Detect markdown notes that embed yaml snippets
  ([`2c8166b`](https://github.com/nordz0r/nopaste/commit/2c8166b12626ed2d07cb8a7e06985d60e9aa5ee1))


## v1.17.0 (2026-08-16)

### Features

- **iv**: Support instant view on paste URLs
  ([`34633d4`](https://github.com/nordz0r/nopaste/commit/34633d4e06b99d78410ba03a820f818328bb2e13))


## v1.16.2 (2026-08-16)

### Bug Fixes

- **iv**: Allow crawling and simplify instant view template
  ([`27eb68f`](https://github.com/nordz0r/nopaste/commit/27eb68f199aed06e953345d9755de4da839c46ce))


## v1.16.1 (2026-08-16)

### Bug Fixes

- **robots**: Allow TelegramBot and social preview bots in robots.txt
  ([`2adab60`](https://github.com/nordz0r/nopaste/commit/2adab60f818473b5a3590827fb3d5a5421d8760a))

### Code Style

- Fix ruff formatting
  ([`7b0dc1c`](https://github.com/nordz0r/nopaste/commit/7b0dc1cb52e26e4fbc3df6145eb4bae43572c408))


## v1.16.0 (2026-08-16)

### Features

- Add Telegram Instant View page and share button
  ([`92fe5f3`](https://github.com/nordz0r/nopaste/commit/92fe5f389bfc1991934874021f7990984a2f1539))


## v1.15.0 (2026-08-12)

### Documentation

- Add project documentation and preview
  ([`7591379`](https://github.com/nordz0r/nopaste/commit/7591379530e60c4f4d10137aa59a5e481fe256c6))

### Features

- Modernize nopaste web interface
  ([`9c63232`](https://github.com/nordz0r/nopaste/commit/9c6323270c2577ba4d1bfc9fbfc2ced01b158f0b))


## v1.14.0 (2026-08-12)

### Features

- Refresh nopaste UI and production delivery
  ([`dd9e849`](https://github.com/nordz0r/nopaste/commit/dd9e849f6062feb14f1600338debd5f0b48f811f))


## v1.13.1 (2026-08-12)

### Bug Fixes

- **highlighting**: Detect YAML instead of mislabeling as Markdown
  ([`12250ac`](https://github.com/nordz0r/nopaste/commit/12250acb4d85d4dfd1c1a6d3e2e975d2f7e09f8d))

### Code Style

- Format test_main with ruff
  ([`026e357`](https://github.com/nordz0r/nopaste/commit/026e357396ee758bb5ae5241980bf4b4373a5520))


## v1.13.0 (2026-08-11)

### Features

- Increase paste id length to 8, add slug validation and in-app rate limit
  ([`63b03c2`](https://github.com/nordz0r/nopaste/commit/63b03c29765909fa516b033d73ff027f9cc8a3b3))


## v1.12.0 (2026-08-09)

### Chores

- Remove AGENTS.md and compose helper shell scripts
  ([`1c406fc`](https://github.com/nordz0r/nopaste/commit/1c406fc6fb74e159fc236f91af32143e5494cfa2))

### Features

- Disallow search engine indexing with robots.txt and noindex headers
  ([`3a391fc`](https://github.com/nordz0r/nopaste/commit/3a391fca2a01b2d52a8a80bb7017be02d99f9cb5))


## v1.11.0 (2026-08-06)

### Features

- **ui**: Slug as display name; changelog modal
  ([`709fa47`](https://github.com/nordz0r/nopaste/commit/709fa47f35cc1ac6fdce12f3dc79d6d341ae6623))


## v1.10.4 (2026-08-06)

### Bug Fixes

- **ui**: Stop clipping characters in short-url slug input
  ([`27ee819`](https://github.com/nordz0r/nopaste/commit/27ee8198f4f6f50b65b26b4b5195cbaccdc536f2))


## v1.10.3 (2026-08-06)

### Bug Fixes

- **docker**: Pin uv image ref for buildx COPY --from
  ([`ef8b4b9`](https://github.com/nordz0r/nopaste/commit/ef8b4b9ae258a9839e907543deec8356c9ea7e87))


## v1.10.2 (2026-08-06)

### Bug Fixes

- **docker**: Healthcheck without wget; upgrade deps and uv 0.12
  ([`910cb50`](https://github.com/nordz0r/nopaste/commit/910cb501e2a56801bc744c542670761272d9e39f))

### Chores

- Remove unused assets and slim static images
  ([`2e3ca67`](https://github.com/nordz0r/nopaste/commit/2e3ca67559a15ca55038884deb368213ab61ab8f))


## v1.10.1 (2026-08-06)

### Bug Fixes

- **storage**: Always ensure schema via create_all after alembic
  ([`e91b9f3`](https://github.com/nordz0r/nopaste/commit/e91b9f316a0232a0fb233bdf3ab05bbf2538de16))


## v1.10.0 (2026-08-06)

### Bug Fixes

- **paste**: Hide custom slug on create and restyle inline editor
  ([`c3bf74a`](https://github.com/nordz0r/nopaste/commit/c3bf74ac509bd8df94299f2d8a5cbbd9d4953596))

- **paste**: Restore short url placement and add edit tooltip
  ([`da743b3`](https://github.com/nordz0r/nopaste/commit/da743b349c95beb38f291ff9f586d4d6fed7a8d1))

### Features

- Multi-db storage, optional encryption, i18n and paste UX
  ([`9e01c4f`](https://github.com/nordz0r/nopaste/commit/9e01c4f5c54abc708b08a2bec1a0cfa4a3cfbf6d))

- **storage**: Support PostgreSQL for durable pastes
  ([`a00a05b`](https://github.com/nordz0r/nopaste/commit/a00a05bbb01424c3cbe56d592a1da98fdd99cc56))

- **ui**: Improve footer scroll behavior and expose changelog
  ([`b8c8a38`](https://github.com/nordz0r/nopaste/commit/b8c8a38c3dbb69ced3720ce9819957636f8601fa))


## v1.9.0 (2026-08-06)

### Chores

- Fix release formatting and lock version
  ([`604cd22`](https://github.com/nordz0r/nopaste/commit/604cd22693809aac39a9e225020afe2be226b81d))

### Code Style

- **format**: Apply ruff code formatting
  ([`13b4e87`](https://github.com/nordz0r/nopaste/commit/13b4e875aedfbf6f2ed5500998bb6a5f6fcdf943))

### Features

- **paste**: Support Ctrl+A text selection and editable short url slug
  ([`57628d5`](https://github.com/nordz0r/nopaste/commit/57628d52aa8924b6f09efa9797f2ba98716b276e))


## v1.8.0 (2026-08-04)

### Features

- Add raw paste endpoints
  ([`fde3013`](https://github.com/nordz0r/nopaste/commit/fde3013f4601482f3a78da78cf39d36895fd8195))


## v1.7.5 (2026-08-04)

### Bug Fixes

- **frontend**: Handle token object parameter in marked.js v1.7.4 code renderer
  ([`6ce15c7`](https://github.com/nordz0r/nopaste/commit/6ce15c7581c86b1d07d0b72c016ba3e514d42345))

### Code Style

- **header**: Change site-header positioning from sticky to relative
  ([`6c8e3fc`](https://github.com/nordz0r/nopaste/commit/6c8e3fcc398b65d09c6583ba916d157c949580b6))

- **header**: Hide header after scrolling past threshold
  ([`f090f16`](https://github.com/nordz0r/nopaste/commit/f090f168e2346e27c90c88a4189d0210abfefac8))


## v1.7.4 (2026-08-04)

### Bug Fixes

- **highlighting**: Autodetect valid JSON before Pygments fallback
  ([`da6d179`](https://github.com/nordz0r/nopaste/commit/da6d1799b7c8a6ae9cc85b42318e1e78777e9626))


## v1.7.3 (2026-08-03)

### Bug Fixes

- Refine light theme and markdown detection
  ([`2bc7353`](https://github.com/nordz0r/nopaste/commit/2bc735350b5d8edaeda2ae5432efd75358eebc81))


## v1.7.2 (2026-08-03)

### Bug Fixes

- Improve markdown detection for text containing inline backticks
  ([`b6d1423`](https://github.com/nordz0r/nopaste/commit/b6d1423095acac85ddceac0e8540782d51fc5e70))

### Code Style

- Darken light theme to a soft slate aesthetic
  ([`088abf0`](https://github.com/nordz0r/nopaste/commit/088abf05cab025b8dbdbec6b84c5d400f1033e4b))

- Replace bright white surfaces with muted grey tones
  ([`280e7f5`](https://github.com/nordz0r/nopaste/commit/280e7f5f685ab0f487d0327d74889bb6dfe4b7c1))


## v1.7.1 (2026-08-03)

### Bug Fixes

- Position footer in document flow and hide on scroll
  ([`ce3f8ec`](https://github.com/nordz0r/nopaste/commit/ce3f8ec0fb06f99c1a01d6f1ac4fbb842248aa81))

### Code Style

- Compact mobile borders and wrap long lines on small screens
  ([`4e4afb0`](https://github.com/nordz0r/nopaste/commit/4e4afb065806233905b111257d726ef9b68b8038))

- Support mobile safe area inset for footer
  ([`e74c747`](https://github.com/nordz0r/nopaste/commit/e74c747d7199ac7d9bc34dfda278ee3c2fa655eb))

### Documentation

- Add production deployment instructions
  ([`24c0dbf`](https://github.com/nordz0r/nopaste/commit/24c0dbf918ae4f96560ac1a303a689e623f1b48d))


## v1.7.0 (2026-08-03)

### Features

- Redesign light theme and animate footer on scroll
  ([`4577eef`](https://github.com/nordz0r/nopaste/commit/4577eef58c95a7a9fef29684b73fd9393132ee17))


## v1.6.2 (2026-08-03)

### Bug Fixes

- Eliminate false positives in Markdown detection for code and configs
  ([`ed72d3d`](https://github.com/nordz0r/nopaste/commit/ed72d3db51387d7ca50405c49d825ce305c3f595))


## v1.6.1 (2026-08-03)

### Bug Fixes

- Restrict auto-markdown detection to prevent false positives on code and scripts
  ([`b911bfc`](https://github.com/nordz0r/nopaste/commit/b911bfc3f823150a12baf36e0938fc4e57ab5ed9))

### Documentation

- Update CHANGELOG.md for v1.6.0 release
  ([`7ff25ec`](https://github.com/nordz0r/nopaste/commit/7ff25ec8d52c8f6bc29a8969053855c2aefecc99))

### Refactoring

- Remove tab buttons and make Markdown badge clickable for raw view
  ([`23f4191`](https://github.com/nordz0r/nopaste/commit/23f419181862add5d2fea03fb4c34cf334185113))


## v1.6.0 (2026-08-03)

### Features

- Add automatic Markdown detection, document rendering, and interactive Mermaid diagram support (`marked.js`, `mermaid.js`)
  ([`a8cfb34`](https://github.com/nordz0r/nopaste/commit/a8cfb3474a3934190d41e6e72a50c9c115d20bfb))
- Overhaul Light Theme design system (Studio Light palette, glass header, custom Pygments syntax tokens, gradient buttons)


## v1.5.1 (2026-08-03)

### Bug Fixes

- Improve light theme typography and code block colors
  ([`213d5a8`](https://github.com/nordz0r/nopaste/commit/213d5a8493462e9e2fe8162754d8cfc34fb123a0))


## v1.5.0 (2026-08-03)

### Features

- Add automatic syntax highlighting
  ([`729bc7e`](https://github.com/nordz0r/nopaste/commit/729bc7e22340bf7c42bfa869ed90e067b9d36050))

- Add light design template and interactive theme switcher
  ([`9c3415e`](https://github.com/nordz0r/nopaste/commit/9c3415e6690dbe9ec584db43e394d00f222c32b4))


## v1.4.0 (2026-06-18)

### Bug Fixes

- Delete old agents
  ([`4638e55`](https://github.com/nordz0r/nopaste/commit/4638e5524a6c15a6d73c14b74c66992673584e56))

### Features

- Add templates
  ([`435a832`](https://github.com/nordz0r/nopaste/commit/435a8324805255de4b2976c6505601c7cfd860fa))

- Expose design_name in template context alongside base_template
  ([`62d92e4`](https://github.com/nordz0r/nopaste/commit/62d92e4891b81b1166ccbf3c479587d763ab4eae))

- Extract UI design into pluggable design templates
  ([`4a6474d`](https://github.com/nordz0r/nopaste/commit/4a6474d28f0e0774c8912b5fa2c2249a01d7d97a))

- Support DOCS_ALLOWLIST + provide .env and .env.example
  ([`1466e91`](https://github.com/nordz0r/nopaste/commit/1466e918b7fb4553af68c90b280ef397875a5c6e))


## v1.3.5 (2026-04-24)

### Bug Fixes

- Improve editor layout responsiveness
  ([`ba960f3`](https://github.com/nordz0r/nopaste/commit/ba960f3c63a865079c5a98b7d65b8a5cb067fced))


## v1.3.4 (2026-04-24)

### Bug Fixes

- Surface the author profile from the footer
  ([`5f9c0ca`](https://github.com/nordz0r/nopaste/commit/5f9c0ca8508bfded709206216d9ca810793a62fb))


## v1.3.3 (2026-04-24)

### Bug Fixes

- Keep displayed app version aligned with releases
  ([`6f8c3a8`](https://github.com/nordz0r/nopaste/commit/6f8c3a80fb5ff355411fd717b66e3ec80ca0ce3f))

- Update uv.lock
  ([`eb898bb`](https://github.com/nordz0r/nopaste/commit/eb898bbf36ae0b78fa8412f95ca7f6b33d343933))


## v1.3.2 (2026-04-23)

### Bug Fixes

- Prevent stale cached CSS after deploys
  ([`b3b26a6`](https://github.com/nordz0r/nopaste/commit/b3b26a6ef586e49c59743a062ffe97133d74c676))


## v1.3.1 (2026-04-23)

### Bug Fixes

- Improve save button legibility without enlarging it
  ([`720e3bf`](https://github.com/nordz0r/nopaste/commit/720e3bf4df9151e0a56d206e0e981a1f82cd6717))


## v1.3.0 (2026-04-23)

### Features

- Make nopaste links and branding easier to recognize
  ([`c7d90f0`](https://github.com/nordz0r/nopaste/commit/c7d90f09ba6bfe44d5f3c47ca70c90b771bea67a))


## v1.2.2 (2026-04-05)

### Bug Fixes

- Enable proxy headers for correct HTTPS URL generation
  ([`04b3317`](https://github.com/nordz0r/nopaste/commit/04b3317dd88845560e013992cd9b001d603eedcf))

### Documentation

- Document Shlink URL shortener integration
  ([`8829043`](https://github.com/nordz0r/nopaste/commit/882904362fbf65ca0708416085d85ef4a5707f9d))


## v1.2.1 (2026-04-05)

### Bug Fixes

- Copy link button uses Shlink short URL when available
  ([`ca5eaa6`](https://github.com/nordz0r/nopaste/commit/ca5eaa6b0ac524b9f8b7698b24153b135cb2e53b))


## v1.2.0 (2026-04-05)

### Features

- Add Shlink URL shortener integration
  ([`304f85b`](https://github.com/nordz0r/nopaste/commit/304f85b6f0ca345a16d17cdbbbc9c2deb4fa6680))


## v1.1.2 (2026-03-25)

### Bug Fixes

- Bundle fonts for offline deployments
  ([`a6723d4`](https://github.com/nordz0r/nopaste/commit/a6723d4b9d70e129f3c77829f95ef2d20a9433cc))


## v1.1.1 (2026-03-17)

### Bug Fixes

- Restore docker publish pipeline
  ([`43e1daf`](https://github.com/nordz0r/nopaste/commit/43e1daf9033eadc5cc98829877bb4ff369afad25))


## v1.1.0 (2026-03-17)

### Features

- Refined studio design with accurate goldfinch logo and SVG icons
  ([`8fd0fd1`](https://github.com/nordz0r/nopaste/commit/8fd0fd1671ba81db70341a27ea06179f534f6cb1))

- Switch to studio dark theme and restore original logo
  ([`d3b8a7b`](https://github.com/nordz0r/nopaste/commit/d3b8a7b629bfc32a8b95e348671b6911a2df1e60))

- Современный редизайн и поддержка тестирования в Docker
  ([`9b96b06`](https://github.com/nordz0r/nopaste/commit/9b96b0673399669276003182e20e29ca181bd456))


## v1.0.0 (2026-03-16)

### Bug Fixes

- Move copy link icon beside brand
  ([`2ca41d7`](https://github.com/nordz0r/nopaste/commit/2ca41d761d33974bc1c39a33d8bc711c38d6d619))

### Build System

- **docker**: Use multi-stage image with uv builder
  ([`a277bc3`](https://github.com/nordz0r/nopaste/commit/a277bc31466b3f570511c6ca2a446841eaf3c0fd))

### Chores

- Enforce lf line endings
  ([`d0087b4`](https://github.com/nordz0r/nopaste/commit/d0087b499ffdffb4c0515a411793f4c6b124ef7d))

### Continuous Integration

- Add lint and test workflow
  ([`1b3d1ce`](https://github.com/nordz0r/nopaste/commit/1b3d1ced2d5c078a0c6e5db7585de2d8f09edf9f))

### Features

- Shorten paste ids and simplify releases
  ([`e468269`](https://github.com/nordz0r/nopaste/commit/e468269d4d1f0980cacbcc67152b943b1ca99cc4))


## [0.7.2](https://github.com/nordz0r/nopaste/compare/v0.7.1...v0.7.2) (2026-03-11)


### Bug Fixes

* refine header layout and goldfinch mark ([4dfc62a](https://github.com/nordz0r/nopaste/commit/4dfc62a4b5991c6e68deb8fdc009895768d245e7))

## [0.7.1](https://github.com/nordz0r/nopaste/compare/v0.7.0...v0.7.1) (2026-03-11)


### Bug Fixes

* fix Dockerfile WORKDIR ordering so venv is created in /app ([eb4aaa0](https://github.com/nordz0r/nopaste/commit/eb4aaa060ff95c516a02119ef1cfaba6974c2058))

## [0.7.0](https://github.com/nordz0r/nopaste/compare/v0.6.0...v0.7.0) (2026-03-11)


### Features

* redesign UI to minimalist utility style ([68db407](https://github.com/nordz0r/nopaste/commit/68db407a169c43851b7f8f55da34ef9bcae74c68))
* warm minimalist redesign with SVG icons and goldfinch animation ([4b1b71e](https://github.com/nordz0r/nopaste/commit/4b1b71e232096072ffc76b4aeebdbdeccea0543a))

## [0.6.0](https://github.com/nordz0r/nopaste/compare/v0.5.0...v0.6.0) (2026-03-11)


### Features

* support legacy history cookies and line ranges ([b14a374](https://github.com/nordz0r/nopaste/commit/b14a37445ab0f873226efed41ab1e3be4780014d))

## [0.5.0](https://github.com/nordz0r/nopaste/compare/v0.4.0...v0.5.0) (2026-03-11)


### Features

* add copyable line links ([ae59e12](https://github.com/nordz0r/nopaste/commit/ae59e12956d7eb2e58a54fa9b36ebfd651328c5e))
* refresh nopaste interface ([78f51f0](https://github.com/nordz0r/nopaste/commit/78f51f0e4339f24612d83a07fade858eecc21310))

## [0.4.0](https://github.com/nordz0r/nopaste/compare/v0.3.1...v0.4.0) (2026-03-11)


### Features

* improve paste history and line navigation ([1ccdebf](https://github.com/nordz0r/nopaste/commit/1ccdebfe98e5c7a4f7643244d2a304d016554677))


### Bug Fixes

* harden paste creation and cookie tracking ([57f5096](https://github.com/nordz0r/nopaste/commit/57f5096c7f70caa5fd745705777fda98cf63e058))

## [0.3.1](https://github.com/nordz0r/nopaste/compare/v0.3.0...v0.3.1) (2026-03-11)


### Bug Fixes

* automate GitHub releases and compose deployment ([1bff53b](https://github.com/nordz0r/nopaste/commit/1bff53bff54b1f3e56d030eba1d2072c8ab77709))
