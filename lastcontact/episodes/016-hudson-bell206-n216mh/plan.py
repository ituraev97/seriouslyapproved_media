# visual plan EP016 (NTSB AIR-26-07)
NT='NTSB AIR-26-07 · '
def P(f,lab,crop=None): return ('photo',f'ph/{f}.jpg',NT+lab,crop) if crop else ('photo',f'ph/{f}.jpg',NT+lab)
def D(n): return ('card',n)
def MU(*a): return ('multi',list(a))
def C3(k): return ('3d',k)
def B(): return ('pool','broll')
def N(): return ('pool','news')
F={'fig1':P('fig1','FIG. 1 · ADS-B FLIGHT TRACK, TAKEOFF TO ACCIDENT LOCATION'),
'fig2':P('fig2','FIG. 2 · FLIGHTPATH, FINAL MINUTE (GEOMETRIC ALTITUDES)'),
'fig3':P('fig3','FIG. 3 · FAA CHART OF THE HUDSON RIVER AREA'),
'fig4':P('fig4','FIG. 4 · ENHANCED SURVEILLANCE VIDEO STILLS, FLIGHT AND BREAKUP'),
'fig6':P('fig6','FIG. 6 · MAIN ROTOR BLADE LAYOUT (NTSB ILLUSTRATION)'),
'fig7':P('fig7','FIG. 7 · MAIN ROTOR BLADE SECTION CUTS (NTSB ILLUSTRATION)'),
'fig8':P('fig8','FIG. 8 · OVERHEAD PANEL, PULSELITE SWITCH MISSING'),
'fig9':P('fig9','FIG. 9 · PULSELITE FLASHING, VIDEO FROM A PREVIOUS FLIGHT THAT DAY'),
'fig12':P('fig12','FIG. 12 · RADAR MOSAIC AT 15:15, ACCIDENT SITE MARKED'),
'fig13':P('fig13','FIG. 13 · LOCATIONS OF THE WRECKAGE AND ROOFTOP DEBRIS'),
'fig15':P('fig15','FIG. 15 · CABIN ROOF BEAM ASSEMBLY, SEPARATED STRUCTURE'),
'fig16':P('fig16','FIG. 16 · ROOF BEAM, TRANSMISSION AND MAIN ROTOR, SEPARATED TOGETHER'),
'fig17':P('fig17','FIG. 17 · FORWARD PORTION OF THE TAIL BOOM'),
'fig18':P('fig18','FIG. 18 · THE RECOVERED TAIL BOOM'),
'fig20':P('fig20','FIG. 20 · TEAR IN TAIL BOOM AND TAIL ROTOR BLADE DAMAGE'),
'fig21':P('fig21','FIG. 21 · RED MAIN ROTOR BLADE'),
'fig22':P('fig22','FIG. 22 · PARTIAL SEPARATION OF THE RED BLADE'),
'fig24':P('fig24','FIG. 24 · 9-INCH DENT IN THE RED BLADE LEADING EDGE ABRASION STRIP'),
'fig25':P('fig25','FIG. 25 · RED BLADE DAMAGE WHERE THE TIP SEPARATED'),
'fig26':P('fig26','FIG. 26 · BLUE MAIN ROTOR BLADE'),
'fig27':P('fig27','FIG. 27 · DAMAGE TO THE BLUE BLADE'),
'fig36':P('fig36','FIG. 36 · REPORTED ROTORCRAFT BIRD STRIKES, EASA OCCURRENCE DATABASE'),
'fig38':P('fig38','FIG. 38 · VALIDATED BIRD EVIDENCE SAMPLE LOCATIONS'),
'fig39':P('fig39','FIG. 39 · BIRD REMAINS ON THE WRECKAGE, GULL WING FOUND ON A ROOFTOP'),
'fig40':P('fig40','FIG. 40 · BRANT GOOSE SIGHTINGS AROUND THE FLIGHTPATH, APRIL 2025'),
'fig41':P('fig41','FIG. 41 · CANADA GOOSE SIGHTINGS AROUND THE FLIGHTPATH'),
'fig42':P('fig42','FIG. 42 · GREAT BLACK-BACKED GULL SIGHTINGS AROUND THE FLIGHTPATH'),
'fig47':P('fig47','FIG. 46 · REPORTED U.S. ROTORCRAFT STRIKES BY BIRD BODY MASS (FAA DATA)'),
'fig48':P('fig48','FIG. 47 · CIVIL ROTORCRAFT DESTROYED OR SUBSTANTIALLY DAMAGED AFTER BIRD STRIKES'),
'fig49':P('fig49','FIG. 48 · CALCULATED IMPACT ENERGY OF A BIRD STRIKE ON A BELL 206L-4 MAIN ROTOR BLADE'),
'fig53':P('fig53','FIG. 52 · HOW A BLADE-TIP IMPACT CAN PROPAGATE DAMAGE (NTSB ILLUSTRATION)'),
'fig54':P('fig54','FIG. 53 · ILLUSTRATION OF INTERNAL DAMAGE PROPAGATION (NTSB)'),
'fig56':P('fig56','FIG. 55 · CALCULATED BIRD-STRIKE IMPACT ENERGY, CANADA AND BRANT GOOSE BODY MASSES'),
'fig57':P('fig57','FIG. 56 · KDIX LOW-ANGLE (0.5 DEG) BASE REFLECTIVITY SCAN AT 15:18 (NWS)'),
'cover':('photo','ph/cover.jpg','NTSB.GOV · AVIATION INVESTIGATION REPORT AIR-26-07')}
def f(k,crop=None):
    v=list(F[k]); 
    if crop: v=v[:3]+[crop]
    return tuple(v)
