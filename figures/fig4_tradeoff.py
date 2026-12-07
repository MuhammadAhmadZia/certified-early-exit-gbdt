from style import *
import numpy as np, pandas as pd
F=pd.read_csv('data/tradeoff_levels.csv').drop_duplicates(); F=F[F.lib=='lgb']
Z0=0.0006
fig,axs=plt.subplots(1,2,figsize=(7.4,3.0),sharey=True,gridspec_kw=dict(wspace=0.08,left=0.075,right=0.985,bottom=0.16,top=0.86))
SM={'breast_cancer':('Breast Cancer','#2f3645','D',0.00048),'heart_failure':('Heart Failure','#7d8391','^',0.00075),
    'pima':('Pima Diabetes','#a7acb6','v',None),'nhanes1':('NHANES I','#4a5161','o',None),'support2':('SUPPORT2','#8f95a1','s',None)}
lab_off={'cdc_diabetes':(1.25,-0.035),'brfss_heart':(1.25,0.0),'sepsis_nor':(0.75,0.03),'diabetes130':(1.25,0.0),
         'nhanes1':(1.25,0.0),'support2':(0.8,0.055),'pima':(1.2,0.03),'breast_cancer':(1.8,0.0),'heart_failure':(1.8,0.0)}
for p,(ax,DD) in enumerate(zip(axs,[{k:(v[0],v[1],v[2],None) for k,v in DS.items()},SM])):
    ax.axvspan(0.1,10,color='#f9e6dd',lw=0,zorder=0)
    ax.axvline(0.1,color=VERM,lw=1.3,zorder=2)
    ax.axvspan(0.00035,0.0009,color='#ebe7df',lw=0,zorder=0)
    for d,(nm,c,mk,zx) in DD.items():
        g=F[F.dataset==d]; ex=g[g.a_pos=='exact'].iloc[0]; b=g[g.a_pos!='exact'].copy(); b['ap']=b.a_pos.astype(float); b=b.sort_values(['ap','nodes_saved'])
        x=b.fn_flip_rate.values*100; x=np.where(x<=0,zx or Z0,x); y=b.nodes_saved.values
        ax.plot([zx or Z0,x[0]],[ex.nodes_saved,y[0]],color=c,lw=1.0,ls=(0,(2,1.5)),zorder=3)
        ax.plot(x,y,color=c,lw=1.8,marker=mk,ms=4.8,mec='white',mew=0.8,zorder=4)
        ax.plot(zx or Z0,ex.nodes_saved,marker=mk,ms=6,mfc='white',mec=c,mew=1.4,zorder=5,ls='none')
        fx,fy=lab_off[d]; ax.text(x[-1]*fx,y[-1]+fy,nm,color=INK,fontsize=6.6,va='center',ha='left' if fx>1 else 'right',zorder=6)
    ax.set_xscale('log'); ax.set_xlim(0.00035,9)
    ax.set_xticks([Z0,0.01,0.1,1]); ax.set_xticklabels(['0','0.01%','0.1%','1%'])
    ax.xaxis.set_minor_locator(mpl.ticker.NullLocator())
    ax.set_xlabel('Missed-positive flips, share of full-model positives')
    ax.text(0.118,0.06,'primary budget 0.1%',color=VERM,fontsize=6.4,rotation=90,va='bottom',ha='left')
axs[0].set_ylim(0,1.0); axs[0].yaxis.set_major_formatter(mpl.ticker.PercentFormatter(1.0,decimals=0)); axs[0].set_ylabel('Nodes saved')
head(axs[0],'a','Four large datasets'); head(axs[1],'b','Five smaller datasets')
axs[0].text(Z0,0.93,'exact',ha='center',fontsize=6.4,color=INK2)
axs[1].text(Z0,0.93,'exact or\nno flips',ha='center',fontsize=6.0,color=INK2,va='center',linespacing=1.1)
fig.savefig('fig4_tradeoff_lgb.png',bbox_inches='tight',pad_inches=0.05,facecolor='white')
