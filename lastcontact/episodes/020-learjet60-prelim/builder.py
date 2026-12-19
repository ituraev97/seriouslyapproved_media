#!/usr/bin/env python3
"""EP020 builder. usage: builder.py plan|ffmpeg|browser|concat"""
import asyncio, json, os, subprocess, sys, time, math, functools, http.server, threading, glob, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
EP='/home/claude/av/mia'; WEB='/home/claude/av/mweb'; OUT=f'{EP}/segs'; os.makedirs(OUT,exist_ok=True)
FPS=30; sys.path.insert(0,EP)
X264=['-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS)]
JB=os.path.expanduser('~/.fonts/JBMono-Bold.ttf'); BC=os.path.expanduser('~/.fonts/BarlowC-ExtraBold.ttf')
def lab_png(text,path):
    f=ImageFont.truetype(JB,24); W=int(f.getlength(text))+44
    im=Image.new('RGBA',(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(im); x,y=56,990
    d.rectangle([x,y,x+W,y+46],fill=(7,11,16,215)); d.rectangle([x,y,x+5,y+46],fill=(60,255,143,255))
    d.text((x+22,y+9),text,font=f,fill=(238,242,244,255)); im.save(path)

def dur(f):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip() or 0)

R_=lambda f:f'{EP}/relay/{f}.mp4'
from pools import POOLS
PTR={}
SW={'n':0}
FBK={'cvr':'rad','site':'wx2','cbs':'brief1','c21':'wx2','rad':'wx','wx':'wx2','wx2':'wx','brief1':'brief2','brief2':'brief1','extra':'wx'}
def take(pool,L,skipok=True,depth=0):
    cuts=POOLS[pool]; st=PTR.setdefault(pool,{'i':0,'t':{}}); L=min(L,9.0)
    for _ in range(len(cuts)):
        f,t0,t1,lab=cuts[st['i']%len(cuts)]
        t=st['t'].get(f+str(t0),t0)
        if t+L<=t1:
            st['t'][f+str(t0)]=t+L+(0.6 if pool in('wx','wx2','c21','rad') else 2.0); st['i']+=1
            return ('clipf',R_(f),round(t,2),lab)
        st['i']+=1
    if depth<4 and pool in FBK: return take(FBK[pool],L,skipok,depth+1)
    if depth<6:
        st['t']={}; return take(pool,L,skipok,depth+1) if depth>=4 else None
    return None

def resolve(sp):
    if sp[0]=='fig':
        p=EP+'/'+sp[1]; assert os.path.exists(p),sp
        return ('fig',p)+tuple(sp[2:])
    return sp

def plan():
    import plan as P; from script import LINES
    tm=json.load(open(f'{EP}/timing.json')); segs=[]
    fb=0; USED=set()
    for k,d in enumerate(tm):
        start=0.0 if k==0 else d['start']; end=tm[k+1]['start'] if k+1<len(tm) else d['end']+1.5
        items=P.PLAN[d['id']]
        items=[(w,resolve(sp)) for w,sp in items]
        ni=[]
        for w,sp in items:
            if sp[0]=='fig':
                key=('fig',sp[1])
                if key in USED: sp=('clip','extra')
                else: USED.add(key)
            elif sp[0]=='card':
                key=('card',sp[1])
                if key in USED: sp=('clip','extra')
                else: USED.add(key)
            ni.append((w,sp))
        items=ni; tot=sum(w for w,_ in items); t=start
        for w,spec in items:
            L=(end-start)*w/tot; parts=[(t,t+L)]; t+=L
            for a,b in parts:
                kind=spec[0]
                if kind=='clip':
                    n=max(1,math.ceil((b-a)/7.0)); sub=(b-a)/n
                    for i in range(n):
                        s=take(spec[1],sub+0.2)
                        if s is None:
                            # fallback: a NTSB report figure
                            figs=[f'{EP}/ph/fig{n}.png' for n in (1,2,3,4)]; s=('fig',figs[fb%len(figs)] if figs else '',R_FB,None); fb+=1
                        segs.append({'start':a+i*sub,'end':a+(i+1)*sub,'vis':list(s),'id':d['id']})
                elif kind in('fig',):
                    n=max(1,math.ceil((b-a)/9.0)); sub=(b-a)/n
                    for i in range(n): segs.append({'start':a+i*sub,'end':a+(i+1)*sub,'vis':list(spec)+[i],'id':d['id']})
                elif kind=='card':
                    n=max(1,math.ceil((b-a)/9.0)); sub=(b-a)/n
                    for i in range(n): segs.append({'start':a+i*sub,'end':a+(i+1)*sub,'vis':list(spec)+[i,n],'id':d['id']})
                else:
                    segs.append({'start':a,'end':b,'vis':list(spec),'id':d['id']})
    # merge nothing; fix edges
    segs[0]['start']=0.0
    for i in range(len(segs)-1): segs[i]['end']=segs[i+1]['start']
    json.dump(segs,open(f'{EP}/segs.json','w'),indent=0)
    real=sum(s['end']-s['start'] for s in segs if s['vis'][0] in('clipf','fig'))
    tot=segs[-1]['end']
    cards=sum(s['end']-s['start'] for s in segs if s['vis'][0]=='card'); d3=sum(s['end']-s['start'] for s in segs if s['vis'][0]=='3d')
    clip=sum(s['end']-s['start'] for s in segs if s['vis'][0]=='clipf')
    print(f'total {tot:.1f}s real(clips+photos/figs) {real:.1f}s = {100*real/tot:.1f}% | clips {100*clip/tot:.1f}% | cards {100*cards/tot:.1f}% | 3d {100*d3/tot:.1f}% | segs {len(segs)}')
R_FB='NTSB ERA27MA026 · FIGURE'

import hashlib
def nframes(s): return round(s['end']*FPS)-round(s['start']*FPS)
def OUTF(i,s): return f"{OUT}/c_{hashlib.md5((json.dumps(s['vis'])+str(nframes(s))+(('pan3'+PRE.get(os.path.basename(s['vis'][1]),'')) if s['vis'][0]=='clipf' else ('c3' if s['vis'][0]=='card' else ''))).encode()).hexdigest()[:14]}.mp4"
PRE={'b1_00.mp4':'crop=iw*0.62:ih*0.8:iw*0.2:0,','b2_00.mp4':'crop=iw*0.62:ih*0.8:iw*0.2:0,','d987371.mp4':'','cbs12_a.mp4':''}
def build_clip(i,s):
    _,f,st,lab=s['vis'][:4]; n=nframes(s); out=OUTF(i,s)
    if os.path.exists(out): return
    lp=f'{OUT}/lab{i:03d}.png'; lab_png(lab,lp)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(st),'-i',f,'-i',lp,'-filter_complex',f'[0:v]fps={FPS},{PRE.get(os.path.basename(f),"")}scale=2016:1134:force_original_aspect_ratio=increase,crop=1920:1080:x=\'(in_w-out_w)*{"n/" if i%2 else "("+str(n)+"-n)/"}{n}\':y=\'(in_h-out_h)*(1-n/{n})\',setsar=1,format=yuv420p[v];[v][1:v]overlay=0:0','-frames:v',str(n),'-an']+X264+[out],check=True)
