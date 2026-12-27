#!/usr/bin/env python3
"""Validate Capybara Lulu Antigravity theme plugin structure, WCAG contrast,
zero-purple palette rule, wallpaper/SVG safety, and repo hygiene.

Uses only the Python standard library.
"""

import argparse
import colorsys
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

ALLOWED_MANIFEST_KEYS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "author",
    "homepage",
    "repository",
    "suggestedPrompts",
}

REQUIRED_MANIFEST_KEYS = {
    "name",
    "displayName",
    "version",
    "description",
    "logo",
    "author",
    "homepage",
    "repository",
    "suggestedPrompts",
}

CORE_OPAQUE_SEEDS = (
    "background",
    "foreground",
    "primary",
    "primaryForeground",
    "codeForeground",
)

PRISM_TOKENS = (
    "comment",
    "punctuation",
    "property",
    "deleted",
    "inserted",
    "tag",
    "constant",
    "number",
    "string",
    "attrName",
    "builtin",
    "operator",
    "variable",
    "attrValue",
    "keyword",
    "function",
    "className",
    "regex",
)

EXPECTED_CHAT_SVGS = (
    "assets/chat-column-work.svg",
    "assets/chat-column-nightwork.svg",
    "assets/chat-column-sunny.svg",
    "assets/chat-column-rainy.svg",
)

DEPRECATED_FILES = (
    "assets/chat-column-lulu.svg",
    "assets/chat-column-lulu-dark.svg",
)

MAX_WEBP_BYTES = 4 * 1024 * 1024  # 4 MiB
MAX_SVG_BYTES = 512 * 1024        # 512 KiB
SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"

HEX_RE = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
HEX6_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)
EXT_REF_RE = re.compile(r"""(?:href|src|url)\s*[=(]\s*["']?\s*(https?://[^"')\s>]+)""", re.IGNORECASE)
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def parse_hex_rgb(value: str):
    h = value[1:]
    if len(h) == 3:
        r = int(h[0] * 2, 16)
        g = int(h[1] * 2, 16)
        b = int(h[2] * 2, 16)
    elif len(h) in (6, 8):
        r = int(h[0:2], 16)
        g = int(h[2:4], 16)
        b = int(h[4:6], 16)
    else:
        raise ValueError(f"Invalid hex color: {value}")
    return r, g, b


def srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color: str) -> float:
    r, g, b = parse_hex_rgb(hex_color)
    rl = srgb_to_linear(r / 255.0)
    gl = srgb_to_linear(g / 255.0)
    bl = srgb_to_linear(b / 255.0)
    return 0.2126 * rl + 0.7152 * gl + 0.0722 * bl


def contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1 = relative_luminance(fg_hex)
    l2 = relative_luminance(bg_hex)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def rgb_to_hsl_deg(hex_color: str):
    r, g, b = parse_hex_rgb(hex_color)
    h, l, s = colorsys.rgb_to_hls(r / 255.0, g / 255.0, b / 255.0)
    return h * 360.0, s, l


def is_purple(hex_color: str) -> bool:
    h_deg, s, _ = rgb_to_hsl_deg(hex_color)
    return s > 0.12 and (240.0 <= h_deg <= 335.0)


def safe_resolve(root: str, rel_path: str):
    if not isinstance(rel_path, str) or not rel_path or os.path.isabs(rel_path):
        return None
    norm = rel_path.replace("\\", "/")
    if norm.startswith("/") or ".." in norm.split("/"):
        return None
    root_abs = os.path.abspath(root)
    full = os.path.abspath(os.path.join(root_abs, norm))
    if os.path.commonpath([root_abs, full]) != root_abs:
        return None
    return full


