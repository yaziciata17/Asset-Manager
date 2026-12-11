# -*- coding: utf-8 -*-
"""After vite build: create the Turkish entry page dist/public/tr/index.html.

Usage: python3 scripts/make_tr.py dist/public
The Turkish text itself is applied in the browser by public/i18n.js;
this page gives /tr/ its own language, title, description and canonical URL for search engines.
"""
import html
import pathlib
import re
import sys

BASE = "https://magneticsurgeryturkiye.com"
TITLE = "Manyetik Cerrahi Eğitim Merkezi Türkiye | MagDI Sertifikası – GT Metabolic Solutions"
DESC = ("Dikişsiz manyetik kompresyon anastomozu (MAG-01–MAG-06, MagDI) için Türkiye'deki resmi "
        "GT Metabolic Solutions eğitim ve sertifikasyon merkezi; Cerrahpaşa Üniversitesi ile ortak akreditasyonlu.")
H1 = "GT Metabolic Solutions Eğitim Merkezi Türkiye – Manyetik Cerrahi"


def main():
    out = pathlib.Path(sys.argv[1])
    h = (out / "index.html").read_text(encoding="utf-8")
    e = lambda s: html.escape(s, quote=True)  # noqa: E731
    h = re.sub(r'<html lang="[^"]*"', '<html lang="tr"', h, count=1)
    h = re.sub(r"<title>.*?</title>", "<title>" + e(TITLE) + "</title>", h, count=1, flags=re.S)
    for attr, key, val in (("name", "description", DESC), ("property", "og:title", TITLE),
                           ("property", "og:description", DESC), ("name", "twitter:title", TITLE),
                           ("name", "twitter:description", DESC), ("property", "og:url", BASE + "/tr/")):
        h = re.sub(r'(<meta ' + attr + '="' + re.escape(key) + r'" content=")[^"]*(")',
                   lambda m: m.group(1) + e(val) + m.group(2), h, count=1)
    h = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r"\g<1>" + BASE + r"/tr/\g<2>", h, count=1)
    h = re.sub(r"<noscript>.*?</noscript>",
               "<noscript>\n      <h1>" + e(H1) + "</h1>\n      <p>" + e(DESC) + "</p>\n    </noscript>",
               h, count=1, flags=re.S)
    (out / "tr").mkdir(exist_ok=True)
    (out / "tr" / "index.html").write_text(h, encoding="utf-8")
    print("wrote", out / "tr" / "index.html")


if __name__ == "__main__":
    main()
