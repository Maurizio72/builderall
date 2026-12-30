# N-30 B+C+A (30/12/2026): «DA CHIAMARE», cliente conosciuto, conferma su WhatsApp. Base = ciò che è online (wk299 / wk300) e la prova wk299t.
import json
W='/home/claude/rosso-media/wk/'
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:110]);return s.replace(a,b)
j=lambda s:json.dumps(s,ensure_ascii=False)[1:-1]
F=open('/home/claude/rosso-local/n30f_build.py').read();x=F.index('/* Chi tocca. Prima');y=F.index('/* «Da verificare»');WHO=F[x:y]
SRV="""/* Numero confermato (N-30 B+C+A, 30/12/2026). Parola di Maurizio: se l'ordine non arriva su WhatsApp si chiama il cliente; se non risponde, niente preparazione.
   pv: NULL = ordine di prima, al tavolo o controllo spento · 0 = da chiamare · >0 = confermato quel giorno a quell'ora · -1 = «non è lui» · -2 = nessuna conferma in tempo.
   pvt: entro quando · pvw: come (wa, voce, noto) · pvb/pvv: chi e come lo si sa. Vive qui, sul server del sito: se YouFive non risponde l'Office lavora lo stesso. */
const PV_MIN=15,PV_WAIT=6e5,PV_STOP=['confirmed','proposed','preparing','ready','delivering','done'],pvOn=o=>o.pv===0;
/* Impostazione del locale. Nasce spenta. */
async function pvCfg(env){try{const c=JSON.parse(await env.SITE.get('pv_cfg')||'null');return {on:!!(c&&c.on===true),min:Math.min(60,Math.max(5,Math.round(Number(c&&c.min)||PV_MIN)))};}catch(e){return {on:false,min:PV_MIN};}}
const pvNum=x=>{let d=String(x||'').replace(/\\D/g,'');if(d.startsWith('00'))d=d.slice(2);if(d.startsWith('32')&&d.length>=10)d=d.slice(2);return d.replace(/^0+/,'');};
/* Cliente conosciuto: quel numero ha già un ordine completato qui. Non vale un ordine segnato «non è lui». */
async function pvKnown(env,test,phone){const n=pvNum(phone);if(n.length<8)return false;const q=(await env.DB.prepare("SELECT phone FROM site_orders WHERE test=?1 AND status='done' AND (pv IS NULL OR pv>0) AND replace(replace(replace(replace(phone,' ',''),'.',''),'/',''),'-','') LIKE ?2 LIMIT 20").bind(test,'%'+n.slice(-8)).all()).results||[];return q.some(x=>pvNum(x.phone)===n);}
/* I minuti contano solo a locale aperto: un ordine fatto di notte per domani aspetta l'apertura. Orari sconosciuti = nessuna scadenza, mai una chiusura alla cieca. */
function pvEnd(h,ts,min){if(!h||!h.w)return null;let left=min*6e4;const base=hrIso(pzDay(ts),-1);for(let i=0;i<9;i++){const iso=hrIso(base,i),noon=Date.parse(iso+'T12:00:00Z'),zero=noon-soMinAt(noon)*6e4;for(const [a,b] of hrDay(h,iso)){const s=Math.max(ts,zero+a*6e4),e=zero+b*6e4;if(e<=s)continue;if(e-s>=left)return s+left;left-=e-s;}}return null;}
/* Alla nascita dell'ordine. Un guasto qui non ferma mai l'ordine: resta «da chiamare». */
async function pvBorn(env,o,test){if(o.mode==='table')return o;const c=await pvCfg(env);if(!c.on)return o;const now=Date.now();let k=false,t=null;try{k=await pvKnown(env,test,o.phone);}catch(e){}if(!k)try{t=pvEnd((await fvPause(env,!!test)).h,now,c.min);}catch(e){}
 o.pv=k?now:0;o.pvw=k?'noto':null;o.pvt=k?null:t;await env.DB.prepare('UPDATE site_orders SET pv=?2,pvw=?3,pvt=?4 WHERE id=?1').bind(o.id,o.pv,o.pvw,o.pvt).run();return o;}
const pvPub=o=>o.pv==null?null:{s:o.pv===0?'wait':o.pv>0?'ok':'no',t:o.pvt||null,d:String(o.phone||'').replace(/\\D/g,'').slice(-4)};
/* Chiude senza conferma. Prima si dice a YouFive; se non risponde si riprova ogni minuto e dopo dieci si chiude lo stesso, così nessun ordine resta appeso. */
async function pvShut(env,o,test,code,who,force){const f5=await soTell(env,o,test,'refused');if(f5&&f5.conflict){await soTake(env,o.id,test,o.status,f5);return 'altrove';}if(!f5&&o.five===1&&!force)return 'attesa';let h=[];try{h=JSON.parse(o.hist||'[]');}catch(e){}const now=Date.now();h.push(who?['refused',now,'',who.n,who.v]:['refused',now,'tempo']);
 const w=await env.DB.prepare("UPDATE site_orders SET status='refused',upd=?2,hist=?3,frev=COALESCE(?4,frev),fq=?5,pv=?6,pvb=?7,pvv=?8 WHERE id=?1 AND status='pending' AND pv=0").bind(o.id,now,JSON.stringify(h),f5?f5.rev:null,f5||o.five!==1?null:1,code,who?who.n:null,who?who.v:null).run();return w.meta&&w.meta.changes>0?'ok':'altrove';}
/* Ogni minuto e a ogni lettura dell'Office o del cliente: scaduti si chiudono, senza scadenza la si ricalcola. Accettati dall'app restano: li ha presi il locale. */
async function pvSweep(env,test){try{await soTable(env);const now=Date.now(),q=(await env.DB.prepare("SELECT id,status,hist,five,frev,ts,pvt FROM site_orders WHERE test=?1 AND status='pending' AND pv=0 AND ts>?2 AND (pvt IS NULL OR pvt<=?3) LIMIT 20").bind(test,now-864e6,now).all()).results||[];if(!q.length)return;
  for(const o of q){if(!o.pvt){const t=pvEnd((await fvPause(env,!!test)).h,o.ts,(await pvCfg(env)).min);if(t)await env.DB.prepare('UPDATE site_orders SET pvt=?2 WHERE id=?1 AND pvt IS NULL').bind(o.id,Math.max(t,now+3e5)).run();continue;}await pvShut(env,o,test,-2,null,now>o.pvt+PV_WAIT);}}catch(e){}}
"""
T={'it':{'t':'☎ DA CHIAMARE','h':'Numero non confermato','p':'Guarda WhatsApp: il messaggio deve arrivare dal numero che finisce per {d}. Se non c’è, chiama.','l':'Alle {t} si chiude da sola.','n':'Non si prepara finché il numero non è confermato.','c':'Chiama','wa':'Visto su WhatsApp','v':'Confermato a voce','x':'Non risponde: annulla','y':'Non è lui: annulla','ok':'Numero confermato','by':{'wa':'su WhatsApp','voce':'a voce','noto':'cliente già conosciuto'},'nc':'NON CONFERMATA','ne':'NON È LUI','w':'Prima conferma il numero: WhatsApp o telefonata.','q':'Chi sei?','o':'Altro nome','cl':'Chiudi','f':'firma del giorno','st':'Numero da confermare','sp':'Senza WhatsApp o telefonata la comanda non parte. Chi ha già un ordine completato con quel numero passa subito.','on':'ACCESO','off':'SPENTO','m':'min','a':'per annullare: tocca ancora'},
'fr':{'t':'☎ À APPELER','h':'Numéro non confirmé','p':'Regardez WhatsApp : le message doit venir du numéro finissant par {d}. Sinon, appelez.','l':'À {t}, elle se ferme toute seule.','n':'On ne prépare rien tant que le numéro n’est pas confirmé.','c':'Appeler','wa':'Vu sur WhatsApp','v':'Confirmé par téléphone','x':'Ne répond pas : annuler','y':'Ce n’est pas lui : annuler','ok':'Numéro confirmé','by':{'wa':'sur WhatsApp','voce':'par téléphone','noto':'client déjà connu'},'nc':'NON CONFIRMÉE','ne':'PAS LUI','w':'Confirmez d’abord le numéro : WhatsApp ou appel.','q':'Qui êtes-vous ?','o':'Autre nom','cl':'Fermer','f':'signature du jour','st':'Numéro à confirmer','sp':'Sans WhatsApp ni appel, la commande ne part pas. Un numéro qui a déjà une commande terminée passe directement.','on':'ACTIVÉ','off':'DÉSACTIVÉ','m':'min','a':'touchez encore'}}
def ojs(l):return "const PNC="+json.dumps(T[l],ensure_ascii=False)+""";
/* Numero da confermare: finché l'etichetta è accesa restano solo questi tasti. Il controllo vero è sul server. */
const pvW=o=>o.pv===0&&OPEN.includes(o.status),pvK=(o,k,t,c)=>'<button type="button" class="b" style="background:'+c+';color:#0b0d10" data-pv="'+k+'|'+esc(o.id)+'">'+t+'</button>';
const ordHD=t=>{const d=new Date(t);return String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+' ';};
function pvBox(o){if(!pvW(o)){const w=o.pv>0?PNC.ok+' · '+(PNC.by[o.pvw]||'')+(o.pvb?' · 👤 '+esc(o.pvb)+(o.pvv==='f'?' ('+PNC.f+')':''):'')+(o.pvw==='noto'?'':' · '+ordHm(o.pv)):'';return w?'<div class="pv-ok">✓ '+w+'</div>':'';}
 const P=OS.pw,ro=ROLE==='analyst';if(P&&P.id===o.id&&!ro)return '<div class="pv-b"><b>'+PNC.q+'</b><div class="pv-n">'+(P.names||[]).map(n=>'<button type="button" class="b bk" data-pn="'+esc(n)+'"'+(P.busy?' disabled':'')+'>'+esc(n)+'</button>').join('')+'</div><div class="pv-f"><input id="pvI" maxlength="40" autocomplete="off" placeholder="'+PNC.o+'" value="'+esc(P.v||'')+'"><button type="button" class="b bg" data-pn="">OK</button><button type="button" class="b bk" data-px="1">'+PNC.cl+'</button></div></div>';
 return '<div class="pv-b"><b>☎ '+PNC.h+'</b><p>'+esc(PNC.p.replace('{d}',String(o.phone||'').replace(/\\D/g,'').slice(-4)))+'</p><small>'+PNC.n+(o.pvt&&o.status==='pending'?' '+PNC.l.replace('{t}',(new Date(o.pvt).toDateString()===new Date().toDateString()?'':ordHD(o.pvt))+ordHm(o.pvt)):'')+'</small>'+(ro?'':'<div class="pv-g"><a class="b" style="background:#ff5a62;color:#0b0d10" href="tel:'+esc(String(o.phone).replace(/\\s/g,''))+'">📞 '+PNC.c+'</a>'+pvK(o,'wa','✓ '+PNC.wa,'#2ee59d')+pvK(o,'voce','✓ '+PNC.v,'#2ee59d')+(o.status==='pending'?'<button type="button" class="b bk" data-pv="muto|'+esc(o.id)+'">✕ '+PNC.x+'</button><button type="button" class="b bk" data-pv="no|'+esc(o.id)+'">✕ '+PNC.y+'</button>':'')+'</div>')+'</div>';}
async function pvSend(id,k,who){const o=OS.rows.find(x=>x.id===id);if(OS.pw)OS.pw.busy=1;OS.say=null;const r=await api('siteorder',{id,check:k,...(who?{who}:{})});
 if(r.ok){OS.pw=null;if(o)Object.assign(o,r.row||{});ordAck();ordPaint();return;}
 if(r.reason==='chi'){OS.pw={id,k,names:r.names||[],v:'',busy:0};ordPaint();return;}OS.pw=null;OS.say={id,x:ordWhy(r)};if(r.reason==='altrove')await ordPoll();ordPaint();}
function pvBind(el){el.querySelectorAll('[data-pv]').forEach(b=>b.onclick=()=>{const [k,id]=b.dataset.pv.split('|');if((k==='no'||k==='muto')&&!tw(b))return;b.disabled=true;pvSend(id,k);});const i=el.querySelector('#pvI');if(!i)return;i.oninput=()=>{OS.pw.v=i.value;};
 el.querySelectorAll('[data-pn]').forEach(b=>b.onclick=()=>{const n=b.dataset.pn||i.value.trim();if(n.length<2){i.focus();return;}pvSend(OS.pw.id,OS.pw.k,n);});el.querySelectorAll('[data-px]').forEach(b=>b.onclick=()=>{OS.pw=null;ordPaint();});}
/* Impostazione: acceso o spento e quanti minuti. La cambia solo il titolare. */
function pvSet(){const c=OS.pvc;if(!c)return '';const a=ROLE==='admin';return '<div class="os-cap pv-s"><span>☎ '+PNC.st+'</span>'+(a?'<button type="button" class="pv-t'+(c.on?' on':'')+'" data-po="'+(c.on?0:1)+'" aria-pressed="'+!!c.on+'">'+(c.on?PNC.on:PNC.off)+'</button>':'<b>'+(c.on?PNC.on:PNC.off)+'</b>')+(c.on?(a?'<button data-pm="-5" aria-label="−5">−</button>':'')+'<b>'+c.min+' '+PNC.m+'</b>'+(a?'<button data-pm="5" aria-label="+5">+</button>':''):'')+'<small class="pv-h">'+PNC.sp+'</small></div>';}
function pvSetB(el){const go=async(b,x)=>{b.disabled=true;const r=await api('sopv',{set:{...OS.pvc,...x}});if(r.ok)OS.pvc=r.pvc;renderServ();};el.querySelectorAll('[data-po]').forEach(b=>b.onclick=()=>go(b,{on:b.dataset.po==='1'}));el.querySelectorAll('[data-pm]').forEach(b=>b.onclick=()=>go(b,{min:Math.min(60,Math.max(5,n0(OS.pvc.min)+Number(b.dataset.pm)))}));}
"""
def office(v,l):
    k="function ONX(o){const d=o.mode==='delivery'";v=one(v,k,ojs(l)+k.replace("{const","{if(pvW(o))return [];const"))
    v=one(v,"function tkLbl(o){return ","function tkLbl(o){if(o.status==='refused'&&o.pv<0)return o.pv===-1?PNC.ne:PNC.nc;return ")
    v=one(v,'<span class="tk-c"><i class="',"'+(pvW(o)?'<span class=\"pv-l\">'+PNC.t+'</span>':'')+'<span class=\"tk-c\"><i class=\"")
    v=one(v,"function tkBody(o){const it=ordItems(o);return '<div class=\"tk-in\">","function tkBody(o){const it=ordItems(o);return '<div class=\"tk-in\">'+pvBox(o)+'")
    v=one(v,"&&['refused','cancelled'].includes(o.status)&&o.email?gfBox(o)","&&['refused','cancelled'].includes(o.status)&&!(o.pv<0)&&o.email?gfBox(o)")
    v=one(v,"past:NT.past})[r&&r.reason]","past:NT.past,numero:PNC.w,chi:PNC.q})[r&&r.reason]")
    k=" el.querySelectorAll('[data-os]').forEach(b=>b.onclick=()=>{const st=b.dataset.st";v=one(v,k," pvBind(el);\n"+k)
    v=one(v,"+ordCap()+'</div>'+ordSum(now)","+ordCap()+pvSet()+'</div>'+ordSum(now)")
    k=" el.querySelectorAll('[data-cap]').forEach(b=>b.onclick=async";v=one(v,k," pvSetB(el);\n"+k)
    v=one(v,"OS.cap=n0(r.cap);OS.load=r.load||[];OS.tm","OS.cap=n0(r.cap);OS.pvc=r.pvc;OS.load=r.load||[];OS.tm")
    return v
