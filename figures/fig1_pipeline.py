from style import *
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
fig=plt.figure(figsize=(7.4,3.7)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,50); ax.axis('off')
parts=[('Training\n45%',45,'#2f3645'),('Early stop\n10%',10,'#5b6170'),('Band fit\n10%',10,TEAL),('Risk cal.\n10%',10,VIOL),('Test\n25%',25,'#d6d0c4')]
x0,w,y,h=4,92,42.6,6.0; cx=x0; centers=[]
for nm,p,c in parts:
    ww=w*p/100
    ax.add_patch(FancyBboxPatch((cx+0.3,y),ww-0.6,h,boxstyle='round,pad=0,rounding_size=1.0',fc=c,ec='none'))
    ax.text(cx+ww/2,y+h/2,nm,ha='center',va='center',fontsize=6.5,color='white' if p!=25 else INK,fontweight='medium',linespacing=1.15)
    centers.append(cx+ww/2); cx+=ww
cards=[('1','Train','Gradient boosting with\nlearning rate 0.05 and\nearly stopping after\n50 idle rounds','USES LABELS'),
       ('2','Set threshold τ','Full model reaches 90%\nsensitivity; this is the\nclinical operating point','USES LABELS'),
       ('3','Learn bands','Quantiles of the remaining\nscore $R_k = M - S_k$, in five\nbins of the running score','NO LABELS'),
       ('4','Certify','Fixed-sequence binomial\ntests on both error rates;\nstop at the first p > δ','NO LABELS'),
       ('5','Exit early','Score tree by tree; leave\nonce a band clears τ;\nrecertify after any change','NEW PATIENTS')]
acc=['#2f3645','#5b6170',TEAL,VIOL,VERM]
cw,cy,ch=17.0,2.0,35.0; gap=(92-5*cw)/4; top=cy+ch
for i,(n,t,b,lab) in enumerate(cards):
    xx=4+i*(cw+gap); a=acc[i]
    ax.add_patch(FancyBboxPatch((xx,cy),cw,ch,boxstyle='round,pad=0,rounding_size=1.4',fc='white',ec=RULE,lw=0.9))
    ax.add_patch(FancyBboxPatch((xx,top-3.0),cw,3.0,boxstyle='round,pad=0,rounding_size=1.4',fc=a,ec='none'))
    ax.add_patch(plt.Rectangle((xx,top-3.0),cw,1.5,fc=a,ec='none'))
    ax.text(xx+cw/2,top-1.5,lab,ha='center',va='center',fontsize=5.6,color='white',fontweight='bold')
    ax.add_patch(Circle((xx+2.5,top-6.2),1.6,fc=a,ec='none')); ax.text(xx+2.5,top-6.25,n,ha='center',va='center',color='white',fontsize=7.5,fontweight='bold')
    ax.text(xx+4.8,top-6.2,t,va='center',fontsize=7.8,fontweight='semibold')
    ax.text(xx+1.3,top-9.4,b,va='top',fontsize=6.0,color=INK2,linespacing=1.38)
    ax.add_patch(FancyArrowPatch((centers[i],y-0.3),(xx+cw/2,top+0.3),arrowstyle='-|>',mutation_scale=6,color=INK3,lw=0.8))
    if i<4: ax.add_patch(FancyArrowPatch((xx+cw+0.2,cy+9),(xx+cw+gap-0.2,cy+9),arrowstyle='-|>',mutation_scale=8,color=INK,lw=1.0))
gx=lambda i: (4+i*(cw+gap)+1.6, 4+i*(cw+gap)+cw-1.6)
# card 1: growing ensemble of tiny trees
a,b=gx(0)
for j in range(4):
    tx=a+1.7+j*(b-a-3.4)/3; al=1-0.2*j; c=acc[0]
    pts={'r':(tx,cy+13),'l':(tx-1.0,cy+10.6),'R':(tx+1.0,cy+10.6),'ll':(tx-1.5,cy+8.2),'lr':(tx-0.5,cy+8.2),'Rl':(tx+0.5,cy+8.2),'Rr':(tx+1.5,cy+8.2)}
    for p,q in [('r','l'),('r','R'),('l','ll'),('l','lr'),('R','Rl'),('R','Rr')]:
        ax.plot([pts[p][0],pts[q][0]],[pts[p][1],pts[q][1]],color=c,lw=0.7,alpha=al,zorder=1)
    for kx,(x,yv) in pts.items():
        leaf=len(kx)==2
        ax.add_patch(plt.Rectangle((x-0.32,yv-0.32),0.64,0.64,fc=TEAL if leaf else c,ec='none',alpha=al,zorder=2) if leaf else Circle((x,yv),0.42,fc=c,ec='none',alpha=al,zorder=2))
