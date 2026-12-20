# ROSSO-01 · orario scelto non più valido → nessun ripiego silenzioso: scelta esplicita richiesta.
import asyncio,json,sys
from playwright.async_api import async_playwright
PORT=sys.argv[1]
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='it-IT');pg=await ctx.new_page()
    await pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('http://127.0.0.1:'+PORT) else r.abort())
    await pg.goto('http://127.0.0.1:'+PORT+'/#/menu');await pg.wait_for_timeout(2500)
    d=await pg.query_selector('#v3door')
    if d: await d.click();await pg.wait_for_timeout(1800)
    for _ in range(3):
      await pg.get_by_role('button',name='AGGIUNGI').first.tap();await pg.wait_for_timeout(800)
    await pg.get_by_role('button',name='INVIA').first.tap();await pg.wait_for_timeout(1000)
    await pg.get_by_role('button',name='COMPLETA IL MIO ORDINE').tap();await pg.wait_for_timeout(800)
    await pg.get_by_role('button',name='Asporto').tap();await pg.wait_for_timeout(300)
    await pg.evaluate("sessionStorage.setItem('rosso_draft',JSON.stringify({slot:'17:05',note:'nota tenuta'}))")
    await pg.get_by_role('button',name='Continua').tap();await pg.wait_for_timeout(900)
    r={'orario_preselezionato':await pg.eval_on_selector('#v3cw','e=>e.value'),'bottoni_evidenziati':await pg.locator('#v3cart .v3sl button.on').count(),'avviso':await pg.inner_text('#v3ce'),'nota':await pg.input_value('#v3cno')}
    await pg.fill('#v3cnm','Cliente Finto');await pg.fill('#v3cph','470000002')
    await pg.get_by_role('button',name='Continua').tap();await pg.wait_for_timeout(800)
    r['prosegue_senza_scelta']=await pg.locator('#v3chk').count()==1
    await pg.screenshot(path='./shots/cand-390-orario-non-valido.png')
    await pg.locator('#v3cart [data-sl="19:15"]').tap();await pg.get_by_role('button',name='Continua').tap();await pg.wait_for_timeout(800)
    r['prosegue_dopo_scelta']=await pg.locator('#v3chk').count()==1 and '19:15' in await pg.inner_text('#v3cart')
    print(json.dumps(r,ensure_ascii=False));await b.close()
asyncio.run(main())
