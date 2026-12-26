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

if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

echo "Installing Capybara Lulu Theme for Antigravity..."

if [[ -n "$SCRIPT_DIR" && -f "$SCRIPT_DIR/plugin.json" && -d "$SCRIPT_DIR/themes" ]]; then
  SOURCE_DIR="$SCRIPT_DIR"
  echo "Using local package: $SOURCE_DIR"
else
  TMP_DIR="$(mktemp -d)"
  ZIP_PATH="$TMP_DIR/theme.zip"
  echo "Downloading latest release from GitHub..."
  curl -fsSL "$REPO_ZIP_URL" -o "$ZIP_PATH"
  unzip -q "$ZIP_PATH" -d "$TMP_DIR"
  SOURCE_DIR="$(find "$TMP_DIR" -maxdepth 2 -name plugin.json -exec dirname {} \; | head -n 1)"
  if [[ -z "$SOURCE_DIR" ]]; then
    echo "Error: could not locate plugin.json inside the downloaded archive." >&2
    exit 1
  fi
fi

mkdir -p "$TARGET_DIR"
cp -f "$SOURCE_DIR/plugin.json" "$TARGET_DIR/plugin.json"
rm -rf "$TARGET_DIR/themes" "$TARGET_DIR/assets"
cp -R "$SOURCE_DIR/themes" "$TARGET_DIR/themes"
cp -R "$SOURCE_DIR/assets" "$TARGET_DIR/assets"

echo ""
echo "Done! Installed to: $TARGET_DIR"
echo "Next steps:"
echo "  1. Open (or restart) Antigravity."
echo "  2. Go to Settings > Appearance > Preset (or Plugins > capybara-lulu-theme > Apply)."
echo "  3. Pick Light (Work / Sunny) or Dark (Rainy / Nightwork)!"
