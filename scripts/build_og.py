#!/usr/bin/env python3
"""Build 1200x630 share images (og:image) for every story, plus a site default.

Reads each story's frontmatter (title, subject, lifespan) and writes
public/og/<slug>.png in the Almanac style: dark background, orange years,
white title, stacked wordmark. Text is set by code so every word is exact.

Run after adding or retitling a story:
    python3 scripts/build_og.py
Needs Pillow and the Noto Sans / DejaVu Sans Bold fonts (Ubuntu/Pop!_OS default).
"""
import pathlib
import re

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
STORIES = ROOT / "src" / "content" / "stories"
OUT = ROOT / "public" / "og"

W, H = 1200, 630
BG = (13, 17, 23)        # --bg
INK = (230, 237, 243)    # --text
MUTED = (154, 164, 175)
ACCENT = (240, 136, 62)  # --accent
LINE = (48, 54, 61)      # --border

BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
HEAVY = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
PAD = 80


def font(path, size):
    return ImageFont.truetype(path, size)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    data = {}
    if not m:
        return data
    for line in m.group(1).splitlines():
        kv = re.match(r'^(\w+):\s*"?(.*?)"?\s*$', line)
        if kv:
            data[kv.group(1)] = kv.group(2).replace('\\"', '"')
    return data


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def wordmark(draw, x, y, scale=1.0):
    """Stacked THE / DAD / EFFECT, centered on the DAD line."""
    small, big = font(HEAVY, int(19 * scale)), font(HEAVY, int(46 * scale))
    dad_w = draw.textlength("DAD", font=big)
    cx = x + dad_w / 2
    for word, f, dy in (("THE", small, 0), ("DAD", big, int(18 * scale)), ("EFFECT", small, int(64 * scale))):
        tw = draw.textlength(word, font=f)
        draw.text((cx - tw / 2, y + dy), word, font=f, fill=INK)


def card(path, years, title):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    wordmark(d, PAD, 56)
    d.text((W - PAD, 82), "thedadeffect.com", font=font(REG, 26), fill=MUTED, anchor="ra")
    y = 200
    if years:
        d.text((PAD, y), years, font=font(BOLD, 92), fill=ACCENT)
        y += 128
    size = 60 if len(title) < 60 else 52
    tf = font(BOLD, size)
    lines = wrap(d, title, tf, W - 2 * PAD)
    if len(lines) > 3:
        lines = lines[:3]
        lines[-1] = lines[-1].rstrip(".,;:") + "…"
    if not years:
        y = 250
    for ln in lines:
        d.text((PAD, y), ln, font=tf, fill=INK)
        y += int(size * 1.22)
    d.line([(PAD, H - 40), (W - PAD, H - 40)], fill=LINE, width=2)
    im.save(path, optimize=True)


def default(path):
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    dad_w = d.textlength("DAD", font=font(HEAVY, int(46 * 2.4)))
    wordmark(d, W / 2 - dad_w / 2, 150, scale=2.4)
    msg = "Every father leaves a mark."
    f = font(BOLD, 44)
    d.text((W / 2, 470), msg, font=f, fill=ACCENT, anchor="ma")
    d.text((W / 2, 540), "thedadeffect.com", font=font(REG, 26), fill=MUTED, anchor="ma")
    im.save(path, optimize=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    n = 0
    for md in sorted(STORIES.glob("*.md")):
        fm = frontmatter(md.read_text())
        if fm.get("draft") == "true":
            continue
        card(OUT / f"{md.stem}.png", fm.get("lifespan"), fm["title"])
        n += 1
    default(OUT / "default.png")
    print(f"wrote {n} story images + default to {OUT}")


if __name__ == "__main__":
    main()
