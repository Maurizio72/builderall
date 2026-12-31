#!/usr/bin/env python3
"""N-31, tre richieste di Maurizio del 31/12/2026 (coda, ore 17:09, 17:14 e 17:16). Si applica sopra un server già composto: python3 n31/build.py <src> <dst>
1. Ordini › Riepilogo: ogni comanda dice 💶 o 💳; «incassato» solo se qualcuno l'ha dichiarato, se no «scelto dal cliente». Si guardano anche i sei giorni prima.
2. La banda della chiusura si vede solo in Cassa; altrove resta un puntino rosso sulla strada che porta lì.
3. Post: il sito su una riga sua, in maiuscolo, il telefono per ultimo; su Instagram «lien en bio». Facebook rifiuta i testi con un dominio (29/12): l'indirizzo intero resta sull'immagine.
4. Il sito nel primo commento di ogni post e video (idea di Maurizio, 17:28): lo scrive la Pagina da sola. Nasce SPENTO: servono due permessi di Meta in più (pages_manage_engagement, instagram_manage_comments) e il suo sì.
Niente sul sito vero senza l'«invia» di Maurizio."""
import json,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
T={'it':{'o':'Oggi','r':'Riepilogo di oggi','rd':'Riepilogo · {d}','t':'Ordinato','ch':'{n} solo scelti dal cliente','l':'Come è stata pagata ogni comanda','p':'incassato','c':'scelto dal cliente','z':'Nessuna comanda in questo giorno.','h':'«Scelto dal cliente»: lo ha detto ordinando, nessuno ha confermato com’è stata pagata.','cash':'contanti','card':'carta'},
'fr':{'o':'Aujourd’hui','r':'Résumé du jour','rd':'Résumé · {d}','t':'Commandé','ch':'{n} seulement choisis par le client','l':'Comment chaque commande a été payée','p':'encaissé','c':'choisi par le client','z':'Aucune commande ce jour-là.','h':'« Choisi par le client » : il l’a dit en commandant, personne n’a confirmé le paiement.','cash':'espèces','card':'carte'}}
OFF=r"""
/* Come è stata pagata ogni comanda: «incassato» solo se qualcuno l'ha dichiarato (o il conto è stato chiuso al tavolo), se no è ciò che il cliente ha scelto ordinando. */
const pySure=o=>o.cks==='collected'||o.mode==='table'&&o.status==='done',pyBy=o=>(o.cks==='collected'&&o.ckm||o.pay)==='card'?'card':'cash';
const pyDays=()=>{const a=Date.parse(OS.day+'T12:00:00Z');return [0,1,2,3,4,5,6].map(n=>new Date(a-n*864e5).toISOString().slice(0,10));},pyD=d=>d.slice(8)+'/'+d.slice(5,7);
function pyChips(){return OS.day?'<div class="py-d" role="group">'+pyDays().map((d,i)=>'<button type="button" data-sd="'+d+'" aria-pressed="'+((OS.sd||OS.day)===d)+'">'+(i?pyD(d):PYX.o)+'</button>').join('')+'</div>':'';}
const pyN=L=>{const n=L.filter(o=>!pySure(o)).length;return n?'<small class="py-n">'+PYX.ch.replace('{n}',n)+'</small>':'';};
function pyList(ok,now){return '<div class="py"><b>'+PYX.l+'</b>'+(ok.length?ok.slice().sort((a,b)=>b.ts-a.ts).map(o=>{if(OS.openId===o.id)return tkRow(o,now);const k=pyBy(o),s=pySure(o);
 return '<button type="button" class="py-r" data-py="'+esc(o.id)+'"><i>'+(k==='card'?'💳':'💶')+'</i><span><b>'+PYX[k]+'</b><small>#'+esc(o.code||o.num)+' · '+ordHm(o.ts)+' · <u class="'+(s?'y':'')+'">'+(s?'✓ '+PYX.p:PYX.c)+'</u></small></span><strong>'+eur(o.total)+'</strong></button>';}).join('')+(ok.some(o=>!pySure(o))?'<small>'+PYX.h+'</small>':''):'<small>'+PYX.z+'</small>')+'</div>';}
const pyTop=(ok,cash,card,sum,now)=>'<div class="kp" style="margin-top:8px">'+kp(eur(sum(cash)),'💶 '+PYX.cash+' ('+cash.length+')',pyN(cash))+kp(eur(sum(card)),'💳 '+PYX.card+' ('+card.length+')',pyN(card))+'</div>'+pyList(ok,now);
function pyBind(el){el.querySelectorAll('[data-py]').forEach(b=>b.onclick=()=>{OS.openId=b.dataset.py;ordPaint();});el.querySelectorAll('[data-sd]').forEach(b=>b.onclick=async()=>{const d=b.dataset.sd;OS.sd=d===OS.day?'':d;OS.openId=null;dvib(8);ordPaint();if(OS.sd)await ordPoll();});}
/* La banda della chiusura vive in Cassa; altrove un puntino sul tasto che porta lì. */
function kxNwV(){const b=$('kxNw');if(b)b.hidden=TAB!=='cassa';const n=!!(b&&b.innerHTML);if(DKS.cz!==n){DKS.cz=n;try{dockR();}catch(e){}}document.querySelectorAll('#subnav .sb').forEach(x=>{const p=PG&&dPages(dGroup(PG)||[0,0,0,0,[]],dTabs())[+x.dataset.j];x.classList.toggle('cz',n&&!!p&&p.t==='cassa');});}
"""
CSS=".py{display:grid;gap:6px;margin-top:12px}.py-d{display:flex;gap:6px;overflow-x:auto;margin:10px 0 2px;scrollbar-width:none}.py-d button{flex:0 0 auto;min-height:44px;padding:0 13px;border-radius:13px;border:1.5px solid #2a3240;background:#0d1118;color:#fff;font:700 .9rem Inter,system-ui,sans-serif}.py-d button[aria-pressed=true]{border-color:#22d3ee;background:#0b2830}.py-r{display:flex;align-items:center;gap:11px;width:100%;min-height:54px;padding:7px 12px;border-radius:14px;border:1px solid #2a3240;background:#0d1118;color:#fff;text-align:left;font:inherit}.py-r i{font-style:normal;font-size:1.45rem}.py-r span{flex:1;min-width:0}.py-r span b,.py-r span small{display:block}.py-r span b::first-letter{text-transform:uppercase}.py-r small{color:#c6cbd4;overflow-wrap:anywhere}.py-r u{text-decoration:none;color:#ffb4b9;font-weight:700}.py-r u.y{color:#2ee59d}.py-r strong{font-size:1.12rem;white-space:nowrap}.py-n{display:block;color:#ffb4b9}#kxNw[hidden]{display:none}#app:has(#p_cassa:not([hidden])) #kxNw .fm-c{display:flex}#app:has(#p_cassa:not([hidden]) .kx-s) #kxNw .fm-c{display:none}#kxNw .fm-c span{min-width:0;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#kxNw .fm-c button{flex:0 0 auto}.dk-b .dk-i{position:relative}.dk-cz{position:absolute;top:-3px;left:-5px;width:10px;height:10px;border-radius:50%;background:#ff3b44;box-shadow:0 0 0 2px #0f1015}.sb.cz::after{content:'';display:inline-block;width:8px;height:8px;margin-left:6px;border-radius:50%;background:#ff3b44;vertical-align:middle}.so-cm{display:block;color:#2ee59d}.so-cm.x{color:#ffb4b9}.so-cw{width:100%;margin-top:10px}.so .so-cw small{display:block!important;white-space:normal;line-height:1.35}"
CM={'it':{'t':'Il sito nel primo commento','on':'ACCESO: ogni post nuovo porta il sito nel primo commento.','off':'SPENTO','miss':'SPENTO: manca il permesso di Meta per commentare. Tocca qui per chiederlo e lascia tutto acceso.','ok':'💬 sito nel commento','w':'💬 commento in arrivo','no':'💬 commento mancante','r':'↻ Rimetti il commento'},
'fr':{'t':'Le site dans le premier commentaire','on':'ACTIVÉ : chaque nouvelle publication porte le site dans le premier commentaire.','off':'DÉSACTIVÉ','miss':'DÉSACTIVÉ : il manque la permission de Meta pour commenter. Touchez ici pour la demander et laissez tout activé.','ok':'💬 site en commentaire','w':'💬 commentaire en cours','no':'💬 commentaire manquant','r':'↻ Remettre le commentaire'}}
def soc(v,l):
    v=one(v,"const ST=(o,p)=>{","const CMX="+json.dumps(CM[l],ensure_ascii=False)+",CMO=(o,p)=>o.st!=='done'||!o.cmt?'':'<small class=\"so-cm'+(o.cmt==='err'?' x':'')+'\">'+(o.cmt==='ok'?CMX.ok:o.cmt==='err'?CMX.no+(o.cme?': '+esc(o.cme):''):CMX.w)+'</small>'+(o.cmt==='err'?btn('cmr',CMX.r,'bk',' data-c=\"'+esc(p.code)+'\" data-n=\"'+o.net+'\"'):'');\nconst ST=(o,p)=>{")
    v=one(v,"+CP(o,p)+'</span>';};\nfunction top()","+CP(o,p)+CMO(o,p)+'</span>';};\nfunction top()")
    v=one(v,"</div><small>'+T.live+'</small></div>';}","</div><small>'+T.live+'</small></div>'+(c.on?'<button type=\"button\" class=\"so-m so-cw'+(D.cmt.on?' on':'')+'\" data-so=\"cmo\" aria-pressed=\"'+D.cmt.on+'\"><i>💬</i><span><b>'+CMX.t+'</b><small>'+(D.cmt.on?CMX.on:D.cmt.miss?CMX.miss:CMX.off)+'</small></span></button>':'');}")
    return one(v,"else if(a==='retry')call({op:'retry',code:c,net:b.dataset.n});","else if(a==='retry')call({op:'retry',code:c,net:b.dataset.n});else if(a==='cmr')call({op:'cmr',code:c,net:b.dataset.n});else if(a==='cmo'){if(D.cmt.miss&&!D.cmt.on){const r=await call({op:'connect',cm:true});if(r&&r.url)location.href=r.url;}else call({op:'cmo',on:!D.cmt.on});}")
