from stats import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as p
from matplotlib.collections import PolyCollection
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch
ink='#132e45'; teal='#007e78'; gold='#bd610c'; red='#df483e'; blue='#2362be'
land='#f4f4ed';sea='#d6e6ec'
p.rcParams.update({'font.size':12,'axes.titleweight':'bold','text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'xtick.major.size':0,'ytick.major.size':0,'axes.axisbelow':True,'legend.frameon':False})
coast=json.load(open('data/coast.json'))
def save(name):
 p.savefig('outputs/figures/'+name+'.png',dpi=230,bbox_inches='tight',pad_inches=.13)
 p.close()
def base(ax,box=(-74.03,-73.93,40.687,40.795)):
 ax.set_facecolor(sea)
 ax.add_collection(PolyCollection(coast,facecolor=land,edgecolor='none'))
 x,r,y,t=box
 ax.set(xlim=(x,r),ylim=(y,t),aspect=1.32,xticks=[],yticks=[])
 x+=(r-x)*.05;y+=(t-y)*.045
 ax.plot([x,x+1/84],[y,y],color=ink,lw=2,zorder=5)
 ax.text(x,y+.001,'1 km',fontsize=9,zorder=6)
def dots(ax,h,f=1,tide=False):
 v=N[h] if tide else E[0,h].sum(1)
 ax.scatter(X,Y,s=f*abs(v),c=np.where(v>0,red,blue) if tide else teal,alpha=.72,linewidths=0)
def key(factor,tide=False):
 tags=[(20,red,'+20 in'),(20,blue,'-20 out'),(80,blue,'-80 out')] if tide else [(25,teal,'25'),(100,teal,'100')]
 p.gcf().legend(handles=[Line2D([],[],marker='o',ls='',color=c,ms=np.sqrt(factor*v),label=l) for v,c,l in tags],loc='upper center',bbox_to_anchor=(.5,.025),ncol=3,title=('Net returns' if tide else 'Pickups + returns')+' per weekday in the hour')
def line(ax):
 for a,c,l in zip(A,[teal,gold],['Weekday','Weekend']):
  ax.plot(a/1000,color=c,lw=2.6,label=l)
 ax.set(xticks=range(0,24,2),xlim=(-.3,23.3),ylim=(0,20),ylabel='Starts / day (k)',xlabel='Local hour')
 ax.grid(axis='y',alpha=.3);ax.legend(loc='upper left')
hours=[3,8,12,17,23]
fig=p.figure(figsize=(14,6.4))
gs=fig.add_gridspec(2,5,height_ratios=[2.2,1],hspace=.28,wspace=.045)
for j,h in enumerate(hours):
 ax=fig.add_subplot(gs[0,j]);base(ax);dots(ax,h,.46);ax.set_title(f'{h:02}:00')
ax=fig.add_subplot(gs[1,:])
ax.fill_between(range(24),A[0]/1000,color='#d8efeb')
ax.plot(A[0]/1000,color=teal,lw=2.5)
ax.scatter(hours,A[0,hours]/1000,color=ink,s=58)
ax.set(xlim=(-.2,23.3),xticks=range(24),ylabel='Starts / day (k)',yticks=[0,10,20])
ax.grid(axis='y',alpha=.3);key(.46);save('hero')
for h in hours:
 fig,ax=p.subplots(figsize=(6,7));base(ax);dots(ax,h,1.9);ax.set_title(f'Weekday   /   {h:02}:00');key(1.9);save(f'map{h:02}')
fig,(ax,b)=p.subplots(2,1,figsize=(12,6),layout='constrained')
im=ax.imshow(H.sum(2)/np.array(D['days'])[:,None]/1000,aspect='auto',cmap=LinearSegmentedColormap.from_list('sea',['#f2f7f6','#7acdb9','#007876',ink]),vmin=0)
ax.set(xticks=range(24),yticks=range(7),yticklabels='Mon Tue Wed Thu Fri Sat Sun'.split())
fig.colorbar(im,ax=ax,label='Starts / day (k)')
line(b);save('clock')
fig,aa=p.subplots(1,2,figsize=(11,5.3))
for ax,h in zip(aa,[8,17]):
 base(ax,(-74.023,-73.942,40.7,40.78));dots(ax,h,6,True)
 ax.set_title(f'{h:02}:00    /    Net returns')
 k=ids['6492.08']
 ax.annotate(f'9 Ave & W 33 St\n{N[h,k]:+.1f}',(X[k],Y[k]),(-74.021,40.773),fontsize=11,arrowprops=dict(arrowstyle='-',color=ink),bbox=dict(fc='white',ec='none',alpha=.88))
key(6,True);save('tide')
fig,aa=p.subplots(1,2,figsize=(12,5),layout='constrained')
for ax,h in zip(aa,[8,17]):
 r=[t for t in D['od'] if t[:2]==[0,h]]
 base(ax,(-74.04,-73.906,40.67,40.788))
 for _,_,i,j,c,total in r[::-1]:
  a,b=ids[i],ids[j]
  ax.add_patch(FancyArrowPatch((X[a],Y[a]),(X[b],Y[b]),connectionstyle='arc3,rad=.22',arrowstyle='-|>',mutation_scale=13,lw=c/40,color=gold if c==r[0][-2] else teal,shrinkA=0,shrinkB=0))
 ax.set_title(f'{h:02}:00    /    {sum(t[4] for t in r)/total:.2%} of interstation trips')
 ax.legend(handles=[Line2D([],[],color=teal,lw=n/40,label=f'{n} rides') for n in (40,120)]+[Line2D([],[],color=gold,label='Highest count')],loc='lower right',fontsize=10,facecolor='white',frameon=True)
fig.savefig('outputs/figures/od.png',dpi=230,bbox_inches='tight',pad_inches=.13)
# Keep a fixed locator on both maps, even when no top-20 trip touches this station.
fig.set_size_inches(10,5)
k=ids['6492.08']
for ax,h in zip(aa,[8,17]):
 ax.set_title(f'{h:02}:00',fontsize=18)
 ax.scatter(X[k],Y[k],s=210,facecolors='none',edgecolors=ink,linewidths=2,zorder=5)
 ax.annotate('9 Ave & W 33 St',(X[k],Y[k]),(-74.037,40.778),fontsize=12,weight='bold',
             arrowprops=dict(arrowstyle='-',color=ink,shrinkB=8),zorder=6)
save('od_focus')
fig,axes=p.subplots(2,2,figsize=(12,6),layout='constrained')
for w,ax in enumerate(axes[0]):
 for j,(c,l) in enumerate([(ink,'Member'),('#aa4685','Casual')]):
  ax.plot(U[w,:,j]/U[w,:,j].sum()*100,color=c,label=l,lw=2.5)
 ax.set(xticks=range(0,24,3),ylim=(0,11),ylabel='Within group (%)',title=['Weekday departures by hour','Weekend departures by hour'][w])
 ax.grid(axis='y',alpha=.25);ax.legend(loc='upper left',fontsize=10)
ax,b=axes[1]
for g,c in zip(['member','casual'],[ink,'#aa4685']):
 z=np.cumsum([n for k,m,n in D['cdf'] if k==g])
 ax.plot(range(61),np.r_[0,z[:60]]/z[-1]*100,c=c,lw=2.5,label=g.title())
ax.set(title='Share completed within t minutes',xlabel='Minutes',ylabel='Cumulative (%)');ax.legend(loc='lower right');ax.grid(alpha=.25)
for j,(bike,c) in enumerate(zip(['classic_bike','electric_bike'],['#99b7c9','#415f77'])):
 vals=[sum(n for k,t,w,n,_ in D['types'] if k==g and t==bike)/1e6 for g in ['member','casual']]
 b.bar(np.arange(2)+j*.32,vals,.31,color=c,label=bike.split('_')[0].title())
b.set(xticks=[.16,1.16],xticklabels=['Member','Casual'],ylabel='Trips (millions)',title='September departures');b.legend()
save('users')
fig,(a,b)=p.subplots(1,2,figsize=(11,3.3),layout='constrained')
a.bar(range(7),H.sum((1,2))/D['days']/1000,color=[teal]*5+[gold]*2)
a.set(xticks=range(7),xticklabels='Mon Tue Wed Thu Fri Sat Sun'.split(),ylabel='Starts / day (k)',title='Daily volume by day of week')
for j,g in enumerate(['Member','Casual']):
 bars=b.barh(np.arange(2)+j*.32,U.sum(1)[:,j]/days/1000,.3,label=g,color=[ink,'#aa4685'][j])
 b.bar_label(bars,fmt='%.1f',padding=4)
b.set(yticks=[.16,1.16],yticklabels=['Weekday','Weekend'],xlabel='Starts / day (k)',xlim=(0,180),title='Daily volume by rider type');b.legend(loc='upper right')
save('overview')
fig,ax=p.subplots(figsize=(10,2.4),layout='constrained')
ax.barh([2,1,0],[E[0,8,ids['6492.08'],1],-E[0,8,ids['6492.08'],0],N[8,ids['6492.08']]],color=[red,blue,ink],height=.52)
ax.set(yticks=[2,1,0],yticklabels=['End time   →   In','Start time   →   −Out','In − Out   →   Net'],title='9 Ave & W 33 St    /    08:00–08:59    /    events per weekday',xlim=(-65,125))
ax.axvline(0,color=ink,lw=1);ax.bar_label(ax.containers[0],fmt='%+.1f',padding=4)
save('method')
