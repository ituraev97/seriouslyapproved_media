import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.font_manager as fm
import os
for f in ['~/.fonts/JBMono-Bold.ttf','~/.fonts/BarlowC-ExtraBold.ttf']: fm.fontManager.addfont(os.path.expanduser(f))
def s(h,m,sec): return h*3600+m*60+sec
bg='#0a0f15'; W='#eef2f4'; G='#3cff8f'; A='#ffb020'; S='#7e8a96'
def panel(ax,pts,title,col,notes):
    xs=[(s(*p[0])-s(*pts[0][0]))/60 for p in pts]; ys=[p[1] for p in pts]
    ax.set_facecolor(bg)
    ax.plot(xs,ys,'--',color=col,lw=2.2,alpha=.7); ax.plot(xs,ys,'o',color=col,ms=11)
    for (t,y,lab),x in zip(pts,xs):
        ax.annotate(f'{t[0]:02d}{t[1]:02d}:{t[2]:02d}\nabout {y:,} ft',(x,y),textcoords='offset points',xytext=(8,10),color=W,fontsize=15,family='JetBrains Mono' if False else 'DejaVu Sans Mono')
    ax.set_title(title,color=col,fontsize=26,family='Barlow Condensed',loc='left',pad=18)
    ax.set_xlabel('MINUTES AFTER FIRST POINT SHOWN',color=S,fontsize=14); ax.set_ylabel('ALTITUDE, FT MSL (APPROXIMATE REPORT CALLOUTS)',color=S,fontsize=14)
    ax.tick_params(colors=S,labelsize=13)
    for sp in ax.spines.values(): sp.set_color('#2a3541')
    ax.grid(color='#1c2631'); ax.set_ylim(0,max(ys)*1.2); ax.set_xlim(-0.3,max(xs)*1.12)
def make(out,pts,title,col):
    fig,ax=plt.subplots(figsize=(19.2,10.8),dpi=100,facecolor=bg); panel(ax,pts,title,col,None)
    fig.text(.06,.03,'LAST CONTACT CHART · POINTS ARE ADS-B CALLOUTS FROM THE NTSB PRELIMINARY REPORT (WPR26FA309) · ADS-B CONTACT WAS LOST FOR PERIODS · LINES BETWEEN POINTS ARE OUR INTERPOLATION, NOT NTSB DATA',color=S,fontsize=12,family='DejaVu Sans Mono')
    fig.subplots_adjust(left=.08,right=.97,top=.88,bottom=.12); fig.savefig(out,facecolor=bg); plt.close(fig)
p1=[((11,4,31),4400,''),((11,7,31),2100,''),((11,10,13),1025,''),((11,11,40),425,'')]
make('ph/prof1.png',p1,'FIRST APPROACH · REPORTED ALTITUDE POINTS',A)
p2=[((11,30,4),3925,''),((11,35,56),4425,''),((11,38,15),2850,''),((11,41,14),2400,''),((11,43,18),1000,''),((11,43,51),600,'')]
make('ph/prof2.png',p2,'SECOND APPROACH · REPORTED ALTITUDE POINTS',G)
