#!/usr/bin/env python3
"""Regenerasi index.html (situs statis) dari site.html (sumber halaman).

Jalankan dari folder ini:  python build.py
Hanya site.html yang perlu diedit; index.html adalah hasil build.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
frag = (ROOT / "site.html").read_text(encoding="utf-8")
marker = '<a class="skip"'
if marker not in frag:
    raise SystemExit("site.html tidak memuat penanda konten.")
i = frag.index(marker)
head = frag[:i].rstrip()
body = frag[i:]

favicon = (
    "data:image/svg+xml,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
    "%3Crect width='64' height='64' fill='%23145b4d'/%3E"
    "%3Ctext x='32' y='42' font-family='Georgia,serif' font-size='28' "
    "fill='%23ffffff' text-anchor='middle'%3EN%3C/text%3E%3C/svg%3E"
)

html = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Portofolio profesional Najmi Azalia Ubaedilah — mikrobiologi pengujian, analis laboratorium, dan quality control.">
<meta name="theme-color" content="#f2f4f1">
<link rel="icon" href="{favicon}">
{head}
</head>
<body>
{body}
</body>
</html>
"""
(ROOT / "index.html").write_text(html, encoding="utf-8")
print(f"index.html ditulis ({len(html):,} karakter).")
