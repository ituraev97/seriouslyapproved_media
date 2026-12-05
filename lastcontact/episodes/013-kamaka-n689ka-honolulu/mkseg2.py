import json,sys; sys.path.insert(0,'/home/claude/av/mia')
import importlib, plan; importlib.reload(plan)
tm=json.load(open('timing.json')); PL=plan.PLAN
total=tm[-1]['end']+1.5
# per-line visual spans: line owns [start_i, start_{i+1}) ; first starts at 0
items=[]
for i,d in enumerate(tm):
    a=0.0 if i==0 else d['start']; b=tm[i+1]['start'] if i+1<len(tm) else total
    v=PL[d['id']]
    if v[0]=='multi':
        n=len(v[1])
        for k,sv in enumerate(v[1]): items.append((a+(b-a)*k/n,a+(b-a)*(k+1)/n,list(sv),d['id']))
    else: items.append((a,b,list(v),d['id']))
segs=[]
for a,b,v,lid in items:
    key=json.dumps(v[:2] if v[0] in('3d','card','photo') else v)
    if segs and segs[-1]['key']==key: segs[-1]['end']=b; segs[-1]['ids'].append(lid)
    else: segs.append({'key':key,'vis':v,'ids':[lid],'start':a,'end':b})
json.dump(segs,open('segs.json','w'),indent=0)
tot=segs[-1]['end']; real=sum(s['end']-s['start'] for s in segs if s['vis'][0] in('clip','photo'))
clip=sum(s['end']-s['start'] for s in segs if s['vis'][0]=='clip')
print('total',round(tot,1),'real share %.1f%% (clips %.1f%%)'%(100*real/tot,100*clip/tot),'segs',len(segs))
mx=max(segs,key=lambda s:(s['end']-s['start'])); print('longest',mx['vis'][:2],round(mx['end']-mx['start'],1))