PLAN={
'o1':('pool','radar'),'o2':MU(C3('cruise'),('3d','end')),'o3':B(),'o4':f('cover'),'o5':D('case'),
'a1':MU(f('fig3'),f('fig1')),'a2':MU(f('fig1',(.0,.0,.6,1)),f('fig1',(.4,0,1,1))),'a3':MU(D('clock'),f('fig2',(0,0,1,.5))),'a4':MU(f('fig1',(.2,.1,.8,.9)),B()),'a5':MU(D('clock'),f('fig2',(0,.45,1,1))),'a6':MU(f('fig2'),D('clock')),
'b1':MU(f('fig4'),f('fig4',(0,0,1,.5)),f('fig4',(0,.5,1,1))),'b2':MU(B(),f('fig4',(.3,.3,1,1))),'b3':MU(B(),N()),'b4':MU(f('fig4'),B()),
'c1':MU(f('fig13'),f('fig13',(0,0,.6,.7)),B()),'c2':MU(f('fig13',(.3,0,1,.8)),B(),f('fig13')),'c3':MU(f('fig13',(0,.2,.7,1)),N()),'c4':MU(f('fig15'),f('fig16'),B()),'c5':MU(f('fig18'),f('fig17'),f('fig20')),
'd1':B(),'d2':MU(B(),B(),B()),'d3':MU(B(),B()),'d4':MU(f('fig6'),f('fig7'),B()),
'e1':MU(f('fig21'),f('fig22'),f('fig21',(0,.3,.7,1))),'e2':MU(f('fig24'),f('fig25'),f('fig24',(.2,0,1,.7))),'e3':MU(f('fig26'),f('fig27'),B()),'e4':MU(f('fig53'),f('fig54'),f('fig53',(0,0,1,.5))),
'f1':MU(N(),B()),'f2':MU(f('fig38'),N(),f('fig38',(.1,.1,.9,.8))),'f3':MU(f('fig39'),N(),f('fig39',(0,0,.5,1))),'f4':MU(D('birds'),f('fig39',(.5,0,1,1)),f('fig38')),'f5':MU(D('birds'),f('fig25'),B()),
'g1':MU(f('fig56'),f('fig49'),f('fig56',(0,0,1,.6))),'g2':MU(D('birds'),B()),'g3':MU(D('rule'),B()),'g4':MU(D('rule'),f('fig49',(.2,0,1,.8))),
'h1':MU(D('rule'),B()),'h2':MU(f('fig53',(0,.4,1,1)),f('fig54',(0,0,1,.6)),B()),'h3':MU(f('fig47'),B(),f('fig36')),'h4':MU(D('stat'),f('fig47',(0,0,1,.5))),'h5':MU(D('stat'),f('fig47',(0,.5,1,1)),f('fig48')),
'i1':MU(f('fig36'),B()),'i2':MU(B(),f('fig48',(0,.5,1,1))),
'j1':MU(B(),f('fig12')),'j2':MU(f('fig12'),f('fig57'),f('fig12',(.2,.1,.8,.9))),'j3':MU(f('fig57'),f('fig57',(.3,.2,1,.9)),B()),'j4':MU(f('fig40'),f('fig41'),f('fig42')),'j5':MU(B(),f('fig40',(.1,.1,.9,.9)),B()),
'k1':MU(f('fig8'),f('fig8',(0,0,1,.5)),f('fig9')),'k2':MU(f('fig9'),f('fig9',(0,0,1,.5)),B()),
'l1':MU(B(),B()),'l2':MU(B(),B(),B()),'l3':MU(B(),N()),'l4':MU(B(),B()),
'm1':MU(f('fig12'),B()),
'n1':D('cause'),'n2':D('cause'),'o10':D('recs'),'o11':D('recs'),'o12':MU(B(),B(),B()),
'p1':MU(B(),B()),'q1':D('unk'),'q2':D('unk'),'q3':MU(B(),D('end')),'z1':D('end'),
}
