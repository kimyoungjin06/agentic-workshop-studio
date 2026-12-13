from pathlib import Path
import numpy as np
from scipy.optimize import curve_fit
from analyze import load, fit, model

t,x,*_=load(Path('data/06.csv'))
train=t<=5
p=fit(t[train],x[train])[0]
def reciprocal(t,a,k,f,phase,c):
    return c+a*np.cos(2*np.pi*f*t+phase)/(1+k*t)
def constant(t,a,f,phase,c):
    return model(t,a,0,f,phase,c)
for name,fn,initial in [('일정',constant,np.delete(p,1)),('역수',reciprocal,p),('지수',model,p)]:
    lower=[0]*(len(initial)-2)+[-np.inf,-np.inf]
    coeff,_=curve_fit(fn,t[train],x[train],p0=initial,bounds=(lower,np.inf))
    print(name, round(np.sqrt(np.mean((x[~train]-fn(t[~train],*coeff))**2)),5),'mm')
