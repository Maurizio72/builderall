# «Prendi i punti» anche dopo l'ordine (2/1/2027). Uso: build_server.py src dst, sopra fasce/
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("if(u.pathname==='/api/order/known')return soKnown(req,env,u);","if(u.pathname==='/api/order/known')return soKnown(req,env,u);if(u.pathname==='/api/order/points')return soPunti(req,env,u);")
# riconosciuto anche chi ha già ricevuto punti dal solo cellulare
r("AND pts=1 AND status='done' AND (pass LIKE 'sent:%' OR pass LIKE 'credited:%')","AND status='done' AND (pts=1 AND pass LIKE 'sent:%' OR pts IN (1,2) AND pass LIKE 'credited:%')")
r("async function soKnown(req,env,u){",r"""/* Il cliente tocca «Prendili» dopo l'ordine: numero e chiave dell'ordine, email già scritta o scritta adesso. Porta `pts` a 1 una volta sola, entro sette giorni; ordine rifiutato, annullato o non consegnato: niente. A ordine già finito il Pass parte subito dalla strada di sempre (soPass), che ne lascia uno solo. */
const PK_D=7*864e5,PK_NO="status NOT IN ('refused','cancelled') AND an IS NULL AND COALESCE(cks,'')<>'not_delivered'";
async function soPunti(req,env,u){if(req.method!=='POST')return SOJ({ok:false},405);const og=req.headers.get('origin');if(og&&og!==u.origin)return SOJ({ok:false},403);let b;try{const t=await req.text();if(t.length>400)return SOJ({ok:false},413);b=JSON.parse(t)||{};}catch(e){return SOJ({ok:false},400);}
 const id=String(b.id||'').slice(0,40),k=String(b.k||'').slice(0,40),test=u.hostname.endsWith('workers.dev')?1:0,em=String(b.email||'').trim().toLowerCase();if(!id||!k)return SOJ({ok:false,reason:'nf'},404);
 if(!await pzRate(env,'tk_',(await pzSha('tk'+(req.headers.get('cf-connecting-ip')||'x')+pzDay())).slice(0,16),12,900))return SOJ({ok:false,reason:'rate'},429);await soTable(env);
 const leggi=()=>env.DB.prepare("SELECT status,mode,email,pts,pass,CASE WHEN "+PK_NO+" THEN 1 ELSE 0 END buono FROM site_orders WHERE id=?1 AND k=?2 AND test=?3 AND ts>?4").bind(id,k,test,Date.now()-PK_D).first();
 let o=await leggi();if(!o||o.mode==='table')return SOJ({ok:false,reason:'late'});if(!o.buono)return SOJ({ok:false,reason:'no'});
 if((o.pts!==1||/^none:/.test(o.pass||''))&&!/^(credited|sent|already):/.test(o.pass||'')){if(!o.email&&(!/^[^@\s]+@[^@\s]+\.[a-z]{2,}$/.test(em)||em.length>120))return SOJ({ok:false,reason:'email'});
  await env.DB.prepare("UPDATE site_orders SET pts=1,ptsts=?1,email=CASE WHEN COALESCE(email,'')='' THEN ?2 ELSE email END,pass=CASE WHEN pass LIKE 'none:%' THEN NULL ELSE pass END WHERE id=?3 AND k=?4 AND test=?5 AND (COALESCE(pts,0)<>1 OR pass LIKE 'none:%') AND COALESCE(pass,'') NOT LIKE 'credited:%' AND "+PK_NO).bind(Date.now(),em,id,k,test).run();}
 if(o.status==='done')await soPass(env,id,test);o=await leggi();return SOJ({ok:!!o&&!/^none:/.test(o.pass||'')&&(o.pts===1||/^credited:/.test(o.pass||'')),pe:o&&o.status==='done'?ptEnd(o.pass,test):null});}
async function soKnown(req,env,u){""")
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
