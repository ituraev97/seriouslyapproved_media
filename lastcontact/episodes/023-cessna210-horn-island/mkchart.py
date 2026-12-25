import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.font_manager as fm, os
for f in ['~/.fonts/JBMono-Bold.ttf','~/.fonts/BarlowC-ExtraBold.ttf']: fm.fontManager.addfont(os.path.expanduser(f))
bg='#0a0f15'; W='#eef2f4'; G='#3cff8f'; A='#ffb020'; S='#7e8a96'
def make(out,pts,title,col,ylab,unit,ymax,fmt):
    fig,ax=plt.subplots(figsize=(19.2,10.8),dpi=100,facecolor=bg); ax.set_facecolor(bg)
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    ax.plot(xs,ys,'--',color=col,lw=2.4,alpha=.7); ax.plot(xs,ys,'o',color=col,ms=13)
    for x,y,lab in pts: ax.annotate(f'1438:{x:02d}\n{lab}',(x,y),textcoords='offset points',xytext=(10,12),color=W,fontsize=17,family='DejaVu Sans Mono')
    ax.set_title(title,color=col,fontsize=34,family='Barlow Condensed',loc='left',pad=18)
    ax.set_xlabel('SECONDS AFTER 14:38:00 CST',color=S,fontsize=15); ax.set_ylabel(ylab,color=S,fontsize=15)
    ax.tick_params(colors=S,labelsize=14)
    for sp in ax.spines.values(): sp.set_color('#2a3541')
    ax.grid(color='#1c2631'); ax.set_ylim(*ymax); ax.set_xlim(5,32)
    fig.text(.06,.03,'LAST CONTACT CHART · POINTS ARE "ABOUT" VALUES CALLED OUT IN THE NTSB PRELIMINARY REPORT (CEN27FA053) · LINES BETWEEN POINTS ARE OUR INTERPOLATION, NOT NTSB DATA',color=S,fontsize=12,family='DejaVu Sans Mono')
    fig.subplots_adjust(left=.08,right=.97,top=.88,bottom=.12); fig.savefig(out,facecolor=bg); plt.close(fig)
make('ph/ch_alt.png',[(19,8400,'about 8,400 ft'),(28,6300,'about 6,300 ft')],'ALTITUDE · LAST 9 SECONDS',A,'ALTITUDE, FT MSL (ABOUT)','ft',(5000,9500),None)
make('ph/ch_bank.png',[(10,30,'30°'),(15,60,'60°'),(24,90,'over 90° by :24'),(28,100,'about 100°')],'RIGHT BANK ANGLE',G,'BANK ANGLE, DEGREES (ABOUT)','deg',(0,115),None)
make('ph/ch_vs.png',[(19,10000,'about 10,000 fpm'),(28,23500,'about 23,000–24,000 fpm')],'DESCENT RATE',A,'FEET PER MINUTE (ABOUT)','fpm',(0,27000),None)
