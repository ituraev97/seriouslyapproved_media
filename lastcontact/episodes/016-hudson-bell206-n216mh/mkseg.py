import json,sys,os; sys.path.insert(0,'/home/claude/av/mia')
import plan
from script import LINES
EP='/home/claude/av/mia'
tm=json.load(open(f'{EP}/timing.json')); PL=plan.PLAN
total=tm[-1]['end']+1.5
BR='NTSB B-ROLL · WRECKAGE EXAMINATION'
POOLS={
 'broll':[('relay/ntsb_broll_2.mp4',1,88,BR),('relay/ntsb_broll_3.mp4',1,88,BR),('relay/ntsb_broll_4.mp4',1,39,BR),('relay/ntsb_broll_4.mp4',45,88,BR),('relay/ntsb_broll_5.mp4',1,88,BR),('relay/ntsb_broll_1.mp4',28,88,'NTSB B-ROLL · INVESTIGATORS SEARCH THE WRECKAGE, APRIL 2025'),('relay/abc7_prelim.mp4',55,62,'NEWS REPORT · ABC7 NEW YORK · NTSB PRELIMINARY REPORT QUOTE'),('relay/cbsnews_qa_1.mp4',35,46,'NEWS REPORT · CBS NEWS 24/7 · NTSB BRIEFING AT JERSEY CITY, APRIL 2025'),('relay/cbsnews_qa_1.mp4',70,81,'NEWS REPORT · CBS NEWS 24/7 · NTSB BRIEFING AT JERSEY CITY, APRIL 2025')],
 'news':[('relay/wplg_wreck.mp4',0,22,'NEWS REPORT · WPLG LOCAL 10 · NTSB SURVEYS THE WRECKAGE'),('relay/cbs_prelim.mp4',33,45,'NEWS REPORT · CBS NEW YORK · NTSB PRELIMINARY REPORT GRAPHICS'),('relay/ntsb_wreck_cbsch.mp4',4,14,'NEWS REPORT · CBS NEWS CHICAGO · NTSB VIDEO OF THE WRECKAGE'),('relay/fox5_prelim.mp4',35,40,'NEWS REPORT · FOX 5 NEW YORK · NTSB PRELIMINARY REPORT GRAPHIC')],
 'radar':[('relay/abc7_radar.mp4',3,55,'NEWS GRAPHIC · ABC7 CHICAGO / FLIGHTRADAR24 · ROUTE OF THE FLIGHT')],
}
ptr={k:[0,POOLS[k][0][1]] for k in POOLS}
import subprocess, numpy as np
HC={}
def hashes(f):
    if f in HC: return HC[f]
    raw=subprocess.run(["ffmpeg","-v","error","-i",f"{EP}/{f}","-vf","fps=1,scale=68:64,format=gray","-f","rawvideo","-"],capture_output=True,check=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(-1,64,68).astype(np.float32).reshape(-1,16,4,17,4).mean(axis=(2,4))
    HC[f]=np.packbits((fr[:,:,1:]>fr[:,:,:-1]).reshape(len(fr),-1),axis=1); return HC[f]
USED=[]
def ham(x,ys): return np.unpackbits(np.bitwise_xor(ys,x),axis=1).sum(1)
def okwin(f,c,dur,thr=34):
    H=hashes(f)
    if c+dur>len(H)-1: return False
    sec=range(int(c),min(len(H),int(c+dur)+1))
    if not USED: return True
    U=np.array(USED)
    return all(ham(H[k],U).min()>thr for k in sec)
def take(pool,dur):
    if pool=='news' and ptr['news'][0]>=len(POOLS['news']): pool='broll'
    dur=min(dur,9.0 if pool!='radar' else 14.0); w=POOLS[pool]; i0,_=ptr[pool]
    for thr in (34,28,24):
      for dj in range(len(w)):
        i=(i0+dj)%len(w); f,a,b,lab=w[i]; c=a if dj else max(a,ptr[pool][1])
        while c+dur<=b:
            if okwin(f,c,dur,thr):
                H=hashes(f)
                for k in range(int(c),min(len(H),int(c+dur)+1)): USED.append(H[k])
                ptr[pool]=[i,c+dur+1.0]; return ['clip',f,round(c,2),lab]
            c+=1.0
    return None
import collections
OCC=collections.Counter(); 
for d in tm:
    v=PL[d['id']]
    for sv in (v[1] if v[0]=='multi' else [v]):
        if sv[0]=='card': OCC[sv[1]]+=1
SEEN=collections.Counter()
def photos_in(v):
    out=[]
    if v[0]=='multi':
        for sv in v[1]: out+=photos_in(sv)
    elif v[0]=='photo': out.append(v[1])
    return out
PUSED=set()
for d in tm:
    for p in photos_in(PL[d['id']]): PUSED.add(p)
RES=[list(v) for k,v in plan.F.items() if v[1] not in PUSED and 'fig3.jpg' not in v[1]]
G='NTSB AIR-26-07 · ROTOR BLADE EXAMINATION PHOTOGRAPH'
for f_ in ['fig30','fig32','fig33','fig34','fig35','fig50','fig24a']:
    RES.append(['photo',f'ph/{f_}.jpg',G])
print('reserve',[r[1] for r in RES])
SP=set()
def fallback(dur):
    if RES: return RES.pop(0)
    return None
def resolve(v,dur):
    if v[0]=='card':
        SEEN[v[1]]+=1; keep=(OCC[v[1]] if v[1]=='unk' else 1)
        if SEEN[v[1]]!=keep and v[1]!='end':
            return take('broll',dur) or fallback(dur) or ['card',v[1]]
    if v[0]=='photo':
        if v[1] in SP:
            return take('broll',dur) or fallback(dur) or list(v)
        SP.add(v[1]); return list(v)
    if v[0]!='pool': return list(v)
    return take(v[1],dur) or fallback(dur) or take('broll',dur) or ['extend']
items=[]
THREE=[0]; RR=[0]
def add(a,b,v,lid):
    if v[0]=='extend':
        if items and items[-1][2][0] in('photo','card'):
            p=items[-1]; lim=22 if p[2][0]=='card' else 13
            if b-p[0]<=lim: items[-1]=(p[0],b,p[2],p[3]); return
        if THREE[0]<2:
            THREE[0]+=1; v=['3d','d',THREE[0]*9.0]
        else:
            w=POOLS['broll']; RR[0]+=1; f_,a_,b_,l_=w[RR[0]%len(w)]
            c_=a_+((RR[0]*7.3)%max(1,(b_-a_-6))); v=['clip',f_,round(c_,2),l_]
    items.append((a,b,v,lid))
for i,d in enumerate(tm):
    a=0.0 if i==0 else d['start']; b=tm[i+1]['start'] if i+1<len(tm) else total
    v=PL[d['id']]
    if v[0]=='multi':
        n=len(v[1])
        for k,sv in enumerate(v[1]):
            aa=a+(b-a)*k/n; bb=a+(b-a)*(k+1)/n; add(aa,bb,resolve(sv,bb-aa),d['id'])
    else: add(a,b,resolve(v,b-a),d['id'])
# split long clip items into 2+ cuts (<=9s each) from the pool
it0=[]
for a,b,v,lid in items:
    if v[0]=='clip' and v[3].startswith(('NTSB B-ROLL')) and b-a>9.2:
        n=int((b-a)//8.0)+1
        for k in range(n):
            aa=a+(b-a)*k/n; bb=a+(b-a)*(k+1)/n; it0.append((aa,bb,(take('broll',bb-aa) or v) if k else v,lid))
    else: it0.append((a,b,v,lid))
items=it0
CR=[None,(0,0,.72,.72),(.28,.28,1,1),(.2,0,.9,.75),(0,.3,.7,1)]
it2=[]
for a,b,v,lid in items:
    if False:
        n=int((b-a)//5.5)+1; base=v[3] if len(v)>3 else None
        for k in range(n):
            aa=a+(b-a)*k/n; bb=a+(b-a)*(k+1)/n; vv=list(v[:3])
            if base is None and k>0: vv.append(CR[k%len(CR)])
            elif base is not None: vv=list(v)
            it2.append((aa,bb,vv,lid))
    else: it2.append((a,b,v,lid))
items=it2
segs=[]
for a,b,v,lid in items:
    key=json.dumps(v) if v[0] not in('card','3d') else json.dumps(v[:3])
    if segs and segs[-1]['key']==key and v[0]=='card': segs[-1]['end']=b; segs[-1]['ids'].append(lid)
    else: segs.append({'key':key,'vis':v,'ids':[lid],'start':a,'end':b})
V={}
for a,b,v,lid in items: V.setdefault(lid,v)
for d in tm: d['vis']=V[d['id']] if d['id'] in V and V[d['id']][0] in('card','3d') else ['photo']
json.dump(tm,open('/home/claude/av/mweb/timing.json','w'))
json.dump(segs,open(f'{EP}/segs.json','w'),indent=0)
tot=segs[-1]['end']; real=sum(s['end']-s['start'] for s in segs if s['vis'][0] in('clip','photo'))
clip=sum(s['end']-s['start'] for s in segs if s['vis'][0]=='clip')
print('total',round(tot,1),'real share %.1f%% (clips %.1f%%)'%(100*real/tot,100*clip/tot),'segs',len(segs))
print('cards',round(sum(s['end']-s['start'] for s in segs if s['vis'][0]=='card'),1),'3d',round(sum(s['end']-s['start'] for s in segs if s['vis'][0]=='3d'),1))
mx=max(segs,key=lambda s:(s['end']-s['start'])); print('longest',mx['vis'][:2],round(mx['end']-mx['start'],1))
import shutil;shutil.copy('/home/claude/av/mia/segs.json','/home/claude/av/mweb/segs.json')
