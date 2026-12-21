#!/usr/bin/env python3
"""GOOGL post exhibits, in Darren's house style (ported from macro-2028/exhibits).
Reads the repo's xlsx (malformed-styles LSEG Workspace exports) via a raw-XML parser.
Run: python3 -I googl/exhibits/googl_charts.py   (from repo root)"""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import Rectangle
import numpy as np, zipfile, re, datetime, os
from xml.etree import ElementTree as ET

HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(os.path.join(HERE,'..','..'))
def R(p): return os.path.join(ROOT,p)

# ---- palette + helpers (Darren's style) ----
NAVY='#21436b'; SLATE='#6b8cae'; LSLATE='#ccd8e6'; ORANGE='#d9822b'
INK='#1b2536'; GRID='#dde3ec'; MUT='#7a8699'
HEADROW='#2d5280'; BAND='#eef2f8'; SUB='#bccbde'; PEACH='#fbead8'; TORANGE='#b8670f'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':INK,
    'axes.edgecolor':'#c9d2df','axes.labelcolor':INK,'xtick.color':INK,'ytick.color':INK,
    'axes.spines.top':False,'axes.spines.right':False,'text.parse_math':False})
W=9.0; WB=dict(facecolor='white',edgecolor='none',pad=1.2)
def head(fig,title,sub,src):
    fig.text(0.055,0.960,title,fontsize=15.5,fontweight='bold',color=INK,va='top')
    fig.text(0.055,0.898,sub,fontsize=10.8,color=MUT,va='top')
    fig.text(0.055,0.028,src,fontsize=9.5,color=MUT,style='italic')

# ---- raw-XML xlsx reader (LSEG exports have broken styles.xml) ----
NS='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
def _col(c):
    n=0
    for ch in c:
        if ch.isalpha(): n=n*26+(ord(ch.upper())-64)
    return n
def grid(path):
    z=zipfile.ZipFile(R(path)); ss=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        for si in ET.fromstring(z.read('xl/sharedStrings.xml')):
            ss.append(''.join(t.text or '' for t in si.iter(NS+'t')))
    sh=sorted(n for n in z.namelist() if re.match(r'xl/worksheets/sheet\d+\.xml$',n))[0]
    g={}
    for row in ET.fromstring(z.read(sh)).find(NS+'sheetData').findall(NS+'row'):
        for c in row.findall(NS+'c'):
            m=re.match(r'([A-Z]+)(\d+)',c.get('r')); v=c.find(NS+'v'); t=c.get('t'); isv=c.find(NS+'is')
            if t=='s' and v is not None: val=ss[int(v.text)]
            elif v is not None: val=v.text
            elif isv is not None: val=''.join(tt.text or '' for tt in isv.iter(NS+'t'))
            else: val=None
            g[(int(m.group(2)),_col(m.group(1)))]=val
    return g
def price_series(path):
    g=grid(path); rows=[]
    for r in range(3,4000):
        d=g.get((r,1)); p=g.get((r,2))
        if d is None or p is None: continue
        try: rows.append((datetime.date.fromisoformat(str(d)[:10]),float(p)))
        except: pass
    rows.sort(); return [x[0] for x in rows],[x[1] for x in rows]
def cds_series(path):
    g=grid(path); ncol=max(c for (_,c) in g); rows=[]
    for r in range(3,4000):
        d=g.get((r,1)); sp=g.get((r,ncol))  # bid/par spread is the last column
        if d is None or sp is None: continue
        try: rows.append((datetime.date.fromisoformat(str(d)[:10]),float(sp)))
        except: pass
    rows.sort(); return [x[0] for x in rows],[x[1] for x in rows]

OUT=HERE
# ======================================================================
# 1. The de-rate: forward EBITDA estimate UP, EV/EBITDA multiple DOWN
#    (NTM EBITDA implied from EV and the published NTM EV/EBITDA at each date)
# ======================================================================
D=datetime.date
dts=[D(2025,9,30),D(2025,12,31),D(2026,3,31),D(2026,6,30),D(2026,9,30),D(2026,11,5),D(2026,12,16)]
evx=[15.1,18.2,15.7,17.8,15.6,11.9,10.3]         # forward EV/EBITDA
ebd=[190,205,218,240,264,283,306]                # forward EBITDA, $B
fig,(axa,axb)=plt.subplots(2,1,figsize=(W,6.1),dpi=200,sharex=True,
                           gridspec_kw={'height_ratios':[1,1],'hspace':0.16})
