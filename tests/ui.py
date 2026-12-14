from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(channel='chrome')
 page=b.new_page(viewport={'width':1200,'height':850})
 errors=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto(Path('index.html').resolve().as_uri())
 page.locator('canvas').hover()
 page.click('#play');page.wait_for_timeout(1150);page.click('#play')
 assert page.inner_text('#hour')=='09:00'
 for w in range(2):
  page.select_option('#day',index=w)
  for m in range(5):page.select_option('#metric',index=m)
  assert page.locator('#list div').count()==20
 assert not errors,errors
 b.close()
