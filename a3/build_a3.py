# Anticamera A3: «Profilo». Uso: build_a3.py client_src client_dst worker_src worker_dst  (partenza: wk232 e wk230 / wk231t)
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:]
s=open(A[0],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r('"/* «I miei ordini» e «Movimenti» (A2, 28/12/2026) */',json.dumps(open(H+'/prof.css').read(),ensure_ascii=False)+'+"/* «I miei ordini» e «Movimenti» (A2, 28/12/2026) */')
r("VOK={ordini:'ordini',transazioni:'movim',","VOK={ordini:'ordini',transazioni:'movim',profilo:'prof',")
r("(ls.length<5?or+bk:'')","(ls.length<7?or+bk:'')")
r("k==='movim'?fT().m.transazioni[0]:''","k==='movim'?fT().m.transazioni[0]:k==='prof'?fT().m.profilo[0]:''")
r("if(k==='ordini'||k==='movim'){s.hidden=false;mnShow(k);}","if(k==='ordini'||k==='movim'){s.hidden=false;mnShow(k);}if(k==='prof'){s.hidden=false;pfShow();}")
r("function meSync(){","function meSync(){if(CUR==='sub'&&SUBK==='prof'){$3('v3sb').innerHTML=ICO.back+esc(meIn()?fT().mine:D3().backMore);if(meIn()&&!pfBox().v)pfShow();else pfDraw();}")
r("var MESQ=0;function meLoad(){",open(H+'/prof.js').read()+"var MESQ=0;function meLoad(){")
# chi è già dentro conferma con la sua email: niente «cambia email», e il titolo dice perché
r('<button type="button" id="v3meg">\'+esc(t.chg)+\'</button></div>\'','\'+(meIn()?\'\':\'<button type="button" id="v3meg">\'+esc(t.chg)+\'</button>\')+\'</div>\'')
r("if(MCOD){tt=MNEW?t.tn:t.ti;","if(MCOD){tt=MNEXT&&MNEXT.pf?pfT().ct:MNEW?t.tn:t.ti;")
# confermato il telefono: si torna subito al profilo, che salva da solo
r("MST='in';meSync();mePaint();}","MST='in';meSync();if(MNEXT&&MNEXT.pf){meGo();return;}mePaint();}")
open(A[1],'w',newline='').write(s)
s=open(A[2],newline='').read()
r(" if(p==='/api/me/mine')return meMine("," if(p==='/api/me/profile')return meProf(env,req,b,tt);\n if(p==='/api/me/mine')return meMine(")
r("async function meMine(","""/* Profilo (A3): la casa è YouFive. site_cust resta solo per riempire l'ordine quando YouFive non risponde. */
const pfAddr=v=>{const a=v.addresses[0]||v.home;return a?(a.street+', '+a.postalCode+' '+a.city).replace(/\\s+/g,' ').trim():'';};
async function pfCust(env,email,tt,v){const c=await meCust(env,email,tt)||{},n={name:v.name||c.name||'',phone:/^\\+32/.test(v.phone)?v.phone:c.phone||'',addr:pfAddr(v)||c.addr||''};if(n.name!==(c.name||'')||n.phone!==(c.phone||'')||n.addr!==(c.addr||''))await meCust(env,email,tt,n);return n;}
const pfOk=x=>x.s===200&&Array.isArray(x.j.addresses);
async function meProf(env,req,b,tt){const s=await meSess(env,req);if(!s||!s.ft)return meJ({ok:false,reason:'expired'},401);const act={read:'read',save:'save',address:'address',forget:'forget'}[b.do];if(!act)return meJ({ok:false},400);
 const q={token:s.ft,action:act};for(const k of act==='read'?[]:act==='save'?['key','revision','name','phone']:act==='address'?['key','id','address']:['key','id'])if(b[k]!==undefined)q[k]=b[k];
 const x=await taFive(env,'/site-profile',q,9000),e=String(x.j&&x.j.error||'');if(e==='SESSION_EXPIRED')return meJ({ok:false,reason:'expired'},401);
 if(!pfOk(x))return meJ({ok:false,reason:{CONFIRM_REQUIRED:'confirm',PERSONAL_PROFILE_CHANGED:'changed',ADDRESS_NOT_FOUND:'gone',ADDRESS_LIMIT:'limit',RATE_LIMITED:'wait'}[e]||(x.s===400?(act==='save'?(b.phone!==undefined?'phone':'name'):'address'):'off')},x.s===400||x.s===409||x.s===429?x.s:503);
 let cust=null;if(x.j.member)try{cust=await pfCust(env,s.email,tt,x.j);}catch(_){}return meJ({ok:true,p:x.j,...(cust?{cust}:{})});}
async function meMine(""")
r("async function meView(env,email,tt,got,ft){let b=got||null;","async function meView(env,email,tt,got,ft){let b=got||null;const pp=taFive(env,'/site-profile',{token:ft,action:'read'},4000);")
r("try{const c=await meCust(env,email,tt);if(c)base.cust=c;","try{const px=await pp,c=pfOk(px)&&px.j.member?await pfCust(env,email,tt,px.j):await meCust(env,email,tt);if(c)base.cust=c;")
if 'simFive' in s:
    r("site-balance|site-mine)$/","site-balance|site-mine|site-profile)$/")
    r(" /* Ordini e movimenti FINTI",open(H+'/sim.js').read()+" /* Ordini e movimenti FINTI")
open(A[3],'w',newline='').write(s)
