import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import statistics as st
NAVY='#21436b'; SLATE='#6b8cae'; ORANGE='#d9822b'; INK='#1b2536'; GRID='#dde3ec'; MUT='#7a8699'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,
    'axes.edgecolor':'#c9d2df','axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,
    'axes.spines.top':False,'axes.spines.right':False})
yr=[2016,2017,2018,2019,2020,2021,2022,2023,2024,2025,2026]
g =[1249,1267,1266,1402,1776,1792,1795,1952,2405,3484,4425]
# forward (NTM) P/OCF = price_Y / OCFps_{Y+1}; history at avg price, 2026 at today's $139
avgpx=[20.75,20.57,19.41,25.15,41.17,41.86,38.49,45.24,55.17,91.36,139.29]
ocfps_next=[1.22,1.07,1.12,1.70,1.87,1.64,1.66,2.26,4.19,6.33,7.32]
fwd=[p/o for p,o in zip(avgpx,ocfps_next)]
med=st.median(fwd[3:])  # 2019-26
fig,(a1,a2)=plt.subplots(2,1,figsize=(8.4,5.8),dpi=200,sharex=True,gridspec_kw={'height_ratios':[1,1],'hspace':0.2})
a1.fill_between(yr,g,color=ORANGE,alpha=0.16,zorder=1); a1.plot(yr,g,color=ORANGE,lw=3,marker='o',ms=5,zorder=2)
a1.set_ylabel('Avg gold ($/oz)'); a1.set_ylim(0,5600)
a1.annotate(f'${g[0]:,}',(yr[0],g[0]),xytext=(0,10),textcoords='offset points',color=ORANGE,fontweight='bold')
a1.annotate(f'${g[-1]:,}',(yr[-1],g[-1]),xytext=(0,12),textcoords='offset points',color=ORANGE,fontweight='bold',ha='center')
a1.grid(axis='y',color=GRID,lw=1)
a1.set_title("Gold more than tripled. The multiple didn't follow.",fontsize=16,fontweight='bold',loc='left',color=INK,pad=10)
a2.bar(yr,fwd,color=NAVY,width=0.62,zorder=2)
a2.axhline(med,color=SLATE,lw=1.4,ls='--',zorder=1)
a2.annotate(f'~{med:.0f}x, 2019-26 median',(2015.6,28.5),color=SLATE,fontsize=10.5,fontweight='bold',annotation_clip=False)
a2.set_ylabel('Forward P/OCF (NTM)'); a2.set_ylim(0,30)
a2.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}x'))
a2.grid(axis='y',color=GRID,lw=1); a2.set_xticks(yr); a2.set_xticklabels([str(y) for y in yr],fontsize=10)
for yy,pp in zip(yr,fwd): a2.annotate(f'{pp:.0f}x',(yy,pp),xytext=(0,3),textcoords='offset points',ha='center',fontsize=9,color=NAVY)
fig.text(0.09,0.02,"WPM forward (NTM) P/OCF vs average gold, 2016-26; 2026 at today's price. Source: LSEG.",fontsize=9.5,color=MUT,style='italic')
fig.subplots_adjust(left=0.115,right=0.955,top=0.90,bottom=0.11)
fig.savefig('chart_pocf_gold.png',facecolor='white')
print("forward P/OCF:",[round(x,1) for x in fwd],"median %.1f"%med)