CSS=".pv-l{display:block;justify-self:start;width:max-content;margin-top:7px;padding:5px 11px;border-radius:9px;color:#fff;background:#d81f2f;font-size:.86rem;font-weight:800;box-shadow:0 0 16px rgba(227,38,47,.45)}.pv-b{margin:0 0 12px;padding:12px;border-radius:14px;border:1px solid #ff5a62;background:#1a2130}.pv-b>b{display:block;font-size:1.05rem}.pv-b p{margin:5px 0 3px;font-size:.96rem;line-height:1.38}.pv-b small{display:block;color:#c3cad4!important;font-size:.86rem;line-height:1.35}.pv-g,.pv-n{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}.pv-g .b,.pv-n .b{min-height:50px;display:flex;align-items:center;justify-content:center;text-align:center;font-weight:800;line-height:1.2;padding:8px 6px;border-radius:14px;text-decoration:none;white-space:normal}.pv-g a.b{grid-column:1/-1}.pv-f{display:flex;gap:8px;margin-top:9px}.pv-f input{flex:1 1 0;min-width:0;min-height:48px;font-size:16px}.pv-f .b{min-height:48px;flex:0 0 auto}.pv-ok{margin:0 0 10px;padding:8px 11px;border-radius:11px;border:1px solid #2ee59d;color:#2ee59d;font-weight:700;font-size:.9rem}.pv-s .pv-t{width:auto!important;padding:0 12px;font-weight:800;font-size:.86rem}.pv-s .pv-t.on{background:#2ee59d;color:#0b0d10}.pv-h{flex:1 1 100%;display:block;line-height:1.35}"
def srv(src):
    s=open(W+src).read()
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+'"'+j(office(v,l))+'"'+s[i+n:]
    s=one(s,"'cu','rf','so_rk']","'cu','rf','pv','pvt','pvw','pvb','pvv','so_rk']");s=one(s,"'cu TEXT','rf TEXT'])","'cu TEXT','rf TEXT','pv INTEGER','pvt INTEGER','pvw TEXT','pvb TEXT','pvv TEXT'])")
    s=one(s,"const RING_CRON='* * * * *';",SRV+WHO+"const RING_CRON='* * * * *';")
    s=one(s,"async function soRing(env,test){","async function soRing(env,test){await pvSweep(env,test);")
    s=one(s," if(ctx&&ctx.waitUntil&&o.id===id)ctx.waitUntil(soFive(env,o,test,3)"," if(o.id===id)try{await pvBorn(env,o,tt);}catch(e){}\n if(ctx&&ctx.waitUntil&&o.id===id)ctx.waitUntil(soFive(env,o,test,3)")
    # risposta al cliente: messaggio già scritto e stato della conferma
    s=one(s,"const L=['🔴 ROSSO PIZZERIA GOURMET'+(test?' (TEST)':''),'',W.h","const pv=pvPub(o),L=['🔴 ROSSO PIZZERIA GOURMET'+(test?' (TEST)':''),'',...(pv&&pv.s==='wait'?[({it:'✅ Confermo il mio ordine #{c}. Il mio numero finisce per {d}.',en:'✅ I confirm my order #{c}. My number ends in {d}.',nl:'✅ Ik bevestig mijn bestelling #{c}. Mijn nummer eindigt op {d}.'}[o.lang]||'✅ Je confirme ma commande #{c}. Mon numéro finit par {d}.').replace('{c}',o.code).replace('{d}',pv.d),'']:[]),W.h")
    s=one(s,"return {ok:true,id:o.id,k:o.k,num:o.num,code:o.code,total:o.total,","return {ok:true,id:o.id,k:o.k,num:o.num,code:o.code,nv:pv,total:o.total,")
    s=one(s,"const r=await env.DB.prepare('SELECT status,num,slot,mode,code,ptime,total,hist,CASE","await pvSweep(env,u.hostname.endsWith('workers.dev')?1:0);const r=await env.DB.prepare('SELECT status,num,slot,mode,code,ptime,total,hist,pv,pvt,phone,CASE")
    s=one(s,"delete r.hist;let rv=null;","delete r.hist;const nv=pvPub(r);delete r.pv;delete r.pvt;delete r.phone;let rv=null;");k='...r,ptime:ptDay(r),h:hs,rv});' if '...r,ptime:ptDay(r),h:hs,rv});' in s else '...r,h:hs,rv});'
    s=one(s,"return SOJ({ok:true,"+k,"return SOJ({ok:true,"+k.replace("rv});","rv,nv});"))
    # Office
    s=one(s,"async function soOffice(env,u,b){","async function soOffice(env,u,b,req){");s=one(s,"return soOffice(env,u,b);}","return soOffice(env,u,b,req);}")
    s=one(s,"'/api/banco/socap','/api/banco/sodp'","'/api/banco/socap','/api/banco/sopv','/api/banco/sodp'")
    s=one(s,"return PZJ({ok:false,reason:'sola_lettura'},403);return soOffice","return PZJ({ok:false,reason:'sola_lettura'},403);if(u.pathname==='/api/banco/sopv'&&role!=='admin')return PZJ({ok:false,reason:'titolare'},403);return soOffice")
    k=" if(p==='/api/banco/siteorder'){const id=String(b.id||'').slice(0,40);"
    s=one(s,k,""" if(p==='/api/banco/sopv'){const c=b.set;if(c!=null){if(typeof c.on!=='boolean'||!Number.isInteger(c.min)||c.min<5||c.min>60)return SOJ({ok:false,reason:'bad'});await env.SITE.put('pv_cfg',JSON.stringify({on:c.on,min:c.min}));}return SOJ({ok:true,pvc:await pvCfg(env)});}
"""+k+"""if(b.check!==undefined){if(!['wa','voce','muto','no'].includes(b.check))return SOJ({ok:false,reason:'bad'});const get=()=>env.DB.prepare('SELECT id,status,hist,five,frev,ts,pv,pvt,pvw,pvb,pvv,upd FROM site_orders WHERE id=?1 AND test=?2').bind(id,test).first(),sho=o=>({status:o.status,hist:o.hist,pv:o.pv,pvt:o.pvt,pvw:o.pvw,pvb:o.pvb,pvv:o.pvv,upd:o.upd});let o=await get();if(!o)return SOJ({ok:false,reason:'nf'});const yes=b.check==='wa'||b.check==='voce';
   if(!pvOn(o))return (yes?o.pv>0:o.pv<0)?SOJ({ok:true,row:sho(o)}):SOJ({ok:false,reason:'altrove'});const who=await whoIs(env,req,test,b);if(!who)return SOJ({ok:false,reason:'chi',names:await whoList(env,test)});
   if(yes)await env.DB.prepare("UPDATE site_orders SET pv=?2,pvw=?3,pvb=?4,pvv=?5,upd=?2 WHERE id=?1 AND pv=0 AND status NOT IN ('refused','cancelled')").bind(id,Date.now(),b.check,who.n,who.v).run();
   else if(o.status!=='pending'||await pvShut(env,o,test,b.check==='no'?-1:-2,who,true)!=='ok')return SOJ({ok:false,reason:'altrove'});
   o=await get();RV_C[test]=null;return (yes?o.pv>0:o.pv<0)?SOJ({ok:true,row:sho(o)}):SOJ({ok:false,reason:'altrove'});}
  """)
    a="const r0=await env.DB.prepare('SELECT id,hist,status,five,frev,slot,day,ptime FROM site_orders WHERE id=?1 AND test=?2').bind(id,test).first();if(!r0)return SOJ({ok:false,reason:'nf'});"
    s=one(s,a,a.replace("day,ptime FROM","day,ptime,pv FROM")+"/* Senza conferma del numero non si accetta e non si prepara. */if(pvOn(r0)&&PV_STOP.includes(b.status))return SOJ({ok:false,reason:'numero'});")
    s=one(s,"const day=pzDay();const rows=(await env.DB.prepare(\"SELECT id,ts,day,num,status","await pvSweep(env,test);const day=pzDay();const rows=(await env.DB.prepare(\"SELECT id,ts,day,num,status")
    s=one(s,"prize,email,pass,hist,src FROM site_orders WHERE test=?1 AND (status IN","prize,email,pass,hist,src,pv,pvt,pvw,pvb,pvv FROM site_orders WHERE test=?1 AND (status IN")
    s=one(s,"rv:rvPub(st.rv),cap:st.cap,","rv:rvPub(st.rv),pvc:await pvCfg(env),cap:st.cap,")
    c=".of-nt{display:block;flex:1 1 100%;";return one(s,c,CSS+c)
