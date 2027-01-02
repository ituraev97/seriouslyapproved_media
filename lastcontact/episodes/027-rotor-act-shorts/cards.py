import os
from PIL import Image,ImageDraw,ImageFont
FB='/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'; FS='/usr/share/fonts/opentype/inter/Inter-SemiBold.otf'; FM='/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
W,H=1080,1180
os.makedirs('im',exist_ok=True)
def wrap(d,t,f,mw):
    out=[];cur=''
    for w in t.split():
        x=(cur+' '+w).strip()
        if d.textlength(x,font=f)<=mw: cur=x
        else: out.append(cur);cur=w
    out.append(cur);return out
def card(name,title,rows,foot,size=44):
    im=Image.new('RGB',(W,H),(14,26,22)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,8],fill=(60,255,143))
    d.text((50,40),title,font=ImageFont.truetype(FB,34),fill=(255,176,32))
    tf=ImageFont.truetype(FM,size); bf=ImageFont.truetype(FS,size)
    tot=0
    for r in rows:
        x0=50+(int(d.textlength(r[0]+'  ',font=tf)) if r[0] else 0)
        tot+=len(wrap(d,r[1],bf,W-x0-50))*int(size*1.28)+int(size*0.5)
    y=max(110,(H-60-tot)//2+20)
    for t,txt in rows:
        x0=50
        if t: d.text((50,y),t,font=tf,fill=(60,255,143)); x0=50+int(d.textlength(t+'  ',font=tf))
        for l in wrap(d,txt,bf,W-x0-50):
            d.text((x0,y),l,font=bf,fill=(238,242,244)); y+=int(size*1.28)
        y+=int(size*0.5)
    d.text((50,H-60),foot,font=ImageFont.truetype(FS,26),fill=(126,138,150))
    im.save(f'im/{name}.png')
S17='SOURCE: NTSB STATEMENT, DEC 17 2026'; S31='SOURCE: NTSB STATEMENT, DEC 31 2026'; R='SOURCE: NTSB FINAL REPORT AIR-26-02'
card('c_541','NTSB STATEMENT · DEC 17 2026',[('541','open aviation safety recommendations, per the NTSB chairwoman'),('50','recommendations from the DCA investigation that the passed bill will advance, per the NTSB')],S17,size=46)
card('c_sign','NTSB STATEMENT · DEC 31 2026',[('','On the president\'s signing of the ROTOR Act into law:'),('','"a significant milestone for aviation safety"'),('','The NTSB will "push for action on all our outstanding aviation safety recommendations."')],S31,size=46)
card('c_20y','NTSB STATEMENT · DEC 31 2026',[('20+','years the NTSB says it has called for ADS-B In technology'),('','Its stated purpose: greater awareness of nearby aircraft')],S31,size=50)
card('c_59','ADS-B IN SIMULATION · NTSB',[('59 s','first aural + visual alert before the collision'),('35 s','second alert before the collision'),('40 s','and 16 s earlier than the traffic advisory the crew received')],R,size=46)
card('c_outin','ADS-B · NTSB FINAL REPORT',[('OUT','broadcasts position, altitude, ground speed at least once per second. Required since Jan 1 2020 in much of the busiest controlled airspace, with exceptions.'),('IN','receives it on a cockpit display. No FAA regulation required it, through the date of the report.')],R,size=38)
card('c_recs','50 NTSB RECOMMENDATIONS · WHO GOT THEM',[('33','FAA'),('8','ARMY'),('5','DEPT OF WAR POLICY BOARD ON FEDERAL AVIATION'),('2','DEPT OF TRANSPORTATION'),('1','DOT INSPECTOR GENERAL'),('1','RTCA PROGRAM MANAGEMENT COMMITTEE')],R,size=44)
card('c_urgent','BEFORE THE 50 · URGENT RECOMMENDATIONS',[('MAR 11 2025','two urgent recommendations on Helicopter Route 4, Hains Point to Wilson Bridge')],R,size=50)
card('c_route','HELICOPTER ROUTE 4 · NTSB REPORT',[('200 ft','published maximum altitude on that segment'),('~75 ft','vertical separation from an approaching airplane at 200 ft, per the report'),('278 ft','last recorded radio altitude')],R,size=46)
card('c_alt','ALTIMETER · NTSB REPORT',[('~100 ft','lower: the barometric altitude the crew likely observed, vs true altitude'),('','Army did not ensure pilots were adequately informed about allowable altimeter error tolerances.')],R,size=44)
card('c_17','17 SECONDS BEFORE THE COLLISION · NTSB',[('17 s','controller: "pass behind that CRJ"'),('0.8 s','radio transmit switch pressed on the helicopter; the NTSB says it blocked the words'),('0.84 nm','apart at "vis separation"')],R,size=44)
card('c_tower','TOWER WORKLOAD · NTSB',[('49%','of the last 18 min the local controller was on the radio'),('60%','in the last 2 minutes'),('','Helicopter + local control combined: one controller handled both')],R,size=44)
card('c_74','NTSB FINAL REPORT',[('74','findings'),('','The report: several barriers of defense must fail for an accident to occur.'),('','It lists a probable cause and contributing factors.')],R,size=50)
card('c_adv','NTSB RECOMMENDATIONS',[('','Advice, not orders.'),('','The NTSB cannot order anyone to act.')],'SOURCE: NTSB FINAL REPORT AIR-26-02 · NTSB STATEMENTS',size=56)
card('c_67','DCA MIDAIR COLLISION · JAN 29 2025',[('67','people died: 2 pilots, 2 flight attendants, 60 passengers, 3 Army crew'),('~2048','EST · about half a mile southeast of Reagan National Airport')],R,size=46)
