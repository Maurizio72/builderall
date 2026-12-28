# Anticamera A4: «Rete». Uso: build_a4.py client_src client_dst worker_src worker_dst  (partenza: wk236 e wk234 / wk235t)
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:]
s=open(A[0],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r('"/* «Profilo» (A3, 28/12/2026) */',json.dumps(open(H+'/rete.css').read(),ensure_ascii=False)+'+"/* «Profilo» (A3, 28/12/2026) */')
r("profilo:'prof',","rete:'rete',profilo:'prof',")
r(":k==='prof'?fT().m.profilo[0]:''",":k==='prof'?fT().m.profilo[0]:k==='rete'?fT().m.rete[0]:''")
r("if(k==='prof'){s.hidden=false;pfShow();}","if(k==='prof'){s.hidden=false;pfShow();}if(k==='rete'){s.hidden=false;rtShow();}")
r("function meSync(){","function meSync(){if(CUR==='sub'&&SUBK==='rete'){$3('v3sb').innerHTML=ICO.back+esc(meIn()?fT().mine:D3().backMore);if(meIn()&&!rtBox().v)rtShow();else rtDraw();}")
r("var MESQ=0;function meLoad(){",open(H+'/rete.js').read()+"var MESQ=0;function meLoad(){")
# la pagina «Profilo» a chi non è entrato parla dei suoi dati, non degli ordini
r("h=mnMsg('👤',m.lg,'','@me',m.lgB);\n","h=mnMsg('👤',t.lg,'','@me',m.lgB);\n")
for a,b in [("ct:'Confirmez le numéro'","lg:'Connectez-vous pour voir et modifier vos données.',"),("ct:'Conferma il numero'","lg:'Accedi per vedere e cambiare i tuoi dati.',"),("ct:'Confirm your number'","lg:'Sign in to see and edit your details.',"),("ct:'Bevestig je nummer'","lg:'Log in om je gegevens te bekijken en te wijzigen.',")]: r(a,b+a)
open(A[1],'w',newline='').write(s)
s=open(A[2],newline='').read()
r(" if(p==='/api/me/profile')return meProf("," if(p==='/api/me/net')return meNet(env,req);\n if(p==='/api/me/profile')return meProf(")
r("async function meProf(","""/* Rete (A4): solo i numeri e l'invito che YouFive dà; qui non si conserva niente. */
async function meNet(env,req){const s=await meSess(env,req);if(!s||!s.ft)return meJ({ok:false,reason:'expired'},401);const x=await taFive(env,'/site-network',{token:s.ft},9000),j=x.j||{};if(j.error==='SESSION_EXPIRED')return meJ({ok:false,reason:'expired'},401);if(x.s!==200||!Array.isArray(j.levels)||j.levels.length!==5)return meJ({ok:false,reason:x.s===429?'wait':'off'},x.s===429?429:503);
 const n=v=>Number.isSafeInteger(v)&&v>0?v:0;return meJ({ok:true,n:{member:j.member===true,people:n(j.people),invited:n(j.invited),levels:j.levels.map(n),points:n(j.points),monthPoints:n(j.monthPoints),invite:/^https:\\/\\/[a-z0-9.-]+\\/ref\\/[\\w%.-]{1,80}$/i.test(j.invite||'')?j.invite:null,needsProfile:j.needsProfile===true}});}
async function meProf(""")
if 'simFive' in s:
    r("site-mine|site-profile)$/","site-mine|site-profile|site-network)$/")
    r(" /* Profilo FINTO",open(H+'/sim.js').read()+" /* Profilo FINTO")
open(A[3],'w',newline='').write(s)
