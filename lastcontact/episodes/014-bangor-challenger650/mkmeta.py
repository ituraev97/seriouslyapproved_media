import json,re
E='/home/claude/lcp/lastcontact/episodes/014-bangor-challenger650'
cr=[]; 
for l in open('/home/claude/av/mia/snd/credits.txt'):
    l=l.strip()
    if l.startswith('"') and l not in cr: cr.append(l)
T={d['id']:d for d in json.load(open('/home/claude/av/mia/timing.json'))}
def ts(i): s=int(T[i]['start']); return f'{s//60}:{s%60:02d}'
ch=[('o1','The 33 seconds of recorded data'),('a1','The flight and the airplane'),('b1','Bangor Airport and the weather'),('d1','De-icing and anti-icing explained'),('e1','The de-ice pad timeline'),('h1','The holdover guidance'),('t1','Taxi and takeoff clearance'),('k1','The takeoff: flight data recorder'),('f1','What investigators documented'),('r1','Response and investigation'),('q1','What is still unknown')]
chap='\n'.join(f'{ts(i) if i!="o1" else "0:00"} {n}' for i,n in ch)
desc=f"""On January 25, 2026, a Bombardier Challenger 650 crashed during takeoff from Bangor International Airport, Maine. All six people on board died. This video walks through what the NTSB preliminary report (CEN26FA098, published March 6, 2026) says: the flight, the weather, the de-icing and anti-icing timeline, the holdover guidance, the cockpit voice recorder summary, the flight data recorder numbers, and the physical evidence.

The 33 seconds run from the first engine power increase (7:43:57 p.m. EST) to the end of the recorded flight data, per NTSB times (our arithmetic). This is a preliminary report. The NTSB has NOT announced a probable cause, and this video does not state or imply one. Everything stated comes from the NTSB and is attributed to the NTSB; where we do our own arithmetic, we say so. This channel is independent and is not affiliated with the NTSB, the FAA, the airport or any other party.

CHAPTERS
{chap}

SOURCES
NTSB preliminary report, investigation CEN26FA098 (published March 6, 2026): NTSB CAROL, https://carol.ntsb.gov (search the case number CEN26FA098)
FAA holdover time guidelines (as cited in the report): https://www.faa.gov

FOOTAGE AND GRAPHICS
NTSB report figures (U.S. government works), labeled on screen. File footage from the U.S. Air National Guard and U.S. Air Force via DVIDS (public domain) is NOT the accident airplane or airport and is labeled on screen. Local news clips credited on screen (WMTW, KHOU 11), short excerpts used for commentary. The takeoff scene is an illustrative 3D animation; the model is not the accident airplane, positions between reported data points are interpolated. Aerial imagery: USGS The National Map. Sky: Poly Haven (CC0). No names or images of victims, crew or the operator.
3D model: Cl604 by manilov.ap (Sketchfab), CC BY 4.0, https://sketchfab.com/3d-models/cl604-b13966d135794180bcef9f7e6d593c60

MUSIC AND SOUND (CC BY)
"""+'\n'.join(cr)+"""
Narration: synthetic AI voice.

#planecrash #aviation #NTSB #aircrashinvestigation #aviationsafety"""
meta={"channel":"lastcontact","title":"The Final 33 Seconds of Flight Recorder Data: Bangor Challenger 650 Crash","description":desc,
"tags":["NTSB","Bangor","Bangor Maine","Challenger 650","plane crash","NTSB preliminary report","CEN26FA098","de-icing","holdover time","flight data recorder","aviation","air crash investigation"],
"categoryId":"27","publishAt":"2026-12-07T19:00:00Z","type":"long","containsSyntheticMedia":False,
"comment":"Which detail in the NTSB preliminary report stood out to you most, and why? Music and sound credits are in the description (CC BY).",
"voice":"Chatterbox Turbo lc","duration":"15:29","scheduled":"2026-12-07 14:00 ET"}
json.dump(meta,open(E+'/meta.json','w'),indent=1,ensure_ascii=False); print(len(desc),chap)
