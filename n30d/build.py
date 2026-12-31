#!/usr/bin/env python3
"""N-30 D «Blocca cliente» (specifica docs/SPEC_ORDINE_VERO.md di five, punto D). Si applica sopra un file già composto: prova o vero.
Uso: python3 n30d/build.py server <src> <dst> · python3 n30d/build.py pagina <src> <dst>

La casa del dato è YouFive (porta site-block, PR 804). Il sito chiede solo «sì o no» prima di creare un ordine di consegna o ritiro; se YouFive non risponde l'ordine parte.
Nasce spento: senza la voce «bl_on» il sito chiede al massimo ogni due minuti, con un ordine in arrivo (1,5 secondi al più), se il titolare l'ha acceso dall'app o dal PC. Mai il motivo al cliente. Niente sul sito vero senza l'«invia» di Maurizio."""
import json,re,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:140]);return s.replace(a,b)
_nb=lambda x:{k:_nb(v) for k,v in x.items()} if isinstance(x,dict) else re.sub(r' ([?!:;»])','\u00a0\\1',x).replace('« ','«\u00a0')
T={'it':{'b':'🚫 BLOCCA CLIENTE','q':'Cosa blocco?','k':{'address':'Indirizzo','email':'Email','device':'Il suo telefono','phone':'Numero'},'np':'Il numero può essere di un’altra persona: bloccalo solo se sei sicuro.','na':'Blocca tutti a quel civico: chi abita lì non ordina più online.','w':'Perché?','r':{'fake':'Ordine finto','not_delivered':'Non ritirato','other':'Altro'},'go':'BLOCCA','x':'Chiudi','ok':'🚫 Bloccato. Al prossimo ordine online legge «Chiama il locale».','al':'già bloccato','no':'Su questa comanda non c’è niente da bloccare.','p1':'Scegli almeno una cosa e il motivo.',
't':'Blocca cliente','s':'Chi blocchi non può più ordinare dal sito. Può sempre chiamare.','on':'ACCESO','off':'SPENTO','li':'Bloccati','z':'Nessuno.','u':'Sblocca','re':'+12 mesi','un':'fino al {d}','in':'🔒 Entra con la tua email: Prenotazioni › 👤.',
'e':{'bl_perm':'Il tuo account non può farlo.','bl_off':'«Blocca cliente» è spento: lo accende il titolare in Clienti › Bloccati.','bl_wait':'YouFive non è ancora pronto per i blocchi.','bl_addr':'L’indirizzo non ha la via o il numero civico: non si può bloccare senza rischiare il vicino.','bl_none':'Su questa comanda non c’è niente da bloccare.','bl_in':'Entra con la tua email: Prenotazioni › 👤.','bl_nf':'YouFive non conosce questa comanda.','bl_net':'YouFive non risponde. Non è cambiato niente: riprova.'}},
'fr':_nb({'b':'🚫 BLOQUER LE CLIENT','q':'Que bloquer ?','k':{'address':'Adresse','email':'E-mail','device':'Son téléphone','phone':'Numéro'},'np':'Le numéro peut être celui d’une autre personne : bloquez-le seulement si vous êtes sûr.','na':'Bloque tout ce numéro de rue : ceux qui y habitent ne commandent plus en ligne.','w':'Pourquoi ?','r':{'fake':'Fausse commande','not_delivered':'Non retirée','other':'Autre'},'go':'BLOQUER','x':'Fermer','ok':'🚫 Bloqué. À la prochaine commande en ligne il lit « Appelez le restaurant ».','al':'déjà bloqué','no':'Rien à bloquer sur cette commande.','p1':'Choisissez au moins un élément et le motif.',
't':'Bloquer un client','s':'Un client bloqué ne peut plus commander sur le site. Il peut toujours appeler.','on':'ACTIVÉ','off':'DÉSACTIVÉ','li':'Bloqués','z':'Personne.','u':'Débloquer','re':'+12 mois','un':'jusqu’au {d}','in':'🔒 Entrez avec votre e-mail : Réservations › 👤.',
'e':{'bl_perm':'Votre compte ne peut pas le faire.','bl_off':'« Bloquer un client » est désactivé : le titulaire l’active dans Clients › Bloqués.','bl_wait':'YouFive n’est pas encore prêt pour les blocages.','bl_addr':'L’adresse n’a pas de rue ou de numéro : impossible de la bloquer sans risquer le voisin.','bl_none':'Rien à bloquer sur cette commande.','bl_in':'Entrez avec votre e-mail : Réservations › 👤.','bl_nf':'YouFive ne connaît pas cette commande.','bl_net':'YouFive ne répond pas. Rien n’a changé : réessayez.'}})}
SRV=r"""
/* ===== N-30 D «Blocca cliente» (31/12/2026). La casa del dato è YouFive: qui non si salva chi è bloccato, solo se la funzione è accesa. Mai i dati del cliente nei registri. ===== */
const BL_L='bl_on',blOn=async env=>(await env.SITE.get(BL_L,{cacheTtl:60}).catch(()=>null))==='1',blKeep=async(env,on)=>{if(on!==((await env.SITE.get(BL_L).catch(()=>null))==='1'))await env.SITE.put(BL_L,on?'1':'0');};
const BL_E={BLOCK_FORBIDDEN:'bl_perm',BLOCK_OFF:'bl_off',BLOCK_NOT_READY:'bl_wait',ADDRESS_INCOMPLETE:'bl_addr',NOTHING_TO_BLOCK:'bl_none',SESSION_EXPIRED:'bl_in',ORDER_NOT_FOUND:'bl_nf'},BL_K=['address','email','device','phone'],BL_D=/^[A-Za-z0-9_-]{16,80}$/;
/* Prima di creare l'ordine. Un guasto non chiude il negozio: senza risposta entro 2,5 secondi l'ordine parte. */
/* Accesa o spenta la decide il titolare, anche dall'app o dal PC: a funzione spenta il sito lo richiede al massimo ogni due minuti, con il primo ordine che arriva. */
async function blStop(env,tt,x){const known=await blOn(env);if(!known&&!await frnTake(env,'bl',12e4))return false;const r=await taFive(env,'/site-block',{action:'check',test:!!tt,phone:x.phone,...(x.addr?{address:x.addr}:{}),...(x.email?{email:x.email}:{}),...(typeof x.dv==='string'&&BL_D.test(x.dv)?{device:x.dv}:{})},known?2500:1500);if(r.s!==200)return false;if(typeof r.j.on==='boolean'&&r.j.on!==known)await blKeep(env,r.j.on);return r.j.blocked===true;}
async function blOffice(env,req,test,b){const me=await ckAs(env,req),op=String(b.op||'');if(!me)return SOJ(op==='can'?{ok:true,in:false,can:false}:{ok:false,reason:'bl_in'});
 const ask=async(x,ms)=>{const r=await taFive(env,'/site-block',{...x,as:me.ft},ms||8000);if(r.j&&r.j.error==='SESSION_EXPIRED')await chDrop(env,req);return r;},no=r=>SOJ({ok:false,reason:BL_E[r.j&&r.j.error]||'bl_net'});
 if(op==='can'){const r=await ask({action:'can'},5000);if(r.j&&r.j.error==='SESSION_EXPIRED')return SOJ({ok:true,in:false,can:false});if(r.s!==200)return SOJ({ok:true,in:true,can:false,off:true});if(r.j.ready)await blKeep(env,r.j.enabled===true);return SOJ({ok:true,in:true,can:r.j.can===true,owner:r.j.owner===true,on:r.j.enabled===true,ready:r.j.ready===true});}
 if(op==='set'){if(typeof b.on!=='boolean')return SOJ({ok:false,reason:'bad'});const r=await ask({action:'set',enabled:b.on});if(r.s!==200)return no(r);await blKeep(env,b.on);return SOJ({ok:true,on:b.on});}
 if(op==='list'){const r=await ask({action:'list',test:!!test});return r.s===200&&Array.isArray(r.j.rows)?SOJ({ok:true,rows:r.j.rows.slice(0,200).filter(x=>BL_K.includes(x.kind)).map(x=>({id:String(x.id),kind:x.kind,hint:pzClean(x.hint,4),reason:x.reason,code:pzClean(x.code,12),by:pzClean(x.by,40),at:Date.parse(x.at)||0,until:Date.parse(x.until)||0}))}):no(r);}
 if(op==='unblock'||op==='renew'){if(!/^[0-9a-f-]{36}$/.test(String(b.id||'')))return SOJ({ok:false,reason:'bad'});const r=await ask({action:op,id:b.id});return r.s===200?SOJ({ok:true}):no(r);}
 if(op!=='options'&&op!=='block')return SOJ({ok:false,reason:'bad'});
 const o=await env.DB.prepare("SELECT id,email FROM site_orders WHERE id=?1 AND test=?2 AND mode IN ('delivery','pickup')").bind(String(b.id||'').slice(0,40),test).first();if(!o)return SOJ({ok:false,reason:'nf'});const x={orderId:o.id,test:!!test,...(o.email?{email:o.email}:{})};
 if(op==='options'){const r=await ask({action:'options',...x});return r.s===200&&Array.isArray(r.j.kinds)?SOJ({ok:true,kinds:r.j.kinds.filter(k=>BL_K.includes(k.kind)).map(k=>({kind:k.kind,hint:pzClean(k.hint,4),blocked:k.blocked===true}))}):no(r);}
 const kinds=Array.isArray(b.kinds)?[...new Set(b.kinds)].filter(k=>BL_K.includes(k)):[];if(!kinds.length||!['fake','not_delivered','other'].includes(b.reason))return SOJ({ok:false,reason:'bad'});
 const r=await ask({action:'block',...x,kinds,reason:b.reason});return r.s===200?SOJ({ok:true,n:Number(r.j.blocked)||0}):no(r);}
"""
# YouFive finto della prova: stesse regole della porta vera, confronto semplice (minuscole e spazi), niente esce.
SIM=r""" if(p==='site-block'){const A='sim_bl',L=JSON.parse(await kvG(A)||'{"on":false,"rows":[]}'),N=x=>String(x||'').toLowerCase().replace(/[^a-z0-9@]+/g,' ').trim(),V=o=>({address:N(o.addr||o.address),email:N(o.email),phone:String(o.phone||'').replace(/\D/g,'').slice(-9),device:o.device||''}),hit=f=>L.rows.filter(r=>r.until>Date.now()&&f[r.kind]&&r.v===f[r.kind]).map(r=>r.kind);
  if(b.action==='check')return J({blocked:L.on&&hit(V(b)).length>0,on:L.on});const e=await kvG('sim_s_'+b.as),st=SIM_ST[e],own=e===SIM_OWN;if(!st)return J({error:'SESSION_EXPIRED'},409);if(b.action==='can')return J({name:st[0],can:own,owner:own,enabled:L.on,ready:true});if(!own)return J({error:'BLOCK_FORBIDDEN'},409);
  if(b.action==='set'){L.on=b.enabled;await kvS(A,JSON.stringify(L));return J({ok:true});}if(b.action==='list')return J({rows:L.rows.filter(r=>r.until>Date.now()).map(r=>({id:r.id,kind:r.kind,hint:r.hint,reason:r.reason,code:r.code,by:'Maurizio',at:new Date(r.at).toISOString(),until:new Date(r.until).toISOString()}))});
  if(b.action==='unblock'||b.action==='renew'){const r=L.rows.find(x=>x.id===b.id);if(r)r.until=b.action==='renew'?Date.now()+365*864e5:0;L.rows=L.rows.filter(x=>x.until>0);await kvS(A,JSON.stringify(L));return J({ok:true});}
  if(!L.on)return J({error:'BLOCK_OFF'},409);const o=await PR_DB.prepare('SELECT code,phone,addr,email FROM site_orders WHERE id=?1').bind(b.orderId).first();if(!o)return J({error:'ORDER_NOT_FOUND'},404);const f=V({...o,device:b.device}),H={address:f.address.replace(/[^a-z]/g,'').slice(0,1).toUpperCase()+'…',email:f.email.slice(0,1).toUpperCase()+'…',phone:'…'+f.phone.slice(-3),device:''},now=hit(f);
  if(b.action==='options')return J({kinds:['address','email','device','phone'].filter(k=>f[k]).map(k=>({kind:k,hint:H[k],blocked:now.includes(k)}))});
  if(b.kinds.includes('address')&&f.address&&!/\d/.test(f.address))return J({error:'ADDRESS_INCOMPLETE'},409);let n=0;for(const k of b.kinds)if(f[k]){n++;L.rows=L.rows.filter(r=>r.kind!==k||r.v!==f[k]);L.rows.unshift({id:crypto.randomUUID(),kind:k,v:f[k],hint:H[k],reason:b.reason,code:o.code,at:Date.now(),until:Date.now()+365*864e5});}
  if(!n)return J({error:'NOTHING_TO_BLOCK'},409);await kvS(A,JSON.stringify(L));return J({blocked:n});}
"""
OFF=r"""
/* «Blocca cliente»: il tasto c'è solo per chi YouFive autorizza e se il titolare l'ha acceso. Elenco e «Sblocca» solo al titolare. */
OS.bl={t:0};const BLQ={};async function blLoad(f){if(ROLE==='analyst'||!f&&Date.now()-OS.bl.t<3e5)return;OS.bl.t=Date.now();const r=await api0('soblock',{op:'can'});if(r&&r.ok){OS.bl={...OS.bl,t:Date.now(),in:r.in,can:r.can,owner:r.owner,on:r.on,ready:r.ready};if(r.owner&&r.ready){const l=await api0('soblock',{op:'list'});if(l&&l.ok)OS.bl.rows=l.rows;}ordPaint();if(TAB==='serv')renderServ();}}
const blWhy=r=>BLX.e[r&&r.reason]||BLX.e.bl_net;
function blBox(o){const A=OS.bl,Q=OS.bq;if(!A.can||!A.on||o.mode==='table'||ROLE==='analyst')return '';if(!Q||Q.id!==o.id)return '<div class="os-a"><button type="button" class="b bk" data-bl="open|'+esc(o.id)+'">'+BLX.b+'</button></div>';
 if(Q.ok)return '<div class="pd-v an-v" role="status"><b>'+BLX.ok+'</b></div>';if(!Q.kinds)return '<div class="pd-q"><b>'+BLX.q+'</b><small>'+(Q.err?esc(Q.err):'…')+'</small><div class="pd-n"><button type="button" class="b bk" data-bl="close|'+esc(o.id)+'">'+BLX.x+'</button></div></div>';
 return '<div class="pd-q bl-q"><b>'+BLX.q+'</b>'+(Q.err?'<div class="res ko" style="display:block" role="alert">'+esc(Q.err)+'</div>':'')+(Q.kinds.length?'<div class="pd-m bl-m" role="group" aria-label="'+BLX.q+'">'+Q.kinds.map(k=>'<button type="button" data-bl="k:'+k.kind+'|'+esc(o.id)+'" aria-pressed="'+!!Q.on[k.kind]+'">'+BLX.k[k.kind]+(k.hint?' '+esc(k.hint):'')+(k.blocked?'<small>'+BLX.al+'</small>':'')+'</button>').join('')+'</div>'+(Q.on.phone?'<small class="of-nt">'+BLX.np+'</small>':'')+(Q.on.address?'<small class="of-nt">'+BLX.na+'</small>':'')+
  '<b>'+BLX.w+'</b><div class="pd-m bl-m" role="group" aria-label="'+BLX.w+'">'+['fake','not_delivered','other'].map(k=>'<button type="button" data-bl="r:'+k+'|'+esc(o.id)+'" aria-pressed="'+(Q.r===k)+'">'+BLX.r[k]+'</button>').join('')+'</div>':'<small>'+BLX.no+'</small>')+
  '<div class="pd-n">'+(Q.kinds.length?'<button type="button" class="b" style="background:#ff8a8f;color:#0b0d10" data-bl="go|'+esc(o.id)+'"'+(Q.busy?' disabled':'')+'>'+BLX.go+'</button>':'')+'<button type="button" class="b bk" data-bl="close|'+esc(o.id)+'">'+BLX.x+'</button></div></div>';}
async function blDo(k,id,b){let Q=OS.bq;if(k==='open'){Q=OS.bq={id,on:{},r:'',err:'',kinds:null};ordPaint();const r=await api0('soblock',{op:'options',id});if(OS.bq!==Q)return;if(r&&r.ok){Q.kinds=r.kinds;r.kinds.forEach(x=>{if(x.kind!=='phone'&&!x.blocked)Q.on[x.kind]=1;});}else Q.err=blWhy(r);return ordPaint();}
 if(!Q||Q.id!==id||Q.busy)return;if(k==='close'){OS.bq=null;return ordPaint();}if(k[1]===':'){const v=k.slice(2);if(k[0]==='k')Q.on[v]=!Q.on[v];else Q.r=v;Q.err='';return ordPaint();}
 const kinds=Object.keys(Q.on).filter(x=>Q.on[x]);if(!kinds.length||!Q.r){Q.err=BLX.p1;return ordPaint();}if(!tw(b))return;Q.busy=1;b.disabled=true;const r=await api0('soblock',{op:'block',id,kinds,reason:Q.r});Q.busy=0;if(OS.bq!==Q)return;if(r&&r.ok){Q.ok=1;dvib(20);OS.bl.t=0;blLoad(1);setTimeout(()=>{if(OS.bq===Q){OS.bq=null;ordPaint();}},6000);}else Q.err=blWhy(r);ordPaint();}
function blBind(el){el.querySelectorAll('[data-bl]').forEach(b=>b.onclick=()=>{const [k,id]=b.dataset.bl.split('|');blDo(k,id,b);});}
/* Clienti › Bloccati: acceso o spento e chi è bloccato. Solo il titolare entrato con la sua email. */
function blSet(){const A=OS.bl;if(ROLE!=='admin')return '';const D=t=>new Date(t).toLocaleDateString(document.documentElement.lang||'it',{day:'2-digit',month:'2-digit',year:'numeric',timeZone:'Europe/Brussels'});
 return '<div class="card bl-c"><div class="os-cap pv-s"><span>🚫 <b>'+BLX.t+'</b></span>'+(A.in&&A.owner&&A.ready?'<button type="button" class="pv-t'+(A.on?' on':'')+'" data-bls="set" aria-pressed="'+!!A.on+'">'+(A.on?BLX.on:BLX.off)+'</button>':'')+'<small class="pv-h">'+(!A.t||A.in===undefined?'…':!A.in?BLX.in:!A.owner?BLX.e.bl_perm:!A.ready?BLX.e.bl_wait:BLX.s)+'</small></div>'+(A.err?'<div class="res ko" style="display:block" role="alert">'+esc(A.err)+'</div>':'')+
 (A.in&&A.owner&&A.ready&&(A.on||(A.rows||[]).length)?'<b class="bl-t">'+BLX.li+' · '+(A.rows||[]).length+'</b>'+((A.rows||[]).length?'<div class="bl-l">'+A.rows.map(r=>'<div><p><b>'+BLX.k[r.kind]+(r.hint?' '+esc(r.hint):'')+'</b><small>'+esc(BLX.r[r.reason]||'')+' · #'+esc(r.code)+' · '+esc(BLX.un.replace('{d}',D(r.until)))+'</small></p><button type="button" class="b bk" data-bls="renew|'+esc(r.id)+'">'+BLX.re+'</button><button type="button" class="b bk" data-bls="unblock|'+esc(r.id)+'">'+BLX.u+'</button></div>').join('')+'</div>':'<small>'+BLX.z+'</small>'):'')+'</div>';}
function blSetB(el){el.querySelectorAll('[data-bls]').forEach(b=>b.onclick=async()=>{const [k,id]=b.dataset.bls.split('|');if(k==='unblock'&&!tw(b))return;b.disabled=true;const r=await api0('soblock',k==='set'?{op:'set',on:!OS.bl.on}:{op:k,id});OS.bl.err=r&&r.ok?'':blWhy(r);await blLoad(1);renderServ();});}
"""
CSS=".bl-m{flex-wrap:wrap}.bl-m button{flex:1 1 44%;min-width:0;min-height:46px}.bl-m small{display:block;font-size:.72rem;opacity:.75}.bl-q>b{display:block;margin-top:6px}.bl-t{display:block;margin:10px 0 4px}.bl-l{max-height:46vh;overflow:auto}.bl-l>div{display:flex;gap:6px;align-items:center;border-top:1px solid #262c36;padding:8px 0}.bl-l p{flex:1;min-width:0;margin:0}.bl-l small{display:block;opacity:.75;overflow-wrap:anywhere}.bl-l .b{padding:9px 10px;font-size:.82rem;min-height:44px}"
def office(v,l):
    v=one(v,"function ONX(o){","const BLX="+json.dumps(T[l],ensure_ascii=False)+";"+OFF+"function ONX(o){")
    v=one(v,"+anBox(o)+'</div>';}","+anBox(o)+blBox(o)+'</div>';}")
    v=one(v," pdBind(el);pdSetB(el);"," pdBind(el);pdSetB(el);blBind(el);blSetB(el);")
    # una pagina sua in Clienti, solo per il titolare
    v=one(v,{'it':'{l:"Recensioni",t:"todo",f:"rev"}','fr':'{l:"Avis",t:"todo",f:"rev"}'}[l],{'it':'{l:"Recensioni",t:"todo",f:"rev"},{l:"Bloccati",t:"serv",f:"bl"}','fr':'{l:"Avis",t:"todo",f:"rev"},{l:"Bloqués",t:"serv",f:"bl"}'}[l])
    v=one(v,"oggi:e=>!e.querySelector('#ordPz')&&!e.classList.contains('sf'),","bl:e=>e.classList.contains('bl-c'),oggi:e=>!e.querySelector('#ordPz')&&!e.classList.contains('sf')&&!e.classList.contains('bl-c'),")
    v=one(v,"&&!(ROLE==='staff'&&(x.t==='dash'||x.f==='sf')))","&&!(ROLE==='staff'&&(x.t==='dash'||x.f==='sf'))&&!(x.f==='bl'&&ROLE!=='admin'))")
    v=one(v,"async function ordPoll(){anLoad();","async function ordPoll(){anLoad();blLoad();")
    return one(v,"+pvSet()+pdSet()+'</div>'+ordSum(now)+","+pvSet()+pdSet()+'</div>'+blSet()+ordSum(now)+")
