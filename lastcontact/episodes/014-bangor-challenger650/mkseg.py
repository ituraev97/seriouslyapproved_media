import json,sys; sys.path.insert(0,'/home/claude/av/mia')
import importlib, plan; importlib.reload(plan)
tm=json.load(open('/home/claude/av/mia/timing.json')); PL=plan.PLAN
total=tm[-1]['end']+1.0
POOLS={'de':[('dvids/dv994872.mp4',2.0,247,'FILE FOOTAGE · DE-ICING A KC-135 · DVIDS')],
 'sn':[('dvids/dv586225.mp4',0.5,112,'FILE FOOTAGE · KC-135 SNOW AND ICE CLEARING · DVIDS')],
 'pl':[('dvids/dv949341.mp4',44,244,'FILE FOOTAGE · SNOW CLEARING, AIR NATIONAL GUARD BASE · DVIDS')],
 'sb':[('dvids/dv391416.mp4',12.5,54,'FILE FOOTAGE · DE-ICING A KC-135 · DVIDS')]}
PRW=[('wmtw3',2),('khou1',6),('wmtw1',10),('wmtw3',48),('wmtw6',18),('wmtw5',8),('wmtw2',40),('wmtw7',10),('ntsb1',30),('wmtw3',70),('wmtw6',60),('wmtw5',48)]
LAB={'wmtw':'NEWS REPORT · WMTW','khou':'NEWS REPORT · KHOU 11','ntsb':'PRESS BRIEFING · NEWS COVERAGE'}
cur={k:v[0][1] for k,v in POOLS.items()}; prc=[0]
def resolve(v,dur):
    if v[0]!='pool': return list(v)
    k=v[1]
    if k=='pr':
        f,st=PRW[prc[0]%len(PRW)]; prc[0]+=1
        return ['clip',f'relay/{f}.mp4',st,LAB[f[:4]]]
    fn,s0,e,lab=POOLS[k][0]; st=cur[k]
    if st+dur>e: st=s0   # wrap (shouldn't happen)
    cur[k]=st+dur+0.5
    return ['clip',fn,round(st,2),lab]
items=[]
for i,d in enumerate(tm):
    a=0.0 if i==0 else d['start']; b=tm[i+1]['start'] if i+1<len(tm) else total
    v=PL[d['id']]
    if v[0]=='multi':
        n=len(v[1])
        for k,sv in enumerate(v[1]):
            aa=a+(b-a)*k/n; bb=a+(b-a)*(k+1)/n; items.append((aa,bb,resolve(sv,bb-aa),d['id']))
    else: items.append((a,b,resolve(v,b-a),d['id']))
segs=[]
for a,b,v,lid in items:
    key=json.dumps(v) if v[0]!='card' else json.dumps(v[:2])
    if segs and segs[-1]['key']==key and v[0] in('card',): segs[-1]['end']=b; segs[-1]['ids'].append(lid)
    else: segs.append({'key':key,'vis':v,'ids':[lid],'start':a,'end':b})
json.dump(segs,open('/home/claude/av/mia/segs.json','w'),indent=0)
json.dump(segs,open('/home/claude/av/mweb/segs.json','w'),indent=0)
tot=segs[-1]['end']; real=sum(s['end']-s['start'] for s in segs if s['vis'][0] in('clip','photo'))
clip=sum(s['end']-s['start'] for s in segs if s['vis'][0]=='clip')
print('total',round(tot,1),'real share %.1f%% (clips %.1f%%)'%(100*real/tot,100*clip/tot),'segs',len(segs))
from collections import Counter
c=Counter()
for s in segs:
    if s['vis'][0]=='clip': c[s['vis'][1]]+=s['end']-s['start']
    elif s['vis'][0]=='photo': c[s['vis'][1]]+=s['end']-s['start']
for k,v in c.most_common(): print(k,round(v,1),'%.1f%%'%(100*v/tot))
print('cards/3d',round(sum(s['end']-s['start'] for s in segs if s['vis'][0] in('card','3d')),1))
mx=max(segs,key=lambda s:(s['end']-s['start'])); print('longest',mx['vis'][:2],round(mx['end']-mx['start'],1))
