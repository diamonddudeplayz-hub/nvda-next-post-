import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np

NAVY='#21436b'; SLATE='#6b8cae'; LSLATE='#ccd8e6'; ORANGE='#d9822b'
INK='#1b2536'; GRID='#dde3ec'; MUT='#7a8699'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,
    'axes.edgecolor':'#c9d2df','axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,
    'axes.spines.top':False,'axes.spines.right':False})
W=9.0
def head(fig,title,sub,src):
    fig.text(0.055,0.960,title,fontsize=15.5,fontweight='bold',color=INK,va='top')
    fig.text(0.055,0.898,sub,fontsize=10.8,color=MUT,va='top')
    fig.text(0.055,0.028,src,fontsize=9.5,color=MUT,style='italic')
WB=dict(facecolor='white',edgecolor='none',pad=1.2)

# ---------- 1. Amazon committed spend by year ----------
lab=['Q4 2026','2027','2028','2029','2030','Thereafter']
lease=[2.590,12.448,11.477,12.193,11.385,114.829]
equip=[13.955,63.900,25.220,25.400,28.941,2.224]
x=np.arange(len(lab)); w=0.38
fig,ax=plt.subplots(figsize=(W,5.4),dpi=200)
ax.bar(x-w/2-0.012,equip,w,color=NAVY,label='Equipment (chips and servers)',zorder=3)
ax.bar(x+w/2+0.012,lease,w,color=SLATE,label='Leases not yet commenced (buildings and power)',zorder=3)
for xi,v in zip(x,equip):
    if v>3: ax.annotate(f'${v:.1f}B',(xi-w/2-0.012,v),xytext=(0,4),textcoords='offset points',
                        ha='center',fontsize=10,fontweight='bold',color=NAVY)
ax.annotate(f'${lease[-1]:.1f}B',(x[-1]+w/2+0.012,lease[-1]),xytext=(0,4),textcoords='offset points',
            ha='center',fontsize=10,fontweight='bold',color=SLATE)
ax.annotate('60% drop\nafter 2027',(1.47,46),ha='left',va='center',fontsize=10.5,
            color=NAVY,fontweight='bold',zorder=5,bbox=WB)
ax.set_xticks(x); ax.set_xticklabels(lab); ax.set_ylim(0,128)
ax.set_yticks([0,20,40,60,80,100,120])
ax.set_ylabel('Committed, $ billion')
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'${int(v)}B'))
ax.grid(axis='y',color=GRID,lw=1,zorder=0)
ax.legend(frameon=False,loc='upper left',bbox_to_anchor=(0.12,1.0),fontsize=10.5)
head(fig,'The buildings are signed for a decade. The chips are not.',
     "Amazon's commitments by year. 70% of its lease commitments fall past 2030, against 1.4% of equipment.",
     'Amazon Form 10-Q, quarter ended September 30, 2026, Note 4.')
fig.subplots_adjust(left=0.105,right=0.975,top=0.805,bottom=0.115)
fig.savefig('chart1_amazon_commitments.png',facecolor='white'); plt.close(fig)

# ---------- 2. Revenue break-even ladder ----------
rates=[15,20,22]; base=200.0
vals=[base*(1+r/100)**10/1000 for r in rates]
fig,ax=plt.subplots(figsize=(W,5.2),dpi=200)
ax.axhspan(1.5,2.0,color=LSLATE,zorder=1)
ax.text(0.015,0.805,r'What the build needs by end-2028: \$1.5 to \$2.0 trillion',
        transform=ax.transAxes,fontsize=10.8,color=NAVY,fontweight='bold',zorder=5)
cols=[NAVY,NAVY,ORANGE]
ax.bar(range(3),vals,0.46,color=cols,zorder=3)
for i,v in enumerate(vals):
    ax.annotate(f'${v:.2f}T',(i,v),xytext=(0,6),textcoords='offset points',ha='center',
                fontsize=12.5,fontweight='bold',color=cols[i],zorder=5,bbox=WB)