def build_fig(i,s):
    v=s['vis']; f,lab,crop=v[1],v[2],v[3]; part=v[4] if len(v)>4 else 0; n=nframes(s); out=OUTF(i,s)
    if os.path.exists(out): return
    src=Image.open(f).convert('RGB')
    if crop: W0,H0=src.size; src=src.crop((int(crop[0]*W0),int(crop[1]*H0),int(crop[2]*W0),int(crop[3]*H0)))
    W,H=3840,2160
    bg=src.copy(); r=max(W/bg.width,H/bg.height); bg=bg.resize((int(bg.width*r)+2,int(bg.height*r)+2)).crop((0,0,W,H))
    bg=bg.filter(ImageFilter.GaussianBlur(40)); bg=Image.blend(bg,Image.new('RGB',(W,H),(7,11,16)),0.6)
    r=min(3520/src.width,1880/src.height); fg=src.resize((int(src.width*r),int(src.height*r)),Image.LANCZOS)
    bg.paste(fg,((W-fg.width)//2,(H-fg.height)//2-40)); still=f'{OUT}/still{i:03d}.png'; bg.save(still)
    lp=f'{OUT}/lab{i:03d}.png'; lab_png(lab,lp)
    z=f"1+0.07*on/{n}" if part%2==0 else f"1.07-0.07*on/{n}"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',still,'-i',lp,'-filter_complex',f"[0:v]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps={FPS},format=yuv420p[v];[v][1:v]overlay=0:0",'-frames:v',str(n)]+X264+[out],check=True)

# ---------- cards
from cards import CARDS, PG
CARD_BG={k:PG[i%len(PG)] for i,k in enumerate(CARDS)}
def card_png(name,out,bgimg=None):
    W,H=1920,1080
    bg=Image.new('RGB',(W,H),(7,11,16))
    if bgimg and os.path.exists(bgimg):
        b=Image.open(bgimg).convert('RGB'); r=max(W/b.width,H/b.height); b=b.resize((int(b.width*r)+2,int(b.height*r)+2)).crop((0,0,W,H)).filter(ImageFilter.GaussianBlur(18))
        bg=Image.blend(b,bg,0.7)
    d=ImageDraw.Draw(bg,'RGBA')
    for x in range(0,W,120): d.line([(x,0),(x,H)],fill=(60,255,143,14))
    for y in range(0,H,120): d.line([(0,y),(W,y)],fill=(60,255,143,14))
    rows=CARDS[name]; hs=[r[1] for r in rows]; tot=sum(hs)+40*(len(rows)-1); y=(H-tot)//2
    for t,sz,col,_ in rows:
        f=ImageFont.truetype(BC if sz>=46 else JB,sz if sz>=46 else sz); 
        w=d.textlength(t,font=f)
        while w>W-160 and sz>20: sz-=2; f=ImageFont.truetype(BC if sz>=40 else JB,sz); w=d.textlength(t,font=f)
        d.text(((W-w)//2,y),t,font=f,fill=col); y+=sz+40
    d.rectangle([0,0,W,8],fill=(60,255,143,255)); bg.save(out)
def build_card(i,s):
    name=s['vis'][1]; part=s['vis'][2] if len(s['vis'])>2 else 0; n=nframes(s); out=OUTF(i,s)
    if os.path.exists(out): return
    png=f'{OUT}/card{i:03d}.png'; card_png(name,png,f'{EP}/ph/{CARD_BG.get(name,"fig2")}.png')
    z=f"1+0.04*on/{n}"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-i',png,'-vf',f"scale=3840:2160,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps={FPS},format=yuv420p",'-frames:v',str(n)]+X264+[out],check=True)

async def browser(segs):
    from playwright.async_api import async_playwright
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*a): pass
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',8769),functools.partial(Q,directory=WEB)); threading.Thread(target=srv.serve_forever,daemon=True).start()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1920,'height':1080}); pg.on('pageerror',lambda e:print('ERR',e,flush=True))
        await pg.goto('http://127.0.0.1:8769/d3.html'); await pg.wait_for_function('window.READY===true',timeout=180000); await pg.evaluate('document.fonts.ready')
        t0=time.time()
        for i,s in enumerate(segs):
            if s['vis'][0]!='3d': continue
            out=OUTF(i,s)
            if os.path.exists(out): continue
            n=nframes(s); tmp=out+'.tmp.mp4'
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-frames:v',str(n)]+X264+[tmp],stdin=subprocess.PIPE)
            for k in range(n):
                await pg.evaluate(f"renderAt('{s['vis'][1]}',{k/max(1,n-1)})"); ff.stdin.write(await pg.screenshot(type='jpeg',quality=92))
            ff.stdin.close(); ff.wait(); os.rename(tmp,out); print('3d seg',i,n,'f',round(time.time()-t0),'s',flush=True)
        await b.close()

def concat(segs):
    with open(f'{EP}/concat.txt','w') as f:
        for i,s in enumerate(segs): f.write(f"file '{OUTF(i,s)}'\n")
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',f'{EP}/concat.txt','-c','copy',f'{EP}/video_raw.mp4'],check=True)

if __name__=='__main__':
    w=sys.argv[1]
    if w=='plan': plan(); sys.exit()
    segs=json.load(open(f'{EP}/segs.json'))
    if w in('ffmpeg','all'):
        for i,s in enumerate(segs):
            k=s['vis'][0]
            if k=='clipf': build_clip(i,s)
            elif k=='fig': build_fig(i,s)
            elif k=='card': build_card(i,s)
        print('ffmpeg done',flush=True)
    if w in('browser','all'): asyncio.run(browser(segs))
    if w in('concat','all'): concat(segs); print('concat done')
