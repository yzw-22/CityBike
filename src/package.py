from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
name='Visualization Appendix'
paths=[Path(s) for s in ['.gitignore','README.md','index.html','build.sh','requirements.txt','report/main.tex']]
for d in ['src','data','outputs','docs','presentation','tests']:
 paths.extend(p for p in Path(d).rglob('*') if p.is_file() and p.suffix in ['.md','.html','.json','.png','.pptx','.mjs','.py'])
target=Path(name+'.zip')
with ZipFile(target,'w',ZIP_DEFLATED) as z:
 for p in sorted(paths):z.write(p,name+'/'+str(p))
with ZipFile(target) as z:
 assert not z.testzip() and target.stat().st_size<50000000
 print(len(z.namelist()),target.stat().st_size)
