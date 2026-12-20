# ROSSO Office in francese: apre ogni scheda sul banco LOCALE (dati finti), cerca testo rimasto in italiano, salva le schermate.
import asyncio,json,re,sys,urllib.request
from playwright.async_api import async_playwright
PORT=sys.argv[1];ROLE=sys.argv[2];LANG=sys.argv[3] if len(sys.argv)>3 else 'fr';B='http://127.0.0.1:'+PORT;OUT='./shots/' if not __file__.startswith('/home/claude/rosso-local') else './shots/'
STAFF='246813';ADMIN='97531246'
IT=re.compile(r"\b(il|lo|gli|della|delle|degli|dei|del|nel|nella|ordine|ordini|oggi|ieri|nessun|nessuna|clienti|cliente|consegna|asporto|caricamento|errore|salva|giorni|giorno|ultimi|ultime|più|già|perché|sono|non|con|per|che|una|uno|alle|dalle|dal|sito|adesso|esci|entra|ricevuto|scheda|spesa|incasso|sala|settimana|mese|pubblicità|vinti|tutto|ancora|qui|quando|viene|vengono|anche|prima|dopo|senza)\b",re.I)
def post(path,body):
  r=urllib.request.Request(B+path,data=json.dumps(body).encode(),headers={'content-type':'application/json'});
  try: return json.loads(urllib.request.urlopen(r).read())
  except Exception as e: return {'err':str(e)}
async def main():
  menu=json.loads(urllib.request.urlopen(B+'/api/order/menu').read());ids=[c['id'] for c in menu['cat'][:3]]
  post('/api/banco/setpin',{'pin':STAFF});post('/api/banco/setadmin',{'pin':STAFF,'newpin':ADMIN})
  made=[]
  for i,mode in enumerate(['pickup','delivery','pickup','pickup']):
    r=post('/api/order',{'lang':'fr','mode':mode,'pay':'cash','slot':menu['slots'][2],'name':'Client Fictif %d'%i,'phone':'47000010%d'%i,'addr':'Rue de la Preuve 1, 1400 Nivelles' if mode=='delivery' else '','note':'sans oignon','email':'laura@x.be','items':[{'id':ids[0],'q':2},{'id':ids[1],'q':1}],'rk':('%02x'%(i+1))*12});made.append(r.get('id'))
  for st in ['confirmed','preparing']: post('/api/banco/siteorder',{'pin':STAFF,'id':made[1],'status':st})
  for st in ['confirmed','preparing','ready','done']: post('/api/banco/siteorder',{'pin':STAFF,'id':made[2],'status':st})
  for st in ['confirmed','preparing','ready','done']: post('/api/banco/siteorder',{'pin':STAFF,'id':made[3],'status':st})
  async with async_playwright() as p:
    b=await p.chromium.launch();ctx=await b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,locale='fr-BE')
    if LANG=='fr': await ctx.add_cookies([{'name':'ol','value':'fr','url':B}])
    pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:160]))
    await pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith(B) else r.abort())
    await pg.goto(B+'/office');await pg.wait_for_timeout(1200)
    login=await pg.inner_text('body');await pg.screenshot(path=OUT+'office-%s-%s-0-login.png'%(LANG,ROLE))
    await pg.fill('#pin',STAFF if ROLE=='staff' else ADMIN);await pg.click('#go');await pg.wait_for_timeout(2500)
    seen={};texts={'login':login}
    async def grab(name):
      await pg.wait_for_timeout(1800);texts[name]=await pg.inner_text('body')
      ph=await pg.eval_on_selector_all('[placeholder]','els=>els.filter(e=>e.offsetParent).map(e=>e.placeholder)');texts[name]+='\n'+'\n'.join(ph)
    await grab('inizio');await pg.screenshot(path=OUT+'office-%s-%s-1-inizio.png'%(LANG,ROLE))
    n=0;done=set();queue=await pg.eval_on_selector_all('[data-t]','e=>e.map(x=>x.getAttribute("data-t"))')
    while queue:
      t=queue.pop(0)
      if t in done: continue
      done.add(t)
      ok=await pg.evaluate('t=>{const e=[...document.querySelectorAll("[data-t]")].find(x=>x.getAttribute("data-t")===t);if(!e)return false;e.click();return true}',t)
      if not ok: continue
      n+=1;await grab('scheda '+t);await pg.screenshot(path=OUT+'office-%s-%s-t-%s.png'%(LANG,ROLE,re.sub(r'[^a-z0-9]','',t)))
      for x in await pg.eval_on_selector_all('[data-t]','e=>e.map(x=>x.getAttribute("data-t"))'):
        if x not in done and x not in queue: queue.append(x)
    left={}
    for k,t in texts.items():
      for line in set(x.strip() for x in t.split('\n')):
        if len(line)>2 and len(IT.findall(line))>=(2 if len(line)>25 else 1) and 'Client Fictif' not in line: left.setdefault(line,k)
    [print('   ·',k,'|',' / '.join(x.strip() for x in t.split(chr(10)) if x.strip())[:170]) for k,t in texts.items() if len(sys.argv)>4]
    print(json.dumps({'ruolo':ROLE,'lingua':LANG,'schede_aperte':n,'errori_pagina':errs,'righe_sospette':len(left)},ensure_ascii=False))
    for l,k in sorted(left.items(),key=lambda x:x[1]): print('  ['+k[:28]+'] '+l[:150])
    await b.close()
asyncio.run(main())
