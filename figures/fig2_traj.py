from style import *
import numpy as np
D=np.load('traj.npz'); St=D['St']; tau=float(D['tau']); T=int(D['T']); full=D['full']
L,U,lo,hi,ke,kc=D['L'],D['U'],D['lo'],D['hi'],D['ke'],D['kc']
Z=St-tau; k=np.arange(1,T+1)
rng=np.random.default_rng(7)
# pick a display sample: mix of clear negatives, clear positives and near-threshold patients
fz=Z[:,-1]; idx=np.r_[rng.choice(np.where(fz<-1.5)[0],22,False),rng.choice(np.where(fz>0.8)[0],12,False),rng.choice(np.where(np.abs(fz)<0.5)[0],10,False)]
fig=plt.figure(figsize=(7.4,2.85)); gs=fig.add_gridspec(1,3,width_ratios=[1,1,0.82],wspace=0.34,left=0.07,right=0.985,bottom=0.17,top=0.87)
yl=(-4.6,3.6)
for p,(lab,LO,HI,KE,acc) in enumerate([('Exact rule: worst-case bounds',L,U,ke,INK2),('Certified rule: learned bands',lo,hi,kc,TEAL)]):
    ax=fig.add_subplot(gs[p]); 
    ax.fill_between(k,-HI,-LO,color=acc,alpha=0.13,lw=0,zorder=1)
    ax.plot(k,-HI,color=acc,lw=1.2,zorder=2); ax.plot(k,-LO,color=acc,lw=1.2,zorder=2)
    ax.axhline(0,color=INK,lw=0.9,ls=(0,(4,2)),zorder=2)
    for i in idx:
        e=KE[i]; c=VERM if Z[i,e]+LO[e]>=0 or (e==T-1 and fz[i]>=0) else '#2f3645'
        ax.plot(k[:e+1],Z[i,:e+1],color=c,lw=0.75,alpha=0.85,zorder=3)
        ax.plot(k[e:],Z[i,e:],color=c,lw=0.5,alpha=0.12,zorder=3)
        ax.plot(k[e],Z[i,e],'o',ms=3.2,color=c,mec='white',mew=0.5,zorder=4)
    ax.set_ylim(*yl); ax.set_xlim(0,T+2); ax.set_xlabel('Trees evaluated, k')
    if p==0: ax.set_ylabel('Running score minus threshold, $S_k - τ$')
    else: ax.set_yticklabels([])
    head(ax,'ab'[p],lab)
    ax.text(T*0.62,3.15,'exit positive above the band',fontsize=6.4,color=VERM,ha='center',bbox=dict(boxstyle='round,pad=0.2',fc=PANEL,ec='none',alpha=0.85),zorder=6)
    ax.text(T*0.62,-4.3,'exit negative below the band',fontsize=6.4,color='#2f3645',ha='center',bbox=dict(boxstyle='round,pad=0.2',fc=PANEL,ec='none',alpha=0.85),zorder=6)
ax=fig.add_subplot(gs[2])
for KE,c,lab in [(ke,INK2,'Exact'),(kc,TEAL,'Certified')]:
    lab=f'{lab}\n{(1-(KE+1).mean()/T)*100:.0f}% of trees skipped'
    still=np.array([(KE+1>=j).mean() for j in k])
    ax.fill_between(k,0,still,color=c,alpha=0.12,lw=0); ax.plot(k,still,color=c,lw=1.8)
    ax.plot([],[],color=c,lw=1.8,label=lab.replace(' of trees',''))
leg=ax.legend(loc='lower left',fontsize=6.3,frameon=True,handlelength=1.2,borderpad=0.4,labelspacing=0.6); leg.get_frame().set(facecolor='white',edgecolor='none',alpha=0.95)
ax.set_ylim(0,1.05); ax.set_xlim(0,T+2); ax.set_xlabel('Trees evaluated, k'); ax.set_ylabel('Patients still being scored',labelpad=2)
ax.yaxis.set_major_formatter(mpl.ticker.PercentFormatter(1.0,decimals=0)); head(ax,'c','Patients still being scored')
fig.savefig('fig2_trajectories.png',bbox_inches='tight',pad_inches=0.05,facecolor='white')
print('saved',1-(ke+1).mean()/T,1-(kc+1).mean()/T)
