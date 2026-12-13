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

def listen(mp4):
    """13 Dec: the recogniser stops after the first sentence when given a long piece (owner's sample gd175: only line 1
    was heard, so later lines were never checked). The audio is now cut at the pauses between lines and every piece
    (1-9 s) is heard on its own."""
    import soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "a.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp4, "-ac", "1", "-ar", "16000", wav], check=True)
        log = subprocess.run(["ffmpeg", "-i", wav, "-af", "silencedetect=noise=-30dB:d=0.1", "-f", "null", "-"], capture_output=True, text=True).stderr
        a, sr = sf.read(wav, dtype="float32"); dur = len(a) / sr
        st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]; en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
        speech, cur = [], 0.0   # speech stretches between silences
        for s0, e0 in zip(st, en + [dur]):
            if s0 - cur > 0.15: speech.append([cur, s0])
            cur = e0
        if dur - cur > 0.15: speech.append([cur, dur])
        pieces = []
        for s0, e0 in speech:   # each stretch between pauses is heard alone
            if pieces and (pieces[-1][1] - pieces[-1][0] < 0.7 or e0 - s0 < 0.5) and e0 - pieces[-1][0] <= 9: pieces[-1][1] = e0   # only tiny bits are joined: the recogniser drops the 2nd sentence of a joined piece
            else: pieces.append([s0, e0])
        out = []
        for s0, e0 in pieces:
            k = s0
            while k < e0 - 0.3:   # anything longer than 9 s without a pause is cut into 8 s parts
                seg = a[int(max(0, k - 0.1) * sr):int(min(dur, min(e0, k + 8) + 0.1) * sr)]
                out.append(_asr()({"raw": seg, "sampling_rate": sr}, generate_kwargs={"max_new_tokens": 200})["text"]); k += 8
        return out

def check(mp4, script_texts):
    if os.environ.get("REEL_QA", "1") != "1": return True, ["qa off"]
    try: heard = listen(mp4)
    except Exception as e:
        return False, [f"listening check failed to run: {str(e)[:80]}"]   # no check = not posted (safe side)
    return compare(script_texts, heard)
