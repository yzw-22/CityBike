import json,numpy as np
D=json.load(open('data/processed/pulse.json'))
S=D['stations']
ids={r[0]:k for k,r in enumerate(S)}
X,Y=np.array([r[2:4] for r in S]).T
H=np.zeros((7,24,2))
for d,h,g,n in D['hour']:H[d-1,h,int(g=='casual')]=n
U=np.array([H[:5].sum(0),H[5:].sum(0)])
days=np.array([sum(D['days'][:5]),sum(D['days'][5:])])
A=U.sum(2)/days[:,None]
E=np.zeros((2,24,len(S),2))
for w,h,i,o,a in D['events']:E[w,h,ids[i]]=[o,a]
E/=days[:,None,None,None]
N=np.diff(E[0],axis=-1).squeeze()
if __name__=='__main__':
 print(A.round(),A.sum(1),U[:,8]/U.sum(1))
 for h in [8,17,18]:
  k=E[0,h].sum(1).argmax()
  print(h,S[k],E[0,h,k])
  for j in N[h].argsort()[[0,-1]]:print(S[j][:4],N[[8,17,18],j])
  od=[r for r in D['od'] if r[:2]==[0,h]]
  print(od[0],sum(r[-2] for r in od)/od[0][-1])
 print([r for r in S if r[4]!=1][:4])
