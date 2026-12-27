# Changelog

All notable changes to **Capybara Lulu Theme (水豚噜噜 · 芒果橘子全家桶)** are documented in this file.

## [5.0.0] - 2026-12-27

### Added
- **2 Native Light/Dark Auto-Paired Theme Groups** (4 zero-purple pure yellow/orange themes):
  - **水豚噜噜 · 摸鱼日常**: `01-lulu-work` (warm cream eye-care Light `#FAF2DE`) + `04-lulu-nightwork` (immersive OLED caramel Dark `#140F0A`).
  - **水豚噜噜 · 橘子时光**: `02-lulu-sunny` (crisp warm-white Light `#FFF9EB`) + `03-lulu-rainy` (roasted amber lamp Dark `#1E1710`).
- **4 Theme-Exclusive 8-Pose Douyin-Style 3D Blind-Box Mascots (`chatColumn` SVG)** — 100% AI-original matte 3D clay renders:
  - Dedicated assets: `chat-column-work.svg`, `chat-column-nightwork.svg`, `chat-column-sunny.svg`, `chat-column-rainy.svg`.
  - Expanded from 5 poses to 8 seamless matte 3D clay poses (added floor-slump, warm-orange-cup daydream, and happy little hop), with per-theme floating effects, `prefers-reduced-motion` support, zero nostrils, and full feet.
- **Deeply Refined 48-Frame Animated Home Wallpapers & Eye-Care Chat Backdrops**:
  - Programmatic HSV warm-remapping on `home-work.webp` (eliminating cool blue walls and cup into warm cream-yellow and terracotta orange while preserving Lulu and leaf greens).
  - Softened sunny edges on `home-sunny.webp` and deep OLED `#140F0A` caramel vignette blending on `home-nightwork.webp`, plus `chat-*.webp` reading veils matched to each theme's exact background hex.
  - Note: Full replacement with 100% AI-original 16:9 3D scene wallpapers is scheduled for **v5.1**.
- **High-Res 100% AI-Original 3D Badge Logo** (`assets/logo.png`, 256x256 RGBA circular warm mango-orange badge).
- **Engineering & CI Suite**:
  - `scripts/validate_plugin.py` (standard library only): manifest whitelist, SemVer, PNG/WebP/SVG security checks, WCAG contrast auditing, zero-purple HSL hue gate, light/dark pairing check, and repo hygiene.
  - `.github/workflows/validate.yml` running Python validation, `bash -n`, LF line-ending checks, and `pwsh` AST syntax checks.
  - `uninstall.ps1` / `uninstall.sh`, upgraded `install.ps1` / `install.sh` with old-version detection (`Upgrading vX.Y.Z -> v5.0.0`) and automatic retry.
  - `docs/demo.gif` animated preview alongside refreshed `docs/preview.png`.
  - Standard MIT `LICENSE`.

### Changed
- Re-paired theme labels into two native Light/Dark pairs for seamless system appearance switching.
- Refined cream paper Light (`#FAF2DE`) and OLED caramel Dark (`#140F0A`) contrast ratios and syntax comment legibility.
- Updated `README.md` with bilingual documentation, CI status badges, verified WCAG contrast metrics, and attribution statement.

### Removed
- Deprecated shared SVG mascot files (`assets/chat-column-lulu.svg`, `assets/chat-column-lulu-dark.svg`).

## [4.3.0] - 2026-12-26

### Changed
- Expanded Douyin-style matte 3D clay Lulu mascot from 3 poses to **5 beat-synced poses** (waving, hugging orange, pouting on hips, banana slump, big-tooth grin).
- Refreshed `docs/preview.png`, `plugin.json`, and `README.md`.

## [4.2.0] - 2026-12-26

### Added
- Initial public GitHub release of Capybara Lulu Antigravity theme bundle.
- 4 pure yellow/orange zero-purple themes (`01-lulu-work`, `02-lulu-sunny`, `03-lulu-rainy`, `04-lulu-nightwork`).
- 48-frame animated Home WebP wallpapers and soft Chat reading WebP backdrops.
- Light & Dark 3D `chatColumn` SVG mascot widgets.
- One-line installers `install.ps1` and `install.sh`, `docs/preview.png`, and `README.md`.

## [4.1.0] - 2026-12-26

### Added
- Local prototype establishing the pure yellow/orange zero-purple palette direction, 48-frame animated wallpaper pipeline, and soft reading-veil Chat backdrops.
