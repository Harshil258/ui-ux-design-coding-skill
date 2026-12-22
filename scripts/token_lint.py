#!/usr/bin/env python3
"""Lint a CSS / TSX / JSX file against the ui-ux-design-coding tokens.

Usage:
    python3 token_lint.py <file.css|file.tsx|file.jsx> [--json] [--allow-half]

Rules (from SKILL.md tokens; keep in sync if tokens change):
    spacing   margin/padding/gap/inset values on the 8pt grid:
              0, 8, 16, 24, 32, 40, 48, 56, 64 ... (multiples of 8px).
              --allow-half also permits the 4px half-step (4, 12, 20, ...).
    radius    border-radius in M3 ten-step set {0, 4, 8, 12, 16, 20, 28, 32, 48, 999}px
              (999 = pill/full; 50% ok). Large/full banned on dense cards per SKILL.md.
    duration  transition/animation durations in {120, 150, 200, 250, 300}ms
              (120 press, 150 fast, 200 default/toggle, 250 page, 300 slow;
              1200ms skeleton shimmer loop is the one long exception).
    easing    `linear` easing is a violation except on skeleton/shimmer/
              progress lines (the only linear motion the skill allows).
    tap       interactive heights below the 44px floor (iOS 44pt /
              Android 48dp; design 48, never below 44): min-height /
              minHeight always checked; height / Tailwind h-* checked
              only on lines naming an interactive element (button, btn,
              cta, input, field, chip, tab, toggle, switch, link, tap),
              so decorative heights (dividers, images) stay unflagged.
              Widths are not checked (full-width CTAs are normal).

What it scans:
    CSS declarations        padding: 13px;  border-radius: 10px;
                            transition: opacity 180ms linear;
    Inline/RN styles        padding: 13, marginTop: 10, borderRadius: 10,
                            duration: 180  (bare numbers = px/dp/ms)
    Tailwind classes        p-3 gap-5 mt-7 (spacing unit 4px: p-2=8px ok,
                            p-3=12px off-grid), rounded-md/lg/xl/2xl/full,
                            duration-180

Deliberately NOT checked (exempt per SKILL.md): font-size, line-height,
border-width (1px hairlines), box-shadow offsets, width and non-interactive height,
percentages, var(--token) references, and values inside comments.

Exit codes: 0 = clean, 1 = violations found, 2 = usage/IO error.
Stdlib only. This is a line scanner, not a CSS parser: it is tuned to catch
off-scale literals an agent typed by hand, with near-zero false positives.
"""
import argparse
import json
import re
import sys
from pathlib import Path

RADIUS_OK = {0, 4, 8, 12, 16, 20, 28, 32, 48, 999}  # M3 ten-step shape scale + pill
DURATION_OK = {120, 150, 200, 250, 300, 1200}  # 1200 = skeleton shimmer only
TAILWIND_RADIUS = {  # class suffix -> px
    "none": 0, "sm": 2, "": 4, "md": 6, "lg": 8, "xl": 12,
    "2xl": 16, "3xl": 24, "full": 999,
}
# CSS spacing properties (kebab) and their camelCase inline-style forms.
SPACING_PROPS = {
    "margin", "margin-top", "margin-right", "margin-bottom", "margin-left",
    "padding", "padding-top", "padding-right", "padding-bottom",
    "padding-left", "gap", "row-gap", "column-gap",
    "top", "right", "bottom", "left", "inset",
    "marginTop", "marginRight", "marginBottom", "marginLeft",
    "marginHorizontal", "marginVertical",
    "paddingTop", "paddingRight", "paddingBottom", "paddingLeft",
    "paddingHorizontal", "paddingVertical", "rowGap", "columnGap",
}
RADIUS_PROPS = {"border-radius", "borderRadius",
                "borderTopLeftRadius", "borderTopRightRadius",
                "borderBottomLeftRadius", "borderBottomRightRadius"}
DURATION_PROPS = {"transition-duration", "animation-duration", "duration"}

NUM = r"(-?\d+(?:\.\d+)?)"
CSS_DECL = re.compile(r"([a-zA-Z-]+)\s*:\s*([^;{}]+)")
INLINE_DECL = re.compile(r"\b([a-zA-Z]+)\s*:\s*" + NUM + r"\b")
PX_VALUE = re.compile(NUM + r"(px|rem)\b")
MS_VALUE = re.compile(NUM + r"(ms|s)\b")
TW_SPACING = re.compile(
    r"\b(?:p|px|py|pt|pr|pb|pl|m|mx|my|mt|mr|mb|ml|gap|gap-x|gap-y|space-x|space-y)"
    r"-(\d+(?:\.\d+)?)\b")
