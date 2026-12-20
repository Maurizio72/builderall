# ROSSO-01 · controrevisione §3.4: orario 19:15 + nota + spunta → indietro → correzione recapito → cambio modalità; poi invio (doppio tocco) sul banco LOCALE.
import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1];NAME=sys.argv[2];OUT='./shots/'
async def run(p,vp,mobile,tag):
  b=await p.chromium.launch();log=[];posts=[]
  ctx=await b.new_context(viewport=vp,is_mobile=mobile,has_touch=mobile,locale='it-IT')
  pg=await ctx.new_page();pg.on('pageerror',lambda e:log.append('ERR '+str(e)[:150]))
  async def rt(r):
    u=r.request.url
    if u.startswith('http://127.0.0.1:'+PORT):
      if r.request.method=='POST' and u.endswith('/api/order'): posts.append(json.loads(r.request.post_data or '{}'))
      return await r.continue_()
    return await r.abort()
  await pg.route('**/*',rt)
  await pg.goto('http://127.0.0.1:'+PORT+'/#/menu');await pg.wait_for_timeout(2500)
  door=await pg.query_selector('#v3door')
  if door: await door.click();await pg.wait_for_timeout(1800)
  tap=(lambda loc: loc.tap()) if mobile else (lambda loc: loc.click())
  async def add(dish=None,cat=None):
    if cat: await tap(pg.get_by_role('navigation',name='Categorie').get_by_role('button',name=cat));await pg.wait_for_timeout(700)
    if dish: await tap(pg.get_by_role('option',name=dish,exact=True));await pg.wait_for_timeout(700)
    await tap(pg.get_by_role('button',name='AGGIUNGI').first);await pg.wait_for_timeout(900)
  await add();await add('Diavola');await add('Coca-Cola','Bibite')
  await tap(pg.get_by_role('button',name='INVIA').first);await pg.wait_for_timeout(1200)
  await tap(pg.get_by_role('button',name='COMPLETA IL MIO ORDINE'));await pg.wait_for_timeout(900)
  await tap(pg.get_by_role('button',name='Asporto'));await pg.wait_for_timeout(300)
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  await pg.fill('#v3cnm','Cliente Finto');await pg.fill('#v3cph','470000002');await pg.fill('#v3cno','Senza cipolla, citofono B')
  await tap(pg.locator('#v3cart [data-sl="19:15"]'));await pg.wait_for_timeout(200)
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  await tap(pg.locator('#v3chk'));await pg.wait_for_timeout(200)
  res={'A_riepilogo_19_15':'19:15' in await pg.inner_text('#v3cart'),'A_spunta':await pg.is_checked('#v3chk')}
  # indietro ai dati: orario e nota devono essere ancora lì
  await tap(pg.get_by_role('button',name='Indietro'));await pg.wait_for_timeout(800)
  res['B_orario_tornando_ai_dati']=await pg.eval_on_selector('#v3cw','e=>e.value');res['B_nota_tornando_ai_dati']=await pg.input_value('#v3cno')
  await pg.fill('#v3cph','470000009')
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  t=await pg.inner_text('#v3cart');res['C_riepilogo_dopo_correzione']={'19:15':'19:15' in t,'nota':'Senza cipolla' in t,'spunta_ancora_attiva':await pg.is_checked('#v3chk')}
  await pg.screenshot(path=OUT+NAME+'-'+tag+'-c-riepilogo-dopo-correzione.png')
  # indietro fino alla modalità, cambio, ritorno
  for _ in range(2):
    await tap(pg.get_by_role('button',name='Indietro'));await pg.wait_for_timeout(700)
  await tap(pg.get_by_role('button',name='Consegna'));await pg.wait_for_timeout(300)
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  res['D_orario_dopo_cambio_modalita']=await pg.eval_on_selector('#v3cw','e=>e.value');res['D_nota_dopo_cambio_modalita']=await pg.input_value('#v3cno')
  res['D_avviso_scelta_orario']=(await pg.inner_text('#v3ce')) if await pg.locator('#v3ce').is_visible() else ''
  await pg.screenshot(path=OUT+NAME+'-'+tag+'-d-dati-dopo-cambio-modalita.png')
  # ritorno al ritiro e invio con doppio tocco
  await tap(pg.get_by_role('button',name='Indietro'));await pg.wait_for_timeout(700)
  await tap(pg.get_by_role('button',name='Asporto'));await pg.wait_for_timeout(300)
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  if not await pg.eval_on_selector('#v3cw','e=>e.value'): await tap(pg.locator('#v3cart [data-sl="19:15"]'))
  await tap(pg.get_by_role('button',name='Continua'));await pg.wait_for_timeout(900)
  res['E_spunta_dopo_cambi']=await pg.is_checked('#v3chk')
  if not await pg.is_checked('#v3chk'): await tap(pg.locator('#v3chk'));await pg.wait_for_timeout(200)
  await pg.route('https://api.whatsapp.com/**',lambda r:r.abort())
  await pg.evaluate("()=>{const b=document.querySelector('#v3send')||[...document.querySelectorAll('#v3cart button')].find(x=>/whatsapp|invia/i.test(x.textContent));window.__b=b;b.click();b.disabled=false;b.click();}")
  await pg.wait_for_timeout(2500)
  res['F_invii_al_server']=len(posts);res['F_riferimenti_distinti']=len(set(x.get('rk','(nessuno)') for x in posts));res['F_orario_inviato']=[x.get('slot') for x in posts];res['F_nota_inviata']=[x.get('note') for x in posts]
  import urllib.request
  res['log']=log;print(NAME,tag,json.dumps(res,ensure_ascii=False));await b.close()
async def main():
  async with async_playwright() as p:
    await run(p,{'width':390,'height':844},True,'390')
asyncio.run(main())
