#!/usr/bin/env python3
"""Schede ordini (Maurizio 30/12/2026 18:18, ispettore 18:40): chiuse in fondo su verde scuro con ✓ grande, un colore fisso per stato, banda verde che pulsa
quando il cliente fa la sua parte. Uso: python3 n30e/schede.py <src> <dst>"""
import json,re,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:170]);return s.replace(a,b)
def rx(s,p,b,n=1):
    s,c=re.subn(p,b if callable(b) else (lambda m:b),s);assert c==n,(c,p[:120]);return s
T={'it':{'sh':'Chiuse oggi','ok':'Il cliente accetta le {t}','no':'Il cliente non accetta le {t}: annullata','bill':'chiede il conto','paid':'ha pagato dal telefono','tb':'Tavolo {n}','card':'💳 Carta','cash':'💶 Contanti','on':'📱 già pagato','bk':'{n} accetta il nuovo orario: {t}','go':'APRI','more':'altri {n}','lp':'Pagato','r':'🛍 PRONTA','p':'🔥 IN PREPARAZIONE','or':'🛍 Pronto','op':'🔥 In preparazione','sn':'NUOVA'},
'fr':{'sh':'Fermées aujourd’hui','ok':'Le client accepte {t}','no':'Le client refuse {t} : annulée','bill':'demande l’addition','paid':'a payé par téléphone','tb':'Table {n}','card':'💳 Carte','cash':'💶 Espèces','on':'📱 déjà payé','bk':'{n} accepte le nouvel horaire : {t}','go':'OUVRIR','more':'encore {n}','lp':'Payée','r':'🛍 PRÊTE','p':'🔥 EN PRÉPARATION','or':'🛍 Prête','op':'🔥 En préparation','sn':'NOUVELLE'}}
for k,x in T['fr'].items():T['fr'][k]=re.sub(r' ([?!:;»])','\u00a0\\1',x)
JS=r"""
/* La parte del cliente a servizio in corso (30/12/2026, Maurizio): una banda verde che pulsa finché qualcuno la tocca su questo schermo; poi resta ferma.
   Si legge da ciò che c'è già: passi dell'ordine, conto del tavolo, risposta alla prenotazione. */
let EV0=false;const EVS=(()=>{try{const x=localStorage.getItem('of_ev');EV0=x===null;return JSON.parse(x||'{}')||{};}catch(e){return {};}})(),EVI={"✓":1};
const evHit=k=>{if(!k||EVS[k])return false;const n=Date.now();EVS[k]=n;for(const x in EVS)if(n-EVS[x]>1728e5)delete EVS[x];try{localStorage.setItem('of_ev',JSON.stringify(EVS));}catch(e){}return true;};
/* Risposta all'orario proposto: vale solo se è l'ultima cosa successa alla comanda. */
function evOrd(o){let h=[];try{h=JSON.parse(o.hist||'[]');}catch(e){}const x=h[h.length-1];if(!x||h.length<2||x[2]!=='cliente'||x[0]!==o.status||!['confirmed','cancelled'].includes(x[0]))return null;return {k:'o'+o.id+x[1],ok:x[0]==='confirmed',t:n0(x[1]),hot:!EVS['o'+o.id+x[1]]&&Date.now()-n0(x[1])<108e5};}
const evHm=o=>(/\d\d:\d\d$/.exec(o.ptime||'')||[''])[0],evTx=(o,e)=>EVX[e.ok?'ok':'no'].replace('{t}',evHm(o)),evBand=o=>{const e=evOrd(o);return e?'<span class="ev'+(e.ok?'':' ko')+(e.hot?' p':'')+'">'+(e.ok?'✓ ':'✕ ')+esc(evTx(o,e))+'</span>':'';};
const evBill=t=>{const x=t.session;return x&&x.billMethod?{k:'b'+x.id+x.billMethod,paid:x.billMethod==='online',how:x.billMethod==='online'?EVX.on:x.billMethod==='card'?EVX.card:EVX.cash,hot:!EVS['b'+x.id+x.billMethod]}:null;};
const evUp=x=>x[0].toUpperCase()+x.slice(1);
const evBk=x=>x.via==='customer'&&x.status==='confirmed'&&new Date(x.at)>Date.now()-36e5?{k:'r'+x.id+x.at,hot:!EVS['r'+x.id+x.at]}:null;
/* In cima agli ordini: una riga per ogni risposta non ancora toccata, anche se la scheda è più in basso o in un altro reparto. */
function evTop(){const L=[];for(const o of OS.rows){const e=evOrd(o);if(e&&e.hot)L.push([e.ok,'o|'+o.id,'#'+esc(o.code||o.num)+' '+esc(o.name),esc(evTx(o,e))]);}const S={};
 if(SA.d){for(const t of SA.d.tables||[]){const e=evBill(t);if(e&&e.hot&&!S[e.k]){S[e.k]=1;L.push([true,'t|'+t.id,'🍽 '+esc(EVX.tb.replace('{n}',t.number))+' · '+eur(t.session.totalMinor/100),esc(EVX[e.paid?'paid':'bill'])+' · '+e.how]);}}
  for(const x of SA.d.bookings||[]){const e=evBk(x);if(e&&e.hot)L.push([true,'r|'+x.id,'📅 '+x.guests+' 👤',esc(EVX.bk.replace('{n}',x.name).replace('{t}',bkHour(x)))]);}}
 return L.slice(0,4).map(x=>'<button type="button" class="ev-t p'+(x[0]?'':' ko')+'" data-ev="'+esc(x[1])+'"><i>'+(x[0]?'✓':'✕')+'</i><span><b>'+x[2]+'</b><small>'+x[3]+'</small></span><em>'+EVX.go+'</em></button>').join('')+(L.length>4?'<small class="ev-m">+ '+EVX.more.replace('{n}',L.length-4)+'</small>':'');}
document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-ev]');if(!b)return;const i=b.dataset.ev.indexOf('|'),k=b.dataset.ev[0],id=b.dataset.ev.slice(i+1);dvib(8);
 if(k==='o'){const o=OS.rows.find(x=>x.id===id),v=o&&evOrd(o);if(!v)return;OS.openId=id;OS.shut[id]=1;evHit(v.k);ordAck();ordPaint();const n=$('osc_'+id);if(n)n.scrollIntoView({block:'center'});return;}
 if(k==='t'){const t=SA.d&&SA.d.tables.find(x=>x.id===id),v=t&&evBill(t);if(v)evHit(v.k);SA.bk=0;SA.past=0;SA.set=0;SA.sel=id;if(t)SA.room=t.room_id;go('sala');return;}
 const x=SA.d&&(SA.d.bookings||[]).find(z=>z.id===id),v=x&&evBk(x);if(v)evHit(v.k);SA.pv='b';SA.bf=x&&bkDay(x.at)===bkDay(Date.now())?'today':'all';go('pren');});
/* Primo tocco sulla scheda stessa: ordine, tavolo o prenotazione. */
document.addEventListener('click',e=>{if(!e.target.closest)return;const c=e.target.closest('.tk');if(c&&c.id){const o=OS.rows.find(x=>'osc_'+x.id===c.id),v=o&&evOrd(o);if(v&&evHit(v.k))setTimeout(ordPaint);return;}
 if(TAB==='sala'&&e.target.closest('#sala')){const t=SA.d&&SA.d.tables.find(z=>z.id===SA.sel),v=t&&evBill(t);if(v&&evHit(v.k))salaR();}const r=e.target.closest('.bk-i');const q=r&&r.querySelector('[data-evk]');if(q&&evHit(q.dataset.evk))setTimeout(()=>salaR());});
"""
CSS=r"""
/* Schede: un colore pieno per stato, chiuse su verde scuro con ✓ grande, banda del cliente */
.tk .tk-m u,.tk.cl .tk-m u{background:var(--k);color:#07090d}.tk .tk-m u.kw{color:#fff}
.tk.cl{opacity:1}.tk.cl.dn{background:#0c3b27;border-color:#18a957;border-left:5px solid #2ee59d}.tk.dn .tk-in{background:#0b1510}.tk.dn .tk-m small{color:#a9dcc2}.tk.dn .tk-c i{background:#082a1b;border-color:#1d6b46;color:#d5f5e4}.tk .tk-h i.dn-v{display:inline-grid;place-items:center;width:34px;height:34px;margin-right:8px;border-radius:50%;background:#2ee59d;color:#07140d;font:900 1.35rem/1 Inter,system-ui,sans-serif;vertical-align:-.22em}
.tk-sh{display:flex;align-items:center;gap:10px;margin:18px 2px 9px;color:#7fe5ab;font:800 .98rem Inter,system-ui,sans-serif}.tk-sh:after{content:"";flex:1;height:1px;background:#1d6b46}.tk-sh em{order:2;font-style:normal;color:#d5f5e4;font-variant-numeric:tabular-nums}
.tk-w.a i,.tk-w.s i{background:#263244}.tk-nt{background:#141d2b;border-color:#4da3ff}
.ev{display:block;margin:0;padding:9px 12px;border-radius:11px;border:1px solid #2ee59d;background:#0f7a45;color:#fff;font:800 .95rem/1.25 Inter,system-ui,sans-serif;overflow-wrap:anywhere}.ev.ko{border-color:#ff3b44;background:#8f1820}
.ev-t{display:grid;grid-template-columns:34px minmax(0,1fr) auto;align-items:center;gap:10px;width:100%;min-height:58px;margin:0 0 9px;padding:8px 12px;border-radius:15px;border:2px solid #2ee59d;background:#0f7a45;color:#fff;text-align:left;font-family:Inter,system-ui,sans-serif;cursor:pointer}.ev-t i{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:#2ee59d;color:#07140d;font:900 1.25rem/1 Inter,system-ui,sans-serif}.ev-t b{display:block;font-size:1rem;line-height:1.2;overflow-wrap:anywhere}.ev-t small{display:block;margin-top:2px;font-size:.86rem;line-height:1.25;color:#e2fbee}.ev-t em{font:800 .84rem Inter,system-ui,sans-serif;font-style:normal}.ev-t.ko{border-color:#ff3b44;background:#8f1820}.ev-t.ko i{background:#ff3b44;color:#fff}.ev-t.ko small{color:#ffe3e5}.ev-m{display:block;margin:0 2px 9px;color:#7fe5ab;font-weight:700}
.ev.p,.ev-t.p{animation:evp 1.15s ease-in-out infinite}.ev.ko.p,.ev-t.ko.p{animation-name:evk}@keyframes evp{50%{background:#18a957;box-shadow:0 0 0 3px rgba(46,229,157,.4),0 0 22px rgba(46,229,157,.75)}}@keyframes evk{50%{background:#c9222c;box-shadow:0 0 0 3px rgba(255,59,68,.4),0 0 22px rgba(255,59,68,.75)}}
.sa-al.bl{border-color:#2ee59d;background:#0f7a45}.rz-n.u{--c:#cfd5db}.rz-n.bl{--c:#2ee59d}.rz-n.bl.sn .rz-s{animation:none}.pr-w.ev{margin:8px 0 0}
@media(max-width:350px){.tk .tk-h i.dn-v{width:26px;height:26px;margin-right:5px;font-size:1.05rem}.tk.dn .tk-1{gap:3px 6px}.tk.dn .tk-h{font-size:1.1rem}}
@media(prefers-reduced-motion:reduce){.ev.p,.ev-t.p{animation:none;outline:2px solid #fff}}
"""
def office(v,l):
    t=T[l]
    CY='#22d3ee';G='#2ee59d'
    # colori: «pronta» non è più verde come «chiusa»
    v=rx(v,r"ready:\['%s',(\"[^\"]*\")\]"%G,lambda m:"ready:['%s',%s]"%(CY,m.group(1)))
    v=rx(v,r"ready:\[(['\"])🟢 [^'\"]*\1,'%s'\]"%G,"ready:[\"%s\",'%s']"%(t['or'],CY))
    v=rx(v,r"(preparing|accepted):\[(['\"])🟡 [^'\"]*\2",lambda m:'%s:["%s"'%(m.group(1),t['op']),2)
    v=rx(v,r"\[\['ready',\"🟢 [^\"]*\",'%s'\]\]"%G,"[['ready',\"%s\",'%s']]"%(t['r'],CY))
    v=rx(v,r"\['preparing',\"🟡 [^\"]*\"","['preparing',\"%s\""%t['p'])
    v=one(v,"const TKNEW=o=>","const TKI={pending:'🔔',new:'🔔',proposed:'🕒',confirmed:'✓',preparing:'🔥',accepted:'🔥',ready:'🛍',delivering:'🛵',done:'✓',refused:'✕',cancelled:'✕'},EVX="+json.dumps({k:t[k] for k in('ok','no','bill','paid','tb','card','cash','on','bk','go','more','sh')},ensure_ascii=False)+";"+JS.replace(',EVI={"✓":1}','')+"\nconst TKNEW=o=>")
    # scheda
    v=one(v,"function tkRow(o,now){const c=(TKC[o.status]||['#9aa4b2'])[0],","function tkRow(o,now){const dn=o.status==='done'&&!pdAsk(o),c=o.status==='done'&&!dn?'#ff3b44':(TKC[o.status]||['#9aa4b2'])[0],")
    v=one(v,"+(open?'':' cl')+(lt?","+(open?'':' cl')+(dn?' dn':'')+(lt?")
    v=one(v,"""<b class="tk-h">'+tt+'</b>""","""<b class="tk-h">'+(dn?'<i class="dn-v">✓</i>':'')+tt+'</b>""")
    v=one(v,"""' <u>'+tkLbl(o)+'</u></small>""","""' <u'+(c==='#ff3b44'?' class="kw"':'')+'>'+(o.status==='done'&&!dn?'💶':TKI[o.status]||'')+' '+tkLbl(o)+'</u></small>""")
    v=one(v,"+(o.vf?'<span class=\"pd-t\">'+PDX.v+'</span>':'')+","+(o.vf?'<span class=\"pd-t\">'+PDX.v+'</span>':'')+evBand(o)+")
    # elenco: aperte sopra, chiuse sotto il loro titolo
    v=one(v,"act=R.filter(o=>o.status==='done'&&pdAsk(o)).concat(","act=R.filter(o=>{const e=evOrd(o);return e&&!e.ok&&(e.hot||OS.openId===o.id);}).concat(R.filter(o=>o.status==='done'&&pdAsk(o))).concat(")
    v=one(v,"const h=sayTop(act.concat(done))+rvBar()","const h=sayTop(act.concat(done))+evTop()+rvBar()")
    v=one(v,"act.map(o=>tkRow(o,now)).join('')+done.map(o=>tkRow(o,now)).join('')","act.map(o=>tkRow(o,now)).join('')+(done.length?'<h3 class=\"tk-sh\">✓ '+EVX.sh+' · '+done.length+'<em>'+eur(done.reduce((a,o)=>a+n0(o.total),0))+'</em></h3>':'')+done.map(o=>tkRow(o,now)).join('')")
    # sala
    v=rx(v,r"S=\{received:\[(['\"][^'\"]*['\"]),'#ff8a3d'\],accepted:\[(['\"][^'\"]*['\"]),'#2ee59d'\],served:\[(['\"])([^'\"]*)\3,'#9aa4b2'\],rejected:\[([^\]]*?),'#ff5a62'\]\}",lambda m:"S={received:[%s,'#ff3b44'],accepted:[%s,'#ff8a3d'],served:['✓ %s','#2ee59d'],rejected:[%s,'#9aa4b2']}"%(m.group(1),m.group(2),m.group(4),m.group(5)))
    v=one(v,"""--c:'+(a?'#ff8a3d':'#2ee59d')+'""","""--c:'+(a?'#ff3b44':'#ff8a3d')+'""")
    v=rx(v,r"if\(x\.billMethod\)o\.push\(\['b'\+x\.id\+x\.billMethod,('[^']*'|\"[^\"]*\")\]\)",lambda m:"if(x.billMethod)o.push(['b'+x.id+x.billMethod,x.billMethod==='online'?evUp(EVX.paid):%s])"%m.group(1))
    v=rx(v,r"bl:(\"[^\"]*\"),u:",lambda m:"bl:x&&x.billMethod==='online'?%s:%s,u:"%(json.dumps(t['lp'],ensure_ascii=False),m.group(1)))
    v=one(v,"return {cls:k+(SA.sel","return {cls:k+(k==='bl'&&!evBill(t).hot?' sn':'')+(SA.sel")
    v=rx(v,r"(<b>)🧾 [^<]*(</b><span>)('|\")\+\(x\.billMethod==='card'\?(['\"])[^'\"]*\4:(['\"])[^'\"]*\5\)",lambda m:m.group(1)+m.group(3)+"+(evBill(x_).paid?'✅ ':'🧾 ')+evUp(EVX[evBill(x_).paid?'paid':'bill'])+"+m.group(3)+m.group(2)+m.group(3)+"+evBill(x_).how".replace('x_','t')).replace('evBill(x_)','evBill(t)')
    # prenotazioni
    v=one(v,"+(w?'<p class=\"pr-w\">✓ '+esc(w)+'</p>':'');}","+(w?evBk(x)?'<p class=\"pr-w ev'+(evBk(x).hot?' p':'')+'\" data-evk=\"'+evBk(x).k+'\">✓ '+esc(w)+'</p>':'<p class=\"pr-w\">✓ '+esc(w)+'</p>':'');}")
    # al primo avvio su un telefono ciò che c'era già non pulsa; a ogni lettura della sala si rivede la cima degli ordini
    v=one(v,"SA.d=r;SA.none=!r.tables.length&&!(r.bookings||[]).length;","SA.d=r;SA.none=!r.tables.length&&!(r.bookings||[]).length;if(EV0){EV0=false;evHit('0');for(const x of r.bookings||[]){const e=evBk(x);if(e)evHit(e.k);}}if(TAB==='ord')setTimeout(ordPaint);")
    return v
