#!/usr/bin/env python3
"""Redraw the AOS plate lockup from their original site logo."""
from __future__ import annotations
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

GEN = Path(__file__).resolve().parent
ROOT = GEN.parent
BRAND = ROOT / "brand"
IMG = ROOT / "img"
FONT_B = GEN / "fonts" / "SourceSerif4-Bold.ttf"
FONT_S = GEN / "fonts" / "SourceSerif4-Semibold.ttf"

TAUPE = "#554C3D"
TAUPE_DEEP = "#3D362C"
KHAKI = "#AAA385"
INK = "#050608"
CREAM = "#F4F0E6"
IVORY = "#FAF7F0"
OXBLOOD = "#660000"

BRAND.mkdir(parents=True, exist_ok=True)
IMG.mkdir(parents=True, exist_ok=True)

def hx(c, a=255):
    c = c.lstrip("#")
    return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), a)

def _font(path, size):
    return ImageFont.truetype(str(path), size)

def draw_stacked(im, colors, scale=1.0):
    """Paint the official stacked mark into an RGBA image (W×H already set)."""
    field, plate, letter, sub = colors
    W, H = im.size
    dr = ImageDraw.Draw(im)
    if field:
        dr.rectangle([0, 0, W, H], fill=hx(field))
    # black plate for AOS — centered in the upper half, proportions close to original
    pw, ph = int(W * 0.42), int(H * 0.36)
    px = (W - pw) // 2
    py = int(H * 0.10)
    dr.rectangle([px, py, px + pw, py + ph], fill=hx(plate))
    font_aos = _font(FONT_B, int(H * 0.26))
    bbox = dr.textbbox((0, 0), "AOS", font=font_aos)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = px + (pw - tw) / 2 - bbox[0]
    ty = py + (ph - th) / 2 - bbox[1] - int(H * 0.01)
    dr.text((tx, ty), "AOS", font=font_aos, fill=hx(letter))
    # name
    name = 'ANWAR  “ANDY”  O. SNOBER, P.A.'
    # slightly tighter than a long quote — use the curly quotes like the original
    name = 'ANWAR “ANDY” O. SNOBER, P.A.'
    font_n = _font(FONT_S, int(H * 0.078))
    bbox = dr.textbbox((0, 0), name, font=font_n)
    tw = bbox[2] - bbox[0]
    ny = py + ph + int(H * 0.08)
    dr.text(((W - tw) / 2 - bbox[0], ny), name, font=font_n, fill=hx(letter) if field else hx(plate if plate != letter else INK))
    # If field is transparent, name should be taupe or ink
    # redo name color: on taupe field, cream; on cream field, taupe; on transparent, ink
    # already drawn — fix by drawing name with explicit color
    # actually handle below by redrawing if needed. Simpler: compute name_col
    return im

def stacked(path, size=(1400, 640), field=TAUPE, plate=INK, letter=CREAM, bg=None):
    """Dedicated stacked renderer with correct name color."""
    im = Image.new("RGBA", size, hx(bg) if bg else (0, 0, 0, 0))
    if field and not bg:
        # fill the canvas with the field (this IS the mark)
        ImageDraw.Draw(im).rectangle([0, 0, size[0], size[1]], fill=hx(field))
        name_col = letter
        sub_col = letter
    elif field and bg:
        ImageDraw.Draw(im).rectangle([0, 0, size[0], size[1]], fill=hx(bg))
        # draw a field plate inset? keep full field
        ImageDraw.Draw(im).rectangle([0, 0, size[0], size[1]], fill=hx(field))
        name_col = letter
        sub_col = letter
    else:
        # transparent: taupe/ink type
        name_col = TAUPE if letter == CREAM else letter
        sub_col = name_col
        field_for_empty = None
    W, H = size
    dr = ImageDraw.Draw(im)
    pw, ph = int(W * 0.40), int(H * 0.38)
    px = (W - pw) // 2
    py = int(H * 0.08)
    plate_fill = plate
    dr.rectangle([px, py, px + pw, py + ph], fill=hx(plate_fill))
    font_aos = _font(FONT_B, int(H * 0.28))
    bbox = dr.textbbox((0, 0), "AOS", font=font_aos)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = px + (pw - tw) / 2 - bbox[0]
    ty = py + (ph - th) / 2 - bbox[1] - int(H * 0.012)
    aos_col = letter if plate == INK else (INK if letter == CREAM else letter)
    # AOS is always light on the black plate, or ink on a light plate
    if plate in (INK, "#050608", "#000000"):
        aos_col = CREAM if letter in (CREAM, IVORY, "#FFFFFF") or field == TAUPE else letter
        if field is None and letter != CREAM:
            aos_col = CREAM if plate == INK else letter
        aos_col = CREAM if plate == INK else aos_col
    else:
        aos_col = INK
    if plate == CREAM or plate == IVORY:
        aos_col = INK
    if plate == INK:
        aos_col = CREAM if letter != INK else IVORY
    dr.text((tx, ty), "AOS", font=font_aos, fill=hx(aos_col))
    name = 'ANWAR “ANDY” O. SNOBER, P.A.'
    font_n = _font(FONT_S, int(H * 0.075))
    bbox = dr.textbbox((0, 0), name, font=font_n)
    tw = bbox[2] - bbox[0]
    ny = py + ph + int(H * 0.09)
    if field:
        ncol = letter
    else:
        ncol = TAUPE if plate == INK else plate
    dr.text(((W - tw) / 2 - bbox[0], ny), name, font=font_n, fill=hx(ncol))
    sub = "ATTORNEY AT LAW"
    font_u = _font(FONT_S, int(H * 0.048))
    # letter-space the subline
    gap = int(H * 0.012)
    letters = []
    xoff = 0
    for ch in sub:
        cw = dr.textbbox((0, 0), ch, font=font_u)[2]
        letters.append((ch, xoff))
        xoff += cw + (0 if ch == " " else gap)
    start = (W - xoff) / 2
    sy = ny + int(H * 0.10)
    for ch, xo in letters:
        dr.text((start + xo, sy), ch, font=font_u, fill=hx(ncol))
    im.save(path)
    return im

