"""'Desk' reel (owner, 7 Dec; 10 Dec build): two humans sitting side by side behind a long desk, flat 2D illustration
with clean outlines and soft shading. A worried person asks a direct, scary question; a calm friend who knows the subject
answers with a twist, gives a named example person who did it right, the lesson in 3-4 short lines, one funny reaction
and a warm ending. A new shot every ~2-3 s: wide two-shot, close-up of the speaker, close-up reaction of the listener,
an inset picture panel above the speaker, a pink thought cloud, or a gag (paper storm / shake). Opens on a phone card with
the hook, Malayalam subtitles in a rounded white box, the usual keyword pill and 2.4 s end card.

Variety (owner, 7 Dec: "if A and B do a video today, tomorrow it will be C and D, or C and B, or A and D"):
CAST has 21 fixed-look people; assign() picks the least-recently-used pair (never the same pair within the last 8 desk
reels, people from the previous reel avoided), rotates roles, and picks the least-recently-used ROOM (10 rooms, each with
wall colours, morning / evening / night light and its own desk items). History = the desk items in library/manifest.json
(build.py passes it). Scripts never name the two cast members (they are chosen at build time); the knower's role shows
on their name chip ("മീര · CA"). The example person's name (EXAMPLES) is written into the dialogue by the writer,
least-recently-used first (ai_writer.next_examples).

Script line = (who, shot, text): who "W" (worried) or "K" (knows); shot one of
  "wide" | "close" | "react:<expr>" (listener's face) | "panel:<pic>" | "think:<pic>" | "gag:papers" | "gag:shake"
"""
import math, os, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from common import *
from voice import say, voice_for, is_female

SS = 2
OUT = (38, 32, 44)            # outline colour
DESK_Y = 1060                 # scene y of the desk's front edge (wide shot)
SDL = 690                     # sprite y that sits on that edge
PW, PH = 600, 760             # sprite canvas (1x)
SW, SC = 0.82, 1.55           # wide / close-up sprite scale
XL, XR = 300, 780             # wide-shot centres of the left / right person
COL = {"W": (240, 140, 50), "K": (34, 160, 150)}

# ------------------------------------------------------------------ cast (fixed looks: a recurring person is recognisable)
# cats = subjects this person can explain (as the knower); role = their name-chip label when they explain.
_C = [
    # key,       name,       f, age, skin,            hair,          hair_c,          face,         specs,  top,         top_c,            extra
    ("arjun",    "അർജുൻ",   0, 26, (214, 160, 120), "puff",        (28, 24, 24),    "",           "",     "hoodie",    (52, 70, 120),   dict(cats=["startup"], role="ആപ്പ് ഫൗണ്ടർ")),
    ("fathima",  "ഫാത്തിമ",  1, 28, (222, 172, 132), "hijab",       (40, 130, 130),  "",           "",     "churidar",  (236, 120, 100), dict(cats=["trade"], role="ഓൺലൈൻ സെല്ലർ")),
    ("george",   "ജോർജ്",    0, 58, (198, 144, 104), "receding",    (196, 196, 192), "must",       "rect", "shirt",     (246, 246, 240), dict(cats=["trade", "tax", "legal", "hr"], role="ബിസിനസുകാരൻ", pen=True)),
    ("meera",    "മീര",      1, 34, (236, 188, 150), "bob",         (40, 30, 28),    "",           "round", "blazer",   (128, 36, 56),   dict(cats=["tax", "startup"], role="CA", earrings=True)),
    ("rasheed",  "റഷീദ്",    0, 45, (172, 118, 80),  "short",       (30, 26, 26),    "beard",      "",     "kurta",     (110, 120, 70),  dict(cats=["gulf", "trade"], role="ട്രേഡിങ് ബിസിനസ്")),
    ("lakshmi",  "ലക്ഷ്മി",   1, 52, (190, 135, 95),  "bun",         (70, 66, 66),    "",           "",     "saree",     (40, 140, 100),  dict(cats=["trade", "hr"], role="ബേക്കറി ഉടമ", bindi=True, earrings=True)),
    ("varun",    "വരുൺ",     0, 31, (222, 172, 132), "side",        (34, 28, 26),    "stubble",    "rect", "denim",     (70, 110, 170),  dict(cats=["startup"], role="മെന്റർ")),
    ("sherin",   "ഷെറിൻ",    1, 24, (242, 200, 166), "ponytail",    (52, 34, 28),    "",           "",     "churidar",  (246, 190, 52),  dict(cats=[], role="", earrings=True, dupatta=(232, 110, 150))),
    ("hari",     "ഹരി",      0, 63, (214, 160, 120), "bald",        (226, 226, 222), "must",       "round", "check",    (90, 130, 200),  dict(cats=["tax", "trade", "gulf"], role="ബാങ്ക് മാനേജർ")),
    ("deepthi",  "ദീപ്തി",    1, 38, (198, 144, 104), "long",        (26, 22, 22),    "",           "",     "advocate",  (30, 30, 36),    dict(cats=["legal"], role="വക്കീൽ", bindi=True)),
    ("sreenath", "ശ്രീനാഥ്",  0, 36, (160, 108, 72),  "short",       (26, 22, 22),    "must",       "",     "check",     (200, 70, 60),   dict(cats=["trade"], role="കടയുടമ")),
    ("ancy",     "ആൻസി",     1, 30, (236, 188, 150), "curly",       (60, 36, 26),    "",           "",     "churidar",  (160, 130, 200), dict(cats=["hr"], role="HR മാനേജർ", earrings=True, dupatta=(250, 236, 200))),
    ("muhsin",   "മുഹ്സിൻ",   0, 22, (190, 135, 95),  "puff",        (30, 26, 24),    "",           "",     "hoodie",    (232, 120, 60),  dict(cats=[], role="", headphones=True)),
    ("gayathri", "ഗായത്രി",   1, 42, (214, 160, 120), "bun",         (30, 26, 26),    "",           "rect", "saree",     (60, 110, 200),  dict(cats=["tax"], role="അക്കൗണ്ടന്റ്", bindi=True)),
    ("basil",    "ബേസിൽ",    0, 29, (236, 188, 150), "short",       (40, 30, 24),    "beard",      "round", "tshirt",   (40, 44, 52),    dict(cats=["startup"], role="ടെക് ഫൗണ്ടർ", lanyard=True)),
    ("salma",    "സൽമ",      1, 48, (222, 172, 132), "hijab",       (120, 40, 70),   "",           "rect", "abaya",     (40, 46, 80),    dict(cats=["gulf", "trade"], role="ദുബായിൽ ബിസിനസ്")),
    ("gopi",     "ഗോപി",     0, 65, (172, 118, 80),  "short",       (230, 230, 226), "must",       "",     "mundu",     (248, 248, 242), dict(cats=["trade", "hr"], role="പലചരക്ക് കട")),
    ("devika",   "ദേവിക",    1, 27, (242, 200, 166), "pixie",       (30, 24, 22),    "",           "",     "blazer",    (214, 160, 50),  dict(cats=["startup", "legal"], role="ഫൗണ്ടർ", earrings=True)),
    ("shwetha",  "ശ്വേത",     1, 33, (160, 108, 72),  "braid",       (24, 20, 20),    "",           "round", "advocate", (30, 30, 36),    dict(cats=["legal"], role="വക്കീൽ", nosestud=True)),
    ("fahad",    "ഫഹദ്",     0, 27, (198, 144, 104), "puff",        (24, 20, 20),    "stubble",    "",     "check",     (60, 150, 90),   dict(cats=[], role="")),
    ("jisha",    "ജിഷ",      1, 35, (190, 135, 95),  "long",        (30, 24, 22),    "",           "",     "churidar",  (214, 64, 72),   dict(cats=[], role="", bindi=True, dupatta=(250, 210, 120))),
]
CAST = {k: dict(key=k, name=n, f=bool(f), age=a, skin=sk, hair=h, hair_c=hc, face=fa, specs=sp, top=t, top_c=tc, **ex)
        for k, n, f, a, sk, h, hc, fa, sp, t, tc, ex in _C}

# which subjects a topic needs from the knower (topics.py DIRS keys); a topic with none listed takes trade / startup people
_TC = {
    "tax": "gst acc roc pay fp val cap esop price ud co",
    "legal": "nda cfa contract clause tm sweat staff team jobsafe b2b co",
    "hr": "hire intern team staff pay jobsafe",
    "startup": "sui sk inv raise deck dr idea lean gtm inc fundfit dpr hacks web val cap esop co",
    "trade": "gst fssai kl iec pg price gtm b2b hacks ud co fundfit dpr",
    "gulf": "nri iec hacks",
}
def topic_cats(t):
    c = {k for k, v in _TC.items() if t in v.split()}
    return c or {"trade", "startup"}
def knowers(t): return [k for k, c in CAST.items() if set(c["cats"]) & topic_cats(t)]
def worriers(t): return [k for k, c in CAST.items() if not set(c["cats"]) & topic_cats(t)]

# the "named example person" in the story (never a cast name); the writer takes the least-recently-used one
EXAMPLES = ["രാഹുൽ", "അനു", "നിഖിൽ", "നേഹ", "ശരത്", "ദിവ്യ", "വിഷ്ണു", "രേഷ്മ", "ജിതിൻ", "അഞ്ജന", "ഫൈസൽ", "ആതിര", "ഷമീർ", "നിമ്മി",
            "ടോണി", "കാവ്യ", "കിരൺ", "ടീന", "അഖിൽ", "ഷബ്ന", "ജോബി", "റിയ", "ആഷിക്", "അശ്വതി", "സുജിത്", "നീതു", "ഇർഫാൻ", "ആരതി", "അനൂപ്", "ഹന്ന"]

EXPRS = ["shock", "hands", "mouth", "eyeroll", "laugh", "think", "smile", "worried"]
GAGS = ["papers", "shake"]
PICS = ["docs", "rejected", "approved", "office", "shop", "bank", "phone", "calendar", "split", "tick", "cross", "laptop", "notice",
        "clock", "students", "jobseekers", "gulf", "idea", "growth", "shield", "scale", "handshake", "certificate", "bakery", "team",
        "signature", "delivery", "brand", "home", "warning", "food", "chat", "search", "queue"]

def shot_ok(shot):
    if shot in ("wide", "close"): return True
    k, _, v = str(shot).partition(":")
    return (k == "react" and v in EXPRS) or (k in ("panel", "think") and v in PICS) or (k == "gag" and v in GAGS)

