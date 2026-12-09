import json,sys,os; sys.path.insert(0,'/home/claude/av/mia')
import importlib, plan; importlib.reload(plan)
from script import LINES
EP='/home/claude/av/mia'
tm=json.load(open(f'{EP}/timing.json')); PL=plan.PLAN
total=tm[-1]['end']+1.5
CG=('dvids/dv317421.mp4',30.0,170.0,'FILE FOOTAGE · U.S. COAST GUARD HELICOPTER SEA-ICE LANDING OFF NOME, JAN 2012 · DVIDS · NOT THE ACCIDENT')
cgc=[CG[1]]
# relay pool (name -> start offsets); fill after contact sheets
RELAY=json.load(open(f'{EP}/relay_plan.json')) if os.path.exists(f'{EP}/relay_plan.json') else []
rc=[0]
FALL=[plan.P('beacon',plan.NT+'FIG. 9 · VERTICAL STABILIZER WITH ICE ACCUMULATION'),plan.P('tail_ice',plan.DK+'PERFORMANCE STUDY · FIG. 4 · ICE ON THE WRECKAGE')]
def resolve(v,dur):
    if v[0]!='pool': return list(v)
    if v[1]=='cg':
        st=cgc[0]
        if st+dur>CG[2]: st=CG[1]
        cgc[0]=st+dur+1; return ['clip',CG[0],round(st,2),CG[3]]
    if RELAY:
        f,st,lab=RELAY[rc[0]%len(RELAY)]; rc[0]+=1; return ['clip',f'relay/{f}.mp4',st,lab]
    r=FALL[rc[0]%len(FALL)]; rc[0]+=1; return list(r)
items=[]
for i,d in enumerate(tm):
    a=0.0 if i==0 else d['start']; b=tm[i+1]['start'] if i+1<len(tm) else total
    v=PL[d['id']]
    if v[0]=='multi':
        n=len(v[1])
        for k,sv in enumerate(v[1]):
            aa=a+(b-a)*k/n; bb=a+(b-a)*(k+1)/n; items.append((aa,bb,resolve(sv,bb-aa),d['id']))
    else: items.append((a,b,resolve(v,b-a),d['id']))
CR=[None,(0,0,.72,.72),(.28,.28,1,1),(.2,0,.9,.75),(0,.3,.7,1)]
it2=[]
for a,b,v,lid in items:
    if v[0]=='photo' and b-a>6.6:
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
    key=json.dumps(v) if v[0] not in('card','3d') else json.dumps(v[:2])
    if segs and segs[-1]['key']==key and v[0]=='card': segs[-1]['end']=b; segs[-1]['ids'].append(lid)
    else: segs.append({'key':key,'vis':v,'ids':[lid],'start':a,'end':b})
# timing.json for the browser: visual of the line (first item)
V={}
for a,b,v,lid in items: V.setdefault(lid,v)
for d in tm: d['vis']=V[d['id']] if V[d['id']][0] in('card','3d') else ['photo']
json.dump(tm,open('/home/claude/av/mweb/timing.json','w'))
json.dump(segs,open(f'{EP}/segs.json','w'),indent=0); json.dump(segs,open('/home/claude/av/mweb/segs.json','w'),indent=0)
tot=segs[-1]['end']; real=sum(s['end']-s['start'] for s in segs if s['vis'][0] in('clip','photo'))
clip=sum(s['end']-s['start'] for s in segs if s['vis'][0]=='clip')
print('total',round(tot,1),'real share %.1f%% (clips %.1f%%)'%(100*real/tot,100*clip/tot),'segs',len(segs))
print('cards',round(sum(s['end']-s['start'] for s in segs if s['vis'][0]=='card'),1),'3d',round(sum(s['end']-s['start'] for s in segs if s['vis'][0]=='3d'),1))
mx=max(segs,key=lambda s:(s['end']-s['start'])); print('longest',mx['vis'][:2],round(mx['end']-mx['start'],1))
