import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

NAVY='#21436b'; SLATE='#6b8cae'; ORANGE='#d9822b'; INK='#1b2536'; GRID='#dde3ec'; MUT='#7a8699'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,
    'axes.edgecolor':'#c9d2df','axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,
    'axes.spines.top':False,'axes.spines.right':False})

# ---------- Chart 1: decoupling, indexed to 100 ----------
dates=['Mar','May','Aug','Oct','Nov 13','Nov 27']
wpm=[128.75,130.07,131.86,129.58,131.45,131.02]
gold=[4818,4492,4350,4105,3880,3651]
wi=[x/wpm[0]*100 for x in wpm]
gi=[x/gold[0]*100 for x in gold]
fig,ax=plt.subplots(figsize=(8.0,4.6),dpi=200)
x=list(range(len(dates)))
ax.plot(x,wi,color=NAVY,lw=3,marker='o',ms=6,label='WPM',zorder=3)
ax.plot(x,gi,color=ORANGE,lw=3,marker='o',ms=6,label='Gold',zorder=3)
ax.set_xticks(x); ax.set_xticklabels(dates)
ax.set_ylim(70,108); ax.set_ylabel('Indexed to 100 (Mar 18, 2026)')
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}'))
ax.grid(axis='y',color=GRID,lw=1)
ax.annotate(f'WPM  {wi[-1]:.0f}',(x[-1],wi[-1]),xytext=(8,0),textcoords='offset points',va='center',color=NAVY,fontweight='bold')
ax.annotate(f'Gold  {gi[-1]:.0f}',(x[-1],gi[-1]),xytext=(8,0),textcoords='offset points',va='center',color=ORANGE,fontweight='bold')
ax.set_xlim(-0.3,len(dates)+0.4)
ax.set_title('WPM barely moved while gold fell 24%',fontsize=16,fontweight='bold',loc='left',color=INK,pad=10)
fig.text(0.115,0.02,'Price indexed to Mar 18, 2026 = 100. Source: LSEG.',fontsize=10,color=MUT,style='italic')
fig.subplots_adjust(left=0.115,right=0.92,top=0.88,bottom=0.16)
fig.savefig('chart_decouple.png',facecolor='white'); plt.close(fig)

# ---------- Chart 2: gold tripled, multiple didn't (two panels) ----------
yr=[2016,2017,2018,2019,2020,2021,2022,2023,2024,2025,2026]
g=[1249,1267,1266,1402,1776,1792,1795,1952,2405,3484,4371]
pocf=[15.7,16.9,18.1,22.5,24.2,22.3,23.4,27.3,24.4,21.8,20.6]
fig,(a1,a2)=plt.subplots(2,1,figsize=(8.4,5.6),dpi=200,sharex=True,gridspec_kw={'height_ratios':[1,1],'hspace':0.18})
a1.fill_between(yr,g,color=ORANGE,alpha=0.18,zorder=1)
a1.plot(yr,g,color=ORANGE,lw=3,marker='o',ms=5,zorder=2)
a1.set_ylabel('Avg gold ($/oz)')
a1.annotate(f'${g[-1]:,}',(yr[-1],g[-1]),xytext=(-6,-18),textcoords='offset points',color=ORANGE,fontweight='bold',ha='right')
a1.annotate(f'${g[0]:,}',(yr[0],g[0]),xytext=(2,8),textcoords='offset points',color=ORANGE,fontweight='bold')
a1.grid(axis='y',color=GRID,lw=1); a1.set_ylim(0,5200)
a1.set_title('Gold tripled. The multiple barely moved.',fontsize=16,fontweight='bold',loc='left',color=INK,pad=10)
a2.bar(yr,pocf,color=NAVY,width=0.64,zorder=2)
a2.axhline(23,color=SLATE,lw=1.5,ls='--',zorder=1)
a2.annotate('~23x median',(2016,23),xytext=(0,5),textcoords='offset points',color=SLATE,fontsize=10,fontweight='bold')
a2.set_ylabel('P/OCF (current year)'); a2.set_ylim(0,32)
a2.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}x'))
a2.grid(axis='y',color=GRID,lw=1)
a2.set_xticks(yr); a2.set_xticklabels([str(y) for y in yr],fontsize=10)
for yy,pp in zip(yr,pocf):
    a2.annotate(f'{pp:.0f}',(yy,pp),xytext=(0,3),textcoords='offset points',ha='center',fontsize=9,color=NAVY)
fig.text(0.115,0.02,"WPM current-year P/OCF vs average gold, 2016-2026. Source: LSEG, author's calc.",fontsize=10,color=MUT,style='italic')
fig.subplots_adjust(left=0.115,right=0.955,top=0.90,bottom=0.12)
fig.savefig('chart_pocf_gold.png',facecolor='white'); plt.close(fig)
print('charts done')