# ------------------------------------------------------------------ drawing helper (2x supersampled, outlined shapes)
class Pen:
    def __init__(self, w, h, bg=(0, 0, 0, 0), ss=SS):
        self.w, self.h, self.ss = w, h, ss
        self.im = Image.new("RGBA", (w * ss, h * ss), bg); self.d = ImageDraw.Draw(self.im)
    def P(self, v): return [x * self.ss for x in v]
    def _ol(self, ol, w): return (OUT if ol is True else ol) if w else None
    def rect(self, b, fill, ol=True, w=3, r=0):
        o = self._ol(ol, w)
        if r: self.d.rounded_rectangle(self.P(b), r * self.ss, fill=fill, outline=o, width=int(w * self.ss) if o else 0)
        else: self.d.rectangle(self.P(b), fill=fill, outline=o, width=int(w * self.ss) if o else 0)
    def ell(self, b, fill, ol=True, w=3):
        o = self._ol(ol, w); self.d.ellipse(self.P(b), fill=fill, outline=o, width=int(w * self.ss) if o else 0)
    def poly(self, pts, fill, ol=True, w=3):
        o = self._ol(ol, w); self.d.polygon(self.P(pts), fill=fill, outline=o, width=int(w * self.ss) if o else 0)
    def line(self, pts, fill=OUT, w=3):
        self.d.line(self.P(pts), fill=fill, width=max(1, int(w * self.ss)), joint="curve")
        if w >= 4:   # round caps
            r = w * self.ss / 2
            for i in (0, len(pts) - 2):
                x, y = pts[i] * self.ss, pts[i + 1] * self.ss; self.d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
    def limb(self, pts, fill, w):   # outlined thick stroke (arm, strap)
        self.line(pts, OUT, w + 6); self.line(pts, fill, w)
    def arc(self, b, a0, a1, fill=OUT, w=3): self.d.arc(self.P(b), a0, a1, fill=fill, width=max(1, int(w * self.ss)))
    def chord(self, b, a0, a1, fill, ol=True, w=3):
        o = self._ol(ol, w); self.d.chord(self.P(b), a0, a1, fill=fill, outline=o, width=int(w * self.ss) if o else 0)
    def pie(self, b, a0, a1, fill, ol=True, w=3):
        o = self._ol(ol, w); self.d.pieslice(self.P(b), a0, a1, fill=fill, outline=o, width=int(w * self.ss) if o else 0)
    def shade(self, kind, b, shift, col, alpha=0.32):
        """soft shading: the part of the shape NOT covered by the same shape moved by shift gets a darker tone"""
        m1 = Image.new("L", self.im.size, 0); m2 = Image.new("L", self.im.size, 0)
        b2 = [b[i] + shift[i % 2] for i in range(len(b))]
        for m, bb in ((m1, b), (m2, b2)):
            dd = ImageDraw.Draw(m)
            if kind == "ell": dd.ellipse(self.P(bb), fill=255)
            elif kind == "rect": dd.rounded_rectangle(self.P(bb), 60 * self.ss, fill=255)
            else: dd.polygon(self.P(bb), fill=255)
        m = ImageChops.subtract(m1, m2).filter(ImageFilter.GaussianBlur(3 * self.ss)).point(lambda v: int(v * alpha))
        m = ImageChops.multiply(m, m1)
        layer = Image.new("RGBA", self.im.size, col + (0,)); layer.putalpha(m); self.im.alpha_composite(layer)
    def done(self): return self.im.resize((self.w, self.h), Image.LANCZOS)

def dk(c, k=0.78): return tuple(max(0, int(v * k)) for v in c[:3])
def lt(c, k=0.35): return tuple(min(255, int(v + (255 - v) * k)) for v in c[:3])

