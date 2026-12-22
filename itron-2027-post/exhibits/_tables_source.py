import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

NAVY='#21436b'; HEADROW='#2d5280'; BAND='#eef2f8'; WHITE='#ffffff'
INK='#1b2536'; MUT='#7a8699'; SUB='#bccbde'; PEACH='#fbead8'; ORANGE='#b8670f'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':INK})
AL={'l':'left','r':'right','c':'center'}
PAD=0.026   # text inset from the image edge

def table(fname,title,subtitle,cols,rows,widths,source,aligns,
          row_h=0.060,head_h=0.064,title_h=0.142,src_h=0.052,fig_w=9.0,highlight=None):
    body=sum(r.get('h',1) for r in rows)*row_h
    total=title_h+head_h+body+src_h
    fig_h=total*7.4
    fig=plt.figure(figsize=(fig_w,fig_h),dpi=200)
    ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
    Y=lambda v: v/total
    def band(y,h,fc,z=2):
        ax.add_patch(Rectangle((0,Y(y)),1,h/total,facecolor=fc,edgecolor='none',zorder=z))
    # title block, flush to the top edge
    band(total-title_h,title_h,NAVY)
    ax.text(PAD,Y(total-title_h*0.40),title,fontsize=16,fontweight='bold',color='white',va='center',zorder=4)
    ax.text(PAD,Y(total-title_h*0.79),subtitle,fontsize=10.2,color=SUB,va='center',zorder=4)
    # column headers
    hy=total-title_h-head_h
    band(hy,head_h,HEADROW)
    x=0
    for c,w,a in zip(cols,widths,aligns):
        xa={'l':x+PAD,'r':x+w-PAD,'c':x+w/2}[a]
        ax.text(xa,Y(hy+head_h/2),c,fontsize=10.6,fontweight='bold',color='white',
                va='center',ha=AL[a],zorder=4)
        x+=w
    # body
    yy=hy
    for i,r in enumerate(rows):
        h=r.get('h',1)*row_h; yy-=h
        hl=(highlight is not None and i==highlight)
        band(yy,h,PEACH if hl else (BAND if i%2==0 else WHITE))
        x=0
        for j,(cell,w,a) in enumerate(zip(r['cells'],widths,aligns)):
            xa={'l':x+PAD,'r':x+w-PAD,'c':x+w/2}[a]
            ax.text(xa,Y(yy+h/2),cell,fontsize=10.4,
                    fontweight='bold' if j==0 else 'normal',
                    color=INK if j==0 else (ORANGE if hl else INK),
                    va='center',ha=AL[a],zorder=4,linespacing=1.45)
            x+=w
        if i<len(rows)-1:
            ax.plot([0,1],[Y(yy),Y(yy)],color='#e2e9f1',lw=0.9,zorder=3)
    # source strip, inside the table, flush to the bottom edge
    band(0,src_h,WHITE)
    ax.plot([0,1],[Y(src_h),Y(src_h)],color='#dfe6ef',lw=1.0,zorder=3)
    ax.text(PAD,Y(src_h/2),source,fontsize=9.0,color=MUT,style='italic',va='center',zorder=4)
    fig.savefig(fname,facecolor='white'); plt.close(fig)
    print('wrote',fname)

table('table1_segment_gap.png',
 "Consensus's own segments say 41.3%",
 "LSEG consensus 2027 segment revenue, at each segment's adjusted gross margin for the first nine months of 2026.",
 ['Segment','2027E revenue','2026 YTD margin','Gross profit'],
 [{'cells':['Networked Solutions','$1,583.5M','41.8%','$661.5M']},
  {'cells':['Device Solutions','$442.1M','35.2%','$155.5M']},
  {'cells':['Outcomes','$458.1M','40.2%','$184.0M']},
  {'cells':['Resiliency Solutions','$71.6M','74.2%','$53.1M']},
  {'cells':['Total, at this year\u2019s margins','$2,555.3M','41.3%','$1,054.2M']},
  {'cells':['Consensus gross margin line','','40.3%','']}],
 [0.37,0.21,0.22,0.20],
 'Revenue: LSEG consensus, Dec 4, 2026 (segment means). Margins: Itron Q3 2026 earnings release. Author\u2019s calculation.',
 ['l','r','r','r'],highlight=4)

