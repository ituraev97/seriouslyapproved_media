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
SRC = 'video_raw.mp4'; VO, MUS, SFX = 'vo_full.wav', 'sd/stems/music.wav', 'sd/stems/sfx.wav'
VERT = False                       # True when SRC is portrait footage: fill the whole frame
TOP, WIN, BG = 380, 1180, '0x07090C'
MUSIC_UNDER, MUSIC_OPEN = 20.0, 14.0   # dB under the voice: while it speaks / in the gaps
SR = 48000


def font(s, fn=B):
    try: return ImageFont.truetype(fn, s)
    except OSError: return ImageFont.load_default()


def overlay(path, l1, l2, kick, foot):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = [(p, W) for p in l1.split('\n')] + [(p, G) for p in l2.split('\n')]
    if VERT:                       # full-frame picture: dark plate behind the text so it stays readable
        d.rectangle([0, 0, 1080, TOP], fill=(0, 0, 0, 150)); d.rectangle([0, 1600, 1080, 1920], fill=(0, 0, 0, 150))
    d.rectangle([0, 377, 1080, 380], fill=(60, 255, 143, 150)); d.rectangle([0, 1559, 1080, 1562], fill=(60, 255, 143, 150))
    d.text((60, 34), kick, font=font(28, M), fill=G)
    size = int(min(100, (TOP - 92) / len(lines) / 1.04)); y = 76
    while size > 40 and max(d.textlength(p, font=font(size)) for p, _ in lines) > 960: size -= 2
    for part, col in lines:
        d.text((60, y), part, font=font(size), fill=col, stroke_width=3, stroke_fill=(0, 0, 0, 255)); y += int(size * 1.04)
    d.text((60, 1600), "LAST", font=font(60), fill=W); d.text((185, 1600), "CONTACT", font=font(60), fill=G)
    d.text((60, 1680), foot, font=font(28, M), fill=(200, 210, 218, 255))
    d.text((60, 1730), "SOURCE: NTSB PRELIMINARY REPORT WPR26MA063", font=font(22, M), fill=(126, 138, 150, 255))
    d.text((60, 1775), "PICTURES: FILE FOOTAGE, NEWS REPORTS OR NTSB FIGURES, NOT THE ACCIDENT FLIGHT", font=font(21, M), fill=(255, 176, 32, 255))
    im.save(path)


def endcard(path):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([60, 1400, 1020, 1510], fill=(7, 11, 16, 230)); d.rectangle([60, 1400, 70, 1510], fill=G)
    d.text((100, 1420), "FULL STORY ON THE CHANNEL", font=font(64), fill=W); im.save(path)


def load(f, a, dur):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(dur), '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32); n = int(dur * SR)
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def remix(a, dur, out):
    """voice + music bed ducked to MUSIC_UNDER / MUSIC_OPEN dB under the voice level (+ sfx at -6 dB). False if no stems."""
    if not (os.path.exists(VO) and os.path.exists(MUS)): return False
    v, m = load(VO, a, dur), load(MUS, a, dur)
    s = load(SFX, a, dur) * 0.5 if os.path.exists(SFX) else 0 * v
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


