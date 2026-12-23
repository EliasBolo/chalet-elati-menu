#!/usr/bin/env python3
"""
Generate a print-ready A5 (148x210mm @ 300 DPI) dark-themed QR table card
for Chalet Elati — Limited Christmas Menu.

Usage:
    python3 qr/generate_qr_card.py https://chalet-elati-menu.netlify.app
    python3 qr/generate_qr_card.py https://chalet-elati-menu.netlify.app --out-dir qr
"""

import argparse
import os
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import qrcode
from qrcode.constants import ERROR_CORRECT_H

# A5 at 300 DPI (148mm x 210mm)
WIDTH = 1748
HEIGHT = 2480

# Brand Palette
BG_OBSIDIAN = (12, 12, 11)
SURFACE_CARD = (21, 20, 18)
GOLD = (200, 169, 106)
GOLD_SOFT = (227, 204, 153)
GOLD_MUTED = (118, 101, 66)
TEXT_PRIMARY = (244, 241, 234)
TEXT_MUTED = (158, 151, 139)
QR_BG = (248, 245, 238)
QR_FG = (16, 15, 14)


def load_font(candidates, size):
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def draw_star(draw, cx, cy, r_outer, r_inner, fill):
    pts = [
        (cx, cy - r_outer),
        (cx + r_inner, cy - r_inner),
        (cx + r_outer, cy),
        (cx + r_inner, cy + r_inner),
        (cx, cy + r_outer),
        (cx - r_inner, cy + r_inner),
        (cx - r_outer, cy),
        (cx - r_inner, cy - r_inner),
    ]
    draw.polygon(pts, fill=fill)


def draw_centered_text(draw, text, y, font, fill, tracking=0):
    if tracking <= 0:
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text(((WIDTH - tw) // 2, y), text, font=font, fill=fill)
        return bbox[3] - bbox[1]
    widths = [draw.textbbox((0, 0), ch, font=font)[2] for ch in text]
    total_w = sum(widths) + tracking * (len(text) - 1)
    x = (WIDTH - total_w) // 2
    max_h = 0
    for ch, w in zip(text, widths):
        bbox = draw.textbbox((0, 0), ch, font=font)
        max_h = max(max_h, bbox[3] - bbox[1])
        draw.text((x, y), ch, font=font, fill=fill)
        x += w + tracking
    return max_h


def generate_card(url: str, logo_path: Path, out_dir: Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_OBSIDIAN)
    draw = ImageDraw.Draw(img)

    # Outer & inner champagne-gold frame
    margin_outer = 82
    margin_inner = 105
    draw.rectangle(
        [margin_outer, margin_outer, WIDTH - margin_outer, HEIGHT - margin_outer],
        outline=GOLD,
        width=4,
    )
    draw.rectangle(
        [margin_inner, margin_inner, WIDTH - margin_inner, HEIGHT - margin_inner],
        outline=GOLD_MUTED,
        width=2,
    )

    # Fonts (full Greek + Latin support)
    sans_regular = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ]
    sans_bold = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    serif_regular = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    ]

    font_badge = load_font(sans_bold, 40)
    font_el = load_font(serif_regular, 60)
    font_en = load_font(sans_regular, 42)
    font_url = load_font(sans_regular, 34)
    font_loc = load_font(sans_regular, 31)

    # Top location micro-label
    draw_centered_text(draw, "ELATI  ·  ARCADIA", 172, font_loc, TEXT_MUTED, tracking=8)

    # Logo
    logo = Image.open(logo_path).convert("RGBA")
    target_w = 790
    ratio = target_w / logo.width
    target_h = int(logo.height * ratio)
    logo_resized = logo.resize((target_w, target_h), Image.Resampling.LANCZOS)
    logo_x = (WIDTH - target_w) // 2
    logo_y = 266
    img.paste(logo_resized, (logo_x, logo_y), logo_resized)

    # Gold divider with subtle festive star
    div_y = logo_y + target_h + 62
    draw.line([(WIDTH // 2 - 354, div_y), (WIDTH // 2 - 40, div_y)], fill=GOLD_MUTED, width=3)
    draw.line([(WIDTH // 2 + 40, div_y), (WIDTH // 2 + 354, div_y)], fill=GOLD_MUTED, width=3)
    draw_star(draw, WIDTH // 2, div_y, 18, 6, GOLD)

    # Badge: LIMITED CHRISTMAS MENU
    badge_y = div_y + 54
    draw_centered_text(draw, "LIMITED CHRISTMAS MENU", badge_y, font_badge, GOLD_SOFT, tracking=8)

    # QR Code (high error correction, high contrast, generous quiet zone)
    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=22,
        border=3,
    )
    qr.add_data(url)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color=QR_FG, back_color=QR_BG).convert("RGB")

    qr_size = 820
    qr_img = qr_img.resize((qr_size, qr_size), Image.Resampling.NEAREST)

    # Subtle elevated gold-bordered frame around QR
    frame_pad = 42
    frame_size = qr_size + frame_pad * 2
    frame_x = (WIDTH - frame_size) // 2
    frame_y = badge_y + 130
    draw.rounded_rectangle(
        [frame_x, frame_y, frame_x + frame_size, frame_y + frame_size],
        radius=40,
        fill=QR_BG,
        outline=GOLD,
        width=6,
    )
    img.paste(qr_img, (frame_x + frame_pad, frame_y + frame_pad))

    # Bilingual scan prompt
    prompt_y = frame_y + frame_size + 110
    draw_centered_text(draw, "Σκανάρετε για το Μενού", prompt_y, font_el, TEXT_PRIMARY)
    draw_centered_text(draw, "Scan for Menu", prompt_y + 94, font_en, GOLD_SOFT, tracking=4)

    # Subtle bottom rule & website
    footer_y = HEIGHT - 220
    draw.line([(WIDTH // 2 - 198, footer_y - 34), (WIDTH // 2 + 198, footer_y - 34)], fill=GOLD_MUTED, width=2)
    draw_centered_text(draw, "chalet-elati.gr", footer_y, font_url, TEXT_MUTED, tracking=4)

    png_path = out_dir / "chalet-elati-qr-card-a5.png"
    pdf_path = out_dir / "chalet-elati-qr-card-a5.pdf"

    img.save(png_path, "PNG", dpi=(300, 300))
    img.save(pdf_path, "PDF", resolution=300.0)
    print(f"Saved PNG: {png_path} ({WIDTH}x{HEIGHT} @ 300 DPI)")
    print(f"Saved PDF: {pdf_path} (A5 148x210mm @ 300 DPI)")


def main():
    parser = argparse.ArgumentParser(description="Generate Chalet Elati A5 QR table card.")
    parser.add_argument("url", help="Live URL of the digital menu (e.g. https://chalet-elati-menu.netlify.app)")
    parser.add_argument("--out-dir", default="qr", help="Output directory (default: qr)")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    logo_path = repo_root / "public" / "logo.webp"
    if not logo_path.exists():
        print(f"Error: logo not found at {logo_path}", file=sys.stderr)
        sys.exit(1)

    out_dir = Path(args.out_dir)
    if not out_dir.is_absolute():
        out_dir = repo_root / out_dir

    generate_card(args.url, logo_path, out_dir)


if __name__ == "__main__":
    main()
