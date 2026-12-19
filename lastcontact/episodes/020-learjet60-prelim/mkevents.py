import json,sys
sys.path.insert(0,'.')
from script import LINES
tm={d['id']:d for d in json.load(open('timing.json'))}
segs=json.load(open('segs.json')); dur=segs[-1]['end']
ev=[{"t":0.0,"type":"open"}]
prev=None
for lid,txt,tone,sec in LINES:
    if sec!=prev and prev is not None: ev.append({"t":round(tm[lid]['start']-0.1,2),"type":"chapter"})
    prev=sec
ev.append({"t":round(tm['d1']['start']+0.05,2),"type":"reveal","strength":1})
ev.append({"t":round(tm['d5']['start']+0.05,2),"type":"reveal","strength":1})
for s in segs:
    v=s['vis']
    if v[0]=='card' and v[1] in('s73','rate','nine','nofdr','over','mayday','count') and (len(v)<4 or v[2]==0): ev.append({"t":round(s['start']+0.2,2),"type":"number"})
    if v[0]=='fig' and (len(v)<5 or v[4]==0): ev.append({"t":round(s['start'],2),"type":"doc"})
ev=[e for e in ev if e['t']<dur-1]; ev.sort(key=lambda e:e['t'])
json.dump({"duration":round(dur,2),"events":ev},open('events.json','w'),indent=1); print(len(ev),'events',round(dur,1))
