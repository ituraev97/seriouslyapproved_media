# visual plan EP013 (v2: disjoint clip windows, unique crops for reused photos)
OCC={}
CROPS=[None,(0,0,.62,.62),(.38,0,1,.62),(0,.38,.62,1),(.38,.38,1,1),(.2,.2,.8,.8)]
GOOD={'mrod6':[None,(0,0,.62,.62),(.38,0,1,.62),(.2,.2,.8,.8)],'act':[None,(0,0,.62,.62),(0,.38,.62,1)]}
def _p(f,label):
    n=OCC.get(f,0); OCC[f]=n+1; cl=GOOD.get(f,CROPS); c=cl[n%len(cl)]
    return ('photo',f'ph/{f}.jpg',label,c) if c else ('photo',f'ph/{f}.jpg',label)
def C(n,a,lab=None):
    L={'hnn':'NEWS REPORT · HAWAII NEWS NOW','kitv':'NEWS REPORT · KITV','khon':'NEWS REPORT · KHON2','today':'NEWS REPORT · NBC TODAY'}[n.split('_')[0]]
    return ('clip',f'relay/{n}.mp4',a,lab or L)
def S(f,fig): return _p(f,f'NTSB DOCKET · SYSTEMS GROUP FACTUAL REPORT · FIG. {fig}')
def M(f,fig): return _p(f,f'NTSB DOCKET · MATERIALS LAB REPORT 25-040 · FIG. {fig}')
def V(f,fr,extra=''): return _p(f,f'NTSB DOCKET · VIDEO STUDY · FRAME {fr}{extra}')
def D(n): return ('card',n)
def MU(*a): return ('multi',list(a))
PLAN={
'o1':MU(C('hnn_faa1',36),C('kitv_scene1',24),C('hnn_final',18)),
'o2':D('ooc'),'o3':D('ooc'),
'o4':C('hnn_inv',19),
'o5':MU(D('toll'),C('khon_prelim',18),C('hnn_final',12)),
'o6':MU(C('hnn_faa1',77),C('kitv_scene3',54)),
'a1':D('plane'),'a3':C('kitv_scene3',0),'a4':C('kitv_scene1',72),
'i1':MU(D('invest'),S('site',1)),
'w1':MU(D('wx'),C('hnn_faa1',42)),'w2':C('hnn_faa1',50),'w3':C('hnn_faa1',62),
't1':C('kitv_scene2',0),
't3':('3d','recon'),'t4':('3d','recon'),'t5':('3d','recon'),'t6':('3d','recon'),'t7':('3d','recon'),'t8':('3d','recon'),
'v1':V('vf1007b','1007',' · NTSB MODEL OVERLAY'),
'v2':V('vf984','984',' · WIREFRAME MODEL OVERLAY'),
'v3':D('flaps'),
'v4':V('vf1019b','1019',' · NTSB MODEL OVERLAY'),
's1':S('act',8),'s2':D('system'),'s3':S('lfwd',10),'s4':M('mcomp',1),
'r1':MU(S('site',1),S('rwing',2),S('lwing',3)),
'r2':S('engine',4),
'r3':MU(S('act',8),S('motors',9)),
'r4':C('kitv_scene1',30),
'm1':M('mthread',4),
'm2':MU(M('mfrac1','4 (cont.)'),M('mrod6',5)),
'm3':MU(M('mrods',2),M('mlong',6)),
'm4':MU(M('mthread',4),V('vf1019b','1019',' · NTSB MODEL OVERLAY')),
'm5':MU(M('mcable10',10),M('mcable',9)),
'm7':MU(M('mrod6',5),M('mcable',9)),
'm8':MU(S('lfwd',10),S('rout',16)),
'p1':MU(D('flaps'),S('throttle',5)),
'p3':C('hnn_faa3',12),
'k1':S('motors',9),
'k2':MU(S('rfwd',14),S('lfwd',10)),
'k3':D('maint'),
'k4':MU(M('mcable10',10),S('rout',16)),
'k5':MU(S('lfwd',10),S('rfwd',14)),
'k6':MU(S('act',8),C('today',59)),
'k7':MU(S('motors',9),S('act',8)),
'k8':MU(S('act',8),S('rod_end',17)),
'k10':MU(S('rod_end',17),S('motors',9)),
'k11':MU(C('khon_prelim',36),M('mrods',2)),
'f2':MU(S('motors',9),S('rfwd',14)),
'f3':D('fleet'),
'f4':MU(S('rout',16),C('kitv_scene4',0)),
'f6':MU(M('mcable',9),S('rod_end',17)),
'g1':D('faa'),
'g4':MU(C('khon_prelim',27),C('today',70)),
'b2':D('prior'),
'c1':C('hnn_final',30),
'c2':D('cause'),'c3':D('cause'),
'c3b':MU(M('mrods',2),S('lwing',3)),
'c4':MU(S('rod_end',17),M('mrod6',5)),
'd1':D('after'),'d2':C('kitv_scene2',30),
'q1':MU(S('lfwd',10),M('mrod6',5)),
'q2':D('prior'),
'q3':MU(C('kitv_scene3',64),C('kitv_scene4',36)),
'q4':D('end'),
}