def srv(s):
    test='const PR_TAG=' in s
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    i=s.index('const OFFICE_CSS="')+len('const OFFICE_CSS=');c,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(c.rstrip('\n')+CSS,ensure_ascii=False)+s[i+n:]
    # chi ha risposto: il cliente. YouFive lo riceve e lo restituisce; quello di prima non conosce la voce e riceve lo stesso cambio senza
    s=one(s,"async function soTell(env,o,test,status,time,cash){if(o.five!==1||!env.FIVE_SITE_PASS_SECRET)return null;\n try{const r=await soFivePost(env,'/site-order-sync',{test:!!test,orders:[{id:o.id,rev:o.frev||0,change:{status,...(time?{time}:{}),...(cash?{cash}:{})}}]},cash?5000:2500);if(!r.ok)return null;",
      "async function soTell(env,o,test,status,time,cash,cu){if(o.five!==1||!env.FIVE_SITE_PASS_SECRET)return null;\n try{const q=c=>soFivePost(env,'/site-order-sync',{test:!!test,orders:[{id:o.id,rev:o.frev||0,change:{status,...(time?{time}:{}),...(cash?{cash}:{}),...(c?{customer:true}:{})}}]},cash?5000:2500);let r=await q(cu);if(cu&&r.status===400)r=await q(false);if(!r.ok)return null;")
    s=one(s,"const f5=await soTell(env,r0,r0.test,ns);","const f5=await soTell(env,r0,r0.test,ns,null,null,true);")
    s=one(s,"r.status==='proposed'?r.time||'':'YouFive',...cn]","r.status==='proposed'?r.time||'':r.customer===true?'cliente':'YouFive',...cn]")
    if test:
        s=one(s,"billMethod:null,openedAt:L[0].createdAt,orders:L};}","billMethod:null,openedAt:L[0].createdAt,orders:L};}\n  for(const [n,m] of Object.entries(S.bm||{})){const t=r.tables.find(z=>z.number===n);if(t){const L=[{id:'venti-t'+n,status:'served',guest:'Ana (finta)',member:false,createdAt:new Date(Date.now()-3e6).toISOString(),totalMinor:4200,notes:'',lines:[{name:'Diavola',quantity:2,totalMinor:3000},{name:'Tiramisù',quantity:2,totalMinor:1200}],by:'Marco',via:'office'}].concat(t.session?t.session.orders:[]);t.session={id:'5e56'+t.id.slice(4),totalMinor:L.reduce((a,o)=>a+o.totalMinor,0),people:2,covers:2,waiterCalled:false,billMethod:m,openedAt:L[0].createdAt,orders:L};}}")
        s=one(s,"if(u.pathname==='/nuovo'){",VENTI+"if(u.pathname==='/nuovo'){")
        s=one(s,"const sp=await simPage(req,u);","const sp=await simPage(req,u,{DB:env.PROVA});");s=one(s,"const simPage=async(req,u)=>{","const simPage=async(req,u,env)=>{")
    return s
