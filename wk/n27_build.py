import json,sys
W='/home/claude/rosso-media/wk/'
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:90]);return s.replace(a,b)
c=open(W+'wk307.js').read()
# ---- cliente
T={'fr':{'w':'points','t':'Parrainez un ami : points doubles pour vous deux','p':'Parrainez un ami : points en plus','s':'Valable sur sa première commande.','c':'Copier le lien','k':'✓ Copié','l':'Points valables {d} jours. {n} amis par mois maximum.','r':'Première commande : points doubles grâce à votre ami','q':'Première commande : points en plus grâce à votre ami','m':'Amis récompensés ce mois-ci : {a} sur {n}'},
'it':{'w':'punti','t':'Porta un amico: punti doppi per tutti e due','p':'Porta un amico: punti in più','s':'Vale sul suo primo ordine.','c':'Copia il link','k':'✓ Copiato','l':'Punti validi {d} giorni. Massimo {n} amici al mese.','r':'Primo ordine: punti doppi grazie al tuo amico','q':'Primo ordine: punti in più grazie al tuo amico','m':'Amici premiati questo mese: {a} su {n}'},
'en':{'w':'points','t':'Refer a friend: double points for both of you','p':'Refer a friend: extra points','s':'Valid on their first order.','c':'Copy the link','k':'✓ Copied','l':'Points valid for {d} days. Up to {n} friends a month.','r':'First order: double points thanks to your friend','q':'First order: extra points thanks to your friend','m':'Friends rewarded this month: {a} of {n}'},
'nl':{'w':'punten','t':'Breng een vriend mee: dubbele punten voor jullie allebei','p':'Breng een vriend mee: extra punten','s':'Geldig op zijn eerste bestelling.','c':'Kopieer de link','k':'✓ Gekopieerd','l':'Punten {d} dagen geldig. Maximaal {n} vrienden per maand.','r':'Eerste bestelling: dubbele punten dankzij je vriend','q':'Eerste bestelling: extra punten dankzij je vriend','m':'Vrienden beloond deze maand: {a} van {n}'}}
for k,(v,h) in {'fr': ('Offerts par le restaurant une fois la commande terminée, tant qu’il a des points disponibles.', '{n} en attente'), 'it': ('Li dà il locale a ordine completato, finché ha punti disponibili.', '{n} in attesa'), 'en': ('Given by the restaurant once the order is completed, while it has points available.', '{n} pending'), 'nl': ('De zaak geeft ze zodra de bestelling klaar is, zolang ze punten heeft.', '{n} in afwachting')}.items():T[k]['v']=v;T[k]['h']=h
js="""/* ===== «Porta un amico» (N-27, 29/12/2026). Il premio lo decide e lo paga YouFive dopo l'ordine; qui si mostra solo se il locale l'ha acceso. Mai una finestra, mai un passo in più nell'ordine. ===== */
var FAT=__T__;
function faT(){return FAT[L()]||FAT.fr;}
/* Cosa promettere: arriva con lo stato del locale. Spento o al tavolo: niente. */
function faOn(){return !TAV&&SO&&SO.fr&&SO.fr.n>0?SO.fr:null;}
function faAsk(b,cb){fetch('/api/me/friend',{method:'POST',credentials:'same-origin',headers:{'content-type':'application/json'},body:JSON.stringify(b)}).then(function(r){return r.json();}).then(function(j){cb(j&&j.ok?j:null);}).catch(function(){cb(null);});}
/* Un codice a caso del telefono, solo a funzione accesa: serve a non premiare chi si invita da solo. */
function faTel(){try{var k=localStorage.getItem('rosso_tel');if(!/^[0-9a-f]{32}$/.test(k||'')){k=[].map.call(crypto.getRandomValues(new Uint8Array(16)),function(x){return ('0'+x.toString(16)).slice(-2);}).join('');localStorage.setItem('rosso_tel',k);}return k;}catch(_){return '';}}
/* Dopo l'ordine, una volta sola; l'ordine arriva a YouFive un attimo dopo. Se non riesce l'ordine non cambia. */
function faDev(o,n){if(!o||o.fd||!faOn()||TM)return;var d=faTel();if(!d)return;o.fd=1;setTimeout(function(){faAsk({a:'dev',id:o.id,k:o.k,d:d},function(j){if(!j||!j.saved){if((n||0)<4){o.fd=0;setTimeout(function(){if(LAST===o)faDev(o,(n||0)+1);},4000);}}lastSave();});},1500);}
function faLine(f){return faT().l.replace('{d}',f.d).replace('{n}',f.n);}
function faBand(g){var f=faOn(),t=faT(),u=g.u,m=(g.x||{})[L()]||'';return '<div class="v3gr fa" data-gr="3"><i aria-hidden="true">🎁</i><span><b>'+esc(f.f===20000&&f.s===10000?t.t:t.p)+'</b><small>'+esc(t.s+' '+faLine(f)+' '+t.v)+'</small></span><div><a class="v3b fb" data-fa="fb" href="https://www.facebook.com/sharer/sharer.php?u='+encodeURIComponent(u)+'" target="_blank" rel="noopener">Facebook</a><a class="v3b wa" data-fa="wa" href="https://wa.me/?text='+encodeURIComponent((m?m+' ':'')+u)+'" target="_blank" rel="noopener">WhatsApp</a><button type="button" class="v3b" data-fa="cp"><u>'+esc(t.c)+'</u></button></div></div>';}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-fa]');if(!b)return;var a=b.getAttribute('data-fa'),u=LAST&&LAST.g&&LAST.g.u;vib(12);grM('gr3_tocco');if(a!=='cp'){grM('gr3_fatto');return;}if(!u)return;
 var ok=function(){grM('gr3_fatto');var o=b.querySelector('u')||b;o.textContent=faT().k;setTimeout(function(){if(o.isConnected)o.textContent=faT().c;},2200);},old=function(){var i=document.createElement('textarea');i.value=u;i.setAttribute('readonly','');i.style.cssText='position:fixed;opacity:0';document.body.appendChild(i);i.select();try{if(document.execCommand('copy'))ok();}catch(_){}i.remove();};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(ok,old);else old();},true);
/* Chi arriva dal link: una riga nel riquadro dei punti, solo se il codice è di qualcuno. */
var FAR={r:'',v:0};function faRow(){var f=faOn(),r=f&&f.f>10000&&!TM&&amRef();if(!r)return '';if(FAR.r!==r){FAR={r:r,v:0};var B=FAR;faAsk({a:'ref',ref:r},function(j){if(FAR!==B)return;B.v=j&&j.valid?1:0;if(B.v)rwPaint();});}return FAR.v?'<p class="v3far">🎁 '+esc(f.f===20000?faT().r:faT().q)+'<small>'+esc(faT().v)+'</small></p>':'';}
/* Pagina «Invita»: quanti amici premiati questo mese e i punti ricevuti. Mai chi sono. */
var FAM={e:'',at:0,j:null};function faMine(){var f=faOn();if(!f||!meIn())return '';if(FAM.e!==ME.email||Date.now()-FAM.at>60000){var B=FAM={e:ME.email,at:Date.now(),j:FAM.e===ME.email?FAM.j:null};faAsk({a:'mine',d:faTel()},function(j){if(FAM!==B||!j)return;B.j=j;if(CUR==='sub'&&SUBK==='qr')qrDraw();});}
 var j=FAM.j,t=faT();return '<p class="v3fam">🎁 '+esc(j?t.m.replace('{a}',j.month).replace('{n}',j.cap)+(j.points?' · +'+rtN(j.points)+' '+t.w:'')+(j.waiting?' · '+t.h.replace('{n}',j.waiting):''):faLine(f))+'</p>';}
"""
js=js.replace('__T__',json.dumps(T,ensure_ascii=False,separators=(',',':')))
c=one(c,"function grHome(){return !TAV&&",js+"function grHome(){return !TAV&&")
c=one(c," if(g.s===3)return '<div class=\"v3gr\" data-gr=\"3\">"," if(g.s===3&&faOn()&&g.u&&!g.np)return faBand(g);\n if(g.s===3)return '<div class=\"v3gr\" data-gr=\"3\">")
c=one(c,"function doneDraw(){setTimeout(nmGo,0);","function doneDraw(){setTimeout(nmGo,0);faDev(LAST);")
c=one(c,"+'<p class=\"v3wn\" id=\"v3rwr\" style=\"display:none\"></p>';}","+faRow()+'<p class=\"v3wn\" id=\"v3rwr\" style=\"display:none\"></p>';}")
c=one(c,"rel=\"noopener\">'+esc(t.w)+'</a></div>';}\ndocument.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('#v3qr [data-qv]')","rel=\"noopener\">'+esc(t.w)+'</a>'+faMine()+'</div>';}\ndocument.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('#v3qr [data-qv]')")
c=one(c,".v3gr.h .v3b{background:#22d3ee;",".v3gr.fa .v3b{font-size:14.5px;padding:0 4px;text-decoration:none}.v3gr.fa .fb{background:#1877f2;border-color:#1877f2;color:#fff}.v3gr.fa .wa{background:#25d366;border-color:#25d366;color:#04261a}.v3gr.fa{padding:7px 10px;gap:6px 9px}.v3gr.fa b{font-size:15px}.v3gr.fa>span small{font-size:11.5px;line-height:1.25}.v3gr.fa .v3b{min-height:44px}.v3far{margin:6px 0 0;padding:7px 10px;border-radius:12px;background:rgba(46,229,157,.14);border:1px solid #2ee59d;color:#d9ffee;font-size:13px;font-weight:700;line-height:1.25}.v3far small{display:block;font-size:11.5px;font-weight:500;line-height:1.3;letter-spacing:0;text-transform:none;color:inherit}.v3fam{margin:0;padding:6px 10px;border-radius:12px;background:#e7f8ef;color:#0b3b26;font-size:12.5px;font-weight:700;line-height:1.25;text-align:center}#v3qr .v3fam{color:#0b3b26}#v3qr .qw:has(.v3fam)>b{display:none!important}#v3qr.q2 .qw:has(.v3fam) .qq{width:min(100%,360px,calc(var(--sh,60vh) - 204px))!important}#v3qr .qw:has(.v3fam){gap:6px!important}.v3gr.h .v3b{background:#22d3ee;")
open(W+'wk309.js','w').write(c)
# ---- server del sito
SRV="""/* «Porta un amico» (N-27, 29/12/2026): impostazioni, premi e controlli stanno in YouFive (site-friend). Qui una copia di cosa promettere, che si aggiorna da sola ogni ora e a ogni cambio dall'Office. Copia assente o porta chiusa = spento. */
const frCopy=j=>j&&j.ready===true&&j.enabled===true?{d:j.days,n:j.cap,f:j.friendBps,s:j.sponsorBps}:null;
async function frKeep(env,tt,j){const v=JSON.stringify(frCopy(j)),k='fr_offer'+tt;if(await env.SITE.get(k)!==v)await env.SITE.put(k,v);}
async function frRefresh(env,tt){const x=await taFive(env,'/site-friend',{action:'offer'},8000);if(x.s===200)await frKeep(env,tt,x.j);else if(x.s===404)await frKeep(env,tt,null);}
const frState=async(env,tt)=>{try{return JSON.parse(await env.SITE.get('fr_offer'+tt)||'null');}catch(e){return null;}};
const frInt=v=>Number.isSafeInteger(v)&&v>=0?v:0;
async function meFriend(env,req,b,tt,ip){const no=meJ({ok:false});if(!await frState(env,tt))return no;
 if(b.a==='ref'){const ref=stRef(b.ref);if(!ref)return meJ({ok:true,valid:false});const x=await taFive(env,'/site-friend',{action:'offer',ref},6000);return meJ({ok:x.s===200,valid:x.j.enabled===true&&x.j.valid===true});}
 const d=/^[0-9a-f]{32}$/.test(b.d||'')?b.d:'';
 if(b.a==='dev'){if(!d)return meJ({ok:false},400);const o=await env.DB.prepare('SELECT id,ts FROM site_orders WHERE id=?1 AND k=?2 AND test=?3').bind(String(b.id||'').slice(0,40),String(b.k||'').slice(0,40),tt).first();if(!o||Date.now()-o.ts>864e5)return no;const x=await taFive(env,'/site-friend',{action:'device',device:d,order:o.id},8000);return meJ({ok:x.s===200,saved:x.j.saved===true});}
 if(b.a==='mine'){const s=await meSess(env,req);if(!s||!s.ft)return no;if(d)await taFive(env,'/site-friend',{action:'device',device:d,token:s.ft},6000);const x=await taFive(env,'/site-friend',{action:'mine',token:s.ft},8000);return x.s===200?meJ({ok:true,month:frInt(x.j.month),cap:frInt(x.j.cap),points:frInt(x.j.points),waiting:frInt(x.j.waiting)}):no;}
 return meJ({ok:false},400);}
/* Office: accende, cambia i numeri, vede premi e punti del mese. Le regole e i limiti li ricontrolla YouFive. */
async function frOffice(env,tt,set){if(set){const r={enabled:set.enabled===true,cap:set.cap,friendBps:set.friendBps,sponsorBps:set.sponsorBps,days:set.days},x=await taFive(env,'/site-friend',{action:'set',rule:r},9000);if(x.s!==200)return null;await frKeep(env,tt,x.j);return x.j;}const x=await taFive(env,'/site-friend',{action:'settings'},9000);if(x.s!==200)return null;await frKeep(env,tt,x.j);return x.j.ready===true?x.j:null;}
"""
OFT={'it':{"t":"Porta un amico","s":"Punti in più a chi invita e all’amico, sul suo primo ordine. Li paga la tua scorta.","a":"premi questo mese","b":"punti dati","c":"in attesa di scorta","n":"Amici premiati al mese, per persona","f":"Punti dell’amico","k":"Punti di chi invita (quota di rete)","d":"Giorni di validità dei punti in più","e":"Un primo ordine da 50 €: {a} punti all’amico + {b} a chi invita = {x} € dalla tua scorta, oltre ai punti normali.","z":"Non premiati questo mese: {n}.","w":"Per mostrarlo ai clienti accendi anche «Invita un amico».","r":{"same_email":"stessa email","same_phone":"stesso cellulare","same_device":"stesso telefono","same_address":"stesso indirizzo","missing_data":"dati mancanti","known_customer":"già cliente","monthly_cap":"tetto del mese","sponsor_staff":"lavora nel locale","sponsor_no_order":"chi invita senza ordini","sponsor_unavailable":"account chiuso","stock_expired":"scorta mancata","order_cancelled":"ordine annullato","no_points":"senza punti"}},
'fr':{"t":"Parrainez un ami","s":"Points en plus pour le parrain et son ami, sur la première commande de l’ami. Payés par votre stock.","a":"récompenses ce mois-ci","b":"points donnés","c":"en attente de stock","n":"Amis récompensés par mois, par personne","f":"Points de l’ami","k":"Points du parrain (part du réseau)","d":"Jours de validité des points en plus","e":"Une première commande de 50 € : {a} points à l’ami + {b} au parrain = {x} € de votre stock, en plus des points normaux.","z":"Non récompensés ce mois-ci : {n}.","w":"Pour le montrer aux clients, activez aussi « Inviter un ami ».","r":{"same_email":"même e-mail","same_phone":"même numéro","same_device":"même téléphone","same_address":"même adresse","missing_data":"données manquantes","known_customer":"déjà client","monthly_cap":"limite du mois","sponsor_staff":"travaille au restaurant","sponsor_no_order":"parrain sans commande","sponsor_unavailable":"compte fermé","stock_expired":"stock manquant","order_cancelled":"commande annulée","no_points":"sans points"}}}
def office(l):
    t=json.dumps(OFT[l],ensure_ascii=False)
    return "const FAX="+t+""";
function faCard(){const S=RM.s,f=S&&S.fr;if(!f)return '';const T=FAX,m=f.month,L=(k,a)=>'<div class="rm-l">'+a.map(v=>'<button type="button" data-fan="'+k+'|'+v[0]+'" class="'+(f[k]===v[0]?'on':'')+'">'+v[1]+'</button>').join('')+'</div>',I=x=>'<small class="rm-i">'+x+'</small>',x=f.example,a=x?Math.round(x.friend*(f.friendBps-10000)/10000):0,b=x?Math.round(x.first*f.sponsorBps/10000):0,z=Object.entries(m.denied||{});
 return '<div class="rm'+(f.enabled?' on':'')+'"><div class="rm-h"><i>🎁</i><span><b>'+T.t+'</b><small>'+T.s+'</small></span><button type="button" class="b '+(f.enabled?'bg':'bk')+'" data-fao="1" aria-pressed="'+f.enabled+'">'+(f.enabled?APX.on:APX.off)+'</button></div><div class="rm-n">'+[[m.paid,T.a],[m.points,T.b],[m.waiting,T.c]].map(v=>'<span><b>'+n0(v[0])+'</b>'+v[1]+'</span>').join('')+'</div>'+
 (f.enabled&&!S.cfg.invite?I('⚠️ '+T.w):'')+I(T.f)+L('friendBps',[[15000,'×1,5'],[20000,'×2'],[30000,'×3']])+I(T.k)+L('sponsorBps',[[0,'0'],[10000,'×1'],[20000,'×2']])+I(T.n)+L('cap',[[3,'3'],[5,'5'],[10,'10'],[20,'20']])+I(T.d)+L('days',[[10,'10'],[30,'30'],[60,'60'],[90,'90']])+(x?I('💶 '+T.e.replace('{a}',a).replace('{b}',b).replace('{x}',((a+b)/100).toFixed(2).replace('.',','))):'')+(z.length?I(T.z.replace('{n}',z.map(v=>(T.r[v[0]]||v[0])+' '+v[1]).join(' · '))):'')+'</div>';}
function faBind(el){const S=RM.s,f=S&&S.fr;if(!f)return;const put=async x=>{const r=await api('sostset',{fr:{enabled:f.enabled,cap:f.cap,friendBps:f.friendBps,sponsorBps:f.sponsorBps,days:f.days,...x}});if(r.ok&&r.fr)S.fr=r.fr;renderRem();};
 el.querySelectorAll('[data-fao]').forEach(b=>b.onclick=()=>{b.disabled=true;put({enabled:!f.enabled});});el.querySelectorAll('[data-fan]').forEach(b=>b.onclick=()=>{const [k,v]=b.dataset.fan.split('|');put({[k]:+v});});}
"""
def srv(src,test):
    w=open(W+src).read()
    w=one(w,"/* Percorso d'ingresso, un gradino per volta (N-15 dell'ispettore",SRV+"/* Percorso d'ingresso, un gradino per volta (N-15 dell'ispettore")
    w=one(w," if(p==='/api/me/step')return meStep(env,req,u,b,tt);"," if(p==='/api/me/step')return meStep(env,req,u,b,tt);\n if(p==='/api/me/friend')return meFriend(env,req,b,tt,ip);")
    w=one(w,"then(c=>[c.points?1:0,c.invite?1:0,c.home?1:0]),","then(c=>[c.points?1:0,c.invite?1:0,c.home?1:0]),fr:await frState(env,u.hostname.endsWith('workers.dev')?1:0),")
    w=one(w,"ev.cron===REM_CRON?remRun(env,0):ofCronAll(env)","ev.cron===REM_CRON?remRun(env,0):Promise.all([ofCronAll(env),frRefresh(env,0)])")
    w=one(w,"async function stOffice(env,u,p,b,tt){const c=await stCfg(env,tt);","async function stOffice(env,u,p,b,tt){const c=await stCfg(env,tt);if(p.endsWith('/sostset')&&b.fr){const fr=await frOffice(env,tt,b.fr);return PZJ(fr?{ok:true,cfg:c,fr}:{ok:false,reason:'youfive'});}")
    i=w.index("async function stOffice(");j=w.index("\n",w.index("used>0 AND ts>?2",i));k=w.index("return PZJ({ok:true,",j)
    w=w[:k]+"return PZJ({fr:await frOffice(env,tt),ok:true,"+w[k+len("return PZJ({ok:true,"):]
    a='function stCard(){const S=RM.s;'
    assert w.count(a)==2
    x=w.index(a);y=w.index(a,x+10)
    esc=lambda s:json.dumps(s,ensure_ascii=False)[1:-1]
    w=w[:x]+esc(office('it'))+w[x:y]+esc(office('fr'))+w[y:]
    o="[S.friends.people,T.fp])+'</div>';}";w=one(w,o,"[S.friends.people,T.fp])+'</div>'+faCard();}",2)
    o="function stBind(el){const S=RM.s;if(!S)return;";w=one(w,o,o+"faBind(el);",2)
    if test:
        w=one(w,"site-step|site-reservation)$/","site-step|site-friend|site-reservation)$/")
        sim=""" if(p==='site-friend'){const F=JSON.parse(await kvG('sim_fa')||'{"r":{"enabled":false,"cap":10,"friendBps":20000,"sponsorBps":10000,"days":30},"d":0}'),of=()=>({ready:true,...F.r});if(b.action==='offer')return J({...of(),...(b.ref!==undefined?{valid:/^(AMICO|LUCA)/.test(b.ref)}:{})});if(b.action==='device'){if(!F.r.enabled)return J({saved:false});F.d++;await kvS('sim_fa',JSON.stringify(F));return J({saved:true});}if(b.action==='mine')return J({month:3,cap:F.r.cap,points:540,waiting:1,last:null});if(b.action==='set'){F.r=b.rule;await kvS('sim_fa',JSON.stringify(F));}return J({...of(),example:{amountMinor:5000,friend:150,first:180},month:{paid:4,points:1320,waiting:1,waitingPoints:330,reversed:0,denied:{known_customer:2,same_address:1}}});}
"""
        k=w.index(" if(p==='site-step'){const e=await kvG(");w=w[:k]+sim+w[k:]
    return w
open(W+'wk308.js','w').write(srv('wk306.js',0));open(W+'wk308t.js','w').write(srv('wk306t.js',1))
