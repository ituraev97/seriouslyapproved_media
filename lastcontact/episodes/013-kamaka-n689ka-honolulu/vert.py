"""LAST CONTACT verticals (Shorts 20-40 s + TikToks 61-90 s) cut from the episode master.
Layout v2 (owner 2026-11-29 "fix the Shorts", qa_gate picture >= 55 %, mixcheck >= 12 dB; same as tools/cinema/vertical.py):
  y 0-380      kick + 2-line headline (auto-sized to fit the band)
  y 380-1560   PICTURE WINDOW 1080x1180: master centre-cropped to FILL it (cover) + slow 5 % push-in. No blurred copy.
  y 1560-1920  LAST CONTACT logo + footer (no extra caption line: the master already has its subtitles)
  portrait source (--vert or VERT=True): full 1080x1920 frame.
Audio: re-mixed from the stems (vo_full.wav + music.wav [+ sfx.wav]) so the music bed sits 20 dB under the voice while
it speaks and 14 dB under in the gaps; falls back to the master's own audio only when the stems are missing (then check mixcheck).
Usage: python3 vert.py [names...]   (edit SRC / K / J below per episode; check every output with
       python3 <repo>/tools/cinema/qa_gate.py pub/<name>.mp4 --type short)"""
import sys, os, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B = os.path.expanduser('~/.fonts/BarlowC-ExtraBold.ttf'); M = os.path.expanduser('~/.fonts/JBMono-Bold.ttf')
G = (60, 255, 143, 255); W = (238, 242, 244, 255); A = (255, 176, 32, 255)
SRC = 'master_v.mp4'; VO, MUS, SFX = 'vo_full.wav', 'music.wav', 'sfx.wav'
VERT = False                       # True when SRC is portrait footage: fill the whole frame
TOP, WIN, BG = 380, 1180, '0x07090C'
MUSIC_UNDER, MUSIC_OPEN = 27.0, 21.0   # dB under the voice: while it speaks / in the gaps
SR = 48000


def font(s, fn=B):
    try: return ImageFont.truetype(fn, s)
    except OSError: return ImageFont.load_default()


def overlay(path, l1, l2, kick, foot):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = [(p, W) for p in l1.split('\n')] + [(p, G) for p in l2.split('\n')]
    if VERT:                       # full-frame picture: dark plate behind the text so it stays readable
        d.rectangle([0, 0, 1080, TOP], fill=(0, 0, 0, 150)); d.rectangle([0, 1600, 1080, 1920], fill=(0, 0, 0, 150))
    d.text((60, 34), kick, font=font(28, M), fill=G)
    size = int(min(100, (TOP - 92) / len(lines) / 1.04)); y = 76
    for part, col in lines:
        d.text((60, y), part, font=font(size), fill=col, stroke_width=3, stroke_fill=(0, 0, 0, 255)); y += int(size * 1.04)
    d.text((60, 1600), "LAST", font=font(60), fill=W); d.text((185, 1600), "CONTACT", font=font(60), fill=G)
    d.text((60, 1680), foot, font=font(28, M), fill=(200, 210, 218, 255))
    d.text((60, 1730), "NTSB FINAL REPORT · ANC25FA010 · INDEPENDENT CHANNEL", font=font(22, M), fill=(126, 138, 150, 255))
    im.save(path)


def endcard(path):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([60, 1400, 1020, 1510], fill=(7, 11, 16, 230)); d.rectangle([60, 1400, 70, 1510], fill=G)
    d.text((100, 1420), "FULL STORY ON THE CHANNEL", font=font(64), fill=W); im.save(path)


def load(f, a, dur):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(dur), '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32); n = int(dur * SR)
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def remix(a, dur, out, vend=None):
    """voice + music bed ducked to MUSIC_UNDER / MUSIC_OPEN dB under the voice level (+ sfx at -6 dB). False if no stems."""
    if not (os.path.exists(VO) and os.path.exists(MUS)): return False
    v, m = load(VO, a, dur), load(MUS, a, dur)
    if vend is not None: v[int(vend * SR):] = 0.0
    s = load(SFX, a, dur) * 0.2 if os.path.exists(SFX) else 0 * v
    hop = SR // 20; nb = len(v) // hop
    e = np.sqrt(np.mean(v[:nb * hop].reshape(nb, hop) ** 2, axis=1) + 1e-12)
    speak = e > (np.max(e) * 0.05)
    held = np.convolve(speak.astype(float), np.ones(16), 'same') > 0          # hold the duck through 0.8 s pauses
    VL = 20 * np.log10(np.sqrt(np.mean(e[speak] ** 2)) + 1e-9) if speak.any() else -20
    me = np.sqrt(np.mean(m[:nb * hop].reshape(nb, hop) ** 2, axis=1) + 1e-12)
    ML = 20 * np.log10(np.sqrt(np.mean(me ** 2)) + 1e-9)
    tgt = np.where(held, VL - MUSIC_UNDER, VL - MUSIC_OPEN) - ML                # dB gain per 50 ms block
    tgt = np.convolve(tgt, np.ones(6) / 6, 'same')                              # 0.3 s ramps
    g = np.interp(np.arange(len(v)), np.arange(nb) * hop + hop / 2, 10 ** (tgt / 20))
    mix = v + m * g + s
    mix = np.stack([mix, mix], 1).astype(np.float32)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                    f'afade=t=out:st={dur - 0.5:.2f}:d=0.5,loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), out], input=mix.tobytes(), check=True)
    return True