def srv(s):
    test='const PR_TAG=' in s;assert 'soblock' not in s,'già dentro'
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    i=s.index('const OFFICE_CSS="')+len('const OFFICE_CSS=');v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(v+CSS,ensure_ascii=False)+s[i+n:]
    s=one(s,"async function soCreate(req,env,u,ctx){",SRV+"async function soCreate(req,env,u,ctx){")
    # dopo menu, minimo, orari e doppioni; prima di premio, regalo e punti: un rifiuto non impegna niente
    k=" const day=(st.days.find(x=>x.d&&slot.startsWith(x.d+' '))||{iso:pzDay()}).iso;const PZ0="
    s=one(s,k," if(await blStop(env,tt,{phone,addr:mode==='delivery'?addr:'',email,dv:b.dv}))return SOJ({ok:false,reason:'blocked'});\n"+k)
    s=one(s,"'/api/banco/soannul','/api/banco/sock',","'/api/banco/soannul','/api/banco/soblock','/api/banco/sock',")
    s=one(s," if(p==='/api/banco/soannul')return anOffice(env,req,test,b);"," if(p==='/api/banco/soannul')return anOffice(env,req,test,b);\n if(p==='/api/banco/soblock')return blOffice(env,req,test,b);")
    s=one(s,"return SOJ({ok:true,alg:lgAlg(),prize:pz,","return SOJ({ok:true,...(await blOn(env)?{bl:1}:{}),alg:lgAlg(),prize:pz,") if 'alg:lgAlg(),prize:pz,' in s else one(s,"return SOJ({ok:true,prize:pz,","return SOJ({ok:true,...(await blOn(env)?{bl:1}:{}),prize:pz,")
    if test:
        s=one(s,"site-order-sync|site-annul|","site-order-sync|site-annul|site-block|");s=one(s," if(p==='site-annul'){const e=await kvG(",SIM+" if(p==='site-annul'){const e=await kvG(")
    return s
