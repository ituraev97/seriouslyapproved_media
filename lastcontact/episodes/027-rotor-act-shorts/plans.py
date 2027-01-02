import subprocess, os
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
BR='NTSB B-ROLL · DCA INVESTIGATION · JAN-FEB 2025'
HR='NTSB INVESTIGATIVE HEARING · JUL 30-AUG 1 2025'
MB='NTSB MEDIA BRIEFING · DCA INVESTIGATION 2025'
SM='NTSB HEARING EXHIBIT · ADS-B IN DISPLAY EXAMPLES'
POOLS={
 'AIR':[('brl4',13,88,BR),('brl5',3,46,BR),('brl7',2,88,BR),('brl6',24,88,BR)],
 'HR':[('hear2_a',2,88,HR),('hear3_a',2,52,HR)],
 'MB':[('mb15',2,88,MB),('mb21',2,88,MB),('mb22',2,88,MB)],
 'SIM':[('hear3_b',2,88,SM)],
}
PTR={}
def take(pool,d):
    st=PTR.setdefault(pool,{'i':0,'t':{}}); cuts=POOLS[pool]
    for _ in range(len(cuts)*2):
        f,t0,t1,lab=cuts[st['i']%len(cuts)]
        fp=f'relay/{f}.mp4'
        D=dur(fp) if os.path.exists(fp) else t1
        t=st['t'].get(f,t0); hi=min(t1,D-0.3)
        st['i']+=1
        if t+d<=hi:
            st['t'][f]=t+d+1.0; return fp,lab,round(t,2)
        st['t'][f]=t0   # wrap
    raise SystemExit(f'no clip room in pool {pool}')
SPEC={
's1':[['c:c_541','AIR'],['HR'],['MB','c:c_541'],['c:c_sign'],['AIR','c:c_sign']],
's2':[['SIM','c:c_59'],['AIR'],['c:c_59','HR'],['MB'],['c:c_20y','AIR']],
's3':[['c:c_outin','AIR'],['MB','c:c_outin'],['HR'],['c:c_sign','AIR']],
's4':[['AIR','c:c_recs'],['c:c_recs'],['c:c_recs','HR'],['MB','c:c_adv'],['c:c_541','AIR']],
't1':[['AIR','c:c_67','AIR'],['c:c_67','MB'],['HR'],['c:c_541','AIR'],['c:c_sign','MB'],['c:c_sign','AIR'],['HR','c:c_adv']],
't2':[['SIM','c:c_outin'],['SIM','AIR'],['c:c_outin','MB'],['c:c_59','SIM'],['c:c_20y','AIR']],
't3':[['c:c_recs','AIR'],['c:c_urgent','MB'],['HR','AIR'],['SIM','c:c_outin'],['c:c_541','MB']],
't4':[['AIR','c:c_route'],['c:c_route','AIR'],['c:c_alt','MB'],['HR','c:c_route']],
't5':[['c:c_17','AIR'],['MB','c:c_17'],['c:c_tower','HR'],['AIR','MB']],
't6':[['c:c_74','HR'],['MB','AIR'],['c:c_74','MB'],['c:c_adv','AIR'],['AIR','c:c_sign']],
}
def plan_for(pid,durs):
    out=[]
    for toks,d in zip(SPEC[pid],durs):
        sd=d/len(toks); sl=[]
        for t in toks:
            if t.startswith('c:'):
                sl.append((1,'img',f'im/{t[2:]}.png',0,'LAST CONTACT CARD · SOURCE: NTSB'))
            else:
                f,lab,off=take(t,sd+0.4); sl.append((1,'clip',f,off,lab))
        out.append(sl)
    return out