C={'fr':{'t':'Confirmez votre numéro','p':'Envoyez le message WhatsApp déjà écrit, depuis le numéro finissant par {d}. Sinon, nous vous appelons.','l':'Sans confirmation avant {t}, la commande est annulée.','b':'Confirmer sur WhatsApp','ok':'Numéro confirmé','nt':'Commande non confirmée','np':'Nous n’avons pas pu confirmer votre numéro : rien n’a été préparé et vous ne payez rien. Vous voulez toujours vos pizzas ? Appelez-nous.','c':'Appeler le restaurant'},
'it':{'t':'Conferma il tuo numero','p':'Invia il messaggio WhatsApp già scritto, dal numero che finisce per {d}. Altrimenti ti chiamiamo noi.','l':'Senza conferma entro le {t} l’ordine si annulla.','b':'Conferma su WhatsApp','ok':'Numero confermato','nt':'Ordine non confermato','np':'Non siamo riusciti a confermare il tuo numero: non abbiamo preparato niente e non paghi niente. Vuoi ancora le tue pizze? Chiamaci.','c':'Chiama il locale'},
'en':{'t':'Confirm your number','p':'Send the WhatsApp message we wrote for you, from the number ending in {d}. Otherwise we’ll call you.','l':'Without confirmation by {t} the order is cancelled.','b':'Confirm on WhatsApp','ok':'Number confirmed','nt':'Order not confirmed','np':'We couldn’t confirm your number: nothing was prepared and you pay nothing. Still want your pizzas? Call us.','c':'Call the restaurant'},
'nl':{'t':'Bevestig uw nummer','p':'Verstuur het WhatsApp-bericht dat klaarstaat, vanaf het nummer dat eindigt op {d}. Anders bellen wij u.','l':'Zonder bevestiging vóór {t} wordt de bestelling geannuleerd.','b':'Bevestig via WhatsApp','ok':'Nummer bevestigd','nt':'Bestelling niet bevestigd','np':'We konden uw nummer niet bevestigen: er is niets bereid en u betaalt niets. Wilt u uw pizza’s nog? Bel ons.','c':'Bel het restaurant'}}
def client():
    c=open(W+'wk300.js').read()
    c=one(c,"function doneDraw(){","var NUMT="+json.dumps(C,ensure_ascii=False)+""";
/* Numero da confermare (N-30, 30/12/2026): una banda nella pagina, mai un passo in più prima dell'ordine. Lo stato lo dice il server. */
function nvT(){return NUMT[L()]||NUMT.fr;}
function nvS(s){var v=LAST&&LAST.nv;return !v?'':v.s==='no'?'no':v.s==='wait'&&(s==='pending'||s==='confirmed')?'wait':v.s==='ok'&&s==='pending'?'ok':'';}
/* Ora di scadenza; se non è oggi si scrive anche il giorno. */
function nvH(x){var z={timeZone:'Europe/Brussels'},d=new Date(x),k=function(y){return y.toLocaleDateString('fr-BE',z);};return (k(d)===k(new Date())?'':d.toLocaleDateString(L()==='fr'?'fr-BE':L()==='nl'?'nl-BE':L()==='en'?'en-GB':'it-IT',{timeZone:'Europe/Brussels',day:'numeric',month:'long'})+' ')+d.toLocaleTimeString('fr-BE',{timeZone:'Europe/Brussels',hour:'2-digit',minute:'2-digit'});}
function nvBox(s){var k=nvS(s),t=nvT(),v=LAST.nv;if(k==='ok')return '<p class="v3nvk">✓ '+esc(t.ok)+'</p>';if(k!=='wait')return '';return '<div class="v3nvb"><b>📲 '+esc(t.t)+'</b><p>'+esc(t.p.replace('{d}',v.d||''))+(v.t&&s==='pending'?' <em>'+esc(t.l.replace('{t}',nvH(v.t)))+'</em>':'')+'</p></div>';}
function doneDraw(){""")
    c=one(c,"else if(s==='refused'||s==='cancelled')h='<div class=\"ck ko\">✕</div><h2>'+esc(d.koT)+'</h2><p>'+esc(d.ko)+'</p>';","else if((s==='refused'||s==='cancelled')&&nvS(s)==='no')h='<div class=\"ck ko\">✕</div><h2>'+esc(nvT().nt)+'</h2><p>'+esc(nvT().np)+'</p><a class=\"v3b red v3nvc\" href=\"tel:'+TEL+'\" data-c=\"tel_nonconf\">📞 '+esc(nvT().c)+'</a>';\n"+" else if(s==='refused'||s==='cancelled')h='<div class=\"ck ko\">✕</div><h2>'+esc(d.koT)+'</h2><p>'+esc(d.ko)+'</p>';")
    c=one(c,"<h2>'+esc(d.pendT.replace('{c}',LAST.code))+'</h2><p>'+esc(d.pend)+'</p>';","<h2>'+esc(d.pendT.replace('{c}',LAST.code))+'</h2>'+(nvS(s)==='wait'?'':'<p>'+esc(d.pend)+'</p>');\n h+=nvBox(s);")
    c=one(c,"data-c=\"wa_order\">'+esc(d.wa)+'</a>'","data-c=\"wa_order\">'+esc(nvS(s)==='wait'?nvT().b:d.wa)+'</a>'")
    c=one(c,"code:j.code,wa:j.wa,st:'pending',","code:j.code,nv:j.nv||null,wa:j.wa,st:'pending',")
    c=one(c,"var rvC=rv0!==JSON.stringify(o.rv),","var nv0=JSON.stringify(o.nv||null);o.nv=j.nv||null;var rvC=rv0!==JSON.stringify(o.rv)||nv0!==JSON.stringify(o.nv),")
    c=one(c,"grOneH():LAST.pts?'<p class=\"v3rwd\">","grOneH():LAST.pts&&s!=='refused'&&s!=='cancelled'?'<p class=\"v3rwd\">")
    c=one(c,'sgShow();if(sgEnd(now))clearInterval(STT);','sgShow();if(sgEnd(now)){clearInterval(STT);setTimeout(renderTabs,0);}')
    c=one(c,"+(grBand(s)||apHtml(LAST,s))+","+(nvS(s)==='wait'?'':grBand(s)||apHtml(LAST,s))+")
    k="'.v3b.wa";c=one(c,k,"'.v3nvb{margin:12px 0 0;padding:12px 13px;border-radius:14px;border:1px solid #25d366;background:rgba(37,211,102,.1);text-align:left}.v3nvb b{display:block;color:#fff;font:800 1.05rem/1.25 Inter,system-ui,sans-serif}.v3ok .v3nvb p{margin:5px 0 0;font-size:.95rem;line-height:1.4;color:#dfe5ee}.v3nvb em{font-style:normal;color:#fff;font-weight:700}.v3ok .v3nvk{color:#2ee59d;font-weight:800;margin:8px 0 0}.v3ok a.v3nvc{margin:12px 0 0;display:flex;align-items:center;justify-content:center;width:100%;max-width:none;box-sizing:border-box;padding:12px 14px;font-size:1rem;line-height:1.2}'+\n"+k) if c.count(k)==1 else c
    assert 'v3nvb{' in c;return c
if __name__=='__main__':
    for a,b in (('wk299.js','wk306.js'),('wk299t.js','wk306t.js')):open(W+b,'w').write(srv(a))
    open(W+'wk307.js','w').write(client())