def strip_ns(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def validate_plugin_manifest(root: str, errors: list, skip_assets: bool):
    manifest_path = os.path.join(root, "plugin.json")
    if not os.path.isfile(manifest_path):
        errors.append("Missing plugin.json")
        return None

    try:
        with open(manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)
    except Exception as exc:
        errors.append(f"Invalid plugin.json: {exc}")
        return None

    if not isinstance(manifest, dict):
        errors.append("plugin.json root must be an object")
        return None

    extra_keys = set(manifest.keys()) - ALLOWED_MANIFEST_KEYS
    if extra_keys:
        errors.append(f"plugin.json contains disallowed keys: {sorted(extra_keys)}")

    missing_keys = REQUIRED_MANIFEST_KEYS - set(manifest.keys())
    if missing_keys:
        errors.append(f"plugin.json missing required keys: {sorted(missing_keys)}")

    version = manifest.get("version", "")
    if not isinstance(version, str) or not SEMVER_RE.match(version):
        errors.append(f"plugin.json version is not valid SemVer: {version!r}")

    prompts = manifest.get("suggestedPrompts")
    if not isinstance(prompts, list) or not prompts or not all(isinstance(p, str) and p.strip() for p in prompts):
        errors.append("plugin.json suggestedPrompts must be a non-empty list of non-empty strings")

    logo = manifest.get("logo")
    logo_path = safe_resolve(root, logo)
    if not logo_path:
        errors.append(f"plugin.json logo path is invalid or escapes root: {logo!r}")
    elif not skip_assets:
        if not os.path.isfile(logo_path):
            errors.append(f"plugin.json logo file does not exist: {logo}")
        else:
            with open(logo_path, "rb") as f:
                header = f.read(8)
            if header != PNG_MAGIC:
                errors.append(f"plugin.json logo is not a valid PNG file: {logo}")

    return manifest


def validate_svg(full_path: str, rel_label: str, errors: list):
    if not os.path.isfile(full_path):
        errors.append(f"Missing SVG asset: {rel_label}")
        return

    size = os.path.getsize(full_path)
    if size > MAX_SVG_BYTES:
        errors.append(f"SVG exceeds 512 KiB ({size} bytes): {rel_label}")

    try:
        raw = open(full_path, "rb").read()
        text = raw.decode("utf-8")
    except Exception as exc:
        errors.append(f"SVG is not valid UTF-8 ({rel_label}): {exc}")
        return

    if re.search(r"<!DOCTYPE\b|<!ENTITY\b", text, re.IGNORECASE):
        errors.append(f"SVG contains forbidden DTD/ENTITY declaration: {rel_label}")

    if "prefers-reduced-motion" not in text:
        errors.append(f"SVG missing prefers-reduced-motion media query: {rel_label}")

    for match in EXT_REF_RE.finditer(text):
        url = match.group(1)
        if not url.startswith(SVG_NS):
            errors.append(f"SVG contains disallowed external URL ({url}): {rel_label}")

    try:
        root_el = ET.fromstring(text)
    except ET.ParseError as exc:
        errors.append(f"SVG XML parse error ({rel_label}): {exc}")
        return

    image_count = 0
    for elem in root_el.iter():
        tag = strip_ns(elem.tag)
        if tag == "image":
            image_count += 1
        if "class" in elem.attrib and "transform" in elem.attrib:
            errors.append(
                f"SVG element <{tag}> has both 'class' and 'transform' attributes: {rel_label}"
            )
        for attr_name, attr_val in elem.attrib.items():
            local_attr = strip_ns(attr_name)
            if local_attr in ("href", "src"):
                val = attr_val.strip()
                if val.startswith(("http://", "https://", "//")):
                    if not val.startswith(SVG_NS):
                        errors.append(
                            f"SVG attribute {local_attr} has external URL ({val}): {rel_label}"
                        )
            elif local_attr == "xmlns" or attr_name.startswith("xmlns:"):
                if attr_val.strip() not in (SVG_NS, XLINK_NS):
                    errors.append(
                        f"SVG contains unexpected namespace ({attr_val}): {rel_label}"
                    )

    if image_count != 8:
        errors.append(f"SVG must contain exactly 8 <image> elements (found {image_count}): {rel_label}")


def validate_themes(root: str, errors: list, skip_assets: bool):
    themes_dir = os.path.join(root, "themes")
    if not os.path.isdir(themes_dir):
        errors.append("Missing themes/ directory")
        return []

    theme_files = sorted(
        f for f in os.listdir(themes_dir) if f.endswith(".json") and os.path.isfile(os.path.join(themes_dir, f))
    )
    if len(theme_files) != 4:
        errors.append(f"Expected exactly 4 theme JSON files in themes/, found {len(theme_files)}: {theme_files}")

    pair_modes = {}
    metrics = []
    seen_ids = set()

    for fname in theme_files:
        rel = f"themes/{fname}"
        full = os.path.join(themes_dir, fname)
        try:
            with open(full, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as exc:
            errors.append(f"Invalid JSON in {rel}: {exc}")
            continue

        tid = data.get("id")
        label = data.get("label")
        mode = data.get("mode")
        if not isinstance(tid, str) or not tid:
            errors.append(f"{rel}: missing or invalid 'id'")
        elif tid in seen_ids:
            errors.append(f"{rel}: duplicate theme id {tid!r}")
        else:
            seen_ids.add(tid)

        if not isinstance(label, str) or not label:
            errors.append(f"{rel}: missing or invalid 'label'")
        if mode not in ("light", "dark"):
            errors.append(f"{rel}: mode must be 'light' or 'dark', got {mode!r}")
        else:
            pair_modes.setdefault(label, []).append(mode)

        seeds = data.get("seeds")
        if not isinstance(seeds, dict):
            errors.append(f"{rel}: missing or invalid 'seeds' object")
            continue

        for key in CORE_OPAQUE_SEEDS:
            val = seeds.get(key)
            if not isinstance(val, str) or not HEX6_RE.match(val):
                errors.append(f"{rel}: core seed '{key}' must be 6-digit opaque #rrggbb, got {val!r}")

        for key, val in seeds.items():
            if not isinstance(val, str) or not HEX_RE.match(val):
                errors.append(f"{rel}: seed '{key}' is not a valid hex color: {val!r}")
                continue
            if is_purple(val):
                h_deg, s, _ = rgb_to_hsl_deg(val)
                errors.append(
                    f"{rel}: seed '{key}' ({val}) violates zero-purple rule (H={h_deg:.1f}deg, S={s:.2f})"
                )

        syntax = data.get("syntax")
        if not isinstance(syntax, dict):
            errors.append(f"{rel}: missing or invalid 'syntax' object")
        else:
            missing_tok = [t for t in PRISM_TOKENS if t not in syntax]
            if missing_tok:
                errors.append(f"{rel}: syntax missing Prism tokens: {missing_tok}")
            for tok, val in syntax.items():
                if not isinstance(val, str) or not HEX_RE.match(val):
                    errors.append(f"{rel}: syntax '{tok}' is not a valid hex color: {val!r}")
                    continue
                if is_purple(val):
                    h_deg, s, _ = rgb_to_hsl_deg(val)
                    errors.append(
                        f"{rel}: syntax '{tok}' ({val}) violates zero-purple rule (H={h_deg:.1f}deg, S={s:.2f})"
                    )

        # WCAG contrast checks
        bg = seeds.get("background")
        card = seeds.get("card")
        fg = seeds.get("foreground")
        primary = seeds.get("primary")
        primary_fg = seeds.get("primaryForeground")

        theme_metric = {
            "id": tid,
            "label": label,
            "mode": mode,
            "ratios": {},
        }

        def check_ratio(name: str, fg_c, bg_c, min_ratio: float):
            if isinstance(fg_c, str) and isinstance(bg_c, str) and HEX_RE.match(fg_c) and HEX_RE.match(bg_c):
                ratio = contrast_ratio(fg_c, bg_c)
                theme_metric["ratios"][name] = ratio
                if ratio < min_ratio:
                    errors.append(
                        f"{rel}: contrast {name} ({fg_c} on {bg_c}) = {ratio:.2f}:1 < {min_ratio:.1f}:1"
                    )

        check_ratio("fg/bg", fg, bg, 4.5)
        if card:
            check_ratio("fg/card", fg, card, 4.5)
        check_ratio("primaryFg/primary", primary_fg, primary, 4.5)
        check_ratio("primary/bg", primary, bg, 4.5)
        check_ratio("code/bg", seeds.get("codeForeground"), bg, 3.0)
        if card:
            check_ratio("code/card", seeds.get("codeForeground"), card, 3.0)
        check_ratio("link/bg", seeds.get("link"), bg, 3.0)
        check_ratio("success/bg", seeds.get("success"), bg, 3.0)
        check_ratio("warning/bg", seeds.get("warning"), bg, 3.0)
        check_ratio("error/bg", seeds.get("error"), bg, 3.0)
        if isinstance(syntax, dict):
            check_ratio("comment/bg", syntax.get("comment"), bg, 3.0)
            if card:
                check_ratio("comment/card", syntax.get("comment"), card, 3.0)
            min_syn_name, min_syn_val = None, 999.0
            for tok in PRISM_TOKENS:
                val = syntax.get(tok)
                if isinstance(val, str) and HEX_RE.match(val) and isinstance(bg, str) and HEX_RE.match(bg):
                    r = contrast_ratio(val, bg)
                    if r < min_syn_val:
                        min_syn_val = r
                        min_syn_name = tok
                    if r < 3.0:
                        errors.append(
                            f"{rel}: syntax '{tok}' ({val} on {bg}) = {r:.2f}:1 < 3.0:1"
                        )
            if min_syn_name:
                theme_metric["min_syntax"] = (min_syn_name, min_syn_val)

        # Wallpapers checks
        wallpapers = data.get("wallpapers")
        if not isinstance(wallpapers, dict):
            errors.append(f"{rel}: missing or invalid 'wallpapers' object")
        else:
            for slot in ("home", "chat", "chatColumn"):
                entry = wallpapers.get(slot)
                if not isinstance(entry, dict) or "src" not in entry:
                    errors.append(f"{rel}: wallpapers.{slot} missing object or 'src'")
                    continue
                src = entry["src"]
                full_asset = safe_resolve(root, src)
                if not full_asset:
                    errors.append(f"{rel}: wallpapers.{slot}.src escapes root or is invalid: {src!r}")
                    continue
                if not skip_assets:
                    if not os.path.isfile(full_asset):
                        errors.append(f"{rel}: wallpapers.{slot}.src missing file: {src}")
                    else:
                        size = os.path.getsize(full_asset)
                        lower = src.lower()
                        if lower.endswith(".webp") and size > MAX_WEBP_BYTES:
                            errors.append(f"{rel}: WebP exceeds 4 MiB ({size} bytes): {src}")
                        elif lower.endswith(".svg") and size > MAX_SVG_BYTES:
                            errors.append(f"{rel}: SVG exceeds 512 KiB ({size} bytes): {src}")

        metrics.append(theme_metric)

    # Light/dark pairing check
    if len(pair_modes) != 2:
        errors.append(f"Expected 2 paired theme labels (each with 1 light + 1 dark), found {len(pair_modes)}: {pair_modes}")
    for lbl, modes in pair_modes.items():
        if sorted(modes) != ["dark", "light"]:
            errors.append(f"Theme label {lbl!r} must have exactly 1 light and 1 dark variant, got {modes}")

    return metrics


def validate_repo_hygiene(root: str, errors: list, repo_mode: bool, skip_assets: bool):
    if not skip_assets:
        for dep in DEPRECATED_FILES:
            if os.path.exists(os.path.join(root, dep)):
                errors.append(f"Deprecated file must be removed: {dep}")
        for svg_rel in EXPECTED_CHAT_SVGS:
            validate_svg(os.path.join(root, svg_rel), svg_rel, errors)

    if repo_mode:
        gallery_path = os.path.join(root, "assets", "gallery")
        if os.path.exists(gallery_path):
            errors.append("Repo mode forbids assets/gallery/ directory")

        for sh_name in ("install.sh", "uninstall.sh"):
            sh_path = os.path.join(root, sh_name)
            if not os.path.isfile(sh_path):
                errors.append(f"Missing shell script in repo mode: {sh_name}")
            else:
                raw = open(sh_path, "rb").read()
                if b"\r\n" in raw:
                    errors.append(f"Shell script must use LF line endings (found CRLF): {sh_name}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Capybara Lulu Antigravity theme plugin.")
    parser.add_argument("--root", default=".", help="Path to plugin or repository root")
    parser.add_argument("--repo-mode", action="store_true", help="Enable repository-only checks (forbid gallery, check shell LF)")
    parser.add_argument("--skip-assets", action="store_true", help="Skip asset existence/SVG/PNG checks (manifest + themes + hygiene only)")
    args = parser.parse_args()

    root = os.path.abspath(args.root)
    if not os.path.isdir(root):
        print(f"ERROR: Root directory does not exist: {root}", file=sys.stderr)
        return 1

    errors = []
    manifest = validate_plugin_manifest(root, errors, args.skip_assets)
    metrics = validate_themes(root, errors, args.skip_assets)
    validate_repo_hygiene(root, errors, args.repo_mode, args.skip_assets)

    if manifest:
        print(f"Manifest: {manifest.get('name')} v{manifest.get('version')}")
    print(f"Mode: root={root}, repo_mode={args.repo_mode}, skip_assets={args.skip_assets}")
    print("\nWCAG Contrast Summary:")
    for m in metrics:
        r = m["ratios"]
        min_syn = m.get("min_syntax")
        syn_str = f"{min_syn[0]}={min_syn[1]:.2f}:1" if min_syn else "n/a"
        print(
            f"  [{m['id']}] ({m['mode']}) {m['label']}: "
            f"fg/bg={r.get('fg/bg', 0):.2f}:1 | "
            f"fg/card={r.get('fg/card', 0):.2f}:1 | "
            f"primaryFg/primary={r.get('primaryFg/primary', 0):.2f}:1 | "
            f"primary/bg={r.get('primary/bg', 0):.2f}:1 | "
            f"code/bg={r.get('code/bg', 0):.2f}:1 | "
            f"link/bg={r.get('link/bg', 0):.2f}:1 | "
            f"success/bg={r.get('success/bg', 0):.2f}:1 | "
            f"warning/bg={r.get('warning/bg', 0):.2f}:1 | "
            f"error/bg={r.get('error/bg', 0):.2f}:1 | "
            f"comment/bg={r.get('comment/bg', 0):.2f}:1 | "
            f"comment/card={r.get('comment/card', 0):.2f}:1 | "
            f"min_syntax={syn_str}"
        )

    if errors:
        print(f"\nFAIL: {len(errors)} error(s) found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print("\nPASS: All validation checks succeeded.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
