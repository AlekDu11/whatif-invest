#!/usr/bin/env python3
"""Original background music for our videos — synthesised here, so it is ours (no licence, no Content ID claims).

  python3 scripts/bgmusic.py                 # (re)builds the track library in social/music/*.m4a
  python3 scripts/bgmusic.py --add VIDEO.mp4 # adds a random track to a silent video (in place)
  python3 scripts/bgmusic.py --add VIDEO.mp4 --track calm-a  # a chosen track

Used by scripts/race_video.py and race_video_v3.py (--music auto by default).
Needs numpy + ffmpeg.
"""
import argparse, glob, os, random, subprocess, sys, tempfile, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, 'social', 'music')
SR = 44100
SECS = 40

# name: (bpm, root midi note, progression as scale degrees, mood)
TRACKS = {
    'calm-a':   (92,  57, [0, 5, 3, 4], 'soft'),     # A minor, lo-fi
    'calm-b':   (84,  60, [0, 4, 5, 3], 'soft'),     # C major, warm
    'drive-a':  (118, 55, [0, 3, 4, 4], 'drive'),    # G, upbeat
    'drive-b':  (124, 62, [0, 5, 3, 4], 'drive'),    # D, upbeat
    'tension':  (104, 52, [0, 0, 1, 4], 'tense'),    # E minor, suspense for races
    'bright':   (110, 64, [0, 4, 5, 3], 'drive'),    # E major, positive
}
MAJ = [0, 2, 4, 5, 7, 9, 11]
MIN = [0, 2, 3, 5, 7, 8, 10]


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(n, a=0.01, r=0.3):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(r, 1e-4))
    return e


def chord_notes(root, deg, minor):
    sc = MIN if minor else MAJ
    return [root + sc[(deg + j) % 7] + 12 * ((deg + j) // 7) for j in (0, 2, 4)]


def render(name, seed=0):
    bpm, root, prog, mood = TRACKS[name]
    minor = name in ('calm-a', 'tension')
    rng = np.random.default_rng(seed + sum(map(ord, name)))
    beat = 60 / bpm
    n = SR * SECS
    out = np.zeros(n)
    bar = beat * 4
    t_all = np.arange(n) / SR
    # pad: detuned soft saw-ish (sum of few harmonics), one chord per bar
    k = 0
    while k * bar < SECS:
        deg = prog[k % len(prog)]
        s0, s1 = int(k * bar * SR), min(n, int((k + 1) * bar * SR))
        tt = t_all[s0:s1] - k * bar
        seg = np.zeros(s1 - s0)
        for m in chord_notes(root - 12, deg, minor):
            f = hz(m)
            for h, amp in ((1, 1), (2, .35), (3, .15)):
                for det in (-0.12, 0.12):
                    seg += amp * np.sin(2 * np.pi * f * h * (1 + det / 100) * tt)
        fade = np.minimum(1, tt / 0.25) * np.minimum(1, (bar - tt) / 0.25)
        out[s0:s1] += seg * fade * (0.045 if mood != 'drive' else 0.035)
        # bass on beats 1 and 3
        for b in (0, 2):
            bs = s0 + int(b * beat * SR)
            ln = min(int(beat * 1.6 * SR), n - bs)
            if ln <= 0:
                continue
            tb = np.arange(ln) / SR
            f = hz(chord_notes(root - 24, deg, minor)[0])
            out[bs:bs + ln] += 0.16 * np.sin(2 * np.pi * f * tb) * env(ln, 0.005, 0.45)
        # arpeggio pluck (8ths), pattern varies per track
        notes = chord_notes(root, deg, minor) + [chord_notes(root, deg, minor)[0] + 12]
        pat = rng.permutation(8) % 4
        step = beat / 2
        for j in range(8):
            if mood == 'soft' and j % 2:
                continue
            ps = s0 + int(j * step * SR)
            ln = min(int(step * 2 * SR), n - ps)
            if ln <= 0:
                continue
            tp = np.arange(ln) / SR
            f = hz(notes[pat[j]])
            tone = np.sin(2 * np.pi * f * tp) + 0.3 * np.sin(2 * np.pi * 2 * f * tp)
            out[ps:ps + ln] += 0.06 * tone * env(ln, 0.003, 0.18 if mood != 'soft' else 0.35)
        k += 1
    # drums
    nb = int(SECS / beat)
    for b in range(nb):
        s = int(b * beat * SR)
        # kick
        if mood != 'soft' or b % 2 == 0:
            ln = min(int(0.25 * SR), n - s)
            tk = np.arange(ln) / SR
            f = 50 + 90 * np.exp(-tk * 30)
            ph = 2 * np.pi * np.cumsum(f) / SR
            out[s:s + ln] += 0.32 * np.sin(ph) * np.exp(-tk * 9)
        # hats on 8ths
        for off in (0, 0.5):
            hs = s + int(off * beat * SR)
            ln = min(int(0.05 * SR), n - hs)
            if ln <= 0 or (mood == 'soft' and off == 0):
                continue
            out[hs:hs + ln] += 0.035 * rng.standard_normal(ln) * np.exp(-np.arange(ln) / SR * 80)
        # snare/clap on 2 and 4
        if b % 2 == 1 and mood != 'soft':
            ln = min(int(0.18 * SR), n - s)
            out[s:s + ln] += 0.09 * rng.standard_normal(ln) * np.exp(-np.arange(ln) / SR * 22)
    # master: gentle high-cut on noise via simple smoothing, normalise, fades
    out = np.convolve(out, np.ones(3) / 3, mode='same')
    out /= max(1e-9, np.max(np.abs(out)))
    out *= 0.8
    fi, fo = int(0.8 * SR), int(2.5 * SR)
    out[:fi] *= np.linspace(0, 1, fi)
    out[-fo:] *= np.linspace(1, 0, fo)
    st = np.stack([out, np.roll(out, 220) * 0.96], axis=1)  # tiny stereo width
    return (st * 32767).astype(np.int16)


def build():
    os.makedirs(LIB, exist_ok=True)
    for name in TRACKS:
        pcm = render(name)
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tf:
            wav = tf.name
        with wave.open(wav, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
        dst = os.path.join(LIB, name + '.m4a')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-c:a', 'aac', '-b:a', '96k', dst], check=True)
        os.remove(wav)
        print(dst, os.path.getsize(dst) // 1024, 'KB')


def duration(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                       capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def add(video, track=None, volume=0.55):
    """Mux a background track into VIDEO (in place). The video stream is copied, not re-encoded."""
    tracks = sorted(glob.glob(os.path.join(LIB, '*.m4a')))
    if not tracks:
        build()
        tracks = sorted(glob.glob(os.path.join(LIB, '*.m4a')))
    if track:
        src = os.path.join(LIB, track + '.m4a')
    else:
        src = random.Random(os.path.basename(video)).choice(tracks)   # same video → same track
    d = duration(video)
    fo = max(0.0, d - 1.8)
    tmp = video + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-stream_loop', '-1', '-i', src,
                    '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy',
                    '-af', f'volume={volume},afade=t=in:d=0.5,afade=t=out:st={fo:.2f}:d=1.8',
                    '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, video)
    return os.path.basename(src)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--add')
    ap.add_argument('--track')
    a = ap.parse_args()
    if a.add:
        print('music:', add(a.add, a.track))
    else:
        build()