PG={'fr':'Nous ne pouvons pas accepter cette commande en ligne. Appelez le restaurant : 067 84 40 07.','it':'Non possiamo accettare quest’ordine online. Chiama il locale: 067 84 40 07.','en':'We can’t accept this order online. Please call the restaurant: 067 84 40 07.','nl':'We kunnen deze bestelling niet online aannemen. Bel de zaak: 067 84 40 07.'}
def pagina(s):
    assert 'blocked:' not in s
    for l,a in (('fr',"er:{price:'La carte vient"),('it',"er:{price:'Il menu è appena"),('en',"er:{price:'The menu has just"),('nl',"er:{price:'De kaart is net")):s=one(s,a,"er:{blocked:"+json.dumps(_nb(PG[l]) if l=='fr' else PG[l],ensure_ascii=False)+","+a[4:])
    s=one(s,"if(!o||o.fd||!faOn()||TM)return;","if(!o||o.fd||!faOn()&&!(SO&&SO.bl)||TM)return;")
    s=one(s,"var body={ref:amRef(),","var body={dv:SO&&SO.bl?faTel()||undefined:undefined,ref:amRef(),")
    return one(s,"solo a funzione accesa: serve a non premiare chi si invita da solo.","solo a funzione accesa: serve a non premiare chi si invita da solo e a riconoscere chi il locale ha bloccato.")
if __name__=='__main__':
    k,a,b=sys.argv[1:4];x=open(a,newline='',encoding='utf8').read();open(b,'w',newline='',encoding='utf8').write({'server':srv,'pagina':pagina}[k](x))