def mark_only(path, size=512, plate=INK, letter=CREAM, bg=None, rounded=False):
    """Favicon / nav glyph: AOS on a plate."""
    im = Image.new("RGBA", (size, size), hx(bg) if bg else (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    pad = int(size * 0.08)
    if bg:
        if rounded:
            rr = int(size * 0.08)
            dr.rounded_rectangle([0, 0, size, size], radius=rr, fill=hx(bg))
        else:
            dr.rectangle([0, 0, size, size], fill=hx(bg))
    # plate
    margin = int(size * 0.14)
    box = [margin, int(size * 0.28), size - margin, int(size * 0.72)]
    dr.rectangle(box, fill=hx(plate))
    font = _font(FONT_B, int(size * 0.28))
    bbox = dr.textbbox((0, 0), "AOS", font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (size - tw) / 2 - bbox[0]
    ty = (box[1] + box[3]) / 2 - th / 2 - bbox[1]
    aos_col = CREAM if plate == INK else INK
    dr.text((tx, ty), "AOS", font=font, fill=hx(aos_col))
    im.save(path)
    return im

def lockup_horiz(path, dark=False, mono=False, bg=None, size=(2200, 520)):
    W, H = size
    if mono and not dark:
        field, plate, letter, namec = None, INK, CREAM, INK
        canvas = (0, 0, 0, 0)
    elif mono and dark:
        field, plate, letter, namec = None, CREAM, INK, CREAM
        canvas = hx(INK) if bg else (0, 0, 0, 0)
        if bg:
            canvas = hx(bg)
    elif dark:
        field, plate, letter, namec = None, INK, CREAM, CREAM
        canvas = hx(bg or TAUPE_DEEP)
    else:
        field, plate, letter, namec = None, INK, CREAM, TAUPE
        canvas = hx(bg) if bg else (0, 0, 0, 0)
    im = Image.new("RGBA", (W, H), canvas)
    dr = ImageDraw.Draw(im)
    # AOS plate on the left
    ph = int(H * 0.62)
    pw = int(ph * 1.55)
    py = (H - ph) // 2
    px = int(H * 0.08)
    dr.rectangle([px, py, px + pw, py + ph], fill=hx(plate))
    font_aos = _font(FONT_B, int(ph * 0.62))
    bbox = dr.textbbox((0, 0), "AOS", font=font_aos)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    aos_col = CREAM if plate == INK else INK
    dr.text((px + (pw - tw) / 2 - bbox[0], py + (ph - th) / 2 - bbox[1] - 4), "AOS", font=font_aos, fill=hx(aos_col))
    x0 = px + pw + int(H * 0.10)
    font_n = _font(FONT_S, int(H * 0.16))
    name = 'ANWAR “ANDY” O. SNOBER, P.A.'
    bbox = dr.textbbox((0, 0), name, font=font_n)
    ty = H * 0.30
    dr.text((x0, ty), name, font=font_n, fill=hx(namec))
    # rule
    yrule = ty + (bbox[3] - bbox[1]) + int(H * 0.08)
    dr.rectangle([x0, yrule, x0 + int(W * 0.42), yrule + max(2, H // 180)], fill=hx(OXBLOOD if not mono else namec))
    sub = "ATTORNEY AT LAW"
    font_u = _font(FONT_S, int(H * 0.08))
    gap = int(H * 0.012)
    letters, xoff = [], 0
    for ch in sub:
        cw = dr.textbbox((0, 0), ch, font=font_u)[2]
        letters.append((ch, xoff))
        xoff += cw + (0 if ch == " " else gap)
    for ch, xo in letters:
        dr.text((x0 + xo, yrule + int(H * 0.06)), ch, font=font_u, fill=hx(namec))
    im.save(path)
    return im

def favicons():
    mark_only(BRAND / "favicon-src.png", 512, plate=INK, letter=CREAM, bg=TAUPE)
    src = Image.open(BRAND / "favicon-src.png")
    for size, dest in ((32, ROOT / "favicon-32.png"), (180, ROOT / "apple-touch-icon.png"), (512, ROOT / "icon-512.png")):
        src.resize((size, size), Image.Resampling.LANCZOS).save(dest)
    Image.open(ROOT / "favicon-32.png").save(ROOT / "favicon.ico", format="ICO", sizes=[(16, 16), (32, 32)])
    # simple SVG favicon
    (ROOT / "favicon.svg").write_text(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" fill="{TAUPE}"/>
  <rect x="8" y="18" width="48" height="28" fill="{INK}"/>
  <text x="32" y="40" text-anchor="middle" font-family="Source Serif 4, Times New Roman, serif" font-weight="700" font-size="16" fill="{CREAM}">AOS</text>
</svg>
''')

def og_image():
    w, h = 1200, 630
    im = Image.new("RGB", (w, h), TAUPE_DEEP)
    dr = ImageDraw.Draw(im)
    # left taupe panel already is the canvas
    # AOS plate
    mark = Image.new("RGBA", (420, 420), (0, 0, 0, 0))
    # draw plate
    md = ImageDraw.Draw(mark)
    md.rectangle([40, 120, 380, 300], fill=hx(INK))
    font = _font(FONT_B, 140)
    bbox = md.textbbox((0, 0), "AOS", font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    md.text((210 - tw / 2 - bbox[0], 210 - th / 2 - bbox[1]), "AOS", font=font, fill=hx(CREAM))
    rgba = im.convert("RGBA")
    rgba.alpha_composite(mark, (40, 80))
    im = rgba.convert("RGB")
    dr = ImageDraw.Draw(im)
    font_n = _font(FONT_S, 36)
    font_s = _font(FONT_S, 22)
    dr.text((80, 400), 'ANWAR “ANDY” O. SNOBER, P.A.', font=font_n, fill=hx(CREAM))
    dr.rectangle([80, 460, 360, 463], fill=hx(OXBLOOD))
    dr.text((80, 480), "ATTORNEY AT LAW  ·  JACKSONVILLE, FLORIDA", font=font_s, fill=hx(KHAKI))
    # right: the office sign, if present
    sign = IMG / "office-sign.webp"
    if sign.exists():
        s = Image.open(sign).convert("RGB")
        # place on the right with a cream frame
        target_w = 480
        sc = target_w / s.width
        s = s.resize((target_w, int(s.height * sc)), Image.Resampling.LANCZOS)
        fx, fy = w - s.width - 60, (h - s.height) // 2
        # frame
        pad = 14
        dr.rectangle([fx - pad, fy - pad, fx + s.width + pad, fy + s.height + pad], fill=hx(CREAM))
        dr.rectangle([fx - pad, fy - pad, fx + s.width + pad, fy + s.height + pad], outline=hx(OXBLOOD), width=3)
        im.paste(s, (fx, fy))
    im.save(IMG / "og.png")
    im.save(ROOT / "og.png")

def logo_sheet():
    w, h = 1600, 2000
    im = Image.new("RGB", (w, h), IVORY)
    dr = ImageDraw.Draw(im)
    font_h = _font(FONT_S, 42)
    font_s = _font(FONT_S, 22)
    try:
        ui = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    except Exception:
        ui = font_s
    dr.text((80, 48), "The Law Offices of Anwar “Andy” O. Snober, P.A.", font=font_h, fill=hx(TAUPE))
    dr.text((80, 110), "Brand sheet — AOS plate redrawn from their original site logo  ·  palette from the logo and header", font=font_s, fill=hx(INK))
    swatches = [
        ("Taupe", TAUPE),
        ("Taupe deep", TAUPE_DEEP),
        ("Khaki", KHAKI),
        ("Oxblood keyline", OXBLOOD),
        ("Ink / plate", INK),
        ("Cream", CREAM),
        ("Ivory", IVORY),
    ]
    x = 80
    for name, col in swatches:
        dr.rectangle([x, 170, x + 180, 300], fill=hx(col))
        if col in (CREAM, IVORY, KHAKI):
            dr.rectangle([x, 170, x + 180, 300], outline=hx(TAUPE))
        ink = INK if col in (CREAM, IVORY, KHAKI) else CREAM
        dr.text((x + 10, 312), name, font=ui, fill=hx(INK))
        dr.text((x + 10, 334), col, font=ui, fill=hx(INK))
        x += 210
    orig = Image.open(BRAND / "original-logo.jpg").convert("RGB")
    orig = orig.resize((orig.width * 2, orig.height * 2), Image.Resampling.NEAREST)
    im.paste(orig, (80, 400))
    dr.text((80, 400 + orig.size[1] + 8), "Original (their site, 280×128)", font=ui, fill=hx(INK))
    red = Image.open(BRAND / "lockup-stacked.png").convert("RGBA")
    red.thumbnail((700, 320), Image.Resampling.LANCZOS)
    im.paste(red, (700, 400), red)
    dr.text((700, 400 + red.size[1] + 8), "Redrawn stacked lockup", font=ui, fill=hx(INK))
    hz = Image.open(BRAND / "lockup-horiz.png").convert("RGBA")
    hz.thumbnail((1400, 360), Image.Resampling.LANCZOS)
    im.paste(hz, (80, 820), hz)
    dr.text((80, 820 + hz.size[1] + 8), "Horizontal lockup (nav / footer)", font=ui, fill=hx(INK))
    dk = Image.open(BRAND / "lockup-horiz-dark.png").convert("RGBA")
    dk.thumbnail((1000, 260), Image.Resampling.LANCZOS)
    im.paste(dk, (80, 1240), dk)
    mono = Image.open(BRAND / "lockup-horiz-mono.png").convert("RGBA")
    mono.thumbnail((1000, 260), Image.Resampling.LANCZOS)
    im.paste(mono, (80, 1540), mono)
    mk = Image.open(BRAND / "emblem.png").convert("RGBA")
    mk.thumbnail((240, 240), Image.Resampling.LANCZOS)
    im.paste(Image.new("RGB", mk.size, TAUPE), (1140, 1240))
    im.paste(mk, (1140, 1240), mk)
    dr.text((80, 1900), "Type: Source Serif 4. AOS sits on a black plate, as on their mark. Oxblood is a keyline only — not a burgundy field.", font=ui, fill=hx(INK))
    im.save(BRAND / "logo-sheet.png")
    print("logo sheet written")

def main():
    stacked(BRAND / "lockup-stacked.png", (1400, 640), field=TAUPE, plate=INK, letter=CREAM)
    stacked(BRAND / "lockup-stacked-on-ivory.png", (1400, 640), field=None, plate=INK, letter=CREAM)
    # actually transparent stacked on ivory background for sheet
    stacked(BRAND / "lockup-stacked-on-ivory.png", (1400, 640), field=IVORY, plate=INK, letter=TAUPE)
    # wait — on ivory the name should be taupe and AOS cream on black. letter=TAUPE would make AOS cream still if plate is INK.
    # stacked() uses letter for the name when field is set. For ivory field, name should be taupe, AOS cream.
    # Recreate ivory version properly after a small fix: pass letter=TAUPE, plate=INK, field=IVORY
    # AOS color logic: if plate==INK: aos_col=CREAM. Name uses letter. Good.
    lockup_horiz(BRAND / "lockup-horiz.png")
    lockup_horiz(BRAND / "lockup-horiz-dark.png", dark=True)
    lockup_horiz(BRAND / "lockup-horiz-mono.png", mono=True)
    mark_only(BRAND / "emblem.png", 512, plate=INK, letter=CREAM, bg=None)
    mark_only(BRAND / "emblem-on-taupe.png", 512, plate=INK, letter=CREAM, bg=TAUPE)
    mark_only(IMG / "emblem.png", 256, plate=INK, letter=CREAM, bg=None)
    mark_only(IMG / "emblem-on-taupe.png", 256, plate=INK, letter=CREAM, bg=TAUPE)
    mark_only(IMG / "aos-plate.png", 256, plate=INK, letter=CREAM, bg=None)
    lockup_horiz(IMG / "lockup-horiz.png", size=(1800, 420))
    lockup_horiz(IMG / "lockup-on-dark.png", dark=True, size=(1800, 420))
    stacked(IMG / "lockup-stacked.png", (1200, 550), field=TAUPE, plate=INK, letter=CREAM)
    favicons()
    og_image()
    logo_sheet()
    print("logo done")

if __name__ == "__main__":
    main()
