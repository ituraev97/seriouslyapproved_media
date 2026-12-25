NB='NEWS REPORT · '
DV=' · DVIDS · NOT THE ACCIDENT '
GC=NB+'GULF COAST NEWS'; FX=NB+'FOX 10 NEWS'; CB=NB+'CBS NEWS'; WK=NB+'WINK NEWS'; AB=NB+'ABC NEWS'
WX=' · WEATHER GRAPHIC · NOT NECESSARILY THE ACCIDENT TIME'
CGB=' · COURTESY U.S. COAST GUARD SECTOR MOBILE'
PRE={'gcn1_0.mp4':'crop=iw:ih*0.84:0:0,','gcn1_1.mp4':'crop=iw:ih*0.84:0:0,','gcn1_2.mp4':'crop=iw:ih*0.84:0:0,','gcn2_0.mp4':'crop=iw:ih*0.84:0:0,','gcn2_1.mp4':'crop=iw:ih*0.84:0:0,',
 'fox10_0.mp4':'crop=iw:ih*0.68:0:0,','fox10_1.mp4':'crop=iw:ih*0.68:0:0,','cbs_0.mp4':'crop=iw:ih*0.78:0:0,','wink_0.mp4':'crop=iw:ih*0.82:0:0,','wink_1.mp4':'crop=iw:ih*0.82:0:0,','abc_0.mp4':'crop=iw:ih*0.76:0:0,','wlox_prelim.mp4':'crop=iw:ih*0.80:0:0,'}
POOLS={
 'gcn':[('gcn1_0',7,16,GC+' · COURTESY WLOX'),('gcn1_0',37,46,GC+CGB),('gcn1_1',31,40,GC+' · LAKEFRONT AIRPORT'),('gcn1_0',19,28,GC+' · COURTESY WLOX'),('gcn1_1',61,70,GC+CGB),('gcn2_0',7,14,GC+' · COURTESY WLOX'),('gcn2_1',19,25,GC+' · LAKEFRONT AIRPORT'),('gcn1_0',28,36,GC+' · COURTESY WLOX'),('gcn2_1',61,67,GC+' · COURTESY WLOX')],
 'fox':[('fox10_0',25,34,FX),('fox10_0',49,57,FX),('fox10_0',55,63,FX),('fox10_1',7,15,FX),('fox10_1',19,26,FX+' · MAP GRAPHIC'),('fox10_0',79,85,FX+' · MAP GRAPHIC'),('fox10_1',79,87,FX),('fox10_1',1,7,FX)],
 'cbs':[('cbs_0',7,14,CB),('cbs_0',37,42,CB),('cbs_0',49,55,CB+' · MAP GRAPHIC'),('cbs_0',55,61,CB+' · MAP GRAPHIC'),('cbs_0',61,66,CB+' · FLIGHT-TRACK GRAPHIC'),('cbs_0',14,19,CB)],
 'wink':[('wink_0',7,16,WK+CGB),('wink_0',19,29,WK+' · MAP GRAPHIC'),('wink_0',31,37,WK+CGB)],
 'abc':[('abc_0',13,19,AB+' · COURTESY WLOX'),('abc_0',25,31,AB+' · COURTESY WLOX'),('abc_0',19,24,AB+' · FILE PHOTO OF A COAST GUARD VESSEL'),('abc_0',43,48,AB+CGB)],
 'wlox':[('wlox_prelim',31,36,NB+'WLOX'),('gcn2_0',49,57,GC+' · FLIGHT-TRACK GRAPHIC'),('gcn1_1',43,50,GC+' · FLIGHT-TRACK GRAPHIC')],
 'rad':[('gcn1_2',43,50,GC+' · RADAR GRAPHIC'+WX[WX.index(' · NOT'):]),('d828434',1,9,'FILE FOOTAGE · NATIONAL WEATHER SERVICE RADAR DOME'+DV+'EVENT'),('gcn1_2',55,62,GC+' · RADAR GRAPHIC'+WX[WX.index(' · NOT'):]),('d828434',14,21,'FILE FOOTAGE · WEATHER RADAR SITE'+DV+'LOCATION'),('gcn1_2',67,74,GC+' · RADAR GRAPHIC'+WX[WX.index(' · NOT'):])],
 'cg':[('d1033156',1,9,'FILE FOOTAGE · COAST GUARD HELICOPTER, HOUSTON'+DV+'EVENT'),('d1033156',129,138,'FILE FOOTAGE · COAST GUARD AIR STATION'+DV+'EVENT'),('d1033156',145,154,'FILE FOOTAGE · COAST GUARD AIR STATION'+DV+'EVENT'),('d1033156',168,176,'FILE FOOTAGE · COAST GUARD AIR STATION'+DV+'EVENT'),('d1033156',33,41,'FILE FOOTAGE · COAST GUARD HELICOPTER, HOUSTON'+DV+'EVENT')],
}
POOLS['extra']=POOLS['fox']+POOLS['gcn']
