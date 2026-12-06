"""Verify actual chat/state logic in Chromium with a deliberately mocked 3D renderer.
This does not validate WebGL or visual animation. Test clock advances in 0.1 s steps."""
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
html=(root/'Nuestra-historia.html').read_text().replace("new URLSearchParams(location.search).has('test')",'true')
mock='<script>const store={};Object.defineProperty(window,"localStorage",{value:{getItem:k=>store[k]??null,setItem:(k,v)=>store[k]=String(v),removeItem:k=>delete store[k]}});</script>'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader']);p=b.new_page(viewport={'width':1200,'height':800});errors=[];p.on('pageerror',lambda e: errors.append(str(e)));p.set_content(html.replace('<head>','<head>'+mock,1));p.wait_for_function('window.__game && window.HistoryIntro')
 print('Real WebGL2 context:',p.evaluate("!!document.createElement('canvas').getContext('webgl2')"))
 p.evaluate('''() => {window.requestAnimationFrame=()=>0;window.cancelAnimationFrame=()=>{};History3D.Renderer=class{dispose(){} };Bedroom3D.Scene=class{frame(){return {phone:null,stats:{}}}};HistoryIntro.start()}''');p.wait_for_function('HistoryIntro.phase === "ready"',timeout=10000);p.evaluate('document.getElementById("introPlay").click()')
 result=p.evaluate('''() => {let before=0,chat=0,after=0,phases=[];while(HistoryIntro.phase!=="chat"&&before<100){HistoryIntro.testAdvance(1);before++;}while(HistoryIntro.phase!=="wait"&&chat<1200){HistoryIntro.testAdvance(1);chat++;}const rows=document.querySelectorAll('.chat-row').length,story=!!document.querySelector('.story-preview');document.getElementById('chatExit').click();while(HistoryIntro.phase!=="done"&&after<300){if(phases.at(-1)!==HistoryIntro.phase)phases.push(HistoryIntro.phase);HistoryIntro.testAdvance(1);after++;}return {before:before/10,chat:chat/10,after:after/10,rows,story,phase:HistoryIntro.phase,menu:__game.state,phases,durations:HistoryIntro.durations}}''')
 print(result);assert result['rows']==23 and result['story'];assert result['phase']=='done' and result['menu']=='MENU';assert 17.4<=result['after']<=18.8;assert 50<=result['chat']<=52;assert 5.9<=result['before']<=6.2;assert not errors,errors;print('PASS: complete chat and state progression, mocked 3D, no JS exceptions');b.close()