# top panel: forward EBITDA estimate (rising)
axa.plot(dts,ebd,color=NAVY,lw=2.5,marker='o',ms=5.5,zorder=4)
axa.set_ylabel('forward EBITDA',color=NAVY); axa.set_ylim(160,330)
axa.set_yticks([200,250,300]); axa.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'${int(v)}B'))
axa.grid(axis='y',color=GRID,lw=1,zorder=0)
axa.annotate(f'${ebd[-1]}B',(dts[-1],ebd[-1]),xytext=(-4,10),textcoords='offset points',ha='right',
            fontsize=10.5,fontweight='bold',color=NAVY,zorder=6,bbox=WB)
# bottom panel: forward EV/EBITDA multiple (falling)
axb.plot(dts,evx,color=ORANGE,lw=2.5,marker='o',ms=5.5,zorder=5)
axb.set_ylabel('forward EV/EBITDA',color=TORANGE); axb.set_ylim(8,20)
axb.set_yticks([10,14,18]); axb.tick_params(axis='y',colors=TORANGE)
axb.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}x'))
axb.grid(axis='y',color=GRID,lw=1,zorder=0)
axb.annotate('18x',(dts[1],evx[1]),xytext=(0,9),textcoords='offset points',ha='center',
             fontsize=10.2,fontweight='bold',color=TORANGE,zorder=6,bbox=WB)
axb.annotate('~10x',(dts[-1],evx[-1]),xytext=(-4,11),textcoords='offset points',ha='right',
             fontsize=10.2,fontweight='bold',color=TORANGE,zorder=6,bbox=WB)
head(fig,'The estimate rose. The multiple fell.',
     'Forward EBITDA kept climbing while the EV/EBITDA multiple fell from 18x to about 10x.',
     'LSEG forward EBITDA and EV/EBITDA at quarter-ends; current at the Dec 16, 2026 close.')
fig.align_ylabels([axa,axb])
fig.subplots_adjust(left=0.105,right=0.965,top=0.80,bottom=0.125)
fig.savefig(os.path.join(OUT,'chart1_derate.png'),facecolor='white'); plt.close(fig)

# ======================================================================
# 2. CDS: all widened, levels never met  (log scale)
# ======================================================================
gd,gv=cds_series('goog_cds_dec.xlsx'); od,ov=cds_series('oracle_cds_dec.xlsx'); cd,cv=cds_series('coreweave_cds_dec.xlsx')
def _clip(ds,vs,s): z=[(d,v) for d,v in zip(ds,vs) if d>=s]; return [d for d,_ in z],[v for _,v in z]
gd,gv=_clip(gd,gv,datetime.date(2026,7,1)); od,ov=_clip(od,ov,datetime.date(2026,7,1)); cd,cv=_clip(cd,cv,datetime.date(2026,7,1))
CSTART=max(gd[0],od[0],cd[0])    # true common start: the first date all three actually have data
gd,gv=_clip(gd,gv,CSTART); od,ov=_clip(od,ov,CSTART); cd,cv=_clip(cd,cv,CSTART)
fig,ax=plt.subplots(figsize=(W,5.4),dpi=200)
ax.plot(cd,cv,color=ORANGE,lw=2.0,zorder=4)
ax.plot(od,ov,color=SLATE,lw=2.0,zorder=3)
ax.plot(gd,gv,color=NAVY,lw=2.0,zorder=3)
ax.set_yscale('log'); ax.set_ylim(45,1600)
ax.set_yticks([50,100,200,400,800,1600])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}'))
ax.set_ylabel('5-year CDS spread, basis points (log)')
ax.grid(axis='y',color=GRID,lw=1,zorder=0,which='major')
for d,v,c,nm in [(cd,cv,ORANGE,f'CoreWeave  {cv[-1]:.0f}'),(od,ov,SLATE,f'Oracle  {ov[-1]:.0f}'),(gd,gv,NAVY,f'Google  {gv[-1]:.0f}')]:
    ax.annotate(nm,(d[-1],v[-1]),xytext=(6,0),textcoords='offset points',va='center',
                fontsize=10.5,fontweight='bold',color=c,zorder=6)