# ------------------------------------------------------------------ people (bust behind the desk, looking right)
def person(L, expr="neutral", mouth=0, blink=False):
    p = Pen(PW, PH); cx, hy = 300, 250
    sk, hc, tc = L["skin"], L["hair_c"], L["top_c"]
    hijab = L["hair"] == "hijab"
    # hair / scarf / hood behind the head
    if L["hair"] in ("long",): p.rect([cx - 118, hy - 80, cx + 118, hy + 230], hc, r=70)
    if L["hair"] == "braid": p.rect([cx + 70, hy + 40, cx + 120, hy + 300], hc, r=24)
    if L["hair"] == "ponytail": p.ell([cx + 70, hy - 110, cx + 150, hy + 60], hc)
    if L["hair"] == "curly":
        for a in range(0, 360, 30): r = math.radians(a); p.ell([cx + 108 * math.cos(r) - 40, hy - 20 + 110 * math.sin(r) - 40, cx + 108 * math.cos(r) + 40, hy - 20 + 110 * math.sin(r) + 40], hc, ol=False)
    if hijab: p.poly([cx - 130, hy + 40, cx + 130, hy + 40, cx + 175, 470, cx - 175, 470], hc)
    if L["top"] == "hoodie": p.rect([cx - 120, 330, cx + 120, 420], dk(tc, 0.85), r=50)
    # torso
    top = tc if L["top"] not in ("saree",) else lt(tc, 0.15)
    p.rect([cx - 150, 380, cx + 150, 800], top, r=80); p.shade("rect", [cx - 150, 380, cx + 150, 800], (-40, 0), dk(top, 0.55), 0.35)
    t = L["top"]
    if t == "shirt" or t == "check" or t == "mundu":
        if t == "check":
            lc = dk(tc, 0.7)
            for k in range(1, 7): p.line([cx - 150 + k * 43, 390, cx - 150 + k * 43, 790], lc, 4); p.line([cx - 146, 380 + k * 55, cx + 146, 380 + k * 55], lc, 4)
            p.rect([cx - 150, 380, cx + 150, 800], None, r=80)
        p.poly([cx - 70, 385, cx, 450, cx - 30, 470, cx - 86, 410], lt(tc, 0.2)); p.poly([cx + 70, 385, cx, 450, cx + 30, 470, cx + 86, 410], lt(tc, 0.2))
        for y in (480, 540, 600): p.ell([cx - 6, y, cx + 6, y + 12], dk(tc, 0.6), ol=False)
        if L.get("pen"): p.rect([cx + 60, 470, cx + 70, 520], (40, 90, 200), w=2)
        if t == "mundu": p.poly([cx - 152, 400, cx - 90, 382, cx - 20, 800, cx - 110, 800], (250, 250, 245)); p.line([cx - 140, 420, cx - 80, 800], (214, 170, 60), 6)
    elif t == "hoodie":
        p.poly([cx - 70, 385, cx, 470, cx + 70, 385], dk(tc, 0.8)); p.line([cx - 30, 440, cx - 34, 540], (240, 240, 240), 4); p.line([cx + 30, 440, cx + 34, 540], (240, 240, 240), 4)
        p.rect([cx - 90, 600, cx + 90, 700], dk(tc, 0.88), r=20)
    elif t == "kurta":
        p.rect([cx - 40, 380, cx + 40, 400], dk(tc, 0.8), w=2); p.rect([cx - 12, 400, cx + 12, 560], dk(tc, 0.85), w=2)
        for y in (430, 480, 530): p.ell([cx - 5, y, cx + 5, y + 10], (230, 210, 150), ol=False)
    elif t == "blazer":
        p.poly([cx - 60, 385, cx + 60, 385, cx, 560], (248, 248, 244))
        p.poly([cx - 70, 384, cx - 10, 560, cx - 60, 590, cx - 120, 420], dk(tc, 0.85)); p.poly([cx + 70, 384, cx + 10, 560, cx + 60, 590, cx + 120, 420], dk(tc, 0.85))
    elif t == "advocate":
        p.poly([cx - 60, 385, cx + 60, 385, cx, 560], (248, 248, 248))
        p.rect([cx - 22, 400, cx - 3, 470], (255, 255, 255), w=2); p.rect([cx + 3, 400, cx + 22, 470], (255, 255, 255), w=2)
        p.poly([cx - 70, 384, cx - 12, 560, cx - 60, 600, cx - 120, 420], (54, 54, 62)); p.poly([cx + 70, 384, cx + 12, 560, cx + 60, 600, cx + 120, 420], (54, 54, 62))
    elif t == "denim":
        p.poly([cx - 64, 385, cx + 64, 385, cx + 40, 800, cx - 40, 800], (246, 246, 240))
        p.poly([cx - 70, 384, cx - 40, 800, cx - 80, 800, cx - 120, 420], dk(tc, 0.85)); p.poly([cx + 70, 384, cx + 40, 800, cx + 80, 800, cx + 120, 420], dk(tc, 0.85))
        p.rect([cx - 120, 480, cx - 70, 520], dk(tc, 0.7), w=2); p.rect([cx + 70, 480, cx + 120, 520], dk(tc, 0.7), w=2)
    elif t == "tshirt":
        p.chord([cx - 50, 350, cx + 50, 420], 0, 180, dk(tc, 0.7))
    elif t == "churidar":
        p.chord([cx - 50, 350, cx + 50, 430], 0, 180, dk(tc, 0.75))
        du = L.get("dupatta") or lt(tc, 0.5)
        p.poly([cx - 152, 400, cx - 100, 384, cx - 70, 800, cx - 130, 800], du); p.poly([cx + 152, 400, cx + 100, 384, cx + 70, 800, cx + 130, 800], du)
    elif t == "saree":
        p.chord([cx - 50, 350, cx + 50, 430], 0, 180, dk(tc, 0.7))
        p.poly([cx - 152, 410, cx - 90, 382, cx + 150, 660, cx + 150, 800, cx + 60, 800], tc)
        p.line([cx - 92, 384, cx + 148, 662], (230, 180, 60), 10)
    elif t == "abaya":
        p.poly([cx - 60, 385, cx + 60, 385, cx, 470], dk(tc, 0.7))
    if L.get("lanyard"): p.line([cx - 50, 390, cx, 540], (230, 70, 70), 6); p.line([cx + 50, 390, cx, 540], (230, 70, 70), 6); p.rect([cx - 28, 535, cx + 28, 610], (250, 250, 250), w=3, r=6)
    # neck + head
    if not hijab:
        p.rect([cx - 34, 320, cx + 34, 400], dk(sk, 0.86), w=3); p.shade("rect", [cx - 34, 320, cx + 34, 400], (0, 30), dk(sk, 0.6), 0.3)
    if L.get("headphones"): p.limb([cx - 110, 420, cx - 60, 370, cx + 60, 370, cx + 110, 420], (40, 40, 46), 14); p.ell([cx - 140, 380, cx - 80, 450], (60, 60, 70)); p.ell([cx + 80, 380, cx + 140, 450], (60, 60, 70))
    if hijab: p.ell([cx - 132, hy - 140, cx + 132, hy + 140], L["hair_c"]); p.shade("ell", [cx - 132, hy - 140, cx + 132, hy + 140], (-30, -10), dk(L["hair_c"], 0.6), 0.35)
    if not hijab:
        for s in (-1, 1): p.ell([cx + s * 100 - 20, hy - 10, cx + s * 100 + 20, hy + 44], sk)
        if L.get("earrings"):
            for s in (-1, 1): p.ell([cx + s * 100 - 7, hy + 40, cx + s * 100 + 7, hy + 54], (240, 196, 60), w=2)
    fb = [cx - 100, hy - 112, cx + 100, hy + 112] if not hijab else [cx - 88, hy - 98, cx + 88, hy + 108]
    p.ell(fb, sk); p.shade("ell", fb, (-34, -18), dk(sk, 0.62), 0.34)
    # hair on top
    h = L["hair"]
    if h == "puff":
        p.chord([cx - 108, hy - 150, cx + 108, hy + 10], 180, 360, hc); p.ell([cx - 70, hy - 168, cx + 60, hy - 86], hc, ol=False); p.ell([cx - 10, hy - 172, cx + 96, hy - 90], hc, ol=False)
        p.rect([cx - 104, hy - 72, cx - 86, hy + 6], hc, ol=False); p.rect([cx + 86, hy - 72, cx + 104, hy + 6], hc, ol=False)
    elif h in ("short", "side"):
        p.chord([cx - 106, hy - 134, cx + 106, hy + 26], 180, 360, hc); p.rect([cx - 104, hy - 62, cx - 86, hy + 8], hc, ol=False); p.rect([cx + 86, hy - 62, cx + 104, hy + 8], hc, ol=False)
        if h == "side": p.poly([cx - 100, hy - 60, cx + 20, hy - 128, cx + 106, hy - 70, cx + 104, hy - 40, cx - 40, hy - 70], hc, ol=False); p.line([cx - 30, hy - 122, cx - 50, hy - 70], dk(hc, 1.6) if sum(hc) < 120 else dk(hc), 3)
    elif h == "receding":
        for s in (-1, 1): p.chord([cx + s * 72 - 40, hy - 90, cx + s * 72 + 40, hy + 20], 90 if s > 0 else 270, 270 if s > 0 else 90, hc, ol=False)
        p.arc([cx - 104, hy - 116, cx + 104, hy + 100], 200, 250, hc, 18); p.arc([cx - 104, hy - 116, cx + 104, hy + 100], 290, 340, hc, 18)
    elif h == "bald":
        for s in (-1, 1): p.chord([cx + s * 78 - 34, hy - 50, cx + s * 78 + 34, hy + 34], 90 if s > 0 else 270, 270 if s > 0 else 90, hc, ol=False)
    elif h in ("bun",):
        p.chord([cx - 106, hy - 126, cx + 106, hy + 40], 180, 360, hc); p.ell([cx - 52, hy - 188, cx + 52, hy - 100], hc)
        p.line([cx, hy - 122, cx, hy - 66], lt(hc, 0.3), 4)
    elif h == "bob":
        p.chord([cx - 116, hy - 132, cx + 116, hy + 130], 180, 360, hc); p.rect([cx - 116, hy - 10, cx - 82, hy + 80], hc, r=14); p.rect([cx + 82, hy - 10, cx + 116, hy + 80], hc, r=14)
        p.poly([cx - 100, hy - 50, cx + 60, hy - 110, cx + 110, hy - 40, cx - 20, hy - 70], hc, ol=False)
    elif h == "pixie":
        p.chord([cx - 108, hy - 132, cx + 108, hy + 30], 180, 360, hc); p.poly([cx - 104, hy - 40, cx + 40, hy - 120, cx + 108, hy - 30, cx + 30, hy - 60], hc, ol=False)
    elif h in ("long", "ponytail", "braid", "curly"):
        p.chord([cx - 108, hy - 130, cx + 108, hy + 40], 180, 360, hc)
        if h == "curly":
            for x in range(-90, 100, 40): p.ell([cx + x - 26, hy - 140, cx + x + 26, hy - 88], hc, ol=False)
        else: p.line([cx - 4, hy - 126, cx + 10, hy - 70], lt(hc, 0.25), 3)
    elif hijab:
        p.chord([cx - 94, hy - 108, cx + 94, hy + 4], 180, 360, hc)
    # face
    ey = hy + 6; gx = 6   # gaze to the right (toward the partner)
    if expr in ("eyeroll",): gaze = (0, -12)
    elif expr == "think": gaze = (10, -10)
    else: gaze = (gx, 2)
    big = expr in ("shock", "hands", "mouth")
    for s in (-1, 1):
        ex = cx + s * 40
        brow_y = ey - (52 if big else 40); tilt = 0
        if expr == "worried": tilt = -10 * s * -1        # inner ends up
        if expr == "think" and s > 0: brow_y -= 10
        p.line([ex - 22, brow_y + (tilt if s < 0 else 0), ex + 22, brow_y + (tilt if s > 0 else 0)], dk(hc, 0.85) if L["hair"] not in ("bald", "receding") else (110, 100, 96), 7)
        if blink or expr == "laugh":
            if expr == "laugh": p.arc([ex - 18, ey - 12, ex + 18, ey + 16], 200, 340, OUT, 5)
            else: p.line([ex - 17, ey + 2, ex + 17, ey + 2], OUT, 5)
            continue
        rw, rh = (24, 30) if big else (19, 23)
        p.ell([ex - rw, ey - rh, ex + rw, ey + rh], (255, 255, 255), w=3)
        pr = 7 if big else 11
        p.ell([ex + gaze[0] - pr, ey + gaze[1] - pr, ex + gaze[0] + pr, ey + gaze[1] + pr], (34, 28, 30), ol=False)
        p.ell([ex + gaze[0] - pr + 4, ey + gaze[1] - pr + 3, ex + gaze[0] - pr + 9, ey + gaze[1] - pr + 8], (255, 255, 255), ol=False)
        if expr == "eyeroll": p.chord([ex - rw - 2, ey - rh - 2, ex + rw + 2, ey + rh + 2], 200, 340, sk, w=3)
    if L.get("bindi"): p.ell([cx - 7, ey - 66, cx + 7, ey - 52], (200, 40, 50), ol=False)
    p.poly([cx + 4, ey + 10, cx - 10, ey + 46, cx + 12, ey + 48], dk(sk, 0.82), ol=False)
    if L["face"] in ("beard",): p.chord([cx - 96, hy - 6, cx + 96, hy + 132], 0, 180, L["hair_c"])
    if L.get("nosestud"): p.ell([cx - 14, ey + 36, cx - 6, ey + 44], (250, 220, 120), ol=False)
    if expr in ("laugh", "smile", "shock", "hands"): pass
    if expr in ("laugh",) or (expr == "smile" and not mouth):
        p.chord([cx - 34, ey + 50, cx + 34, ey + 100], 0, 180, (120, 36, 46), w=3); p.chord([cx - 20, ey + 78, cx + 20, ey + 100], 0, 180, (226, 110, 118), ol=False)
        if expr == "laugh":
            for s in (-1, 1): p.ell([cx + s * 62 - 16, ey + 30, cx + s * 62 + 16, ey + 50], (240, 140, 140), ol=False)
    my = ey + 72
    if L["face"] == "stubble":
        for k in range(60): a = (k * 137.5) % 180; r = 60 + (k * 7) % 34; p.ell([cx + r * math.cos(math.radians(a)) - 2, hy + 40 + r * math.sin(math.radians(a)) * 0.75 - 2, cx + r * math.cos(math.radians(a)) + 2, hy + 40 + r * math.sin(math.radians(a)) * 0.75 + 2], dk(sk, 0.55), ol=False)
    if expr in ("shock", "hands"): p.ell([cx - 18, my - 12, cx + 18, my + 30], (110, 30, 40), w=3)
    elif expr in ("laugh",) or (expr == "smile" and not mouth): pass
    elif expr == "mouth": pass
    elif mouth:
        o = 12 + 14 * mouth; p.ell([cx - 22, my - 6, cx + 22, my + o], (110, 30, 40), w=3); p.ell([cx - 11, my + o - 12, cx + 11, my + o - 1], (220, 100, 110), ol=False)
    elif expr == "worried": p.arc([cx - 22, my + 2, cx + 22, my + 26], 200, 340, (110, 40, 40), 5)
    elif expr == "eyeroll": p.line([cx - 22, my + 10, cx + 22, my + 4], (110, 40, 40), 5)
    elif expr == "think": p.ell([cx + 6, my + 2, cx + 22, my + 18], (110, 40, 40), ol=False)
    else: p.arc([cx - 26, my - 16, cx + 26, my + 12], 20, 160, (110, 40, 40), 5)
    if L["face"] in ("must", "beard"): p.chord([cx - 44, my - 24, cx + 44, my + 8], 180, 360, L["hair_c"], w=2)
    if L["specs"]:
        for s in (-1, 1):
            b = [cx + s * 40 - 32, ey - 28, cx + s * 40 + 32, ey + 26]
            if L["specs"] == "round": p.ell(b, None, ol=(40, 36, 40), w=5)
            else: p.rect(b, None, ol=(40, 36, 40), w=5, r=10)
        p.line([cx - 8, ey - 4, cx + 8, ey - 4], (40, 36, 40), 5)
    if expr in ("shock", "hands"): p.poly([cx + 118, hy - 70, cx + 104, hy - 30, cx + 132, hy - 30], (120, 200, 240), w=2)   # sweat drop
    # arms
    arm, hand = (tc if t not in ("saree",) else sk), sk
    if t in ("advocate",): arm = (54, 54, 62)
    if t in ("blazer", "denim"): arm = dk(tc, 0.9)
    def hand_at(x, y, r=30, open_=False):
        if open_:
            for k in range(-2, 3): p.limb([x, y, x + k * 13, y - 46 + abs(k) * 6], hand, 12)
        p.ell([x - r, y - r * 0.85, x + r, y + r * 0.85], hand)
    if expr == "hands":
        for s in (-1, 1): p.limb([cx + s * 140, 430, cx + s * 205, 380, cx + s * 190, 250], arm, 50)
        for s in (-1, 1): hand_at(cx + s * 190, 228, 30, True)
    else:
        sides = (-1, 1)
        raised = 1 if expr in ("point",) else None
        for s in sides:
            if expr == "mouth" and s == -1: continue
            if expr == "think" and s == 1: continue
            if raised == s: continue
            p.limb([cx + s * 140, 430, cx + s * 158, 600, cx + s * 70, 655], arm, 50)
            hand_at(cx + s * 52, 655, 30)
        if expr == "mouth": p.limb([cx - 140, 430, cx - 160, 560, cx - 40, ey + 80], arm, 48); hand_at(cx - 6, my + 8, 36)
        if expr == "think": p.limb([cx + 140, 640, cx + 150, 560, cx + 60, ey + 112], arm, 46); hand_at(cx + 40, ey + 112, 30)
    if expr in ("shock",):
        for a in (-150, -120, -60, -30): r = math.radians(a); p.line([cx + 150 * math.cos(r), hy + 150 * math.sin(r), cx + 190 * math.cos(r), hy + 190 * math.sin(r)], OUT, 6)
    return p.done()

# ------------------------------------------------------------------ panel pictures (language-free, no money)
PBG = {"rejected": (255, 232, 228), "cross": (255, 232, 228), "notice": (255, 238, 226), "warning": (255, 244, 214), "approved": (226, 246, 232), "tick": (226, 246, 232),
       "gulf": (255, 226, 200), "idea": (255, 248, 214), "split": (246, 246, 250)}
