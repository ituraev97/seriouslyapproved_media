# visual plan EP017 (NTSB WPR25FA088 + AIR-25-07). Each line -> [(weight, spec), ...]
FR='NTSB WPR25FA088 FINAL REPORT · '
AR='NTSB AIR-25-07 · '
DK='NTSB DOCKET WPR25FA088 · '
def P(f,lab,crop=None,w=1): return (w,('photo','ph/'+f+'.jpg',lab,crop) if crop else ('photo','ph/'+f+'.jpg',lab))
def C(n,w=1): return (w,('card',n))
def T(s,w=1): return (w,('3d',s))
def Q(p,w=1): return (w,('pool',p))
L1=FR+'FIG. 1 · EXCERPTS OF CVR AUDIO OVER FLIGHT PATH LOCATION'
L2=FR+'FIG. 2 · VIDEO EXCERPTS SHOWING THE LEFT LANDING GEAR ASKEW, RELATIVE TO A PAST FLIGHT, WHILE ON APPROACH TO THE RUNWAY (CROP)'
L3=FR+'FIG. 3 · ADS-B DERIVED SPEEDS AND VIDEO EXCERPTS SHOWING THE AIRPLANE AT TOUCHDOWN'
L4=FR+'FIG. 4 · VIDEO EXCERPTS SHOWING THE LANDING ROLLOUT TO IMPACT'
L5=FR+'FIG. 5 · MAIN LANDING GEAR STRUT SHOWING HOW THE AFT TRUNNION PIN SHOULD BE SECURED'
L6=FR+'FIG. 6 · LEFT MAIN LANDING GEAR AT THE ACCIDENT SITE'
L7=FR+'FIG. 7 · LEFT MAIN LANDING GEAR AFT TRUNNION CASTING AT THE ACCIDENT SITE WITH RETAINING BOLT INSTALLED'
L8=FR+'FIG. 8 · LEFT MAIN LANDING GEAR AFT TRUNNION PIN'
A2=AR+'FIG. 2 · LEFT MAIN LANDING GEAR AT THE ACCIDENT SITE WITH INSET DIAGRAM (INSET: BOMBARDIER)'
A4=AR+'FIG. 4 · ACCIDENT PARTS COMPOSITED INTO A SCHEMATIC VIEW OF THE LEFT MAIN LANDING GEAR'
A5=AR+'FIG. 5 · LEFT MAIN LANDING GEAR AFT TRUNNION PIN'
A6=AR+'FIG. 6 · AFT TRUNNION CASTING AT THE ACCIDENT SITE WITH WHITE LINES INDICATING THE RETAINING BOLT AND STRIKER BRACKET'
A7=AR+'FIG. 7 · AFT TRUNNION PIN AND CASTING, RETAINING BOLT SECURED THROUGH THE LATTER BUT NOT THE FORMER'
A8=AR+'FIG. 8 · CROSS-SECTIONAL ILLUSTRATION OF INSECURELY ATTACHED LANDING GEAR'
DP=DK+'AIRWORTHINESS GROUP FACTUAL REPORT PHOTO'
PL={
'o1':[P('fig2_golf_video_stills',L2,(0.02,0.41,0.66,0.81),.16),T('open',.84)],
'o2':[T('roll2')],
'o3':[C('toll',.6),P('fig4_rollout',L4,None,.4)],
'o4':[P('final_p1',FR+'FIRST PAGE',(0,0,1,.36),.5),P('air_p1',AR+'FIRST PAGE',(0,.1,1,.55),.5)],
'o5':[C('title')],
'a1':[Q('c21',.3),C('plane',.45),Q('c21',.25)],
'a2':[Q('c21',.5),C('flight',.5)],
'a3':[C('flight',.5),Q('c21',.5)],
'b1':[P('fig1_cvr_audio_path',L1,None,.5),P('fig1_cvr_audio_path',L1,(0,.0,.55,.6),.5)],
'b2':[C('cvr1',.6),P('fig1_cvr_audio_path',L1,(.45,.2,1,1),.4)],
'b4':[P('fig1_cvr_audio_path',L1,(.4,.0,1,.7),.3),C('cvr1',.7)],
'b5':[C('cvr2',.7),P('d_gear_position_indicator',DP,None,.3)],
'b6':[C('cvr2',.55),Q('c21',.45)],
'c1':[P('fig2_golf_video_stills',L2,(0.02,0.41,0.66,0.81))],
'c2':[P('fig2_golf_video_stills',L2,(0,.82,.5,1),.5),P('fig2_golf_video_stills',L2,(.5,.82,1,1),.5)],
'c3':[P('fig2_golf_video_stills',L2,(0.71,0.47,0.97,0.80))],
'c4':[P('fig2_golf_video_stills',L2,(0.02,0.41,0.66,0.81),.5),P('fig2_golf_video_stills',L2,(0.1,.82,.9,1),.5)],
'd1':[T('final')],
'd2':[T('roll')],
'd3':[T('top',.6),P('fig3_adsb_touchdown',L3,(0.3,0.3,1,0.95),.4)],
'd4':[P('fig4_rollout',L4,(0,.45,.65,1),.4),P('fig4_rollout',L4,(.3,.4,1,1),.35),T('end',.25)],
'd5':[C('twenty')],
'd6':[P('fig4_rollout',L4,(0,0,.6,.6),.5),P('fig3_adsb_touchdown',L3,(0,.15,.55,1),.5)],
'e1':[P('a_fig3_rollout',AR+'FIG. 3 · VIDEO EXCERPTS SHOWING THE LANDING ROLLOUT TO IMPACT',(.2,.3,1,1))],
'e2':[Q('arff',.4),C('resp',.6)],
'e3':[Q('arff',.6),C('resp',.4)],
'e4':[Q('arff',.5),C('resp',.5)],
'f1':[P('fig6_gear_site',L6,None,.35),P('d_gear_on_ramp',DP,None,.35),P('a_fig2_gear_site',A2,None,.3)],
'f2':[P('fig5_gear_diagram',L5,None,.5),P('d_wheelwell_gear_trunnion_area',DP,None,.5)],
'f3':[C('gear',.6),P('fig5_gear_diagram',L5,(.4,0,1,1),.4)],
'f4':[C('gear')],
'f5':[C('gear',.6),P('d_aft_trunnion_pin_in_fitting',DP,None,.4)],
'f6':[P('d_pin_shims_grease_hole',DP)],
'g1':[C('gear',.45),P('a_fig5_trunnion_pin_grease',A5,None,.3),P('fig8_pin_grease',L8,None,.25)],
'g3':[Q('mx',1)],
'h1':[Q('t1',.45),P('d_left_main_gear_wing_wellside',DP,None,.55)],
'h2':[Q('ndi',.5),Q('gear',.5)],
'h3':[P('a_fig8_cross_section',A8,None,.5),P('fig5_gear_diagram',L5,(0,0,.6,1),.5)],
'h4':[P('d_cross_section_diagram',DK+'CROSS-SECTION ILLUSTRATION',None,.5),P('a_fig7_pin_vs_casting',A7,None,.5)],
'h5':[P('d_aft_pin_in_wheelwell_spar7',DP,None,.5),P('d_wheelwell_gear_trunnion_area',DP,(0,.2,.8,.9),.5)],
'i1':[C('hist',.7),Q('gear',.3)],
'i2':[Q('mx',.5),C('hist',.5)],
'i3':[P('d_pin_shims_grease_hole',DP,(0,0,1,.8),.5),P('a_fig5_trunnion_pin_grease',A5,(0,.3,1,1),.5)],
'i4':[Q('mx',.6),C('hist',.4)],
'i5':[P('d_casting_bore_rust_a',DP,None,.5),P('d_casting_bore_rust_striker',DP,None,.5)],
'j1':[Q('mx',1)],
'j3':[C('logs',.45),P('d_gear_position_indicator',DP,None,.25),C('logs',.3)],
'j4':[P('d_gear_position_indicator',DP,(0,0,1,.8))],
'k1':[C('prior',.5),Q('gear',.5)],
'k2':[C('prior',.4),Q('gear',.6)],
'k3':[C('prior',.4),Q('ndi',.6)],
'k4':[C('prior',.5),Q('mx',.5)],
'k5':[C('prior',.5),P('fig7_trunnion_casting',L7,None,.5)],
'l1':[C('cause')],
'l2':[C('find')],
'l3':[P('a_fig4_parts_schematic',A4,None,.5),P('d_gear_wheel_aftpart_on_ground',DP,None,.5)],
'm1':[P('air_p1',AR+'FIRST PAGE',(0,.1,1,.55),.6),C('recs1',.4)],
'm2':[C('recs1',.6),Q('mx',.4)],
'm4':[P('air_p1',AR+'FIRST PAGE',(0,.45,1,1),.4),C('recs1',.6)],
'm5':[C('quote',.7),P('a_fig8_cross_section',A8,(0,.1,.7,.9),.3)],
'm6':[C('num',.6),P('tbl_service_bulletins',FR+'TABLE · LEARJET MODELS AND BOMBARDIER SERVICE BULLETINS',None,.4)],
'n1':[C('recs2',.55),P('tbl_service_bulletins',FR+'TABLE · LEARJET MODELS AND BOMBARDIER SERVICE BULLETINS',None,.45)],
'n2':[C('recs2',.5),Q('mx',.5)],
'o6':[C('status',.5),P('final_p1',FR+'FIRST PAGE',(0,0,1,.36),.5)],
'o7':[P('d_aft_pin_in_wheelwell_spar7',DP,None,.3),P('d_pin_shims_grease_hole',DP,None,.3),P('fig3_adsb_touchdown',L3,None,.4)],
'o8':[Q('c21',.4),Q('gear',.3),Q('mx',.3)],
'o9':[C('end')],
}
LB={'c21':'FILE FOOTAGE · C-21A (USAF LEARJET 35 VARIANT) · DVIDS','arff':'FILE FOOTAGE · AIRPORT FIRE AND RESCUE TRAINING · DVIDS','gear':'FILE FOOTAGE · LANDING GEAR MAINTENANCE (USAF KC-135 / NAVY F/A-18) · DVIDS',
 'mx':'FILE FOOTAGE · AIRCRAFT MAINTENANCE · DVIDS','ndi':'FILE FOOTAGE · NONDESTRUCTIVE INSPECTION OF A WHEEL COMPONENT · DVIDS','t1':'FILE FOOTAGE · T-1A JET LANDING (SMALL USAF JET) · DVIDS'}
