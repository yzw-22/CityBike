import json,sys
from pathlib import Path
rings=[]
for f in json.load(open(sys.argv[1]))['features']:
 for p in f['geometry']['coordinates']:
  ring=[]
  for x,y,*_ in p[0]:
   pt=[round(x,4),round(y,4)]
   if not ring or pt!=ring[-1]:ring.append(pt)
  if len(ring)>5:rings.append(ring)
Path('data/coast.json').write_text(json.dumps(rings,separators=(',',':')))
