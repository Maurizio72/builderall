import asyncio
from playwright.async_api import async_playwright
OUT='./shots/'
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch()
    ctx=await b.new_context(viewport={'width':500,'height':900},locale='en-US')
    pg=await ctx.new_page()
    async def rt(r):
      return await (r.continue_() if r.request.url.startswith('http://127.0.0.1:8788') else r.abort())
    await pg.route('**/*',rt)
    await pg.goto('http://127.0.0.1:8788/#/menu');await pg.wait_for_timeout(2500)
    d=await pg.query_selector('#v3door')
    if d: await d.click();await pg.wait_for_timeout(1800)
    await pg.get_by_role('button',name='ADD').first.click();await pg.wait_for_timeout(1200)
    await pg.screenshot(path=OUT+'cmp500-copia-menu.png')
    await pg.get_by_role('option',name='Diavola',exact=True).click();await pg.wait_for_timeout(700)
    await pg.get_by_role('button',name='ADD').first.click();await pg.wait_for_timeout(900)
    await pg.get_by_role('button',name='SEND').first.click();await pg.wait_for_timeout(1200)
    await pg.get_by_role('button',name='Coca-Cola + 3,00 €').click();await pg.wait_for_timeout(1200)
    await pg.screenshot(path=OUT+'cmp500-copia-carrello.png')
    print('30,50' in await pg.inner_text('#v3cart'));await b.close()
asyncio.run(main())
