#!/usr/bin/env python3
"""National Calling static chart: Who controls America's biggest political outlets?

Data source ONLY: files/database/outlets.json (scope: ../GOAL.md).
Every outlet name and audience band is pulled from outlets.json; grouping is
asserted against the controller field. No audience figures, stakes, or
reported-unconfirmed/stale values are printed.
Output: national-calling-media-ownership-chart.png (1600x900), alongside this script.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUTLETS = json.loads((HERE / "database" / "outlets.json").read_text())
BY_NAME = {o["name"]: o for o in OUTLETS}

# --- Grouping (names only; bands/controllers verified from data below) ---
MULTI = [
    ("Lachlan Murdoch", "via LGC Holdco — Fox Corp. + News Corp.",
     ["Fox News", "The Wall Street Journal", "New York Post"],
     "News Corp. bloc is a plurality, not a majority."),
    ("Brian L. Roberts", "Comcast + Versant — Class B voting control",
     ["NBC News", "MS NOW", "Telemundo"], None),
    ("Ellison family", "Lawrence J. + David Ellison — Skydance",
     ["CNN", "CBS News"], None),
]
SINGLE = [  # (controller label, descriptor, outlet)
    ("Ochs-Sulzberger Trust", "dual-class board control", "The New York Times"),
    ("Jeff Bezos", "private, wholly owned", "The Washington Post"),
    ("Mathias Döpfner", "voting control of Axel Springer", "Politico"),
    ("Christopher Ruddy", "controlled company", "Newsmax"),
    ("Woodbridge (Thomson family)", "controls Thomson Reuters", "Reuters"),
    ("The Scott Trust", "purpose-locked; no individual controller", "The Guardian"),
    ("Emerson Collective", "Laurene Powell Jobs, majority owner", "The Atlantic"),
    ("Pragad + Davis Holding Co.", "50/50 co-owners", "Newsweek"),
    ("Daily Wire co-founders", "stated majority; % undisclosed", "The Daily Wire"),
]
NO_CONTROLLER = [
    ("Widely held / shared governance",
     [("ABC News", "widely held"), ("USA Today", "widely held"),
      ("The Hill", "widely held at parent"), ("Univision", "shared governance")]),
    ("Member-governed / public",
     [("Associated Press", "member cooperative"), ("PBS", "member-governed nonprofit"),
      ("NPR", "member-governed nonprofit"), ("BBC News", "chartered public corporation")]),
]

# --- Verification against the database ---
assert len(OUTLETS) == 25, len(OUTLETS)
grouped = ([n for _, _, names, _ in MULTI for n in names]
           + [n for _, _, n in SINGLE]
           + [n for _, rows in NO_CONTROLLER for n, _ in rows])
assert len(grouped) == 25 and len(set(grouped)) == 25, grouped
assert set(grouped) == set(BY_NAME), set(BY_NAME) ^ set(grouped)
# Multi-outlet controllers really share a controller in the data
for token, names in [("Murdoch", MULTI[0][2]), ("Roberts", MULTI[1][2]),
                     ("Ellison", MULTI[2][2])]:
    assert all(token in BY_NAME[n]["controller"] for n in names), token
# No-controller group really has controller == none ...
for _, rows in NO_CONTROLLER:
    for n, _ in rows:
        assert BY_NAME[n]["controller"].startswith("none"), (n, BY_NAME[n]["controller"])
# Single-outlet group really has a named controller
for _, _, n in SINGLE:
    assert not BY_NAME[n]["controller"].startswith("none"), n
multi_n = sum(len(names) for _, _, names, _ in MULTI)
band_a = [o for o in OUTLETS if o["band"] == "A"]
band_a_multi = [o for o in band_a if o["name"] in grouped[:multi_n]]
assert (multi_n, len(SINGLE), 25 - multi_n - len(SINGLE)) == (8, 9, 8)
assert len(band_a) == 5 and len(band_a_multi) == 4, (len(band_a), len(band_a_multi))
print(f"Verified: 25 outlets = {multi_n} under 3 multi-outlet controllers "
      f"+ {len(SINGLE)} outside that group (not a sole-owner count) "
      f"+ {25-multi_n-len(SINGLE)} with no single controlling owner; "
      f"Band A {len(band_a_multi)} of {len(band_a)} under multi-outlet controllers; "
      f"bands " + ", ".join(f"{b}{sum(1 for o in OUTLETS if o['band']==b)}" for b in "ABCD"))

# --- Drawing ---
W, H = 1600, 900
NAVY, RED, GOLD = (19, 41, 75), (178, 34, 52), (176, 141, 60)
PARCH, CARD, INK, MUTED = (246, 239, 224), (255, 252, 244), (28, 32, 40), (92, 96, 104)
BAND_FILL = {"A": RED, "B": NAVY, "C": (90, 110, 140), "D": (150, 138, 112)}
F = "/usr/share/fonts/truetype/noto/"
def font(name, size): return ImageFont.truetype(F + name, size)
serif_b, sans, sans_b, sans_i = "NotoSerif-Bold.ttf", "NotoSans-Regular.ttf", "NotoSans-Bold.ttf", "NotoSans-Italic.ttf"

img = Image.new("RGB", (W, H), PARCH)
d = ImageDraw.Draw(img)

def text(x, y, s, fnt, fill=INK, anchor="la"):
    assert d.textlength(s, font=fnt) <= 1560, s
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)

def chip(x_right, y_center, band):
    """Audience-band chip, right-aligned at x_right."""
    fnt = font(sans_b, 17)
    label = f"Band {band}"
    w = d.textlength(label, font=fnt) + 22
    d.rounded_rectangle([x_right - w, y_center - 15, x_right, y_center + 15],
                        radius=15, fill=BAND_FILL[band])
    d.text((x_right - w / 2, y_center), label, font=fnt, fill=(255, 255, 255), anchor="mm")
    return w

def card(x0, y0, x1, y1, accent=NAVY):
    d.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=CARD, outline=(216, 204, 178), width=2)
    d.rounded_rectangle([x0, y0, x0 + 10, y1], radius=5, fill=accent)

# Header
d.rectangle([0, 0, W, 138], fill=NAVY)
d.rectangle([0, 138, W, 144], fill=GOLD)
d.rectangle([0, 144, W, 148], fill=RED)
text(48, 24, "Who controls America's biggest political outlets?", font(serif_b, 43), (255, 255, 255))
text(50, 86, "Top 25 U.S. outlets on American government & politics  •  December 2026 snapshot",
     font(sans, 22), (232, 220, 190))
# Header stat
d.rounded_rectangle([1252, 20, 1552, 118], radius=14, fill=(255, 252, 244))
text(1402, 30, "8 of 25", font(serif_b, 40), RED, anchor="ma")
text(1402, 80, "outlets under just 3 controllers", font(sans_b, 18), NAVY, anchor="ma")

COLS = [(40, 530), (550, 1050), (1070, 1560)]
def col_header(i, title, sub):
    x0, x1 = COLS[i]
    text(x0 + 4, 164, title, font(sans_b, 23), NAVY)
    text(x0 + 4, 196, sub, font(sans, 17), MUTED)

# Left: multi-outlet controllers
col_header(0, "CONCENTRATED CONTROL", "3 controllers  •  8 outlets  •  4 of 5 Band-A outlets")
y = 230
for name, vehicle, names, note in MULTI:
    h = 68 + 34 * len(names) + (20 if note else 0)
    card(COLS[0][0], y, COLS[0][1], y + h, RED)
    text(COLS[0][0] + 28, y + 10, name, font(sans_b, 25), NAVY)
    text(COLS[0][0] + 28, y + 41, vehicle, font(sans, 15), MUTED)
    ry = y + 76
    for n in names:
        text(COLS[0][0] + 28, ry - 12, n, font(sans_b, 20))
        chip(COLS[0][1] - 22, ry, BY_NAME[n]["band"])
        ry += 34
    if note:
        text(COLS[0][0] + 28, ry - 12, note, font(sans_i, 14), RED)
    y += h + 12
assert y - 12 <= 796, y

# Middle column: outlets outside the big three. Not a claim that each has one sole owner.
col_header(1, "OUTSIDE THE BIG THREE", "9 outlets, not nine sole owners")
y = 230
for label, desc, outlet in SINGLE:
    card(COLS[1][0], y, COLS[1][1], y + 52, GOLD)
    text(COLS[1][0] + 24, y + 6, outlet, font(sans_b, 20))
    chip(COLS[1][1] - 20, y + 17, BY_NAME[outlet]["band"])
    f_b, f_r = font(sans_b, 16), font(sans, 15)
    line2 = f"{label}  ·  {desc}"
    assert d.textlength(label, font=f_b) + d.textlength(f"  ·  {desc}", font=f_r) <= 452, line2
    text(COLS[1][0] + 24, y + 32, label, f_b, NAVY)
    text(COLS[1][0] + 24 + d.textlength(label, font=f_b), y + 32, f"  ·  {desc}", f_r, MUTED)
    y += 59
assert y - 7 <= 796, y

# Right: no single controller
col_header(2, "NO SINGLE CONTROLLER", "8 outlets  •  widely held, member-governed, or public")
y = 230
for title, rows in NO_CONTROLLER:
    h = 40 + 48 * len(rows)
    card(COLS[2][0], y, COLS[2][1], y + h, NAVY)
    text(COLS[2][0] + 24, y + 12, title.upper(), font(sans_b, 17), NAVY)
    ry = y + 44
    for n, form in rows:
        text(COLS[2][0] + 24, ry, n, font(sans_b, 21))
        text(COLS[2][0] + 24, ry + 24, form, font(sans, 14), MUTED)
        chip(COLS[2][1] - 22, ry + 14, BY_NAME[n]["band"])
        ry += 48
    y += h + 12
# Right column takeaway
card(COLS[2][0], y, COLS[2][1], y + 58, GOLD)
text(COLS[2][0] + 24, y + 10, "The other 17 sit outside the big three.", font(sans, 18), MUTED)
text(COLS[2][0] + 24, y + 36, "Not a count of nine sole owners.", font(sans_b, 19), NAVY)
assert y + 58 <= 796, y

# Footer method line
d.rectangle([0, 806, W, H], fill=NAVY)
d.rectangle([0, 806, W, 810], fill=GOLD)
text(48, 820, "Method: Top 25 by audience band (A = largest, D = smallest in the 25) — bands, not ranks 1–25.  "
              "Ownership traced to primary sources (SEC/FCC filings, Form 990s, company reports).",
     font(sans, 16), (255, 255, 255))
text(48, 848, "Control means voting/board control as documented in the database; funding alone is not proof of editorial control.  "
              "Foreign-origin outlets (BBC, Reuters, The Guardian) are included on U.S. audience.",
     font(sans, 16), (232, 220, 190))
text(48, 876, "Full data, stakes, dates, and sources: media ownership database (outlets / creators / links).",
     font(sans, 16), (232, 220, 190))
text(1552, 876, "NATIONAL CALLING", font(sans_b, 16), GOLD, anchor="ra")

out = HERE / "national-calling-media-ownership-chart.png"
img.save(out)
print(f"Wrote {out} {img.size[0]}x{img.size[1]}")
