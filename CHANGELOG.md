# Changelog

All notable changes to **Capybara Lulu Theme (水豚噜噜 · 芒果橘子全家桶)** are documented in this file.

## [5.1.1] - 2026-12-29

### Fixed
- **彻底去除全部 4 处厚眼皮折痕**：针对 `home-work`、`home-nightwork` 两张壁纸及 3D 桌宠 `Pose 6`（趴地软摸鱼）、`Pose 7`（捧暖橘杯发呆）共 8 只眼睛，采用零污染 2D 二次曲面皮肤拟合无痕抹平厚重眼皮与褶皱，还原光滑芒果黄圆额头与利落无缝平切的官方佛系眼质感。
- **同步重构建生产资产**：刷新 `assets/home-{work,nightwork}.webp`、`assets/chat-{work,nightwork}.webp`、4 套 8 动作专属 `assets/chat-column-*.svg`、`docs/preview.png` 与 `docs/demo.gif`。

## [5.1.0] - 2026-12-28

### Changed
- **100% AI-Original 16:9 3D Scene Wallpapers (48-Frame Animated WebP)**:
  - Replaced all 4 Home wallpapers (`home-work.webp`, `home-sunny.webp`, `home-rainy.webp`, `home-nightwork.webp`) with 100% AI-original Douyin-style matte 3D clay scenes — strictly zero purple, zero cool blue walls/cups/skies, smooth nostril-free snouts, and full feet.
  - Precisely positioned 48-frame micro-animations per scene: natural blinking, rising warm-white coffee steam, golden sunlight motes, window-glass-masked amber rain streaks (without overlapping Lulu, frames, or plants), and warm desk-lamp breathing.
- **Refreshed Eye-Care Chat Backdrops & Visual Previews**:
  - Re-generated all 4 soft blurred Chat reading backdrops (`chat-*.webp`, `1440x810`) matched to each theme's exact background color (`#FAF2DE`, `#FFF9EB`, `#1E1710`, `#140F0A`).
  - Refreshed `docs/preview.png` and `docs/demo.gif` to showcase the full v5.1.0 all-original visual suite.
- **Manifest & Documentation**:
  - Bumped `plugin.json` (repo and local plugin directory) to `5.1.0` with updated description and `suggestedPrompts`.
  - Updated `README.md` to reflect 100% AI-original visual assets across all wallpapers, mascots, and logo, and removed the completed v5.1 roadmap item.

### Added
- **Repository `.gitattributes`**: Locked cross-platform line endings (`*.sh`, `*.py`, `*.json`, `*.md`, `*.yml`, `*.yaml`, `*.svg` to `lf`; `*.ps1` to `crlf`) and declared binary handling for `*.png`, `*.webp`, `*.gif`, and `*.jpg`.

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
