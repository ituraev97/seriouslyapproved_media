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
SRC = 'final.mp4'; VO, MUS, SFX = 'vo_full.wav', 'sd/stems/music.wav', 'sd/stems/sfx.wav'
VERT = False                       # True when SRC is portrait footage: fill the whole frame
TOP, WIN, BG = 380, 1180, '0x07090C'
MUSIC_UNDER, MUSIC_OPEN = 20.0, 14.0   # dB under the voice: while it speaks / in the gaps
SR = 48000


def font(s, fn=B):
    try: return ImageFont.truetype(fn, s)
    except OSError: return ImageFont.load_default()


def overlay(path, l1, l2, kick, foot, acc=G):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lines = [(p, W) for p in l1.split('\n')] + [(p, acc) for p in l2.split('\n')]
    if VERT:                       # full-frame picture: dark plate behind the text so it stays readable
        d.rectangle([0, 0, 1080, TOP], fill=(0, 0, 0, 150)); d.rectangle([0, 1600, 1080, 1920], fill=(0, 0, 0, 150))
    d.text((60, 34), kick, font=font(26, M), fill=acc)
    size = int(min(100, (TOP - 92) / len(lines) / 1.04)); y = 76
    for part, col in lines:
        d.text((60, y), part, font=font(size), fill=col, stroke_width=3, stroke_fill=(0, 0, 0, 255)); y += int(size * 1.04)
    d.text((60, 1766), "LAST", font=font(44), fill=W); d.text((160, 1766), "CONTACT", font=font(44), fill=acc)
    d.text((60, 1826), foot, font=font(24, M), fill=(200, 210, 218, 255))
    d.text((60, 1864), "NTSB FINAL REPORT WPR25FA088 · INDEPENDENT CHANNEL", font=font(20, M), fill=(126, 138, 150, 255))
    im.save(path)



PLATE3D = [('RECONSTRUCTION FROM NTSB DATA · MOTION BETWEEN DATA POINTS INTERPOLATED', G),
           ('ILLUSTRATIVE 3D MODEL · NOT THE ACCIDENT AIRPLANE', A),
           ('LEARJET 55 MODEL (THE ACCIDENT AIRPLANE WAS A LEARJET 35A) · APPROACH FROM ADS-B DATA · ROLLOUT PATH APPROXIMATE', (200, 210, 218, 255))]
FITBG = (10, 15, 20)


def wrap(d, t, f, wmax=960):
    out = []
    for para in t.split('\n'):
        cur = ''
        for w in para.split(' '):
            if d.textlength((cur + ' ' + w).strip(), font=f) <= wmax: cur = (cur + ' ' + w).strip()
            else: out.append(cur); cur = w
        out.append(cur)
    return out


def label_png(path, items):
    """items = [(text, colour)] drawn wrapped, full 960 px width, in the band y 1566-1750."""
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for sz in (28, 26, 24, 22, 20, 18, 16):
        f = font(sz, M); lines = [(l, c) for t, c in items for l in wrap(d, t, f)]
        if len(lines) * sz * 1.22 <= 184: break
    y = 1570
    for l, c in lines: d.text((60, y), l, font=f, fill=c); y += int(sz * 1.22)
    im.save(path)


from html.parser import HTMLParser
class _CP(HTMLParser):
    def __init__(s): super().__init__(); s.stack = []; s.cards = {}; s.cur = None; s.depth = 0; s.skip = 0
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == 'div' and a.get('id', '').startswith('c_') and s.cur is None: s.cur = a['id'][2:]; s.cards[s.cur] = []; s.depth = 0
        if s.cur is not None:
            if t == 'div': s.depth += 1
            if t in ('svg', 'style', 'script'): s.skip += 1
            if t == 'div' and ('class' in a) and a['class'].split()[0] in ('cvr', 'row', 'k', 'h', 'src', 'big') or t == 'br': s.cards[s.cur].append('\n')
    def handle_endtag(s, t):
        if s.cur is not None:
            if t in ('svg', 'style', 'script'): s.skip -= 1
            if t == 'div':
                s.depth -= 1
                if s.depth <= 0: s.cur = None
    def handle_data(s, d):
        if s.cur is not None and not s.skip and d.strip(): s.cards[s.cur].append(d.strip() + ' ')


