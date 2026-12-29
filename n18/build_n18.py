# N-18 (29/12/2026, Maurizio «costruisci»): orario vivo. Uso: build_n18.py client|worker src dst
import sys,json,os
k,src,dst=sys.argv[1:4];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__))
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
if k=='worker':
    r("async function soState(env,test,fresh){",open(Q+'/ritmo.js').read()+"""/* Il ritmo di oggi: legge gli ordini, aggiorna l'ora detta al cliente (tabella a parte, gli ordini non si toccano) e torna il quadro per sito e Office. Acceso o spento per ogni locale; se qualcosa si rompe torna i tempi di sempre e l'ordine parte lo stesso. */
const RV_OFF={on:false,p:SO_PREP,d:SO_PREP,lag:0,hall:0,until:0,e:{}},RV_C=[null,null],RV_T=new WeakSet();
async function rvTab(env){if(RV_T.has(env.DB))return;await env.DB.batch([env.DB.prepare('CREATE TABLE IF NOT EXISTS rv_eta(id TEXT PRIMARY KEY,day TEXT,src TEXT,due INTEGER,b INTEGER,sh INTEGER,ts INTEGER,n INTEGER,ok INTEGER,ask INTEGER,pr INTEGER)'),env.DB.prepare('CREATE TABLE IF NOT EXISTS rv_cfg(k TEXT PRIMARY KEY,v TEXT)')]);RV_T.add(env.DB);}
async function rvCfg(env,tt){const x=await env.DB.prepare('SELECT v FROM rv_cfg WHERE k=?1').bind('c'+tt).first();let c={};try{c=JSON.parse(x&&x.v||'{}')||{};}catch(e){}return {on:typeof c.on==='boolean'?c.on:!!tt,hall:c.hall&&[1,2].includes(c.hall.l)?c.hall:null};}
const rvPcs=o=>{try{return JSON.parse(o.items||'[]').reduce((a,i)=>{const c=CATL.find(x=>x.id===String(i.id).split('~')[0]);return a+(!c||c.c==='pz'?+i.q||0:0);},0);}catch(e){return 1;}};
async function rvTick(env,tt,force){const now=Date.now(),day=pzDay();if(!force&&RV_C[tt]&&now-RV_C[tt].at<5000&&RV_C[tt].day===day)return RV_C[tt];try{await soTable(env);await rvTab(env);const c=await rvCfg(env,tt);if(!c.on)return RV_C[tt]={...RV_OFF,at:now,day};
  const [A,B]=await env.DB.batch([env.DB.prepare("SELECT id,ts,mode,slot,ptime,status,items,hist FROM site_orders WHERE test=?1 AND day=?2 AND mode IN ('pickup','delivery') AND status NOT IN ('refused','cancelled') ORDER BY ts LIMIT 300").bind(tt,day),env.DB.prepare('SELECT * FROM rv_eta WHERE day=?1').bind(day)]),R=new Map((B.results||[]).map(x=>[x.id,x])),L=[],W=[];
  for(const o of A.results||[]){const st=({new:'pending',accepted:'confirmed'})[o.status]||o.status,h={};try{for(const x of JSON.parse(o.hist||'[]'))if(['ready','delivering','done'].includes(x[0])&&!h[x[0]])h[x[0]]=+x[1];}catch(e){}
   const sl=String(o.ptime||o.slot||''),m=sl.match(/(\\d{1,2}):(\\d\\d)$/),ts=+o.ts,base={id:o.id,ts,mode:o.mode,st,n:rvPcs(o),h};let e=R.get(o.id),nw=!e;
   if(!e){const q=rvNew(L,now,c.hall),w=q[o.mode==='delivery'?'d':'p'];e={id:o.id,day,src:sl,due:m?socAt(day,m[1].padStart(2,'0')+':'+m[2]):Math.ceil((ts+w*6e4)/3e5)*3e5,b:rvCalc(L,now,c.hall).lag,ts:0,n:0,ok:0,ask:0,pr:w};e.sh=e.due;}
   else if(e.src!==sl&&m){e={...e,src:sl,due:socAt(day,m[1].padStart(2,'0')+':'+m[2]),b:rvCalc(L,now,c.hall).lag,n:0,ok:0,ask:0};e.sh=e.due;nw=true;}
   if(nw)W.push(e);R.set(o.id,e);L.push({...base,due:+e.due,b:+e.b||0});}
  const C=rvCalc(L,now,c.hall);for(const o of L){const t=C.e[o.id];if(!t||o.st==='pending'||o.st==='proposed')continue;const a=R.get(o.id),z=rvSay(a,t,now,!!(o.mode==='delivery'?o.h.delivering:o.h.ready));if(z.sh!==a.sh||(z.ask||0)!==(a.ask||0)){R.set(o.id,z);W.push(z);}}
  if(W.length)await env.DB.batch([...new Map(W.map(x=>[x.id,x])).values()].map(x=>env.DB.prepare('INSERT INTO rv_eta(id,day,src,due,b,sh,ts,n,ok,ask,pr) VALUES(?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11) ON CONFLICT(id) DO UPDATE SET src=?3,due=?4,b=?5,sh=?6,ts=?7,n=?8,ok=?9,ask=?10').bind(x.id,x.day,x.src,x.due,x.b,x.sh,x.ts,x.n,x.ok||0,x.ask||0,x.pr||0)));
  const N=rvNew(L,now,c.hall),e={};for(const o of L)if(o.st!=='done'){const x=R.get(o.id);e[o.id]={sh:+x.sh,due:+x.due,a:+x.ask||0,n:+x.n||0};}
  return RV_C[tt]={on:true,...N,lag:C.lag,hall:C.hall,until:C.hall?c.hall.ts+RV0.hallMin*6e4:0,e,at:now,day};}catch(err){return {...RV_OFF,err:1};}}
const rvPub=r=>({on:r.on,p:r.p,d:r.d,lag:r.lag,hall:r.hall,until:r.until,e:r.e});
/* Al cliente: ora prevista, ora promessa all'inizio, sala piena sì o no, «ti confermiamo l'ora» quando decide il locale. */
async function rvFor(env,tt,id){const R=await rvTick(env,tt),x=R.on&&R.e[id];return x?{t:rvHmB(x.sh),d:rvHmB(x.due),l:x.sh>x.due?1:0,w:R.hall?1:0,a:x.a?1:0}:null;}
const rvHmB=t=>new Date(t).toLocaleTimeString('fr-BE',{timeZone:'Europe/Brussels',hour:'2-digit',minute:'2-digit'});
async function rvSet(env,tt,b){await soTable(env);await rvTab(env);const c=await rvCfg(env,tt),now=Date.now();
 if([0,1,2].includes(b.hall))c.hall=b.hall?{l:b.hall,ts:now}:null;else if(typeof b.on==='boolean')c.on=b.on;
 else if(typeof b.id==='string'&&Number.isSafeInteger(b.t)&&b.t>now&&b.t<now+4*36e5){const x=await env.DB.prepare('SELECT e.due FROM rv_eta e JOIN site_orders o ON o.id=e.id WHERE e.id=?1 AND o.test=?2 AND o.status NOT IN (\\'done\\',\\'refused\\',\\'cancelled\\')').bind(b.id.slice(0,40),tt).first();if(!x)return null;await env.DB.prepare('UPDATE rv_eta SET sh=?2,ts=?3,n=n+1,ok=?4,ask=0 WHERE id=?1').bind(b.id.slice(0,40),b.t,now,Math.round((b.t-x.due)/6e4)).run();return rvPub(await rvTick(env,tt,true));}
 else return null;await env.DB.prepare('INSERT INTO rv_cfg(k,v) VALUES(?1,?2) ON CONFLICT(k) DO UPDATE SET v=?2').bind('c'+tt,JSON.stringify(c)).run();return rvPub(await rvTick(env,tt,true));}
async function soState(env,test,fresh){""")
    r("[cfg0,PZS]=await Promise.all([env.SITE.get('v2cfg_img').catch(()=>null),fvPause(env,test,fresh)]);","[cfg0,PZS,RV]=await Promise.all([env.SITE.get('v2cfg_img').catch(()=>null),fvPause(env,test,fresh),rvTick(env,test?1:0,fresh)]),gr=fresh?10:0,rvP=Math.max(SO_PREP,RV.p-gr),rvD=Math.max(SO_PREP,RV.d-gr);/* chi sta già compilando ha 10 minuti di tolleranza */")
    r("const raw=soSlots(H,today,n.m+SO_PREP).filter(t=>!cT(t));","const raw=soSlots(H,today,n.m+rvP).filter(t=>!cT(t)),rvS=soHm(Math.min(1439,n.m+rvD)),rvOk=t=>t>=rvS;")
    r("load=raw.map(","load=soSlots(H,today,n.m+SO_PREP).filter(t=>!cT(t)).map(")
    r("if(open&&raw.length&&full.has(today+'|'+raw[0]))open=false;","if(open&&!raw.length&&rvP>SO_PREP)open=false;if(open&&raw.length&&full.has(today+'|'+raw[0]))open=false;")
    r("x:dpause?[]:slots.filter(t=>!dp.has(t)&&!dT(t))}","x:dpause?[]:slots.filter(t=>rvOk(t)&&!dp.has(t)&&!dT(t))}")
    r("dslots=slots.filter(t=>!dp.has(t)&&!dT(t));","dslots=slots.filter(t=>rvOk(t)&&!dp.has(t)&&!dT(t));")
    r("days,cap,load,dslots,dopen};}","days,cap,load,dslots,dopen,rv:RV};}")
    r("prep:SO_PREP,open:st.open","prep:st.rv.p,dprep:st.rv.d,rv:st.rv.on&&(st.rv.lag>5||st.rv.p>SO_PREP)?1:0,open:st.open")
    r("delete r.hist;return SOJ({ok:true,...r,h:hs});","delete r.hist;let rv=null;if(['confirmed','accepted','preparing','ready','delivering'].includes(r.status))rv=await rvFor(env,u.hostname.endsWith('workers.dev')?1:0,id);return SOJ({ok:true,...r,h:hs,rv});")
    r("'/api/banco/sodp','/api/banco/soitem'].includes","'/api/banco/sodp','/api/banco/sorv','/api/banco/soitem'].includes")
    r(" if(p==='/api/banco/sopass'){"," if(p==='/api/banco/sorv'){const x=await rvSet(env,test,b);return SOJ(x?{ok:true,rv:x}:{ok:false,reason:'bad'});}\n if(p==='/api/banco/sopass'){")
    r("sp:!!st.hrs.s[day]}:null,cap:st.cap","sp:!!st.hrs.s[day]}:null,rv:rvPub(st.rv),cap:st.cap")
    r("return SOJ({ok:true,pass:ps});}","RV_C[test]=null;return SOJ({ok:true,pass:ps});}")
    # Office, italiano e francese: stesso codice, parole diverse
    e=lambda x:json.dumps(x,ensure_ascii=False)[1:-1]
    T=[{"h":"Come va la sala?","l":["Tranquilla","Piena","Strapiena"],"ok":"Puntuali","late":"Ritardo di {n} min","nw":"Chi ordina adesso: ritiro {p}, consegna {d}","un":"fino alle {t}","ask":"Più di 30 min di ritardo: che ora diciamo?","say":"Avvisa il cliente","sees":"Il cliente vede {t} (prima {o})","err":"Non salvato: riprova.","on":"⏱ Orario vivo: "},
       {"h":"Comment va la salle ?","l":["Calme","Pleine","Débordée"],"ok":"À l’heure","late":"Retard de {n} min","nw":"Commande maintenant : retrait {p}, livraison {d}","un":"jusqu’à {t}","ask":"Plus de 30 min de retard : quelle heure annoncer ?","say":"Prévenir le client","sees":"Le client voit {t} (avant {o})","err":"Pas enregistré : réessayez.","on":"⏱ Horaire en direct : "}]
    def both(a,f):
        global s
        a=e(a);assert s.count(a)==2,(s.count(a),a[:90]);i=s.index(a);j=s.index(a,i+1);s=s[:i]+e(f(0))+s[i+len(a):j]+e(f(1))+s[j+len(a):]
    J=open(Q+'/office.js').read()
    both("function renderOrd(){",lambda i:J.replace('__RVT__',json.dumps(T[i],ensure_ascii=False))+"function renderOrd(){")
    both("+tkBand(o,d,now)+",lambda i:"+tkBand(o,d,now)+rvTk(o)+")
    both("OS.open=r.open;OS.wa=r.wa;",lambda i:"OS.open=r.open;OS.rv=r.rv;OS.wa=r.wa;")
    both("const h=(OS.pause?'<button type=\"button\" class=\"tk-pz\"",lambda i:"const h=rvBar()+(OS.pause?'<button type=\"button\" class=\"tk-pz\"")
    both("<button class=\"b bk\" id=\"ordWa\">",lambda i:"'+(OS.rv?'<button type=\"button\" class=\"b '+(OS.rv.on?'bv':'bk')+'\" data-rvo=\"1\">'+RVT.on+(OS.rv.on?\""+["SÌ","OUI"][i]+"\":'N'+\""+["O","ON"][i]+"\")+'</button>':'')+'<button class=\"b bk\" id=\"ordWa\">")
    r(".tk-pz{width:100%",e(".tk-w.w{width:auto;max-width:none;height:auto;margin:0;padding:0 12px!important}.rv-b{display:grid;gap:7px;margin:0 0 8px;padding:9px 10px;border-radius:16px;border:1px solid #2a3240;background:#171c26;color:#fff;font-family:Inter,system-ui,sans-serif}.rv-t{display:flex;align-items:center;justify-content:space-between;gap:8px}.rv-t b{font-size:.98rem;font-weight:800}.rv-t span{font-size:.84rem;font-weight:800;white-space:nowrap}.rv-t .g{color:#2ee59d}.rv-t .o{color:#ff8a3d}.rv-t .r{color:#ff6b72}.rv-h{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}.rv-h button{display:grid;place-items:center;align-content:center;gap:1px;min-height:54px;padding:4px 2px;border-radius:12px;border:1px solid #2a3240;background:#0d1118;color:#cfd5db;font:800 .86rem Inter,system-ui,sans-serif;cursor:pointer;--c:#2ee59d}.rv-h .h1{--c:#ff8a3d}.rv-h .h2{--c:#ff3b44}.rv-h i{font-style:normal;font-size:1.05rem}.rv-h button[aria-pressed=true]{border-color:var(--c);color:#fff;background:color-mix(in srgb,var(--c) 20%,#0d1118);box-shadow:0 0 12px color-mix(in srgb,var(--c) 40%,transparent)}.rv-b small{color:#9aa4b2;font-size:.76rem;line-height:1.3}.rv-k{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:6px 10px;padding:8px 12px;background:#0b2b33;border-top:1px solid #22d3ee;color:#d7f6fc;font:600 .86rem Inter,system-ui,sans-serif}.rv-k.ask{background:#2b1216;border-color:#ff3b44;color:#fff}.rv-k div{display:flex;align-items:center;gap:6px;flex:1 1 100%}.rv-k div b{flex:none;font-size:1.25rem;min-width:66px;text-align:center}.rv-k button{min-width:44px;min-height:44px;border-radius:12px;border:1px solid #2a3240;background:#171c26;color:#fff;font:800 1.2rem Inter,system-ui,sans-serif;cursor:pointer}.rv-k .go{flex:1 1 auto;min-width:0;padding:0 6px;line-height:1.1;font-size:.88rem;background:#2ee59d;border-color:#2ee59d;color:#0b0d10}.rv-b .rv-e,.rv-e{color:#ff8a90;font-weight:700;width:100%}\n")+".tk-pz{width:100%")