POOLS={
 'c21':[('dvids/987371.mp4',4,60,LB['c21']),('dvids/987371.mp4',72,128,LB['c21']),('dvids/987371.mp4',142,205,LB['c21'])],
 'arff':[('dvids/1031821.mp4',6,150,LB['arff']),('dvids/964816.mp4',6,150,LB['arff']),('dvids/1012337.mp4',104,200,LB['arff'])],
 'gear':[('dvids/934065.mp4',8,255,LB['gear']),('dvids/898816.mp4',1,36,LB['gear']),('dvids/1028299.mp4',2,66,'FILE FOOTAGE · HANGAR MAINTENANCE (NAVY) · DVIDS')],
 'mx':[('dvids/1027176.mp4',14,330,'FILE FOOTAGE · FLIGHTLINE AND HANGAR MAINTENANCE (USAF C-130H) · DVIDS'),('dvids/965593.mp4',5,125,'FILE FOOTAGE · AIRCRAFT ENGINE MAINTENANCE · DVIDS'),('dvids/911041.mp4',3,70,'FILE FOOTAGE · HYDRAULICS SHOP · DVIDS')],
 'ndi':[('dvids/1029359.mp4',5,138,LB['ndi'])],
 't1':[('dvids/672930.mp4',3,22,LB['t1']),('dvids/672930.mp4',22,114,'FILE FOOTAGE · T-1A JET TAXI AND MARSHALLING (SMALL USAF JET) · DVIDS')],
}
