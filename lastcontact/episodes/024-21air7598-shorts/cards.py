from PIL import Image,ImageDraw,ImageFont
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; FM='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
W,H=1080,1180
def wrap(d,t,f,mw):
    out=[];cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: out.append(cur);cur=w
    out.append(cur);return out
def card(name,title,rows,foot='SOURCE: NTSB PRELIMINARY REPORT DCA26MA352',big=None,size=44):
    im=Image.new('RGB',(W,H),(14,26,22)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,8],fill=(60,255,143))
    d.text((50,40),title,font=ImageFont.truetype(FB,36),fill=(255,176,32))
    tf=ImageFont.truetype(FM,size); bf=ImageFont.truetype(FS,size)
    # measure
    tot=0
    for r in rows:
        if isinstance(r,str): r=('',r)
        x0=50+(int(d.textlength(r[0]+'  ',font=tf)) if r[0] else 0)
        tot+=len(wrap(d,r[1],bf,W-x0-50))*int(size*1.28)+int(size*0.5)
    y=max(110,(H-60-tot)//2+20)
    for r in rows:
        if isinstance(r,str): r=('',r)
        t,txt=r
        x0=50
        if t:
            d.text((50,y),t,font=tf,fill=(60,255,143)); x0=50+int(d.textlength(t+'  ',font=tf))
        ls=wrap(d,txt,bf,W-x0-50)
        for l in ls:
            d.text((x0,y),l,font=bf,fill=(238,242,244)); y+=int(size*1.28)
        y+=int(size*0.5)
    d.text((50,H-60),foot,font=ImageFont.truetype(FS,26),fill=(126,138,150))
    im.save(f'im/{name}.png')
card('c_speed','CVR · NTSB TABLE 1',[('01:42','The captain called for flaps 20, and the first officer cautioned they were too fast.'),('','More comments about the airplane\'s excessive speed through the rest of the recording.'),('','There was not a consistent verbal response to the comments about speed.')])
card('c_end','CVR · NTSB TABLE 1',[('00:31','Sounds similar to the airplane touching down.'),('00:15','The captain called for a go-around.'),('00:10','Sounds similar to the airplane departing the paved surface.'),('00:00','The CVR recording ended.')],size=48)
card('c_callouts','CVR · ELECTRONIC CALLOUTS · NTSB TABLE 1',[('01:12','"one thousand"'),('01:04','"sink rate sink rate"'),('00:58','"five hundred"'),('00:57','"sink rate sink rate"'),('00:54','"one hundred"'),('00:50','"minimums"'),('00:48','"too low terrain" (four times)')],size=46)
card('c_run','FDR · NTSB PRELIMINARY REPORT',[('~13 s','after the threshold: ~160 kt at the first tire marks, ~3,750 ft down the runway'),('~2,730 ft','of runway left when the weight-on-wheels sensor stayed on ground'),('146 kt','wheel brakes applied'),('120 kt','brakes released, go-around thrust, ~930 ft left'),('117 kt','idle, brakes again, ~415 ft left'),('113 kt','left the runway')],size=40)
card('c_speeds','GROUNDSPEEDS · FDR · NTSB',[('177 kt','at the threshold, ~105 ft up'),('160 kt','first tire marks'),('146 kt','wheel brakes applied'),('120 kt','brakes released'),('117 kt','brakes reapplied'),('113 kt','left the runway'),('~100 kt','hit the localizer and approach lights'),('65 kt','last recorded value')],size=44)
card('c_wind','WEATHER · NTSB PRELIMINARY REPORT',[('13:13','Thunderstorms, scattered cumulonimbus (SPECI)'),('13:37','Wind shift recorded'),('13:50','190° at 16 kt, gusts 24 (5-minute data)'),('13:52','Peak hourly wind: 180° at 26 kt'),('13:53','METAR: 190° at 17 kt, gusts 26, thunderstorms')],foot='TIMES EDT · SOURCE: NTSB PRELIMINARY REPORT DCA26MA352',size=40)
card('c_levers','FOUND IN THE WRECKAGE · NTSB',[('','Speed brake lever: down (stowed) position.'),('','Thrust reverser levers: first detent position.'),('','Flap lever: 25° detent.'),('','Throttle levers: idle position.')],size=48)
card('c_ns1','WHAT THE REPORT DOES NOT SAY',[('?','Why the speed brakes remained stowed is not stated.'),('?','Whether the missing wind information in the clearance mattered is not stated.')],foot='THE NTSB HAS NOT DETERMINED A PROBABLE CAUSE',size=54)
card('c_ns2','WHAT THE REPORT DOES NOT SAY',[('?','The airspeed at the threshold and the target approach speed are not given.'),('?','The performance study is not finished.')],foot='THE NTSB HAS NOT DETERMINED A PROBABLE CAUSE',size=54)
card('c_beyond','AFTER THE END OF RUNWAY 30 · NTSB',[('113 kt','left the paved surface'),('','Localizer and approach lights at the northwest end'),('','Grass, airport perimeter road, perimeter fence'),('','Public street, NW 67th Avenue'),('~1,200 ft','from the paved surface to where the airplane stopped')],size=42)
# crops
hi=lambda p:Image.open(f'hi-{p}.png')
def crop(name,p,box):
    im=hi(p); w,h=im.size; im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))).save(f'im/{name}.png')
crop('cvrAll','06',(0.08,0.33,0.88,0.89)); crop('wxm','04',(0.04,0.47,0.96,0.73)); crop('hdr','01',(0.04,0.0,0.96,0.30))
crop('fig1z','03',(0.04,0.01,0.55,0.41))
