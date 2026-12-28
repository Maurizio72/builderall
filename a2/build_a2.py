# Anticamera A2: «I miei ordini» e «Movimenti». Uso: build_a2.py client_src client_dst worker_src worker_dst  (partenza: wk226 e wk227 / wk228t)
import sys,json,os
H=os.path.dirname(os.path.abspath(__file__));A=sys.argv[1:]
s=open(A[0],newline='').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r('"\\n/* Svuota tutto e',json.dumps(open(H+'/mine.css').read(),ensure_ascii=False)+'+"\\n/* Svuota tutto e')
# i cinque passi valgono per qualsiasi ordine, non solo per l'ultimo
r("function sgAt(s){return {pending:1,proposed:1,confirmed:1,preparing:2,ready:LAST.mode","function sgAt(s,o){return {pending:1,proposed:1,confirmed:1,preparing:2,ready:(o||LAST).mode")
r("function sgNames(){var t=sgT();return LAST.mode","function sgNames(o){var t=sgT();return (o||LAST).mode")
i=s.index("function sgHour(k){");k=s.index("\n",i);x=s[i:k];s=s[:i]+x.replace("sgHour(k){","sgHour(k,o){o=o||LAST;").replace("LAST.h","o.h").replace("LAST.ts","o.ts").replace("LAST.mode","o.mode")+s[k:]
i=s.index("function sgList(s){");k=s.index("\nfunction sgKeep",i);x=s[i:k];s=s[:i]+x.replace("sgList(s){var at=sgAt(s)","sgList(s,o){o=o||LAST;var at=sgAt(s,o)").replace("LAST.mode","o.mode").replace("sgNames()","sgNames(o)").replace("sgHour(i)","sgHour(i,o)")+s[k:]
# le due voci del menu di chi è entrato
r("VOK={preferenze:'pref',giochi:'arcade'}","VOK={ordini:'ordini',transazioni:'movim',preferenze:'pref',giochi:'arcade'}")
for a,b in [('"Transazioni","Punti entrati e usati"','"Movimenti","Punti ricevuti e usati"'),('"Transactions","Points reçus et utilisés"','"Mouvements","Points reçus et utilisés"'),('"Transactions","Points in and out"','"Points history","Received and used"'),('"Transacties","Punten in en uit"','"Punten","Ontvangen en gebruikt"')]: r(a,b)
r("k==='pref'?fT().pref:''","k==='pref'?fT().pref:k==='ordini'?fT().m.ordini[0]:k==='movim'?fT().m.transazioni[0]:''")
r("if(k==='pref')s.hidden=false;","if(k==='pref')s.hidden=false;if(k==='ordini'||k==='movim'){s.hidden=false;mnShow(k);}")
r("function meSync(){","function meSync(){if(CUR==='sub'&&(SUBK==='ordini'||SUBK==='movim')){$3('v3sb').innerHTML=ICO.back+esc(meIn()?fT().mine:D3().backMore);if(meIn())mnShow(SUBK);else mnDraw(SUBK);}")
# riordina: una funzione sola per il carrello vuoto e per lo storico
i=s.index("if(t.closest('#v3rep')){var pv=prevOrder();if(pv){");k=s.index("}return;}",i);x=s[i:k];body=x[len("if(t.closest('#v3rep')){var pv=prevOrder();if(pv){"):]
s=s[:i]+"if(t.closest('#v3rep')){var pv=prevOrder();if(pv)cAgain(pv);return;}"+s[k+len("}return;}"):]
r("function prevOrder(){","function cAgain(pv){"+body+"}\nfunction prevOrder(){")
r("var MESQ=0;function meLoad(){",open(H+'/mine.js').read()+"var MESQ=0;function meLoad(){")
open(A[1],'w',newline='').write(s)
s=open(A[2],newline='').read()
r(" if(p==='/api/me/points')return mePoints("," if(p==='/api/me/mine')return meMine(env,req,b,tt);\n if(p==='/api/me/points')return mePoints(")
r("async function mePoints(","""async function meMine(env,req,b,tt){const s=await meSess(env,req),mv=b.what==='movements';if(!s||!s.ft)return meJ({ok:false,reason:'expired'},401);if(!mv&&b.what!=='orders')return meJ({ok:false},400);
 const x=await taFive(env,'/site-mine',{token:s.ft,what:b.what,...(mv&&/^[0-9a-f-]{36}$/i.test(b.before||'')?{before:b.before}:{})},9000);if(x.j.error==='SESSION_EXPIRED')return meJ({ok:false,reason:'expired'},401);
 if(x.s!==200)return meJ({ok:false,reason:'off'},x.s===429?429:503);if(mv)return meJ({ok:true,member:x.j.member===true,movements:x.j.movements||[],next:x.j.next||null});
 // YouFive ha già detto che questi ordini sono suoi: qui si aggiungono i codici per riordinare e, per quelli aperti, la chiave per rispondere all'orario proposto.
 const l=(x.j.orders||[]).slice(0,30),c=l.filter(o=>o.from==='site').map(o=>o.code);let m=[];if(c.length)try{await soTable(env);m=(await env.DB.prepare('SELECT id,k,code,items,ts,status FROM site_orders WHERE test=?1 AND code IN ('+c.map((_,i)=>'?'+(i+2)).join(',')+')').bind(tt,...c).all()).results||[];}catch(e){}
 for(const o of l){if(o.from!=='site')continue;const at=Date.parse(o.placedAt),r=m.filter(z=>z.code===o.code&&Math.abs(z.ts-at)<6e5)[0];if(!r)continue;try{o.re=JSON.parse(r.items).map(z=>({id:z.k||z.id,q:z.q,p:z.p,b:z.n,n:z.n+(z.m||'')}));}catch(e){}if(r.status==='proposed'){o.id=r.id;o.k=r.k;}}
 return meJ({ok:true,orders:l});}
async function mePoints(""")
if 'simFive' in s:
    r("(site-pass|site-points|site-account|site-balance)$/","(site-pass|site-points|site-account|site-balance|site-mine)$/")
    r(" return null;};\nconst PG=(h)=>",open(H+'/sim.js').read()+" return null;};\nconst PG=(h)=>")
open(A[3],'w',newline='').write(s)
