"""Render or verify one checkout. Python 3.10+, standard library only."""

import argparse
import json
import re
from html import escape
from pathlib import Path
from xml.etree import ElementTree as ET


def svg(w, h, title, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">\n<title>{escape(title)}</title>\n{body}\n</svg>\n'


def banner(spec, logo, dark):
    name, tag = spec["name"], spec["subtitle"]
    ink, accent, bright = spec["ink"], spec["primary"], spec["bright"]
    bg, fg, decor = (ink, "#ffffff", bright) if dark else ("#f8fafc", ink, accent)
    bars = "".join(
        f'<rect x="{846 + 14 * i}" y="{134 - h}" width="7" height="{h * 2}" rx="3.5"/>'
        for i, h in enumerate(spec["signal"])
    )
    size = min(86, int(895 / len(name)))
    return svg(
        1200,
        268,
        f"{name} · {tag}",
        f"""
<defs><pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{decor}" opacity=".18"/></pattern></defs>
<rect width="1200" height="268" fill="{bg}" rx="24"/>
<rect width="1200" height="268" fill="url(#dots)" rx="24"/>
<rect x="70" y="50" width="168" height="168" rx="39" fill="{decor}" opacity=".42"/>
<g transform="translate(74 54) scale(5)">{logo}</g>
<g font-family="Inter,DejaVu Sans,sans-serif" fill="{fg}">
<text x="278" y="141" font-size="{size}" font-weight="700" letter-spacing="-3">{escape(name)}</text>
<text x="282" y="192" font-size="25" opacity=".83">{escape(tag)}</text>
</g>
<g fill="{decor}">{bars}</g>""",
    )


def badge(spec, label, i):
    w = 40 + 8 * len(label)
    mark = [
        "M6 8h4v3H8v2H6v4h2v2h2v3H6v-3H4v-8h2zM16 8h4v3h2v8h-2v3h-4v-3h2v-2h2v-4h-2v-2h-2z",
        "M6 8h6v6H6zM14 8h6v6h-6zM6 16h6v6H6zM14 16h6v6h-6z",
        "M10 7h6v2h3v3h2v6h-2v3h-3v2h-6v-2H7v-3H5v-6h2V9h3z",
    ][i]
    return svg(
        w,
        30,
        label,
        f"""<rect x="2" y="2" width="{w - 2}" height="28" rx="8" fill="{spec['bright']}"/>
<rect width="{w - 2}" height="28" rx="8" fill="{spec['ink']}"/>
<path transform="translate(4 -1)" fill="{spec['bright']}" d="{mark}"/>
<text x="31" y="19" font-family="DejaVu Sans Mono,monospace" font-size="13" fill="white">{escape(label)}</text>""",
    )


def run(root, check):
    assets = root / "assets"
    spec = json.loads((assets / "brand.json").read_text())
    for key in ("primary", "ink", "bright"):
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", spec[key]):
            raise ValueError(f"Invalid color for {key}")
    if not all(type(n) is int and 1 <= n <= 60 for n in spec["signal"]):
        raise ValueError("Signal heights must be integers from 1 to 60")
    if not spec["name"] or not 0 < len(spec["subtitle"]) < 38:
        raise ValueError("Supply a name and a subtitle of 1 to 37 characters")
    logo = (assets / "logo.svg").read_text()
    if ET.fromstring(logo).get("viewBox") != "0 0 32 32":
        raise ValueError("Expected a 32 by 32 icon")
    body = logo.split(">", 1)[1].split("</svg>")[0]
    files = {
        f"banner-{mode}.svg": banner(spec, body, mode == "dark")
        for mode in ("light", "dark")
    }
    if len(spec["badges"]) != 3 or len(spec["signal"]) != 20:
        raise ValueError("Expected three badges and twenty signal bars")
    for i, label in enumerate(spec["badges"]):
        files[f"badge-{i + 1}.svg"] = badge(spec, label, i)
    for name, data in files.items():
        ET.fromstring(data)
        path = assets / name
        if check:
            if data != path.read_text():
                raise ValueError(f"Outdated asset {path}")
        else:
            path.write_text(data)
    if not check:
        return
    text = (root / "README.md").read_text()
    for name in files:
        if f"assets/{name}" not in text:
            raise ValueError(f"Missing reference to {name}")
    if not spec.get("profile"):
        sections = re.findall(r"^## (.+)$", text, re.M)
        if sections != ["Features", "Installation", "Usage", "Documentation"]:
            raise ValueError(sections)
    for doc in [root / "README.md", *(root / "docs").glob("*.md")]:
        for url in re.findall(
            r'(?:\]\(|(?:src|srcset|href)=")([^)"\s]+)', doc.read_text()
        ):
            if ":" not in url and not (doc.parent / url.split("#")[0]).exists():
                raise ValueError(f"{doc} has a broken link to {url}")
    print(f"{root} passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    run(args.root, args.check)
