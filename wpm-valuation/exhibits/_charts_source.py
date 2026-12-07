import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.ticker import FuncFormatter
import openpyxl, datetime as dt

NAVY='#21436b'; SLATE='#6b8cae'; ORANGE='#d9822b'; INK='#1b2536'; GRID='#dde3ec'; MUT='#7a8699'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,
    'axes.edgecolor':'#c9d2df','axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,
    'axes.spines.top':False,'axes.spines.right':False})

def load(f):
    wb=openpyxl.load_workbook(f,read_only=True,data_only=True); ws=wb[wb.sheetnames[0]]; d={}
    for i,row in enumerate(ws.iter_rows(values_only=True)):
        if i<2: continue
        date,val=row[0],row[1]
        if isinstance(date,dt.datetime) and isinstance(val,(int,float)) and val>0: d[date.date()]=val
    return d
w=load('/root/.claude/uploads/9d25e9ca-dde7-59e4-85e3-b2f6fb6cae47/bccbc941-Wpm_1y.xlsx')
g=load('/root/.claude/uploads/9d25e9ca-dde7-59e4-85e3-b2f6fb6cae47/bfd72e9b-Gold_1y.xlsx')

# ---------- Chart 1: WPM vs gold indexed to Jan 2026 = 100 (daily) ----------
dates=sorted(d for d in set(w)&set(g) if d.year==2026)
w0=w[dates[0]]; g0=g[dates[0]]
wi=[w[d]/w0*100 for d in dates]; gi=[g[d]/g0*100 for d in dates]
fig,ax=plt.subplots(figsize=(8.2,4.7),dpi=200)
ax.axhline(100,color=GRID,lw=1,zorder=0)
ax.plot(dates,gi,color=ORANGE,lw=2.4,zorder=2,label='Gold')
ax.plot(dates,wi,color=NAVY,lw=2.4,zorder=3,label='WPM')
ax.set_ylabel('Indexed to Jan 2026 = 100')
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}'))
ax.grid(axis='y',color=GRID,lw=1)
ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1,3,5,7,9,11]))
ax.xaxis.set_major_formatter(mdates.DateFormatter('%b'))
ax.set_xlim(dates[0]-dt.timedelta(days=3),dates[-1]+dt.timedelta(days=16))
ax.annotate(f'WPM  +{wi[-1]-100:.0f}%',(dates[-1],wi[-1]),xytext=(8,0),textcoords='offset points',va='center',color=NAVY,fontweight='bold')
ax.annotate(f'Gold  {gi[-1]-100:.0f}%',(dates[-1],gi[-1]),xytext=(8,0),textcoords='offset points',va='center',color=ORANGE,fontweight='bold')
ax.set_title('Gold fell 12% this year. WPM rose 18%.',fontsize=16,fontweight='bold',loc='left',color=INK,pad=10)
fig.text(0.115,0.02,'WPM and COMEX gold, daily, indexed to the first trading day of 2026 = 100. Source: LSEG.',fontsize=9.5,color=MUT,style='italic')
fig.subplots_adjust(left=0.10,right=0.865,top=0.89,bottom=0.15)
fig.savefig('chart_decouple.png',facecolor='white'); plt.close(fig)

# ---------- Chart 2: gold tripled, multiple didn't ----------
yr=[2016,2017,2018,2019,2020,2021,2022,2023,2024,2025,2026]
gg=[1249,1267,1266,1402,1776,1792,1795,1952,2405,3484,4425]  # 2026 avg updated to verified $4,425
pocf=[15.7,16.9,18.1,22.5,24.2,22.3,23.4,27.3,24.4,21.8,20.6]
fig,(a1,a2)=plt.subplots(2,1,figsize=(8.4,5.8),dpi=200,sharex=True,gridspec_kw={'height_ratios':[1,1],'hspace':0.2})
a1.fill_between(yr,gg,color=ORANGE,alpha=0.16,zorder=1)
a1.plot(yr,gg,color=ORANGE,lw=3,marker='o',ms=5,zorder=2)
a1.set_ylabel('Avg gold ($/oz)'); a1.set_ylim(0,5600)
a1.annotate(f'${gg[0]:,}',(yr[0],gg[0]),xytext=(0,10),textcoords='offset points',color=ORANGE,fontweight='bold',ha='left')
a1.annotate(f'${gg[-1]:,}',(yr[-1],gg[-1]),xytext=(0,12),textcoords='offset points',color=ORANGE,fontweight='bold',ha='center')
a1.grid(axis='y',color=GRID,lw=1)
a1.set_title('Gold more than tripled. The multiple barely moved.',fontsize=16,fontweight='bold',loc='left',color=INK,pad=10)
a2.bar(yr,pocf,color=NAVY,width=0.62,zorder=2)
a2.axhline(23,color=SLATE,lw=1.4,ls='--',zorder=1)
a2.annotate('~23x, 2019-26 median',(2015.6,28.5),color=SLATE,fontsize=10.5,fontweight='bold',annotation_clip=False)
a2.set_ylabel('P/OCF (current year)'); a2.set_ylim(0,33)
a2.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}x'))
a2.grid(axis='y',color=GRID,lw=1)
a2.set_xticks(yr); a2.set_xticklabels([str(y) for y in yr],fontsize=10)
for yy,pp in zip(yr,pocf):
    a2.annotate(f'{pp:.0f}x',(yy,pp),xytext=(0,3),textcoords='offset points',ha='center',fontsize=9,color=NAVY)
fig.text(0.09,0.02,"Current-year P/OCF vs average gold, 2016-26 (post's 19x is forward, NTM). Source: LSEG.",fontsize=9.5,color=MUT,style='italic')
fig.subplots_adjust(left=0.115,right=0.955,top=0.90,bottom=0.11)
fig.savefig('chart_pocf_gold.png',facecolor='white'); plt.close(fig)
print(f"indexed: WPM 100->{wi[-1]:.0f}, gold 100->{gi[-1]:.0f}; start {dates[0]} end {dates[-1]}")
