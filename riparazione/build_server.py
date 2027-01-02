# Riparazione degli 8 clienti (2/1/2027). PREPARATA, NON ESEGUITA. Uso: build_server.py src dst, sopra presi/ (sito vero)
# Aggiunge una sola strada, del titolare: /api/banco/ripara8. Senza «via:"INVIA"» è la prova a secco: legge e basta.
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("if(u.pathname==='/api/banco/sotira'){","if(u.pathname==='/api/banco/ripara8'){if(role!=='admin')return PZJ({ok:false,reason:'forbidden'},403);return PZJ(await ripara8(env,b,u.hostname.endsWith('workers.dev')?1:0));}\nif(u.pathname==='/api/banco/sotira'){")
r("async function soPass(env,id,test){","""/* Otto ordini a cui il sito aveva annunciato i punti senza darli (trovati il 2/1/2027): elenco fisso, mai altri.
   Chiede a YouFive il Pass dalla strada di sempre: la chiave nasce dall'ordine, quindi ripetere non ne crea un secondo.
   `late` dice a YouFive di scrivere l'email di scuse invece dell'invito di sempre. Si ferma al primo errore. */
const RI_C=['R1017','R1019','R1020','R1027','R1030','R1031','R1034','R1037'];
async function ripara8(env,b,test){if(test)return {ok:false,reason:'solo_vero'};await soTable(env);
 const leggi=async()=>(await env.DB.prepare("SELECT id,code,day,status,an,cks,email,pts,pass,sub,total FROM site_orders WHERE test=0 AND code IN ("+RI_C.map((x,i)=>'?'+(i+1)).join()+") ORDER BY code").bind(...RI_C).all()).results||[];
 const R=await leggi();if(R.length!==8||new Set(R.map(o=>o.code)).size!==8)return {ok:false,reason:'non_otto',n:R.length};
 const st=o=>/^(sent|credited|already):/.test(o.pass||'')?'gia_fatto':o.status!=='done'||o.an||!o.email||o.cks&&o.cks!=='collected'?'da_guardare':(o.pts===2&&o.pass==='none:0')||(o.pts===1&&(!o.pass||/^(none|err):/.test(o.pass)))?'da_fare':'da_guardare';
 const righe=()=>R.map(o=>({codice:o.code,stato:st(o),punti:Number((o.pass||'').split(':')[1])||0,prodotti:Math.round(Number(o.sub!=null?o.sub:o.total||0)*100),esito:/^(sent|credited|already|none|err)/.exec(o.pass||'')?.[0]||''}));
 if(R.some(o=>st(o)==='da_guardare'))return {ok:false,reason:'da_guardare',righe:righe()};
 const url=(env.FIVE_PASS_URL||'https://five-staging-git-astra-centralization-c01-mauriziopilloni-4341.vercel.app/api/public/site-pass').replace(/\\/site-pass$/,'/site-pass-quote');
 if(b.via!=='INVIA'){const L=righe();for(const x of L)if(x.stato==='da_fare')try{const r=await fetch(url,{method:'POST',signal:AbortSignal.timeout(4000),headers:{authorization:'Bearer '+env.FIVE_SITE_PASS_SECRET,'content-type':'application/json'},body:JSON.stringify({grossMinor:x.prodotti})}),j=await r.json();if(r.ok&&Number.isSafeInteger(j.points))x.punti=j.points;}catch(e){}return {ok:true,secco:true,righe:L};}
 for(const o of R){if(st(o)!=='da_fare')continue;
  await env.DB.prepare("UPDATE site_orders SET pts=1,ptsts=?1,pass=NULL WHERE id=?2 AND test=0 AND status='done' AND COALESCE(pass,'') NOT GLOB '[sca]*:*'").bind(Date.now(),o.id).run();
  const p=await soPass(env,o.id,0,o.day);if(!/^(sent|credited|already):/.test(p||'')){await env.DB.prepare("UPDATE site_orders SET pts=2,pass='none:0' WHERE id=?1 AND test=0 AND (pass IS NULL OR pass LIKE 'err:%')").bind(o.id).run();return {ok:false,reason:'fermata',codice:o.code,esito:String(p||'')};}}
 R.splice(0,8,...await leggi());return {ok:true,secco:false,righe:righe()};}
async function soPass(env,id,test,late){""")
r(",door:true,...(ses?",",door:true,...(late?{late}:{}),...(ses?")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
