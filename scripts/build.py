#!/usr/bin/env python3
"""Render all Markdown sources to styled HTML using Pandoc.

Site layout: hub homepage at the root, profile views as directories
(academia/ for now). The shared template's nav points at the academia
section; $hub$ points back at the root homepage.
"""
from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ACADEMIA = ROOT / "academia"
TEMPLATE = ROOT / "templates" / "page.html"
MATHJAX_URL = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"
SKIP = {"README.md", "AGENTS.md"}


def find_sources() -> list[Path]:
    sources = [ROOT / "index.md"]
    for name in ("index.md", "latex.md", "teaching.md", "resources.md"):
        p = ACADEMIA / name
        if p.exists():
            sources.append(p)
    for section in ("lect", "recit", "archive"):
        base = ACADEMIA / section
        if base.exists():
            sources.extend(sorted(base.rglob("index.md")))
    return [s for s in sources if s.name not in SKIP and s.exists()]


def title_of(path: Path) -> str:
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.parent.name or "Winston Cheong"


def rel_prefix(source: Path, target: Path) -> str:
    rel = os.path.relpath(target, source.parent)
    if rel == ".":
        return "./"
    return rel.replace(os.sep, "/") + "/"


def css_rel(source: Path) -> str:
    rel = os.path.relpath(ROOT / "assets" / "site.css", source.parent)
    return rel.replace(os.sep, "/")


def convert(source: Path) -> None:
    out = source.with_suffix(".html")
    # Render the body with Pandoc, then fill templates/page.html ourselves:
    # runner Pandoc versions differ in how --template paths resolve.
    cmd = [
        "pandoc",
        str(source),
        "--from=gfm",
        "--to=html5",
        "--section-divs",
        f"--mathjax={MATHJAX_URL}",
    ]
    body = subprocess.run(cmd, check=True, cwd=ROOT, capture_output=True, text=True).stdout
    html = TEMPLATE.read_text(encoding="utf-8")
    html = html.replace("$if(title)$$title$$else$Winston Cheong$endif$", title_of(source))
    html = html.replace(
        '$for(css)$<link rel="stylesheet" href="$css$">\n  $endfor$',
        f'<link rel="stylesheet" href="{css_rel(source)}">',
    )
    html = html.replace(
        "$if(math)$\n  $math$\n  $endif$",
        f'<script defer src="{MATHJAX_URL}"></script>',
    )
    html = html.replace("$root$", rel_prefix(source, ACADEMIA))
    html = html.replace("$hub$", rel_prefix(source, ROOT))
    html = html.replace("$body$", body)
    out.write_text(html, encoding="utf-8")
    print(f"rendered {source.relative_to(ROOT)} -> {out.relative_to(ROOT)}")


def main() -> int:
    sources = find_sources()
    if not sources:
        print("no markdown sources found", file=sys.stderr)
        return 1
    for source in sources:
        convert(source)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
