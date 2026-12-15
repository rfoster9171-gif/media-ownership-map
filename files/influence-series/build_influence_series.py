#!/usr/bin/env python3
"""Minimal-text 'who influences what' series. Data: ../database/*.json (verified counts asserted)."""
import io, json, math, os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
import cairosvg

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
DB = HERE.parent / "database"
W, H = 1600, 900
NAVY, RED, GOLD, PARCH, INK, GREY = (13,33,64), (178,34,52), (196,154,60), (247,241,227), (25,28,36), (105,105,105)
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

def font(p, s): return ImageFont.truetype(p, s)
def text(d, xy, s, f, fill=INK, anchor="mm"): d.text(xy, s, font=f, fill=fill, anchor=anchor)
def fit_font(d, s, path, max_w, start):
    size = start
    while size > 10 and d.textlength(s, font=font(path, size)) > max_w: size -= 2
    return font(path, size)

def load_logo(slug):
    for ext in ("svg", "png", "jpg", "jpeg", "webp"):
        p = ASSETS / "logos" / f"{slug}.{ext}"
        if p.exists():
            if ext == "svg":
                png = cairosvg.svg2png(url=str(p), output_width=900)
                im = Image.open(io.BytesIO(png)).convert("RGBA")
            else:
                im = Image.open(p).convert("RGBA")
            bbox = im.getbbox()
            return im.crop(bbox) if bbox else im
    raise FileNotFoundError(slug)

