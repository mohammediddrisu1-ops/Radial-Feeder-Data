from study import *
for count in range(3):
 sets=set()
 for keep in it.combinations(h,5-count):
  for add in it.combinations_with_replacement(range(2,49),count):
   k=tuple(sorted(keep+add))
   if len(set(k)&set(h))==5-count and max(k.count(a) for a in k)<=2:sets.add(k)
 A=np.array([x(k) for k in sorted(sets)])
 for a in [0,2]:
  r=solve(A,a)[0];print(count,a,len(A),feasible(r).sum(),r[:,0].max(),[names[i] for i in np.repeat(np.arange(49),A[r[:,0].argmax()])])
