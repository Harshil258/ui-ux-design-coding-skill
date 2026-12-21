#!/usr/bin/env python3
"""Rebuild single-file + zip packages deterministically.

Single-file: header + SKILL.md + README.md + references/*.md alphabetical,
with <!-- path --> separators. Zip: whole skill directory.
"""
import pathlib, zipfile, sys

SKILL = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path.home() / "workspace/goals/top-notch-mobile-app-ui-ux-coding-skill-5-hour-deep-learn/files"
HEADER = """# UI/UX Design Coding Skill — single file

Paste/upload this whole file to another AI agent and tell it: follow this skill for all UI/UX and mobile app work, run the verification rubric before shipping.


---

"""

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    parts = [HEADER]
    files = [SKILL / "SKILL.md", SKILL / "README.md"] + sorted((SKILL / "references").glob("*.md"))
    for f in files:
        parts.append(f"<!-- {f.relative_to(SKILL)} -->\n\n" + f.read_text(encoding="utf-8").rstrip() + "\n\n")
    single = OUT / "ui-ux-design-coding-skill-single-file.md"
    single.write_text("".join(parts), encoding="utf-8")
    zpath = OUT / "ui-ux-design-coding-skill.zip"
    count = 0
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(SKILL.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, f"ui-ux-design-coding/{f.relative_to(SKILL)}")
                count += 1
    lines = single.read_text(encoding="utf-8").count("\n") + 1
    print(f"single-file: {lines} lines, {single.stat().st_size} bytes")
    print(f"zip: {count} entries, {zpath.stat().st_size} bytes")
    # integrity
    with zipfile.ZipFile(zpath) as z:
        bad = z.testzip()
    print("zip integrity:", "clean" if bad is None else f"BAD {bad}")
    return 0 if bad is None else 1

if __name__ == "__main__":
    sys.exit(main())
