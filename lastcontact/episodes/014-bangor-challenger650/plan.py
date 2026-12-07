# visual plan EP014 (CEN26FA098). pools resolved in mkseg.
NT='NTSB PRELIMINARY REPORT CEN26FA098 · '
def P(f,fig,crop=None,extra=''):
    lab=NT+fig+extra
    return ('photo',f'ph/{f}.jpg',lab,crop) if crop else ('photo',f'ph/{f}.jpg',lab)
def FDR(c=None): return P('fdr','FIG. 1 · FLIGHT DATA RECORDER PARAMETERS',c)
def DEB(c=None): return P('debris','FIG. 3 · DEBRIS AREAS',c)
def SCR(c=None): return P('scrape','FIG. 2 · RUNWAY SCRAPE MARKS',c)
def D(n): return ('card',n)
def MU(*a): return ('multi',list(a))
def R(a,b,cam): return ('3d','roll',a,b,cam)
de=('pool','de'); sn=('pool','sn'); pl=('pool','pl'); sb=('pool','sb'); pr=('pool','pr')
HOLD=('3d','hold'); TOP=('3d','top'); FIN=('3d','final')
PLAN={
'o1':pl,'o2':D('toll'),'o3':MU(FDR((0,0,1,.4)),FDR((.55,0,1,1))),
'o4':MU(pr,sn,pl),'o5':MU(HOLD,sn),
'a1':D('plane'),'a2':D('plane'),'a3':sn,'a4':pl,'a5':MU(D('plane'),de),
'b1':TOP,
'w1':MU(D('wx'),sn),'w2':sn,'w3':pl,'w4':pr,
'd1':de,'d2':de,'d2b':de,'d2c':de,'d2d':sb,'d3':de,'d4':de,
'e1':sb,'e2':MU(D('deice'),de),'e3':MU(D('deice'),de),'e4':de,'e5':D('clock'),
'h1':P('snowtab','FIG. 4 · SNOWFALL INTENSITY TABLE'),
'h2':P('snowtab','FIG. 4 · SNOWFALL INTENSITY TABLE',(.55,.0,1,.7)),
'h3':P('holdtab','FIG. 5 · HOLDOVER TIME TABLE'),
'h4':P('holdtab','FIG. 5 · HOLDOVER TIME TABLE',(.5,.5,1,1)),
't1':MU(D('clock'),pl),'t2':pr,'t3':pr,'t4':MU(pr,HOLD),'t5':MU(D('cvr'),pl),'t6':MU(HOLD,pr),'t7':D('clock'),
'k1':MU(R(0,5,'c1'),FDR((0,.62,1,1))),
'k2':R(5,13,'c1'),
'k3':R(13,21,'c2'),
'k4':MU(R(21,24.5,'c3'),FDR((0,.62,1,1))),
'k5':MU(R(24.5,27.5,'c3'),FDR((0,.3,1,.65))),
'k6':R(27.5,28.5,'c3'),
'k7':MU(R(28.5,29.5,'c3'),FDR((0,0,1,.4))),
'k8':FDR((0,.3,1,.65)),
'k9':R(29.5,30.5,'c4'),
'k10':MU(FDR((.35,.3,1,.7)),R(30.5,31.8,'c4')),
'k11':R(31.8,33,'c4'),
'k12':FIN,'k13':TOP,
'f1':MU(FDR((.5,.35,1,.85)),FDR()),
'f2':DEB(),
'f3':MU(SCR(),SCR((0,0,.62,.8)),SCR((.3,.2,1,1))),
'f4':DEB((0,0,.55,1)),'f5':MU(DEB((.45,0,1,1)),DEB((.15,.1,.75,.9))),
'f6':MU(DEB((.3,.2,.7,.8)),pr),'f7':MU(DEB((.0,.3,.6,1)),DEB((.5,0,1,.7))),
'r1':pr,'r2':pr,
'i1':pr,'i3':MU(P('hdr','NTSB.GOV',None,''),pr),'i4':P('hdr','NTSB.GOV'),
'q1':pl,'q2':MU(sn,D('q')),'q3':D('q'),'q5':MU(D('q'),de),'z1':D('status'),
}