ax.set_xticks(range(3)); ax.set_xticklabels([f'{r}% a quarter' for r in rates])
ax.annotate('break-even',(2,0.07),ha='center',fontsize=10.5,color='white',fontweight='bold',zorder=5)
ax.set_ylim(0,2.3); ax.set_yticks([0,0.5,1.0,1.5,2.0])
ax.set_ylabel('AI end-user revenue, end-2028')
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'${v:.1f}T'))
ax.grid(axis='y',color=GRID,lw=1,zorder=0)
head(fig,'The build needs 22% a quarter, and gives way fast below it',
     'Where $200B of annualized AI revenue lands by end-2028. The delivered pace has been near 44%.',
     'Base and requirement: Apollo (Torsten Slok). The compounding is my calculation.')
fig.subplots_adjust(left=0.115,right=0.975,top=0.800,bottom=0.115)
fig.savefig('chart2_breakeven.png',facecolor='white'); plt.close(fig)

# ---------- 3. The two damage channels ----------
names=['One-year capex pause','20% capex bust','25% equity drawdown','Bust and 25% bear together']
pts=[0.5,1.1,2.0,3.1]; cols=[SLATE,SLATE,NAVY,ORANGE]
fig,ax=plt.subplots(figsize=(W,4.9),dpi=200)
ax.barh(range(4),pts,0.52,color=cols,zorder=3)
ax.axvline(2.3,color=INK,lw=1.5,ls='--',zorder=2)
ax.set_ylim(3.75,-0.95)
ax.text(2.3,-0.80,'  four-quarter growth, 2.3%',fontsize=10.5,color=INK,fontweight='bold',va='center')
for i,v in enumerate(pts):
    ax.annotate(f'{v:.1f} pts',(v,i),xytext=(7,0),textcoords='offset points',va='center',
                fontsize=11.5,fontweight='bold',color=cols[i],zorder=5,bbox=WB)
ax.set_yticks(range(4)); ax.set_yticklabels(names,fontsize=11.5)
ax.set_xlim(0,3.75); ax.set_xticks([0,0.5,1.0,1.5,2.0,2.5,3.0,3.5])
ax.set_xlabel('Points off US growth')
ax.grid(axis='x',color=GRID,lw=1,zorder=0)
head(fig,'The capex line is not the big number. The stock market is.',
     'Points off US growth by channel. Only the combined case crosses trend growth.',
     'RBC Capital Markets; Atlanta Fed consumption estimate. The chart is mine.')
fig.subplots_adjust(left=0.265,right=0.975,top=0.790,bottom=0.155)
fig.savefig('chart3_channels.png',facecolor='white'); plt.close(fig)

# ---------- 4. Gross vs net capex contribution ----------
fig,ax=plt.subplots(figsize=(W,4.9),dpi=200)
ax.bar([0],[1.6],0.46,color=NAVY,zorder=3)
ax.bar([1],[0.5],0.46,bottom=1.1,color=SLATE,zorder=3)
ax.bar([2],[1.1],0.46,color=ORANGE,zorder=3)
ax.plot([0.23,0.77],[1.6,1.6],color=MUT,lw=1,ls=':',zorder=2)
ax.plot([1.23,1.77],[1.1,1.1],color=MUT,lw=1,ls=':',zorder=2)
for i,(v,t,c) in enumerate([(1.6,'+1.6',NAVY),(1.6,'−0.5',SLATE),(1.1,'+1.1',ORANGE)]):
    ax.annotate(t,(i,v),xytext=(0,6),textcoords='offset points',ha='center',
                fontsize=12.5,fontweight='bold',color=c,zorder=5)
ax.set_xticks(range(3))
ax.set_xticklabels(['Equipment and\ndata-center build','Less net\ncomputer imports','Net contribution\nto growth'],fontsize=11)
ax.set_ylim(0,2.0); ax.set_yticks([0,0.5,1.0,1.5,2.0])
ax.set_ylabel('Points of third-quarter growth')
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{v:.1f}'))
ax.grid(axis='y',color=GRID,lw=1,zorder=0)
head(fig,'A third of the capex contribution leaves on the import line',
     'Imported hardware is subtracted from GDP when it arrives, so the gross figure overstates it.',
     'RBC Capital Markets accounting, third quarter 2026. The chart is mine.')
fig.subplots_adjust(left=0.115,right=0.975,top=0.790,bottom=0.175)
fig.savefig('chart4_gross_net.png',facecolor='white'); plt.close(fig)
print("rendered 4")
