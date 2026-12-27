from study import *
R=np.array([np.load('run%d.npy'%i) for i in range(10)])
F=np.array([feasible(r) for r in R])
common=F[[0,1,2,3,4,5,6,8,9]].all(0)
assert np.all(F==(R[:,:,0]>=.95))
assert np.all(F[8]==F[2])
print('gap',min(abs(R[2,:,0]-.95)))
q=F[0]&~F[2]
print('median',np.median(R[0,q,0]-R[2,q,0]))
for delta in [0,.0009,.001,.002]:
 print(delta,sum((R[0,:,0]>=.95+delta)&(R[2,:,0]<.95-delta)))
for m in range(2,6):
 q=common&(moves==m)
 print(m,q.sum(),R[2,q,1].min(initial=np.inf))
print(base.sum(),data[:,3:].min(0),(data[:,3:]<.95).sum(0))
with open('layouts.csv','w') as f:
 out=csv.writer(f)
 out.writerow(['double1','double2','single','moves','ninePass']+['pass%d'%j for j in range(10)]+['vZ','vI','vP','inputZkW','lossPkW'])
 out.writerows(zip(*np.array(names)[design].T,moves,common,*F,*R[:3,:,0],R[0,:,2],R[2,:,1]))
