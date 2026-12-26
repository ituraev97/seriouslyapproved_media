import json,os
os.makedirs('meta',exist_ok=True)
SRC="Source: NTSB preliminary report DCA26MA352 (21 Air flight 7598, Boeing 767, Miami, Sept 6 2026). Pictures are NTSB figures and briefings, labelled file footage (DVIDS, U.S. government) that is not the accident airplane or place, and our own cards built from NTSB values. The NTSB has not determined a probable cause. Independent channel, not affiliated with the NTSB, FAA, 21 Air or Amazon. Narration is a synthetic AI voice."
TAGS=["plane crash","NTSB","NTSB preliminary report","Boeing 767","Miami","21 Air","aviation","shorts"]
MU={1:'"Wanderer" by Andrew kn — CC BY 3.0 — https://www.jamendo.com/track/1538246',2:'"Ljosalfheimr III" by Ivan Tregub (BER) — CC BY 3.0 — https://www.jamendo.com/track/1529566',3:'"Ambient Dance" by Alexander Blu — CC BY 3.0 — https://www.jamendo.com/track/1476509',4:'"Ambient" by Alexander Blu — CC BY 3.0 — https://www.jamendo.com/track/1476529'}
Y={
 's1':('Miami 767 for Amazon: "Too Fast," Per the NTSB #shorts','2026-12-26T14:00:00Z',"The first officer's caution, 1 minute 42 seconds before the end of the cockpit recording, per the NTSB preliminary report. Full breakdown on the channel."),
 's2':('Miami 767: The Speed Brakes Stayed Stowed #shorts','2026-12-26T22:30:00Z',"What the NTSB flight data says about the speed brakes and thrust reversers, and what the report does not say. Full breakdown on the channel."),
 's3':('NTSB: Landing Clearance Had No Wind Info (Miami 767) #shorts','2026-12-27T14:00:00Z',"The NTSB says the landing clearance did not include the wind, and cites the FAA order. Full breakdown on the channel."),
 's4':('930 Feet Left: Brakes Released at 120 Knots #shorts','2026-12-27T22:30:00Z',"The last 930 feet of runway 30 in Miami, from the NTSB's flight data numbers. Full breakdown on the channel."),
}
for k,(t,at,d) in Y.items():
    assert len(t)<=100
    json.dump({"channel":"lastcontact","categoryId":"27","defaultLanguage":"en","defaultAudioLanguage":"en-US","madeForKids":False,"containsSyntheticMedia":False,"packaging_ack":True,
      "title":t,"description":d+"\n\n"+SRC+"\n\nMusic: "+MU[int(k[1])]+"\n#planecrash #aviation #NTSB #shorts","tags":TAGS,"publishAt":at,"type":"short"},open(f'meta/{k}.json','w'),indent=1)
    print(k,len(t))
T={
 't1':("The last six minutes on the cockpit recording of the Miami 767 flying for Amazon, per the NTSB's preliminary report. No cause has been determined. #planecrash #aviation #NTSB #aviationtiktok #fyp","2026-12-26T10:00:00"),
 't2':("How much runway was left? The NTSB's flight data numbers for the Miami 767 overrun, from the preliminary report. No cause determined. #planecrash #aviation #NTSB #aviationtiktok #fyp","2026-12-26T15:30:00"),
 't3':("Thunderstorms and a wind shift at Miami before the 767 landed, per the NTSB's preliminary report. No cause determined. #planecrash #aviation #NTSB #aviationtiktok #fyp","2026-12-26T20:00:00"),
 't4':("What the NTSB's preliminary report on the Miami 767 does NOT say. Open questions, not answers. #planecrash #aviation #NTSB #aviationtiktok #fyp","2026-12-27T10:00:00"),
 't5':("What investigators found in the cockpit and wreckage of the Miami 767, as the NTSB's preliminary report describes it. No cause determined. #planecrash #aviation #NTSB #aviationtiktok #fyp","2026-12-27T15:30:00"),
 't6':("Beyond the end of runway 30 in Miami: what the NTSB's preliminary report describes. No cause determined. #planecrash #aviation #NTSB #aviationtiktok #fyp","2026-12-27T20:00:00"),
}
json.dump(T,open('meta/tiktok.json','w'),indent=1)