def office(v,l):
    x=T[l];v=one(v,"function ordSum(now){const T=(OS.rows||[]).filter(o=>o.day===OS.day),","const PYX="+json.dumps(x,ensure_ascii=False)+";"+OFF+"function ordSum(now){const T=(OS.rows||[]).filter(o=>o.day===(OS.sd||OS.day)),")
    v=one(v,"const by=o=>o.ckm||o.pay,cash=ok.filter(o=>by(o)!=='card'),card=ok.filter(o=>by(o)==='card')","const cash=ok.filter(o=>pyBy(o)!=='card'),card=ok.filter(o=>pyBy(o)==='card')")
    title="'+(OS.sd?PYX.rd.replace('{d}',pyD(OS.sd)):PYX.r)+'"
    if l=='it':v=one(v,'<b>Riepilogo di oggi</b><div class="kp" style="margin-top:8px">','<b>'+title+"</b>'+pyChips()+pyTop(ok,cash,card,sum,now)+'<div class=\"kp\" style=\"margin-top:12px\">");v=one(v,"'Ordinato oggi'","PYX.t")
    else:v=one(v,'"<div class=\\"card os-sum\\"><b>Résumé du jour</b><div class=\\"kp\\" style=\\"margin-top:8px\\">"',"'<div class=\"card os-sum\"><b>"+title+"</b>'+pyChips()+pyTop(ok,cash,card,sum,now)+'<div class=\"kp\" style=\"margin-top:12px\">'");v=one(v,"'Commandé aujourd’hui'","PYX.t")
    q="'" if l=='it' else '"'
    for k,e in (('cash','💶 '+x['cash']),('card','💳 '+x['card'])):v=one(v,"kp(eur(sum("+k+")),"+q+e+" ("+q+"+"+k+".length+')')+",'')
    v=one(v,"+kp(ko,","+kp(OS.sd?'—':ko,")
    v=one(v,"api0('siteorders',OS.past?{past:true}:{})","api0('siteorders',OS.past||OS.sd?{past:true}:{})")
    v=one(v,"function ordBind(el){","function ordBind(el){pyBind(el);")
    # la comanda dice il modo dichiarato, se c'è
    v=one(v,"""<i class="'+(o.pay==='card'?'cd':'ca')+'">'+(o.pay==='card'?""","""<i class="'+(pyBy(o)==='card'?'cd':'ca')+'">'+(pyBy(o)==='card'?""")
    # banda della chiusura
    v=one(v,"$('app').prepend(b);}\n const x=L[0],bad=","$('app').prepend(b);}setTimeout(kxNwV,0);\n const x=L[0],bad=")
    v=one(v,"<span>✉️ <b>'+x.code+'</b> · '+kxN(x)+(bad?' · ⚠️ '+KT.nb:' · ✓ '+KT.ng)+","<span>'+(bad?'⚠️ '+KT.nb:'✓ '+KT.ng)+' · <b>'+x.code+'</b> · '+kxN(x)+")
    v=one(v,"b.innerHTML='';kxTo(bo.id);","b.innerHTML='';kxNwV();kxTo(bo.id);")
    v=one(v,"nav.hidden=!h;document.body.classList.toggle('sub-on',!!h);","nav.hidden=!h;setTimeout(kxNwV,0);document.body.classList.toggle('sub-on',!!h);")
    v=one(v,"+(n?'<i>'+n+'</i>':'')+'</span>'+(g[0]==='set'","+(n?'<i>'+n+'</i>':'')+(g[0]==='ord'&&DKS.cz?'<u class=\"dk-cz\"></u>':'')+'</span>'+(g[0]==='set'")
    # testo pronto della pizza del giorno
    v=one(v,"'👉 Commandez en ligne : l’adresse est sur la photo · ☎️ 067 84 40 07','🍰 Et sur notre site, 2 tiramisù offerts chaque jour aux gagnants de nos jeux.','','📍 Rue du Messager d’Anvers 5, Nivelles · À emporter · Livraison · 12 places','#Nivelles #PizzaNapolitaine #ROSSO #'+tag]","'👉 COMMANDEZ SUR NOTRE SITE : l’adresse est en grand sur la photo','🍰 Chaque jour, 2 tiramisù offerts aux gagnants de nos jeux.','','📍 Rue du Messager d’Anvers 5, Nivelles · À emporter · Livraison · 12 places','#Nivelles #PizzaNapolitaine #ROSSO #'+tag,'','☎ 067 84 40 07']")
    return v
