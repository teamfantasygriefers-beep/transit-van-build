#!/usr/bin/env python3
"""Build index.html for GitHub Pages from transit-bed.html.

    python3 tools/build_site.py

transit-bed.html is authored as a claude.ai artifact body (no doctype or <head>). This wraps it
in a full document, the same way serve.py does, and points the two CDN script tags at the
vendored three.js r128 with relative paths, so the site works under /transit-van-build/.
Run it after every change to transit-bed.html and commit index.html with it.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CDN = {
    "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js": "vendor/three-r128/three.min.js",
    "https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js": "vendor/three-r128/OrbitControls.js",
}
HEAD = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="description" content="Interactive 3D model and build guide for a 2022 Ford Transit 148 low-roof camper conversion.">\n')

html = open(os.path.join(ROOT, "transit-bed.html"), encoding="utf-8").read()
for cdn, local in CDN.items():
    html = html.replace(cdn, local)
cut = html.find("<div")
html = HEAD + html[:cut] + "\n</head>\n<body>\n" + html[cut:] + "\n</body>\n</html>\n"
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(html)
print("wrote index.html,", len(html), "bytes")