TW_RADIUS = re.compile(r"\brounded(?:-(none|sm|md|lg|xl|2xl|3xl|full))?\b")
TW_DURATION = re.compile(r"\bduration-(\d+)\b")
TW_HEIGHT = re.compile(r"\b(min-h|h)-(\d+(?:\.\d+)?)\b")
INTERACTIVE_HINT = re.compile(
    r"button|btn|cta|input|field|chip|tab|toggle|switch|link|tap|pressable",
    re.I)
TAP_FLOOR = 44  # px/pt/dp floor; design target is 48


def nearest(value, allowed):
    return min(allowed, key=lambda a: (abs(a - value), a))


def spacing_ok(value, allow_half):
    if value == 0:
        return True
    step = 4 if allow_half else 8
    return value > 0 and value % step == 0


def spacing_suggestion(value, allow_half):
    step = 4 if allow_half else 8
    low = max(0, int(value // step) * step)
    return low if value - low <= step / 2 else low + step


class Violation:
    def __init__(self, line, rule, found, detail):
        self.line, self.rule, self.found, self.detail = line, rule, found, detail

    def __str__(self):
        return f"  line {self.line}: [{self.rule}] {self.found} — {self.detail}"

    def as_dict(self):
        return {"line": self.line, "rule": self.rule,
                "found": self.found, "detail": self.detail}


def strip_comments(lines):
    """Blank out /* */ and // comments, preserving line numbers."""
    out, in_block = [], False
    for line in lines:
        buf, i = [], 0
        while i < len(line):
            if in_block:
                end = line.find("*/", i)
                if end == -1:
                    i = len(line)
                else:
                    in_block, i = False, end + 2
            elif line.startswith("/*", i):
                in_block, i = True, i + 2
            elif line.startswith("//", i) and "://" not in line[max(0, i - 6):i + 2]:
                break
            else:
                buf.append(line[i])
                i += 1
        out.append("".join(buf))
    return out


def check_spacing(value, where, lineno, allow_half, out):
    if not spacing_ok(value, allow_half):
        grid = "4px half-step" if allow_half else "8pt grid"
        out.append(Violation(
            lineno, "spacing", where,
            f"{value:g}px is off the {grid}; nearest on-scale "
            f"{spacing_suggestion(value, allow_half)}px "
            f"(scale: 0/8/16/24/32/40/48)"))


def check_radius(value, where, lineno, out):
    if value not in RADIUS_OK:
        out.append(Violation(
            lineno, "radius", where,
            f"{value:g}px not in M3 radius set 0/4/8/12/16/20/28/32/48/999(pill); "
            f"nearest {nearest(value, RADIUS_OK)}px"))


def check_duration(ms, where, lineno, out):
    if ms not in DURATION_OK:
        near = nearest(ms, DURATION_OK - {1200})
        out.append(Violation(
            lineno, "duration", where,
            f"{ms:g}ms not in duration set 120/150/200/250/300ms; "
            f"nearest {near}ms"))


def hint_near(line, pos, window=32):
    """Interactive hint in the text just before a declaration, so a divider
    sharing a line with a button is not flagged for the button's name."""
    return bool(INTERACTIVE_HINT.search(line[max(0, pos - window):pos]))


def check_tap_height(value, where, lineno, out):
    if 0 < value < TAP_FLOOR:
        out.append(Violation(
            lineno, "tap-target", where,
            f"{value:g}px interactive height is below the 44px floor "
            f"(iOS 44pt / Android 48dp); use 48px, never below 44px"))


def lint(text, allow_half=False):
    violations = []
    for lineno, line in enumerate(strip_comments(text.splitlines()), start=1):
        # --- CSS declarations: prop: value; ---
        for _m in CSS_DECL.finditer(line):
            prop, raw = _m.group(1), _m.group(2)
            if "var(" in raw:
                continue
            if prop in SPACING_PROPS:
                for num, unit in PX_VALUE.findall(raw):
                    value = float(num) * (16 if unit == "rem" else 1)
                    check_spacing(value, f"{prop}: {num}{unit}",
                                  lineno, allow_half, violations)
            elif prop in RADIUS_PROPS:
                if "%" in raw:
                    continue  # 50% circle is fine
                for num, unit in PX_VALUE.findall(raw):
                    value = float(num) * (16 if unit == "rem" else 1)
                    check_radius(value, f"{prop}: {num}{unit}", lineno, violations)
            elif prop in ("min-height", "height") and (
                    prop == "min-height" or hint_near(line, _m.start())):
                for num, unit in PX_VALUE.findall(raw):
                    value = float(num) * (16 if unit == "rem" else 1)
                    check_tap_height(value, f"{prop}: {num}{unit}",
                                     lineno, violations)
            elif prop in DURATION_PROPS or prop in ("transition", "animation"):
                for num, unit in MS_VALUE.findall(raw):
                    ms = float(num) * (1000 if unit == "s" else 1)
                    check_duration(ms, f"{prop}: ...{num}{unit}", lineno, violations)
                if re.search(r"\blinear\b", raw) and not re.search(
                        r"shimmer|skeleton|progress", line, re.I):
                    violations.append(Violation(
                        lineno, "easing", f"{prop}: ...linear",
                        "linear easing reads mechanical; use ease-out "
                        "cubic-bezier(.22,1,.36,1) (linear only for "
                        "skeleton shimmer / progress)"))
        # --- Inline / React Native styles: prop: 13 ---
        for _m in INLINE_DECL.finditer(line):
            prop, num = _m.group(1), _m.group(2)
            value = float(num)
            if prop in SPACING_PROPS:
                check_spacing(value, f"{prop}: {num}", lineno, allow_half, violations)
            elif prop in RADIUS_PROPS:
                check_radius(value, f"{prop}: {num}", lineno, violations)
            elif prop == "duration":
                check_duration(value, f"duration: {num}", lineno, violations)
            elif prop in ("minHeight", "height") and (
                    prop == "minHeight" or hint_near(line, _m.start())):
                check_tap_height(value, f"{prop}: {num}", lineno, violations)
        # --- Tailwind classes ---
        for num in TW_SPACING.findall(line):
            px = float(num) * 4  # Tailwind spacing unit = 0.25rem = 4px
            if not spacing_ok(px, allow_half):
                violations.append(Violation(
                    lineno, "spacing", f"Tailwind -{num} ({px:g}px)",
                    f"off the {'4px half-step' if allow_half else '8pt grid'}; "
                    f"use an even step (2=8px, 4=16px, 6=24px, 8=32px)"))
        for suffix in TW_RADIUS.findall(line):
            px = TAILWIND_RADIUS[suffix]
            if px not in RADIUS_OK:
                name = f"rounded-{suffix}" if suffix else "rounded"
                violations.append(Violation(
                    lineno, "radius", f"{name} ({px}px)",
                    "not in M3 radius set 0/4/8/12/16/20/28/32/48/999; use rounded-lg (8), "
                    "rounded-xl (12), rounded-2xl (16) or rounded-full (pill)"))
        for num in TW_DURATION.findall(line):
            check_duration(float(num), f"duration-{num}", lineno, violations)
        for _m in TW_HEIGHT.finditer(line):
            kind, num = _m.group(1), _m.group(2)
            if kind == "min-h" or hint_near(line, _m.start()):
                check_tap_height(float(num) * 4,
                                 f"Tailwind {kind}-{num} ({float(num)*4:g}px)",
                                 lineno, violations)
    # Dedupe (a CSS decl can match both scanners) and sort by line.
    seen, unique = set(), []
    for v in sorted(violations, key=lambda v: (v.line, v.rule, v.found)):
        key = (v.line, v.rule, v.found)
        if key not in seen:
            seen.add(key)
            unique.append(v)
    return unique


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Flag off-token spacing/radius/duration/easing values "
                    "in a CSS/TSX/JSX file (ui-ux-design-coding tokens).")
    parser.add_argument("file", help="path to a .css, .tsx, .jsx (or similar) file")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--allow-half", action="store_true",
                        help="allow the 4px half-step (4/12/20/28...) in spacing")
    args = parser.parse_args(argv)

    path = Path(args.file)
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        print(f"error: cannot read {path}: {exc.strerror or exc}", file=sys.stderr)
        return 2

    violations = lint(text, allow_half=args.allow_half)
    if args.json:
        print(json.dumps({"file": str(path),
                          "violations": [v.as_dict() for v in violations],
                          "count": len(violations)}, indent=2))
    elif violations:
        print(f"{path}: {len(violations)} off-token value(s)")
        for v in violations:
            print(v)
    else:
        print(f"{path}: clean — spacing/radius/duration on token scale, no sub-44px interactive heights.")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
