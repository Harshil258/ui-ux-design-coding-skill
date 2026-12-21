#!/usr/bin/env python3
"""WCAG 2.x contrast checker for the ui-ux-design-coding skill.

Usage:
    python3 contrast.py <fg-hex> <bg-hex> [--json]
    python3 contrast.py --pairs [--json]

Examples:
    python3 contrast.py '#14181F' '#F7F8FA'
    python3 contrast.py 6B7280 FFFFFF
    python3 contrast.py --pairs

Thresholds (WCAG 2.1, SC 1.4.3 / 1.4.6):
    AA  normal text  >= 4.5:1     AA  large text / UI components >= 3.0:1
    AAA normal text  >= 7.0:1     AAA large text                 >= 4.5:1
"Large" = >= 18pt (24px), or >= 14pt (18.66px) bold.

Exit codes: 0 = required level passes, 1 = fails, 2 = usage/input error.
For a single pair the required level is AA normal text. For --pairs each
palette pair carries its own required level (see PAIRS: text pairs need AA
normal; accent-on-background is a UI-component pair and needs 3.0:1).

Stdlib only. Relative luminance per WCAG: linearize each sRGB channel
(c/12.92 if c <= 0.04045 else ((c+0.055)/1.055)**2.4), then
L = 0.2126*R + 0.7152*G + 0.0722*B; ratio = (L_light+0.05)/(L_dark+0.05).
"""
import argparse
import json
import re
import sys

# Skill token palette (SKILL.md :root / [data-theme=dark]) and the pairs an
# agent actually puts on screen. required = minimum ratio for that role.
# Keep in sync with SKILL.md tokens; if a token changes, change it here too.
PAIRS = [
    # (label, fg, bg, required_ratio, role)
    ("light ink on bg",        "#14181F", "#F7F8FA", 4.5, "body text"),
    ("light ink on surface",   "#14181F", "#FFFFFF", 4.5, "body text"),
    ("light muted on bg",      "#6B7280", "#F7F8FA", 4.5, "meta/label text"),
    ("light muted on surface", "#6B7280", "#FFFFFF", 4.5, "meta/label text"),
    ("white on accent",        "#FFFFFF", "#2563EB", 4.5, "primary button label"),
    ("accent on bg",           "#2563EB", "#F7F8FA", 3.0, "icon/large/UI only"),
    ("accent on surface",      "#2563EB", "#FFFFFF", 3.0, "icon/large/UI only"),
    ("danger on surface",      "#DC2626", "#FFFFFF", 4.5, "error text"),
    ("success on surface",     "#15803D", "#FFFFFF", 4.5, "success text"),
    ("dark ink on bg",         "#F2F4F7", "#0E1116", 4.5, "body text"),
    ("dark ink on surface",    "#F2F4F7", "#171C24", 4.5, "body text"),
    ("dark muted on bg",       "#A0A6AE", "#0E1116", 4.5, "meta/label text"),
    ("dark muted on surface",  "#A0A6AE", "#171C24", 4.5, "meta/label text"),
    ("white on accent (dark)", "#FFFFFF", "#2563EB", 4.5, "primary button label"),
]

LEVELS = [
    ("AA normal text", 4.5),
    ("AA large text / UI", 3.0),
    ("AAA normal text", 7.0),
    ("AAA large text", 4.5),
]

HEX_RE = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def parse_hex(value):
    """Return (r, g, b) ints 0-255 from #RGB / #RRGGBB (the # is optional)."""
    m = HEX_RE.match(value.strip())
    if not m:
        raise ValueError(
            f"not a hex color: {value!r} (expected #RGB or #RRGGBB, e.g. #2563EB)"
        )
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _linearize(channel_0_255):
    c = channel_0_255 / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(rgb):
    r, g, b = (_linearize(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast_ratio(fg_rgb, bg_rgb):
    l_fg, l_bg = luminance(fg_rgb), luminance(bg_rgb)
    lighter, darker = max(l_fg, l_bg), min(l_fg, l_bg)
    return (lighter + 0.05) / (darker + 0.05)


def normalize(value):
    r, g, b = parse_hex(value)
    return f"#{r:02X}{g:02X}{b:02X}"


def check(fg, bg):
    ratio = contrast_ratio(parse_hex(fg), parse_hex(bg))
    return {
        "fg": normalize(fg),
        "bg": normalize(bg),
        "ratio": round(ratio, 2),
        "levels": {name: ratio >= threshold for name, threshold in LEVELS},
    }


def print_single(result):
    print(f"{result['fg']} on {result['bg']}: {result['ratio']:.2f}:1")
    for name, threshold in LEVELS:
        verdict = "PASS" if result["levels"][name] else "FAIL"
        print(f"  {verdict}  {name} (>= {threshold}:1)")


def run_pairs(as_json):
    rows, failures = [], 0
    for label, fg, bg, required, role in PAIRS:
        result = check(fg, bg)
        passed = result["ratio"] >= required
        failures += 0 if passed else 1
        rows.append({**result, "label": label, "role": role,
                     "required": required, "pass": passed})
    if as_json:
        print(json.dumps({"pairs": rows, "failures": failures}, indent=2))
    else:
        print(f"{'pair':<26} {'fg':<9} {'bg':<9} {'ratio':>7}  {'need':>5}  verdict  role")
        for r in rows:
            print(f"{r['label']:<26} {r['fg']:<9} {r['bg']:<9} "
                  f"{r['ratio']:>6.2f}:1 {r['required']:>4.1f}:1  "
                  f"{'PASS' if r['pass'] else 'FAIL':<7}  {r['role']}")
        print(f"\n{len(rows) - failures}/{len(rows)} palette pairs pass their required level.")
        if failures:
            print("Fix failing text pairs by darkening/lightening the fg token, "
                  "or demote that color to large-text/UI use only (>= 3.0:1).")
    return 1 if failures else 0


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="WCAG contrast ratio + AA/AAA verdicts for a hex pair, "
                    "or --pairs to audit the skill token palette.")
    parser.add_argument("fg", nargs="?", help="foreground hex, e.g. '#14181F'")
    parser.add_argument("bg", nargs="?", help="background hex, e.g. '#F7F8FA'")
    parser.add_argument("--pairs", action="store_true",
                        help="check every skill token palette pair")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args(argv)

    try:
        if args.pairs:
            if args.fg or args.bg:
                parser.error("--pairs takes no fg/bg arguments")
            return run_pairs(args.json)
        if not args.fg or not args.bg:
            parser.error("give both fg and bg hex colors, or use --pairs")
        result = check(args.fg, args.bg)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print_single(result)
    return 0 if result["levels"]["AA normal text"] else 1


if __name__ == "__main__":
    sys.exit(main())
