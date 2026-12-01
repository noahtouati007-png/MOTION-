# Music bed + SFX + voice mix for the "Bûches de Noël 2026" TikTok series (deterministic).
# python3 tools/audio_series.py  → writes audio/*.wav in each project folder
import os
import numpy as np
import soundfile as sf
import json

SR = 48000
rng = np.random.default_rng(1224)
here = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(here, "..", "audio")



def note(m):
    return 440 * 2 ** ((m - 69) / 12)


def env(n, a=0.005, r=0.2):
    e = np.ones(n)
    ai = max(1, int(a * SR))
    e[:ai] = np.linspace(0, 1, ai)
    return e * np.exp(-np.arange(n) / (r * SR))


def add(buf, x, t, g=1.0):
    i = int(t * SR)
    j = min(len(buf), i + len(x))
    if 0 <= i < len(buf) and j > i:
        buf[i:j] += g * x[: j - i]


def lp(x, a):  # one-pole lowpass (vectorised via lfilter-like loop on chunks)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += a * (x[i] - acc)
        y[i] = acc
    return y


def hp(x, a):
    return x - lp(x, a)




def build(D, voice_path, out_dir, ev, vo_off=0.40):
    global N, t_all
    N = int(SR * D)
    t_all = np.arange(N) / SR
    g = globals()
    g["N"] = N
    # ───────── MUSIC ─────────
    BPM = 112
    BEAT = 60 / BPM
    BAR = 4 * BEAT
    # C  Am  F  G   (roots / chord tones)
    prog = [(48, [60, 64, 67]), (45, [57, 60, 64]), (41, [57, 60, 65]), (43, [55, 59, 62])]
    # little glockenspiel tune (scale degrees in C), 8 eighths per bar, None = rest
    tune = [
        [76, None, 79, 76, 74, None, 72, None],
        [72, None, 76, 72, 69, None, 71, 72],
        [69, None, 72, 77, 76, None, 74, None],
        [74, 76, 74, 71, 67, None, None, None],
    ]
    pad = np.zeros(N)
    glock = np.zeros(N)
    bells = np.zeros(N)
    bass = np.zeros(N)
    drm = np.zeros(N)
    
    kick_n = int(0.3 * SR)
    tk = np.arange(kick_n) / SR
    kick = np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-tk * 30)) / SR) * np.exp(-tk * 11)
    jingle_n = int(0.12 * SR)
    
    
    def jingle(g=1.0):
        x = rng.standard_normal(jingle_n)
        x = hp(x, 0.35)
        tt = np.arange(jingle_n) / SR
        ring = sum(np.sin(2 * np.pi * f * tt) for f in (5200, 6900, 8300)) * 0.15
        return (x * 0.6 + ring) * env(jingle_n, 0.002, 0.03) * g
    
    
    def glock_note(m, dur=0.9):
        n = int(dur * SR)
        tt = np.arange(n) / SR
        f = note(m)
        x = np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 9) + 0.15 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt * 20)
        return x * env(n, 0.002, 0.35)
    
    
    def level(t):  # energy per section
        if t < 0.3:
            return 0
        return 2
    
    
    nbars = int(D / BAR) + 1
    for b in range(nbars):
        t0 = b * BAR
        root, ch = prog[b % 4]
        # pad (soft strings)
        n = int((BAR + 0.1) * SR)
        tt = np.arange(n) / SR
        x = sum(np.sin(2 * np.pi * note(m) * tt * (1 + d)) for m in ch for d in (-0.002, 0.002))
        x = x * np.minimum(1, tt / 0.4) * np.minimum(1, (n / SR - tt) / 0.4)
        add(pad, x, t0, 0.035)
        for k in range(8):
            t = t0 + k * BEAT / 2
            if t >= D:
                break
            lvl = level(t)
            if lvl == 0:
                continue
            add(bells, jingle(1.0 if k % 2 == 1 else 0.55), t, 0.16)
            m = tune[b % 4][k]
            if m is not None and lvl >= 1:
                add(glock, glock_note(m), t, 0.11)
            if k % 2 == 0:  # bass on beats
                nb = int(BEAT * 0.95 * SR)
                tb = np.arange(nb) / SR
                xb = (np.sin(2 * np.pi * note(root) * tb) + 0.3 * np.sin(4 * np.pi * note(root) * tb)) * env(nb, 0.005, 0.25)
                add(bass, xb, t, 0.22)
            if k in (0, 4) and lvl >= 2:
                add(drm, kick, t, 0.45)
    
    music = pad + glock + bells + bass + drm
    # final ritardando-ish: last chord ring + fade
    end_chord = sum(glock_note(m, 2.5) for m in (72, 76, 79, 84))
    add(music, end_chord, D - 2.0, 0.09)
    fade = np.ones(N)
    fi = int(0.4 * SR)
    fade[:fi] = np.linspace(0, 1, fi)
    f0, f1 = int((D - 2.1) * SR), N
    fade[f0:f1] = np.linspace(1, 0, f1 - f0) ** 1.5
    music *= fade
    
    # ───────── SFX ─────────
    sfx = np.zeros(N)
    
    
    def whoosh(dur=0.45):
        n = int(dur * SR)
        x = rng.standard_normal(n)
        tt = np.linspace(0, 1, n)
        a = 0.02 + 0.25 * np.sin(np.pi * tt) ** 2
        y = np.empty(n)
        acc = 0.0
        for i in range(n):
            acc += a[i] * (x[i] - acc)
            y[i] = acc
        return y * np.sin(np.pi * tt) ** 1.5
    
    
    def pop():
        n = int(0.12 * SR)
        tt = np.arange(n) / SR
        return np.sin(2 * np.pi * np.cumsum(900 - 600 * tt / 0.12) / SR) * env(n, 0.001, 0.035)
    
    
    def tick():
        n = int(0.03 * SR)
        tt = np.arange(n) / SR
        return (np.sin(2 * np.pi * 2400 * tt) + 0.5 * rng.standard_normal(n)) * env(n, 0.0005, 0.006)
    
    
    def click():
        n = int(0.05 * SR)
        tt = np.arange(n) / SR
        return (np.sin(2 * np.pi * 1800 * tt) * 0.6 + hp(rng.standard_normal(n), 0.4)) * env(n, 0.0005, 0.01)
    
    
    def bip():
        n = int(0.16 * SR)
        tt = np.arange(n) / SR
        e = np.minimum(1, tt / 0.004) * np.minimum(1, (0.16 - tt) / 0.01)
        return np.sign(np.sin(2 * np.pi * 2350 * tt)) * 0.35 * e
    
    
    def chime(notes=(84, 88, 91, 96), gap=0.07):
        out = np.zeros(int((gap * len(notes) + 1.6) * SR))
        for i, m in enumerate(notes):
            x = glock_note(m, 1.5)
            s = int(i * gap * SR)
            out[s : s + len(x)] += x
        return out
    
    
    def impact():
        n = int(0.6 * SR)
        tt = np.arange(n) / SR
        body = np.sin(2 * np.pi * np.cumsum(70 + 120 * np.exp(-tt * 20)) / SR) * np.exp(-tt * 6)
        return body + 0.3 * lp(rng.standard_normal(n), 0.1) * np.exp(-tt * 10)
    
    
    for t in ev.get("whoosh", []): add(sfx, whoosh(), t - 0.15, 0.35)
    for t in ev.get("pop", []): add(sfx, pop(), t + 0.05, 0.35)
    for t in ev.get("impact", []): add(sfx, impact(), t, 0.45)
    for t in ev.get("click", []): add(sfx, click(), t, 0.35)
    for t in ev.get("tick", []): add(sfx, tick(), t, 0.3)
    for t in ev.get("chime", []): add(sfx, chime(), t, 0.4)
    for t in ev.get("chime2", []): add(sfx, chime((72, 76, 79, 84, 88)), t, 0.4)
    music_n = music * (10 ** (-11.5 / 20) / (np.max(np.abs(music)) + 1e-9))
    sfx_n = sfx * (10 ** (-8 / 20) / (np.max(np.abs(sfx)) + 1e-9))
    os.makedirs(out_dir, exist_ok=True)
    tracks = {"musique": music_n, "sfx": sfx_n}
    if voice_path:
        v, vsr = sf.read(voice_path)
        if v.ndim > 1: v = v.mean(axis=1)
        frame = int(0.02 * SR)
        rms = np.sqrt(np.convolve(v**2, np.ones(frame) / frame, mode="same"))
        speech = rms > 10 ** (-38 / 20)
        vl = v.copy(); i = 0; L = len(v); target = 10 ** (-17 / 20)
        while i < L:
            if not speech[i]: i += 1; continue
            j = i; gap = 0
            while j < L and gap < int(0.25 * SR):
                gap = gap + 1 if not speech[j] else 0; j += 1
            seg = v[i:j]; m = np.abs(seg) > 1e-4
            if np.any(m): vl[i:j] = seg * np.clip(target / np.sqrt(np.mean(seg[m] ** 2)), 0.6, 1.8)
            i = j
        voice = np.zeros(N); add(voice, vl, vo_off, 1.0)
        voice *= 10 ** (-3 / 20) / np.max(np.abs(voice))
        win = int(0.05 * SR)
        venv = np.sqrt(np.convolve(voice**2, np.ones(win) / win, mode="same"))
        gate = (venv > 0.01).astype(float)
        duck = np.empty(N); acc = 0.0; aa, ar = 1 / (0.08 * SR), 1 / (0.4 * SR)
        for k in range(N):
            gk = gate[k]; acc += (aa if gk > acc else ar) * (gk - acc); duck[k] = acc
        mix = voice + music_n * (1 - 0.5 * duck) + sfx_n
        tracks["voix"] = voice
    else:
        mix = music_n * 10 ** (4 / 20) + sfx_n
    mix_nv = music_n + sfx_n
    tracks["mix"] = mix; tracks["mix-sans-voix"] = mix_nv
    for x in (mix, mix_nv): x *= min(1.0, 10 ** (-1 / 20) / np.max(np.abs(x)))
    for name, x in tracks.items():
        sf.write(os.path.join(out_dir, name + ".wav"), x.astype(np.float32), SR, subtype="PCM_24")


if __name__ == "__main__":
    VID = os.path.abspath(os.path.join(here, "..", ".."))
    EL = os.path.join(VID, "galzin-buches-tiktok", "audio", "elevenlabs")
    cfg = json.load(open(os.path.join(here, "audio_series3.json")))
    for name, c in cfg.items():
        build(c["D"], os.path.join(EL, c["voice"]) if c.get("voice") else None, os.path.join(VID, name, "audio"), c)
        print(name, "ok")