def vcard(name, path):
    """vertical-native version of a master card (rows from cards.py): wrapped, centred, 1080x1180."""
    from cards import CARDS
    rows = CARDS[name]
    im = Image.new('RGB', (1080, WIN), (7, 9, 12)); d = ImageDraw.Draw(im)
    hexc = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    blocks = []
    for t, sz, col, dl in rows:
        fn = M if sz <= 30 else B
        size = max(24, int(sz * (0.85 if sz >= 80 else 1.05 if sz > 30 else 0.9))) if fn == B else 24
        f = font(size, fn)
        words = t.split(); lines = []; cur = ''
        for w in words:
            tt = (cur + ' ' + w).strip()
            if d.textlength(tt, font=f) > 940 and cur: lines.append(cur); cur = w
            else: cur = tt
        lines.append(cur)
        blocks.append((lines, f, hexc(col) if isinstance(col, str) else col, size))
    H = sum(len(l) * int(sz * 1.12) + 26 for l, f, c, sz in blocks)
    y = max(30, (WIN - H) // 2)
    for lines, f, col, sz in blocks:
        for ln in lines:
            w = d.textlength(ln, font=f); d.text(((1080 - w) / 2, y), ln, font=f, fill=col); y += int(sz * 1.12)
        y += 26
    im.save(path)


def make(name, a, b, l1, l2, kick, foot, trailer=False, contain=False):
    ov = f'pub/{name}_ov.png'; overlay(ov, l1, l2, kick, foot)
    dur = b - a; n = int(round(dur * 30))
    segs = json.load(open('segs.json'))
    cards = []; figs = []
    for sg in segs:
        s0, s1 = max(sg['start'], a) - a, min(sg['end'], b) - a
        if s1 - s0 < 0.2: continue
        if sg['vis'][0] == 'card': cards.append((s0, s1, sg['vis'][1]))
        elif sg['vis'][0] == 'fig': figs.append((s0, s1))
    nf = len(figs)
    sp = '' if nf == 0 else ''.join(f'[f{k}]' for k in range(nf))
    fc = (f"[0:v]fps=30,split={nf + 1}[m]{sp};[m]scale=2160:{2 * WIN}:force_original_aspect_ratio=increase,crop=2160:{2 * WIN},"
          f"zoompan=z='1+0.05*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x{WIN}:fps=30,setsar=1[p];"
          f"color=c={BG}:s=1080x1920:r=30:d={dur + 1:.2f}[bg];[bg][p]overlay=0:{TOP}:shortest=1[v0];"
          f"")
    cur = 'v0'
    for k, (s0, s1) in enumerate(figs):
        fc += f"[f{k}]scale=1080:608,setsar=1,pad=1080:{WIN}:0:{(WIN - 608) // 2}:color=0x07090C[fs{k}];[{cur}][fs{k}]overlay=0:{TOP}:enable='between(t,{s0:.2f},{s1:.2f})'[vf{k}];"; cur = f'vf{k}'
    ins = ['-ss', str(a), '-t', str(dur), '-i', SRC, '-i', ov]
    nxt = 2
    if trailer:
        ec = f'pub/{name}_end.png'; endcard(ec); ins += ['-i', ec]; nxt = 3
    for k, (s0, s1, nm) in enumerate(cards):
        cp = f'pub/{name}_card{k}.png'; vcard(nm, cp); cv = f'pub/{name}_card{k}.mp4'
        L = max(s1 - s0, 0.5); nn = max(1, int(round(L * 30)))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-framerate', '30', '-t', f'{L:.2f}', '-i', cp, '-vf',
            f"scale=2160:{2 * WIN},zoompan=z='1.0+0.22*on/{nn}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x{WIN}:fps=30,setsar=1,"
            f"eq=brightness='0.07*t/{L:.2f}':eval=frame,format=yuv420p", '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', cv], check=True)
        ins += ['-i', cv]
        fc += f"[{nxt}:v]setpts=PTS-STARTPTS+{s0:.2f}/TB[cz{k}];[{cur}][cz{k}]overlay=0:{TOP}:enable='between(t,{s0:.2f},{s1:.2f})'[vc{k}];"; cur = f'vc{k}'; nxt += 1
    fc += f"[{cur}][1:v]overlay=0:0[w]"
    if trailer:
        fc += f";[w][2:v]overlay=0:0:enable='gte(t,{dur - 2.6:.2f})',format=yuv420p[o]"
    else:
        fc += ";[w]format=yuv420p[o]"
    aud = f'pub/{name}_a.wav'
    if remix(a, dur, aud):
        ins += ['-i', aud]; amap = [str(nxt) + ":a"]; af = []
    else:
        print(f'WARNING {name}: no stems'); amap = ['0:a']; af = ['-af', 'afade=t=out:st=%f:d=0.5' % (dur - 0.5)]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', fc, '-map', '[o]', '-map', *amap, *af,
        '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', '-r', '30', '-movflags', '+faststart', f'pub/{name}.mp4'], check=True)
    print(name, round(dur, 1))


if __name__ == '__main__':
    T = {d['id']: d for d in json.load(open('timing.json'))}
    def R(a, b, tail=0.45): return T[a]['start'] - 0.15, T[b]['end'] + tail
    K = 'CESSNA 550 · STATESVILLE, NC · DEC 18 2025'
    KP = 'NTSB PRELIMINARY REPORT · WPR26MA063'
    FT = 'FULL BREAKDOWN ON THE CHANNEL'; GT = 'FOLLOW FOR THE NEXT FILE'
    J = [('lc025-s1', *R('o1', 'o2'), 'TWO RECORDINGS END', 'AT THE SAME MOMENT', K, FT, False),
         ('lc025-s2', *R('n2', 'q2'), 'WHAT THE NTSB', 'HAS NOT ANSWERED YET', KP, FT, True),
         ('lc025-s3', *R('s1', 's5'), 'THE FIRST POINT', 'OF IMPACT', KP, FT, False),
         ('lc025-s4', *R('q3', 'q4'), 'NO PROBABLE CAUSE YET', 'FINAL REPORT: 12-24 MONTHS', KP, FT, False),
         ('lc025-t1', *R('o1', 'o5'), '9 MINUTES', 'AFTER TAKEOFF', KP, GT, False),
         ('lc025-t2', *R('w2', 'i2'), 'WEATHER AND THE', 'INSTRUMENT REMARKS', KP, GT, False),
         ('lc025-t3', *R('n2', 'q4'), 'THE OPEN QUESTIONS', 'IN THE NTSB REPORT', KP, GT, False),
         ('lc025-t4', *R('r1', 'n1'), 'THE RECORDERS', 'PER THE NTSB', KP, GT, False),
         ('lc025-t5', *R('s1', 'e1'), 'THE ACCIDENT SITE', 'PER THE NTSB', KP, GT, False),
         ('lc025-t6', *R('c4', 'i1'), 'FROM THE CLIMB TO', 'THE AUDIO CHANGE', KP, GT, False)]
    only = sys.argv[1:]
    os.makedirs('pub', exist_ok=True)
    for nm, a, b, *r in J:
        if only and nm not in only: continue
        print(nm, round(b - a, 1))
        make(nm, a, b, *r)
