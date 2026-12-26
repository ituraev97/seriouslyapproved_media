import subprocess
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
DOC='NTSB PRELIMINARY REPORT DCA26MA352'
CAT={
 'NB':[('relay/ntsb1_a.mp4','NTSB MEDIA BRIEFING · MIAMI',0),('relay/ntsb2_a.mp4','NTSB MEDIA BRIEFING · MIAMI',0),
       ('relay/wsvn_a.mp4','NTSB BRIEFING · VIA WSVN-TV',28),('relay/katu_a.mp4','NTSB BRIEFING · VIA KATU NEWS',0),('relay/fox_a.mp4','NTSB BRIEFING · VIA FOX NEWS',0)],
 'LAND':[('dv/d1028234.mp4','FILE FOOTAGE · USAF C-146A, NOT THE ACCIDENT AIRPLANE · DVIDS',0)],
 'KC':[('dv/kc46_720.mp4','FILE FOOTAGE · USAF KC-46A (767-BASED), NOT THE ACCIDENT AIRPLANE · DVIDS',0)],
 'TWR':[('dv/atc1_720.mp4','FILE FOOTAGE · USAF CONTROL TOWER, NOT MIAMI · DVIDS',0),('dv/d830582.mp4','FILE FOOTAGE · USAF AIRFIELD OPERATIONS, NOT MIAMI · DVIDS',12),('dv/atc1_720.mp4','FILE FOOTAGE · USAF CONTROL TOWER, NOT MIAMI · DVIDS',46),('dv/d830582.mp4','FILE FOOTAGE · USAF AIRFIELD OPERATIONS, NOT MIAMI · DVIDS',36)],
 'ARFF':[('dv/d1031821.mp4','FILE FOOTAGE · ARFF TRAINING, NOT MIAMI · DVIDS',0),('dv/d1032703.mp4','FILE FOOTAGE · ARFF TRAINING, NOT MIAMI · DVIDS',0)],
 'CARGO':[('dv/d1014296.mp4','FILE FOOTAGE · USAF C-17 CARGO OPS, NOT THE ACCIDENT AIRPLANE OR PLACE · DVIDS',0),('dv/d1033524.mp4','FILE FOOTAGE · USAF AIRLIFT, NOT THE ACCIDENT AIRPLANE OR PLACE · DVIDS',60)],
 'K135':[('dv/d1010722.mp4','FILE FOOTAGE · USAF KC-135 AT AN AIRFIELD, NOT MIAMI · DVIDS',0)],
 'RWY':[('dv/d977015.mp4','FILE FOOTAGE · MARINE AIRFIELD WORK, NOT MIAMI · DVIDS',60),('dv/d1010722.mp4','FILE FOOTAGE · USAF KC-135 AT AN AIRFIELD, NOT MIAMI · DVIDS',60)],
}
cur={}; used={}
def take(cat,d):
    i=used.get(cat,0); used[cat]=i+1
    lst=CAT[cat]; f,lab,start=lst[i%len(lst)]
    key=(f,start); off=cur.get(key,start)
    D=dur(f)
    if off+d+0.5>D or (cat=='TWR' and off>start+8): off=start if start+d+0.5<=D else 0
    cur[key]=off+d+3
    return f,lab,off
DOCS={'cvrAll':'TABLE 1 · CVR EVENTS','cvrA':'TABLE 1 · CVR EVENTS','cvrB':'TABLE 1 · CVR EVENTS, FINAL 2 MINUTES','fig1':'FIGURE 1','fig3':'FIGURE 3 · FAA AIRPORT DIAGRAM FOR MIA',
 'fig1z':'FIGURE 1 · POINT WHERE THE AIRPLANE STOPPED','wxm':'METEOROLOGY','fdr5':'FIGURE 5 · FDR DATA, 1352:25 TO END','fdr4':'FIGURE 4 · FDR DATA, 1350 TO END','cockpit':'FIGURE 7 · COCKPIT CENTER AISLE STAND','hdr':'SUMMARY','fdrtxt':'FLIGHT DATA RECORDER','wx':'METEOROLOGICAL AND ATC INFORMATION','p1':'HISTORY OF FLIGHT','wreck':'WRECKAGE EXAMINATION'}
# plan spec per piece: per line list of tokens: 'doc:name' or CAT name; weights equal. 
SPEC={
's1':[['c:c_speed'],['NB'],['doc:cvrAll'],['LAND'],['c:c_end'],['KC']],
's2':[['doc:fdr5'],['NB'],['doc:cockpit'],['c:c_levers'],['c:c_speeds'],['NB']],
's3':[['c:c_wind'],['TWR'],['doc:wxm'],['TWR'],['NB']],
's4':[['c:c_run'],['NB'],['doc:fdrtxt'],['c:c_speeds'],['LAND'],['NB']],
't1':[['doc:cvrAll'],['NB'],['TWR'],['c:c_speed'],['NB'],['KC'],['c:c_callouts'],['RWY'],['LAND'],['c:c_end'],['K135'],['NB']],
't2':[['doc:fig3'],['KC'],['c:c_speeds'],['doc:fdr5'],['c:c_run'],['RWY'],['doc:fdrtxt'],['LAND'],['NB'],['NB']],
't3':[['NB'],['doc:wxm'],['TWR'],['c:c_wind'],['NB'],['doc:fig3'],['CARGO'],['TWR'],['NB']],
't4':[['NB'],['c:c_ns1'],['TWR'],['c:c_ns2'],['doc:fdr4'],['K135'],['doc:hdr'],['NB'],['doc:p1'],['NB']],
't5':[['NB'],['doc:fdr5'],['doc:cockpit'],['c:c_levers'],['doc:wreck'],['KC'],['RWY'],['NB'],['doc:fdrtxt'],['CARGO'],['NB']],
't6':[['doc:fig1'],['c:c_beyond'],['RWY'],['doc:fig1z'],['NB'],['doc:hdr'],['doc:fdr4'],['ARFF'],['ARFF']],
}
def plan_for(pid,durs):
    out=[]
    for toks,d in zip(SPEC[pid],durs):
        sd=d/len(toks); sl=[]
        for t in toks:
            if t.startswith('c:'):
                sl.append((1,'img',f'im/{t[2:]}.png',0,'LAST CONTACT CARD · SOURCE: NTSB PRELIMINARY REPORT'))
            elif t.startswith('doc:'):
                k=t[4:]; sl.append((1,'doc',f'im/{k}.png',0,f'{DOC} · {DOCS[k]}' if len(DOC+DOCS[k])<60 else DOC))
            else:
                f,lab,off=take(t,sd+0.4); sl.append((1,'clip',f,round(off,2),lab))
        out.append(sl)
    return out