table('table2_crosssell_size.png',
 'The cross-sell is small money in 2027',
 'Added 2027 non-GAAP EPS from new Resiliency enterprise deals, at the segment\u2019s 27% operating margin.',
 ['New enterprise deals','$0.5M a year each','$1M a year each','$2M a year each'],
 [{'cells':['5','+$0.01','+$0.02','+$0.05']},
  {'cells':['15','+$0.04','+$0.07','+$0.14']},
  {'cells':['30','+$0.07','+$0.14','+$0.29']},
  {'cells':['For scale: one point of\ncompany gross margin','','+$0.45',''],'h':1.5}],
 [0.31,0.23,0.23,0.23],
 'Author\u2019s model: 21.5% non-GAAP tax rate, 44.4M diluted shares, full-year revenue from each deal.',
 ['l','r','r','r'],highlight=3)

table('table3_price_grid.png',
 'Two legs: the margin sets the EPS, the revenue sets the multiple',
 'Rows: 2027 non-GAAP EPS, moved only by gross margin. Columns: P/E as the show-me discount closes.',
 ['2027 gross margin','EPS','14.5x (still show-me)','17x','20x (2024-25 norm)'],
 [{'cells':['39.5% (the bear)','$6.58','$95','$112','$132']},
  {'cells':['40.3% (consensus)','$6.94','$101','$118','$139']},
  {'cells':['41.3% (holds Q3)','$7.39','$107','$126','$148']},
  {'cells':['42.3% (mix keeps going)','$7.83','$114','$133','$157']}],
 [0.28,0.12,0.24,0.13,0.23],
 'Consensus EPS: LSEG, early December 2026. Each point of gross margin = $0.45 of EPS. Author\u2019s calculation.',
 ['l','r','r','r','r'],highlight=2)

table('table4_ledger.png',
 'The ledger: what I grade, and the line',
 'Rules 1 to 5 carry forward from August 3. Rules 6 and 7 are new today. Full wording in the Evidence.',
 ['Rule','Latest','The line','Action'],
 [{'cells':['1. ARR growth\n(rebased Oct 28)','+25% reported,\n+$6M sequential','below 15% two quarters; grades\non the Investor Day target once set','exit review'],'h':1.6},
  {'cells':['2. Net debt / EBITDA','1.9x','above 5.0x, any quarter','exit review']},
  {'cells':['3. Investor Day','no date yet','after Q1 2027 extends the thesis','extend, not exit']},
  {'cells':['4. Book-to-bill','0.80x Q3,\n0.97x TTM','below 0.8x two quarters\nwith the pipeline shrinking','exit review'],'h':1.5},
  {'cells':['5. "Cyclical" margin','"structural"','management calls it\ntemporary or cyclical','immediate exit'],'h':1.5},
  {'cells':['6. Adj. gross margin\n(new)','41.3%','below 39.5% two prints;\nbelow 38% in one print','sell half;\nexit review'],'h':1.6},
  {'cells':['7. Resiliency growth\n(new)','first like-for-like\nquarter is Q1 2027','below 10% y/y\nfor two quarters','value as hardware;\nsell half'],'h':1.6}],
 [0.25,0.21,0.33,0.21],
 'Latest readings: Itron Q3 2026 release and 10-Q; call of October 27, 2026. Thresholds are the author\u2019s.',
 ['l','l','l','l'])

table('table0_segments.png',
 'What Itron sells, in four segments',
 'First nine months of 2026. Hardware is about 80% of revenue; the software lines grow fastest.',
 ['Segment','What it is','Revenue','Adj. gross margin'],
 [{'cells':['Networked Solutions','smart meters, gas and water modules,\nthe network and the software that runs it','$1,079M','41.8%'],'h':1.55},
  {'cells':['Device Solutions','standard meters shipped without\nItron communications','$337M','35.2%'],'h':1.55},
  {'cells':['Outcomes','software, analytics and managed\nservices on top of the network','$285M','40.2%'],'h':1.55},
  {'cells':['Resiliency Solutions','worker safety and construction software\n(Urbint, Locusview), bought 2025-26','$48M','74.2%'],'h':1.55}],
 [0.25,0.43,0.14,0.18],
 'Source: Itron Q3 2026 earnings release and FY2025 10-K segment descriptions.',
 ['l','l','r','r'])

table('table5_segment_history.png',
 'The hardware segments were rebuilt',
 'Segment gross margin by year, as Itron reported it. Device did it on about half its 2019 revenue.',
 ['Segment','2021','2022','2025','2026 YTD'],
 [{'cells':['Device Solutions','15.4%','14.1%','31.2%','35.2%']},
  {'cells':['Networked Solutions','34.7%','32.3%','39.1%','41.8%']},
  {'cells':['Outcomes','39.0%','41.4%','39.7%','40.2%']}],
 [0.32,0.17,0.17,0.17,0.17],
 'Itron Forms 10-K for 2022 and 2025; Q3 2026 release. 2025 and 2026 are adjusted gross margin as reported.',
 ['l','r','r','r','r'])
