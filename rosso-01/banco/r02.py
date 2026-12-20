# ROSSO-02 · percorso «ROSSO ti premia» sul banco LOCALE (sito vero, dati finti, rete esterna chiusa). Nessun ordine reale.
import asyncio,json,sys,urllib.request
from playwright.async_api import async_playwright
PORT=sys.argv[1];B='http://127.0.0.1:'+PORT;OUT='/home/claude/rosso-local/shots/r02-'
async def flow(p,tag,w,h,loc,email_in_data,want,type_email=None,shots=True):
  b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':w,'height':h},is_mobile=w<700,has_touch=w<700,locale=loc);pg=await ctx.new_page();errs=[];posts=[];quotes=[]
  pg.on('pageerror',lambda e:errs.append(str(e)[:140]))
  async def rt(r):
    u=r.request.url
    if u.startswith(B):
      if r.request.method=='POST' and u.endswith('/api/order'): posts.append(json.loads(r.request.post_data or '{}'))
      if u.endswith('/api/order/quote'): quotes.append(1)
      return await r.continue_()
    return await r.abort()
  await pg.route('**/*',rt)
  tap=(lambda l:l.tap()) if w<700 else (lambda l:l.click())
  await pg.goto(B+'/#/menu');await pg.wait_for_timeout(2500)
  d=pg.locator('#v3door .v3rd')
  if await d.count(): await tap(d);await pg.wait_for_timeout(2700)
  elif await pg.locator('#v3door').count(): await pg.wait_for_timeout(3600)
  for _ in range(3):
    await tap(pg.locator('#v3ad'));await pg.wait_for_timeout(650)
  await tap(pg.locator('#v3go'));await pg.wait_for_timeout(1000)
  await tap(pg.locator('#v3cart .v3b.red').first);await pg.wait_for_timeout(800)
  await tap(pg.locator('#v3cart [data-m="pickup"], #v3cart [data-mode="pickup"]').first) if await pg.locator('#v3cart [data-m="pickup"], #v3cart [data-mode="pickup"]').count() else None
  await tap(pg.locator('#v3cart .bf .v3b.red'));await pg.wait_for_timeout(800)
  await pg.fill('#v3cnm','Cliente Finto');await pg.fill('#v3cph','470000012')
  if email_in_data: await pg.fill('#v3cem',email_in_data)
  res={'riga_commerciale_nei_dati':await pg.locator('.v3emh').count()}
  if shots: await pg.screenshot(path=OUT+tag+'-1-dati.png')
  sl=pg.locator('#v3cart [data-sl]').nth(2);await tap(sl)
  await tap(pg.locator('#v3go3'));await pg.wait_for_timeout(1500)
  box=pg.locator('#v3rw');res['riquadro_visibile']=await box.is_visible()
  if res['riquadro_visibile']:
    res['riquadro']=(await box.inner_text()).replace('\n',' | ')[:160];res['campo_email_nel_riquadro']=await pg.locator('#v3rwe').count()
  res['invio_visibile_senza_scorrere']=await pg.eval_on_selector('#v3cs','e=>{const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}')
  if shots: await pg.screenshot(path=OUT+tag+'-2-riepilogo.png')
  if want and res['riquadro_visibile']:
    if type_email=='sbagliata':
      await pg.fill('#v3rwe','non-una-email');await tap(pg.locator('#v3rwb'));await pg.wait_for_timeout(250);res['errore_email']=await pg.inner_text('#v3rwr')
      await pg.fill('#v3rwe','nuova@x.be')
    elif type_email: await pg.fill('#v3rwe',type_email)
    await tap(pg.locator('#v3rwb'));await pg.wait_for_timeout(300);res['attivato']=await pg.eval_on_selector('#v3rw','e=>e.classList.contains("on")')
    if shots: await pg.screenshot(path=OUT+tag+'-3-attivato.png')
  await tap(pg.locator('#v3chk'));await pg.wait_for_timeout(200)
  await pg.route('https://api.whatsapp.com/**',lambda r:r.abort())
  await tap(pg.locator('#v3cs'));await pg.wait_for_timeout(900)
  res['riga_dopo_invio']=(await pg.inner_text('.v3rwd')) if await pg.locator('.v3rwd').count() else ''
  if shots: await pg.screenshot(path=OUT+tag+'-4-inviato.png')
  res['inviato']=[{'pts':x.get('pts'),'email':bool(x.get('email'))} for x in posts];res['stime_chieste']=len(quotes);res['errori']=errs
  print(tag,json.dumps(res,ensure_ascii=False));await b.close()
async def main():
  mode=sys.argv[2]
  async with async_playwright() as p:
    if mode=='ok':
      await flow(p,'nuovo-390',390,844,'fr-BE',None,True,'sbagliata')
      await flow(p,'iscritto-390',390,844,'it-IT','laura@x.be',True)
      await flow(p,'noninteressato-390',390,844,'fr-BE','laura@x.be',False)
      await flow(p,'nuovo-320',320,640,'fr-BE',None,True,'nuova2@x.be')
      await flow(p,'nuovo-1280',1280,800,'en-GB',None,True,'nuova3@x.be')
      await flow(p,'nl-390',390,844,'nl-BE','laura@x.be',True,shots=True)
    else:
      await flow(p,'youfive-spento-390',390,844,'fr-BE','laura@x.be',True)
asyncio.run(main())