ax.set_xlim(CSTART,cd[-1]+datetime.timedelta(days=42))
head(fig,'They all widened. The levels never met.',
     'Cost to insure five-year debt, basis points, same window for all three. The baseline level is the signal.',
     'LSEG CDS, Jul–Dec 2026 (Google and CoreWeave bid spread, Oracle par mid).')
fig.subplots_adjust(left=0.095,right=0.86,top=0.805,bottom=0.12)
fig.savefig(os.path.join(OUT,'chart2_cds.png'),facecolor='white'); plt.close(fig)

# ======================================================================
# 3. Quarterly scoreboard: core softens, Cloud inflects
# ======================================================================
q=['Q4\'25','Q1\'26','Q2\'26','Q3\'26']
svc=[41.9,45.3,41.8,40.7]; cld=[30.1,32.9,35.6,36.2]; srch=[17,19,17,12]
x=np.arange(4)
fig,ax=plt.subplots(figsize=(W,5.4),dpi=200)
ax.plot(x,svc,color=NAVY,lw=2.4,marker='o',ms=6.5,zorder=5,label='Google Services op margin')
ax.plot(x,cld,color=ORANGE,lw=2.4,marker='o',ms=6.5,zorder=5,label='Google Cloud op margin')
for xi,v in zip(x,svc): ax.annotate(f'{v}%',(xi,v),xytext=(0,9),textcoords='offset points',ha='center',fontsize=10.2,fontweight='bold',color=NAVY,zorder=6,bbox=WB)
for xi,v in zip(x,cld): ax.annotate(f'{v}%',(xi,v),xytext=(0,-17),textcoords='offset points',ha='center',fontsize=10.2,fontweight='bold',color=TORANGE,zorder=6,bbox=WB)
ax.set_ylim(27,50); ax.set_yticks([30,35,40,45])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}%'))
ax.set_ylabel('operating margin')
ax.grid(axis='y',color=GRID,lw=1,zorder=0)
ax.set_xticks(x); ax.set_xticklabels(q); ax.set_xlim(-0.4,3.4)
tr=ax.get_xaxis_transform()
for xi,s in zip(x,srch):
    ax.text(xi,-0.085,f'Search +{s}%',transform=tr,ha='center',va='top',fontsize=9.8,color=MUT)
ax.legend(frameon=False,loc='upper right',bbox_to_anchor=(1.0,1.0),fontsize=10.5)
head(fig,'The core softened. The second engine inflected.',
     'Google Services operating margin rolled off its Q1 peak as Search slowed; Cloud margin climbed every quarter.',
     'Alphabet quarterly earnings releases, Q4 2025 to Q3 2026.')
fig.subplots_adjust(left=0.085,right=0.975,top=0.805,bottom=0.17)
fig.savefig(os.path.join(OUT,'chart3_scoreboard.png'),facecolor='white'); plt.close(fig)

# ======================================================================
# 4. OCF vs capex vs FCF: the desert, then the inflection
# ======================================================================
yr=['2025A','2026E','2027E','2028E','2029E','2030E']
ocf=[164.7,196.5,276.6,363.6,444.5,525.0]
fcf=[73.3,-20.0,-60.7,-32.0,64.4,140.6]
capex=[o-f for o,f in zip(ocf,fcf)]
x=np.arange(6); w=0.40
fig,ax=plt.subplots(figsize=(W,5.4),dpi=200)
ax.bar(x-w/2-0.01,ocf,w,color=NAVY,label='Operating cash flow',zorder=3)
ax.bar(x+w/2+0.01,capex,w,color=SLATE,label='Capex',zorder=3)
ax.plot(x,fcf,color=ORANGE,lw=2.2,marker='o',ms=6,label='Free cash flow',zorder=5)
ax.axhline(0,color=INK,lw=1)
for xi,v in zip(x,fcf):
    ax.annotate(f'{v:+.0f}',(xi,v),xytext=(0,-14 if v<0 else 8),textcoords='offset points',
                ha='center',fontsize=9.6,fontweight='bold',color=TORANGE,zorder=6,bbox=WB)