def paste_contain(base, im, box, pad=14):
    x0,y0,x1,y1 = box; w,h = x1-x0-2*pad, y1-y0-2*pad
    s = min(w/im.width, h/im.height)
    nw, nh = max(1,int(im.width*s)), max(1,int(im.height*s))
    r = im.resize((nw,nh), Image.LANCZOS)
    base.paste(r, (x0+(x1-x0-nw)//2, y0+(y1-y0-nh)//2), r if r.mode=="RGBA" else None)

def photo(slug, folder="people"):
    return Image.open(ASSETS/folder/f"{slug}.jpg").convert("RGB")

def paste_photo(base, im, box, focus_y=0.18):
    x0,y0,x1,y1 = box; w,h = x1-x0, y1-y0
    s = max(w/im.width, h/im.height)
    nw,nh = int(im.width*s+0.5), int(im.height*s+0.5)
    r = im.resize((nw,nh), Image.LANCZOS)
    left = (nw-w)//2; top = int((nh-h)*focus_y)
    base.paste(r.crop((left,top,left+w,top+h)), (x0,y0))

def card(d, box, fill=(255,255,255), outline=(215,205,185), width=2, radius=18, dashed=False):
    if not dashed:
        d.rounded_rectangle(box, radius, fill=fill, outline=outline, width=width); return
    x0,y0,x1,y1 = box
    d.rounded_rectangle(box, radius, fill=fill)
    # dashed border (straight segments; corners approximated)
    for x in range(x0+radius, x1-radius, 22):
        d.line([(x,y0),(min(x+12,x1-radius),y0)], fill=outline, width=width)
        d.line([(x,y1),(min(x+12,x1-radius),y1)], fill=outline, width=width)
    for y in range(y0+radius, y1-radius, 22):
        d.line([(x0,y),(x0,min(y+12,y1-radius))], fill=outline, width=width)
        d.line([(x1,y),(x1,min(y+12,y1-radius))], fill=outline, width=width)

def arrow(d, p1, p2, style="solid", color=RED, width=7, pattern=None, head=22):
    x1,y1 = p1; x2,y2 = p2
    length = math.hypot(x2-x1, y2-y1); ux,uy = (x2-x1)/length, (y2-y1)/length
    ex,ey = x2-ux*head*0.7, y2-uy*head*0.7
    if style == "solid":
        d.line([p1,(ex,ey)], fill=color, width=width)
    else:
        # Short arrows need a tighter pattern + smaller head, or a single
        # dash/dot merges with the head and reads as solid.
        dash, gap = pattern if pattern else ((16,11) if style=="dashed" else (2,12))
        t = 0
        while t < length-head*0.7:
            t2 = min(t+dash, length-head*0.7)
            d.line([(x1+ux*t,y1+uy*t),(x1+ux*t2,y1+uy*t2)], fill=color, width=width if style=="dashed" else width+2)
            t += dash+gap
    px,py = -uy,ux; hw = 13*head/22
    d.polygon([(x2,y2),(ex+px*hw,ey+py*hw),(ex-px*hw,ey-py*hw)], fill=color)

def canvas(title, n, subtitle=""):
    im = Image.new("RGB",(W,H),PARCH); d = ImageDraw.Draw(im)
    d.rectangle([0,0,W,112], fill=NAVY); d.rectangle([0,112,W,118], fill=GOLD)
    if subtitle:
        text(d,(48,42),title,fit_font(d,title,SERIF,1280,46),(255,255,255),anchor="lm")
        text(d,(50,86),subtitle,font(SANS,20),(210,218,235),anchor="lm")
    else:
        text(d,(48,56),title,fit_font(d,title,SERIF,1280,54),(255,255,255),anchor="lm")
    text(d,(1545,56),f"{n}/5",font(SANSB,34),GOLD,anchor="rm")
    # footer + legend
    d.rectangle([0,852,W,H], fill=NAVY)
    lx = 48
    for style,label in [("solid","controls"),("dashed","funds"),("dotted","licenses")]:
        arrow(d,(lx,876),(lx+52,876),style,(255,255,255),5)
        text(d,(lx+62,876),label,font(SANS,19),(255,255,255),anchor="lm"); lx += 62+int(d.textlength(label,font=font(SANS,19)))+38
    text(d,(1552,876),"Dec 2026 · Top 25 U.S. political outlets by audience band",font(SANS,18),(210,218,235),anchor="rm")
    return im,d

def logo_card(im,d,slug,box):
    card(d,box); paste_contain(im,load_logo(slug),box,16)

def person_block(im,d,slug,name,box,folder="people",focus_y=0.15):
    x0,y0,x1,y1 = box
    card(d,box)
    paste_photo(im,photo(slug,folder),(x0+6,y0+6,x1-6,y1-46),focus_y)
    text(d,((x0+x1)//2,y1-23),name,fit_font(d,name,SANSB,x1-x0-16,25),NAVY)

def tile(d,box,lines,sub=""):
    x0,y0,x1,y1 = box
    d.rounded_rectangle(box,18,fill=NAVY,outline=GOLD,width=3)
    cy=(y0+y1)//2 - (16 if sub else 0)
    for i,ln in enumerate(lines):
        text(d,((x0+x1)//2,cy+(i-(len(lines)-1)/2)*40),ln,fit_font(d,ln,SERIF,x1-x0-24,34),(255,255,255))
    if sub: text(d,((x0+x1)//2,y1-30),sub,font(SANS,19),GOLD)

# ---------- coverage assertions from database ----------
outlets = {o["name"] for o in json.loads((DB/"outlets.json").read_text())}
creators = {c["name"] for c in json.loads((DB/"creators.json").read_text())}
img1 = {"Fox News","The Wall Street Journal","New York Post","NBC News","MS NOW","Telemundo","CNN","CBS News"}
img2 = {"The Washington Post","Politico","Newsmax","The Atlantic"}
img3 = {"The New York Times","The Guardian","Reuters","Newsweek","The Daily Wire"}
img4 = {"ABC News","USA Today","The Hill","Univision","Associated Press","PBS","NPR","BBC News"}
assert [len(s) for s in (img1,img2,img3,img4)] == [8,4,5,8]
assert img1|img2|img3|img4 == outlets and sum(len(s) for s in (img1,img2,img3,img4)) == 25
img5 = {"Joe Rogan","Tucker Carlson","Ben Shapiro","MeidasTouch","Pod Save America","Megyn Kelly","Benny Johnson","Brian Tyler Cohen","Theo Von","Shawn Ryan"}
assert img5 == creators and len(img5) == 10

# ---------- 1 ----------
im,d = canvas("8 outlets. 3 controllers.",1)
cols = [
    ([("lachlan-murdoch","Lachlan Murdoch")], ["fox-news","wall-street-journal","new-york-post"]),
    ([("brian-l-roberts","Brian L. Roberts")], ["nbc-news","ms-now","telemundo"]),
    ([("lawrence-j-ellison","Lawrence J. Ellison"),("david-ellison","David Ellison")], ["cnn","cbs-news"]),
]
for i,(people,logos) in enumerate(cols):
    x0 = 48+i*512; x1 = x0+464; cx=(x0+x1)//2
    if len(people)==1:
        person_block(im,d,people[0][0],people[0][1],(cx-150,140,cx+150,430))
    else:
        person_block(im,d,people[0][0],people[0][1],(x0,140,cx-8,430))
        person_block(im,d,people[1][0],people[1][1],(cx+8,140,x1,430),focus_y=0.05)
        text(d,(cx+142,453),"Ellison family · Skydance",font(SANSB,22),NAVY)
    top = 492 if len(people)>1 else 470
    lh = (828-top-(len(logos)-1)*14)//len(logos)
    spine = x0+8
    centers = [top+j*(lh+14)+lh//2 for j in range(len(logos))]
    ey = 476 if len(people)>1 else 456
    d.line([(cx,438),(cx,ey),(spine,ey),(spine,centers[-1])],fill=RED,width=6,joint="curve")
    for j,slug in enumerate(logos):
        y0 = top+j*(lh+14)
        logo_card(im,d,slug,(x0+30,y0,x1-22,y0+lh))
        arrow(d,(spine,centers[j]),(x0+26,centers[j]))
im.save(HERE/"01-three-controllers.png")

# ---------- 2 ----------
im,d = canvas("One owner. One outlet.",2)
items = [("jeff-bezos","Jeff Bezos","washington-post"),
         ("mathias-dopfner","Mathias Döpfner","politico"),
         ("christopher-ruddy","Christopher Ruddy","newsmax"),
         ("laurene-powell-jobs","Laurene Powell Jobs","atlantic")]
for i,(slug,name,logo) in enumerate(items):
    x0=48+i*384; x1=x0+352; cx=(x0+x1)//2
    person_block(im,d,slug,name,(x0,140,x1,560))
    if i==3: text(d,(cx,586),"Emerson Collective",font(SANSB,21),GREY)
    arrow(d,(cx,572 if i<3 else 604),(cx,640))
    logo_card(im,d,logo,(x0,646,x1,828))
im.save(HERE/"02-single-controllers-a.png")

# ---------- 3 ----------
im,d = canvas("Trusts, families, founders.",3)
cols3 = [
    ("tile",["Ochs-Sulzberger","Trust"],"","new-york-times"),
    ("tile",["The Scott","Trust"],"","guardian"),
    ("tile",["Woodbridge"],"Thomson family","reuters"),
    ("tile",["Pragad + Davis"],"50 / 50","newsweek"),
    ("photo","ben-shapiro","Ben Shapiro · co-founders","daily-wire"),
]
for i,(kind,a,b,logo) in enumerate(cols3):
    x0=40+i*308; x1=x0+280; cx=(x0+x1)//2
    if kind=="tile": tile(d,(x0,150,x1,470),a,b)
    else:
        person_block(im,d,a,"Ben Shapiro",(x0,150,x1,470))
        text(d,(cx,492),"+ co-founders",font(SANSB,20),GREY)
    arrow(d,(cx,482 if kind=="tile" else 514),(cx,600))
    logo_card(im,d,logo,(x0,606,x1,828))
im.save(HERE/"03-single-controllers-b.png")

# ---------- 4 ----------
im,d = canvas("No single controller.",4,"Widely held · member-governed · public")
grid = [("abc-news","widely held"),("usa-today","widely held"),("hill","widely held"),("univision","shared governance"),
        ("associated-press","member cooperative"),("pbs","member-governed"),("npr","member-governed"),("bbc-news","public corporation")]
for i,(slug,sub) in enumerate(grid):
    x0=48+(i%4)*384; y0=150+(i//4)*348; x1=x0+352; y1=y0+316; cx=(x0+x1)//2
    card(d,(x0,y0,x1,y1),outline=GREY,width=3,dashed=True)
    for k in range(9):  # many small holders/members
        px = cx-96+k*24
        d.ellipse([px-6,y0+22,px+6,y0+34],fill=GOLD,outline=NAVY,width=1)
    paste_contain(im,load_logo(slug),(x0+16,y0+48,x1-16,y1-52),14)
    text(d,(cx,y1-28),sub,font(SANSB,21),GREY)
im.save(HERE/"04-no-single-controller.png")

# ---------- 5 ----------
im,d = canvas("Creators: who pays, who controls?",5)
# Panel A: Spotify -licenses-> Rogan (self-controlled)
card(d,(40,140,520,520))
logo_card(im,d,"spotify",(70,166,300,286))
person_block(im,d,"joe-rogan","Joe Rogan",(330,166,490,430),folder="creators")
arrow(d,(302,226),(329,226),"dotted",NAVY,7,pattern=(3,4),head=15)
text(d,(280,472),"self-controlled",font(SANSB,24),NAVY)
# Panel B: Wilks -funds-> Shapiro / Daily Wire
card(d,(545,140,1025,520))
tile(d,(575,166,795,330),["Farris","Wilks"],"founding backer")
person_block(im,d,"ben-shapiro","Ben Shapiro",(835,166,995,430))
logo_card(im,d,"daily-wire",(575,446,795,500))
arrow(d,(685,336),(685,442),"dashed",GOLD,7)
arrow(d,(900,436),(830,462),"solid",RED,6)
text(d,(915,492),"co-founders control",font(SANSB,20),NAVY)
# Panel C: Soros Fund -funds-> MeidasTouch + Pod Save America
card(d,(1050,140,1560,520))
tile(d,(1080,166,1330,330),["Soros Fund","Management"],"")
logo_card(im,d,"meidastouch",(1370,166,1530,330))
logo_card(im,d,"pod-save-america",(1370,352,1530,500))
arrow(d,(1332,248),(1369,248),"dashed",GOLD,7,pattern=(8,6),head=14)
arrow(d,(1336,300),(1364,420),"dashed",GOLD,7)
text(d,(1205,472),"founders control",font(SANSB,22),NAVY)
# Bottom: self-controlled row
text(d,(48,552),"Self-controlled",font(SANSB,28),NAVY,anchor="lm")
row = [("tucker-carlson","Tucker Carlson"),("megyn-kelly","Megyn Kelly"),("benny-johnson","Benny Johnson"),
       ("brian-tyler-cohen","Brian Tyler Cohen"),("theo-von","Theo Von"),("shawn-ryan","Shawn Ryan")]
for i,(slug,name) in enumerate(row):
    x0=40+i*256; x1=x0+232
    person_block(im,d,slug,name,(x0,584,x1,828),folder="creators",focus_y=0.08)
im.save(HERE/"05-creators-money.png")

print("OK 1600x900 x5; outlets 8+4+5+8=25; creators 10")
