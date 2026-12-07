from style import *
import numpy as np, pandas as pd
F=pd.read_csv('data/calibration_size.csv'); need=np.log(10)/0.001
fig,axs=plt.subplots(1,2,figsize=(7.4,2.9),gridspec_kw=dict(wspace=0.22,left=0.075,right=0.985,bottom=0.17,top=0.86))
for ax in axs:
    ax.axvspan(need,2*need,color='#e9e5f8',lw=0,zorder=0); ax.axvspan(2*need,1e6,color='#e1f0ee',lw=0,zorder=0)
    for v in (need,2*need): ax.axvline(v,color=INK,lw=0.8,ls=(0,(3,2)),zorder=1)
    ax.set_xscale('log'); ax.set_xlabel('Full-model positives in the calibration records')
    ax.xaxis.set_major_formatter(mpl.ticker.FuncFormatter(lambda v,p: f'{v:,.0f}'))
for d,(nm,c,mk) in DS.items():
    g=F[F.dataset==d].sort_values('n_cal_pos_full')
    for ax,col in zip(axs,['certified_beyond_exact','nodes_saved']):
        ax.plot(g.n_cal_pos_full,g[col],color=c,lw=1.8,marker=mk,ms=5.2,mec='white',mew=0.9,label=nm,zorder=4)
sm=F[~F.dataset.isin(DS)]
axs[0].scatter(sm.n_cal_pos_full,sm.certified_beyond_exact,s=20,facecolor='white',edgecolor=INK2,lw=0.9,zorder=4,label='Five smaller datasets')
ax=axs[0]; ax.set_ylim(-0.06,1.1); ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(1.0,decimals=0))
ax.set_ylabel('Runs certified beyond exact'); head(ax,'a','Share of runs that certify')
ax.set_xlim(0.4,2.4e4)
ax.text(18,0.80,'Too few positives:\nevery run falls back\nto the exact rule',fontsize=6.8,color=INK2,ha='center',va='center',linespacing=1.3)
ax.annotate('ln(1/δ)/α ≈ 2,303',xy=(need,0.22),xytext=(1250,0.22),fontsize=6.6,color=INK,va='center',ha='right',arrowprops=dict(arrowstyle='->',color=INK,lw=0.7))
ax.annotate('twice that ≈ 4,606',xy=(2*need,0.42),xytext=(1250,0.42),fontsize=6.6,color=INK,va='center',ha='right',arrowprops=dict(arrowstyle='->',color=INK,lw=0.7))
ax=axs[1]; ax.set_ylim(0,0.95); ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(1.0,decimals=0))
ax.set_xlim(250,2.4e4); ax.set_ylabel('Nodes saved');
for xx,t,c in [(need*1.41,'transition','#5a49b8'),(1.15e4,'certifies','#0a6f69')]: ax.text(xx,0.9,t,ha='center',fontsize=6.6,color=c,fontweight='semibold')
ax.text(600,0.9,'exact only',ha='center',fontsize=6.6,color=INK2,fontweight='semibold')
head(ax,'b','Savings rise once the test can pass')
h,l=axs[0].get_legend_handles_labels()
fig.legend(h,l,loc='upper center',ncol=5,fontsize=6.9,bbox_to_anchor=(0.53,1.035),handlelength=1.6,columnspacing=1.4)
fig.savefig('fig3_calibration_law.png',bbox_inches='tight',pad_inches=0.05,facecolor='white')
