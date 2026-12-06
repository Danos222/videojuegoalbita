"""Check real DOM layout and gameplay menu at windowed desktop and mobile sizes."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
html=(root/'Nuestra-historia.html').read_text().replace("new URLSearchParams(location.search).has('test')",'true')
old=Path(sys.argv[1]).read_text().replace("new URLSearchParams(location.search).has('test')",'true') if len(sys.argv)>1 else None
mock='<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>null,setItem:()=>{},removeItem:()=>{}}});</script>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);
 for w,h in [(1920,1080),(2560,1440),(1366,768),(1280,720),(390,844)]:
  p=b.new_page(viewport={'width':w,'height':h});errors=[];p.on('pageerror',lambda e: errors.append(str(e)))
  def load(s):
   p.goto('about:blank');p.set_content(s.replace('<head>','<head>'+mock,1));p.wait_for_function('window.__game && document.querySelector("#start")');
   return p.evaluate('''() => {let s=document.querySelector('#stage').getBoundingClientRect(),m=document.querySelector('.panel.menu').getBoundingClientRect(),f=document.querySelector('footer').getBoundingClientRect();return {width:s.width,height:s.height,left:s.left,right:s.right,top:s.top,bottom:s.bottom,menu:m.width,menuHeight:m.height,footer:f.bottom,docWidth:document.documentElement.scrollWidth,docHeight:document.documentElement.scrollHeight,buttonFont:parseFloat(getComputedStyle(document.querySelector('#start')).fontSize)}}''')
  a=load(old) if old else None;v=load(html);print(f'{w}x{h}: {v["width"]:.0f} px; menu {v["menu"]:.0f} px; button {v["buttonFont"]:.1f}; footer bottom {v["footer"]:.0f}', f'(v17: {a["width"]:.0f} px)' if a else '')
  assert v['left']>=0 and v['right']<=w and v['docWidth']<=w+1 and v['footer']<=h+1
  if a and w>=1366: assert v['width']>a['width'] and v['menu']>=a['menu']
  if a and w<651: assert v['width']==a['width']
  assert not errors,errors
  if w==1920:
   (root/'capturas').mkdir(exist_ok=True);p.screenshot(path=str(root/'capturas'/'menu-v18.png'))
  p.click('#start');assert p.locator('#portrait1').is_visible();p.click('#chico');p.click('#go');p.wait_for_function('__game.state === "RUNNING"');assert p.locator('#lives').is_visible();p.close()
 b.close()
print('PASS: windowed layout, menu, selector and HUD at all five tested viewport sizes')
