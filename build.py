#!/usr/bin/env python3
"""Assemble index.html from sections/NN-*.html in filename order.

Each section file is a self-contained fragment (its own <style> + markup),
so a single fold can be edited without touching the others.
Run:  python3 build.py
"""
import time
from pathlib import Path

ROOT = Path(__file__).parent
VERSION = int(time.time())  # cache-bust shared CSS/JS on every build
sections = sorted((ROOT / "sections").glob("[0-9][0-9]-*.html"))

head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Adamas Tech Consulting</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="base.css?v={VERSION}">
</head>
<body>
"""
tail = f"""
<script src="app.js?v={VERSION}"></script>
</body>
</html>
"""

body = "\n".join(p.read_text() for p in sections)
(ROOT / "index.html").write_text(head + body + tail)
print(f"index.html built from {len(sections)} sections:")
for p in sections:
    print("  ", p.name)