def pic(name, w=600, h=430):
    p = Pen(w, h, PBG.get(name, (232, 242, 250)) + (255,)); cx, cy = w / 2, h / 2
    paper = (252, 252, 248); red, green, blue, yel = (214, 56, 56), (40, 160, 90), (56, 110, 210), (246, 190, 52)
    def doc(x, y, s=1.0, lines=5):
        p.rect([x, y, x + 150 * s, y + 190 * s], paper, r=8)
        for k in range(lines): p.line([x + 20 * s, y + (38 + k * 28) * s, x + (130 - (k % 2) * 30) * s, y + (38 + k * 28) * s], (170, 176, 190), 5 * s)
    def person_icon(x, y, s=1.0, c=blue):
        p.ell([x - 26 * s, y - 80 * s, x + 26 * s, y - 28 * s], (226, 172, 132)); p.rect([x - 40 * s, y - 24 * s, x + 40 * s, y + 50 * s], c, r=int(26 * s))
    def tick(x, y, r, col=green): p.ell([x - r, y - r, x + r, y + r], col); p.line([x - r * 0.45, y, x - r * 0.1, y + r * 0.38, x + r * 0.5, y - r * 0.38], (255, 255, 255), max(6, r * 0.22))
    def cross(x, y, r, col=red):
        p.ell([x - r, y - r, x + r, y + r], col)
        for s in (-1, 1): p.line([x - r * 0.4, y - s * r * 0.4, x + r * 0.4, y + s * r * 0.4], (255, 255, 255), max(6, r * 0.22))
    if name == "docs":
        for k in range(3): p.rect([140 + k * 18, 250 - k * 50, 460 + k * 18, 340 - k * 50], [(246, 190, 52), (56, 150, 210), (214, 90, 72)][k], r=10)
        doc(250, 60, 0.9); p.rect([330, 50, 346, 100], (160, 160, 170), w=2, r=6)
    elif name in ("rejected", "approved"):
        doc(190, 50, 1.2, 6); c = red if name == "rejected" else green
        p.ell([300, 170, 470, 340], None, ol=c, w=10)
        if name == "rejected": cross(385, 255, 52)
        else: tick(385, 255, 52)
    elif name == "office":
        p.rect([60, 300, 540, 330], (170, 120, 80)); p.rect([300, 170, 470, 290], (60, 64, 76), r=10); p.rect([370, 290, 400, 302], (60, 64, 76), ol=False)
        person_icon(190, 260, 1.4, (90, 150, 110)); p.rect([80, 330, 110, 410], (150, 104, 70)); p.rect([490, 330, 520, 410], (150, 104, 70))
    elif name == "shop":
        p.rect([110, 150, 490, 390], (250, 240, 220)); p.poly([90, 150, 510, 150, 490, 90, 110, 90], red)
        for k in range(6): p.poly([110 + k * 64, 150, 142 + k * 64, 150, 142 + k * 64, 185, 110 + k * 64, 185], [(255, 255, 255), red][k % 2])
        p.rect([150, 220, 270, 390], (130, 90, 60)); p.rect([310, 220, 450, 320], (170, 214, 240))
    elif name == "bank":
        p.poly([100, 160, 300, 60, 500, 160], (220, 220, 214)); p.rect([110, 160, 490, 180], (200, 200, 196))
        for k in range(5): p.rect([135 + k * 74, 190, 165 + k * 74, 340], (240, 240, 236))
        p.rect([90, 340, 510, 380], (200, 200, 196))
    elif name in ("phone", "chat"):
        p.rect([200, 30, 400, 400], (40, 44, 56), r=30); p.rect([215, 70, 385, 360], (236, 244, 250), ol=False)
        p.rect([228, 90, 340, 135], (255, 255, 255), r=14, w=2); p.rect([260, 150, 372, 195], (210, 240, 210), r=14, w=2); p.rect([228, 210, 350, 255], (255, 255, 255), r=14, w=2)
        if name == "phone": p.ell([330, 270, 380, 320], red); p.line([355, 282, 355, 300], (255, 255, 255), 6)
    elif name == "calendar":
        p.rect([140, 70, 460, 380], (255, 255, 255), r=16); p.rect([140, 70, 460, 140], red, r=16); p.rect([140, 110, 460, 140], red, ol=False)
        for k in (200, 400): p.rect([k - 6, 50, k + 6, 100], (90, 90, 100), r=4)
        for r_ in range(3):
            for c in range(5): p.rect([165 + c * 58, 165 + r_ * 66, 205 + c * 58, 205 + r_ * 66], (232, 236, 242), ol=False)
        p.ell([270, 220, 336, 286], None, ol=red, w=7)
    elif name == "split":
        p.rect([0, 0, w / 2, h], (255, 226, 222), ol=False); p.rect([w / 2, 0, w, h], (222, 246, 230), ol=False); p.line([w / 2, 0, w / 2, h], OUT, 5)
        for k in range(9): doc(30 + (k * 53) % 190, 150 + (k * 37) % 120, 0.55, 3)
        person_icon(150, 210, 1.0, (200, 90, 80)); p.poly([196, 120, 186, 150, 206, 150], (120, 200, 240), w=2)
        for k in range(4): doc(40 + k * 48, 270 - k * 10, 0.5, 2)
        person_icon(450, 290, 1.3, (70, 160, 110)); tick(520, 130, 50)
        for s, txt in ((0, "മുമ്പ്"), (1, "ഇപ്പോൾ")):
            im = Image.new("RGBA", (300, 80), (0, 0, 0, 0)); tdraw(ImageDraw.Draw(im), 0, 56, txt, 40, (40, 36, 44))
            p.im.alpha_composite(im.resize((600, 160)), (int((s * 300 + 24) * SS), int(10 * SS)))
    elif name == "tick": tick(cx, cy, 140)
    elif name == "cross": cross(cx, cy, 140)
    elif name == "warning":
        p.poly([300, 50, 480, 370, 120, 370], yel, w=6); p.line([300, 150, 300, 270], OUT, 22); p.ell([288, 300, 312, 324], OUT)
    elif name == "laptop":
        p.rect([150, 70, 450, 290], (60, 64, 76), r=14); p.rect([170, 90, 430, 270], (240, 246, 252), ol=False)
        for k in range(4): p.rect([190, 108 + k * 38, 410, 132 + k * 38], (255, 255, 255), w=2, r=4)
        p.poly([110, 300, 490, 300, 520, 340, 80, 340], (150, 156, 170)); p.poly([360, 200, 360, 250, 374, 238, 386, 262, 396, 256, 384, 234, 402, 232], (255, 255, 255), w=3)
    elif name == "notice":
        p.rect([130, 120, 470, 360], (250, 246, 236), r=10); p.poly([130, 120, 300, 260, 470, 120], (240, 232, 214)); p.ell([270, 220, 330, 280], red); p.line([300, 236, 300, 256], (255, 255, 255), 6)
        p.poly([430, 40, 520, 200, 340, 200], yel, w=4); p.line([430, 90, 430, 150], OUT, 12); p.ell([423, 165, 437, 179], OUT)
    elif name == "clock":
        p.ell([160, 70, 440, 350], (255, 255, 255), w=8); p.ell([130, 40, 210, 110], red); p.ell([390, 40, 470, 110], red)
        for a in range(0, 360, 30): r = math.radians(a); p.line([300 + 115 * math.cos(r), 210 + 115 * math.sin(r), 300 + 128 * math.cos(r), 210 + 128 * math.sin(r)], OUT, 5)
        p.line([300, 210, 300, 120], OUT, 9); p.line([300, 210, 370, 240], red, 7)
    elif name == "students":
        for k, c in enumerate([(90, 150, 210), (230, 120, 80), (120, 180, 100)]):
            x = 150 + k * 150; person_icon(x, 300, 1.3, c); p.poly([x - 50, 200, x, 178, x + 50, 200, x, 222], (40, 40, 46))
    elif name in ("jobseekers", "queue"):
        for k in range(4): person_icon(110 + k * 125, 320 - (k % 2) * 6, 1.2, [(90, 150, 210), (230, 120, 80), (120, 180, 100), (150, 110, 190)][k])
        if name == "jobseekers":
            for k in range(4): doc(130 + k * 125, 250, 0.3, 2)
        else: p.rect([520, 150, 580, 400], (130, 90, 60))
    elif name == "gulf":
        for k, hh in enumerate([160, 240, 300, 200, 260, 140]): p.rect([60 + k * 82, 400 - hh, 130 + k * 82, 400], (250, 214, 170) if k % 2 else (236, 190, 150))
        p.poly([300, 40, 320, 130, 280, 130], (240, 230, 220))
        p.poly([190, 70, 240, 40, 262, 40, 236, 78], (255, 255, 255)); p.poly([190, 104, 236, 98, 262, 136, 240, 136], (255, 255, 255))
        p.ell([120, 74, 330, 104], (255, 255, 255)); p.poly([124, 88, 104, 56, 130, 56, 150, 80], (255, 255, 255))
        p.ell([450, 50, 540, 140], (255, 200, 90), ol=False)
    elif name == "idea":
        p.ell([200, 50, 400, 250], (255, 226, 90), w=6); p.rect([250, 240, 350, 320], (190, 190, 200), r=10)
        for a in range(200, 341, 35): r = math.radians(a); p.line([300 + 130 * math.cos(r), 150 + 130 * math.sin(r), 300 + 170 * math.cos(r), 150 + 170 * math.sin(r)], (240, 170, 40), 8)
    elif name == "growth":
        for k, hh in enumerate([80, 130, 190, 260]): p.rect([120 + k * 95, 380 - hh, 190 + k * 95, 380], [(120, 190, 240), (90, 170, 230), (60, 150, 210), green][k])
        p.line([110, 300, 230, 240, 330, 200, 470, 90], red, 10); p.poly([470, 60, 500, 110, 440, 100], red)
    elif name == "shield":
        p.poly([300, 40, 460, 90, 450, 250, 300, 390, 150, 250, 140, 90], (90, 150, 220), w=6); tick(300, 200, 70)
    elif name == "scale":
        p.rect([290, 80, 310, 360], (180, 140, 60)); p.rect([200, 350, 400, 380], (180, 140, 60), r=8); p.line([140, 120, 460, 120], (180, 140, 60), 12)
        for x in (150, 450): p.line([x, 120, x - 50, 240], OUT, 3); p.line([x, 120, x + 50, 240], OUT, 3); p.chord([x - 70, 200, x + 70, 280], 0, 180, (230, 190, 80))
    elif name == "handshake":
        p.rect([40, 190, 200, 260], (90, 130, 200), r=10); p.rect([400, 190, 560, 260], (200, 110, 80), r=10)
        p.rect([190, 180, 330, 270], (226, 172, 132), r=34); p.rect([270, 196, 410, 286], (198, 144, 104), r=34)
        for k in range(3): p.line([300 + k * 22, 200, 300 + k * 22, 240], dk((198, 144, 104), 0.7), 4)
    elif name == "certificate":
        p.rect([110, 60, 490, 340], (255, 252, 240), w=4); p.rect([130, 80, 470, 320], None, ol=(214, 170, 60), w=4)
        for k in range(3): p.line([180, 140 + k * 40, 420 - k * 40, 140 + k * 40], (170, 176, 190), 7)
        p.poly([380, 300, 360, 400, 395, 375, 430, 400, 410, 300], red); p.ell([350, 240, 440, 330], (240, 196, 60))
    elif name in ("bakery", "food"):
        p.rect([140, 340, 460, 360], (200, 200, 206)); p.rect([290, 300, 310, 340], (200, 200, 206))
        if name == "bakery":
            p.rect([170, 200, 430, 300], (250, 220, 230), r=16); p.rect([200, 130, 400, 210], (250, 200, 214), r=14)
            for k in range(5): p.ell([210 + k * 42, 112, 236 + k * 42, 138], red)
        else:
            p.chord([170, 150, 430, 330], 180, 360, (250, 250, 250)); p.ell([270, 120, 330, 160], (200, 200, 206)); p.rect([160, 230, 440, 250], (200, 200, 206))
    elif name == "team":
        for k, c in enumerate([(90, 150, 210), (230, 120, 80), (120, 180, 100)]): person_icon(160 + k * 140, 330 - (k == 1) * 30, 1.6 if k == 1 else 1.4, c)
    elif name == "signature":
        doc(170, 40, 1.4, 5); p.line([240, 330, 270, 300, 290, 330, 320, 290, 350, 330], (40, 60, 160), 6)
        p.poly([380, 330, 500, 210, 520, 230, 400, 350, 375, 355], (230, 170, 50), w=3)
    elif name == "delivery":
        p.rect([90, 180, 380, 330], (220, 170, 110)); p.line([90, 230, 380, 230], dk((220, 170, 110)), 5); p.rect([380, 220, 500, 330], (90, 150, 210), r=10)
        for x in (160, 430): p.ell([x - 34, 310, x + 34, 378], (50, 50, 56))
    elif name == "brand":
        p.poly([140, 120, 380, 120, 470, 220, 380, 320, 140, 320], (246, 190, 52), w=6); p.ell([380, 200, 410, 230], (255, 255, 255))
        pts = [];
        for k in range(10): r = (70 if k % 2 == 0 else 30); a = math.radians(-90 + k * 36); pts += [250 + r * math.cos(a), 220 + r * math.sin(a)]
        p.poly(pts, red, w=3)
    elif name == "home":
        p.poly([120, 200, 300, 60, 480, 200], red); p.rect([150, 200, 450, 380], (250, 240, 220)); p.rect([270, 270, 330, 380], (130, 90, 60)); p.rect([180, 230, 240, 290], (170, 214, 240))
    elif name == "search":
        doc(140, 50, 1.4, 6); p.ell([290, 150, 440, 300], (210, 236, 250), ol=OUT, w=10); p.line([425, 285, 500, 360], OUT, 22)
    p.rect([0, 0, w - 1, h - 1], None, w=0)
    return p.done()