ax.text((a+b)/2,cy+4.4,r'$f_1 + f_2 + \ldots + f_T$',ha='center',fontsize=5.8,color=INK2)
# card 2: score distributions with threshold
a,b=gx(1); xs=np.linspace(0,1,80); px=a+xs*(b-a)
g=lambda m,s: np.exp(-0.5*((xs-m)/s)**2)
ax.fill_between(px,cy+4.5,cy+4.5+7*g(0.35,0.13),color=INK3,alpha=0.35,lw=0); ax.fill_between(px,cy+4.5,cy+4.5+5*g(0.68,0.14),color=VERM,alpha=0.35,lw=0)
tx=a+0.50*(b-a); ax.plot([tx,tx],[cy+4.2,cy+13],color=INK,lw=0.9,ls=(0,(3,1.6))); ax.text(tx+0.5,cy+12.4,'τ',fontsize=7)
ax.text(a,cy+2.6,'negatives',fontsize=5.6,color=INK2); ax.text(b,cy+2.6,'positives',fontsize=5.6,color=VERM,ha='right')
# card 3: exact vs learned bands
a,b=gx(2); k=np.linspace(0,1,50); bx=a+k*(b-a); mid=cy+8.5
ax.fill_between(bx,mid-2.6*(1-k)**1.8,mid+2.6*(1-k)**1.8,color=TEAL,alpha=0.18,lw=0)
for sg in (-1,1): ax.plot(bx,mid+sg*2.6*(1-k)**1.8,color=TEAL,lw=1.1); ax.plot(bx,mid+sg*5.2*(1-k)**0.55,color=INK3,lw=0.8,ls=(0,(2,1.4)))
ax.text(a,cy+2.0,'worst case',fontsize=5.6,color=INK2); ax.text(b,cy+2.0,'learned',fontsize=5.6,color=TEAL,ha='right')
# card 4: ladder
a,b=gx(3); n=8; sp=(b-a)/(n-1); py=cy+9.0
for j in range(n):
    px=a+j*sp; ok=j<6; ff=j==6
    if j<n-1: ax.plot([px,px+sp],[py,py],color=INK3,lw=0.7,zorder=1)
    ax.add_patch(Circle((px,py),0.62,fc=VIOL if ok else 'white',ec=VIOL if ok else (VERM if ff else INK3),lw=1.0,zorder=2))
ax.add_patch(Circle((a+5*sp,py),1.15,fc='none',ec=INK,lw=0.9,zorder=3))
ax.text(a+5*sp,py+1.9,'chosen',ha='center',fontsize=5.6,color=INK)
ax.text(a+6*sp,py-2.6,'p > δ',ha='center',fontsize=5.6,color=VERM)
ax.text(a,cy+2.0,'exact',fontsize=5.6,color=INK2); ax.text(b,cy+2.0,'aggressive',fontsize=5.6,color=INK2,ha='right')
# card 5: trajectories exiting
a,b=gx(4); k=np.linspace(0,1,30); bx=a+k*(b-a)-1.2; base=cy+8.5
ax.plot([a,b-1.6],[base,base],color=INK,lw=0.8,ls=(0,(3,1.6))); ax.text(b-1.2,base,'τ',va='center',fontsize=7)
rng=np.random.default_rng(4)
for s0,dr,c,kk in [(0.9,3.2,VERM,11),(-0.9,-3.2,TEAL,13),(0.25,0.3,INK3,30)]:
    tr=base+s0+dr*k**0.6+np.cumsum(rng.normal(0,0.10,30))
    ax.plot(bx[:kk],tr[:kk],color=c,lw=1.1)
    if kk<30: ax.plot(bx[kk-1],tr[kk-1],'o',ms=3.4,color=c,mec='white',mew=0.7); ax.text(bx[kk-1]+0.8,tr[kk-1],'exit +' if c==VERM else 'exit −',va='center',fontsize=5.8,color=c)
    else: ax.text(a,cy+2.6,'near τ: all trees run',fontsize=5.6,color=INK2)

fig.savefig('fig1_pipeline.png',bbox_inches='tight',pad_inches=0.06,facecolor='white')
