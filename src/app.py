from pathlib import Path
import json
page=Path('src/page.html').read_text()
for token,file in [('PULSE','processed/pulse'),('COAST','coast')]:
 data=Path('data/'+file+'.json').read_text()
 if token=='PULSE':
  payload=json.loads(data)
  payload.pop('od',None)
  data=json.dumps(payload,separators=(',',':'),ensure_ascii=False)
 page=page.replace('@'+token,data)
Path('index.html').write_text(page)