def srv(s):
    assert 'PYX' not in s,'già dentro'
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(soc(office(v,l),l),ensure_ascii=False)+s[i+n:]
    i=s.index('const OFFICE_CSS="')+len('const OFFICE_CSS=');v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(v+CSS,ensure_ascii=False)+s[i+n:]
    # post del tiramisù: il sito subito dopo il testo, il telefono ultima riga
    old=r"\n\n👉 {appel} notre site · ☎️ 067 84 40 07\n📍 Rue du Messager d’Anvers 5, Nivelles\n#Nivelles #Tiramisu #ROSSO'";new=r"\n\n👉 {appel} notre site\n\n📍 Rue du Messager d’Anvers 5, Nivelles\n#Nivelles #Tiramisu #ROSSO\n\n☎ 067 84 40 07'"
    s=one(s,old,new,2)
    s=one(s,"for(const k of ['win','no'])t[k]=String(t[k]).replace(/ rossopizzeria\\.be(?:\\/\\w+)?(?![\\w.])/g,' notre site · ☎️ 067 84 40 07');","for(const k of ['win','no'])t[k]=socOrd(String(t[k]).replace(/ rossopizzeria\\.be(?:\\/\\w+)?(?![\\w.])/g,' notre site · ☎️ 067 84 40 07'));")
    s=one(s,"async function socCfg(env,tt){","""/* Testi salvati prima del 31/12: il telefono esce dalla riga del sito e va in fondo. Su Instagram il testo non si tocca: si manda al link in bio. */
const SOC_TEL='☎ 067 84 40 07',socOrd=x=>/👉[^\\n]*notre site ?· ?☎️? ?067 84 40 07/i.test(x)?x.replace(/(👉[^\\n]*notre site) ?· ?☎️? ?067 84 40 07/i,'$1').trimEnd()+'\\n\\n'+SOC_TEL:x;
const socFor=(net,x)=>net==='ig'?String(x||'').replace(/👉[^\\n]*notre site[^\\n]*/i,'👉 LIEN EN BIO · ROSSO Pizzeria'):x;
async function socCfg(env,tt){""")
    s=one(s,".split('{appel}').join(await socCall(env,tt,day)).slice(0,2200);",".split('{appel} notre site').join((await socCall(env,tt,day)+' notre site').toLocaleUpperCase('fr')).split('{appel}').join(await socCall(env,tt,day)).slice(0,2200);")
    s=one(s,"caption:p.text","caption:socFor('ig',p.text)",2)
    s=one(s,"(x.caption||'').trim()===p.text.trim()","(x.caption||'').trim()===socFor('ig',p.text).trim()")
    # 4. il sito nel primo commento
    s=one(s,"SOC_ALL=[...SOC_SC,'ads_read']","SOC_CM=['pages_manage_engagement','instagram_manage_comments'],SOC_ALL=[...SOC_SC,'ads_read']")
    # i due permessi in più si chiedono solo da questo tasto: se l'app di Meta non li ha ancora, il collegamento di sempre continua a funzionare
    s=one(s,"return PZJ(await ofOAuthStart(env,u,'metapub'));}","const r=await ofOAuthStart(env,u,'metapub');if(b.cm===true&&r.url){const x=new URL(r.url);x.searchParams.set('scope',[...SOC_ALL,...SOC_CM].join());r.url=x.href;}return PZJ(r);}")
    s=one(s,"miss=SOC_SC.filter(x=>!got.has(x)),r=await socMeta(tok,'me/accounts","miss=SOC_SC.filter(x=>!got.has(x)),cm=SOC_CM.filter(x=>!got.has(x)),r=await socMeta(tok,'me/accounts")
    s=one(s,"await ofTokPut(env,'metapub',{pages,miss,at:Date.now()})","await ofTokPut(env,'metapub',{pages,miss,cm,at:Date.now()})")
    s=one(s,"iu:x.iu||''})),miss:t.miss||[]};}","iu:x.iu||''})),miss:t.miss||[],cm:t.cm||SOC_CM};}")
    s=one(s,"await env.DB.prepare(SOC_TRG).run();SOC_T.add(env.DB);","for(const x of ['cmt TEXT','cmn INTEGER','cma INTEGER','cme TEXT'])if(!await env.DB.prepare(\"SELECT 1 AS n FROM pragma_table_info('soc_out') WHERE name=?1\").bind(x.split(' ')[0]).first())try{await env.DB.prepare('ALTER TABLE soc_out ADD COLUMN '+x).run();}catch(e){if(!/duplicate column/i.test(String(e)))throw e;}await env.DB.prepare(SOC_TRG).run();SOC_T.add(env.DB);")
    s=one(s,"'/wa':['whatsapp','social','whatsapp','#carte']}","'/wa':['whatsapp','social','whatsapp','#carte'],'/ici':['post_facebook','social','commentaire','#carte']}")
    s=one(s,"SELECT code,net,st,url,err,nx,ts,cop FROM soc_out","SELECT code,net,st,url,err,nx,ts,cop,cmt,cme FROM soc_out")
    s=one(s,"/* Storie di un gruppo ancora da approvare, nell'ordine in cui escono",CMT+"/* Storie di un gruppo ancora da approvare, nell'ordine in cui escono")
    s=one(s,"socTick(env,0,'rossopizzeria.be'),","socTick(env,0,'rossopizzeria.be').then(()=>socCmt(env,0)),")
    s=one(s," else if(op==='tira'){const T=cfg.tira,was=T.on;"," else if(op==='cmo'){if(b.on===true){const c=await socConn(env,tt,cfg);if(!c.p)return no(c.on?'page':'conn');if((c.cm||[]).length)return no('perm');}cfg.cmt={on:b.on===true,from:now};await socPut(env,tt,cfg);}\n else if(op==='cmr'){const r=await env.DB.prepare(\"UPDATE soc_out SET cmt='look',cmn=0,cma=0,cme=NULL WHERE code=?1 AND net=?2 AND cmt='err' AND EXISTS(SELECT 1 FROM soc_post p WHERE p.code=?1 AND p.test=?3)\").bind(String(b.code||''),String(b.net||''),tt).run();if(!r.meta.changes)return no('bad');}\n else if(op==='tira'){const T=cfg.tira,was=T.on;")
    s=one(s,"return PZJ({ok:true,test:!!tt,on:cfg.on,conn:{","return PZJ({ok:true,test:!!tt,on:cfg.on,cmt:{on:!!(cfg.cmt&&cfg.cmt.on),miss:(c.cm||[]).join(', ')},conn:{")
    return s
