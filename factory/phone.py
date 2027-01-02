"""2 Jan 2027 (owner): our phone number on every reel, from the first frame to the last.
A small pill at the top all through, and a bigger "WhatsApp or call" card line over the last seconds
(the owner prefers WhatsApp messages to calls, so WhatsApp comes first). Drawn on the finished video;
the sound is copied untouched, so the listening check is not affected."""
import os, subprocess, tempfile, json
from PIL import Image, ImageDraw
from common import tdraw, tlen

PHONE = "+91 81378 26016"
W, H = 1080, 1920
GREEN = (37, 211, 102)


def _pill():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    t = "WhatsApp / Call  " + PHONE; s = 34; tw = tlen(t, s, 800)
    x0 = (W - tw) / 2 - 58; x1 = (W + tw) / 2 + 30; y0, y1 = 118, 182
    d.rounded_rectangle([x0, y0, x1, y1], radius=32, fill=(255, 255, 255, 235))
    d.ellipse([x0 + 24, y0 + 24, x0 + 40, y0 + 40], fill=GREEN)
    tdraw(d, x0 + 50, y0 + 30, t, s, (20, 20, 20), 800)
    return im


def _end():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    a = "WhatsApp us or call"; b = PHONE
    ya = 1440; d.rounded_rectangle([140, ya - 20, W - 140, ya + 190], radius=40, fill=(20, 24, 32, 240))
    tdraw(d, (W - tlen(a, 40, 600)) / 2, ya + 34, a, 40, (230, 230, 230), 600)
    tdraw(d, (W - tlen(b, 66, 800)) / 2, ya + 112, b, 66, (255, 255, 255), 800)
    
    return im


def _dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout.strip() or 0)


# 2 Jan 2027 (owner: make the older cartoon and 3D reels more realistic): a light film look on every reel that is not already
# a realistic 'screen' reel: slightly lower saturation, a soft S-curve, gentle vignette and moving grain (from the owner's prompt file:
# colour grade, vignette, grain). Kept light so text and faces stay clear.
GRADE = "eq=contrast=1.04:saturation=0.9:gamma=0.98,curves=preset=medium_contrast,vignette=angle=PI/6,noise=alls=7:allf=t+u"

def add(path, end_secs=3.0, pill=True, grade=True):
    """Burn the number into the finished reel at `path` (in place) and/or add the film look. Returns True when done."""
    d = _dur(path)
    if d <= 1: return False
    tmp = tempfile.mkdtemp(); pill, end = f"{tmp}/p.png", f"{tmp}/e.png"
    _pill().save(pill); _end().save(end)
    t0 = max(0.0, d - end_secs); out = path[:-4] + ".ph.mp4"
    g = (GRADE + ",") if grade else ""
    if pill: fc = f"[0:v]{g}null[g];[g][1:v]overlay=0:0[a];[a][2:v]overlay=0:0:enable='gte(t,{t0:.2f})'[v]"
    else: fc = f"[0:v]{g}null[v]"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-i", pill, "-i", end, "-filter_complex", fc,
                        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], capture_output=True, text=True)
    if r.returncode != 0 or _dur(out) < d - 0.3:
        if os.path.exists(out): os.remove(out)
        raise RuntimeError("phone overlay failed: " + r.stderr[-300:])
    os.replace(out, path); return True
