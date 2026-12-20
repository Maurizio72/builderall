# Porta con tiramisù che si apre in due + riquadro tiramisù/obiettivo nel menu, sul banco LOCALE.
import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1];OUT='/home/claude/rosso-local/shots/'
IMG='s3.eu-west-1.amazonaws.com/com.ikentoo.prod.rich-content-store/'
async def run(p,w,h,tag):
  b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=True,has_touch=True,locale='fr-BE');pg=await ctx.new_page();errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e)[:150]))
  PH=open('/tmp/tira_ph.png','rb').read()
  async def rt(r):
    u=r.request.url
    if u.startswith('http://127.0.0.1:'+PORT): return await r.continue_()
    if IMG in u: return await r.fulfill(status=200,content_type='image/png',body=PH)  # segnaposto locale: l'immagine vera non è raggiungibile dal banco
    return await r.abort()
  await pg.route('**/*',rt)
  await pg.goto('http://127.0.0.1:'+PORT+'/#/menu');await pg.wait_for_timeout(3000)
  res={'porta':await pg.locator('#v3door').count(),'tiramisu_sulla_porta':await pg.locator('#v3door .dti').count()}
  await pg.screenshot(path=OUT+'tira-%s-1-porta.png'%tag)
  await pg.locator('#v3door .v3rd').tap();await pg.wait_for_timeout(750);await pg.screenshot(path=OUT+'tira-%s-2-apertura.png'%tag)
  await pg.wait_for_timeout(2600);res['porta_tolta']=await pg.locator('#v3door').count()==0
  res['riquadro']=await pg.locator('#stira').is_visible();res['testo_iniziale']=await pg.inner_text('#stirat')
  await pg.screenshot(path=OUT+'tira-%s-3-menu.png'%tag)
  await pg.locator('#stira').tap();await pg.wait_for_timeout(300);res['fumetto']=(await pg.inner_text('.stg-tirah'))[:60];await pg.screenshot(path=OUT+'tira-%s-4-fumetto.png'%tag)
  add=pg.locator('#v3ad')
  await add.tap();await pg.wait_for_timeout(700);res['dopo_1']=await pg.inner_text('#stirat');res['verde_dopo_1']=await pg.eval_on_selector('#stira','e=>e.classList.contains("goal")')
  for _ in range(7):
    await add.tap();await pg.wait_for_timeout(600)
  res['dopo_5']=await pg.inner_text('#stirat');res['verde_dopo_5']=await pg.eval_on_selector('#stira','e=>e.classList.contains("goal")')
  box=await pg.eval_on_selector('#stira','e=>{const r=e.getBoundingClientRect(),p=e.parentNode.getBoundingClientRect();return [Math.round(r.left),Math.round(r.right),Math.round(p.right),innerWidth,document.documentElement.scrollWidth]}')
  res['riquadro_dentro_lo_schermo']=box[1]<=box[3] and box[4]<=box[3];res['misure']=box
  await pg.screenshot(path=OUT+'tira-%s-5-obiettivo.png'%tag);res['errori']=errs
  print(tag,json.dumps(res,ensure_ascii=False));await b.close()
async def main():
  async with async_playwright() as p:
    await run(p,390,844,'390');await run(p,320,640,'320')
asyncio.run(main())
