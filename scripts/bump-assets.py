#!/usr/bin/env python3
"""Stamp css/js links in index.html with a hash of their contents.

Versioning these by hand is easy to forget, and a stale stylesheet against new
markup breaks the page in ways that look like a layout bug. Run this after
editing css/style.css or js/main.js, before committing.
"""
import hashlib
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
html_path = root / "index.html"
html = html_path.read_text(encoding="utf-8")

assets = {"css/style.css": None, "js/main.js": None}
for name in assets:
    path = root / name
    if not path.exists():
        sys.exit(f"missing asset: {name}")
    assets[name] = hashlib.sha256(path.read_bytes()).hexdigest()[:8]

changed = []
for name, digest in assets.items():
    pattern = re.compile(re.escape(name) + r"\?v=[A-Za-z0-9]+")
    new_html, count = pattern.subn(f"{name}?v={digest}", html)
    if not count:
        sys.exit(f"no versioned reference to {name} found in index.html")
    if new_html != html:
        changed.append(f"{name} -> v={digest}")
    html = new_html

html_path.write_text(html, encoding="utf-8")
print("\n".join(changed) if changed else "already up to date")
