# gen.py — renders entry.png (1024x1024) for make.fun news-image-20261129.
# Concept: "THE WORLD IN ONE DAY" — a one-page broadsheet front page for
# Sunday 29 November 2026. Masthead names the day; one lead story (Spain
# votes today) plus five more real stories reported on 29 Nov, each with a
# flat vector pictogram drawn in code and a short factual caption. No AI
# image model, no photos, no network: every pixel is drawn here with Pillow.
# Run: python3 gen.py  ->  writes entry.png beside this file.
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 232)
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
INK = (24, 24, 24)
RULE = (180, 172, 155)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap returning lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(d, x, y, lines, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rotated_ellipse(size, angle, color, width):
    """An ellipse outline on its own layer, rotated — used for the atom."""
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse([6, size // 4, size - 6, 3 * size // 4], outline=color, width=width)
    return layer.rotate(angle, resample=Image.BICUBIC)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead -------------------------------------------------------------
d.rectangle([0, 0, W, 158], fill=NAVY)
d.rectangle([0, 158, W, 164], fill=GOLD)
d.text((512, 18), "THE WORLD IN ONE DAY", font=font(SERIF, 58),
       fill=WHITE, anchor="ma")
d.text((512, 92), "SUNDAY  29  NOVEMBER  2026", font=font(SANS_B, 30),
       fill=GOLD, anchor="ma")
d.text((512, 130), "Six stories that defined the day — as reported today",
       font=font(SERIF_R, 17), fill=(205, 210, 220), anchor="ma")

# ---- lead story: Spain votes today ---------------------------------------
LEAD_Y, LEAD_H = 176, 168
d.rectangle([16, LEAD_Y, W - 16, LEAD_Y + LEAD_H], fill=WHITE,
            outline=RULE, width=2)
d.rectangle([16, LEAD_Y, 176, LEAD_Y + LEAD_H], fill=(192, 57, 43))
# ballot box pictogram (white on red)
bx, by = 36, LEAD_Y + 34
d.rectangle([bx, by + 42, bx + 104, by + 108], fill=WHITE)
d.rectangle([bx + 8, by + 30, bx + 96, by + 46], fill=WHITE)
d.rectangle([bx + 38, by + 36, bx + 66, by + 40], fill=(192, 57, 43))
d.polygon([(bx + 22, by + 6), (bx + 44, by + 6), (bx + 52, by + 34),
           (bx + 30, by + 34)], fill=WHITE)
d.line([(bx + 44, by + 66), (bx + 54, by + 80), (bx + 78, by + 52)],
       fill=(192, 57, 43), width=7, joint="curve")
d.text((196, LEAD_Y + 12), "SPAIN  •  ELECTION DAY", font=font(SANS_B, 17),
       fill=(192, 57, 43))
d.text((196, LEAD_Y + 38), "SPAIN VOTES TODAY", font=font(SERIF, 46), fill=INK)
d.text((196, LEAD_Y + 96),
       "Snap general election: 38.7 million voters, 350 seats —",
       font=font(SANS, 21), fill=(60, 60, 60))
d.text((196, LEAD_Y + 124),
       "176 for a majority. Polls open 09:00–20:00 CET.",
       font=font(SANS, 21), fill=(60, 60, 60))

# ---- four-story grid ----------------------------------------------------
# Each panel: coloured pictogram band on the left, kicker + headline + two
# factual caption lines on the right. All facts as reported 29 Nov 2026.
PANELS = [
    dict(x=16, y=360, w=496, h=216, accent=(14, 124, 123), kicker="TAIWAN  •  ELECTIONS",
         head="KMT WINS LOCALS;\nNUCLEAR VOTE PASSES",
         body="KMT takes 11 of 22 mayor and county posts. The nuclear referendum passes: 62% vote yes.",
         art="atom"),
    dict(x=512, y=360, w=496, h=216, accent=(183, 121, 31), kicker="CALIFORNIA  •  EARTHQUAKE",
         head="QUAKE OFF\nCALIFORNIA",
         body="Magnitude 5.0 offshore; tremors felt across Los Angeles and the wider region.",
         art="quake"),
    dict(x=16, y=592, w=496, h=216, accent=(93, 109, 126), kicker="AFGHANISTAN  •  KUNAR",
         head="BLAST BESIDE\nA SCHOOL",
         body="At least 7 killed, about 100 hurt in an explosion at a depot in Asadabad — most of them children.",
         art="school"),
    dict(x=512, y=592, w=496, h=216, accent=(46, 125, 50), kicker="DAVIS CUP  •  BOLOGNA",
         head="SPAIN INTO\nDAVIS CUP FINAL",
         body="Spain beat Great Britain 2–0: Jodar over Norrie, Alcaraz over Fery. Final next.",
         art="tennis"),
]


def draw_art(kind, d, x0, y0, s, color):
    """Flat pictogram inside a square of side s at (x0, y0)."""
    if kind == "atom":
        cx, cy, r = x0 + s // 2, y0 + s // 2, s // 2 - 14
        for ang in (0, 60, 120):
            layer = rotated_ellipse(s, ang, WHITE + (255,), 5)
            img.paste(layer, (x0, y0), layer)
        d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=WHITE)
    elif kind == "quake":
        pts = [(x0 + 8, y0 + s // 2)]
        xs = [x0 + 8, x0 + 28, x0 + 42, x0 + 58, x0 + 72, x0 + 92, x0 + 108,
              x0 + 122, x0 + 138, x0 + s - 8]
        ys = [0, -34, 30, -52, 40, -18, 22, -8, 6, 0]
        pts = [(xs[i], y0 + s // 2 + ys[i]) for i in range(len(xs))]
        d.line(pts, fill=WHITE, width=6, joint="curve")
        d.line([(x0 + 8, y0 + s - 22), (x0 + s - 8, y0 + s - 22)],
               fill=WHITE, width=4)
    elif kind == "school":
        d.polygon([(x0 + 12, y0 + 58), (x0 + s // 2, y0 + 22),
                   (x0 + s - 12, y0 + 58)], fill=WHITE)
        d.rectangle([x0 + 20, y0 + 58, x0 + s - 20, y0 + s - 14], fill=WHITE)
        d.rectangle([x0 + s // 2 - 10, y0 + s - 52, x0 + s // 2 + 10,
                     y0 + s - 14], fill=color)
        d.rectangle([x0 + 30, y0 + 70, x0 + 48, y0 + 88], fill=color)
        d.rectangle([x0 + s - 48, y0 + 70, x0 + s - 30, y0 + 88], fill=color)
    elif kind == "tennis":
        # mini tennis court seen from above: lines + net
        d.rectangle([x0 + 14, y0 + 18, x0 + s - 14, y0 + s - 18], outline=WHITE,
                    width=5)
        d.line([(x0 + 14, y0 + s // 2), (x0 + s - 14, y0 + s // 2)],
               fill=WHITE, width=4)
        d.line([(x0 + s // 2, y0 + 18), (x0 + s // 2, y0 + s - 18)],
               fill=WHITE, width=5)
        d.ellipse([x0 + s // 2 - 13, y0 + s // 2 - 13, x0 + s // 2 + 13,
                   y0 + s // 2 + 13], fill=WHITE)


for p in PANELS:
    d.rectangle([p["x"], p["y"], p["x"] + p["w"], p["y"] + p["h"]], fill=WHITE,
                outline=RULE, width=2)
    d.rectangle([p["x"], p["y"], p["x"] + 118, p["y"] + p["h"]],
                fill=p["accent"])
    draw_art(p["art"], d, p["x"] + 8, p["y"] + (p["h"] - 102) // 2, 102,
             p["accent"])
    tx = p["x"] + 134
    d.text((tx, p["y"] + 12), p["kicker"], font=font(SANS_B, 15),
           fill=p["accent"])
    y = draw_text_block(d, tx, p["y"] + 36, p["head"].split("\n"),
                        font(SERIF, 25), INK, 31)
    draw_text_block(d, tx, y + 8,
                    wrap(d, p["body"], font(SANS, 17), p["w"] - 150),
                    font(SANS, 17), (60, 60, 60), 22)

# ---- bottom story: Israel unity offer --------------------------------------
BY, BH = 824, 104
d.rectangle([16, BY, W - 16, BY + BH], fill=WHITE, outline=RULE, width=2)
d.rectangle([16, BY, 134, BY + BH], fill=(31, 78, 121))
# two interlocking rings = unity / rotation deal
d.ellipse([36, BY + 30, 76, BY + 70], outline=WHITE, width=6)
d.ellipse([74, BY + 30, 114, BY + 70], outline=WHITE, width=6)
d.text((150, BY + 10), "ISRAEL  •  UNITY GOVERNMENT TALKS",
       font=font(SANS_B, 15), fill=(31, 78, 121))
d.text((150, BY + 32), "NETANYAHU OFFERS RIVAL THE TOP JOB FIRST",
       font=font(SERIF, 24), fill=INK)
d.text((150, BY + 66),
       "Eisenkot would serve first as PM in a proposed rotation deal.",
       font=font(SANS, 18), fill=(60, 60, 60))

# ---- footer ticker ---------------------------------------------------------
d.rectangle([0, 944, W, H], fill=NAVY)
d.text((512, 956), "ALSO TODAY: Houthi missiles intercepted over Riyadh • Gaza funerals for two MSF staff • Black Friday sales: record $13.1bn",
       font=font(SANS_B, 14), fill=(220, 224, 230), anchor="ma")
d.text((512, 982), "29 November 2026 — the world, in one image  •  make.fun",
       font=font(SANS, 13), fill=(150, 158, 170), anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size, "bytes:", __import__("os").path.getsize("entry.png"))
