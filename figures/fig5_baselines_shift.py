from style import *
import numpy as np
from matplotlib.lines import Line2D
T1={'cdc_diabetes':[(.0003,.6766),(.0001,.5770),(.0006,.6847),(.0272,.6740),(.0191,.6961)],
    'brfss_heart':[(.0005,.7248),(.0001,.6261),(.0007,.7251),(.0337,.7215),(.0214,.7302)],
    'diabetes130':[(.0002,.4277),(.0001,.3427),(.0003,.4107),(.0311,.4247),(.0382,.4612)],
    'sepsis_nor':[(.0003,.8375),(.00004,.7602),(.0002,.7951),(.0138,.8310),(.0147,.8268)]}
M=[('Certified','o',True,7.5),('Uncertified, a = 0','o',False,6),('Uncertified, a = 10⁻³','D',False,5.5),('Truncated, matched cost','s',True,6),('Compact, retrained','^',True,6.5)]
fig=plt.figure(figsize=(7.4,3.05)); gs=fig.add_gridspec(1,2,width_ratios=[1.15,1],wspace=0.42,left=0.075,right=0.985,bottom=0.17,top=0.83)
ax=fig.add_subplot(gs[0])
ax.axvspan(0.1,10,color='#f9e6dd',lw=0,zorder=0); ax.axvline(0.1,color=VERM,lw=1.3,zorder=2)
for d,(nm,c,_) in DS.items():
    pts=T1[d]
    ax.plot([pts[0][0]*100,pts[3][0]*100],[pts[0][1],pts[3][1]],color=c,lw=0.7,alpha=0.5,zorder=2)
    for (x,y),(mn,mk,fill,ms) in zip(pts,M):
        ax.plot(x*100,y,marker=mk,ms=ms,mfc=c if fill else 'white',mec=c if not fill else 'white',mew=1.3 if not fill else 0.8,ls='none',zorder=4)
ax.set_xscale('log'); ax.set_xlim(0.003,8); ax.set_ylim(0.3,0.9)
ax.set_xticks([0.01,0.1,1]); ax.set_xticklabels(['0.01%','0.1%','1%']); ax.xaxis.set_minor_locator(mpl.ticker.NullLocator())
ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(1.0,decimals=0))
ax.set_xlabel('Missed-positive flips, share of full-model positives'); ax.set_ylabel('Nodes saved')
head(ax,'a','Same cost, different decisions')
ax.text(0.12,0.885,'over the 0.1% budget',fontsize=6.4,color=VERM,va='top')
ax.text(0.0035,0.885,'within budget',fontsize=6.4,color=TEAL,va='top')
mh=[Line2D([],[],marker=mk,ms=ms*0.8,mfc=INK if fill else 'white',mec=INK if fill else INK,mew=1.0,ls='none',label=mn) for mn,mk,fill,ms in M]
dh=[Line2D([],[],marker='s',ms=6,mfc=c,mec='none',ls='none',label=nm) for nm,c,_ in DS.values()]
fig.legend(handles=dh+mh,loc='upper center',ncol=5,fontsize=6.4,bbox_to_anchor=(0.5,1.06),handletextpad=0.3,columnspacing=1.0)
# shift panel
ax=fig.add_subplot(gs[1])
rows=[('CDC Diabetes\nunder 65 → 65+',90.0,63.3,100),('BRFSS Heart\nunder 65 → 65+',93.3,100,100),
      ('Diabetes 130-US\nunder 60 → 60+',96.7,90.0,96.7),('Diabetes 130-US\nemergency → other',96.7,73.3,100)]
for i,(lab,a,b,r) in enumerate(rows[::-1]):
    ax.add_patch(plt.Rectangle((58,i-0.36),45,0.72,fc='white',ec='none',alpha=0.55,zorder=0))
    for v,c,mk,fc,dy in [(a,INK2,'o',INK2,-0.16),(b,VERM,'X',VERM,0),(r,TEAL,'o','white',0.16)]:
        ax.plot(v,i+dy,marker=mk,ms=7,mfc=fc,mec=c,mew=1.6,ls='none',zorder=3)
ax.axvline(90,color=INK,lw=0.9,ls=(0,(3,2)),zorder=0); ax.text(89.4,3.55,'1 − δ = 90%',fontsize=6.4,ha='right',va='center')
ax.set_yticks(range(4)); ax.set_yticklabels([r[0] for r in rows[::-1]],fontsize=6.6,linespacing=1.15); ax.set_ylim(-0.6,3.8)
ax.set_xlim(58,103); ax.xaxis.set_major_formatter(mpl.ticker.PercentFormatter(100,decimals=0)); ax.set_xlabel('Runs within the missed-positive and false-alarm budgets')
ax.grid(axis='y',visible=False)
head(ax,'b','Certificates under a population shift')
sh=[Line2D([],[],marker='o',ms=6,mfc=INK2,mec=INK2,ls='none',label='same group'),Line2D([],[],marker='X',ms=6,mfc=VERM,mec=VERM,ls='none',label='new group'),
    Line2D([],[],marker='o',ms=6,mfc='white',mec=TEAL,mew=1.6,ls='none',label='recertified')]
ax.legend(handles=sh,loc='center left',bbox_to_anchor=(0.0,0.6),fontsize=6.3,frameon=True,handletextpad=0.2,borderpad=0.4).get_frame().set(facecolor='white',edgecolor='none')
fig.savefig('fig5_baselines_shift.png',bbox_inches='tight',pad_inches=0.05,facecolor='white')
