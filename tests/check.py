import json,sys
sys.path.insert(0,'src')
from stats import *
audit=json.load(open('outputs/data_audit.json'))
assert len(audit['files'])==5 and sum(audit['files'].values())==audit['raw']==4982855
assert audit['raw']-audit['not sep(s)']==H.sum()==4982306
assert audit['duplicates']==0 and days.tolist()==[22,8]
assert np.allclose((E.sum((1,2))*days[:,None]).sum(0),audit['events'])
assert A[0,:12].argmax()==8 and A[0].argmax()==17 and A[1].argmax()==15
assert (N[8]*N[17]<0).sum()==1671 and len(S)==2435
for lo,hi,count,expected in [(40.745,40.765,65,[457.6,-521.1]),(40.72,40.735,62,[-421.1,279.4])]:
 mask=(X>=-74)&(X<=-73.98)&(Y>=lo)&(Y<hi)
 assert mask.sum()==count and np.allclose(N[[8,17]][:,mask].sum(1),expected,atol=.05)
assert sum(r[-1] for r in D['od'][::20])==audit['paired']-audit['loops']
assert all(r[2]!=r[3] for r in D['od'])
print('PASS')
