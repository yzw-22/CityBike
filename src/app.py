from pathlib import Path
page=Path('src/page.html').read_text()
for token,file in [('PULSE','processed/pulse'),('COAST','coast')]:
 page=page.replace('@'+token,Path('data/'+file+'.json').read_text())
Path('index.html').write_text(page)