def make(name, a, b, l1, l2, kick, foot, trailer=False):
    vend = None
    if 'short' in name: vend = b - a; b = b + 2.2
    ov = f'pub/{name}_ov.png'; overlay(ov, l1, l2, kick, foot)
    dur = b - a; n = int(round(dur * 30))
    if VERT:
        fc = "[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[v];"
    else:
        fc = (f"[0:v]fps=30,scale=2160:{2 * WIN}:force_original_aspect_ratio=increase,crop=2160:{2 * WIN},"
              f"zoompan=z='1+0.05*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x{WIN}:fps=30,setsar=1[p];"
              f"color=c={BG}:s=1080x1920:r=30:d={dur + 1:.2f}[bg];[bg][p]overlay=0:{TOP}:shortest=1[v];")
    fc += "[v][1:v]overlay=0:0[w]"
    ins = ['-ss', str(a), '-t', str(dur), '-i', SRC, '-i', ov]
    if trailer:
        ec = f'pub/{name}_end.png'; endcard(ec); ins += ['-i', ec]
        fc += f";[w][2:v]overlay=0:0:enable='gte(t,{dur - 2.6:.2f})',format=yuv420p[o]"
    else:
        fc += ";[w]format=yuv420p[o]"
    aud = f'pub/{name}_a.wav'
    if remix(a, dur, aud, vend):
        ins += ['-i', aud]; amap = [str(ins.count("-i") - 1) + ":a"]; af = []
    else:
        print(f'WARNING {name}: no {VO}/{MUS} stems - master audio used, check mixcheck'); amap = ['0:a']
        af = ['-af', 'afade=t=out:st=%f:d=0.5' % (dur - 0.5)]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', fc, '-map', '[o]', '-map', *amap, *af,
        '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', '-r', '30', '-movflags', '+faststart', f'pub/{name}.mp4'], check=True)
    print(name, round(dur, 1))


if __name__ == '__main__':
    T = {d['id']: d for d in json.load(open('timing.json'))}
    def R(a, b, tail=0.45): return T[a]['start'] - 0.15, T[b]['end'] + tail
    K = 'KAMAKA AIR · CESSNA 208B · HONOLULU · 2024'
    FT = 'FULL STORY ON THE CHANNEL'; DOC = 'NTSB DOCKET PHOTOS · NEWS: KITV, HAWAII NEWS NOW'
    PH = 'NTSB DOCKET PHOTOS & VIDEO STUDY'; TD = 'ADS-B RECONSTRUCTION · INTERPOLATED · ILLUSTRATIVE MODEL'
    J = [('lc013-short1', *R('o1', 'o4'), 'A LEFT TURN.', '350 FEET.', K, 'NEWS REPORT · KITV · HAWAII NEWS NOW', False),
         ('lc013-short2', *R('m5', 'm7'), 'CABLE WEAR', 'AND A BENT ROD', K, 'NTSB MATERIALS LAB REPORT 25-040 · DOCKET PHOTOS', True),
         ('lc013-short3', *R('k5', 'k6'), 'OCTOBER 4TH:', 'THE FLAP MOTOR', K, PH, False),
         ('lc013-short4', *R('m1', 'm3'), 'THE BROKEN ROD', 'IN THE LEFT WING', K, PH, True),
         ('lc013-tt1', *R('o1', 'o6'), 'HONOLULU CARAVAN:', 'WHAT THE NTSB SAYS', K, 'NEWS REPORT · KITV · HAWAII NEWS NOW', False),
         ('lc013-tt2', *R('t3', 't8'), 'THE FLIGHT PATH', 'FROM ADS-B DATA', K, TD, False),
         ('lc013-tt3', *R('v1', 's2'), 'TWO FLAPS,', 'TWO ANGLES', K, PH, False),
         ('lc013-tt4', *R('m1', 'm7'), 'WHAT THE LAB', 'FOUND IN THE WING', K, PH, False),
         ('lc013-tt5', *R('k5', 'k10'), 'THE FLAP MOTOR', 'SWAP AT 3:50 AM', K, DOC, False),
         ('lc013-tt6', *R('c1', 'c4'), 'THE NTSB', 'PROBABLE CAUSE', K, PH, False)]
    only = sys.argv[1:]
    os.makedirs('pub', exist_ok=True)
    for nm, a, b, *r in J:
        if only and nm not in only: continue
        make(nm, a, b, *r)