ax.set_ylim(-120,560); ax.set_yticks([-100,0,100,200,300,400,500])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'${int(v)}B'))
ax.set_xticks(x); ax.set_xticklabels(yr)
ax.grid(axis='y',color=GRID,lw=1,zorder=0)
ax.legend(frameon=False,loc='upper left',bbox_to_anchor=(0.0,1.0),fontsize=10)
head(fig,'Free cash flow goes to a desert, then comes back',
     'Operating cash flow keeps rising while capex front-loads. Consensus has FCF turning positive again in 2029.',
     'LSEG consensus, refreshed Dec 17, 2026. Capex shown as operating cash flow minus free cash flow.')
fig.subplots_adjust(left=0.095,right=0.975,top=0.805,bottom=0.12)
fig.savefig(os.path.join(OUT,'chart4_ocf_capex_fcf.png'),facecolor='white'); plt.close(fig)

# ======================================================================
# 5. Google came down to the market: GOOG vs S&P forward P/E
# ======================================================================
import csv
_rows=list(csv.reader(open(R('spy_pe_10y.csv'))))[1:]
spd=[(datetime.date.fromisoformat(r[0]),float(r[2])) for r in _rows if r[2]]
spd=[(d,v) for d,v in spd if d>=datetime.date(2025,6,1)]
gd=[datetime.date(2025,9,30),datetime.date(2025,12,31),datetime.date(2026,3,31),datetime.date(2026,6,30),datetime.date(2026,9,30),datetime.date(2026,11,5),datetime.date(2026,12,16)]
gv=[24.5,29.4,24.9,28.5,25.0,20.1,18.9]
fig,ax=plt.subplots(figsize=(W,5.4),dpi=200)
ax.plot([d for d,_ in spd],[v for _,v in spd],color=SLATE,lw=2.0,zorder=3,label='S&P 500 forward P/E')
ax.plot(gd,gv,color=NAVY,lw=2.3,marker='o',ms=6,zorder=5,label='Google forward P/E')
ax.annotate('a 15–30% premium',(datetime.date(2026,6,30),28.5),xytext=(-6,8),textcoords='offset points',
            ha='right',fontsize=10.5,fontweight='bold',color=NAVY,zorder=6,bbox=WB)
ax.annotate('in line',(gd[-1],gv[-1]),xytext=(-4,-16),textcoords='offset points',ha='right',
            fontsize=10.5,fontweight='bold',color=NAVY,zorder=6,bbox=WB)
ax.set_ylim(16,32); ax.set_yticks([16,20,24,28,32])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}x'))
ax.set_ylabel('forward P/E (next 12 months)')
ax.grid(axis='y',color=GRID,lw=1,zorder=0)
ax.legend(frameon=False,loc='lower left',bbox_to_anchor=(0.0,0.0),fontsize=10.5)
head(fig,'Google came down to the market',
     'Forward P/E. The market re-rated on rates, from 25x to 19x; Google gave back its premium on top.',
     'S&P 500: LSEG daily forward P/E. Google: LSEG forward P/E at quarter-ends.')
fig.subplots_adjust(left=0.085,right=0.975,top=0.805,bottom=0.12)
fig.savefig(os.path.join(OUT,'chart5_premium.png'),facecolor='white'); plt.close(fig)

# ======================================================================
# 6. The whole group de-rated: forward EV/EBITDA, mega-caps
# ======================================================================
_m=[r for r in csv.reader(open(R('multiples_10y.csv'))) if r and r[0][:2]=='20']
def col(i): return [(datetime.date.fromisoformat(r[0]),float(r[i])) for r in _m if r[i]]
series={'Google':(col(8),NAVY,2.6),'Microsoft':(col(6),ORANGE,1.9),'Amazon':(col(4),'#9aa7b8',1.9),'Meta':(col(2),SLATE,1.9)}
fig,ax=plt.subplots(figsize=(W,5.4),dpi=200)
for nm,(s,c,lw) in series.items():
    s=[(d,v) for d,v in s if d>=datetime.date(2021,1,1)]
    ax.plot([d for d,_ in s],[v for _,v in s],color=c,lw=lw,zorder=5 if nm=='Google' else 3)
    d,v=s[-1]; ax.annotate(f'{nm} {v:.0f}x',(d,v),xytext=(6,0),textcoords='offset points',va='center',
                           fontsize=10,fontweight='bold',color=c,zorder=6)
