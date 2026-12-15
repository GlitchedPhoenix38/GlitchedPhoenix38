#!/usr/bin/env python3
"""Validate SVG XML, local README image links, motion fallbacks and asset budget."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from refresh_activity import validate, render, summary, DATA, ART, SUMMARY, STATIC_ART, STATIC_STYLE
import json

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text()
static_readme = (root / "STATIC.md").read_text()
static_paths = set(re.findall(r'(?:src|srcset)="(\./[^"]+)"', static_readme))
assert len(static_paths) == 12 and all("/static/" in p or p.endswith("-static.svg") for p in static_paths)
paths = set(re.findall(r'(?:src|srcset)="(\./[^"]+)"', readme))
assert len(paths) == 24 and static_paths.issubset(paths)
total = 0
for path in sorted(paths):
    f = (root/path).resolve()
    assert f.is_relative_to(root) and f.is_file(), path
    total += f.stat().st_size
    if f.suffix == ".svg":
        x = ET.parse(f).getroot()
        assert x.tag == "{http://www.w3.org/2000/svg}svg"
        assert x.get("viewBox"), path
        s = f.read_text()
        assert "<script" not in s.lower() and "<foreignObject" not in s
        assert not re.search(r'\b(?:href|src)\s*=\s*["\'](?:https?:|//)',s,re.I)
        if "@keyframes" in s:
            assert "prefers-reduced-motion" in s, path
        ids = {e.get("id") for e in x.iter() if e.get("id")}
        internal = set(re.findall(r'url\(#([^)]*)\)', s)) | set(re.findall(r'(?:xlink:)?href="#([^"]+)"', s))
        assert internal.issubset(ids), path
for f in sorted(list((root/"assets").rglob("*.svg")) + list((root/"previews").rglob("*.svg"))):
    ET.parse(f)
snapshot = json.loads(DATA.read_text())
validate(snapshot)
assert ART.read_text() == render(snapshot), "Regenerate activity art with --offline"
assert SUMMARY.read_text() == summary(snapshot), "Regenerate activity summary with --offline"
assert STATIC_ART.read_text() == ART.read_text().replace("</svg>", STATIC_STYLE + "</svg>")
for p in sorted((root/"assets/static").glob("*.svg")):
    assert p.read_text() == (root/"assets/ultimate"/p.name).read_text().replace("</svg>", STATIC_STYLE + "</svg>"), p
assert (root/"STATIC.md").is_file()
assert total < 2_000_000, total
print(f"{len(paths)} local README assets; {total:,} bytes including all alternate hero variants")
print("SVG XML, references, reduced-motion definitions and snapshot consistency passed.")
