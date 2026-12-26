import sys,os,glob,json,subprocess
sys.path.insert(0,'.')
from scripts import P
from plans import plan_for,dur
import build
MUS={'s':'music_calm_01','t':'music_calm_02'}
ids=sys.argv[1:] or list(P)
os.makedirs('out',exist_ok=True)
for k in ids:
    wavs=[f'tts/{k}/{k}_{i:02d}.wav' for i in range(len(P[k]['lines']))]
    durs=[dur(w)+build.GAP for w in wavs]
    plan=plan_for(k,durs)
    m=f'/home/claude/lcpipe/tools/cinema/library/music_calm_0{ {"s1":1,"s2":2,"s3":3,"s4":4}.get(k,(int(k[1])%4)+1)}.mp3'
    t=build.build(k,P[k]['hook'],P[k]['lines'],f'tts/{k}',plan,f'out/{k}.mp4',m)
    print(k,round(t,1),flush=True)