ax.set_ylim(6,26); ax.set_yticks([6,10,14,18,22,26])
ax.yaxis.set_major_formatter(FuncFormatter(lambda v,_:f'{int(v)}x'))
ax.set_ylabel('forward EV/EBITDA (next 12 months)')
ax.grid(axis='y',color=GRID,lw=1,zorder=0)
ax.set_xlim(datetime.date(2021,1,1),datetime.date(2027,7,1))
head(fig,'The whole group de-rated. Google sits below Microsoft.',
     'Forward EV/EBITDA for the mega-caps. All came down on rates; Google now trades under Microsoft.',
     'LSEG daily forward EV/EBITDA, monthly points.')
fig.subplots_adjust(left=0.085,right=0.88,top=0.805,bottom=0.09)
fig.savefig(os.path.join(OUT,'chart6_peers.png'),facecolor='white'); plt.close(fig)

# ======================================================================
# tables (Darren's table() helper)
# ======================================================================
AL={'l':'left','r':'right','c':'center'}
def table(fname,title,subtitle,cols,rows,widths,source,aligns,
          row_h=0.060,head_h=0.058,title_h=0.118,src_h=0.050,fig_w=9.0,highlight=None):
    body=sum(r.get('h',1) for r in rows)*row_h; total=title_h+head_h+body+src_h; fig_h=total*7.4
    fig=plt.figure(figsize=(fig_w,fig_h),dpi=200); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
    Y=lambda v: v/total; PAD=0.028
    def band(y,h,fc,z=2): ax.add_patch(Rectangle((0,Y(y)),1,h/total,facecolor=fc,edgecolor='none',zorder=z))
    # clean white header: ink title (chart style), no heavy blue band
    ax.text(PAD,Y(total-title_h*0.42),title,fontsize=15.5,fontweight='bold',color=INK,va='center',zorder=4)
    ax.text(PAD,Y(total-title_h*0.82),subtitle,fontsize=10.0,color=MUT,va='center',zorder=4)
    USABLE=1-2*PAD   # keep all columns inside [PAD, 1-PAD] so right-aligned cells never clip
    hy=total-title_h-head_h; x=PAD
    for c,wd,a in zip(cols,widths,aligns):
        ew=wd*USABLE; xa={'l':x,'r':x+ew,'c':x+ew/2}[a]
        ax.text(xa,Y(hy+head_h/2),c,fontsize=10.3,fontweight='bold',color=INK,va='center',ha=AL[a],zorder=4); x+=ew
    ax.plot([0,1],[Y(hy),Y(hy)],color=NAVY,lw=1.7,zorder=3)   # single navy rule under header
    yy=hy
    for i,r in enumerate(rows):
        h=r.get('h',1)*row_h; yy-=h; hl=(highlight is not None and i==highlight)
        if hl: band(yy,h,PEACH)
        elif i%2==1: band(yy,h,'#f6f8fb')
        x=PAD
        for j,(cell,wd,a) in enumerate(zip(r['cells'],widths,aligns)):
            ew=wd*USABLE; xa={'l':x,'r':x+ew,'c':x+ew/2}[a]
            ax.text(xa,Y(yy+h/2),cell,fontsize=10.3,fontweight='bold' if j==0 else 'normal',
                    color=INK if j==0 else (TORANGE if hl else INK),va='center',ha=AL[a],zorder=4,linespacing=1.45); x+=ew
        if i<len(rows)-1: ax.plot([0,1],[Y(yy),Y(yy)],color='#e8edf4',lw=0.8,zorder=3)
    ax.plot([0,1],[Y(src_h),Y(src_h)],color='#dfe6ef',lw=1.0,zorder=3)
    ax.text(PAD,Y(src_h/2),source,fontsize=9.0,color=MUT,style='italic',va='center',zorder=4)
    fig.savefig(fname,facecolor='white'); plt.close(fig); print('wrote',fname)