def card_texts():
    p = _CP(); p.feed(open('../mweb/index.html').read())
    return {k: [l.strip() for l in ''.join(v).split('\n') if l.strip()] for k, v in p.cards.items()}


def fits_band(txt):
    im = Image.new('RGBA', (10, 10)); d = ImageDraw.Draw(im); f = font(16, M)
    return len([l for t in txt for l in wrap(d, t, f)]) * 16 * 1.22 <= 184


CARDS = None; CARDMODE = 'fit'

def seg_label(v):
    if v[0] == 'photo': return [(v[2], (200, 210, 218, 255))]
    if v[0] == 'clip': return [(v[3], A)]
    if v[0] == '3d': return PLATE3D
    if v[0] == 'card' and CARDMODE == 'band':
        global CARDS
        if CARDS is None: CARDS = card_texts()
        t = CARDS.get(v[1])
        if t and fits_band(t): return [(l.replace('≈', '~').replace('→', '->').replace('\xa0', ' '), (200, 210, 218, 255)) for l in t]
    return None                      # card -> fit-to-width


def plan_segs(rng, hold):
    """per output time: list of (t0, t1, kind, label-items)"""
    segs = json.load(open('segs.json')); res = []; acc = 0.0
    for k, (a, b) in enumerate(rng):
        last = k == len(rng) - 1
        for sg in segs:
            if sg['end'] <= a or sg['start'] >= b: continue
            t0 = max(sg['start'], a) - a + acc; t1 = min(sg['end'], b) - a + acc
            if last and sg['end'] >= b - 0.01: t1 += hold
            if t0 > acc + 0.0 and False: pass
            lab = seg_label(sg['vis']); res.append((t0, t1, 'fit' if lab is None else 'lab', lab))
        acc += b - a
    return res


def endcard(path):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([60, 1400, 1020, 1510], fill=(7, 11, 16, 230)); d.rectangle([60, 1400, 70, 1510], fill=G)
    d.text((100, 1420), "Full story on the channel.", font=font(60), fill=W); im.save(path)


def load(f, a, dur):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(dur), '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32); n = int(dur * SR)
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def loadr(f, rng, hold=0.0, voice=False):
    """concat of the ranges (25 ms edge fades); hold = extra seconds after the last range (silence for voice, bed for music/sfx)."""
    parts = []
    for k, (a, b) in enumerate(rng):
        x = load(f, a, (b - a) + (0 if (voice or k < len(rng) - 1) else hold))
        if voice and k == len(rng) - 1 and hold: x[int((b - a) * SR):] = 0
        f_ = int(0.025 * SR); x = x.copy(); x[:f_] *= np.linspace(0, 1, f_); parts.append(x)
        if k < len(rng) - 1: x[-f_:] *= np.linspace(1, 0, f_)
    v = np.concatenate(parts)
    if voice and hold: v = np.pad(v, (0, int(hold * SR)))
    return v


def remix(rng, dur, out, hold=0.0):
    if not (os.path.exists(VO) and os.path.exists(MUS)): return False
    v, m = loadr(VO, rng, hold, True), loadr(MUS, rng, hold)
    n = min(len(v), len(m)); v, m = v[:n], m[:n]
    s = loadr(SFX, rng, hold)[:n] * 0.5 if os.path.exists(SFX) else 0 * v
    hop = SR // 20; nb = len(v) // hop
    e = np.sqrt(np.mean(v[:nb * hop].reshape(nb, hop) ** 2, axis=1) + 1e-12)
    speak = e > (np.max(e) * 0.05)
    held = np.convolve(speak.astype(float), np.ones(16), 'same') > 0
    VL = 20 * np.log10(np.sqrt(np.mean(e[speak] ** 2)) + 1e-9) if speak.any() else -20
    me = np.sqrt(np.mean(m[:nb * hop].reshape(nb, hop) ** 2, axis=1) + 1e-12)
    ML = 20 * np.log10(np.sqrt(np.mean(me ** 2)) + 1e-9)
    tgt = np.where(held, VL - MUSIC_UNDER, VL - MUSIC_OPEN) - ML
    tgt = np.convolve(tgt, np.ones(6) / 6, 'same')
    g = np.interp(np.arange(len(v)), np.arange(nb) * hop + hop / 2, 10 ** (tgt / 20))
    mix = v + m * g + s
    mix = np.stack([mix, mix], 1).astype(np.float32)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af',
                    f'afade=t=out:st={len(v)/SR - 0.5:.2f}:d=0.5,loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), out], input=mix.tobytes(), check=True)
    return True


