"""Generate an original, calm, royalty-free background track (no samples, no vocals).

The music is synthesised from sine-wave tones in pure numpy:
  * soft pad chords, a gentle electric-piano arpeggio, a warm bass, and a sparse bell melody
  * progression I-vi-IV-V / IV-V-iii-vi in C major at 84 BPM
  * 3 s fade-in, 6 s fade-out, light stereo echo

Usage:
    python tools/make_music.py                 # length = total video length from renders/timing/*.json
    python tools/make_music.py --seconds 380   # explicit length
Output: assets/music/background_music.wav (16-bit stereo, 44.1 kHz, peak -3 dBFS).
The file is kept separate from the video so its volume can be set under the narration.
"""
import glob
import json
import os
import sys
import wave

import numpy as np

SR = 44100
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # _Code folder
REPO = os.path.dirname(ROOT)  # repository root
rng = np.random.default_rng(2024)


def midi(n):
    return 440.0 * 2 ** ((n - 69) / 12)


def tone(freq, dur, amp, attack=0.01, decay=1.5, harmonics=((1, 1.0), (2, 0.25), (3, 0.08)), release=0.08):
    n = int(dur * SR)
    t = np.arange(n) / SR
    w = sum(a * np.sin(2 * np.pi * freq * h * t + rng.uniform(0, 6.28)) for h, a in harmonics)
    env = np.minimum(1, t / attack) * np.exp(-t / decay)
    r = int(release * SR)
    if r and n > r:
        env[-r:] *= np.linspace(1, 0, r)
    return amp * w * env


def pad(freqs, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros((n, 2))
    for f in freqs:
        for ch, det in ((0, -0.15), (1, 0.15)):
            out[:, ch] += np.sin(2 * np.pi * (f + det) * t) + 0.15 * np.sin(2 * np.pi * 2 * (f + det) * t)
    env = np.minimum(1, t / 0.9) * np.minimum(1, (dur - t) / 0.9)
    return amp * out * env[:, None] / len(freqs)


def add(buf, sig, start, pan=0.0):
    i = int(start * SR)
    if i >= len(buf):
        return
    sig = sig[: len(buf) - i]
    if sig.ndim == 1:
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        buf[i:i + len(sig), 0] += sig * l
        buf[i:i + len(sig), 1] += sig * r
    else:
        buf[i:i + len(sig)] += sig


def echo(buf, taps=((0.231, 0.22), (0.347, 0.16), (0.521, 0.1), (0.733, 0.06))):
    out = buf.copy()
    for d, g in taps:
        k = int(d * SR)
        out[k:, 0] += g * buf[:-k, 1]   # ping-pong for width
        out[k:, 1] += g * buf[:-k, 0]
    return out


def main():
    if "--seconds" in sys.argv:
        total = float(sys.argv[sys.argv.index("--seconds") + 1])
    else:
        files = glob.glob(os.path.join(REPO, "renders", "timing", "*.json"))
        total = sum(json.load(open(f))["duration"] for f in files) or 380.0
    total += 1.0
    bpm = 84
    beat = 60 / bpm
    bar = 4 * beat
    buf = np.zeros((int(total * SR) + SR, 2))

    # chords as MIDI notes (root position triads) and bass roots
    C, Am, F, G, Em = [60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62], [52, 55, 59]
    prog_a = [C, Am, F, G]
    prog_b = [F, G, Em, Am]
    melody_notes = [72, 74, 76, 79, 81]  # C major pentatonic, upper register

    t = 0.0
    bar_i = 0
    while t < total:
        section = (bar_i // 8) % 2
        chord = (prog_a if section == 0 else prog_b)[(bar_i // 2) % 4]
        # pad (whole bar)
        add(buf, pad([midi(n) for n in chord], bar + 0.8, 0.10), t)
        # bass on beats 1 and 3
        root = chord[0] - 24
        for b in (0, 2):
            add(buf, tone(midi(root), beat * 1.9, 0.20, attack=0.02, decay=0.9,
                          harmonics=((1, 1.0), (2, 0.18))), t + b * beat)
        # arpeggio (8th notes) - starts after a 4-bar intro
        if bar_i >= 4:
            pattern = [0, 1, 2, 1, 0 + 3, 2, 1, 2]
            notes = chord + [chord[0] + 12]
            for k, p in enumerate(pattern):
                n = notes[p % 4] + 12
                vel = 0.075 * (1.0 if k % 2 == 0 else 0.75) * rng.uniform(0.85, 1.05)
                add(buf, tone(midi(n), beat * 0.9, vel, attack=0.005, decay=0.45), t + k * beat / 2,
                    pan=-0.35 if k % 2 == 0 else 0.35)
        # sparse bell melody every other phrase
        if bar_i >= 8 and (bar_i // 4) % 2 == 1 and bar_i % 2 == 0:
            for k in range(3):
                n = melody_notes[rng.integers(0, len(melody_notes))]
                add(buf, tone(midi(n), 1.6, 0.05, attack=0.003, decay=0.7,
                              harmonics=((1, 1.0), (2.76, 0.2), (5.4, 0.06))), t + k * beat * 1.5, pan=0.15)
        t += bar
        bar_i += 1

    buf = echo(buf)[: int(total * SR)]
    n = len(buf)
    fade_in, fade_out = int(3 * SR), int(6 * SR)
    env = np.ones(n)
    env[:fade_in] = np.linspace(0, 1, fade_in)
    env[-fade_out:] = np.linspace(1, 0, fade_out)
    buf *= env[:, None]
    buf *= 10 ** (-3 / 20) / np.max(np.abs(buf))   # peak -3 dBFS
    out = os.path.join(REPO, "assets", "music", "background_music.wav")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with wave.open(out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((buf * 32767).astype("<i2").tobytes())
    print(f"wrote {out}  ({n / SR:.1f} s)")


if __name__ == "__main__":
    main()
