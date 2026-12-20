# ROSSO-01 · percorso menu → carrello → modalità → dati → riepilogo sul banco LOCALE (nessun ordine inviato, nessuna rete esterna)
import asyncio,json,sys
from playwright.async_api import async_playwright
OUT='./shots/cand-'
async def run(p,name,vp,mobile):
  b=await p.chromium.launch();log=[];ext=set()
  ctx=await b.new_context(viewport=vp,is_mobile=mobile,has_touch=mobile,locale='it-IT')
  pg=await ctx.new_page();pg.on('pageerror',lambda e:log.append('ERR '+str(e)[:150]))
  async def rt(r):
    u=r.request.url
    if u.startswith('http://127.0.0.1:8788'):
      if r.request.method=='POST' and '/api/order' in u and '/menu' not in u: log.append('ORDINE INVIATO (non atteso)')
      return await r.continue_()
    ext.add(u.split('/')[2]);return await r.abort()
  await pg.route('**/*',rt)
  await pg.goto('http://127.0.0.1:8788/#/menu');await pg.wait_for_timeout(2500)
  door=await pg.query_selector('#v3door')
  if door: await door.click();await pg.wait_for_timeout(1800)
  tap=(lambda loc: loc.tap()) if mobile else (lambda loc: loc.click())
  async def add(dish=None,cat=None):
    if cat: await tap(pg.get_by_role('navigation',name='Categorie').get_by_role('button',name=cat));await pg.wait_for_timeout(700)
    if dish: await tap(pg.get_by_role('option',name=dish,exact=True));await pg.wait_for_timeout(700)
    await tap(pg.get_by_role('button',name='AGGIUNGI').first);await pg.wait_for_timeout(900)
  await add();await add('Diavola');await add('Coca-Cola','Bibite')
  await pg.screenshot(path=OUT+name+'-1-menu.png')
  await tap(pg.get_by_role('button',name='INVIA').first);await pg.wait_for_timeout(1200)
  cart=await pg.inner_text('#v3cart');res={'carrello_30_50':'30,50' in cart}
  await pg.screenshot(path=OUT+name+'-2-carrello.png')
  await tap(pg.get_by_role('button',name='COMPLETA IL MIO ORDINE'));await pg.wait_for_timeout(900)
  await tap(pg.get_by_role('button',name='Asporto'));await pg.wait_for_timeout(300)
  await pg.screenshot(path=OUT+name+'-3-modalita.png')
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  await pg.fill('#v3cnm','Cliente Finto');await pg.fill('#v3cph','12')
  await tap(pg.locator('#v3cart [data-sl="19:15"]'));await pg.wait_for_timeout(200)
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  res['errore_recapito_mostrato']=await pg.locator('#v3cph').count()==1
  res['orario_dopo_errore']=await pg.eval_on_selector('#v3cw','e=>e.value')
  res['orario_evidenziato_dopo_errore']=await pg.eval_on_selector('#v3cart [data-sl="19:15"]','e=>e.classList.contains("on")')
  await pg.screenshot(path=OUT+name+'-4-dati-errore.png')
  await pg.fill('#v3cph','470000002');await pg.wait_for_timeout(200)
  res['orario_dopo_correzione']=await pg.eval_on_selector('#v3cw','e=>e.value')
  res['orario_evidenziato_dopo_correzione']=await pg.eval_on_selector('#v3cart [data-sl="19:15"]','e=>e.classList.contains("on")')
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(1000)
  t=await pg.inner_text('#v3cart');res['riepilogo_ritiro_30_50']='30,50' in t;res['riepilogo_ritiro_orario_19_15']='19:15' in t
  await pg.screenshot(path=OUT+name+'-5-riepilogo-ritiro.png')
  for _ in range(2):
    await tap(pg.get_by_role('button',name='Indietro'));await pg.wait_for_timeout(700)
  await tap(pg.get_by_role('button',name='Consegna'));await pg.wait_for_timeout(300)
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  res['orario_dopo_cambio_modalita']=await pg.eval_on_selector('#v3cw','e=>e.value')
  await pg.fill('#v3cad','Rue de la Preuve 1, 1400 Nivelles')
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(1000)
  if await pg.locator('#v3cad').count():
    res['verifica_indirizzo_esterna_non_disponibile']=True
    await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(1200)
  t=await pg.inner_text('#v3cart');res['riepilogo_consegna_33_50']='33,50' in t;res['riepilogo_consegna_riga_3_00']='3,00' in t
  await pg.screenshot(path=OUT+name+'-6-riepilogo-consegna.png')
  res['log']=log;res['host_esterni_bloccati']=sorted(ext)
  print(name,json.dumps(res,ensure_ascii=False));await b.close()
async def main():
  async with async_playwright() as p:
    await run(p,'tel390',{'width':390,'height':844},True)
    await run(p,'tel320',{'width':320,'height':640},True)
    await run(p,'pc1280',{'width':1280,'height':800},False)
asyncio.run(main())
