#!/usr/bin/env python3
"""Reproduce static versions of hand-authored artwork; generated data handled by refresh_activity.py."""
from pathlib import Path
from xml.etree import ElementTree as ET
ROOT = Path(__file__).resolve().parents[1]
STYLE = "<style> *{animation:none!important;transition:none!important}.light,.transfer,.route{display:none!important} </style>"
NAMES = ["hero-mobile-dark.svg","hero-mobile-light.svg","hero-dark.svg","hero-light.svg","meridian.svg","sound.svg","cursor.svg","film.svg","voice.svg","techpicks.svg","toolkit.svg"]
for name in NAMES:
    original = ROOT / "assets/ultimate" / name
    target = ROOT / "assets/static" / name
    content = original.read_text().replace("</svg>", STYLE + "</svg>")
    ET.fromstring(content)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists() or target.read_text() != content:
        target.write_text(content, encoding="utf-8")
