import numpy as np, pandas as pd, lightgbm as lgb
from sklearn.model_selection import train_test_split
d=pd.read_parquet('../results/data/cdc_diabetes.parquet'); y=d.pop('__y__').values.astype(int); X=d.values
rs=0
Xr,Xte,yr,yte=train_test_split(X,y,test_size=.25,stratify=y,random_state=rs)
Xtr,Xo,ytr,yo=train_test_split(Xr,yr,test_size=40/75,stratify=yr,random_state=rs)  # 45% train
Xes,Xo2,yes,yo2=train_test_split(Xo,yo,test_size=.75,stratify=yo,random_state=rs)    # 10% early stop
Xbf,Xrc,ybf,yrc=train_test_split(Xo2,yo2,test_size=.5,stratify=yo2,random_state=rs)  # 10/10
m=lgb.train(dict(objective='binary',learning_rate=.05,num_leaves=31,verbose=-1,seed=rs),lgb.Dataset(Xtr,ytr),2000,
            valid_sets=[lgb.Dataset(Xes,yes)],callbacks=[lgb.early_stopping(50,verbose=False)])
T=m.best_iteration; print('T',T)
def contrib(Xa): return np.stack([m.predict(Xa,start_iteration=t,num_iteration=1,raw_score=True) for t in range(T)],1)
tdf=m.trees_to_dataframe(); lv=tdf[tdf.left_child.isna()]
mn=lv.groupby('tree_index').value.min().values[:T]; mx=lv.groupby('tree_index').value.max().values[:T]
L=np.r_[np.cumsum(mn[::-1])[::-1][1:],0]; U=np.r_[np.cumsum(mx[::-1])[::-1][1:],0]  # remaining after k trees, k=1..T
ses=contrib(Xes).sum(1); s=np.sort(ses[yes==1]); tau=s[int(np.floor(.10*len(s)))]
print('tau',tau, 'sens', (ses[yes==1]>=tau).mean())
Cb=contrib(Xbf); Sb=np.cumsum(Cb,1); Rb=Sb[:,-1:]-Sb
lo=np.quantile(Rb,1e-3,axis=0); hi=np.quantile(Rb,1-1e-3,axis=0)   # illustrative pooled bands
n=4000; Ct=contrib(Xte[:n]); St=np.cumsum(Ct,1); full=St[:,-1]>=tau
def exitk(LO,HI):
    pos=St+LO[None,:]>=tau; neg=St+HI[None,:]<tau; e=pos|neg; e[:,-1]=True
    k=e.argmax(1); return k, pos[np.arange(n),k]|( (k==T-1)&full)
ke,de=exitk(L,U); kc,dc=exitk(lo,hi)
print('exact trees saved',1-(ke+1).mean()/T,'cert',1-(kc+1).mean()/T,'flips',(de!=full).sum(),(dc!=full).sum())
np.savez('traj.npz',St=St,tau=tau,L=L,U=U,lo=lo,hi=hi,ke=ke,kc=kc,full=full,T=T,y=yte[:n])
