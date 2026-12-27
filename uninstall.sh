#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="$HOME/.gemini/config/plugins/capybara-lulu-theme"

echo "Uninstalling Capybara Lulu Theme for Antigravity..."

if [[ -d "$TARGET_DIR" ]]; then
  rm -rf "$TARGET_DIR"
  echo "Removed plugin directory: $TARGET_DIR"
else
  echo "Plugin is not installed at: $TARGET_DIR"
fi

echo ""
echo "Next steps:"
echo "  1. Open (or restart) Antigravity."
echo "  2. Go to Settings > Appearance > Preset and select Default to restore the built-in theme."
