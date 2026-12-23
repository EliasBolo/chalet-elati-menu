#!/usr/bin/env python3
"""
Generate the print-ready ISO A4 (210 x 297 mm) Chalet Elati — Limited Christmas Menu PDF.

- Menu data is read directly from src/data/menu.ts (single source of truth with the web app).
- HTML/CSS is rendered with headless Google Chrome (--print-to-pdf), full-bleed dark background.
- Fonts (EB Garamond, Manrope, Greek subsets) and the official logo are embedded as base64.
- 6 pages = 3 double-sided A4 sheets.

Usage:  python3 print/generate_menu_pdf.py [--lang el|en]

  --lang el (default) -> print/chalet-elati-menu-a4.pdf
  --lang en           -> print/chalet-elati-menu-a4-en.pdf
"""
from __future__ import annotations

import argparse
import base64
import html
import io
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import qrcode
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PRINT_DIR = ROOT / "print"
MENU_TS = ROOT / "src" / "data" / "menu.ts"
LOGO = ROOT / "public" / "logo.webp"

DIGITAL_MENU_URL = "https://chalet-elati-menu.netlify.app"
LANG = "el"

# Fixed (non-menu) copy per language. Greek strings are identical to the original edition.
UI = {
    "el": {
        "cover_sub": "Περιορισμένο Χριστουγεννιάτικο Μενού",
        "footer_place": "Ελάτη Αρκαδίας",
        "snacks_sweets": "Snacks & Γλυκά",
        "qr_title": "Ψηφιακό Μενού",
        "qr_sub": "Digital Menu · Σκανάρετε",
        "thanks": "Καλές Γιορτές!",
        "tax": "Οι τιμές περιλαμβάνουν όλους τους νόμιμους φόρους.",
    },
    "en": {
        "cover_sub": "Seasonal Tasting &amp; Drinks",
        "footer_place": "Elati &nbsp;·&nbsp; Arcadia",
        "snacks_sweets": "Snacks & Desserts",
        "qr_title": "Digital Menu",
        "qr_sub": "Scan for Menu",
        "thanks": "Happy Holidays!",
        "tax": "All prices include applicable taxes.",
    },
}

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
NEXT_MEDIA = ROOT / ".next" / "static" / "media"

STAR = ('<svg class="star" viewBox="0 0 24 24" aria-hidden="true">'
        '<path d="M12 2L14.2 9.8L22 12L14.2 14.2L12 22L9.8 14.2L2 12L9.8 9.8L12 2Z" fill="currentColor"/></svg>')


# ---------------------------------------------------------------- data
def load_menu() -> list[dict]:
    """Load MENU_CATEGORIES from src/data/menu.ts via Node's TypeScript stripping."""
    js = ("import(process.argv[1]).then(m => process.stdout.write(JSON.stringify(m.MENU_CATEGORIES)))")
    res = subprocess.run(
        ["node", "--no-warnings", "--experimental-strip-types", "-e", js, MENU_TS.as_uri()],
        capture_output=True, text=True, check=True,
    )
    return json.loads(res.stdout)


def find_sub(cats, sub_id):
    for c in cats:
        for s in c["subcategories"]:
            if s["id"] == sub_id:
                return c, s
    raise KeyError(sub_id)


def find_cat(cats, cat_id):
    return next(c for c in cats if c["id"] == cat_id)


# ---------------------------------------------------------------- assets
def b64(data: bytes) -> str:
    return base64.b64encode(data).decode("ascii")


def font_faces() -> str:
    """Embed the exact fonts used by the web app (Next.js google-font files incl. Greek subsets)
    when available, otherwise the system variable TTFs (which also contain Greek)."""
    faces = []
    used = []
    if NEXT_MEDIA.exists():
        for css in (ROOT / ".next" / "static" / "css").glob("*.css"):
            text = css.read_text()
            for m in re.finditer(r"@font-face\s*\{[^}]*\}", text):
                block = m.group(0)
                fam = re.search(r"font-family:\s*'([^']+)'", block)
                if not fam or "Fallback" in fam.group(1):
                    continue
                if fam.group(1) not in ("EB Garamond", "Manrope"):
                    continue
                block = re.sub(r"url\((?:\.\./media/)?([^)]+\.woff2)\)",
                               lambda u: "url(data:font/woff2;base64," + b64((NEXT_MEDIA / Path(u.group(1)).name).read_bytes()) + ")",
                               block)
                block = block.replace(f"'{fam.group(1)}'", f"'{fam.group(1)} Embedded'")
                faces.append(block)
                used.append(fam.group(1))
    if faces:
        print("Embedded Next.js web fonts:", sorted(set(used)), f"({len(faces)} faces)")
        return "\n".join(faces)
    return static_fonts()
    print("Using system variable fonts")
    specs = [
        ("EB Garamond Embedded", FONT_DIR / "EB Garamond/EBGaramond-VariableFont_wght.ttf", "normal"),
        ("EB Garamond Embedded", FONT_DIR / "EB Garamond/EBGaramond-Italic-VariableFont_wght.ttf", "italic"),
        ("Manrope Embedded", FONT_DIR / "Manrope/Manrope-VariableFont_wght.ttf", "normal"),
    ]
    for fam, path, style in specs:
        faces.append(f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{b64(path.read_bytes())}) format('truetype');"
                     f"font-weight:200 800;font-style:{style};}}")
    return "\n".join(faces)


