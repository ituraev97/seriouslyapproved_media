import json,sys,subprocess,wave,numpy as np
sys.path.insert(0,'.')
from script import LINES
SR=48000
def rd(p):
    w=wave.open(p); n=w.getnframes(); ch=w.getnchannels(); sw=w.getsampwidth(); fr=w.getframerate()
    a=np.frombuffer(w.readframes(n),dtype=np.int16 if sw==2 else np.int32).astype(np.float32)
    if sw==4:a/=65536
    if ch>1:a=a.reshape(-1,ch).mean(1)
    assert fr==SR,fr
    return a
out=[np.zeros(int(.6*SR),np.float32)];t=.6;tm=[];prev=None
for lid,txt,tone,sec in [l for l in LINES if l[0] not in ("m1","p1","i1","i2","b2")]:
    a=rd(f'vo/vo/{lid}.wav')
    # trim leading/trailing silence
    m=np.abs(a)>300; idx=np.where(m)[0]
    if len(idx): a=a[max(0,idx[0]-int(.04*SR)):idx[-1]+int(.12*SR)]
    gap=0.0 if prev is None else (0.45 if sec!=prev else 0.18)
    if gap: out.append(np.zeros(int(gap*SR),np.float32)); t+=gap
    tm.append({'id':lid,'start':round(t,3),'end':round(t+len(a)/SR,3),'text':txt})
    out.append(a); t+=len(a)/SR; prev=sec
out.append(np.zeros(int(1.5*SR),np.float32))
y=np.concatenate(out).astype(np.int16)
w=wave.open('vo_full.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes(y.tobytes());w.close()
json.dump(tm,open('timing.json','w'),indent=0)
print('dur',round(len(y)/SR,1), 'last end',tm[-1]['end'])
