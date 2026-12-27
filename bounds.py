from study import *
def sweep(d,l):
 s=d+z*l
 for i in range(48,1,-1):s[:,par[i]]+=s[:,i]
 u=np.ones_like(l)
 for i in range(1,49):u[:,i]=u[:,par[i]]-2*(z[i].conjugate()*s[:,i]).real+abs(z[i])**2*l[:,i]
 den=u[:,par]
 return np.divide(abs(s)**2,den,out=np.full_like(l,np.inf),where=den>0),np.sqrt(np.maximum(u.min(1),0))
if __name__=='__main__':
 R=np.load('run2.npy');Z=np.load('run0.npy')
 l=np.zeros_like(X,float);d=base+22*X*(1+1j*np.tan(np.arccos(.98)))
 passed=np.zeros(len(X),bool);failed=passed.copy()
 cap=np.array([np.inf,476**2]+[(230*.415*np.sqrt(3))**2]*47)
 for i in range(3):
  q=np.flatnonzero(~(passed|failed))
  y,v=sweep(d[q],l[q])
  bad=(v<.95)|(l[q]>cap).any(1)
  failed[q[bad]]=True
  q=q[~bad]
  l[q]=y[~bad]
  b=l[q]*(1+10.**(-i))
  w,m=sweep(d[q],b)
  ok=(b<=cap).all(1)&(m>=.95)&(w<=b).all(1)
  passed[q[ok]]=True
  print(i+1,passed.sum(),failed.sum(),sum(~(passed|failed)),sum(failed&feasible(Z)))
 assert np.array_equal(passed,feasible(R)) and np.array_equal(failed,~feasible(R))