def logo_uri() -> str:
    return "data:image/webp;base64," + b64(LOGO.read_bytes())


def qr_uri(url: str) -> str:
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=20, border=3)
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="#0c0c0b", back_color="#f8f5ee").convert("RGB")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return "data:image/png;base64," + b64(buf.getvalue())



def static_fonts() -> str:
    """Instantiate static weights from the variable TTFs so the PDF embeds real
    TrueType outlines at the intended weights (variable defaults: Manrope = ExtraLight 200)."""
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    out = PRINT_DIR / "fonts"
    out.mkdir(exist_ok=True)
    specs = [
        ("EB Garamond Embedded", FONT_DIR / "EB Garamond/EBGaramond-VariableFont_wght.ttf", "normal", [400, 500, 600]),
        ("EB Garamond Embedded", FONT_DIR / "EB Garamond/EBGaramond-Italic-VariableFont_wght.ttf", "italic", [400, 500]),
        ("Manrope Embedded", FONT_DIR / "Manrope/Manrope-VariableFont_wght.ttf", "normal", [300, 400, 500, 600]),
    ]
    faces = []
    for fam, src, style, weights in specs:
        for w in weights:
            dst = out / f"{src.stem}-{style}-{w}.ttf"
            if not dst.exists():
                f = TTFont(str(src))
                instancer.instantiateVariableFont(f, {"wght": w}, inplace=True, updateFontNames=True)
                f.save(str(dst))
            faces.append(f"@font-face{{font-family:'{fam}';src:url(data:font/ttf;base64,{b64(dst.read_bytes())}) format('truetype');"
                         f"font-weight:{w};font-style:{style};}}")
    return "\n".join(faces)


# ---------------------------------------------------------------- html pieces
def e(s: str) -> str:
    return html.escape(s, quote=True)


def divider(width="46mm") -> str:
    return f'<div class="divider" style="width:{width}"><span></span>{STAR}<span></span></div>'


def item_html(it: dict) -> str:
    desc = it.get("description", {}).get(LANG)
    d = f'<p class="desc">{e(desc)}</p>' if desc else ""
    return (f'<li class="item"><div class="txt"><p class="name">{e(it["name"][LANG])}</p>{d}</div>'
            f'<span class="price">{e(it["price"])}</span></li>')


def card(sub: dict) -> str:
    items = "".join(item_html(i) for i in sub["items"])
    note = sub.get("note", {}).get(LANG)
    n = f'<p class="note">{e(note)}</p>' if note else ""
    return f'<div class="card"><h3>{e(sub["title"][LANG])}</h3><ul>{items}</ul>{n}</div>'


def cat_header(title: str, extra: str = "") -> str:
    return f'<div class="cat {extra}"><h2>{e(title)}</h2><span class="spark">{STAR}</span></div>'


def frame() -> str:
    return '<div class="frame-outer"></div><div class="frame-inner"></div>'


def interior(num: int, body: str, logo: str, cls: str = "") -> str:
    return f'''<section class="page interior {cls}">
  {frame()}
  <header class="top"><img class="mini-logo" src="{logo}" alt="Chalet Elati"><span class="top-label">Limited Christmas Menu</span></header>
  <div class="content">{body}</div>
  <footer class="bottom"><span>chalet-elati.gr</span><span class="pageno">{num:02d}</span><span>{UI[LANG]["footer_place"]}</span></footer>
</section>'''