else:
    r("function doneDraw(){setTimeout(nmGo,0);","""/* N-18 (29/12/2026): orario vivo. L'ora prevista arriva dal server con lo stato dell'ordine; se cambia, quella di prima resta barrata e si dice perché. */
var RVX={fr:{n:'Nouvelle heure prévue',a:'vers {t}',h:'Salle pleine : merci de patienter.',k:'Cuisine un peu en retard, merci.',c:'Nous avons du retard : nouvelle heure confirmée sous peu.',e:'Arrivée prévue vers {t}',b:'dès que possible'},it:{n:'Nuovo orario previsto',a:'verso le {t}',h:'Sala piena: grazie per l’attesa.',k:'Cucina un po’ in ritardo, grazie.',c:'Siamo in ritardo: tra poco ti confermiamo la nuova ora.',e:'Arrivo previsto verso le {t}',b:'prima possibile'},en:{n:'New expected time',a:'around {t}',h:'Dining room full: thanks for waiting.',k:'Kitchen running a bit late, thank you.',c:'We are running late: new time confirmed shortly.',e:'Expected around {t}',b:'as soon as possible'},nl:{n:'Nieuw verwacht uur',a:'rond {t}',h:'Zaal vol: bedankt voor je geduld.',k:'Keuken loopt wat achter, bedankt.',c:'We hebben vertraging: we bevestigen zo het nieuwe uur.',e:'Verwacht rond {t}',b:'zo snel mogelijk'}};
function rvT(){return RVX[L()]||RVX.fr;}
function asN(){return SO?(CMODE==='delivery'&&SO.dprep||SO.prep):20;}
function asH(){var t=Math.ceil((Date.now()+asN()*6e4)/3e5)*3e5;return new Date(t).toLocaleTimeString('fr-BE',{timeZone:'Europe/Brussels',hour:'2-digit',minute:'2-digit'});}
function asT(x){x=x.replace('{n}',asN());return SO&&SO.rv?x.replace(/\\s*\\(.*\\)/,'')+' · '+rvT().a.replace('{t}',asH()):x;}
function rvP(s,d){var v=LAST.rv,t=rvT();if(!v||s==='ready'||s==='done')return '';if(v.a)return '<p class="v3vv ask" role="status"><s>'+esc(v.t)+'</s><span>'+esc(t.c)+'</span></p>';if(v.l)return '<p class="v3vv" role="status"><b>'+esc(v.t)+'</b><s>'+esc(v.d)+'</s><em>'+esc(t.n)+'</em><span>'+esc(s==='delivering'?'':v.w?t.h:t.k)+'</span></p>';return '<p>'+(s==='delivering'?esc(t.e.replace('{t}',v.t)):LAST.slot==='asap'&&!LAST.pt?esc(d.okH.replace('{t}',rvT().a.replace('{t}',v.t))):esc(d.okH.replace('{t}',v.t)))+'</p>';}
function doneDraw(){setTimeout(nmGo,0);""")
    r("(s==='ready'||s==='done'?'':'<p>'+esc(d.okH","(rvP(s,d)?rvP(s,d):s==='ready'||s==='done'?'':'<p>'+esc(d.okH")
    r("o.st=j.status;o.pt=j.ptime||o.pt;","o.st=j.status;o.pt=j.ptime||o.pt;var rv0=JSON.stringify(o.rv||null),rt=o.rv&&o.rv.t;o.rv=j.rv||null;var rvC=rv0!==JSON.stringify(o.rv),rvN=!!(rt&&o.rv&&o.rv.t!==rt);")
    r("if(was!==now||pt!==o.pt||f>1||","if(rvN&&was===now){sDing();vib([20,40,20]);}if(was!==now||rvC||pt!==o.pt||f>1||")
    r("function sgLine(){var s=sgS(LAST);return s==='pending'?sgT().w:s==='proposed'?sgT().pr:sgNames()[Math.min(4,sgAt(s))];}","function sgLine(){var s=sgS(LAST),v=LAST.rv;return s==='pending'?sgT().w:s==='proposed'?sgT().pr:sgNames()[Math.min(4,sgAt(s))]+(v&&s!=='ready'?' · '+v.t:'');}")
    r("esc(q.asap.replace('{n}',SO.prep))","esc(asT(q.asap))")
    r("""data-sl="asap">⚡ '+SO.prep+' min</button>'""","""data-sl="asap">⚡ '+(SO.rv?'≈ '+asH():asN()+' min')+'</button>'""")
    r("esc(d.asap.replace('{n}',SO.prep))+'</option>'","esc(asT(d.asap))+'</option>'")
    r("esc(f.slot==='asap'?d.asap.replace('{n}',SO.prep):slName(f.slot))","esc(f.slot==='asap'?asT(d.asap):slName(f.slot))")
    r(".v3kp{display:flex",".v3dn .v3dh .v3vv{display:flex;flex-wrap:wrap;align-items:baseline;gap:0 8px;color:#fff}.v3vv b{font:800 1.5rem/1.1 Inter,sans-serif;color:#8fe9f7;letter-spacing:-.02em}.v3vv s{font-weight:700;opacity:.6}.v3vv span{flex:1 1 100%;min-width:0}.v3vv em{font-style:normal;font-weight:800;color:#8fe9f7;white-space:nowrap}@media(max-height:700px){.v3vv b{font-size:1.2rem}.v3dn .v3dh:has(.v3vv)~.v3kp{display:none}}@media(max-height:600px){.v3dn .v3dh:has(.v3vv)~.v3win{padding:4px 8px!important;gap:0!important}.v3dn .v3dh:has(.v3vv)~.v3win small{line-height:1.15}.v3dn .v3dh:has(.v3vv){padding-block:4px}}.v3dn .v3dh .v3vv.ask{display:block}.v3vv.ask s{margin-right:5px}@media(max-width:400px){.v3dn .v3dh .v3vv{gap:0 6px;letter-spacing:-.01em}.v3dn .v3dh:has(.v3vv) h2{font-size:1rem!important}}\\n.v3kp{display:flex")
open(dst,'w',newline='').write(s)
