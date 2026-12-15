from stats import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as p
from matplotlib.collections import PolyCollection
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.lines import Line2D
from matplotlib.font_manager import FontProperties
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
fig,axes=p.subplots(2,2,figsize=(12,6),layout='constrained')
for w,ax in enumerate(axes[0]):
 for j,(c,l) in enumerate([(ink,'Member'),('#aa4685','Casual')]):
  ax.plot(U[w,:,j]/days[w],color=c,label=l,lw=2.5)
 ax.set(xticks=range(0,24,3),ylabel='Trips per day',title=['Weekday departures by hour','Weekend departures by hour'][w])
 ax.grid(axis='y',alpha=.25);ax.legend(loc='upper left',fontsize=10)
ax,b=axes[1]
for g,c in zip(['member','casual'],[ink,'#aa4685']):
 counts=np.zeros(61)
 for k,m,n in D['cdf']:
  if k==g and m<=60: counts[int(m)]=n
 z=np.cumsum(counts)
 total=sum(r[3] for r in D['types'] if r[0]==g)
 ax.plot(range(61),z/total*100,c=c,lw=2.5,label=g.title())
ax.set(title='Trips completed within t minutes',xlabel='Minutes',ylabel='Cumulative share (%)',xlim=(0,60),ylim=(0,100));ax.legend(loc='lower right');ax.grid(alpha=.25)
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
fig,axes=p.subplots(1,2,figsize=(11,3.2),sharex=True,layout='constrained')
k=ids['6492.08']
cjk=FontProperties(family='Hiragino Sans GB')
for ax,h in zip(axes,[8,17]):
 vals=[E[0,h,k,1],-E[0,h,k,0],N[h,k]]
 ax.barh([2,1,0],vals,color=[red,blue,ink],height=.55)
 ax.set(yticks=[2,1,0],yticklabels=['还车（到达）','借车（出发）','净流量'],title=f'{h:02}:00–{h:02}:59')
 if h==8:
  for label in ax.get_yticklabels(): label.set_fontproperties(cjk)
 ax.axvline(0,color=ink,lw=1)
 for y,v in zip([2,1,0],vals):
  ax.annotate(f'{v:+.1f}',(v,y),xytext=(5 if v>=0 else -5,0),textcoords='offset points',ha='left' if v>=0 else 'right',va='center',fontsize=10)
axes[0].set_xlim(-160,160)
axes[1].set_yticklabels([])
axes[1].tick_params(left=False)
axes[0].set_xlabel('工作日均事件数',fontproperties=cjk)
axes[1].set_xlabel('工作日均事件数',fontproperties=cjk)
fig.suptitle('9 Ave & W 33 St 工作日早晚高峰净流量',fontproperties=cjk,fontweight='bold')
save('method')
