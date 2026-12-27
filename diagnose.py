from study import *
R=np.array([np.load('run%d.npy'%i) for i in range(10)])
F=np.array([feasible(r) for r in R])
np.set_printoptions(precision=6,suppress=True)
for u,r in enumerate(R):
 if not F[u].any():
  print(u,"No feasible layout",r[:,0].max());continue
 j=np.where(F[u],r[:,1],np.inf).argmin()
 print(u, F[u].sum(),(r[:,0]>=.95).sum(),r[:,0].max(),label(j),r[j,:3],sum(F[u]&~F[2]),sum(F[2]&~F[u]))
for m in range(2,6):
 q=moves==m;f=q&F[2];print(m,q.sum(),F[0][q].sum(),f.sum(),max(R[2,q,0]))
 if f.any():
  j=np.where(f,R[2,:,1],np.inf).argmin();print(label(j),R[2,j])
for u in [0,2,3,5,6,7]:
 print(u,solve(ref[3:],*scenarios[u])[0][:,:3])
Q=ref*5.;Q[:,8]=ref[:,8]*7;Q[4:]=np.sign(ref[4:])*5
r,v=solve(ref,2,custom=22*ref+1j*Q)
print('approx',r,abs(v-data[:,3:].T).max(1),abs(v-data[:,3:].T)[:,1:].mean(1))
print('unserved',np.percentile(110-R[0,F[0],2],[0,50,100]))
for i in [0,1,2,3,5,6,7]:
 j=R[i,:,0].argmax();print(i,label(j),R[i,j])
print('common',F[[0,1,2,3,4,5,6,8,9]].all(0).sum())