# ------------------------------------------------------------------ rooms
ROOMS = {   # key: (label, wall colours, lights, ambience)
    "homeoffice": ("home office", [(34, 44, 78), (52, 62, 92), (70, 54, 84)], ["night", "evening"], "night"),
    "shop": ("shop counter", [(240, 226, 196), (214, 236, 226), (250, 222, 200)], ["morning", "evening"], "street"),
    "gulfflat": ("Gulf flat", [(238, 226, 206), (222, 214, 236), (240, 236, 226)], ["evening", "night"], "ac"),
    "hostel": ("college hostel", [(204, 230, 210), (220, 214, 242), (246, 230, 200)], ["night", "morning"], "room"),
    "chaistall": ("chai stall", [(156, 206, 236), (250, 196, 150), (60, 70, 110)], ["morning", "evening", "night"], "street"),
    "cabin": ("office cabin", [(200, 214, 226), (226, 220, 206), (190, 210, 200)], ["morning", "evening"], "ac"),
    "sitting": ("family sitting room", [(250, 230, 170), (240, 212, 214), (214, 232, 208)], ["morning", "evening", "night"], "room"),
    "cowork": ("co-working space", [(236, 236, 232), (210, 226, 236), (232, 222, 210)], ["morning", "evening"], "busy"),
    "bakery": ("bakery kitchen", [(250, 236, 214), (236, 222, 240), (226, 242, 236)], ["morning", "evening"], "room"),
    "veranda": ("Kerala veranda", [(244, 228, 196), (226, 214, 190), (236, 220, 200)], ["morning", "evening", "night"], "nature"),
}
WOOD = [(176, 120, 76), (150, 100, 66), (196, 146, 96), (128, 86, 60)]
LAMPS = [(40, 150, 150), (230, 120, 60), (240, 196, 60), (90, 110, 200), (200, 70, 80)]

def _sky(p, b, light, stars=True):
    top = {"morning": (150, 210, 245), "evening": (250, 150, 100), "night": (24, 32, 70)}[light]
    bot = {"morning": (220, 240, 250), "evening": (255, 214, 150), "night": (60, 60, 110)}[light]
    x0, y0, x1, y1 = b
    for k in range(int(y0), int(y1), 6):
        u = (k - y0) / max(1, y1 - y0); p.rect([x0, k, x1, k + 6], tuple(int(top[i] * (1 - u) + bot[i] * u) for i in range(3)), w=0)
    if light == "night" and stars:
        for k in range(14): x = x0 + (k * 97) % max(1, (x1 - x0)); y = y0 + (k * 53) % max(1, (y1 - y0) * 0.6); p.ell([x, y, x + 5, y + 5], (255, 250, 220), ol=False)

def _window(p, b, light, frame=(250, 250, 250), skyline=False, palms=False, bars=False):
    x0, y0, x1, y1 = b
    p.rect([x0 - 14, y0 - 14, x1 + 14, y1 + 14], frame, w=4)
    _sky(p, b, light)
    if light == "night": p.ell([x1 - 90, y0 + 30, x1 - 40, y0 + 80], (255, 246, 200), ol=False)
    elif light == "evening": p.ell([x0 + 40, y1 - 120, x0 + 140, y1 - 20], (255, 190, 90), ol=False)
    if skyline:
        for k in range(9):
            hh = 80 + (k * 71) % 200; bx = x0 + k * (x1 - x0) / 9
            p.rect([bx, y1 - hh, bx + (x1 - x0) / 9 - 6, y1], (60, 66, 100) if light == "night" else (150, 150, 180), w=0)
            if light != "morning":
                for j in range(int(hh / 40)): p.rect([bx + 10, y1 - hh + 14 + j * 40, bx + 22, y1 - hh + 26 + j * 40], (255, 220, 120), w=0)
    if palms:
        for px in (x0 + 60, x1 - 80):
            p.line([px, y1, px + 10, y1 - 170], (110, 80, 60) if light != "night" else (40, 40, 50), 12)
            for a in range(0, 360, 45): r = math.radians(a); p.line([px + 10, y1 - 170, px + 10 + 80 * math.cos(r), y1 - 170 + 40 * math.sin(r) + 20], (60, 130, 70) if light != "night" else (30, 50, 50), 12)
    p.line([(x0 + x1) / 2, y0, (x0 + x1) / 2, y1], frame, 10)
    if bars:
        for k in range(1, 5): p.line([x0 + k * (x1 - x0) / 5, y0, x0 + k * (x1 - x0) / 5, y1], (90, 90, 96), 5)
    p.rect([x0, y0, x1, y1], None, w=4)

def _frame(p, b, inner):
    p.rect(b, (120, 84, 56), w=3); p.rect([b[0] + 12, b[1] + 12, b[2] - 12, b[3] - 12], inner, w=2)

def _plant(p, x, y, s=1.0):
    p.rect([x - 40 * s, y - 70 * s, x + 40 * s, y], (200, 110, 80), r=int(10 * s))
    for a in (-60, -30, 0, 30, 60): r = math.radians(a - 90); p.ell([x + 70 * s * math.cos(r) - 22 * s, y - 70 * s + 90 * s * math.sin(r) - 40 * s, x + 70 * s * math.cos(r) + 22 * s, y - 70 * s + 90 * s * math.sin(r) + 40 * s], (70, 150, 80))

