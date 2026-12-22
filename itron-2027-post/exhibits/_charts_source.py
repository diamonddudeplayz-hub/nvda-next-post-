import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd, numpy as np

NAVY='#21436b'; SLATE='#6b8cae'; LSLATE='#ccd8e6'; ORANGE='#d9822b'
INK='#1b2536'; GRID='#dde3ec'; MUT='#7a8699'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,
    'axes.edgecolor':'#c9d2df','axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,
    'axes.spines.top':False,'axes.spines.right':False})
W=9.0
WB=dict(facecolor='white',edgecolor='none',pad=1.2)
def head(fig,title,sub,src):
    fig.text(0.055,0.960,title,fontsize=15.5,fontweight='bold',color=INK,va='top')
    fig.text(0.055,0.905,sub,fontsize=10.8,color=MUT,va='top')
    fig.text(0.055,0.025,src,fontsize=9.5,color=MUT,style='italic')

# ---------- 1. Margin up, multiple down (TTM, since Q3 2023) ----------
D='../../itron-financials/data/'
v=pd.read_csv(D+'valuation_quarterly.csv'); i=pd.read_csv(D+'income_statement_quarterly.csv')
m=v.merge(i[['date','ttm_gm']],on='date'); m=m[m.date>='2023-09-30'].reset_index(drop=True)
q=[f"Q{(int(d[5:7])-1)//3+1}'{d[2:4]}" for d in m.date]
gm=(m.ttm_gm*100).tolist(); mult=m.ev_ebitda_ttm.tolist()
# current point: Dec 21, 2026 close $100.95, 44.4M diluted shares, net debt $737M, TTM adj EBITDA $402.1M
q_now=q+['Dec 21']; mult_now=mult+[(100.95*44.4+737)/402.1]
fig,(a1,a2)=plt.subplots(2,1,figsize=(W,6.4),dpi=200,sharex=True,gridspec_kw={'hspace':0.18})
x=np.arange(len(q)); xn=np.arange(len(q_now))
a1.plot(x,gm,color=NAVY,lw=2.4,marker='o',ms=5,zorder=3)
for xi,val in [(0,gm[0]),(len(x)-1,gm[-1])]:
    a1.annotate(f'{val:.1f}%',(xi,val),xytext=(0,8),textcoords='offset points',ha='center',fontsize=10.5,fontweight='bold',color=NAVY,bbox=WB)
a1.set_ylim(29,44); a1.set_ylabel('gross margin, TTM',color=NAVY)
a1.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{v:.0f}%')); a1.grid(axis='y',color=GRID,lw=1,zorder=0)
a2.plot(x,mult,color=ORANGE,lw=2.4,marker='o',ms=5,zorder=3)
a2.plot([x[-1],xn[-1]],[mult[-1],mult_now[-1]],color=ORANGE,lw=1.6,ls='--',marker='o',ms=5,zorder=3)
for xi,val in [(0,mult[0]),(len(x)-1,mult[-1]),(len(xn)-1,mult_now[-1])]:
    a2.annotate(f'{val:.1f}x',(xi,val),xytext=(0,8) if xi!=len(x)-1 else (0,-16),textcoords='offset points',ha='center',fontsize=10.5,fontweight='bold',color=ORANGE,bbox=WB)
a2.set_ylim(9,20); a2.set_ylabel('EV/EBITDA, TTM',color=ORANGE)
a2.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{v:.0f}x')); a2.grid(axis='y',color=GRID,lw=1,zorder=0)
a2.set_xticks(xn); a2.set_xticklabels(q_now,fontsize=10)
head(fig,'The margin went up. The multiple went down.',
     'Trailing gross margin rose nine points since late 2023 while trailing EV/EBITDA fell from 16x to about 13x.',
     'LSEG Company Fundamentals (reported gross margin, TTM EV/EBITDA at quarter-ends); Dec 21 at the $100.95 close.')
fig.subplots_adjust(left=0.105,right=0.975,top=0.84,bottom=0.10)
fig.savefig('chart1_margin_vs_multiple.png',facecolor='white'); plt.close(fig)

# ---------- 2. Consensus gives a point back ----------
lab=["Q1'24","Q2'24","Q3'24","Q4'24","Q1'25","Q2'25","Q3'25","Q4'25","Q1'26","Q2'26","Q3'26","Q4'26E","FY27E"]
val=[34.0,34.6,34.1,34.2,35.8,36.9,37.7,40.5,40.7,41.4,41.3,40.1,40.3]
fig,ax=plt.subplots(figsize=(W,5.3),dpi=200)
xa=np.arange(11); xc=np.array([11.6,12.6])
ax.plot(xa,val[:11],color=NAVY,lw=2.4,marker='o',ms=6,zorder=3)
ax.plot([xa[-1],xc[0]],[val[10],val[11]],color=ORANGE,lw=1.4,ls=':',zorder=2)
ax.plot(xc,val[11:],color=ORANGE,lw=2.4,marker='o',ms=7,zorder=3)
for xi,vv in zip(xa,val[:11]):
    if xi in (0,3,6,7,9,10):
        off=(0,-17) if xi in (9,10) else (0,9)
        ax.annotate(f'{vv:.1f}%',(xi,vv),xytext=off,textcoords='offset points',ha='center',fontsize=10,fontweight='bold',color=NAVY,bbox=WB,zorder=6)
for xi,vv in zip(xc,val[11:]):
    ax.annotate(f'{vv:.1f}%',(xi,vv),xytext=(0,-18),textcoords='offset points',ha='center',fontsize=10,fontweight='bold',color=ORANGE,bbox=WB,zorder=6)
ax.text(12.1,37.6,'consensus',ha='center',fontsize=10.5,color=ORANGE,fontweight='bold')
ax.axhline(41.3,color=INK,lw=1.3,ls='--',zorder=1)
ax.text(-0.3,41.65,"41.3%: consensus's own 2027 segment revenue at this year's segment margins",fontsize=10,color=INK,fontweight='bold',zorder=5)
ax.axvline(11.3,color='#c9d2df',lw=1,zorder=1)
ax.set_xticks(list(xa)+list(xc)); ax.set_xticklabels(lab,fontsize=9.6)
ax.set_xlim(-0.5,13.1); ax.set_ylim(33,43); ax.set_ylabel('adjusted gross margin')
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{v:.0f}%'))
ax.grid(axis='y',color=GRID,lw=1,zorder=0)
head(fig,'The Street has the margin giving a point back',
     'Itron adjusted gross margin by quarter, against the LSEG consensus mean for Q4 2026 and full-year 2027.',
     'Itron earnings releases, Q1 2024 to Q3 2026; LSEG consensus, December 4, 2026. Dashed line: author\u2019s calculation.')
fig.subplots_adjust(left=0.095,right=0.98,top=0.82,bottom=0.10)
fig.savefig('chart2_consensus_margin.png',facecolor='white'); plt.close(fig)
print('charts done')
