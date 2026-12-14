import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

NAVY='#21436b'; HEADROW='#2d5280'; BAND='#eef2f8'; WHITE='#ffffff'
INK='#1b2536'; MUT='#7a8699'; SUB='#bccbde'; PEACH='#fbead8'; ORANGE='#b8670f'
plt.rcParams.update({'font.family':'DejaVu Sans','text.color':INK})
AL={'l':'left','r':'right','c':'center'}

def table(fname,title,subtitle,cols,rows,widths,source,aligns,
          row_h=0.060,head_h=0.064,title_h=0.140,fig_w=9.0,highlight=None):
    body=sum(r.get('h',1) for r in rows)*row_h
    total=title_h+head_h+body
    src=0.080
    fig_h=(total+src)*7.4
    fig=plt.figure(figsize=(fig_w,fig_h),dpi=200)
    ax=fig.add_axes([0.025,0,0.95,1]); ax.set_xlim(0,1); ax.set_ylim(0,1); ax.axis('off')
    bot=src/(total+src); top=1.0
    sc=(top-bot)/total
    Y=lambda v: bot+v*sc
    asp=fig_w*0.95/fig_h
    card=FancyBboxPatch((0,bot),1,top-bot,boxstyle='round,pad=0,rounding_size=0.016',
        facecolor=WHITE,edgecolor='none',mutation_aspect=asp,zorder=1,clip_on=False)
    ax.add_patch(card)
    def band(y,h,fc,z=2):
        r=Rectangle((0,Y(y)),1,h*sc,facecolor=fc,edgecolor='none',zorder=z)
        ax.add_patch(r); r.set_clip_path(card)
    band(total-title_h,title_h,NAVY)
    ax.text(0.024,Y(total-title_h*0.40),title,fontsize=16,fontweight='bold',color='white',va='center',zorder=4)
    ax.text(0.024,Y(total-title_h*0.79),subtitle,fontsize=10.2,color=SUB,va='center',zorder=4)
    hy=total-title_h-head_h
    band(hy,head_h,HEADROW)
    x=0.024
    for c,w,a in zip(cols,widths,aligns):
        xa={'l':x,'r':x+w-0.024,'c':x+w/2}[a]
        ax.text(xa,Y(hy+head_h/2),c,fontsize=10.6,fontweight='bold',color='white',
                va='center',ha=AL[a],zorder=4)
        x+=w
    y=hy
    for i,r in enumerate(rows):
        h=r.get('h',1)*row_h; y-=h
        hl=(highlight is not None and i==highlight)
        band(y,h,PEACH if hl else (BAND if i%2==0 else WHITE))
        x=0.024
        for j,(cell,w,a) in enumerate(zip(r['cells'],widths,aligns)):
            xa={'l':x,'r':x+w-0.024,'c':x+w/2}[a]
            ax.text(xa,Y(y+h/2),cell,fontsize=10.4,
                    fontweight='bold' if j==0 else 'normal',
                    color=INK if j==0 else (ORANGE if hl else INK),
                    va='center',ha=AL[a],zorder=4,linespacing=1.45)
            x+=w
        if i<len(rows)-1:
            ln,=ax.plot([0,1],[Y(y),Y(y)],color='#e2e9f1',lw=0.9,zorder=3)
            ln.set_clip_path(card)
    fig.text(0.025,0.028,source,fontsize=9.0,color=MUT,style='italic',va='center')
    fig.savefig(fname,facecolor='white'); plt.close(fig)
    print('wrote',fname)

table('table1_2001_vs_2028.png',
 'The AI build is bigger, and the Fed has less room',
 'The closest analog, 2001 telecom, set directly against 2028.',
 ['','2001 telecom','2028 AI'],
 [{'cells':['Capex scale\n(software and computers)','2.6% of GDP\nat the 2000 peak','above 4% of GDP now,\nless net of imports'],'h':1.6},
  {'cells':['Who takes the loss','debt-funded carriers\nand bondholders','credit losses at the levered neoclouds,\nequity write-downs at the hyperscalers'],'h':1.6},
  {'cells':['Fed room to cut','6.5% down to 1.75%','4.00 to 4.25%, with CPI at 3.7%'],'h':1.0},
  {'cells':['Consumer going in','real wages rising','real wages down 0.7%,\nwith the Fed still hiking'],'h':1.5}],
 [0.27,0.29,0.44],
 'Sources: RBC Economics; Brookings (telecom investment share of GDP); BLS. Author’s table.',
 ['l','l','l'])

table('table2_disclosure.png',
 'Only one of the four tells you when the money lands',
 'Purchase commitments and what each discloses for 2028, as of September 30, 2026.',
 ['','Purchase commitments','By-year schedule','Committed for 2028'],
 [{'cells':['Amazon','$159.6B equipment,\n$94.8B other','full, to 2030\nand beyond','$25.2B equipment'],'h':1.55},
  {'cells':['Meta','$454.5B non-cancelable','2026 and 2027 only','not disclosed'],'h':1.0},
  {'cells':['Alphabet','$924.4B,\n$213.4B within a year','within 12 months only','not disclosed'],'h':1.55},
  {'cells':['Microsoft','no figure given in the 10-Q','none','not disclosed'],'h':1.0}],
 [0.17,0.30,0.27,0.26],
 'Source: Amazon, Meta, Alphabet and Microsoft Forms 10-Q for the quarter ended September 30, 2026.',
 ['l','l','l','l'],highlight=0)