def make(name, rng, l1, l2, kick, foot, trailer=False, acc=G, mode='in', hold=2.0, cardmode='fit'):
    global CARDMODE; CARDMODE = cardmode
    ov = f'pub/{name}_ov.png'; overlay(ov, l1, l2, kick, foot, acc)
    dur = sum(b - a for a, b in rng); H = hold if trailer else 0.0; tot = dur + H; n = int(round(tot * 30))
    zexp = f"1+0.05*on/{n}" if mode == 'in' else f"1.05-0.05*on/{n}"
    pre = ''
    if len(rng) == 1: ins = ['-ss', str(rng[0][0]), '-t', str(dur), '-i', SRC]
    else:
        for k, (a, b) in enumerate(rng):
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(a), '-t', str(b - a), '-i', SRC, '-an', '-vf', 'fps=30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', f'pub/{name}_p{k}.mp4'], check=True)
        open(f'pub/{name}_cc.txt', 'w').write(''.join(f"file '{name}_p{k}.mp4'\n" for k in range(len(rng))))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'pub/{name}_cc.txt', '-c', 'copy', f'pub/{name}_src.mp4'], check=True)
        ins = ['-i', f'pub/{name}_src.mp4']
    tp = f"tpad=stop_mode=clone:stop_duration={H},"
    if H == 0: tp = ''
    P = plan_segs(rng, H); ins += ['-i', ov]
    fits = [(t0, t1) for t0, t1, k, _ in P if k == 'fit']
    fc = (f"[0:v]fps=30,{tp}split=2[sa][sb];"
          f"[sa]scale=2160:{2 * WIN}:force_original_aspect_ratio=increase,crop=2160:{2 * WIN},"
          f"zoompan=z='{zexp}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x{WIN}:fps=30,setsar=1[p];"
          f"color=c={BG}:s=1080x1920:r=30:d={tot + 1:.2f}[bg];[bg][p]overlay=0:{TOP}:shortest=1[v0];")
    cur = 'v0'
    if fits:
        en = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in fits)
        fc += (f"[sb]scale=1080:608,pad=1080:{WIN}:0:{(WIN - 608) // 2}:color=0x{FITBG[0]:02x}{FITBG[1]:02x}{FITBG[2]:02x}[fp];"
               f"[{cur}][fp]overlay=0:{TOP}:enable='{en}'[v1];")
        cur = 'v1'
    else: fc += "[sb]nullsink;"
    # label overlays
    labs = {}
    for t0, t1, k, lab in P:
        if k != 'lab': continue
        key = json.dumps(lab, default=str); labs.setdefault(key, [lab, []])[1].append((t0, t1))
    nin = len(ins) // 2 + 0
    idx = 2 + (1 if trailer else 0)
    if trailer:
        ec = f'pub/{name}_end.png'; endcard(ec)
    for q, (key, (lab, ivs)) in enumerate(labs.items()):
        lp = f'pub/{name}_lab{q}.png'; label_png(lp, lab); ins += ['-i', lp]
    # input order: 0 src, 1 overlay, [2 endcard], labels...
    if trailer: ins_end = ['-i', ec]
    fc2 = ''
    k_in = 2 + (1 if trailer else 0)
    fc += f"[{cur}][1:v]overlay=0:0[w0];"; cur = 'w0'
    for q, (key, (lab, ivs)) in enumerate(labs.items()):
        en = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in ivs)
        fc += f"[{cur}][{k_in + q}:v]overlay=0:0:enable='{en}'[l{q}];"; cur = f'l{q}'
    if trailer:
        fc += f"[{cur}][2:v]overlay=0:0:enable='gte(t,{dur:.2f})',format=yuv420p[o]"
    else:
        fc += f"[{cur}]format=yuv420p[o]"
    if trailer:   # endcard must be input 2: reorder
        ins = ins[:ins.index(ov) + 1] + ins_end + ins[ins.index(ov) + 1:]
    aud = f'pub/{name}_a.wav'
    assert remix(rng, dur, aud, H)
    ins += ['-i', aud]; amap = [str(ins.count("-i") - 1) + ":a"]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', fc, '-map', '[o]', '-map', *amap,
        '-t', f'{tot:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-c:a', 'aac', '-b:a', '160k', '-r', '30', '-movflags', '+faststart', f'pub/{name}.mp4'], check=True)
    print(name, round(tot, 1))