VENTI=r"""/* Venti comande FINTE per guardare le schede (30/12/2026): tutte le fasi, le risposte del cliente e due tavoli che chiudono. */
if(u.pathname==='/venti'){if(req.method==='POST'){await soTable(env);const now=Date.now(),D=pzDay(now),M=6e4,hm=t=>new Intl.DateTimeFormat('fr-BE',{timeZone:'Europe/Brussels',hour:'2-digit',minute:'2-digit'}).format(new Date(t)),N=['Luca','Sofia','Emma','Noah','Giulia','Louis','Anna','Pietro','Chloé','Jules','Marta','Hugo','Elena','Tom','Sara','Victor','Bianca','Arthur','Rosa','Émile'],I=[['Margherita',12.5],['Diavola',15],['Parmigiana',16],['4 Formaggi',15.5],['Tahiti',15]];
 const st=['pending','proposed','confirmed!','cancelled!','confirmed','confirmed','preparing','preparing','ready','delivering','delivering'].concat(Array(9).fill('done'));await PR_DB.prepare("DELETE FROM site_orders WHERE test=1 AND id LIKE 'venti%'").run();
 for(let i=0;i<20;i++){const s=st[i].replace('!',''),cu=st[i].endsWith('!'),dl=i%3!==1||s==='delivering',a=I[i%5],b=I[(i+2)%5],sub=a[1]+b[1],fee=dl?5:0,ts=now-(20+i*9)*M,due=s==='done'?ts+45*M:now+(12+i*6)*M,h=[['pending',ts]];if(s==='proposed'||cu)h.push(['proposed',ts+3*M,hm(due),'Marco','s']);if(cu)h.push([s,now-(i+1)*20e3,'cliente']);else if(s!=='pending'&&s!=='proposed')for(const x of ['confirmed','preparing','ready','delivering','done']){if(x==='delivering'&&!dl)continue;h.push([x,ts+h.length*7*M,'','Marco','s']);if(x===s)break;}
  const R={id:'venti'+String(i).padStart(2,'0')+meHex(6),k:meHex(12),ts,day:D,num:900+i,code:'V'+(900+i),test:1,status:s,mode:dl?'delivery':'pickup',name:N[i]+' (finto)',phone:'04700000'+String(10+i),addr:dl?'Rue de la Preuve '+(i+1)+', 1400 Nivelles':'',slot:hm(due),ptime:s==='proposed'||cu?hm(due):null,pay:i%2?'card':'cash',note:i===6?'Citofono rotto, chiamare':'',items:JSON.stringify([{n:a[0],q:1,p:a[1]},{n:b[0],q:1,p:b[1]}]),sub,fee,total:sub+fee,lang:'fr',upd:h[h.length-1][1],hist:JSON.stringify(h),five:-1};
  const K=Object.keys(R);await PR_DB.prepare('INSERT INTO site_orders('+K.join(',')+') VALUES('+K.map((_,j)=>'?'+(j+1)).join(',')+')').bind(...K.map(x=>R[x])).run();}
 const S=JSON.parse(await kvG('sim_n19')||'{"bk":[],"to":[]}');S.bm={'2':'card','3':'online'};await kvS('sim_n19',JSON.stringify(S));return new Response('{"ok":true}',{headers:{'content-type':'application/json'}});}
 return PG('<h1>🧪 Venti comande finte</h1><p>Mette nell’Office di prova 20 comande in tutte le fasi, due risposte del cliente e due tavoli che chiudono il conto. Le 20 di prima si tolgono.</p><button id="g">Metti le 20 comande</button><p id="m"></p><a class="b" href="/office">Apri l’Office di prova</a><script>document.getElementById("g").onclick=function(){var b=this;b.disabled=true;fetch("/venti",{method:"POST"}).then(function(r){return r.json();}).then(function(j){document.getElementById("m").textContent=j.ok?"✓ Fatto: apri l’Office, reparto Ordini.":"Non è riuscito.";b.disabled=false;}).catch(function(){document.getElementById("m").textContent="Non è riuscito: tocca di nuovo.";b.disabled=false;});};</script>');}
"""
if __name__=='__main__':open(sys.argv[2],'w').write(srv(open(sys.argv[1]).read()))
