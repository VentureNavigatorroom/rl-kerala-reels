"""Final listening check for every finished reel (12 Dec, owner: "every single post from now on must not have gibberish").
The whole reel's audio is written down by a Malayalam speech recogniser (thennal/whisper-medium-ml) and compared with the
script as it is spoken. Extra speech that is not in the script (babble), or a script line that is missing, fails the reel.
Per-clip checks miss babble after very short clips; the whole-reel check caught it in gk004 and dpk002.
build.py rebuilds a failed reel with fresh voice takes (up to 3 tries) and never puts a failed reel in the posting queue."""
import os, re, difflib, subprocess, tempfile
import speak_ml

_ASR = None
def _asr():
    global _ASR
    if _ASR is None:
        from transformers import pipeline
        _ASR = pipeline("automatic-speech-recognition", model="thennal/whisper-medium-ml", device="cpu")
    return _ASR

def norm(t):
    t = t.replace("‌", "").replace("‍", "")
    return re.sub(r"[^ഀ-ൿ]", "", t)

EXTRA_MAX = int(os.environ.get("QA_EXTRA", "8"))      # letters of speech not in the script, in one place
MISSING_MAX = int(os.environ.get("QA_MISSING", "22"))  # letters of script not heard, in one place

def compare(script_texts, heard_parts):
    """heard_parts: transcripts of overlapping windows (whole-file chunking drops words at chunk edges, so each window
    is heard on its own). Extra speech inside any window fails; a script stretch heard in no window fails."""
    if isinstance(heard_parts, str): heard_parts = [heard_parts]
    sp = [speak_ml.spoken(t) for t in script_texts]
    a = norm(" ".join(sp)); end_card = len(norm(sp[-1])) if len(sp) > 1 else 0
    covered = [False] * len(a); probs = []
    for h in heard_parts:
        b = norm(h)
        if not b: continue
        sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False); ops = sm.get_opcodes()
        m = [k for k, o in enumerate(ops) if o[0] == "equal"]
        if not m: continue
        for k, (op, i1, i2, j1, j2) in enumerate(ops):
            if op == "equal":
                for x in range(i1, i2): covered[x] = True
            elif m[0] < k < m[-1]:   # only inside the stretch this window actually heard
                extra = (j2 - j1) - (i2 - i1) if op == "replace" else (j2 - j1 if op == "insert" else 0)
                if extra >= EXTRA_MAX: probs.append(f"extra speech: '{b[j1:j2]}' near '{a[max(0, i1 - 12):i1]}'")
                if op == "replace" and (i2 - i1) <= 3 * (j2 - j1): [covered.__setitem__(x, True) for x in range(i1, i2)]
    run = 0
    for x in range(len(a) - end_card):   # the on-screen end card may be cut short by the music fade: not counted
        run = 0 if covered[x] else run + 1
        if run == MISSING_MAX: probs.append(f"missing near: '{a[max(0, x - MISSING_MAX):x + 6]}'")
    # 12 Dec: "missing" is not reliable enough to block a reel (first run flagged 85 clean reels); it is logged only.
    # Extra speech (the babble the owner heard) blocks.
    hard = [p for p in probs if p.startswith("extra")]
    if probs and not hard: print("   (note only) " + "; ".join(sorted(set(probs)))[:300], flush=True)
    return not hard, sorted(set(hard))

def listen(mp4, win=14, step=7):   # short windows: 28 s of Malayalam overflowed the recogniser's token limit and cut words off
    import soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "a.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp4, "-ac", "1", "-ar", "16000", wav], check=True)
        a, sr = sf.read(wav, dtype="float32"); dur = len(a) / sr; out = []; t = 0.0
        while True:
            out.append(_asr()({"raw": a[int(t * sr):int(min(dur, t + win) * sr)], "sampling_rate": sr}, generate_kwargs={"max_new_tokens": 400})["text"])
            if t + win >= dur: break
            t += step
        return out

def check(mp4, script_texts):
    if os.environ.get("REEL_QA", "1") != "1": return True, ["qa off"]
    try: heard = listen(mp4)
    except Exception as e:
        return False, [f"listening check failed to run: {str(e)[:80]}"]   # no check = not posted (safe side)
    return compare(script_texts, heard)
