"""Read-only checks for RSoft uniform segments with explicit optical materials."""
import re
import sys
from pathlib import Path


def blocks(source, kind):
    pattern = rf"^[ \t]*{kind}[ \t]+(\d+)[ \t]*\n(.*?)^[ \t]*end[ \t]+{kind}\b"
    for number, body in re.findall(pattern, source, re.M | re.S | re.I):
        fields = re.findall(r"^[ \t]*([\w.]+)[ \t]*=[ \t]*([^\n]+)", body, re.M)
        yield number, {key.lower(): value.strip() for key, value in fields}


def audit(source):
    materials = {}
    colors = {}
    errors = []
    for number, fields in blocks(source, "material"):
        name = fields.get("name")
        if not name or name in materials or number in materials.values():
            errors.append(f"Missing or duplicate material {number}: {name}")
        if "nr" not in fields:
            errors.append(f"{name}: check optical constants manually")
        materials[name] = number
        print(name, "nr =", fields.get("nr"), "ni =", fields.get("ni", "default"))
    background = re.search(r"(?m)^\s*background_material\s*=\s*(\S+)", source)
    if background and background[1] not in materials:
        errors.append("Undeclared background material")
    segments = list(blocks(source, "segment"))
    if not segments:
        errors.append("No explicit segments found")
    for number, fields in segments:
        name, color = fields.get("mat_name"), fields.get("color")
        print("Segment", number, name, color)
        if not name or name not in materials:
            errors.append(f"Segment {number}: unresolved material")
        if not color or colors.setdefault(name, color) != color:
            errors.append(f"Segment {number}: missing or inconsistent color")
        if any(k in fields for k in ("begin.delta", "end.delta", "begin.alpha", "end.alpha")):
            errors.append(f"Segment {number}: inspect vertex overrides")
    if len(set(colors.values())) != len(colors):
        errors.append("Different materials share a color")
    return errors


if __name__ == "__main__":
    issues = audit(Path(sys.argv[1]).read_text(encoding="utf-8-sig", errors="replace"))
    for issue in issues:
        print(issue)
    sys.exit(int(bool(issues)))
