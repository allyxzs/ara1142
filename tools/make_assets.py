#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dark premium dashboard, deep-orange/amber neon,
glass cards, pills, big numbers, stylized audiogram grid hero with X/O.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#ea580c"; ACCENT2 = "#f59e0b"


def font(size, bold=False):
    p = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
         else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    return ImageFont.truetype(p, size) if os.path.exists(p) else ImageFont.load_default()


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


# demo tinnitus/ear sequence (same fictional diary as the code demo)
TIN = [3, 4, 5, 4, 6, 5, 7, 6, 5, 5]
EARS = ["right", "right", "both", "left", "right", "both", "right", "right", "both", "right"]


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (18, 7, 2)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(int(18 + 22 * y / H), int(7 + 8 * y / H), int(2 + 4 * y / H)))
    d.ellipse([-200, -240, 420, 320], fill=hx(ACCENT) + (60,))
    d.ellipse([840, 440, 1380, 920], fill=hx(ACCENT2) + (42,))
    d.rounded_rectangle([48, 34, 620, 90], 28, fill=(255, 237, 213, 18), outline=(251, 146, 60, 90))
    d.text((74, 48), "ARA 1142 · Hearing Diary", font=font(26, True), fill=(255, 247, 237))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 34, x + 60, 90], 28,
                            fill=hx(ACCENT2) if i == 0 else (255, 237, 213, 20))
        d.text((x + 16, 50), lab, font=font(20, True),
               fill=(28, 10, 0) if i == 0 else (254, 215, 170))
    d.text((52, 112), "Stylized audiogram grid · X left / O right", font=font(29, True),
           fill=(255, 247, 237))
    # hero audiogram panel
    d.rounded_rectangle([48, 168, 760, 648], 32, fill=(255, 237, 213, 14),
                        outline=(251, 146, 60, 80), width=2)
    x0, x1, y0, y1 = 130, 712, 226, 566
    for i, lab in enumerate(["250", "500", "1k", "2k", "4k", "8k"]):
        x = x0 + i * (x1 - x0) / 5
        d.line([(x, y0), (x, y1)], fill=(124, 45, 18, 200), width=2)
        d.text((x - 18, y0 - 34), lab + " Hz", font=font(17), fill=(253, 186, 116))
    for db in range(-10, 100, 10):
        y = y0 + (db + 10) / 100 * (y1 - y0)
        d.line([(x0, y), (x1, y)], fill=(67, 20, 7, 220), width=1)
        d.text((x0 - 44, y - 10), str(db), font=font(15), fill=(253, 186, 116))
    d.text((x0 - 70, y0 - 34), "dB", font=font(16, True), fill=(253, 186, 116))
    shown = max(2, int(round(2 + t * (len(TIN) - 2))))
    pts = []
    for i in range(shown):
        x = x0 + i / (len(TIN) - 1) * (x1 - x0)
        y = y0 + (TIN[i] * 9 + 10) / 100 * (y1 - y0)
        pts.append((x, y))
    if len(pts) > 1:
        d.line(pts, fill=hx(ACCENT2) + (200,), width=5, joint="curve")
    for i, (x, y) in enumerate(pts):
        if EARS[i] in ("left", "both"):
            d.line([(x - 10, y - 10), (x + 10, y + 10)], fill=(251, 146, 60), width=5)
            d.line([(x + 10, y - 10), (x - 10, y + 10)], fill=(251, 146, 60), width=5)
        if EARS[i] in ("right", "both"):
            d.ellipse([x - 11, y - 11, x + 11, y + 11], outline=(251, 191, 36), width=5)
    if pts:
        lx, ly = pts[-1]; r = 16 + int(10 * t)
        d.ellipse([lx - r, ly - r, lx + r, ly + r], outline=hx(ACCENT2) + (160,), width=3)
    d.text((84, 592), "Diary visualization only — not audiometry", font=font(19, True),
           fill=(254, 215, 170))
    # side KPI cards
    cards = [("ENTRIES", "10"), ("AVG TINNITUS", "5.0 /10"), ("LOUD MINUTES", "695")]
    for i, (lab, val) in enumerate(cards):
        y = 168 + i * 140
        d.rounded_rectangle([792, y, 1152, y + 118], 28, fill=(255, 237, 213, 16),
                            outline=(251, 146, 60, 70))
        d.text((822, y + 18), lab, font=font(18, True), fill=hx(ACCENT2))
        d.text((822, y + 48), val, font=font(40, True), fill=(255, 247, 237))
    # honest-limits strip
    d.rounded_rectangle([48, 664, 1152, 722], 24, fill=(245, 158, 11, 34),
                        outline=hx(ACCENT2) + (220,), width=2)
    d.text((76, 680), "Personal diary only — not medical advice or a diagnosis.",
           font=font(21, True), fill=(255, 237, 213))
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