CMT=r"""/* Il sito nel primo commento (31/12/2026, idea di Maurizio): appena un post o un video è uscito lo scrive la Pagina, una volta sola. Nasce spento. Su Instagram un indirizzo nei commenti non si tocca: lì si manda al link in bio.
   Se Meta non risponde non si riscrive alla cieca: prima si guarda se il commento c'è. */
const SOC_CT={fb:'👉 Commandez ici : https://rossopizzeria.be/ici',ig:'👉 Lien en bio · rossopizzeria.be'};
async function socCmt(env,tt){try{const has=await env.DB.prepare("SELECT 1 AS n FROM sqlite_master WHERE type='table' AND name='soc_out'").first();if(!has)return;await socTab(env);const cfg=await socCfg(env,tt),K=cfg.cmt||{};if(!K.on)return;const now=Date.now();
  const Q=(await env.DB.prepare("SELECT o.code,o.net,o.ext,o.cont,o.cmt,o.cmn FROM soc_out o JOIN soc_post p ON p.code=o.code WHERE p.test=?1 AND p.kind<>'storia' AND o.st='done' AND COALESCE(o.ext,'')<>'' AND o.ts>=?2 AND COALESCE(o.cmt,'') IN ('','send','look') AND COALESCE(o.cma,0)<=?3 ORDER BY o.ts LIMIT 3").bind(tt,K.from||now,now).all()).results||[];if(!Q.length)return;const c=await socConn(env,tt,cfg);if(!c.p||(c.cm||[]).length)return;
  const set=(o,st,x)=>env.DB.prepare('UPDATE soc_out SET cmt=?3,cma=?4,cme=?5 WHERE code=?1 AND net=?2').bind(o.code,o.net,st,x&&x.at||0,x&&x.err||null).run();
  for(const o of Q){const text=SOC_CT[o.net],F=o.net==='ig'?'text':'message';
   if(o.cmt){const r=await socMeta(c.p.tok,o.ext+'/comments?limit=50&fields=id,'+F);if(!r.j){await set(o,'look',{at:now+5*6e4});continue;}if((r.j.data||[]).some(x=>String(x[F]||'').trim()===text)){await set(o,'ok');continue;}if(Number(o.cmn)>=3){await set(o,'err',{err:'Meta non ha risposto tre volte'});continue;}await set(o,'');continue;}
   const w=await env.DB.prepare("UPDATE soc_out SET cmt='send',cmn=COALESCE(cmn,0)+1,cma=?3 WHERE code=?1 AND net=?2 AND COALESCE(cmt,'')=''").bind(o.code,o.net,now+3*6e4).run();if(w.meta.changes!==1)continue;
   const r=await socMeta(c.p.tok,o.ext+'/comments',{message:text},20000);if(r.j&&r.j.id)await set(o,'ok');else if(r.err&&SOC_SLOW.includes(r.code)&&Number(o.cmn||0)<3)await set(o,'',{at:now+20*6e4});else if(r.err)await set(o,'err',{err:r.code===190?'Il collegamento con Meta è scaduto: ricollega':r.err});else await set(o,'look',{at:now+2*6e4});}
 }catch(e){}}
"""
if __name__=='__main__':
    a,b=sys.argv[1:3];x=open(a,newline='',encoding='utf8').read();open(b,'w',newline='',encoding='utf8').write(srv(x))
