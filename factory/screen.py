"""'Screen' reel (owner, 2 Jan 2027): the realistic problem-first format from the owner's two sample videos and his mentor's call.

What it looks like: a real phone or laptop on a dark desk, filmed close (soft blurred background with warm bokeh,
a slow camera push, a drop shadow, a gentle color grade, vignette and film grain). On the screen a business problem
plays out: a spreadsheet where a customer slips away, a WhatsApp chat that says "let me check", documents forwarded
to people nobody can trace, a phone notification that money is 31 days late. One short caption line at the top of
each scene, spoken by one calm narrator. It ends on "we have a solution for this" and the number; the solution itself
is NOT explained in the video (mentor: they call, we ask about their business, then we answer).

Script line = (ui, text). ui is a dict:
  {"t": "sheet", "title": "Enquiries FINAL v2", "cols": [...], "rows": [[...], ...], "mark": row_index, "empty": [[r, c], ...]}
  {"t": "chat", "name": "Oak Furniture", "msgs": [[1, "Hi, price?"], [0, "Will send today"], ...]}   (1 = us / right, 0 = them / left)
  {"t": "docs", "title": "Shared on WhatsApp", "items": ["PAN card.pdf", ...], "who": ["CA", "Investor", ...]}
  {"t": "notify", "time": "9:00", "items": [["Money from Lina", "31 days late", "Rs 24,000"], ...]}
  {"t": "title", "text": "..."}   (a plain dark card, used for the last "we have a solution" line)
Sample data on screen is labelled "Sample data, for illustration", as in the owner's samples.
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from common import *
from voice import say

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def lf(s, b=False): return ImageFont.truetype(SANSB if b else SANS, s)
def lw(d, t, f): return d.textlength(t, font=f)
def mltext(d, x, y, t, s, fill, wt=600):   # Malayalam-aware text (common.tdraw) for anything that may hold Malayalam
    tdraw(d, x, y, t, s, fill, wt)


# ---------- the room: a dark desk, warm bokeh, soft light ----------
def backdrop(seed):
    rng = np.random.default_rng(seed)
    y = np.linspace(0, 1, H)[:, None]; x = np.linspace(0, 1, W)[None, :]
    base = np.zeros((H, W, 3), np.float32)
    top, bot = np.array([34, 36, 44]), np.array([12, 12, 16])
    base += (top * (1 - y) + bot * y)[..., :] if False else 0
    for c in range(3): base[..., c] = top[c] * (1 - y[:, 0])[:, None] + bot[c] * y[:, 0][:, None]
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).convert("RGBA")
    bk = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(bk)
    warm = [(255, 190, 120), (255, 160, 90), (120, 170, 255), (255, 220, 170)]
    for _ in range(26):
        cx, cy, r = rng.uniform(0, W), rng.uniform(0, H * 0.55), rng.uniform(30, 110); c = warm[rng.integers(len(warm))]
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (int(rng.uniform(20, 55)),))
    im.alpha_composite(bk.filter(ImageFilter.GaussianBlur(28)))
    # the desk edge catching a little light
    dd = ImageDraw.Draw(im); dd.rectangle([0, int(H * 0.86), W, H], fill=(18, 16, 14, 255))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse([-200, int(H * 0.2), W + 200, int(H * 1.05)], fill=(255, 235, 200, 26))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(120)))
    return im


def grade(im, t, seed):
    """ACES-like soft curve, slightly blue shadows, warm highlights, vignette, grain (the prompt file's last steps)."""
    a = np.asarray(im.convert("RGB")).astype(np.float32) / 255.0
    ac = a * 1.15; ac = ac * (2.51 * ac + 0.03) / (ac * (2.43 * ac + 0.59) + 0.14); a = a * 0.55 + np.clip(ac, 0, 1) * 0.45
    lum = a.mean(axis=2, keepdims=True)
    a = a + (1 - lum) * np.array([-0.01, 0.0, 0.025]) * 0.8 + lum * np.array([0.02, 0.008, -0.015])
    a = np.clip(a * VIG, 0.035, 1.0)
    g = GRAIN[int(t * 24) % len(GRAIN)]
    a = np.clip(a + g, 0, 1)
    return Image.fromarray((a * 255).astype(np.uint8))


yy, xx = np.mgrid[0:H, 0:W]
VIG = (1 - 0.42 * (((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H * 0.48) / (H * 0.66)) ** 2)).clip(0.45, 1)[..., None].astype(np.float32)
_gr = np.random.default_rng(7)
GRAIN = [(_gr.standard_normal((H // 2, W // 2, 1)).astype(np.float32) * 0.018).repeat(2, 0).repeat(2, 1) for _ in range(6)]


# ---------- screens ----------
def phone_frame(screen):
    """A phone body around a 700x1400 screen image."""
    sw, sh = screen.size; b = 26
    body = Image.new("RGBA", (sw + 2 * b, sh + 2 * b), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    d.rounded_rectangle([0, 0, sw + 2 * b - 1, sh + 2 * b - 1], 96, fill=(28, 28, 32, 255), outline=(88, 88, 96, 255), width=4)
    m = Image.new("L", screen.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sw - 1, sh - 1], 74, fill=255)
    body.paste(screen, (b, b), m)
    d.rounded_rectangle([b + sw / 2 - 90, b + 24, b + sw / 2 + 90, b + 72], 24, fill=(10, 10, 12, 255))   # dynamic island
    return body


def laptop_frame(screen):
    sw, sh = screen.size; b = 22
    body = Image.new("RGBA", (sw + 2 * b, sh + 2 * b + 46), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    d.rounded_rectangle([0, 0, sw + 2 * b - 1, sh + 2 * b], 26, fill=(24, 24, 28, 255), outline=(80, 80, 88, 255), width=3)
    body.paste(screen, (b, b))
    d.rounded_rectangle([-40 + 0, sh + 2 * b, sw + 2 * b + 0, sh + 2 * b + 44], 14, fill=(150, 152, 160, 255))
    return body


def shadowed(dev, blur=40, off=40, alpha=170):
    pad = blur * 2
    sh = Image.new("RGBA", (dev.width + 2 * pad, dev.height + 2 * pad + off), (0, 0, 0, 0))
    m = dev.split()[3].point(lambda v: alpha if v > 0 else 0)
    blk = Image.new("RGBA", dev.size, (0, 0, 0, 255)); blk.putalpha(m)
    sh.alpha_composite(blk, (pad, pad + off)); sh = sh.filter(ImageFilter.GaussianBlur(blur))
    sh.alpha_composite(dev, (pad, pad)); return sh


def sheet_screen(ui, reveal):
    sw, sh = 980, 760
    im = Image.new("RGBA", (sw, sh), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, sw, 46], fill=(236, 236, 240)); [d.ellipse([18 + i * 26, 16, 32 + i * 26, 30], fill=c) for i, c in enumerate([(255, 95, 87), (255, 189, 46), (40, 200, 64)])]
    d.text((110, 12), "Browser   File   Edit   View   History   Window", font=lf(19), fill=(60, 60, 60))
    d.rectangle([0, 46, sw, 112], fill=(248, 248, 250)); d.rounded_rectangle([18, 58, 60, 100], 6, fill=(30, 142, 62))
    d.text((74, 56), ui.get("title", "Enquiries FINAL v2"), font=lf(26, True), fill=(30, 30, 30)); d.text((74, 88), "File  Edit  View  Insert  Format  Data  Tools", font=lf(16), fill=(90, 90, 90))
    cols = ui["cols"]; rows = ui["rows"]; x0, y0, rh = 60, 160, 62; cw = (sw - x0 - 20) / len(cols)
    d.rectangle([0, 124, sw, 150], fill=(244, 245, 247))
    for j, c in enumerate(cols):
        d.rectangle([x0 + j * cw, y0, x0 + (j + 1) * cw, y0 + rh], fill=(243, 246, 250), outline=(214, 216, 222))
        mltext(d, x0 + j * cw + 14, y0 + 14, c, 30, (30, 30, 30), 800)
    empty = {tuple(e) for e in ui.get("empty", [])}
    for i, r in enumerate(rows[:9]):
        y = y0 + rh * (i + 1); hl = ui.get("mark") == i and reveal > 0.35
        d.text((18, y + 18), str(i + 2), font=lf(18), fill=(140, 140, 140))
        for j, v in enumerate(r):
            fill = (255, 243, 191) if hl else (255, 255, 255)
            if (i, j) in empty and reveal > 0.6: fill = (255, 214, 214)
            d.rectangle([x0 + j * cw, y, x0 + (j + 1) * cw, y + rh], fill=fill, outline=(226, 228, 232))
            if v: mltext(d, x0 + j * cw + 14, y + 14, str(v), 28, (40, 40, 40), 600)
    d.rectangle([0, sh - 40, sw, sh], fill=(244, 245, 247)); d.text((70, sh - 32), "December     November     Old", font=lf(18, True), fill=(60, 110, 60))
    return laptop_frame(im)


def chat_screen(ui, reveal):
    sw, sh = 700, 1400
    im = Image.new("RGBA", (sw, sh), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((60, 40), ui.get("time", "11:20"), font=lf(28, True), fill=(20, 20, 20))
    d.ellipse([sw / 2 - 40, 110, sw / 2 + 40, 190], fill=(200, 204, 214)); nm = ui.get("name", "Customer")
    d.text((sw / 2 - lw(d, nm[:2].upper(), lf(30, True)) / 2, 132), nm[:2].upper(), font=lf(30, True), fill=(80, 80, 90))
    mltext(d, sw / 2 - tlen(nm, 26, 600) / 2, 200, nm, 26, (40, 40, 40))
    d.line([0, 270, sw, 270], fill=(230, 230, 234), width=2)
    msgs = ui["msgs"]; shown = max(1, math.ceil(len(msgs) * min(1, reveal * 1.15))); y = 320
    for me, txt in msgs[:shown]:
        blk = block(txt, 34, (255, 255, 255) if me else (20, 20, 20), maxw=440, wt=600)
        bw, bh = blk.width + 48, blk.height + 34; x = sw - bw - 30 if me else 30
        d.rounded_rectangle([x, y, x + bw, y + bh], 34, fill=(0, 122, 255) if me else (233, 233, 236))
        im.alpha_composite(blk, (int(x + 24), int(y + 14))); y += bh + 22
    d.rounded_rectangle([30, sh - 110, sw - 30, sh - 40], 35, outline=(210, 210, 214), width=3); d.text((70, sh - 92), "Message", font=lf(28), fill=(160, 160, 160))
    return phone_frame(im)


def docs_screen(ui, reveal):
    sw, sh = 700, 1400
    im = Image.new("RGBA", (sw, sh), (245, 241, 234, 255)); d = ImageDraw.Draw(im)
    mltext(d, 50, 110, ui.get("title", "Shared on WhatsApp"), 38, (30, 30, 30), 800)
    items, who = ui["items"], ui.get("who", []); n = max(1, math.ceil(len(items) * min(1, reveal * 1.2))); y = 220
    for i, it in enumerate(items[:n]):
        d.rounded_rectangle([40, y, sw - 40, y + 150], 26, fill=(255, 255, 255))
        d.rounded_rectangle([66, y + 30, 146, y + 120], 12, fill=(229, 57, 53)); d.text((80, y + 60), "PDF", font=lf(24, True), fill=(255, 255, 255))
        mltext(d, 170, y + 26, it, 32, (30, 30, 30), 800)
        if i < len(who): mltext(d, 170, y + 84, "→ " + who[i], 28, (120, 120, 120), 600)
        y += 172
    if reveal > 0.75:
        q = ui.get("q", "ആരുടെ കയ്യിൽ? ആർക്കറിയാം?")
        d.rounded_rectangle([40, y + 10, sw - 40, y + 130], 26, fill=(255, 235, 235)); mltext(d, 70, y + 40, q, 32, (190, 40, 40), 800)
    return phone_frame(im)


def notify_screen(ui, reveal):
    sw, sh = 700, 1400
    im = Image.new("RGBA", (sw, sh), (255, 255, 255, 255)); d = ImageDraw.Draw(im)
    mltext(d, 50, 110, ui.get("title", "Your month"), 44, (20, 20, 20), 800)
    y = 220
    for i, (a, b, c) in enumerate(ui["items"][:6]):
        if reveal < i * 0.18: break
        d.rounded_rectangle([40, y, sw - 40, y + 130], 24, fill=(246, 246, 248))
        d.rounded_rectangle([64, y + 30, 134, y + 100], 18, fill=[(67, 160, 71), (94, 53, 177), (230, 81, 0)][i % 3])
        mltext(d, 156, y + 20, a, 30, (20, 20, 20), 800); mltext(d, 156, y + 72, b, 24, (130, 130, 130), 600)
        col = (211, 47, 47) if any(w in b.lower() for w in ("late", "വൈകി", "pending", "ബാക്കി")) else (46, 125, 50)
        d.text((sw - 60 - lw(d, c, lf(28, True)), y + 46), c, font=lf(28, True), fill=col); y += 150
    return phone_frame(im)


def title_screen(ui, reveal):
    im = Image.new("RGBA", (880, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, 879, 699], 60, fill=(20, 60, 160, 235))
    b = fit_block(ui["text"], 66, (255, 255, 255), 760, 560); im.alpha_composite(b, ((880 - b.width) // 2, (700 - b.height) // 2))
    return im


SCREENS = {"sheet": sheet_screen, "chat": chat_screen, "docs": docs_screen, "notify": notify_screen, "title": title_screen}


def caption_box(txt):
    b = block(txt, 48, (255, 255, 255), maxw=940, wt=800, align="center") if "align" in block.__code__.co_varnames else block(txt, 48, (255, 255, 255), maxw=940, wt=800)
    return b


def build(s, out, seed=0):
    rng = np.random.default_rng(seed); voice = s.get("voice", "F1")
    BG = backdrop(seed)
    aud, segs, t = [], [], 0.2
    for ui, txt in s["lines"]:
        w = load_wav(say(txt, voice)); vd = len(w) / SR
        aud.append((t, w)); segs.append(dict(ui=ui, txt=txt, t0=t, t1=t + vd + 0.25)); t += vd + 0.25
    we = load_wav(say(s["end"], voice)); t_end = t; aud.append((t_end + 0.2, we))
    DUR = t_end + len(we) / SR + 2.6
    END, PILL, (PX, PY) = end_card(s)
    capc, devc = {}, {}
    hook = block(s["hook"], 66, (255, 255, 255), maxw=940, wt=800)
    sample = block("Sample data, for illustration", 24, (170, 170, 178), maxw=600, wt=600)

    def frame(tt):
        if tt >= t_end:
            im = END.copy(); paste(im, PILL, PX, PY, scale=1 + 0.03 * math.sin((tt - t_end) * 5)); return im, None
        sg = next((x for x in segs if x["t0"] <= tt < x["t1"]), segs[-1]); i = segs.index(sg)
        lt_ = tt - sg["t0"]; span = sg["t1"] - sg["t0"]; reveal = min(1.0, lt_ / max(0.6, span * 0.8))
        key = (i, int(reveal * 12))
        if key not in devc:
            ui = sg["ui"]; dev = SCREENS[ui["t"]](ui, reveal)
            sc = min(1040 / dev.width, 1240 / dev.height); dev = dev.resize((int(dev.width * sc), int(dev.height * sc)), Image.LANCZOS)
            devc[key] = shadowed(dev) if ui["t"] != "title" else dev
        dev = devc[key]
        im = BG.copy()
        z = 1 + 0.05 * (lt_ / span); drift = math.sin(tt * 0.6 + i) * 10
        dw, dh = int(dev.width * z), int(dev.height * z); dv = dev.resize((dw, dh), Image.BILINEAR)
        alpha = min(1, lt_ / 0.3)
        paste(im, dv, (W - dw) // 2 + drift, 470 + (1260 - dh) // 2, alpha=alpha)
        if sg["ui"]["t"] not in ("title",): paste(im, sample, (W - sample.width) // 2, 1745)
        # one caption line at the top; the first scene opens on the hook
        if i == 0 and tt < min(2.4, sg["t1"]): c = hook
        else:
            if i not in capc: capc[i] = block(sg["txt"] if len(sg["txt"]) <= 70 else sg["ui"].get("cap", sg["txt"][:68] + "…"), 46, (255, 255, 255), maxw=960, wt=800)
            c = capc[i]
        shade = Image.new("RGBA", (W, c.height + 80), (0, 0, 0, 110)); paste(im, shade.filter(ImageFilter.GaussianBlur(20)), 0, 220)
        paste(im, c, (W - c.width) // 2, 260)
        tdraw(ImageDraw.Draw(im), 60, 1820, "@" + BRAND, 30, (200, 200, 206), 600)
        return grade(im, tt, seed), None

    mx = Mixer(DUR, seed); mx.room(0.010, 0.0)
    for t0, w in aud: mx.add(t0, w)
    for sg in segs: mx.blip(sg["t0"], 660, 0.05)
    wav = out + ".wav"; mx.save(wav)
    encode(frame, DUR, wav, out, crf=25); os.remove(wav)
    cov = frame(min(segs[0]["t1"] - 0.05, segs[0]["t0"] + 2.0))[0]
    return dict(duration=round(DUR, 1), cover_frame=cov)   # 2 Jan: build.py needs the cover frame (3 factory runs failed without it)
