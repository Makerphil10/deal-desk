#!/usr/bin/env python3
"""Baut aus index.html (Artifact-Quelle, nutzt CDN + Google Fonts) eine eigenständige
Hosting-Version in dist/index.html: Phaser und Schriften lokal, vollständiges HTML-Dokument.
Aufruf:  python3 tools/build.py   (danach optional:  python3 tools/build.py --zip)
"""
import pathlib, re, sys, zipfile

root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'index.html').read_text(encoding='utf-8')

# CDN -> lokal
src = re.sub(r'<script src="https://cdnjs\.cloudflare\.com/ajax/libs/phaser/[^"]+"></script>',
             '<script src="vendor/phaser-3.80.1.min.js"></script>', src)
src = re.sub(r'<link rel="preconnect"[^>]*>\n?', '', src)
src = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^"]*">',
             '<link rel="stylesheet" href="fonts/fonts.css">', src)

head, body = src.split('<div id="game"></div>', 1)
doc = ('<!doctype html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
       '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
       '<meta name="description" content="Kleingedrucktes // Deal-Desk – ein Finanzbildungs-Spiel für Jugendliche.">\n'
       + head.strip() + '\n</head>\n<body>\n<div id="game"></div>' + body + '\n</body>\n</html>\n')
out = root / 'dist' / 'index.html'
out.write_text(doc, encoding='utf-8')
print('geschrieben:', out)

if '--zip' in sys.argv:
    z = root / 'deal-desk-web.zip'
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
        for f in (root / 'dist').rglob('*'):
            if f.is_file():
                zf.write(f, f.relative_to(root / 'dist'))
    print('ZIP (für itch.io o. Ä.):', z)
