#!/usr/bin/env python3
"""EP018 builder. usage: builder.py plan|ffmpeg|browser|concat"""
import asyncio, json, os, subprocess, sys, time, math, functools, http.server, threading, glob, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
EP='/home/claude/av/mia'; WEB='/home/claude/av/mweb'; OUT=f'{EP}/segs'; os.makedirs(OUT,exist_ok=True)
FPS=30; sys.path.insert(0,EP)
X264=['-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS)]
JB=os.path.expanduser('~/.fonts/JBMono-Bold.ttf'); BC=os.path.expanduser('~/.fonts/BarlowC-ExtraBold.ttf')
LABELS={'nbroll':'NTSB B-ROLL · ALASKA 1282 · JAN 2024','nbroll2':'NTSB B-ROLL · DOOR PLUG MEDIA AVAILABILITY · AUG 2024','njan6':'NTSB MEDIA BRIEFING · JAN 6 2024','njan7':'NTSB MEDIA BRIEFING · JAN 7 2024','njan8':'NTSB MEDIA BRIEFING · JAN 8 2024','koin':'NTSB BRIEFING · LIVE FEED CARRIED BY KOIN 6','cbsla':'NTSB BRIEFING · LIVE FEED CARRIED BY CBS LA','ktla':'NEWS REPORT · KTLA 5','nbc':'NEWS REPORT · NBC NEWS','hear2':'NTSB INVESTIGATIVE HEARING · AUG 2024','nhear1':'NTSB INVESTIGATIVE HEARING · AUG 2024','board':'NTSB BOARD MEETING · JUN 24 2025','pbs':'NTSB BOARD MEETING · LIVE FEED CARRIED BY PBS NEWSHOUR','cbs_blame':'NEWS REPORT · CBS NEWS · JUN 24 2025'}
POOLS={'air':['nbroll','nbroll2','ktla','nbc'],'brief':['njan6','njan7','njan8','koin','cbsla'],'hear':['hear2','nhear1'],'board':['board','pbs','cbs_blame']}

def lab_png(text,path):
    f=ImageFont.truetype(JB,24); W=int(f.getlength(text))+44
    im=Image.new('RGBA',(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(im); x,y=56,990
    d.rectangle([x,y,x+W,y+46],fill=(7,11,16,215)); d.rectangle([x,y,x+5,y+46],fill=(60,255,143,255))
    d.text((x+22,y+9),text,font=f,fill=(238,242,244,255)); im.save(path)

def dur(f):
    return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout.strip() or 0)

# ---------- clip pools (relay): (file, t0, t1, label)
R_=lambda f:f'{EP}/relay/{f}.mp4'
BR='NTSB B-ROLL · ALASKA 1282 · JAN 7 2024'; BR2='NTSB B-ROLL · DOOR PLUG MEDIA AVAILABILITY · 2024'
SL='NTSB BOARD MEETING SLIDE · JUN 24 2025'; BM='NTSB BOARD MEETING · JUN 24 2025'; HR='NTSB INVESTIGATIVE HEARING · AUG 2024'
PB='NTSB BOARD MEETING · LIVE FEED CARRIED BY PBS NEWSHOUR'
POOLS={
 'air':[('nbroll_1',9,88,BR),('nbroll_2',2,88,BR),('nbroll2_1',9,88,BR2),('nbroll2_2',2,55,BR2),('nbroll_3',2,24,BR)],
 'doc':[('board_3',2,88,SL),('board_4',2,78,SL),('nhear1_2',2,78,'NTSB HEARING EXHIBIT · AUG 2024'),('board_5',48,78,SL),('board_1',20,45,SL)],
 'brief':[('njan8_1',3,88,'NTSB MEDIA BRIEFING · JAN 8 2024'),('njan7_1',3,88,'NTSB MEDIA BRIEFING · JAN 7 2024'),('koin_1',2,60,'NTSB BRIEFING · LIVE FEED CARRIED BY KOIN 6'),('cbsla_2',2,60,'NTSB BRIEFING · LIVE FEED CARRIED BY CBS LA')],
 'hear':[('nhear1_3',2,78,HR),('hear2_3',2,78,HR),('hear2_2',2,78,HR),('nhear1_1',2,78,HR),('pbs_3',2,78,PB)],
 'board':[('board_2',2,88,BM),('board_6',2,78,BM),('board_8',2,78,BM),('pbs_1',2,78,PB),('pbs_5',2,78,PB),('board_7',2,78,BM),('board_9',2,78,BM),('pbs_4',2,78,PB)],
}
POOLS['extra']=[('nbc_1',54,78,'NTSB B-ROLL · CARRIED BY NBC NEWS'),('cbs_blame_1',14,38,'NEWS REPORT · CBS NEWS'),('pbs_2',2,78,PB),('pbs_6',2,78,PB),('cbs_blame_1',42,72,'NEWS REPORT · CBS NEWS'),('board_9',62,80,BM),('pbs_2',30,78,PB)]
PTR={}
SW={'n':0}
def take(pool,L,skipok=True):
    if pool in('board','hear'):
        SW['n']+=1
        if SW['n']%5 in(0,1,2): pool='air'
    cuts=POOLS[pool]; st=PTR.setdefault(pool,{'i':0,'t':{}}); L=min(L,9.0)
    for _ in range(len(cuts)):
        f,t0,t1,lab=cuts[st['i']%len(cuts)]
        t=st['t'].get(f,t0)
        if t+L<=t1:
            st['t'][f]=t+L+(0.6 if pool=='air' else 2.0); st['i']+=1
            return ('clipf',R_(f),round(t,2),lab)
        st['i']+=1
    return None

def plan():
    import plan as P; from script import LINES
    tm=json.load(open(f'{EP}/timing.json')); segs=[]
    fb=0; USED=set()
    for k,d in enumerate(tm):
        start=0.0 if k==0 else d['start']; end=tm[k+1]['start'] if k+1<len(tm) else d['end']+1.5
        items=P.PLAN[d['id']]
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
                    n=max(1,math.ceil((b-a)/(6.5 if spec[1] in('brief','hear','board') else 8.0))); sub=(b-a)/n
                    for i in range(n):
                        s=take(spec[1],sub+0.2)
                        if s is None:
                            # fallback: a NTSB report figure
                            figs=sorted(glob.glob(f'{EP}/ph/img-0*.png')); s=('fig',figs[fb%len(figs)] if figs else '',R_FB,None); fb+=1
                        segs.append({'start':a+i*sub,'end':a+(i+1)*sub,'vis':list(s),'id':d['id']})
                elif kind in('fig',):
                    n=max(1,math.ceil((b-a)/5.5)); sub=(b-a)/n
                    for i in range(n): segs.append({'start':a+i*sub,'end':a+(i+1)*sub,'vis':list(spec)+[i],'id':d['id']})
                elif kind=='card':
                    n=max(1,math.ceil((b-a)/6.0)); sub=(b-a)/n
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
R_FB='NTSB AIR-25-04 · FIGURE'

import hashlib
def nframes(s): return round(s['end']*FPS)-round(s['start']*FPS)
def OUTF(i,s): return f"{OUT}/c_{hashlib.md5((json.dumps(s['vis'])+str(nframes(s))+('pan2' if s['vis'][0]=='clipf' else ('c3' if s['vis'][0]=='card' else ''))).encode()).hexdigest()[:14]}.mp4"
def build_clip(i,s):
    _,f,st,lab=s['vis'][:4]; n=nframes(s); out=OUTF(i,s)
    if os.path.exists(out): return
    lp=f'{OUT}/lab{i:03d}.png'; lab_png(lab,lp)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(st),'-i',f,'-i',lp,'-filter_complex',f'[0:v]fps={FPS},scale=2016:1134:force_original_aspect_ratio=increase,crop=1920:1080:x=\'(in_w-out_w)*{"n/" if i%2 else "("+str(n)+"-n)/"}{n}\':y=\'(in_h-out_h)*(1-n/{n})\',setsar=1,format=yuv420p[v];[v][1:v]overlay=0:0','-frames:v',str(n),'-an']+X264+[out],check=True)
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
CARDS={
 'title':[('LAST CONTACT',150,'#eef2f4',0),('ALASKA AIRLINES FLIGHT 1282',70,'#3cff8f',1),('BOEING 737-9 · PORTLAND, OREGON · 5 JANUARY 2024',34,'#ffb020',2),('SOURCE: NTSB FINAL REPORT AIR-25-04 (JUNE 24, 2025)',28,'#7e8a96',3)],
 'toll':[('177 PEOPLE ON BOARD',96,'#eef2f4',0),('1 FLIGHT ATTENDANT + 7 PASSENGERS · MINOR INJURIES',50,'#ffb020',1),('LANDED SAFELY · ABOUT 14 MINUTES LATER',50,'#3cff8f',2),('SOURCE: NTSB AIR-25-04, SECTIONS 1.1-1.2',26,'#7e8a96',3)],
 'times1':[('PRE-ACCIDENT FACTS (NTSB, PST)',46,'#7e8a96',0),('~17:07  DEPARTED PORTLAND',64,'#eef2f4',1),('17:12:33  ~14,830 FT · CABIN ALTITUDE WARNING',64,'#ffb020',2),('17:12:34  MASTER CAUTION',64,'#eef2f4',3),('SOURCE: NTSB AIR-25-04, SECTION 1.1 (FDR DATA)',26,'#7e8a96',4)],
 'times2':[('FDR TIMES (NTSB, PST)',46,'#7e8a96',0),('17:13:41  MAX ALTITUDE 16,320 FT',60,'#ffb020',1),('17:17:00  BELOW 10,000 FT',60,'#eef2f4',2),('17:18:05  CABIN ALTITUDE WARNING CLEARS',60,'#eef2f4',3),('17:26:46  LANDED IN PORTLAND',60,'#3cff8f',4),('SOURCE: NTSB AIR-25-04, SECTION 1.1',26,'#7e8a96',5)],
 'bolts4':[('4 BOLTS',200,'#ff2e2e',0),('2 UPPER GUIDE TRACK BOLTS',56,'#eef2f4',1),('2 VERTICAL MOVEMENT ARRESTOR BOLTS',56,'#eef2f4',2),('SOURCE: NTSB AIR-25-04, SECTION 1.5.2 AND FINDING 11',26,'#7e8a96',3)],
 'afail':[('PRESSURIZATION AUTO FAIL LIGHT',60,'#eef2f4',0),('DEC 7 · JAN 3 · JAN 4',100,'#ffb020',1),('NTSB: NO EVIDENCE THESE EVENTS WERE ASSOCIATED WITH PLUG DISPLACEMENT',34,'#3cff8f',2),('SOURCE: NTSB AIR-25-04, SECTION 1.5.1 AND FINDING 5',26,'#7e8a96',3)],
 'sept':[('LEFT PLUG OPEN (AT LEAST)',54,'#eef2f4',0),('SEP 18, 2023 · 10:53',80,'#ffb020',1),('TO',40,'#7e8a96',2),('SEP 19, 2023 · 17:09',80,'#ffb020',3),('SOURCE: NTSB AIR-25-04, SECTION 1.11.2',26,'#7e8a96',4)],
 'norecord':[('NTSB FINDINGS',46,'#7e8a96',0),('NO REMOVAL RECORD GENERATED',74,'#ff2e2e',1),('NO QUALITY ASSURANCE INSPECTION OF THE CLOSURE',50,'#eef2f4',2),('SOURCE: NTSB AIR-25-04, FINDINGS 14 AND 18',26,'#7e8a96',3)],
 'decade':[('INSTRUCTION FOR PART REMOVALS',54,'#eef2f4',0),('10+ YEARS',190,'#ffb020',1),('OF DOCUMENTED COMPLIANCE ISSUES BEFORE THE ACCIDENT',46,'#eef2f4',2),('SOURCE: NTSB AIR-25-04, FINDING 21',26,'#7e8a96',3)],
 'cvr':[('COCKPIT VOICE RECORDER',54,'#eef2f4',0),('AUDIO BEGINS 18:31:29',100,'#ffb020',1),('ACCIDENT FLIGHT AUDIO OVERWRITTEN · NO TRANSCRIPT',48,'#ff2e2e',2),('SOURCE: NTSB AIR-25-04, SECTION 1.8.1',26,'#7e8a96',3)],
 'recs':[('NTSB RECOMMENDATIONS',54,'#7e8a96',0),('11  TO THE FAA',96,'#eef2f4',1),('8  TO BOEING',96,'#eef2f4',2),('4 + 1  REITERATED',60,'#ffb020',3),('SOURCE: NTSB AIR-25-04, ABSTRACT',26,'#7e8a96',4)],
 'end':[('EVERY ACCIDENT LEAVES A RECORD.',92,'#eef2f4',0),('LAST CONTACT',150,'#3cff8f',1),('SOURCE: NTSB AIR-25-04 · ALL SOURCES IN THE DESCRIPTION',28,'#7e8a96',2)],
}
def card_png(name,out,bgimg=None):
    W,H=1920,1080
    bg=Image.new('RGB',(W,H),(7,11,16))
    if bgimg and os.path.exists(bgimg):
        b=Image.open(bgimg).convert('RGB'); r=max(W/b.width,H/b.height); b=b.resize((int(b.width*r)+2,int(b.height*r)+2)).crop((0,0,W,H)).filter(ImageFilter.GaussianBlur(18))
        bg=Image.blend(b,bg,0.82)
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
CARD_BG={'toll':'img-001','times1':'img-021','times2':'img-021','bolts4':'img-003','afail':'img-009','sept':'img-020','norecord':'img-021','decade':'img-018','cvr':'img-002','recs':'img-006','end':'img-021','title':'img-002'}
def build_card(i,s):
    name=s['vis'][1]; part=s['vis'][2] if len(s['vis'])>2 else 0; n=nframes(s); out=OUTF(i,s)
    if os.path.exists(out): return
    png=f'{OUT}/card{i:03d}.png'; card_png(name,png,f'{EP}/ph/{CARD_BG.get(name,"img-021")}.png')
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