if __name__ == '__main__':
    T = {d['id']: d for d in json.load(open('timing.json'))}
    def R(a, b, lead=0.15, tail=0.1): return [(T[a]['start'] - lead, T[b]['end'] + tail)]
    KF = 'NTSB WPR25FA088 · LEARJET 35A · SCOTTSDALE'
    FT = 'FULL BREAKDOWN ON THE CHANNEL'; GT = 'FOLLOW FOR THE NEXT FILE'
    C = (110, 205, 255, 255)
    t6 = [(T['d1']['start'] - 0.08, T['e1']['end'] + 0.1), (T['e4']['start'] - 0.08, T['e4']['end'] + 0.1)]
    J = [('s1', [(6.9, T['o3']['end'] + 0.1)], 'TOUCHDOWN TO IMPACT:', '20 SECONDS', 'BY OUR ARITHMETIC · NTSB WPR25FA088', FT, False, G, 'in'),
         ('s2', R('c1', 'c4', 0.1, 0.1), '11 SECONDS OF VIDEO', 'ON SHORT FINAL', 'NTSB FIG. 2 · GOLF-COURSE VIDEO', FT, False, A, 'out'),
         ('s3', R('f5', 'g1'), 'THE PIN WAS NOT', 'IN THE CASTING', 'NTSB WPR25FA088 · AFT TRUNNION PIN', FT, False, C, 'in'),
         ('s4', [(890.8, T['o8']['end'] - 0.05)], 'PIN NOT IN PLACE.', 'A 2-HOUR CHECK.', KF, FT, True, G, 'out'),
         ('t1', R('b1', 'b6'), 'NEARLY 5 MINUTES', 'BEFORE LANDING', 'NTSB WPR25FA088 · CVR TEXT AS PRINTED', GT, False, G, 'in'),
         ('t2', R('h1', 'h5'), 'THE HARD-LANDING', 'INSPECTION', 'NTSB WPR25FA088 · JUNE 2024 · MCALESTER, OK', GT, False, A, 'out'),
         ('t3', R('k1', 'k5'), 'THREE EARLIER', 'GEAR EVENTS', 'NTSB: 1995 · 2001 · 2008 · SAME PIN', GT, False, C, 'in'),
         ('t4', R('l1', 'm1'), 'THE NTSB\'S', 'PROBABLE CAUSE', 'NTSB WPR25FA088 · PROBABLE CAUSE + FINDINGS', GT, False, G, 'out'),
         ('t5', R('m4', 'm6', 0.1, 0.1), 'ABOUT 12% HAD', 'DONE THE CHECK', 'ACCORDING TO BOMBARDIER · NTSB AIR-25-07', GT, False, A, 'in'),
         ('t6', t6, 'TOUCHDOWN, THEN', 'THE RESPONSE', KF, GT, False, C, 'in')]
    only = sys.argv[1:]
    os.makedirs('pub', exist_ok=True)
    for nm, rng, *r in J:
        if only and nm not in only: continue
        make(nm, rng, *r, cardmode='band')
