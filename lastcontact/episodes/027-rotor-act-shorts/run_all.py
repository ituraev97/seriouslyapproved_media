import sys,os
sys.path.insert(0,'.')
from scripts import P
from plans import plan_for,dur
import build
ids=sys.argv[1:] or list(P)
os.makedirs('out',exist_ok=True)
MUS='/home/claude/seriouslyapproved_media/tools/cinema/library/music_calm_0%d.mp3'
for n,k in enumerate(ids):
    wavs=[f'tts/{k}/{k}_{i:02d}.wav' for i in range(len(P[k]['lines']))]
    durs=[dur(w)+build.GAP for w in wavs]
    plan=plan_for(k,durs)
    t=build.build(k,P[k]['hook'],P[k]['lines'],f'tts/{k}',plan,f'out/{k}.mp4',MUS%((n%4)+1))
    print(k,round(t,1),flush=True)
