#!/usr/bin/env python3
"""Interruttori del sito e dell'Office in una pagina sola, in sola lettura (coda dell'ispettore, 31/12/2026 ore 19:15).
Per ognuno: acceso o spento, da quando, chi l'ha toccato per ultimo. Niente chiavi, niente dati dei clienti.
Il registro è la tabella site_sw (test,k,v,ts,who,p): si scrive solo quando qualcosa cambia. Prima lettura = «già così il …».
L'ispettore legge: SELECT k,v,ts,who FROM site_sw WHERE test=0 AND k<>'~' ORDER BY k.
Si costruisce sopra banda/ (wk337). Uso: python3 interruttori/build.py server <src> <dst>. Niente sul sito vero senza la parola di Maurizio."""
import json,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
# chiave, gruppo, dove si cambia [scheda, parte]
G=[('p',['st_points','st_invite','st_home','st_app']),('r',['rem_new','rem_pass','rem_back']),('o',['pausa','pausad','pv','ck','rv','cap']),('m',['menu','tira']),('s',['soc','soc_tira','soc_cmt']),('f',['chi','bkmail','gcal'])]
T={'it':{'t':'Interruttori','i':'Cosa è acceso e cosa è spento, da quando e chi l’ha toccato. Qui si legge soltanto: tocca una riga per andare dove si cambia.','on':'ACCESO','off':'SPENTO','e':'Non riesco a leggere gli interruttori. Riprova.','from':'dal {t}','was':'già così il {t}','who':'· {n}','nw':'· chi non registrato','pin':'PIN del titolare','n':'{a} accesi · {b} spenti','yf':'comanda YouFive',
'g':{'p':'Percorso del cliente','r':'Richiami via email','o':'Ordini','m':'Menu e premi','s':'Post sui social','f':'Office'},
'k':{'st_points':'I tuoi punti','st_invite':'Invita un amico','st_home':'Schermata Home','st_app':'Invito all’app','rem_new':'Nuovo cliente','rem_pass':'Pass non ritirato','rem_back':'Non ordina da tanto','pausa':'Pausa ordini','pausad':'Pausa consegne','pv':'Conferma del numero','ck':'Incasso dichiarato','rv':'Orario dal vivo','cap':'Tetto di ordini per orario','menu':'Menu dalle più care','tira':'Tiramisù in regalo','soc':'Post automatici','soc_tira':'Post dei vincitori','soc_cmt':'Il sito nel primo commento','chi':'Nome obbligatorio nell’Office','bkmail':'Email di risposta alle prenotazioni','gcal':'Google Calendar'},
'd':{'st_invite':'dall’ordine {n}','st_app':'dall’ordine {n}','cap':'{n} per orario','prova':'prova a metà','care':'per tutti'}},
'fr':{'t':'Interrupteurs','i':'Ce qui est allumé et ce qui est éteint, depuis quand et qui y a touché. Ici on lit seulement : touchez une ligne pour aller là où ça se change.','on':'ALLUMÉ','off':'ÉTEINT','e':'Impossible de lire les interrupteurs. Réessayez.','from':'depuis le {t}','was':'déjà ainsi le {t}','who':'· {n}','nw':'· auteur non enregistré','pin':'PIN du titulaire','n':'{a} allumés · {b} éteints','yf':'commandé par YouFive',
'g':{'p':'Parcours du client','r':'Rappels par e-mail','o':'Commandes','m':'Carte et cadeaux','s':'Publications','f':'Office'},
'k':{'st_points':'Vos points','st_invite':'Inviter un ami','st_home':'Écran d’accueil','st_app':'Invitation à l’app','rem_new':'Nouveau client','rem_pass':'Pass non récupéré','rem_back':'Ne commande plus','pausa':'Pause commandes','pausad':'Pause livraisons','pv':'Confirmation du numéro','ck':'Encaissement déclaré','rv':'Heure en direct','cap':'Limite de commandes par heure','menu':'Carte à partir des plus chères','tira':'Tiramisù offert','soc':'Publications automatiques','soc_tira':'Publication des gagnants','soc_cmt':'Le site en premier commentaire','chi':'Nom obligatoire dans l’Office','bkmail':'E-mail de réponse aux réservations','gcal':'Google Agenda'},
'd':{'st_invite':'dès la commande {n}','st_app':'dès la commande {n}','cap':'{n} par créneau','prova':'essai à moitié','care':'pour tous'}}}
GO={'p':['cli','','r'],'r':['cli','','r'],'o':['serv','pz',''],'m':['serv','sf',''],'s':['soc','',''],'f':['stato','','']}
JS=r'''
/* ===== Interruttori: tutti in una pagina, si legge soltanto (31/12/2026). ===== */
const SWT=__T__,SWG=__G__,SWO=__O__;
async function swLoad(){const pn=$('p_stato');if(!pn||ROLE==='staff')return;let el=$('swCard');if(!el){el=document.createElement('div');el.id='swCard';el.className='card sw';el.innerHTML='<b>'+SWT.t+'</b><br><small>…</small>';pn.insertBefore(el,pn.firstChild);}const r=await api('sosw');if(!r.ok){el.innerHTML='<b>'+SWT.t+'</b><br><small>'+SWT.e+'</small>';return;}
 const R=new Map(r.rows.map(x=>[x.k,x])),on=r.rows.filter(x=>x.v!=='0').length;
 el.innerHTML='<b>'+SWT.t+'</b><br><small>'+SWT.i+'</small><p class="sw-n">'+SWT.n.replace('{a}',on).replace('{b}',r.rows.length-on)+'</p>'+SWG.map(([g,ks])=>{const L=ks.filter(k=>R.has(k));return L.length?'<h4>'+SWT.g[g]+'</h4>'+L.map(k=>{const x=R.get(k),a=x.v!=='0',d=x.v.slice(2),dt0=d&&(SWT.d[d]||(SWT.d[k]||'').replace('{n}',d))||'';
  return '<button type="button" class="sw-r'+(a?' on':'')+'" data-sw="'+g+'"><span><b>'+esc(SWT.k[k])+'</b><small>'+(x.ts?(x.first?SWT.was:SWT.from).replace('{t}',dt(x.ts))+(x.first?'':' '+(x.who?SWT.who.replace('{n}',esc(x.who==='PIN'?SWT.pin:x.who)):SWT.nw)):SWT.yf)+(dt0?' · '+esc(dt0):'')+'</small></span><i>'+(a?SWT.on:SWT.off)+'</i></button>';}).join(''):'';}).join('');
 el.querySelectorAll('[data-sw]').forEach(b=>b.onclick=()=>{const [t,f,v]=SWO[b.dataset.sw],T=dTabs();if(t==='stato'){el.scrollIntoView();return;}for(const g of DKG){const p=dPages(g,T).find(x=>x.t===t&&(!f||x.f===f));if(p){pgGo(p);if(v)setTimeout(()=>{const q=document.querySelector('[data-cv="'+v+'"]');q&&q.click();},700);return;}}});}
'''
CSS=".sw h4{margin:14px 0 6px;font:800 .82rem/1.2 Inter,system-ui,sans-serif;color:#9aa4b2;text-transform:uppercase;letter-spacing:.04em}.sw-n{margin:10px 0 0;font:800 1.05rem/1.2 Inter,system-ui,sans-serif}.sw-r{display:flex;align-items:center;gap:10px;width:100%;min-height:52px;margin:6px 0;padding:8px 12px;border:1px solid #2a3240;border-radius:14px;background:#10151c;color:#eef0f3;text-align:left;cursor:pointer}.sw-r span{flex:1;min-width:0}.sw-r b{display:block;font:700 .95rem/1.2 Inter,system-ui,sans-serif}.sw-r small{display:block;margin-top:2px;font:500 .78rem/1.3 Inter,system-ui,sans-serif;color:#9aa4b2;overflow-wrap:anywhere}.sw-r i{flex:none;min-width:72px;padding:5px 8px;border-radius:999px;border:1px solid #3a4352;color:#9aa4b2;font:800 .72rem/1.2 Inter,system-ui,sans-serif;font-style:normal;text-align:center}.sw-r.on{border-color:rgba(46,229,157,.55)}.sw-r.on i{border-color:#2ee59d;background:rgba(46,229,157,.14);color:#7ff0c0}"
SRV=r'''/* ===== Interruttori (31/12/2026): un registro solo. Si legge lo stato di tutti e si scrive soltanto ciò che cambia. «k='~'» = l'ultimo comando dell'Office, per dire chi. ===== */
const SW_SET=/^\/api\/banco\/(sostset|soappset|soremset|soms|chi|soc|sopv|sock|sorv|socap|integ)$/,SW_T=new WeakSet();
async function swTab(env){if(SW_T.has(env.DB))return;await env.DB.prepare('CREATE TABLE IF NOT EXISTS site_sw(test INTEGER,k TEXT,v TEXT,ts INTEGER,who TEXT,p TEXT,PRIMARY KEY(test,k))').run();SW_T.add(env.DB);}
/* Una voce che non si legge non si inventa: manca dall'elenco e basta. */
async function swRead(env,tt){const b=x=>x?'1':'0',o={},T=async f=>{try{Object.assign(o,await f());}catch(e){}};await Promise.all([
 T(async()=>{const c=await stCfg(env,tt);return {st_points:b(c.points),st_invite:c.invite?'1:'+c.invite:'0',st_home:b(c.home)};}),T(async()=>{const c=await appCfg(env,tt);return {st_app:c.on?'1:'+c.min:'0'};}),
 T(async()=>{const c=await remCfg(env,tt);return {rem_new:b(c.new),rem_pass:b(c.pass),rem_back:b(c.back)};}),T(async()=>({pv:b((await pvCfg(env)).on)})),T(async()=>({ck:b((await ckCfg(env)).on)})),
 T(async()=>{await rvTab(env);return {rv:b((await rvCfg(env,tt)).on)};}),T(async()=>{const n=await soCap(env);return {cap:n?'1:'+n:'0'};}),T(async()=>{const m=await msGet(env);return {menu:m==='oggi'?'0':'1:'+m};}),T(async()=>({tira:b(await pzLive(env,!!tt))})),
 T(async()=>{await socTab(env);const c=await socCfg(env,tt);return {soc:b(c.on),soc_tira:b(c.tira&&c.tira.on),soc_cmt:b(c.cmt&&c.cmt.on)};}),T(async()=>({chi:b(await chNeed(env,tt))})),T(async()=>({bkmail:b(await bkMail(env))})),T(async()=>({gcal:b(await calOn(env))}))]);return o;}
/* who: nome = comando appena dato nell'Office; niente = controllo a tempo. L'archivio può rispondere per un minuto con il valore di prima: dal controllo a tempo un cambio vale solo se si vede due volte di fila. */
async function swTrack(env,tt,who,now=Date.now()){await swTab(env);const cur=await swRead(env,tt),old=new Map(((await env.DB.prepare('SELECT k,v,ts,who,p FROM site_sw WHERE test=?1').bind(tt).all()).results||[]).map(x=>[x.k,x])),w=[],P=q=>env.DB.prepare(q);let h=old.get('~');h=h&&now-h.ts<12e5?h:null;
 if(who)w.push(P("INSERT INTO site_sw(test,k,v,ts,who) VALUES(?1,'~','',?2,?3) ON CONFLICT(test,k) DO UPDATE SET ts=?2,who=?3").bind(tt,now,who));
 for(const [k,v] of Object.entries(cur)){const x=old.get(k);if(!x)w.push(P("INSERT OR IGNORE INTO site_sw(test,k,v,ts,who) VALUES(?1,?2,?3,?4,'<')").bind(tt,k,v,now));
  else if(x.v===v){if(x.p)w.push(P('UPDATE site_sw SET p=NULL WHERE test=?1 AND k=?2').bind(tt,k));}
  else if(who||x.p===v)w.push(P('UPDATE site_sw SET v=?3,ts=?4,who=?5,p=NULL WHERE test=?1 AND k=?2').bind(tt,k,v,who?now:h?h.ts:now,who||(h?h.who:null)));
  else w.push(P('UPDATE site_sw SET p=?3 WHERE test=?1 AND k=?2').bind(tt,k,v));}
 if(w.length)await env.DB.batch(w);}
const swTick=async(env,tt,at)=>{if(Math.floor(at/6e4)%5)return;try{await swTrack(env,tt,null);}catch(e){}};
async function swOffice(env,tt){await swTab(env);/* sul sito vero ci pensa il giro ogni 5 minuti; quello di prova non ce l'ha */if(tt||!await env.DB.prepare('SELECT 1 n FROM site_sw WHERE test=?1 LIMIT 1').bind(tt).first())await swTrack(env,tt,null);const rows=((await env.DB.prepare("SELECT k,v,ts,who FROM site_sw WHERE test=?1 AND k<>'~'").bind(tt).all()).results||[]).map(x=>({k:x.k,v:x.v,ts:x.ts,first:x.who==='<',who:x.who==='<'?null:x.who}));
 try{const z=await fvPause(env,!!tt);if(z.ok!==false)rows.push({k:'pausa',v:z.o?'1':'0'},{k:'pausad',v:z.d?'1':'0'});}catch(e){}return PZJ({ok:true,rows});}
/* Dopo un comando riuscito si segna chi. Se il registro non risponde, il comando resta fatto. */
async function swAfter(env,req,u,b,r){if(!SW_SET.test(u.pathname)||r.status!==200)return r;try{const tt=u.hostname.endsWith('workers.dev')?1:0,w=await whoIs(env,req,tt,b);await swTrack(env,tt,w&&w.n||'PIN');}catch(e){}return r;}
'''
def office(v,l):
    v=one(v,"stato:()=>{if(window.OF_V3)loadInteg();loadStato();v2load();}","stato:()=>{swLoad();if(window.OF_V3)loadInteg();loadStato();v2load();}")
    j=lambda x:json.dumps(x,ensure_ascii=False)
    return one(v,'\nfunction renderRem(){',JS.replace('__T__',j(T[l])).replace('__G__',j(G)).replace('__O__',j(GO))+'function renderRem(){')
def server(s):
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    s=one(s,"const RING_CRON='* * * * *';",SRV+"const RING_CRON='* * * * *';")
    s=one(s,"socJob(env,0)]):","socJob(env,0),swTick(env,0,ev.scheduledTime)]):")
    s=one(s,"if(u.pathname.startsWith('/api/banco/'))return banco(req,env,u,ns,ip,b);","if(u.pathname.startsWith('/api/banco/'))return swAfter(env,req,u,b,await banco(req,env,u,ns,ip,b));")
    s=one(s,"if(u.pathname==='/api/banco/soms'){","if(u.pathname==='/api/banco/sosw'){if(role==='staff')return PZJ({ok:false,reason:'forbidden'},403);return swOffice(env,u.hostname.endsWith('workers.dev')?1:0);}\nif(u.pathname==='/api/banco/soms'){")
    return one(s,".ac-c{display:flex!important",CSS+".ac-c{display:flex!important")
if __name__=='__main__':
    k,a,b=sys.argv[1:4];assert k=='server';open(b,'w',encoding='utf-8').write(server(open(a,encoding='utf-8').read()))
