#!/usr/bin/env bash
set -euo pipefail

REPO_ZIP_URL="https://github.com/XiaoyiYin/Antigravity-capybara-lulu-theme/archive/refs/heads/main.zip"
TARGET_DIR="$HOME/.gemini/config/plugins/capybara-lulu-theme"
SCRIPT_DIR=""
TMP_DIR=""

cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

read_version() {
  local manifest="$1"
  if [[ -f "$manifest" ]]; then
    sed -n 's/.*"version"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' "$manifest" | head -n 1
  fi
}

OLD_VERSION="$(read_version "$TARGET_DIR/plugin.json" || true)"
if [[ -n "$OLD_VERSION" ]]; then
  echo "Upgrading v${OLD_VERSION} -> v5.1.0 ..."
else
  echo "Installing Capybara Lulu Theme v5.1.0 for Antigravity..."
fi

if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

if [[ -n "$SCRIPT_DIR" && -f "$SCRIPT_DIR/plugin.json" && -d "$SCRIPT_DIR/themes" ]]; then
  SOURCE_DIR="$SCRIPT_DIR"
  echo "Using local package: $SOURCE_DIR"
else
  TMP_DIR="$(mktemp -d)"
  ZIP_PATH="$TMP_DIR/theme.zip"
  echo "Downloading latest release from GitHub..."
  curl -fsSL --retry 3 --retry-delay 2 "$REPO_ZIP_URL" -o "$ZIP_PATH"
  unzip -q "$ZIP_PATH" -d "$TMP_DIR"
  SOURCE_DIR="$(find "$TMP_DIR" -maxdepth 2 -name plugin.json -exec dirname {} \; | head -n 1)"
  if [[ -z "$SOURCE_DIR" ]]; then
    echo "Error: could not locate plugin.json inside the downloaded archive." >&2
    exit 1
  fi
fi

NEW_VERSION="$(read_version "$SOURCE_DIR/plugin.json" || true)"
if [[ -z "$NEW_VERSION" ]]; then
  NEW_VERSION="5.1.0"
fi

mkdir -p "$TARGET_DIR"
cp -f "$SOURCE_DIR/plugin.json" "$TARGET_DIR/plugin.json"
rm -rf "$TARGET_DIR/themes" "$TARGET_DIR/assets"
cp -R "$SOURCE_DIR/themes" "$TARGET_DIR/themes"
cp -R "$SOURCE_DIR/assets" "$TARGET_DIR/assets"

echo ""
if [[ -n "$OLD_VERSION" ]]; then
  echo "Upgrade complete: v${OLD_VERSION} -> v${NEW_VERSION}"
else
  echo "Done! Installed v${NEW_VERSION} to: $TARGET_DIR"
fi
echo "Next steps:"
echo "  1. Open (or restart) Antigravity."
echo "  2. Go to Settings > Appearance > Preset (or Plugins > capybara-lulu-theme > Apply)."
echo "  3. Switch between the 2 native Light/Dark auto-paired presets:"
echo "     - Pair 1 (Work Daily): cream-paper Light / OLED caramel Dark"
echo "     - Pair 2 (Orange Time): warm-white sunny Light / amber lamp Dark"
