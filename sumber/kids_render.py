# -*- coding: utf-8 -*-
import sys, os, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kids_content import V

W, H, FPS = 1080, 1920, 30
FD = "/usr/share/fonts/opentype/inter/"
NOTO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
NAVY, BODY = (30, 42, 90), (60, 70, 110)
_fc = {}
def font(n, s):
    k = (n, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + n, s)
    return _fc[k]
def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def _wrap(text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines
def wrap(text, f, maxw):
    base = _wrap(text, f, maxw); n = len(base)
    if n > 1:
        w = maxw
        while w > maxw * 0.5 and len(_wrap(text, f, w - 10)) == n: w -= 10
        return _wrap(text, f, w)
    return base

def text_img(text, f, fill, maxw, spacing=1.2, pad=8):
    lines = wrap(text, f, maxw); lh = int(f.size * spacing)
    w, h = maxw + pad * 2, lh * len(lines) + pad * 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        d.text((w / 2, pad + i * lh + lh / 2), ln, font=f, fill=fill + (255,), anchor="mm")
    return im

_ec = {}
def emoji(ch, size):
    k = (ch, size)
    if k in _ec: return _ec[k]
    f = ImageFont.truetype(NOTO, 109)
    im = Image.new("RGBA", (200, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    s = size / max(im.size)
    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    _ec[k] = im; return im

def rrect(w, h, r, fill):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=fill); return im

def star(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)

def make_bg(c1, c2, seed):
    a, b = np.array(hexrgb(c1), float), np.array(hexrgb(c2), float)
    CH = H + 400
    t = np.linspace(0, 1, CH)[:, None, None]; xs = np.linspace(0, 0.3, W)[None, :, None]
    g = np.clip(t * 0.8 + xs, 0, 1)
    img = Image.fromarray((a * (1 - g) + b * g).astype(np.uint8), "RGB").convert("RGBA")
    ov = Image.new("RGBA", (W, CH), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    rng = np.random.default_rng(seed)
    for _ in range(14):
        x, y, r = int(rng.integers(0, W)), int(rng.integers(0, CH)), int(rng.integers(30, 110))
        if rng.random() < 0.5: d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, int(rng.integers(28, 55))))
        else: star(d, x, y, r, (255, 255, 255, int(rng.integers(35, 70))))
    return Image.alpha_composite(img, ov).convert("RGB")

def mascot(variant):
    S = 2; im = Image.new("RGBA", (260 * S, 300 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    nv = (30, 58, 138)
    def sc(*p): return [x * S for x in p]
    d.line(sc(130, 22, 130, 58), fill=nv, width=8 * S); d.ellipse(sc(114, 6, 146, 38), fill=(244, 63, 94), outline=nv, width=5 * S)
    d.rounded_rectangle(sc(70, 215, 190, 296), 28 * S, fill=(96, 165, 250), outline=nv, width=7 * S)
    d.ellipse(sc(114, 238, 146, 270), fill=(253, 224, 71), outline=nv, width=4 * S)
    for cx_ in (22, 238): d.ellipse(sc(cx_ - 20, 120, cx_ + 20, 160), fill=(251, 191, 36), outline=nv, width=6 * S)
    d.rounded_rectangle(sc(30, 55, 230, 225), 50 * S, fill=(147, 197, 253), outline=nv, width=8 * S)
    d.rounded_rectangle(sc(55, 80, 205, 200), 34 * S, fill=(30, 42, 90))
    cy = (67, 232, 249)
    for ex in (100, 160):
        if variant == "blink": d.rounded_rectangle(sc(ex - 16, 122, ex + 16, 129), 3 * S, fill=cy)
        else: d.ellipse(sc(ex - 16, 108, ex + 16, 140), fill=cy); d.ellipse(sc(ex - 6, 114, ex + 2, 122), fill=(255, 255, 255))
    for cx_ in (78, 182): d.ellipse(sc(cx_ - 9, 152, cx_ + 9, 170), fill=(249, 168, 212))
    if variant == "open": d.ellipse(sc(112, 150, 148, 186), fill=(244, 114, 182))
    else: d.arc(sc(98, 138, 162, 182), 25, 155, fill=cy, width=8 * S)
    return im.resize((260, 300), Image.LANCZOS)

def ease_out(p): p = max(0., min(1., p)); return 1 - (1 - p) ** 3
def ease_back(p):
    p = max(0., min(1., p)); c1, c3 = 1.70158 * 1.2, 1.70158 * 1.2 + 1
    return 1 + c3 * (p - 1) ** 3 + c1 * (p - 1) ** 2

CARD_X, CARD_Y, CARD_W, CARD_H = 90, 600, 900, 830
TW = 760  # text width

def build(v):
    acc = hexrgb(v["accent"]); cx = lambda im: (W - im.width) // 2
    slides = []
    def finish(els, dur, sfx, kind): slides.append(dict(els=els, dur=dur, sfx=sfx, kind=kind))
    def layout(parts):  # parts: list of (img or [imgs row], gap_after, anim, delay, until)
        total = sum((max(i.height for i in p[0]) if isinstance(p[0], list) else p[0].height) + p[1] for p in parts) - parts[-1][1]
        y = int(CARD_Y + CARD_H / 2 - total / 2); els = []
        for pr in parts:
            img, gap, anim, delay, until = pr
            if isinstance(img, list):  # row of emoji, staggered
                h = max(i.height for i in img); tw = sum(i.width for i in img) + 20 * (len(img) - 1); x = (W - tw) // 2
                for k, i in enumerate(img):
                    els.append(dict(img=i, x=x, y=y + (h - i.height) // 2, anim="pop", delay=delay + 0.12 * k, until=None)); x += i.width + 20
                y += h + gap
            else:
                els.append(dict(img=img, x=cx(img), y=y, anim=anim, delay=delay, until=until)); y += img.height + gap
        return els
    # title
    row = [emoji(e, 170) for e in v["emojis"]]
    t = text_img(v["title"], font("Inter-ExtraBold.otf", 92), NAVY, TW, 1.15)
    s = text_img(v["sub"], font("Inter-Bold.otf", 54), acc, TW)
    finish(layout([(row, 50, "pop", 0.0, None), (t, 40, "rise", 0.5, None), (s, 0, "rise", 0.9, None)]), 3.8, [(0.0, "pop")], "title")
    for sl in v["slides"]:
        k = sl["kind"]; col = hexrgb(sl.get("color", v["accent"]))
        if k == "quiz":
            lab = text_img("Tebak, yuk!", font("Inter-ExtraBold.otf", 62), acc, TW)
            q = text_img(sl["q"], font("Inter-Bold.otf", 58), NAVY, TW, 1.3)
            e = emoji("❓", 200)
            digs = [text_img(str(n), font("Inter-ExtraBold.otf", 190), acc, 200, 1.0, 0) for n in (3, 2, 1)]
            els = layout([(lab, 30, "rise", 0.0, None), (q, 50, "rise", 0.3, None), (e, 0, "pop", 0.9, 1.4)])
            ey, eh = els[-1]["y"], e.height
            for d_, a, b in zip(digs, (1.4, 2.3, 3.2), (2.3, 3.2, 4.6)):
                els.append(dict(img=d_, x=cx(d_), y=ey + (eh - d_.height) // 2, anim="pop", delay=a, until=b))
            finish(els, 4.6, [(0.0, "pop"), (1.4, "beep"), (2.3, "beep"), (3.2, "beep")], "quiz")
        else:
            parts = []; head_f = font("Inter-ExtraBold.otf", 104)
            if sl.get("label"): parts.append((text_img(sl["label"], font("Inter-ExtraBold.otf", 52), acc, TW), 20, "rise", 0.0, None))
            if k == "reveal": parts.append((text_img("Jawabannya...", font("Inter-Bold.otf", 52), acc, TW), 10, "rise", 0.0, None))
            if sl.get("big"): parts.append((text_img(sl["big"], font("Inter-ExtraBold.otf", 190), acc, 500, 1.0, 0), 10, "pop", 0.0, None))
            if sl.get("count"):
                n = sl["count"]; sz = 120 if n > 5 else 140
                rows = [[emoji(sl["emoji"], sz) for _ in range(min(5, n - r * 5))] for r in range((n + 4) // 5)]
                for ri, r in enumerate(rows): parts.append((r, 10, "pop", 0.25 + ri * 0.6, None))
            else:
                parts.append((emoji(sl["emoji"], 250 if k == "reveal" else 270), 30, "pop", 0.15, None))
            parts.append((text_img(sl["head"], head_f, col, TW, 1.1), 18 if sl["body"] else 0, "rise", 0.45, None))
            if sl["body"]: parts.append((text_img(sl["body"], font("Inter-Medium.otf", 54), BODY, TW, 1.3), 0, "rise", 0.8, None))
            dur = sl.get("dur") or min(5.0, max(2.8, 2.0 + len(sl["head"] + sl["body"]) * 0.045))
            if k == "reveal": dur = max(dur, 4.0)
            finish(layout(parts), dur, [(0.0, "tada" if k == "reveal" else "pop")], k)
    # CTA
    c1 = text_img("Sampai jumpa lagi!", font("Inter-ExtraBold.otf", 96), NAVY, TW, 1.15)
    c2 = text_img("Ikuti Robo untuk belajar sambil bermain", font("Inter-Medium.otf", 54), BODY, TW, 1.3)
    pill = rrect(520, 130, 65, (255, 0, 51, 255)); ImageDraw.Draw(pill).text((260, 68), "SUBSCRIBE", font=font("Inter-ExtraBold.otf", 60), fill=(255, 255, 255), anchor="mm")
    finish(layout([([emoji("👋", 200)], 30, "pop", 0.0, None), (c1, 20, "rise", 0.3, None), (c2, 50, "rise", 0.6, None), (pill, 0, "pop", 1.0, None)]), 3.8, [(0.0, "tada")], "cta")
    return slides

# ---------- audio
SR = 44100
def mfreq(m): return 440.0 * 2 ** ((m - 69) / 12)
def add(buf, start, sig, amp=1.0):
    i = int(start * SR)
    if i >= len(buf): return
    n = min(len(sig), len(buf) - i); buf[i:i + n] += sig[:n] * amp
def tone(f, dur, kind="tri", attack=0.01, decay=6.0):
    n = int(dur * SR); t = np.arange(n) / SR
    ph = 2 * np.pi * f * t
    w = (2 / np.pi) * np.arcsin(np.sin(ph)) if kind == "tri" else np.sin(ph)
    if kind == "tri": w = w + 0.25 * np.sin(2 * ph)
    env = np.minimum(1, t / attack) * np.exp(-decay * t)
    return w * env
def synth(v, slides, total):
    n = int(total * SR); buf = np.zeros(n); step = 60.0 / v["bpm"] / 2
    roots = [60, 57, 53, 55]; tones = [[0, 4, 7, 12], [0, 3, 7, 12], [0, 4, 7, 12], [0, 4, 7, 12]]
    pats = [[0, 1, 2, 1, 0, 1, 2, 3], [2, 1, 0, 1, 2, 3, 2, 1], [0, 2, 1, 2, 3, 2, 1, 0]]
    pat = pats[v["pat"]]; rng = np.random.default_rng(v["bpm"])
    k = 0; t = 0.0
    while t < total:
        bar = (k // 8) % 4; s = k % 8; root = roots[bar] + v["key"]
        m = root + 12 + tones[bar][pat[s]]
        if not (s in (3, 7) and rng.random() < 0.3): add(buf, t, tone(mfreq(m), 0.45, "tri", 0.008, 7.0), 0.30)
        if s in (0, 4): add(buf, t, tone(mfreq(root - 12), 0.9, "sin", 0.01, 3.0), 0.45)
        sh = rng.standard_normal(int(0.04 * SR)) * np.exp(-np.arange(int(0.04 * SR)) / (0.008 * SR)); add(buf, t, sh, 0.05 if s % 2 == 0 else 0.1)
        t += step; k += 1
    # sfx
    off = 0.0
    for s_ in slides:
        for (dt, kind) in s_["sfx"]:
            st = off + dt
            if kind == "pop":
                tt = np.arange(int(0.14 * SR)) / SR; f = 500 + 900 * tt / 0.14
                add(buf, st, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 18), 0.45)
            elif kind == "beep": add(buf, st, tone(784, 0.18, "sin", 0.005, 14.0), 0.5)
            elif kind == "tada":
                for j, mm in enumerate((72, 76, 79, 84)): add(buf, st + j * 0.09, tone(mfreq(mm), 0.6, "tri", 0.005, 5.0), 0.45)
        off += s_["dur"]
    buf *= np.minimum(1, (total - np.arange(n) / SR) / 1.0)
    buf = np.tanh(buf * 1.2) * 0.6
    return (buf * 32767).astype(np.int16)

def render(v, outdir):
    slides = build(v); total = sum(s["dur"] for s in slides); nframes = int(total * FPS)
    bg = make_bg(v["c1"], v["c2"], sum(map(ord, v["slug"])))
    acc = hexrgb(v["accent"])
    # persistent layers
    shadow = Image.new("RGBA", (CARD_W + 120, CARD_H + 120), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((60, 76, 60 + CARD_W, 76 + CARD_H), 70, fill=(0, 0, 0, 70))
    shadow = shadow.filter(ImageFilter.GaussianBlur(20))
    card = rrect(CARD_W, CARD_H, 70, (255, 255, 255, 255))
    mv = {n: mascot(n) for n in ("normal", "blink", "open")}
    cf = font("Inter-ExtraBold.otf", 40); label = v["cat"]; tw = int(cf.getlength(label)) + 80
    chip = rrect(tw, 80, 40, (255, 255, 255, 60)); ImageDraw.Draw(chip).text((tw / 2, 40), label, font=cf, fill=(255, 255, 255), anchor="mm")
    wav = os.path.join(outdir, "_" + v["slug"] + ".wav")
    with wave.open(wav, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(synth(v, slides, total).tobytes())
    out = os.path.join(outdir, v["slug"] + ".mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.2f}", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    bounds, a_ = [], 0.0
    for s in slides: bounds.append((a_, a_ + s["dur"])); a_ += s["dur"]
    ns = len(slides); gap = 8; segw = (880 - gap * (ns - 1)) / ns
    for fi in range(nframes):
        t = fi / FPS
        off = int(200 + 200 * math.sin(t * 0.35 + 1))
        frame = bg.crop((0, off, W, off + H))
        si = next((i for i, (a, b) in enumerate(bounds) if a <= t < b), ns - 1)
        lt = t - bounds[si][0]; dur = slides[si]["dur"]
        d = ImageDraw.Draw(frame)
        for k in range(ns):
            x = 100 + k * (segw + gap)
            d.rounded_rectangle((x, 170, x + segw, 180), 5, fill=(255, 255, 255, ) if False else tuple(int(c * 0.55) for c in hexrgb(v["c2"])))
            fr = 1.0 if k < si else (lt / dur if k == si else 0)
            if fr > 0: d.rounded_rectangle((x, 170, x + max(10, segw * fr), 180), 5, fill=(255, 255, 255))
        frame.paste(chip, ((W - chip.width) // 2, 215), chip)
        # mascot
        speaking = (lt < 1.6 and int(lt * 5) % 2 == 0) or (slides[si]["kind"] == "reveal" and lt < 2.5 and int(lt * 5) % 2 == 0)
        var = "blink" if (t % 3.3) < 0.13 else ("open" if speaking else "normal")
        by = 300 + int(10 * math.sin(t * 3.2)); m = mv[var]
        frame.paste(m, ((W - m.width) // 2, by), m)
        frame.paste(shadow, (CARD_X - 60, CARD_Y - 60), shadow)
        frame.paste(card.convert("RGB"), (CARD_X, CARD_Y), card.getchannel("A"))
        fade_out = max(0.0, min(1.0, (dur - lt) / 0.25))
        for el in slides[si]["els"]:
            if lt < el["delay"] or (el["until"] is not None and lt >= el["until"]): continue
            p_ = (lt - el["delay"]) / 0.5; im = el["img"]; x, y = el["x"], el["y"]
            al = min(1.0, p_ * 2.5)
            if el["until"] is not None: al = min(al, max(0.0, (el["until"] - lt) / 0.12))
            al *= fade_out
            if al <= 0.01: continue
            if el["anim"] == "pop":
                s = max(0.05, ease_back(p_)); nw, nh = max(1, int(im.width * s)), max(1, int(im.height * s))
                im = im.resize((nw, nh), Image.BILINEAR); x += (el["img"].width - nw) // 2; y += (el["img"].height - nh) // 2
            elif el["anim"] == "rise": y += int((1 - ease_out(p_)) * 50)
            lut = [int(i * al) for i in range(256)]
            frame.paste(im.convert("RGB"), (x, y), im.getchannel("A").point(lut))
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait(); os.remove(wav)
    return out

if __name__ == "__main__":
    outdir = sys.argv[1]; only = sys.argv[2:]; os.makedirs(outdir, exist_ok=True)
    from multiprocessing import Pool
    todo = [v for v in V if not only or v["slug"] in only]
    with Pool(4) as pool:
        for o in pool.starmap(render, [(v, outdir) for v in todo]): print("done", o, flush=True)
