# ROSSO LIVE blocco 2: corse dei clienti. wk193->wk196 (client), wk194->wk197 (worker), wk195t->wk198t (prova).
import json
M='/home/claude/rosso-media/wk/';H='/home/claude/rosso-local/corsa/'
rd=lambda p:open(p,encoding='utf-8').read()
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:140]);return s.replace(a,b)
# --- client
c=rd(M+'wk193.js')
c=rep(c,"function cSave(){try{localStorage.setItem('rosso_cart',JSON.stringify(CART));}catch(_){}","function cSave(){try{localStorage.setItem('rosso_cart',JSON.stringify(CART));}catch(_){}lnGo();")
c=rep(c,"function slSet(v){if(!v)return;$3('v3cw').value=v;","function slSet(v){if(!v)return;fun('step','slot');lnData();$3('v3cw').value=v;")
i=c.index("function T3(ev,p){if(CTL)return;")
c=c[:i]+"""/* Corsia anonima per l'Office: parte solo con il consenso alle statistiche. Manda un numero a caso della scheda e il carrello (codici e quantità), mai testo scritto. Se si rompe, l'ordine non se ne accorge. */
var LNT=0,LNK='',LNL='';function lnId(){try{LNK=sessionStorage.getItem('rosso_ln')||'';if(!LNK){LNK=Math.random().toString(36).slice(2,12)+Date.now().toString(36);sessionStorage.setItem('rosso_ln',LNK);}}catch(_){if(!LNK)LNK=Math.random().toString(36).slice(2,12)+Date.now().toString(36);}return LNK;}
function lnGo(){clearTimeout(LNT);LNT=setTimeout(lnSend,350);}
function lnSend(){try{if(CTL||!window.RSID||!window.rossoCk||rossoCk.get()!=='y')return;var c=TM?[]:Object.keys(CART).map(function(k){return [k,CART[k]];}),s=JSON.stringify([RSID,c]);if(s===LNL)return;LNL=s;navigator.sendBeacon('/a',JSON.stringify({t:'c',sid:RSID,ln:lnId(),c:c}));}catch(_){}}
function lnData(){try{var n=$3('v3cnm'),p=$3('v3cph');if(n&&p&&n.value.trim().length>1&&p.value.replace(/\\D/g,'').length>7)fun('step','data');}catch(_){}}
document.addEventListener('input',function(e){if(e.target&&/^v3c(nm|ph)$/.test(e.target.id||''))lnData();},true);
(function(){var n=0,t=setInterval(function(){lnSend();if(++n>4)clearInterval(t);},900);try{var s=rossoCk.set;rossoCk.set=function(v){s.call(rossoCk,v);lnGo();};}catch(_){}})();
"""+c[i:]
open(M+'wk196.js','w',encoding='utf-8').write(c)
# --- worker
srv=rd(H+'srv.js');ui=rd(H+'ui.js')
def W(w):
    w=rep(w,"else if(o.t==='r'){const N=x=>","else if(o.t==='c')await lnTrack(env,u.hostname,sid,o);\nelse if(o.t==='r'){const N=x=>")
    w=rep(w,"if(u.pathname==='/api/banco/siteev')return soEv(env);","if(u.pathname==='/api/banco/siteev')return soEv(env,u.hostname.endsWith('workers.dev'));if(u.pathname==='/api/banco/corsa')return PZJ(await lnSnap(env,ofHost(u.hostname),u.hostname.endsWith('workers.dev')?1:0,{d:b.d}));")
    w=rep(w,"async function soEv(env){","async function soEv(env,tt){")
    w=rep(w,"""H="host NOT LIKE '%workers.dev'";\n try{const f=""","""H=tt?"host LIKE '%workers.dev'":"host NOT LIKE '%workers.dev' AND host<>'sim.corsa'";\n try{const f=""")
    w=rep(w,"if(u.pathname==='/a')return ofTrack(req,env,u);","if(u.pathname==='/a')return ofTrack(req,env,u);if(u.pathname==='/corsa.js')return new Response(CORSA_JS,{headers:{'content-type':'application/javascript; charset=utf-8','cache-control':'no-cache','x-content-type-options':'nosniff'}});")
    w=rep(w,"OFFICE_ROOM_JS+(officeFr(req)","OFFICE_ROOM_JS+CORSA_JS+(officeFr(req)")
    for fr in (0,1):
        nm='OFFICE_JS'+('_FR' if fr else '');bn='OFFICE_BODY'+('_FR' if fr else '')
        a=w.index('const '+nm+'=')+len('const '+nm+'=');z=w.index('\n',a);raw=w[a:z];semi=raw.endswith(';');j=json.loads(raw.rstrip(';'))
        t0='Aujourd’hui' if fr else 'Oggi'
        lab='Course' if fr else 'Corsa'
        k=j.index('t:"dash",f:"live"}');k0=j.rindex('{l:',0,k);j=j[:k0]+'{l:"'+lab+'",t:"corsa",f:""},'+j[k0:]
        j=rep(j,"['dash','📊 Dashboard'],","['corsa','🏁 "+lab+"'],['dash','📊 Dashboard'],") if "['dash','📊 Dashboard']," in j else rep(j,"['dash',\"📊 Tableau de bord\"],","['corsa','🏁 "+lab+"'],['dash',\"📊 Tableau de bord\"],")
        j=rep(j,"dash:loadDash,","dash:loadDash,corsa:loadCorsa,")
        j=rep(j,"function subPages(pane){","function subPages(pane){if(pane.id==='p_corsa')return [];")
        j=rep(j,"function go(t){TAB=t;","let CZ=null;function loadCorsa(){if(CZ)return CZ.tick();CZ=Corsa.mount($('corsa'),{lang:'"+('fr' if fr else 'it')+"',bottom:()=>{const n=$('subnav'),d=$('dkbar');return 6+Math.max(0,innerHeight-Math.min(n&&!n.hidden&&n.offsetHeight?n.getBoundingClientRect().top:innerHeight,d&&d.offsetHeight?d.getBoundingClientRect().top:innerHeight));},get:q=>api0('corsa',q),go:k=>{const T=dTabs();for(const g of DKG){const p=dPages(g,T).find(x=>k==='ord'?x.t==='ord':x.f==='sf');if(p){pgGo(p);return true;}}return false;}});}\nfunction go(t){TAB=t;")
        w=w[:a]+json.dumps(j,ensure_ascii=False)+(';' if semi else '')+w[z:]
        a=w.index('const '+bn+'=')+len('const '+bn+'=');z=w.index('\n',a);raw=w[a:z];semi=raw.endswith(';');j=json.loads(raw.rstrip(';'))
        j=rep(j,'<div class="pane" id="p_dash" hidden>','<div class="pane" id="p_corsa" hidden><div id="corsa"></div></div>\n<div class="pane" id="p_dash" hidden>')
        w=w[:a]+json.dumps(j,ensure_ascii=False)+(';' if semi else '')+w[z:]
    w=rep(w,"/* ===== Percorso clienti (eventi sito) ===== */","const CORSA_JS="+json.dumps(ui,ensure_ascii=False)+";\n"+srv+"\n/* ===== Percorso clienti (eventi sito) ===== */")
    return w
w=W(rd(M+'wk194.js'));w=rep(w,"async function ofCronAll(env){","async function ofCronAll(env){await lnClean(env);");open(M+'wk197.js','w',encoding='utf-8').write(w)
t=W(rd(M+'wk195t.js'))
t=rep(t,"export default{async fetch(req,env,ctx){const u=new URL(req.url);if(!/^rosso-test",rd(H+'sim.js')+"export default{async fetch(req,env,ctx){const u=new URL(req.url);if(!/^rosso-test")
t=rep(t," try{const r=await route(req,e2,ctx)"," try{const cp=await corsaProva(req,u,e2);if(cp)return u.pathname==='/corsa'?new Response((await cp.text()).replace('</body>',PR_TAG+'</body>'),{headers:cp.headers}):cp;const r=await route(req,e2,ctx)")
open(M+'wk198t.js','w',encoding='utf-8').write(t)
