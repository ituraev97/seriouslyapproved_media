import subprocess, json, os, sys, glob, math, textwrap
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920; TOP,WIN=380,1180; FPS=30
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS='/usr/share/fonts/opentype/inter/Inter-Bold.otf'
GAP=0.22
def sh(c): subprocess.run(c,shell=True,check=True)
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]).decode())
def band(hook,path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,TOP],fill=(7,11,16,255)); d.rectangle([0,TOP+WIN,W,H],fill=(7,11,16,255))
    d.rectangle([0,TOP-6,W,TOP],fill=(60,255,143,255))
    d.text((54,44),"LAST",font=ImageFont.truetype(FB,40),fill=(238,242,244,255))
    d.text((54+105,44),"CONTACT",font=ImageFont.truetype(FB,40),fill=(60,255,143,255))
    f=ImageFont.truetype(FB,92); words=hook.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=W-100: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur)
    y=120+(2-len(lines))*48 if len(lines)<3 else 100
    for l in lines[:3]:
        tw=d.textlength(l,font=f); d.text(((W-tw)/2,y),l,font=f,fill=(238,242,244,255)); y+=104
    im.save(path)
def label_png(txt,path):
    f=ImageFont.truetype(FS,30); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    tw=d.textlength(txt,font=f); x=24; y=TOP+20
    d.rectangle([x-12,y-8,x+tw+12,y+44],fill=(7,11,16,215)); d.text((x,y),txt,font=f,fill=(255,176,32,255)); im.save(path)
def cap_png(txt,path):
    f=ImageFont.truetype(FB,66); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    words=txt.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if d.textlength(t,font=f)<=W-120: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); lines=lines[:2]
    y0=TOP+WIN+(360-len(lines)*84)//2
    for i,l in enumerate(lines):
        tw=d.textlength(l,font=f); x=(W-tw)/2
        for dx,dy in [(-3,0),(3,0),(0,-3),(0,3)]: d.text((x+dx,y0+i*84+dy),l,font=f,fill=(0,0,0,255))
        d.text((x,y0+i*84),l,font=f,fill=(255,255,255,255))
    im.save(path)
def disp(t):
    for a,b in [('N T S B','NTSB'),('F A A','FAA'),('S U V','SUV')]: t=t.replace(a,b)
    return t.replace(',.','.').replace(', .','.')
def chunks(text,maxw=6):
    text=disp(text)
    ws=text.split(); out=[]; i=0
    n=max(1,math.ceil(len(ws)/maxw)); per=math.ceil(len(ws)/n)
    for k in range(0,len(ws),per): out.append(' '.join(ws[k:k+per]))
    return out
PICFILT=("scale=2160:2360:force_original_aspect_ratio=increase:flags=bicubic,crop=2160:2360,"
         "zoompan=z='1+0.05*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1180:fps=30,setsar=1")
def slot(kind,src,off,d,out,tmp):
    n=max(1,int(round(d*FPS)))
    flt=PICFILT.format(n=n)
    if kind=='doc':
        n=max(1,int(round(d*FPS)))
        f=("scale=1040:1120:force_original_aspect_ratio=decrease:flags=lanczos,pad=1080:1180:(ow-iw)/2:(oh-ih)/2:color=0xE6E9EC,"
           "scale=2160:2360,zoompan=z='1+0.04*on/%d':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1180:fps=30,setsar=1"%n)
        sh(f"ffmpeg -nostdin -v error -y -loop 1 -framerate 30 -t {d:.3f} -i {src} -vf \"{f}\" -an -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {out}")
    elif kind=='img':
        sh(f"ffmpeg -nostdin -v error -y -loop 1 -framerate 30 -t {d:.3f} -i {src} -vf \"{flt}\" -an -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {out}")
    else:
        sh(f"ffmpeg -nostdin -v error -y -ss {off} -t {d:.3f} -i {src} -vf \"fps=30,{flt}\" -an -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p {out}")
def build(pid,hook,lines,wavdir,plan,out,music):
    tmp=f'work/{pid}'; os.makedirs(tmp,exist_ok=True)
    wavs=[f'{wavdir}/{pid}_{i:02d}.wav' for i in range(len(lines))]
    ds=[dur(w) for w in wavs]
    # vo track: line + gap
    sh("ffmpeg -nostdin -v error -y -f lavfi -i anullsrc=r=48000:cl=mono -t %.2f %s/gap.wav"%(GAP,tmp))
    lst=open(f'{tmp}/vo.txt','w')
    for w in wavs: lst.write(f"file '{os.path.abspath(w)}'\nfile '{os.path.abspath(tmp)}/gap.wav'\n")
    lst.close()
    sh(f"ffmpeg -nostdin -v error -y -f concat -safe 0 -i {tmp}/vo.txt -ar 48000 -ac 1 {tmp}/vo_raw.wav")
    total=sum(ds)+GAP*len(ds)
    # segments: each line's slots share its duration (+gap), weights
    segs=[]; t=0.0; caps=[]
    for i,(line,d) in enumerate(zip(lines,ds)):
        L=d+GAP; sl=plan[i]; tw=sum(s[0] for s in sl)
        for j,(wt,kind,src,off,label) in enumerate(sl):
            sd=L*wt/tw; fn=f'{tmp}/s_{i:02d}_{j}.mp4'
            slot(kind,src,off,sd,fn,tmp); segs.append((fn,sd,label,t)); t+=sd
        # captions by chunks proportional to char length
        ch=chunks(line); tot=sum(len(c) for c in ch); tt=t-L
        for c in ch:
            cd=d*len(c)/tot; caps.append((c,tt,tt+cd)); tt+=cd
    open(f'{tmp}/seg.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f,_,_,_ in segs))
    sh(f"ffmpeg -nostdin -v error -y -f concat -safe 0 -i {tmp}/seg.txt -c copy {tmp}/pic.mp4")
    band(hook,f'{tmp}/band.png')
    inputs=f"-i {tmp}/pic.mp4 -i {tmp}/band.png"
    fc=f"color=c=0x070B10:s={W}x{H}:r=30:d={total+0.5:.2f}[bg];[bg][0:v]overlay=0:{TOP}:shortest=0[a];[a][1:v]overlay=0:0[b0]"
    k=2; cur='b0'
    for f,sd,label,st in segs:
        if label:
            p=f'{tmp}/lab_{k}.png'; label_png(label,p); inputs+=f" -i {p}"
            fc+=f";[{cur}][{k}:v]overlay=0:0:enable='between(t,{st:.3f},{st+sd:.3f})'[l{k}]"; cur=f'l{k}'; k+=1
    for c,a,b in caps:
        p=f'{tmp}/cap_{k}.png'; cap_png(c,p); inputs+=f" -i {p}"
        fc+=f";[{cur}][{k}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[l{k}]"; cur=f'l{k}'; k+=1
    # audio: vo loudnorm + music bed
    mi=k
    af=(f"[{mi}:a]atrim=0:{total+0.5:.2f},asetpts=PTS-STARTPTS,volume=0.07,afade=t=in:d=1,afade=t=out:st={max(0,total-1.5):.2f}:d=1.5[m];"
        f"[{mi+1}:a]loudnorm=I=-16:TP=-1.5:LRA=7,apad[v];[v][m]amix=inputs=2:duration=first:normalize=0[aout]")
    cmd=(f"ffmpeg -nostdin -v error -y {inputs} -stream_loop -1 -i {music} -i {tmp}/vo_raw.wav -filter_complex \"{fc};{af}\" "
         f"-map '[{cur}]' -map '[aout]' -t {total:.2f} -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -movflags +faststart {out}")
    sh(cmd); return total