table(os.path.join(OUT,'table_guarantees.png'),
 'The builder guarantees its power. The shovel guarantees its buyers.',
 'Off-balance-sheet credit support, latest 10-Qs. Same instrument, aimed opposite ways.',
 ['','Credit guarantees','vs revenue','Biggest single line'],
 [{'cells':['Alphabet','~$71B\ncredit derivatives + financial guarantees','~14%','$10B to Crux AI\n(its own data-center JV)'],'h':1.6},
  {'cells':['NVIDIA','$118.0B\ncredit-support guarantees','~a quarter-plus','$105B to SB Energy\n(SoftBank/OpenAI data center)'],'h':1.6}],
 [0.15,0.37,0.17,0.31],
 'Alphabet Q3 2026 10-Q; NVIDIA Q3 FY27 10-Q (filed Dec 9, 2026).',
 ['l','l','l','l'],highlight=0)

table(os.path.join(OUT,'table_ledger.png'),
 'The ledger: what I grade, and the line',
 'All in Google\u2019s own disclosures. Three levels: scale, sell on a slow bleed, exit on a cliff.',
 ['Rule','Latest','The line','Check'],
 [{'cells':['Services op margin','40.7%','scale >41%, sell <39% for two prints,\nout <35% in a single print','each print'],'h':1.7},
  {'cells':['Search rev. growth','+12% rep.','sell <8% for two prints (clicks <+5% confirm),\nout <4% in a single print','each print'],'h':1.7},
  {'cells':['Paid-clicks value','+8%','below ~+5% confirms the bear','each print'],'h':1.1},
  {'cells':['Cloud op margin','36.2%','a TPU-mix dip is optionality, flag a demand break <25%','each print'],'h':1.1},
  {'cells':['2027 capex guide','~$337B','fine from strength, worry only with margin falling','Q4 call, Feb'],'h':1.1},
  {'cells':['Google 5-year CDS','~90bp','flag if it sustains >150bp','ongoing'],'h':1.1},
  {'cells':['Global search share','91%','considered, then dropped (green on volume)','retired'],'h':1.1}],
 [0.235,0.115,0.48,0.17],
 'Latest readings from Alphabet filings and LSEG CDS. Thresholds are the author\u2019s.',
 ['l','l','l','l'])

table(os.path.join(OUT,'table_cashbridge.png'),
 'The cash cushion is thinner than the headline',
 'Of the $265B cash line, about $90B is marketable equity (led by the now-public SpaceX stake), not spendable cash.',
 ['Cash bridge, Q3 2026','$ billion'],
 [{'cells':['Cash + securities','265.1']},
  {'cells':['less marketable equity (SpaceX etc.)','(90.4)']},
  {'cells':['Liquid cash + bonds','174.7']},
  {'cells':['less long-term debt','(125.1)']},
  {'cells':['less mandatory convertible preferred','(18.0)']},
  {'cells':['Net cash','~31.6']}],
 [0.72,0.28],
 'Alphabet Q3 2026 10-Q (period Sep 30, 2026).',
 ['l','r'],highlight=5)

table(os.path.join(OUT,'table_costdefense.png'),
 'The cost defense cannot cover a revenue break',
 'Operating-income hit ($B) on the Search ad pool, after a ~$9B TPU-serving cost offset.',
 ['Queries to AI answers','15% haircut','30%','45%'],
 [{'cells':['30% move over','~flat','\u2212$7B','\u2212$14B']},
  {'cells':['50% move over','\u2212$4B','\u2212$17B','\u2212$30B']},
  {'cells':['70% move over','\u2212$9B','\u2212$27B','\u2212$46B']}],
 [0.34,0.22,0.22,0.22],
 'Author\u2019s model on a ~$220B FY25 Search ad pool, ~79% ex-TAC flow-through.',
 ['l','c','c','c'],highlight=2)
print('done')
