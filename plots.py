from study import *
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
plt.rcParams.update({'font.size':9,'axes.spines.right':False,'axes.spines.top':False,'axes.labelcolor':'#183449','axes.edgecolor':'#afbbc3','pdf.fonttype':42})
blue,teal,red,gold,light='#163c60','#008677','#c24a28','#cf9227','#b4c8d3'
R=np.array([np.load('run%d.npy'%i) for i in range(10)])
F=np.array([feasible(r) for r in R]);common=F[[0,1,2,3,4,5,6,8,9]].all(0)
def save(n):
 plt.tight_layout();plt.savefig(n+'.pdf',bbox_inches='tight',metadata={'Creator':None,'CreationDate':None});plt.close()
labels=['Base','Low','Moderate','High','GA','PSO']
Q=ref*5.;Q[:,8]=ref[:,8]*7;Q[4:]=np.sign(ref[4:])*5
r,v=solve(ref,2,custom=22*ref+1j*Q)
fig,ax=plt.subplots(1,2,figsize=(7.2,2.65),gridspec_kw={'width_ratios':[1.4,1]})
for i,c in enumerate([blue,gold,'#7d628b',red,teal,'#428bc1']):
 ax[0].plot(np.arange(1,49),np.sort(data[1:,3+i]),label=labels[i],color=c,lw=1.6)
ax[0].axhline(.95,ls=':',c='k');ax[0].legend(frameon=False,ncol=2,fontsize=7);ax[0].set(xlabel='LV bus rank within each case',ylabel='Voltage (p.u.)')
for i in range(6):
 e=(v[i,1:]-data[1:,3+i])*1000
 ax[1].plot([min(e),max(e)],[i,i],color=light,lw=3);ax[1].scatter(e.mean(),i,color=blue,s=23)
ax[1].set(yticks=range(6),yticklabels=labels,xlabel='Model minus report (mp.u.)');ax[1].invert_yaxis();ax[1].axvline(0,c=red,ls=':')
save('profiles')
fig,ax=plt.subplots(1,2,figsize=(7.2,2.75))
for q,c,l in [(F[0]&~F[2],red,'Fail at fixed power'),(F[2],teal,'Pass both')]:
 ax[0].scatter(R[0,q,0],R[2,q,0],s=3,color=c,alpha=.55,rasterized=True,label=l)
 ax[1].hist(110-R[0,q,2],bins=np.linspace(4.8,10,28),histtype='step',linewidth=1.6,color=c)
ax[0].axhline(.95,ls=':',c=blue);ax[0].legend(frameon=False,fontsize=7,markerscale=3);ax[0].set(xlabel='Fixed impedance minimum (p.u.)',ylabel='Fixed power minimum (p.u.)');ax[1].set(xlabel='Shortfall from 110 kW under fixed Z (kW)',ylabel='Layouts')
save('mismatch')
fig,ax=plt.subplots(1,2,figsize=(7.2,2.8))
for q,c,l in [(F[2]&~common,light,'Nominal only'),(common,teal,'Nine cases')]:
 ax[0].scatter(R[2,q,1],1000*(R[2,q,0]-.95),color=c,s=6,label=l,rasterized=True)
ax[0].legend(frameon=False,fontsize=8);ax[0].set(xlabel='Loss at 110 kW (kW)',ylabel='Margin above 0.95 (mp.u.)')
t=np.linspace(.95,.96105,400)
for mask,c,l in [(F[2],blue,'Nominal'),(common,teal,'Nine cases')]:
 y=[R[2,mask&(R[2,:,0]>=w),1].min(initial=np.inf) for w in t]
 ax[1].step((t-.95)*1000,y,color=c,lw=1.8,label=l)
ax[1].legend(frameon=False,fontsize=8);ax[1].set(xlabel='Required extra margin (mp.u.)',ylabel='Least nominal loss (kW)')
save('frontier')
fig,ax=plt.subplots(figsize=(7,2.5))
idx=[2,3,4,5,6,7]
A=np.vstack([ref[3:],X[R[2,:,1].argmin()],X[np.where(common,R[2,:,1],1e6).argmin()],X[R[2,:,0].argmax()]])
M=np.array([solve(A,*scenarios[i])[0][:,0] for i in idx]).T*1000-950
ax.imshow(M,cmap=LinearSegmentedColormap.from_list('v',[red,'#fffaf0',teal]),aspect='auto',vmin=-12,vmax=12)
for (i,j),val in np.ndenumerate(M):ax.text(j,i,'%+.2f'%val,ha='center',va='center',color='white' if abs(val)>7 else blue)
ax.set(xticks=range(6),xticklabels=['Nominal','PF 0.95','PF 1.00','Load ×1.2','T1 5.75%','Joint'],yticks=range(6),yticklabels=['High','GA','PSO','Least loss','Nine-case','Max voltage'])
save('stress')
fig,ax=plt.subplots(1,2,figsize=(7.2,2.65))
for a,c,l in [(0,blue,'Fixed power'),(2,red,'Fixed impedance')]:
 r=solve(A,a)[0]
 ax[0].plot(r[:,2],range(6),'o',color=c,label=l);ax[1].plot(r[:,1],range(6),'o',color=c)
for i,b in enumerate(ax):
 b.set_yticks(range(6),['High','GA','PSO','Least loss','Nine-case','Max voltage'] if i==0 else []);b.invert_yaxis();b.grid(axis='y',color='#dfebef');b.set_axisbelow(True)
ax[0].set_xlabel('Charger input (kW)');ax[1].set_xlabel('Feeder loss (kW)');fig.legend(loc='upper center',ncol=2,frameon=False,bbox_to_anchor=(.5,1.1))
save('service')
fig,ax=plt.subplots(figsize=(7,2.45))
for a,c,l in [(0,blue,'Fixed power'),(2,red,'Fixed impedance')]:
 y=np.array([solve(A,a,.98,g)[0][:,0] for g in np.linspace(.9,1.4,101)])
 for j,ls,name in [(3,'-','least loss'),(4,'--','nine-case')]:ax.plot(np.linspace(.9,1.4,101),y[:,j],color=c,ls=ls,label=l+', '+name)
ax.axhline(.95,c='k',ls=':');ax.legend(frameon=False,fontsize=8,ncol=2);ax.set(xlabel='Background demand multiplier',ylabel='Minimum voltage (p.u.)',ylim=(.942,.968))
save('loading')
for j in [3,4]:
 lo,hi=1,1.5
 for k in range(32):
  mid=(lo+hi)/2
  if solve(A[[j]],0,.98,mid)[0][0,0]>=.95:lo=mid
  else:hi=mid
 print(lo)
print(M)
