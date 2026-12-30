#!/usr/bin/env python3
"""Revisa que las páginas (index.html, en/index.html, pt/index.html) no carguen nada
de terceros: sin CDN, sin rastreadores, sin cookies, sin fuentes remotas, sin iframes.
Los enlaces <a href> a otros sitios sí se permiten (un toque los abre)."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ["index.html", "en/index.html", "pt/index.html"]
bad = []
for page in PAGES:
    f = ROOT / page
    if not f.exists():
        bad.append(f"{page}: falta"); continue
    html = f.read_text(encoding="utf-8")
    pre = len(bad)
    # recursos que el navegador descarga solo: src=, <link href>, url(), @import
    for m in re.finditer(r'\b(?:src|srcset|poster|data)\s*=\s*"([^"]+)"', html):
        if re.match(r"\s*(https?:)?//", m.group(1)):
            bad.append(f"recurso remoto: {m.group(0)}")
    for m in re.finditer(r"<link\b[^>]*>", html):
        tag = m.group(0)
        if re.search(r'rel="(?:stylesheet|preload|preconnect|dns-prefetch|modulepreload|icon)"', tag) and re.search(r'href="(https?:)?//', tag):
            bad.append(f"link remoto: {tag}")
    for m in re.finditer(r"url\(\s*['\"]?((https?:)?//[^)'\"]+)", html):
        bad.append(f"url() remota: {m.group(1)}")
    if re.search(r"@import", html):
        bad.append("@import encontrado")
    for w in ["google-analytics", "googletagmanager", "gtag(", "plausible", "fbq(", "hotjar", "segment.com",
            "document.cookie", "localStorage", "fonts.googleapis", "fonts.gstatic", "cdn.", "unpkg", "jsdelivr"]:
        if w in html:
            bad.append(f"palabra prohibida: {w}")
    if re.search(r"<(iframe|embed|object|audio|video)\b", html):
        bad.append("iframe/medio incrustado")
    bad[pre:] = [f"{page}: {b}" for b in bad[pre:]]
for b in bad:
    print(b)
print(f"ok: {len(PAGES)} páginas sin CDN, rastreadores, cookies ni fuentes remotas" if not bad else f"{len(bad)} problema(s)")
sys.exit(1 if bad else 0)
