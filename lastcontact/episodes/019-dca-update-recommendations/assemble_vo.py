import sys,json,numpy as np,soundfile as sf
sys.path.insert(0,'/home/claude/seriouslyapproved_media/lastcontact/episodes/019-dca-update-recommendations')
from script import LINES
out=[];tim=[];t=0.0;SR=48000
def add(a):
    global t; out.append(a); t+=len(a)/SR
add(np.zeros(int(0.5*SR)))
prev=None
for lid,txt,tone,sec in LINES:
    a,sr=sf.read(f'vo/{lid}.wav',dtype='float32')
    if a.ndim>1: a=a.mean(1)
    if sr!=SR:
        from scipy.signal import resample_poly; a=resample_poly(a,SR,sr)
    nz=np.where(np.abs(a)>0.01)[0]; a=a[max(0,nz[0]-240):nz[-1]+1200]
    if prev is not None: add(np.zeros(int((0.8 if sec!=prev else 0.35)*SR)))
    st=t; add(a); tim.append({'id':lid,'start':round(st,3),'end':round(t,3),'text':txt}); prev=sec
add(np.zeros(int(2.0*SR)))
y=np.concatenate(out); sf.write('vo_full.wav',y,SR); json.dump(tim,open('timing.json','w'),indent=1); print('total',round(t,1),'s',round(t/60,2),'min')
