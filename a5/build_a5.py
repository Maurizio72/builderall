# Anticamera A5: «Giochi e premi». Uso: build_a5.py client_src client_dst worker_src worker_dst  (partenza: wk237 e wk238 / wk239t)
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:]
s=open(A[0],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r('"/* «Rete» (A4, 28/12/2026) */',json.dumps(open(H+'/premi.css').read(),ensure_ascii=False)+'+"/* «Rete» (A4, 28/12/2026) */')
r("if(k==='rete'){s.hidden=false;rtShow();}","if(k==='rete'){s.hidden=false;rtShow();}if(k==='arcade')prShow();")
r("function meSync(){","function meSync(){prDraw();if(CUR==='sub'&&SUBK==='arcade'){if(meIn()){$3('v3sb').innerHTML=ICO.back+esc(fT().mine);if(!prBox().v)prLoad();}setTimeout(function(){subH();try{dispatchEvent(new Event('resize'));}catch(_){}},40);}")
r("var gc=CFG.giochiConto===true&&ME&&!TAV;","var gc=!!(ME&&ME.ga);")
r("data-fg=\"'+(gc?'@me':'arcade')+'\"","data-fg=\"arcade\"")
r("CFG.giochiConto=true: si gioca solo dopo l'accesso, da accendere con il regolamento nuovo.","ME.ga (lo dice il server): si gioca solo dopo l'accesso, con il regolamento nuovo.")
r("sessionStorage.removeItem('rosso_draft');}catch(_){}window.__form=null;}","sessionStorage.removeItem('rosso_draft');localStorage.removeItem('rosso_tira');}catch(_){}window.__form=null;}")
r("MESQ++;ME={ok:true,in:false};MST='mail';PTS","MESQ++;ME={ok:true,in:false,ga:ME&&ME.ga};MST='mail';PTS")
r("var MESQ=0;function meLoad(){",open(H+'/premi.js').read()+"var MESQ=0;function meLoad(){")
r("meForm();meSync();return;}MST='in'","meForm();meSync();return;}MST='in'")
open(A[1],'w',newline='').write(s)
s=open(A[2],newline='').read()
# interruttore: finché è spento tutto resta com'era
r("async function pzLive(env,test)","""/* A5 (28/12/2026): giochi solo per chi è entrato e premi in YouFive. Spento finché «prize_five» non è 1; sul sito di prova è sempre acceso. Le regole del locale stanno qui e viaggiano con ogni richiesta. */
const PZ_RULE={perDay:PZ_MAX_DAY,validDays:PZ_VALID_DAYS,repeatDays:PZ_PHONE_DAYS},pzFive=async(env,test)=>!!test||(await env.SITE.get('prize_five'))==='1';
const pzItem=x=>({code:x.code,name:x.name,phone:x.phone,email:'',game:x.game,ts:Date.parse(x.wonAt),exp:Date.parse(x.expiresAt),redeemed:x.redeemedAt?Date.parse(x.redeemedAt):null});
async function pzPlay(env,ns,b,u,ip,test,req){const s=await meSess(env,req);if(!s||!s.ft)return PZJ({ok:false,reason:'account'},401);const who=await pzSha('play'+s.email),mine=()=>taFive(env,'/site-prize',{action:'mine',token:s.ft,rule:PZ_RULE},6000);
 if(u.pathname==='/api/prize/start'){if(!PZ_MIN[b.g])return PZJ({ok:false,reason:'bad'},400);if(!await pzRate(env,ns,'st_'+ip,120,3600))return PZJ({ok:false,reason:'rate'},429);const x=await mine();if(x.j.error==='SESSION_EXPIRED')return PZJ({ok:false,reason:'account'},401);if(x.s===200&&x.j.again)return PZJ({ok:false,reason:'repeat'});
  const p=pzB64(new TextEncoder().encode(JSON.stringify({g:b.g,t:Date.now(),n:meHex(12),u:who})));return PZJ({ok:true,tok:p+'.'+await pzSign(env,ns,p)});}
 const t=await pzTok(env,ns,b.tok);if(!t||!PZ_MIN[t.g]||t.u!==who)return PZJ({ok:false,reason:'bad'});const age=(Date.now()-t.t)/1000;if(age<PZ_MIN[t.g])return PZJ({ok:false,reason:'too_fast'});if(age>4*3600)return PZJ({ok:false,reason:'expired'});
 if(u.pathname==='/api/prize/check'){const x=await mine();return PZJ(x.s===200&&!x.j.left?{ok:false,reason:'sold_out'}:{ok:true});}
 if(u.pathname!=='/api/prize/claim')return PZJ({ok:false},404);if(!await pzRate(env,ns,'cl_'+ip,20,3600))return PZJ({ok:false,reason:'rate'},429);
 const name=pzClean(b.name,60),phone=pzPhone(b.phone),club=b.club===true,lang=['fr','it','en','nl'].includes(b.lang)?b.lang:'fr';if(name.length<2)return PZJ({ok:false,reason:'name'});if(!phone)return PZJ({ok:false,reason:'phone'});
 const x=await taFive(env,'/site-prize',{action:'claim',token:s.ft,play:t.n,game:t.g,prize:'Tiramisù',prefix:'TIRA',name,phone,rule:PZ_RULE},9000);
 if(x.s!==200||!x.j.won)return PZJ({ok:false,reason:{PRIZE_SOLD_OUT:'sold_out',PRIZE_REPEAT:'phone_used',PRIZE_PHONE_USED:'phone_used'}[x.j.error]||(x.s===400?'phone':'net')});
 if(club&&!x.j.repeated){const now=Date.now(),txt=pzClean(b.ctext,400);await env.SITE.put(ns+'club_'+await pzSha(phone),JSON.stringify({name,phone,email:s.email,lang,at:now,src:'tiramisu',text:txt}));
  if(env.BREVO_KEY&&!test)try{await fetch('https://api.brevo.com/v3/contacts',{method:'POST',headers:{'api-key':env.BREVO_KEY,'content-type':'application/json','accept':'application/json'},body:JSON.stringify({email:s.email,attributes:{PRENOM:name.split(' ')[0],SMS:phone.replace('+','')},listIds:[PZ_BREVO_LIST],updateEnabled:true})});}catch(e){}}
 return PZJ({ok:true,code:x.j.won.code,exp:Date.parse(x.j.won.expiresAt),wa:PZ_WA});}
async function pzLive(env,test)""")
r("const live=await pzLive(env,test);\n","const live=await pzLive(env,test);\nif(live&&u.pathname.startsWith('/api/prize/')&&(b.tok||u.pathname!=='/api/prize/check')&&await pzFive(env,test))return pzPlay(env,ns,b,u,ip,test,req);\n")
# banco: prima YouFive, poi i codici di prima finché scadono
r("const key=ns+'code_TIRA-'+code;const t=await env.SITE.get(key);if(!t)return PZJ({ok:true,status:'none'});","""const key=ns+'code_TIRA-'+code,F5=await pzFive(env,ns==='prizeT_');let dn=false;
 if(F5&&/^[A-Z0-9]{6}$/.test(code)){const x=await taFive(env,'/site-prize',{action:u.pathname==='/api/banco/redeem'?'redeem':'verify',code:'TIRA-'+code,...(u.pathname==='/api/banco/redeem'?{by:'office '+role}:{})},9000);if(x.s===200&&x.j.item)return PZJ({ok:true,status:x.j.status,...pzItem(x.j.item)});dn=x.s!==200;}
 const t=await env.SITE.get(key);if(!t)return dn?PZJ({ok:false,reason:'YouFive non risponde, riprova'}):PZJ({ok:true,status:'none'});""")
r("return PZJ({ok:true,today,max:PZ_MAX_DAY,items:out,role});}","""if(await pzFive(env,ns==='prizeT_')){const x=await taFive(env,'/site-prize',{action:'list'},9000);if(x.s===200){const l=x.j.items.map(pzItem);await Promise.all(l.slice(0,40).map(async i=>{i.club=!!await env.SITE.get(ns+'club_'+await pzSha(i.phone));}));return PZJ({ok:true,today:today+x.j.today,max:PZ_MAX_DAY,items:l.concat(out).sort((a,z)=>z.ts-a.ts),role});}}
 return PZJ({ok:true,today,max:PZ_MAX_DAY,items:out,role});}""")
# il telefono sa se si gioca con l'account; «I miei premi»
r("const t=meTok(req);if(!t)return meJ({ok:true,in:false});await meTable(env);","const t=meTok(req),ga=await pzFive(env,tt)?{ga:true}:{};if(!t)return meJ({ok:true,in:false,...ga});await meTable(env);")
r("return meJ({ok:true,in:false},200,'');}return meJ(v);}","return meJ({ok:true,in:false,...ga},200,'');}return meJ(v);}")
r("const base={ok:true,in:true,email};","const base={ok:true,in:true,email,...(await pzFive(env,tt)?{ga:true}:{})};")
r(" if(p==='/api/me/net')return meNet(env,req);"," if(p==='/api/me/net')return meNet(env,req);\n if(p==='/api/me/prizes'){const s=await meSess(env,req);if(!s||!s.ft)return meJ({ok:false,reason:'expired'},401);const x=await taFive(env,'/site-prize',{action:'mine',token:s.ft,rule:PZ_RULE},8000);if(x.j.error==='SESSION_EXPIRED')return meJ({ok:false,reason:'expired'},401);return x.s===200&&Array.isArray(x.j.items)?meJ({ok:true,left:x.j.left,again:x.j.again,items:x.j.items,wa:PZ_WA}):meJ({ok:false,reason:'off'},503);}")
# regolamento: tre punti nuovi, solo quando l'interruttore è acceso
r("function rulesPage(u){","""const PZ_RULES5={fr:['Participation gratuite et sans obligation d’achat, via les jeux du site rossopizzeria.be. Pour jouer, il faut un compte gratuit, par e-mail ou avec Google. Il n’est pas nécessaire de rejoindre le réseau YouFive.','Un seul gain tous les 30 jours par compte et par numéro de téléphone. Nom, téléphone et e-mail sont nécessaires pour recevoir le prix.','Le code reçu est valable 7 jours. Il se trouve dans « Jeux et prix », sur votre compte, et se montre chez ROSSO pendant les heures d’ouverture. Il n’est ni échangeable ni convertible en argent.'],
it:['Partecipazione gratuita e senza obbligo d’acquisto, tramite i giochi del sito rossopizzeria.be. Per giocare serve un account gratuito, con email o Google. Non serve entrare nella rete YouFive.','Una sola vincita ogni 30 giorni per account e per numero di telefono. Nome, telefono ed email servono per ricevere il premio.','Il codice ricevuto vale 7 giorni. Si trova in «Giochi e premi», nel tuo account, e si mostra da ROSSO negli orari di apertura. Non è cambiabile né convertibile in denaro.'],
en:['Free to enter, no purchase necessary, through the games on rossopizzeria.be. To play you need a free account, with email or Google. You do not need to join the YouFive network.','One prize every 30 days per account and per phone number. Name, phone and email are needed to receive the prize.','The code is valid for 7 days. You find it in “Games and prizes”, in your account, and show it at ROSSO during opening hours. It cannot be exchanged or turned into money.'],
nl:['Gratis deelname zonder aankoopverplichting, via de spellen op rossopizzeria.be. Om te spelen heb je een gratis account nodig, met e-mail of Google. Je hoeft niet bij het YouFive-netwerk te gaan.','Eén prijs per 30 dagen per account en per telefoonnummer. Naam, telefoon en e-mail zijn nodig om de prijs te ontvangen.','De code is 7 dagen geldig. Je vindt ze in “Spelletjes en prijzen”, in je account, en toont ze bij ROSSO tijdens de openingsuren. Ze is niet inwisselbaar en niet omzetbaar in geld.']};
function rulesPage(u,f5){const PZ_RULES=f5?Object.fromEntries(Object.entries(PZ_RULES0).map(([l,[t,i]])=>[l,[t,i.map((x,k)=>k===1?PZ_RULES5[l][0]:k===4?PZ_RULES5[l][1]:k===5?PZ_RULES5[l][2]:x)]])):PZ_RULES0;""")
r("const PZ_RULES={\n","const PZ_RULES0={\n")
r("<small>Version 21/12/2026</small>","<small>Version '+(f5?'28':'21')+'/12/2026</small>")
r("return rulesPage(u);","return rulesPage(u,await pzFive(env,test));")
if 'simFive' in s:
    r("site-profile|site-network)$/","site-profile|site-network|site-prize)$/")
    r(" /* Rete FINTA",open(H+'/sim.js').read()+" /* Rete FINTA")
open(A[3],'w',newline='').write(s)
