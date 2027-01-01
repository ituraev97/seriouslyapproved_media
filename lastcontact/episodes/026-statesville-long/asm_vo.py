import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'.'); from script import LINES
from scipy.signal import resample_poly
SR=48000; out=[np.zeros(int(0.5*SR))]; t=0.5; tim=[]; prev=None
for i,(lid,txt,tone,sec) in enumerate(LINES):
    a,sr=sf.read(f'long/l_{lid}.wav',dtype='float32')
    if a.ndim>1: a=a.mean(1)
    if sr!=SR: a=resample_poly(a,SR,sr)
    nz=np.where(np.abs(a)>0.008)[0]; a=a[max(0,nz[0]-int(.03*SR)):nz[-1]+int(.06*SR)]
    tim.append({'id':lid,'start':round(t,3),'end':round(t+len(a)/SR,3),'text':txt}); out.append(a); t+=len(a)/SR
    nxt=LINES[i+1][3] if i+1<len(LINES) else None
    gap=0.42 if nxt==sec else 0.7
    if tone=='calm': gap+=0.1
    out.append(np.zeros(int(gap*SR))); t+=gap
y=np.concatenate(out); sf.write('vo_full.wav',y,SR,subtype='PCM_16')
json.dump(tim,open('timing.json','w'),indent=1)
w=sum(len(l[1].split()) for l in LINES); print('total',round(t,1),'s',round(t/60,2),'min; wpm',round(w/(t/60)))