CSS = r"""
@page { size: A4 portrait; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: #0c0c0b; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'Manrope Embedded', Manrope, sans-serif; color: #f4f1ea; font-feature-settings: "kern" 1; }
.serif { font-family: 'EB Garamond Embedded', 'EB Garamond', Georgia, serif; }

.page { position: relative; width: 210mm; height: 297mm; overflow: hidden; background: #0c0c0b;
        page-break-after: always; break-after: page; }
.page:last-child { page-break-after: auto; break-after: auto; }

.frame-outer { position: absolute; inset: 7mm; border: 0.35mm solid rgba(200,169,106,0.85); pointer-events: none; }
.frame-inner { position: absolute; inset: 9mm; border: 0.15mm solid rgba(200,169,106,0.40); pointer-events: none; }

.star { width: 3.2mm; height: 3.2mm; color: #c8a96a; flex: none; }
.divider { display: flex; align-items: center; gap: 3mm; margin-left: auto; margin-right: auto; }
.divider span { flex: 1; height: 0.2mm; }
.divider span:first-child { background: linear-gradient(to right, transparent, rgba(200,169,106,0.75)); }
.divider span:last-child { background: linear-gradient(to left, transparent, rgba(200,169,106,0.75)); }

/* ---------- cover ---------- */
.glow { position: absolute; inset: 0; background: radial-gradient(ellipse 75% 45% at 50% 38%, rgba(200,169,106,0.11) 0%, rgba(200,169,106,0.03) 55%, transparent 80%); }
.cover-inner { position: absolute; inset: 9mm; display: flex; flex-direction: column; align-items: center; text-align: center; }
.eyebrow { font-size: 3.3mm; letter-spacing: 0.42em; color: #9e978b; text-transform: uppercase; font-weight: 500; }
.cover .eyebrow.top-eye { margin-top: 22mm; }
.cover-logo { width: 112mm; height: auto; margin-top: 46mm; }
.cover .divider { margin-top: 12mm; }
.badge { margin-top: 9mm; display: inline-block; border: 0.25mm solid rgba(200,169,106,0.32); background: rgba(21,20,18,0.8);
         border-radius: 99mm; padding: 2.2mm 7mm; font-size: 3.5mm; font-weight: 500; letter-spacing: 0.26em; color: #e3cc99; text-transform: uppercase; }
.cover-el { margin-top: 6mm; font-family: 'EB Garamond Embedded', serif; font-style: italic; font-size: 6.2mm; color: #9e978b; letter-spacing: 0.04em; }
.stars-row { margin-top: 26mm; display: flex; gap: 7mm; align-items: center; color: rgba(200,169,106,0.55); }
.stars-row .star { width: 2.2mm; height: 2.2mm; }
.stars-row .star.big { width: 3.4mm; height: 3.4mm; color: #c8a96a; }
.cover-foot { margin-top: auto; margin-bottom: 16mm; display: flex; flex-direction: column; align-items: center; gap: 3mm; }
.cover-foot .rule { width: 22mm; height: 0.2mm; background: rgba(200,169,106,0.6); }
.site { font-size: 3.4mm; letter-spacing: 0.2em; color: rgba(227,204,153,0.9); }

/* ---------- interior ---------- */
.top { position: absolute; top: 15mm; left: 20mm; right: 20mm; display: flex; align-items: center; justify-content: space-between;
       padding-bottom: 3.5mm; border-bottom: 0.15mm solid rgba(244,241,234,0.08); }
.mini-logo { height: 11mm; width: auto; }
.top-label { font-size: 2.7mm; letter-spacing: 0.28em; text-transform: uppercase; color: #e3cc99; font-weight: 500; }
.content { position: absolute; top: 36mm; left: 20mm; right: 20mm; bottom: 22mm; display: flex; flex-direction: column; }

.cat { display: flex; align-items: baseline; justify-content: space-between; border-bottom: 0.25mm solid rgba(200,169,106,0.26); padding-bottom: 3mm; }
.cat h2 { font-family: 'EB Garamond Embedded', serif; font-weight: 500; font-size: 10.5mm; line-height: 1.1; letter-spacing: 0.02em; color: #f4f1ea; }
.cat .spark { color: rgba(200,169,106,0.75); font-size: 3.6mm; }
.cat.second { margin-top: 9mm; }

.cards { display: flex; flex-direction: column; gap: 5.5mm; margin-top: 6mm; }
.card { border-radius: 4mm; border: 0.2mm solid rgba(244,241,234,0.07); background: #151412; padding: 5mm 7mm 5mm; break-inside: avoid; }
.card h3 { font-size: 3.3mm; font-weight: 600; letter-spacing: 0.24em; text-transform: uppercase; color: #c8a96a; margin-bottom: 2.5mm; }
.card ul { list-style: none; }
.item { display: flex; align-items: baseline; justify-content: space-between; gap: 6mm; padding: 3mm 0; border-top: 0.15mm solid rgba(244,241,234,0.07); }
.item:first-child { border-top: none; padding-top: 1mm; }
.item:last-child { padding-bottom: 1mm; }
.txt { flex: 1; min-width: 0; }
.name { font-size: 4.6mm; line-height: 1.35; font-weight: 500; color: #f4f1ea; }
.desc { margin-top: 0.8mm; font-size: 3.6mm; line-height: 1.5; font-weight: 300; color: #9e978b; }
.price { flex: none; text-align: right; font-size: 4.5mm; font-weight: 500; letter-spacing: 0.01em; color: #e3cc99;
         font-variant-numeric: tabular-nums; font-feature-settings: "tnum" 1; white-space: nowrap; }
.note { margin-top: 3mm; border-top: 0.15mm solid rgba(200,169,106,0.18); padding-top: 3mm;
        font-family: 'EB Garamond Embedded', serif; font-style: italic; font-size: 4mm; line-height: 1.5; color: #9e978b; }


.spark .star { width: 3.6mm; height: 3.6mm; color: rgba(200,169,106,0.8); }
.spark { display: inline-flex; align-items: center; }

/* page 2: single column, tightened rhythm so all four groups incl. tea fit */
.compact .cards { gap: 3.2mm; margin-top: 4.5mm; }
.compact .card { padding: 3mm 7mm 3mm; }
.compact .card h3 { margin-bottom: 1.2mm; }
.compact .item { padding: 1.5mm 0; }
.compact .name { line-height: 1.3; }
.compact .desc { margin-top: 0.3mm; line-height: 1.4; }

/* page 3: tighter so the grill note stays clear of the footer */
.dense .cards { gap: 3.8mm; margin-top: 5mm; }
.dense .card { padding: 3.6mm 7mm 3.4mm; }
.dense .card h3 { margin-bottom: 1.6mm; }
.dense .item { padding: 2.1mm 0; }
.dense .note { margin-top: 2.2mm; padding-top: 2.2mm; }

/* pages 4 & 5: distribute the sections evenly down the sheet (no large empty bottom) */
.spread .content { justify-content: space-between; }
.spread .cards { margin-top: 0; gap: 6mm; }
.spread .content > .cat + .cards, .spread .content > .cards + .cat { margin-top: 6mm; }
.spread .card { padding: 5mm 7.5mm 5mm; }
.spread .card h3 { margin-bottom: 3mm; font-size: 3.4mm; }
.spread .item { padding: 3.2mm 0; }
.spread .name { font-size: 4.8mm; }
.spread .price { font-size: 4.7mm; }

.bottom { position: absolute; bottom: 13.5mm; left: 20mm; right: 20mm; display: flex; align-items: center; justify-content: space-between;
          padding-top: 3mm; border-top: 0.15mm solid rgba(244,241,234,0.07); font-size: 2.7mm; letter-spacing: 0.2em; color: #9e978b; text-transform: uppercase; }
.pageno { font-family: 'EB Garamond Embedded', serif; font-size: 3.8mm; letter-spacing: 0.2em; color: #c8a96a; }

/* ---------- back cover ---------- */
.back-logo { width: 70mm; height: auto; margin-top: 34mm; opacity: 0.95; }
.back .divider { margin-top: 9mm; }
.qr-wrap { margin-top: 14mm; padding: 2.2mm; border: 0.4mm solid #c8a96a; border-radius: 4mm; background: #f8f5ee; }
.qr-wrap img { display: block; width: 62mm; height: 62mm; }
.qr-title { margin-top: 8mm; font-family: 'EB Garamond Embedded', serif; font-size: 7.5mm; color: #f4f1ea; }
.qr-sub { margin-top: 1.5mm; font-size: 3.2mm; letter-spacing: 0.3em; text-transform: uppercase; color: #e3cc99; font-weight: 500; }
.qr-url { margin-top: 3mm; font-size: 3mm; letter-spacing: 0.06em; color: #9e978b; }
.thanks { margin-top: 16mm; font-family: 'EB Garamond Embedded', serif; font-style: italic; font-size: 6mm; color: #e3cc99; }
.tax { font-size: 2.9mm; color: #9e978b; letter-spacing: 0.02em; }
"""