def room_bg(room, wall, light, rng):
    """the room behind the desk (y 0 .. desk back edge), plus the desk top surface"""
    p = Pen(W, H, wall + (255,)); pick = lambda a: a[int(rng.integers(len(a)))]
    BACK = DESK_Y - 80
    if room == "homeoffice":
        _window(p, [620, 260, 960, 640], light, (230, 230, 236), skyline=pick([True, False]))
        p.rect([90, 330, 420, 350], (150, 104, 70)); p.rect([90, 520, 420, 540], (150, 104, 70))
        for k in range(8): p.rect([110 + k * 36, 260 + (k % 3) * 10, 140 + k * 36, 330], pick([(214, 64, 72), (60, 110, 200), (246, 190, 52), (70, 160, 110), (240, 240, 230)]), w=2)
        _plant(p, 360, 520, 0.8); p.ell([140, 430, 220, 520], (240, 240, 236))
        p.rect([0, BACK - 120, W, BACK], dk(wall, 0.8), w=0)
    elif room == "shop":
        for r_ in range(4):
            p.rect([40, 260 + r_ * 170, 1040, 280 + r_ * 170], (150, 104, 70))
            for k in range(14): x = 60 + k * 70; hh = 70 + (k * 13 + r_ * 7) % 60; p.rect([x, 260 + r_ * 170 - hh, x + 52, 260 + r_ * 170], pick([(214, 64, 72), (60, 110, 200), (246, 190, 52), (70, 160, 110), (240, 140, 60), (250, 250, 240), (150, 90, 170)]), w=2, r=6)
        p.rect([0, 0, 40, BACK], (120, 124, 132), w=0); p.rect([1040, 0, W, BACK], (120, 124, 132), w=0)
        for x in (300, 780): p.line([x, 0, x, 150], OUT, 3); p.ell([x - 30, 150, x + 30, 210], (255, 236, 160) if light != "morning" else (250, 250, 240))
    elif room == "gulfflat":
        _window(p, [140, 220, 940, 760], light, (240, 240, 244), skyline=True)
        p.rect([100, 200, 220, 800], (200, 90, 90) if rng.random() < 0.5 else (90, 120, 170), w=3); p.rect([860, 200, 980, 800], dk(wall, 0.85), w=3)
        p.rect([780, 120, 1040, 200], (250, 250, 250), r=16); p.line([800, 180, 1020, 180], (200, 200, 206), 4)
    elif room == "hostel":
        p.rect([70, 200, 330, 560], (250, 250, 250), w=3); p.rect([90, 220, 310, 540], pick([(240, 120, 80), (90, 150, 220), (120, 190, 120)]), w=0)
        p.ell([130, 280, 270, 420], (255, 255, 255), ol=False); p.rect([620, 240, 1000, 560], (150, 104, 70), w=3)
        for k in range(9): p.rect([640 + k * 38, 280, 668 + k * 38, 380], pick([(214, 64, 72), (60, 110, 200), (246, 190, 52), (70, 160, 110)]), w=2)
        p.rect([640, 400, 980, 410], (120, 84, 56)); _plant(p, 900, 540, 0.6)
        for k in range(12): x = 40 + k * 90; p.line([x, 150 + 20 * math.sin(k), x + 90, 150 + 20 * math.sin(k + 1)], (80, 70, 60), 2); p.ell([x - 8, 146 + 20 * math.sin(k), x + 8, 166 + 20 * math.sin(k)], (255, 220, 120) if light == "night" else (250, 250, 230), ol=False)
    elif room == "chaistall":
        _sky(p, [0, 0, W, BACK], light)
        p.rect([0, 520, W, BACK], (200, 180, 150) if light != "night" else (90, 80, 90), w=0)
        p.poly([-20, 120, 1100, 120, 1100, 220, -20, 220], (90, 110, 130), w=4)
        for k in range(12): p.line([k * 100, 120, k * 100 - 10, 220], (60, 76, 96), 4)
        for x in (80, 1000): p.rect([x - 14, 220, x + 14, BACK], (110, 80, 60))
        for k in range(5): p.ell([400 + k * 60, 240, 440 + k * 60, 300], (250, 210, 80) if k % 2 else (240, 180, 70)); p.line([420 + k * 60, 220, 420 + k * 60, 244], OUT, 3)
        p.rect([160, 600, 360, 860], (240, 236, 226), r=10); p.rect([700, 640, 940, 860], (190, 70, 60), r=10)
        if light == "night":
            p.line([540, 220, 540, 330], OUT, 3); p.ell([510, 330, 570, 390], (255, 236, 160))
    elif room == "cabin":
        p.rect([600, 250, 980, 640], (230, 236, 242), w=4)
        for k in range(12): p.line([600, 270 + k * 31, 980, 270 + k * 31], (200, 206, 214), 6)
        _frame(p, [120, 260, 300, 400], (255, 252, 240)); _frame(p, [330, 260, 510, 400], (255, 252, 240))
        p.rect([110, 520, 330, BACK], (140, 146, 156), w=3)
        for k in range(3): p.line([110, 580 + k * 70, 330, 580 + k * 70], OUT, 3); p.rect([200, 555 + k * 70, 240, 565 + k * 70], (220, 220, 224), w=2)
        _plant(p, 480, BACK, 1.0)
    elif room == "sitting":
        _frame(p, [380, 230, 700, 470], (220, 236, 250))
        for k in range(3): x = 440 + k * 90; p.ell([x - 26, 300, x + 26, 352], (226, 172, 132), ol=False); p.chord([x - 40, 350, x + 40, 450], 180, 360, pick([(214, 64, 72), (60, 110, 200), (70, 160, 110)]), ol=False)
        p.ell([110, 230, 270, 390], (255, 255, 255), w=6); p.line([190, 310, 190, 255], OUT, 6); p.line([190, 310, 236, 330], OUT, 5)
        _window(p, [800, 260, 1020, 600], light, (250, 250, 250), palms=True, bars=True)
        p.rect([0, 640, W, 700], dk(wall, 0.85), w=0); p.rect([60, 700, 1020, BACK], pick([(140, 70, 80), (70, 100, 140), (90, 120, 80)]), r=40)
    elif room == "cowork":
        for x in (40, 380, 720): _window(p, [x, 180, x + 300, 640], light, (60, 64, 70))
        for x in (200, 540, 880): p.line([x, 0, x, 120], OUT, 3); p.pie([x - 60, 90, x + 60, 190], 180, 360, (40, 40, 46))
        p.rect([300, 700, 780, 760], (250, 250, 250), w=3)
        for k in range(6): p.rect([320 + k * 76, 670 + (k % 2) * 20, 380 + k * 76, 725 + (k % 2) * 20], pick([(250, 230, 120), (250, 180, 200), (170, 220, 250), (180, 240, 180)]), w=2)
        _plant(p, 120, BACK, 1.2); _plant(p, 980, BACK, 1.1)
    elif room == "bakery":
        for y in range(160, BACK, 60):
            for x in range(0, W, 60): p.rect([x, y, x + 60, y + 60], lt(wall, 0.25) if (x // 60 + y // 60) % 2 else wall, ol=(220, 214, 206), w=1)
        p.rect([620, 260, 1000, 620], (90, 90, 100), r=16); p.rect([660, 320, 960, 560], (40, 40, 46), r=10); p.rect([690, 350, 930, 530], (250, 170, 80) if light != "morning" else (220, 150, 90), w=0)
        p.rect([80, 300, 480, 316], (150, 104, 70)); p.rect([80, 480, 480, 496], (150, 104, 70))
        for k in range(5): p.rect([100 + k * 76, 220, 160 + k * 76, 300], (250, 250, 246), r=12); p.rect([100 + k * 76, 400, 160 + k * 76, 480], (250, 236, 210), r=12)
    elif room == "veranda":
        _sky(p, [0, 0, W, BACK], light)
        p.rect([0, 560, W, BACK], (80, 150, 80) if light != "night" else (30, 50, 50), w=0)
        for k in range(5):
            x = 40 + k * 260; p.line([x, BACK, x + 20, 380], (110, 80, 60) if light != "night" else (40, 40, 50), 16)
            for a in range(0, 360, 45): r = math.radians(a); p.line([x + 20, 380, x + 20 + 110 * math.cos(r), 380 + 50 * math.sin(r) + 30], (60, 130, 70) if light != "night" else (30, 50, 50), 14)
        p.poly([-20, 0, 1100, 0, 1100, 150, -20, 150], (176, 80, 60), w=4)
        for k in range(14): p.line([k * 80, 0, k * 80, 150], dk((176, 80, 60)), 4)
        for x in (60, 1020): p.rect([x - 30, 150, x + 30, BACK], (250, 246, 236), w=3)
        p.rect([0, 820, W, BACK], (200, 70, 60) if rng.random() < 0.5 else (150, 150, 156), w=0)
    # desk top surface (behind the people's forearms)
    wood = pick(WOOD)
    if room == "chaistall": wood = (150, 156, 168)
    p.poly([-20, BACK, W + 20, BACK, W + 20, DESK_Y, -20, DESK_Y], lt(wood, 0.18), w=4)
    bg = p.done()
    # light: morning bright, evening warm, night dark with a lamp glow
    tint = {"morning": (255, 244, 214, 18), "evening": (255, 150, 80, 38), "night": (14, 22, 60, 86)}[light]
    bg.alpha_composite(Image.new("RGBA", (W, H), tint))
    return bg, wood

def desk_front(room, wood, light, items, rng):
    """the desk's front panel and the things on it (drawn over the people)"""
    p = Pen(W, H); pick = lambda a: a[int(rng.integers(len(a)))]
    p.rect([-20, DESK_Y, W + 20, DESK_Y + 22], dk(wood, 0.85), w=4)
    if room == "shop":
        p.rect([-20, DESK_Y + 22, W + 20, H + 10], (200, 228, 236), w=4)
        for k in range(8): x = 40 + k * 130; p.rect([x, DESK_Y + 80, x + 90, DESK_Y + 170], pick([(246, 190, 52), (214, 64, 72), (240, 140, 60)]), r=20)
        for y in (DESK_Y + 200, DESK_Y + 400): p.rect([-20, y, W + 20, y + 14], dk(wood, 0.9), w=2)
    elif room == "chaistall":
        p.rect([-20, DESK_Y + 22, W + 20, H + 10], (186, 70, 60), w=4)
        for k in range(14): p.line([k * 80, DESK_Y + 22, k * 80, H], (150, 50, 44), 6)
    elif room == "sitting":
        cl = pick([(250, 250, 244), (240, 226, 196), (220, 236, 246)])
        p.rect([-20, DESK_Y + 22, W + 20, DESK_Y + 160], cl, w=4)
        for k in range(14): p.chord([k * 80, DESK_Y + 120, k * 80 + 80, DESK_Y + 200], 0, 180, cl, w=4)
        p.rect([-20, DESK_Y + 172, W + 20, H + 10], dk(wood, 0.9), w=4)
    else:
        p.rect([-20, DESK_Y + 22, W + 20, H + 10], wood, w=4)
        for k in range(1, 6): p.line([k * 180 + (k * 37) % 50, DESK_Y + 22, k * 180 + (k * 37) % 50, H], dk(wood, 0.86), 4)
        for k in range(10): y = DESK_Y + 80 + k * 90; x = (k * 233) % 900; p.arc([x, y, x + 220, y + 40], 200, 340, dk(wood, 0.88), 3)
    # things on the desk (left zone, centre, right zone) - never in front of a face
    top = DESK_Y - 20
    for it, x in items:
        if it == "lamp":
            c = pick(LAMPS); p.ell([x - 60, top - 10, x + 60, top + 14], dk(c)); p.limb([x, top, x - 30, top - 170, x + 10, top - 260], (70, 70, 76), 10)
            p.poly([x - 40, top - 300, x + 70, top - 250, x + 40, top - 200, x - 60, top - 250], c)
            if light == "night":
                g = Image.new("RGBA", (W * SS, H * SS)); ImageDraw.Draw(g).ellipse([(x - 260) * SS, (top - 330) * SS, (x + 260) * SS, (top + 150) * SS], fill=(255, 226, 150, 46)); p.im.alpha_composite(g.filter(ImageFilter.GaussianBlur(40)))
        elif it == "books":
            y = top
            for k in range(4): bw = 150 - k * 12; p.rect([x - bw / 2, y - 34, x + bw / 2, y], pick([(214, 64, 72), (60, 110, 200), (246, 190, 52), (70, 160, 110), (150, 90, 170)]), w=3, r=4); y -= 34
        elif it == "mug":
            c = pick([(250, 250, 250), (214, 64, 72), (60, 140, 200)]); p.rect([x - 30, top - 74, x + 30, top + 4], c, r=10); p.arc([x + 16, top - 60, x + 56, top - 20], 270, 90, OUT, 8)
        elif it == "teaglass":
            p.poly([x - 26, top - 80, x + 26, top - 80, x + 20, top + 4, x - 20, top + 4], (250, 240, 220)); p.rect([x - 23, top - 60, x + 23, top - 2], (196, 140, 80), w=0); p.poly([x - 26, top - 80, x + 26, top - 80, x + 20, top + 4, x - 20, top + 4], None)
        elif it == "plant": _plant(p, x, top + 6, 0.8)
        elif it == "laptop":
            p.poly([x - 110, top - 150, x + 110, top - 150, x + 100, top - 10, x - 100, top - 10], (70, 74, 86)); p.poly([x - 130, top - 12, x + 130, top - 12, x + 150, top + 10, x - 150, top + 10], (170, 176, 190))
            p.ell([x - 12, top - 92, x + 12, top - 68], (230, 230, 236), ol=False)
        elif it == "files":
            for k in range(3): p.rect([x - 90 + k * 6, top - 22 - k * 22, x + 90 + k * 6, top - k * 22], pick([(246, 190, 52), (56, 150, 210), (214, 90, 72), (240, 240, 230)]), w=3, r=4)
        elif it == "phone": p.rect([x - 26, top - 12, x + 46, top + 6], (40, 44, 56), w=3, r=4)
        elif it == "penholder":
            p.rect([x - 26, top - 70, x + 26, top + 4], (90, 110, 200), r=8)
            for k, c in enumerate([(214, 64, 72), (40, 40, 46), (246, 190, 52)]): p.line([x - 12 + k * 12, top - 70, x - 18 + k * 16, top - 120], c, 6)
        elif it == "kettle":
            p.ell([x - 70, top - 130, x + 70, top + 4], (200, 204, 210)); p.rect([x - 20, top - 156, x + 20, top - 126], (200, 204, 210), r=8); p.line([x + 60, top - 80, x + 110, top - 120], (200, 204, 210), 16); p.ell([x - 70, top - 130, x + 70, top + 4], None)
        elif it == "jars":
            for k in range(3): xx = x - 90 + k * 90; p.rect([xx - 36, top - 110, xx + 36, top + 2], (230, 240, 246), r=14); p.ell([xx - 26, top - 70, xx + 26, top - 10], pick([(240, 180, 70), (214, 64, 72), (120, 180, 90)]), ol=False); p.rect([xx - 30, top - 124, xx + 30, top - 104], (214, 64, 72), r=6)
        elif it == "cake":
            p.rect([x - 80, top - 8, x + 80, top + 4], (200, 200, 206)); p.rect([x - 66, top - 80, x + 66, top - 8], (250, 220, 230), r=14); p.rect([x - 66, top - 50, x + 66, top - 38], (214, 64, 72), w=0)
        elif it == "calculator":
            p.rect([x - 46, top - 20, x + 46, top + 6], (60, 64, 76), w=3, r=6)
        elif it == "clock":
            p.ell([x - 44, top - 92, x + 44, top - 4], (250, 250, 250), w=4); p.line([x, top - 48, x, top - 76], OUT, 4); p.line([x, top - 48, x + 20, top - 40], OUT, 4)
        elif it == "globe":
            p.rect([x - 40, top - 10, x + 40, top + 4], (150, 104, 70)); p.line([x, top - 10, x, top - 40], OUT, 6); p.ell([x - 60, top - 160, x + 60, top - 40], (90, 160, 220)); p.ell([x - 30, top - 130, x + 10, top - 90], (90, 170, 90), ol=False)
    return p.done()

ITEMS = {   # (left zone, centre, right zone) choices per room
    "homeoffice": (["books", "plant", "globe"], ["mug", "phone", "penholder"], ["lamp"]),
    "shop": (["jars", "calculator"], ["phone", "files", "calculator"], ["jars", "clock"]),
    "gulfflat": (["plant", "books"], ["mug", "phone"], ["lamp", "clock"]),
    "hostel": (["books", "laptop"], ["mug", "phone"], ["lamp", "books"]),
    "chaistall": (["kettle", "jars"], ["teaglass", "phone"], ["jars", "kettle"]),
    "cabin": (["files", "books"], ["penholder", "calculator", "phone"], ["lamp", "plant"]),
    "sitting": (["plant", "clock"], ["teaglass", "mug"], ["books", "plant"]),
    "cowork": (["laptop", "plant"], ["mug", "phone"], ["lamp", "books"]),
    "bakery": (["cake", "jars"], ["teaglass", "phone"], ["cake", "clock"]),
    "veranda": (["plant", "books"], ["teaglass", "mug"], ["lamp", "clock"]),
}

# ------------------------------------------------------------------ rotation (pair + room), from the manifest history
def _h(s): return int(hashlib.md5(s.encode()).hexdigest()[:8], 16)

def assign(s, hist):
    """hist: earlier desk reels, oldest first, as dicts with 'pair' [worried, knower] and 'room'.
    Returns (pair, room). Same pair never within the last 8 reels; people from the previous reel avoided;
    each person's role alternates where possible; least-recently-used room, never the previous one."""
    t = s.get("topic") or "co"; sid = s["id"]
    if s.get("pair"): pair = tuple(s["pair"])
    else:
        K = knowers(t); Wk = worriers(t)
        hp = [tuple(h.get("pair") or ()) for h in hist if h.get("pair")]
        def last_pair(a, b): return max([i for i, x in enumerate(hp) if set(x) == {a, b}], default=-1)
        def last_person(a): return max([i for i, x in enumerate(hp) if a in x], default=-1)
        def last_role(a):
            for x in reversed(hp):
                if a in x: return "W" if x[0] == a else "K"
            return None
        n = len(hp); prev = set(hp[-1]) if hp else set()
        cands = [(w, k) for k in K for w in Wk if w != k]
        if not cands: cands = [(w, k) for k in K for w in CAST if w != k]
        def key(c):
            w, k = c; lp = last_pair(w, k)
            return (lp >= n - 8 and lp >= 0,                          # pair used within the last 8: only if nothing else
                    len(prev & {w, k}),                                # avoid people from the previous reel
                    (last_role(w) == "W") + (last_role(k) == "K"),     # rotate roles
                    lp, max(last_person(w), last_person(k)),           # oldest pair, then people least recently seen
                    _h(sid + w + k) % 997)
        pair = min(cands, key=key)
    if s.get("room"): room = s["room"]
    else:
        hr = [h.get("room") for h in hist if h.get("room")]
        def lr(r): return max([i for i, x in enumerate(hr) if x == r], default=-1)
        room = min(ROOMS, key=lambda r: (r == (hr[-1] if hr else None), lr(r), _h(sid + r) % 97))
    return list(pair), room

# ------------------------------------------------------------------ reel
def mouth_track(wav, t0):
    n = len(wav) // (SR // FPS); out = {}
    for i in range(n):
        seg = wav[i * (SR // FPS):(i + 1) * (SR // FPS)]; v = float(np.sqrt(np.mean(seg ** 2))) if len(seg) else 0
        out[int(round(t0 * FPS)) + i] = min(1.0, v * 6)
    return out

def chunks(text, size=50, maxw=820):
    """subtitle pieces of at most 2 lines each"""
    L = wrap(text, size, maxw); return ["\n".join(L[i:i + 2]) for i in range(0, len(L), 2)]

def sub_box(txt, col, size=50):
    b = block(txt.replace("\n", " "), size, (30, 28, 40), maxw=820, lh=1.4)
    lines = wrap(txt.replace("\n", " "), size, 820)
    while len(lines) > 2 and size > 34: size -= 4; lines = wrap(txt.replace("\n", " "), size, 820); b = block(txt.replace("\n", " "), size, (30, 28, 40), maxw=820, lh=1.4)
    bw, bh = min(960, max(int(max(tlen(l, size) for l in lines)) + 130, 300)), b.height + 12
    box = Image.new("RGBA", (bw + 16, bh + 16), (0, 0, 0, 0))
    sh = rrect(bw, bh, 40, (0, 0, 0, 70)); box.alpha_composite(sh, (8, 12))
    box.alpha_composite(rrect(bw, bh, 40, (255, 255, 255, 250)), (0, 0))
    ImageDraw.Draw(box).ellipse([30, bh / 2 - 11, 52, bh / 2 + 11], fill=col)
    box.alpha_composite(b, (int((bw - b.width) / 2) + 22, 6)); return box

def cloud(w, h):
    p = Pen(w, h); col = (255, 206, 226)
    circ = [(0.5, 0.5, 0.42, 0.40), (0.25, 0.45, 0.24, 0.30), (0.75, 0.45, 0.24, 0.30), (0.38, 0.24, 0.22, 0.22), (0.62, 0.24, 0.22, 0.22), (0.38, 0.74, 0.22, 0.2), (0.62, 0.74, 0.22, 0.2)]
    for k in (0, 1):
        for x, y, rx, ry in circ:
            b = [w * (x - rx), h * (y - ry), w * (x + rx), h * (y + ry)]
            if k == 0: p.ell([b[0] - 4, b[1] - 4, b[2] + 4, b[3] + 4], OUT, ol=False)
            else: p.ell(b, col, ol=False)
    return p.done()

def framed(name, think=False):
    pc = pic(name, 560, 400)
    if think:
        c = cloud(760, 600); c.alpha_composite(pc.resize((440, 314), Image.LANCZOS), (160, 140)); return c
    fr = rrect(600, 440, 30, OUT + (255,)); fr.alpha_composite(rrect(588, 428, 26, (255, 255, 255, 255)), (6, 6))
    m = Image.new("L", (560, 400), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 559, 399], 18, fill=255); pc.putalpha(ImageChops.multiply(pc.getchannel("A"), m))
    fr.alpha_composite(pc, (20, 20)); return fr

def paper_sprite(rng):
    p = Pen(70, 86); p.rect([4, 4, 66, 82], (252, 252, 246), w=3, r=4)
    for k in range(4): p.line([14, 22 + k * 15, 56 - (k % 2) * 14, 22 + k * 15], (170, 176, 190), 4)
    return p.done()

def build(s, out, seed=0):
    rng = np.random.default_rng(_h(s["id"]) + seed)
    pair, room = (s.get("pair"), s.get("room")) if s.get("pair") and s.get("room") else assign(s, [])
    who_key = {"W": pair[0], "K": pair[1]}
    people = {r: CAST[k] for r, k in who_key.items()}
    voice = {r: voice_for(people[r]["name"], i) for i, r in enumerate(("W", "K"))}
    if voice["W"] == voice["K"]: voice["K"] = voice["K"][0] + ("2" if voice["K"][-1] == "1" else "1")
    # W sits left or right (varies per reel); everyone faces the partner
    left = "W" if rng.random() < 0.5 else "K"; side = {left: "L", ("K" if left == "W" else "W"): "R"}
    X = {r: (XL if side[r] == "L" else XR) for r in ("W", "K")}
    wall = ROOMS[room][1][int(rng.integers(len(ROOMS[room][1])))]; light = s.get("light") or ROOMS[room][2][int(rng.integers(len(ROOMS[room][2])))]
    BG, wood = room_bg(room, wall, light, rng)
    zl, zc, zr = ITEMS[room]
    items = [(zl[int(rng.integers(len(zl)))], 110), (zc[int(rng.integers(len(zc)))], 540 + int(rng.integers(-30, 30))), (zr[int(rng.integers(len(zr)))], 990)]
    FRONT = desk_front(room, wood, light, items, rng)
    cache = {}
    def sprite(r, expr, mouth=0, blink=False, scale=SW):
        k = (r, expr, mouth, blink, scale)
        if k not in cache:
            base_k = (r, expr, mouth, blink, 1.0)
            if base_k not in cache:
                im = person(people[r], expr, mouth, blink)
                if side[r] == "R": im = im.transpose(Image.FLIP_LEFT_RIGHT)
                cache[base_k] = im
            cache[k] = cache[base_k].resize((int(PW * scale), int(PH * scale)), Image.LANCZOS)
        return cache[k]
    # close-up backgrounds: the room behind each person, enlarged and softened (depth of field)
    CBG = {}
    for r in ("W", "K"):
        cw, ch = int(W / 1.8), int(H / 1.8); x0 = int(min(max(X[r] - cw / 2, 0), W - cw)); y0 = int(max(0, 700 - ch * 0.40))
        CBG[r] = BG.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR).filter(ImageFilter.GaussianBlur(5))
    CDY = 1400   # desk edge in close-ups
    cd = Pen(W, H); cd.poly([-20, CDY - 90, W + 20, CDY - 90, W + 20, CDY, -20, CDY], lt(wood, 0.18), w=4); cd.rect([-20, CDY, W + 20, H + 10], wood, w=4)
    for k in range(1, 4): cd.line([k * 300, CDY, k * 300 - 30, H], dk(wood, 0.86), 5)
    CDESK = cd.done()

    # ---- audio and timeline
    aud, mouths, segs, t = [], {"W": {}, "K": {}}, [], 0.15
    lines = s["lines"]; n = len(lines)
    for i, (who, shot, txt) in enumerate(lines):
        w = load_wav(say(txt, voice[who])); vd = len(w) / SR
        aud.append((t, w)); mouths[who].update(mouth_track(w, t))
        segs.append(dict(i=i, who=who, shot=shot, txt=txt, t0=t, t1=t + vd + 0.16, vd=vd)); t += vd + 0.16
    t_end = t; DUR = t_end + 2.4
    OPEN_T = min(2.2, segs[0]["t1"])
    # shots: each line's hinted shot, split when the line is long so the picture changes every ~2-3 s
    other = {"W": "K", "K": "W"}
    shots = []; last = None
    for sg in segs:
        who, sh, a, b = sg["who"], sg["shot"], sg["t0"], sg["t1"]
        if sg["i"] == 0: a = OPEN_T
        if b - a <= 0.05: continue
        kind, _, val = sh.partition(":")
        plan = []
        if kind == "react":
            if b - a > 2.4: plan = [("close", who, None, a, a + (b - a) * 0.45), ("react", other[who], val, a + (b - a) * 0.45, b)]
            else: plan = [("react", other[who], val, a, b)]
        elif kind in ("panel", "think"):
            if b - a > 4.6: m = a + max(2.6, (b - a) * 0.6); plan = [(kind, who, val, a, m), ("close" if last != "close" else "wide", who, None, m, b)]
            else: plan = [(kind, who, val, a, b)]
        elif kind == "gag": plan = [("gag", "W", val, a, b)]
        else:
            first = kind if kind in ("wide", "close") else "wide"
            if first == last: first = "close" if first == "wide" else "wide"
            if b - a > 3.2: m = a + (b - a) * 0.5; plan = [(first, who, None, a, m), ("close" if first == "wide" else "wide", who, None, m, b)]
            else: plan = [(first, who, None, a, b)]
        for x in plan: shots.append(dict(kind=x[0], who=x[1], val=x[2], t0=x[3], t1=x[4], seg=sg)); last = x[0]
    def base_expr(r, sg):
        i = sg["i"]
        if i >= n - 2: return "smile"
        if r == "W": return "worried" if i < 3 else "neutral"
        return "neutral"

    hook_im = fit_block(s["hook"], 66, (255, 222, 70), 960, 300, stroke=7, sfill=(24, 18, 10), lh=1.3)
    HOOK_T = max(OPEN_T + 1.6, min(4.2, segs[min(1, n - 1)]["t1"]))
    KWB = kw_badge(s)
    END, PILL, (PX, PY) = end_card(s)
    fl = "ഇതുപോലുള്ള കഥകൾക്ക് ഫോളോ ചെയ്യൂ"; tdraw(ImageDraw.Draw(END), (W - tlen(fl, 40, 600)) / 2, H - 190, fl, 40, (204, 92, 52), 600)
    chip_cache, sub_cache, panel_cache = {}, {}, {}
    def chip(r):
        if r not in chip_cache:
            P_ = people[r]; txt = P_["name"] + (f" · {P_['role']}" if r == "K" and P_["role"] else "")
            c = rrect(int(tlen(txt, 36)) + 50, 58, 29, COL[r] + (255,)); tdraw(ImageDraw.Draw(c), 25, 41, txt, 36, (255, 255, 255)); chip_cache[r] = c
        return chip_cache[r]
    def subs(sg):
        if sg["i"] not in sub_cache:
            cs = chunks(sg["txt"]); tot = sum(len(c) for c in cs); acc = 0; out = []
            for c in cs:
                a = sg["t0"] + sg["vd"] * acc / tot; acc += len(c); out.append((a, sub_box(c, COL[sg["who"]])))
            sub_cache[sg["i"]] = out
        return sub_cache[sg["i"]]
    PAPERS = [paper_sprite(rng).rotate(int(a), expand=True, resample=Image.BICUBIC) for a in rng.uniform(0, 360, 6)]
    # opening card: the room softened behind a phone showing a news-style card with a picture; hook on top
    OPEN = BG.filter(ImageFilter.GaussianBlur(10)); OPEN.alpha_composite(Image.new("RGBA", (W, H), (10, 12, 24, 120)))
    ph = Pen(560, 820); ph.rect([0, 0, 559, 819], (30, 32, 40), w=4, r=60); ph.rect([22, 60, 538, 780], (246, 246, 250), w=0, r=24)
    ph.rect([200, 26, 360, 40], (60, 62, 72), w=0, r=7); ph.rect([46, 90, 300, 142], (214, 56, 56), w=0, r=26)
    PHONE = ph.done(); tdraw(ImageDraw.Draw(PHONE), 70, 130, "ശ്രദ്ധിക്കൂ", 34, (255, 255, 255))
    PHONE.alpha_composite(pic(s.get("opener") or "notice", 480, 344), (40, 170))
    for k in range(4): ImageDraw.Draw(PHONE).rounded_rectangle([50, 550 + k * 50, 510 - (k % 2) * 120, 572 + k * 50], 10, fill=(214, 218, 228))
    OPEN.alpha_composite(PHONE, ((W - 560) // 2, 560))

    def wide(tt, sg, focus=None, expr_over=None):
        im = BG.copy(); fr = int(round(tt * FPS))
        for r in ("W", "K"):
            talking = sg["who"] == r and sg["t0"] <= tt < sg["t0"] + sg["vd"]
            mv = mouths[r].get(fr, 0); mo = (0 if mv < 0.12 else 1 if mv < 0.45 else 2) if talking else 0
            e = (expr_over or {}).get(r) or base_expr(r, sg)
            if e in ("shock", "hands", "mouth", "laugh") : mo = 0
            bl = ((fr + (17 if r == "K" else 0)) % 96) < 4 and not talking
            sp = sprite(r, e, mo, bl, SW)
            bob = (-4 * abs(math.sin(tt * 6)) if talking else 0) + 2 * math.sin(tt * 1.7 + (r == "K"))
            im.alpha_composite(sp, (int(X[r] - sp.width / 2), int(DESK_Y - SDL * SW + bob)))
        im.alpha_composite(FRONT); return im
    def close(tt, r, sg, expr=None, shake=0):
        im = CBG[r].copy(); fr = int(round(tt * FPS))
        talking = sg["who"] == r and sg["t0"] <= tt < sg["t0"] + sg["vd"]
        mv = mouths[r].get(fr, 0); mo = (0 if mv < 0.12 else 1 if mv < 0.45 else 2) if talking and not expr else 0
        e = expr or base_expr(r, sg)
        bl = (fr % 96) < 4 and not talking and e not in ("shock", "hands")
        sp = sprite(r, e, mo, bl, SC)
        dx = (-60 if side[r] == "L" else 60) + (math.sin(tt * 60) * shake)
        bob = (-5 * abs(math.sin(tt * 6)) if talking else 0)
        im.alpha_composite(sp, (int(W / 2 - sp.width / 2 + dx), int(CDY - SDL * SC + bob)))
        im.alpha_composite(CDESK); return im

    def frame(tt):
        if tt >= t_end + 0.35:
            im = END.copy(); paste(im, PILL, PX, PY, scale=1 + 0.03 * math.sin((tt - t_end) * 5)); return im, None
        sg = next((x for x in segs if x["t0"] <= tt < x["t1"]), segs[-1] if tt >= segs[0]["t0"] else segs[0])
        if tt < OPEN_T:
            im = OPEN.copy(); z = 1 + 0.03 * tt / OPEN_T
            im = im.resize((int(W * z), int(H * z)), Image.BILINEAR).crop((int((W * z - W) / 2), int((H * z - H) / 2), int((W * z - W) / 2) + W, int((H * z - H) / 2) + H))
            paste(im, hook_im, (W - hook_im.width) // 2, 200)
            sh = None
        else:
            sh = next((x for x in shots if x["t0"] <= tt < x["t1"]), shots[-1])
            lt_ = tt - sh["t0"]; k = sh["kind"]
            if k == "wide": im = wide(tt, sg)
            elif k == "close": im = close(tt, sh["who"], sg)
            elif k == "react":
                im = close(tt, sh["who"], sg, expr=sh["val"], shake=6 if sh["val"] in ("shock", "hands") and lt_ < 0.4 else 0)
            elif k == "gag":
                im = close(tt, "W", sg, expr="hands" if sh["val"] == "papers" else "shock", shake=8 if sh["val"] == "shake" else 2)
                if sh["val"] == "papers":
                    for j in range(14):
                        a = tt * (2.2 + 0.25 * (j % 3)) + j * 0.9; rr = 330 + 70 * math.sin(j * 1.7 + tt)
                        pp = PAPERS[j % len(PAPERS)]; x = W / 2 + (-60 if side["W"] == "L" else 60) + rr * math.cos(a); y = 760 + rr * 0.75 * math.sin(a)
                        im.alpha_composite(pp, (int(x - pp.width / 2), int(y - pp.height / 2)))
                else:
                    d = ImageDraw.Draw(im)
                    for j in range(3): dy = (lt_ * 260 + j * 120) % 360; d.ellipse([200 + j * 300, 420 + dy, 236 + j * 300, 470 + dy], fill=(120, 200, 240), outline=OUT, width=4)
            else:   # panel / think: wide shot with the picture above the speaker
                im = wide(tt, sg); key = (k, sh["val"])
                if key not in panel_cache: panel_cache[key] = framed(sh["val"], think=(k == "think"))
                pn = panel_cache[key]; pg = ease(lt_ / 0.28)
                cx = min(max(X[sh["who"]], pn.width / 2 + 20), W - pn.width / 2 - 20); py = 112 if k == "panel" else 96
                if k == "panel":
                    d = ImageDraw.Draw(im); hx = X[sh["who"]]; tip_y = 612
                    d.polygon([(hx - 34, py + pn.height - 8), (hx + 34, py + pn.height - 8), (hx, tip_y)], fill=(255, 255, 255), outline=OUT, width=6)
                else:
                    d = ImageDraw.Draw(im); hx = X[sh["who"]]
                    for j, (rr, yy) in enumerate(((16, 640), (24, 600), (32, 680 - 140))):
                        xx = hx + (cx - hx) * (j + 1) / 4; d.ellipse([xx - rr, yy - rr, xx + rr, yy + rr], fill=(255, 206, 226), outline=OUT, width=5)
                paste(im, pn, cx - pn.width / 2, py, alpha=pg, scale=0.86 + 0.14 * pg)
            # slow push-in on every shot
            z = 1 + 0.035 * min(1.0, lt_ / max(0.5, sh["t1"] - sh["t0"]))
            if z > 1.001:
                cw, ch = W / z, H / z; fy = 0.42
                im = im.crop((int((W - cw) / 2), int((H - ch) * fy), int((W - cw) / 2 + cw), int((H - ch) * fy + ch))).resize((W, H), Image.BILINEAR)
            if tt < HOOK_T and k not in ("panel", "think"): paste(im, hook_im, (W - hook_im.width) // 2, 170)
        # subtitles (one or two lines at a time) and the speaker's chip
        if tt < t_end:
            cur = [b for a, b in subs(sg) if a <= tt] or [subs(sg)[0][1]]; b = cur[-1]
            y = 1428 - b.height; paste(im, b, (W - b.width) // 2, y)
            c = chip(sg["who"]); paste(im, c, (W - b.width) // 2 + 34, y - c.height + 6)
        if KWB is not None: paste(im, KWB, (W - KWB.width) // 2, H - 470)
        if tt >= t_end: paste(im, END, 0, 0, alpha=ease((tt - t_end) / 0.35))
        return im, None

    # ---- sound: room ambience, a soft pop for panels, paper rustle for the gag
    mx = Mixer(DUR, seed); amb = ROOMS[room][3]
    if amb == "night":
        mx.room(0.012, 0.0)
        for t0k in np.arange(0.5, DUR, 0.9):
            u = np.arange(int(SR * 0.12)) / SR; mx.add(t0k + rng.uniform(0, 0.3), (np.sin(2 * np.pi * 4300 * u) * (np.sin(2 * np.pi * 45 * u) > 0) * np.hanning(len(u)) * 0.01).astype(np.float32))
    elif amb == "street": mx.room(0.025, 0.012); mx.birds(DUR, every=5.0, vol=0.015)
    elif amb == "busy": mx.room(0.025, 0.018)
    elif amb == "nature": mx.room(0.01, 0.0); mx.birds(DUR, every=3.5, vol=0.025)
    else: mx.room(0.016, 0.0)
    for t0, w in aud: mx.add(t0, w)
    for x in shots:
        if x["kind"] in ("panel", "think"): mx.blip(x["t0"], 880, 0.07)
        if x["kind"] == "gag" and x["val"] == "papers":
            for j in range(int((x["t1"] - x["t0"]) * 5)):
                L_ = int(SR * 0.09); mx.add(x["t0"] + j * 0.2 + rng.uniform(0, 0.1), (np.convolve(rng.standard_normal(L_), np.ones(6) / 6, "same") * np.hanning(L_) * 0.035).astype(np.float32))
        if x["kind"] == "react" and x["val"] in ("shock", "hands"):
            u = np.arange(int(SR * 0.22)) / SR; mx.add(x["t0"], (np.sin(2 * np.pi * (500 + 900 * u) * u) * np.exp(-u * 12) * 0.06).astype(np.float32))
    wav = out + ".wav"; mx.save(wav); encode(frame, DUR, wav, out, crf=26); os.remove(wav)   # flat cartoon: crf 26 keeps a 45 s reel near the ~3 MB the Pages budget allows
    cov = wide(segs[-1]["t0"] + 0.01, dict(segs[-1], who="-", vd=0))
    return dict(duration=round(DUR, 1), cover_frame=cov, pair=pair, room=room, light=light)
