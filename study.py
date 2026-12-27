"""Run with Python 3 and NumPy from this directory. Rows 0 and 1 are the source and LV head."""
import numpy as np, itertools as it, csv
rows=list(csv.reader(open('feeder.csv')))[1:]
names=[r[0] for r in rows]
data=np.array([r[1:] for r in rows],float)
par=data[:,0].astype(int)
base=data[:,1]+1j*data[:,2]
z=np.array([0,4.4376+6.6564j]+[8.3612+8.8837j]*47)/1e5
h=[8,14,42,43,48]
def x(idx):return np.bincount(idx,minlength=49)
ref=np.array([x(v) for v in [[],h[:1],h[:3],h,[2,2,3,3,47],[2,2,4,4,44]]])
def solve(X,a=0,pf=.98,g=1,t=1,custom=None):
 Z=z.copy();Z[1]*=t
 D=22*X*(1+1j*np.tan(np.arccos(pf))) if custom is None else custom
 V=np.ones(X.shape,complex)
 for k in range(100):
  ev=D*abs(V)**a
  I=np.conj((base*g+ev)/V)
  for i in range(48,0,-1):I[:,par[i]]+=I[:,i]
  W=V.copy()
  if not np.isfinite(I).all():raise ArithmeticError("Nonfinite current")
  for i in range(1,49):V[:,i]=V[:,par[i]]-Z[i]*I[:,i]
  if abs(V-W).max()<1e-10:break
 else:raise ArithmeticError()
 return np.column_stack([abs(V).min(1),(abs(I)**2*Z.real).sum(1),ev.real.sum(1),abs(I[:,1]),abs(I[:,2:]).max(1)/(.415*np.sqrt(3)),abs(V).argmin(1)]),abs(V)
design=np.array([(i,j,k) for i,j in it.combinations(range(2,49),2) for k in range(2,49) if k not in (i,j)])
X=np.array([x([i,i,j,j,k]) for i,j,k in design])
moves=5-(X[:,h]>0).sum(1)
scenarios=[(2,.98),(1,.98),(0,.98),(0,.95),(0,1),(0,.98,1.2),(0,.98,1,5.75/4),(0,.95,1.2,5.75/4),(2,.95),(2,1)]
def feasible(R):return (R[:,0]>=.95)&(R[:,3]<=476)&(R[:,4]<=230)
def label(i):return ' '.join(names[j] for j in design[i])
if __name__=='__main__':
 for u,s in enumerate(scenarios):
  R=np.vstack([solve(b,*s)[0] for b in np.array_split(X,20)])
  np.save('run%d'%u,R)
  print(u,feasible(R).sum(),R[:,3:5].max(0),flush=True)
