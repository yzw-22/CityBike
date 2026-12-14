from zipfile import ZipFile,ZIP_DEFLATED
from pathlib import Path
p=Path('.build/candidate.pptx')
with ZipFile(p) as z:parts={i:z.read(i) for i in z.namelist()}
with ZipFile(p,'w',ZIP_DEFLATED) as z:
 for k,v in parts.items():
  if k.startswith('ppt/slides/slide') and k.endswith('.xml'):
   v=v.replace(b"</a:rPr><a:t>",b'<a:latin typeface="Arial"/><a:ea typeface="PingFang SC"/></a:rPr><a:t>')
   v=v.replace(b'<a:r><a:t>',b'<a:r><a:rPr><a:latin typeface="Arial"/><a:ea typeface="PingFang SC"/></a:rPr><a:t>')
  z.writestr(k,v)
