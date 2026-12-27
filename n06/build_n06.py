# N-06: Office «Articoli», controllo delle voci prima dell'ordine, messaggio con il nome. Uso: build_n06.py worker <src> <dst> | client <src> <dst>
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));kind,src,dst=sys.argv[1:4];w=open(src).read();D=json.JSONDecoder()
def rr(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:140]);return s.replace(a,b)
def edit(name,fn):
    global w
    i=w.index('const '+name+'=')+len('const '+name+'=');s,n=D.raw_decode(w[i:]);w=w[:i]+json.dumps(fn(s),ensure_ascii=False)+w[i+n:]
if kind=='worker':
    TX={'it':dict(tab='Articoli',loc='it-IT',finoa='Fino a',alle='Fino alle',tolto='Tolto dal menu',finche='Finché non riattivi',finito='Esaurito oggi',carico='Carico il menu…',cerca='Cerca un articolo',vendita='in vendita',ferme='fermi',tutte='Tutto',tavolo='solo al tavolo',ferma='Ferma',riattiva='Riattiva',spiega='«Domani» = alla prossima apertura. Poi torna in vendita da solo.',domani='Fino a domani',riattivo='Finché non riattivo',togli='Togli dal menu',nessunaferma='Tutto in vendita: nessun articolo fermo.',nessuna='Nessun articolo in questa scelta.',nonattiva='I comandi si accendono quando YouFive è aggiornato. Intanto usa l’app: Menu › Esaurito oggi.',fatto1='di nuovo in vendita su sito e app',fatto0='fermo su sito e app'),
    'fr':dict(tab='Articles',loc='fr-BE',finoa='Jusqu’au',alle='Jusqu’à',tolto='Retiré de la carte',finche='Jusqu’à réactivation',finito='Épuisé aujourd’hui',carico='Chargement de la carte…',cerca='Chercher un article',vendita='en vente',ferme='arrêtés',tutte='Tout',tavolo='à table seulement',ferma='Arrêter',riattiva='Réactiver',spiega='« Demain » = à la prochaine ouverture. Ensuite il revient en vente tout seul.',domani='Jusqu’à demain',riattivo='Jusqu’à ce que je réactive',togli='Retirer de la carte',nessunaferma='Tout est en vente : aucun article arrêté.',nessuna='Aucun article dans ce choix.',nonattiva='Les commandes s’activent quand YouFive est à jour. En attendant, utilisez l’app : Menu › Épuisé aujourd’hui.',fatto1='de nouveau en vente sur le site et l’app',fatto0='arrêté sur le site et l’app')}
    ERR={'it':dict(five='YouFive non risponde: non è cambiato niente. Riprova.',net='Connessione assente: non so se il comando è arrivato. Guarda lo stato e riprova.',past='Quell’ora è già passata.',off='YouFive non è ancora aggiornato per questo comando.',nf='Articolo non più presente nel menu.',rate='Troppi comandi in poco tempo. Aspetta qualche minuto.',sola_lettura='Accesso in sola lettura.'),
    'fr':dict(five='YouFive ne répond pas : rien n’a changé. Réessayez.',net='Pas de connexion : je ne sais pas si la commande est arrivée. Vérifiez l’état et réessayez.',past='Cette heure est déjà passée.',off='YouFive n’est pas encore à jour pour cette commande.',nf='Article absent de la carte.',rate='Trop de commandes en peu de temps. Attendez quelques minutes.',sola_lettura='Accès en lecture seule.')}
    CT={'it':dict(pizza='Pizze',bevanda='Bevande',vino='Vini',dolce='Dolci',cocktail='Cocktail',altro='Altro'),'fr':dict(pizza='Pizzas',bevanda='Boissons',vino='Vins',dolce='Desserts',cocktail='Cocktails',altro='Autres')}
    A=open(H+'/office_art.js').read()
    def js(lg):
        T=TX[lg]
        def f(s):
            a=A.replace("'LOC'","'"+T['loc']+"'")
            for k in sorted(T,key=len,reverse=True): a=a.replace('@'+k,T[k])
            assert '@' not in a,a[a.index('@'):][:60]
            serv="['serv',\"🎛 Servizio\"]," if lg=='it' else "['serv',\"🎛 Service\"],"
            s=rr(s,serv,serv+"['art','🍕 "+T['tab']+"'],",2)
            s=rr(s,'t:"serv",f:"pz"},','t:"serv",f:"pz"},{l:"'+T['tab']+'",t:"art",f:""},')
            s=rr(s,"serv:loadServ,","serv:loadServ,art:()=>loadArt(),")
            s=rr(s,"free=TAB==='ord'||","free=TAB==='art'||TAB==='ord'||")
            s=rr(s,"if(pane.id==='p_corsa'||","if(pane.id==='p_art'||pane.id==='p_corsa'||")
            m='/* ---------- ordini dal sito ---------- */';return rr(s,m,'const ARE='+json.dumps(ERR[lg],ensure_ascii=False)+',ARC='+json.dumps(CT[lg],ensure_ascii=False)+';\n'+a+'\n'+m)
        return f
    edit('OFFICE_JS',js('it'));edit('OFFICE_JS_FR',js('fr'))
    p='<div class=\\"pane\\" id=\\"p_cli\\" hidden>';n=w.count(p);assert n>=1,n;w=w.replace(p,'<div class=\\"pane\\" id=\\"p_art\\" hidden><div id=\\"art\\"></div></div>'+p)
    m='/* Live in Numeri: pagina intera (27/12/2026) */';m=json.dumps(m,ensure_ascii=False)[1:-1];w=w.replace(m,json.dumps(open(H+'/office_art.css').read(),ensure_ascii=False)[1:-1].lstrip('\\n')+m);assert '.ar-top' in w
    w=rr(w,"'/api/banco/socap','/api/banco/sodp'].includes(u.pathname)){if(role==='analyst'&&u.pathname!=='/api/banco/siteorders')","'/api/banco/socap','/api/banco/sodp','/api/banco/soitem'].includes(u.pathname)){if(role==='analyst'&&u.pathname!=='/api/banco/siteorders'&&!(u.pathname==='/api/banco/soitem'&&!b.command))")
    w=rr(w," if(p==='/api/banco/sopause'){",""" /* Articoli (N-06): il negozio lo dice la chiave del sito; YouFive controlla e registra. Dopo un comando il menu si rilegge subito, qui e negli altri server del sito (fvMark). */
 if(p==='/api/banco/soitem'){const E={ITEM_PAUSE_PAST:'past',ITEM_PAUSE_NOT_READY:'off',ITEM_NOT_FOUND:'nf',MENU_NOT_FOUND:'nf',RATE_LIMITED:'rate'};let q={action:'list'};
  if(b.command!==undefined){if(!['hide','pause','resume'].includes(b.command)||typeof b.id!=='string'||!b.id||b.id.length>200||!/^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/.test(b.rid||'')||(b.command==='pause'&&!/^(tomorrow|manual|\\d\\d:\\d\\d)$/.test(b.until||'')))return SOJ({ok:false,reason:'bad'});q={action:'set',requestId:b.rid,itemId:b.id,command:b.command,...(b.command==='pause'?{until:b.until}:{})};}
  let r=null,j={};if(env.FIVE_SITE_PASS_SECRET)try{r=await soFivePost(env,'/site-item',q,6000);j=await r.json().catch(()=>({}));}catch(e){}
  if(!r||!r.ok)return SOJ({ok:false,reason:r&&r.status===404&&!j.error?'off':E[j.error]||'five'});
  if(q.action==='list')return SOJ({ok:true,ready:j.pauseReady===true,items:Array.isArray(j.items)?j.items:[]});
  try{await fvMark(env,Date.now());FVS.at=0;await fvPull(env);}catch(e){}return SOJ({ok:true,item:j.item});}
 if(p==='/api/banco/sopause'){""")
    # menu fresco
    w=rr(w,"async function fvPull(env){const m=","""/* Un comando dell'Office vale subito ovunque: l'ora dell'ultimo cambio sta nell'archivio e ogni server la confronta con la sua ultima lettura del menu. */
async function fvMark(env,ts){await env.DB.prepare('CREATE TABLE IF NOT EXISTS site_mark (k TEXT PRIMARY KEY,ts INTEGER)').run();await env.DB.prepare("INSERT INTO site_mark(k,ts) VALUES('menu',?1) ON CONFLICT(k) DO UPDATE SET ts=?1").bind(ts).run();}
async function fvStale(env){try{const r=await env.DB.prepare("SELECT ts FROM site_mark WHERE k='menu'").first();return !!r&&Number(r.ts)>=(FVS.at||0);}catch(e){return false;}}
/* Codice YouFive di una voce del sito («p01~e5» → «five_…»): quello ancora nel menu, altrimenti l'ultimo conosciuto. */
const fvId=id=>{const a=String(id).split('~')[0],k=Object.keys(FVS.map||{}).filter(x=>FVS.map[x]===a);return k.find(x=>FVS.menu&&FVS.menu.items.some(i=>i.id===x))||k[0]||'';};
async function fvPull(env){const at=Date.now(),m=""")
    w=rr(w,"const raw=JSON.stringify(m);FVS.ts=Date.now();","const raw=JSON.stringify(m);FVS.ts=Date.now();FVS.at=at;")
    w=rr(w,"if(FVS.src==='youfive'&&Date.now()-FVS.ts<45000)return;\n","if(FVS.src==='youfive'&&FVS.at&&await fvStale(env)){await fvPull(env).catch(()=>false);return;}\n if(FVS.src==='youfive'&&Date.now()-FVS.ts<45000)return;\n")
    # ordine
    w=rr(w,"const items=[];let sub=0,cnt=0,lost=0;const near=","""/* Prima di scrivere l'ordine YouFive dice quali voci sono ferme adesso (tolte, in pausa, esaurite). Se il menu letto qui non è l'ultimo si rilegge:
    una voce appena riattivata si vende, una appena fermata no. Se YouFive non risponde in tempo vale il menu già letto. */
 const goneN=new Set(),five5=FVS.src==='youfive'?[...new Set(rows.map(it=>fvId(it&&it.id)).filter(Boolean))]:[];
 if(five5.length&&five5.length<=40){const o=await meFive(env,'/site-item',{action:'check',itemIds:five5},1800);if(o&&Array.isArray(o.unavailable)){const by=new Set(o.unavailable.map(x=>x.id));
  for(const it of rows)if(by.has(fvId(it&&it.id))){const c=soItem(it.id);goneN.add(S(c?c.n:typeof it.b==='string'?it.b:'',80));}
  if(by.size||o.revision!==FVS.rev||rows.some(it=>!soItem(it&&it.id)))await fvPull(env).catch(()=>false);}}
 const items=[];let sub=0,cnt=0,lost=0;const near=""")
    w=rr(w,"||(typeof it.b==='string'&&it.b!==c.n)){lost++;continue;}","||(typeof it.b==='string'&&it.b!==c.n)){lost++;if(!c&&FVS.src==='youfive'&&it&&typeof it.b==='string'&&!CATL.some(z=>z.id===String(it.id).split('~')[0]))goneN.add(S(it.b,80));continue;}")
    w=rr(w,"if(lost)return SOJ({ok:false,reason:'price'});if(!items.length)return SOJ({ok:false,reason:'empty'});if(cnt>60)","goneN.delete('');if(goneN.size)return SOJ({ok:false,reason:'gone',names:[...goneN].slice(0,6)});\n if(lost)return SOJ({ok:false,reason:'price'});if(!items.length)return SOJ({ok:false,reason:'empty'});if(cnt>60)")
    # invio a YouFive con il codice della voce; rifiuto del server
    w=rr(w,"items:it.map(x=>({name:x.n,quantity:x.q,...(x.m?{details:x.m}:{})})),...(o.note?","items:it.map(x=>({name:x.n,quantity:x.q,...(x.m?{details:x.m}:{}),...(fvId(x.id)?{itemId:fvId(x.id)}:{})})),...(o.note?")
    w=rr(w,"if(r.status===400){console.log('five_order_refused',o.code);","""/* YouFive respinge una voce già ferma quando il cliente ha inviato: l'ordine risulta rifiutato, il cliente lo vede e i punti prenotati tornano liberi. */
   if(r.status===409){const j=await r.json().catch(()=>({}));if(j.error==='PRODUCT_UNAVAILABLE'){let h=[];try{h=JSON.parse(o.hist||'[]');}catch(e){}h.push(['refused',Date.now(),'']);const x=await env.DB.prepare("UPDATE site_orders SET status='refused',five=-1,upd=?2,hist=?3 WHERE id=?1 AND status='pending'").bind(o.id,Date.now(),JSON.stringify(h)).run();if(o.used>0&&x.meta&&x.meta.changes>0)await taFive(env,'/site-points',{action:'release',orderRef:'s-'+o.id});console.log('five_item_off',o.code);return;}}
   if(r.status===400){console.log('five_order_refused',o.code);""")
else:
    # Voce fermata dal locale mentre il cliente ordinava: vale la stessa finestra «Il menu è cambiato» del carrello (cDiff), che dice quale e toglie la riga.
    # Se il menu riletto arriva da un server non ancora aggiornato, la riga si toglie comunque con il nome detto da /api/order.
    w=rr(w,"   if(k==='price'){CHK=false;b.disabled=true;","   if(k==='gone'){CHK=false;b.disabled=true;soLoad(function(){Object.keys(CART).forEach(function(id){var c=cItem(id);if(c&&(j.names||[]).indexOf(c.n)>=0){CHG.push({k:'x',id:id,q:CART[id],n:c.n});delete CART[id];}});cSave();CS='cart';renderCart();});return;}\n   if(k==='price'){CHK=false;b.disabled=true;")
open(dst,'w').write(w)
