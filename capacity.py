from study import *
import bounds
bounds.z=z.copy()
bounds.z[1]*=5.75/4
def bracket(M):
 pool=np.flatnonzero(moves<=M)
 q=pool
 lo,hi=0.,22.
 for k in range(22):
  mid=(lo+hi)/2
  V=np.vstack([solve(b*mid/22,*scenarios[7])[0] for b in np.array_split(X[q],1+len(q)//2500)])
  good=feasible(V)
  if good.any():
   q=q[good];lo=mid
  else:hi=mid
 for p,A in [(hi,X[pool]),(lo,X[q])]:
  d=1.2*base+p*A*(1+1j*np.tan(np.arccos(.95)))
  l=np.zeros_like(A,float)
  for j in range(18):
   l,v=bounds.sweep(d,l)
   if np.all(v<.95):break
  if p==hi:
   assert np.all(v<.95)
   rounds=j+1
  else:
   y=l*(1+1e-10)
   w,m=bounds.sweep(d,y)
   assert (w<=y).all() and m.min()>=.95 and y[:,1].max()<=476**2 and y[:,2:].max()<=(230*.415*np.sqrt(3))**2
 return [M,len(pool),5*lo,5*hi,rounds,len(q),*np.array(names)[design[q[0]]]]
with open('capacity.csv','w') as f:
 out=csv.writer(f)
 out.writerow('budget eligible lowerKW upperKW rounds witnesses double1 double2 single'.split())
 for M in range(2,6):
  row=bracket(M)
  print(row,flush=True)
  out.writerow(row)