def build_html(cats: list[dict]) -> str:
    logo = logo_uri()
    coffee = find_cat(cats, "coffee-drinks")
    food = find_cat(cats, "food")
    sweets = find_cat(cats, "sweets")
    wines = find_cat(cats, "wines-spirits")
    food_main = [s for s in food["subcategories"] if s["id"] != "snacks"]
    snacks = [s for s in food["subcategories"] if s["id"] == "snacks"]

    t = UI[LANG]
    cover = f'''<section class="page cover">
  <div class="glow"></div>{frame()}
  <div class="cover-inner">
    <p class="eyebrow top-eye">ELATI &nbsp;·&nbsp; ARCADIA</p>
    <img class="cover-logo" src="{logo}" alt="Chalet Elati">
    {divider("70mm")}
    <span class="badge">Limited Christmas Menu</span>
    <p class="cover-el">{t["cover_sub"]}</p>
    <div class="stars-row">{STAR}{STAR.replace('class="star"', 'class="star big"')}{STAR}</div>
    <div class="cover-foot"><span class="rule"></span><span class="site">chalet-elati.gr</span></div>
  </div>
</section>'''

    subs = {s["id"]: s for s in coffee["subcategories"]}
    p2 = interior(2, cat_header(coffee["title"][LANG]) + '<div class="cards">' + "".join(card(s) for s in coffee["subcategories"]) + "</div>", logo, cls="compact")
    p3 = interior(3, cat_header(food["title"][LANG]) + '<div class="cards">' + "".join(card(s) for s in food_main) + "</div>", logo, cls="dense")
    p4 = interior(4, cat_header(t["snacks_sweets"]) + '<div class="cards">' + "".join(card(s) for s in snacks) + "</div>"
                  + cat_header(sweets["title"][LANG]).replace('class="cat"', 'class="cat second"')
                  + '<div class="cards">' + "".join(card(s) for s in sweets["subcategories"]) + "</div>", logo, cls="spread")
    p5 = interior(5, cat_header(wines["title"][LANG]) + '<div class="cards">' + "".join(card(s) for s in wines["subcategories"]) + "</div>", logo, cls="spread")

    back = f'''<section class="page back">
  <div class="glow"></div>{frame()}
  <div class="cover-inner">
    <img class="back-logo" src="{logo}" alt="Chalet Elati">
    {divider("56mm")}
    <div class="qr-wrap"><img src="{qr_uri(DIGITAL_MENU_URL)}" alt="QR"></div>
    <p class="qr-title">{t["qr_title"]}</p>
    <p class="qr-sub">{t["qr_sub"]}</p>
    <p class="qr-url">{DIGITAL_MENU_URL.replace("https://", "")}</p>
    <p class="thanks">{t["thanks"]}</p>
    <div class="cover-foot"><p class="tax">{t["tax"]}</p><span class="rule"></span><span class="site">chalet-elati.gr</span></div>
  </div>
</section>'''

    return f'''<!doctype html>
<html lang="{LANG}"><head><meta charset="utf-8"><title>Chalet Elati — Limited Christmas Menu (A4)</title>
<style>
{font_faces()}
{CSS}
</style></head><body>
{cover}
{p2}
{p3}
{p4}
{p5}
{back}
</body></html>'''


def main():
    global LANG
    ap = argparse.ArgumentParser(description="Generate the print-ready A4 Chalet Elati menu PDF.")
    ap.add_argument("--lang", choices=["el", "en"], default="el")
    args = ap.parse_args()
    LANG = args.lang
    out_pdf = PRINT_DIR / ("chalet-elati-menu-a4.pdf" if LANG == "el" else f"chalet-elati-menu-a4-{LANG}.pdf")
    out_html = PRINT_DIR / ("menu-a4.html" if LANG == "el" else f"menu-a4-{LANG}.html")
    PRINT_DIR.mkdir(parents=True, exist_ok=True)
    cats = load_menu()
    out_html.write_text(build_html(cats), encoding="utf-8")
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-sandbox", "--no-pdf-header-footer",
                    "--run-all-compositor-stages-before-draw", "--virtual-time-budget=5000",
                    f"--print-to-pdf={out_pdf}", out_html.as_uri()], check=True, capture_output=True)
    print("Wrote", out_pdf)


if __name__ == "__main__":
    main()
