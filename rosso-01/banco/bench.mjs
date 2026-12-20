// ROSSO-01 · banco di prova LOCALE e isolato. Worker in Miniflare con KV e D1 locali vuoti; nessuna rete in uscita:
// YouFive è uno stub locale oppure (opzione five) il server vero di YouFive avviato in locale su PostgreSQL di prova.
// Varianti: base = rosso-media 8890e30 (byte per byte) · cand = correzioni candidate ROSSO-01.
import {Miniflare,Response as MfResponse} from 'miniflare';
import {createServer} from 'node:http';
import {readFileSync} from 'node:fs';
const F={base:{w:'worker.js',v:'v3.js'},cand:{w:'worker.candidato.js',v:'v3.candidato.js'}};
export async function start({variant=process.env.VARIANT||'base',port=0,secret='chiave-finta-solo-locale-0000000000000000000000',passUrl='https://youfive.stub.invalid/api/public/site-pass',extra={},host='https://rossopizzeria.be',five=null}={}){
 const calls=[],quotes=[],blocked=[],stub={mode:'credited',points:122,queue:[],dropNext:false,quote:'ok'};
 const bindings={...(secret?{FIVE_SITE_PASS_SECRET:secret}:{}),...(passUrl?{FIVE_PASS_URL:passUrl}:{}),...extra};
 const mf=new Miniflare({modules:true,scriptPath:new URL('./'+F[variant].w,import.meta.url).pathname,compatibilityDate:'2026-08-01',kvNamespaces:['SITE'],d1Databases:['DB'],bindings,
  outboundService:async req=>{const u=new URL(req.url);
   if(u.hostname!=='youfive.stub.invalid'){blocked.push(u.hostname+u.pathname);return new MfResponse('blocked',{status:599});}
   const text=await req.text();let body={};try{body=JSON.parse(text);}catch{}
   if(u.pathname.endsWith('/site-pass-quote')){ // stima per il riepilogo (sola lettura)
    quotes.push({body,auth:(req.headers.get('authorization')||'').startsWith('Bearer ')});
    if(five){const r=await fetch(five+'/api/public/site-pass-quote',{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text});return new MfResponse(await r.text(),{status:r.status,headers:{'content-type':'application/json'}});}
    if(stub.quote==='hang'){await new Promise(r=>setTimeout(r,6000));}
    if(stub.quote==='503')return MfResponse.json({error:'SERVICE_UNAVAILABLE'},{status:503});
    if(stub.quote==='off')return MfResponse.json({available:false,points:0,valueMinor:0,validDays:30});
    const pts=Math.round(body.grossMinor*0.04);return MfResponse.json({available:true,points:pts,valueMinor:pts,validDays:30});}
   const rec={mode:stub.mode,auth:(req.headers.get('authorization')||'').startsWith('Bearer '),body,at:Date.now()};calls.push(rec);
   if(five){ // server vero di YouFive in locale (stesso gestore di /api/public/site-pass)
    const r=await fetch(five+'/api/public/site-pass',{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text});
    const out=await r.text();rec.status=r.status;rec.out=out;
    if(stub.dropNext){stub.dropNext=false;rec.dropped=true;return new MfResponse('',{status:502});} // YouFive ha risposto, ma la risposta si perde per strada
    return new MfResponse(out,{status:r.status,headers:{'content-type':'application/json'}});}
   const step=stub.queue.length?stub.queue.shift():{mode:stub.mode};rec.mode=step.mode;if(step.delay)await new Promise(r=>setTimeout(r,step.delay));
   if(step.mode==='503')return MfResponse.json({error:'SERVICE_UNAVAILABLE'},{status:503});
   if(step.mode==='401')return MfResponse.json({error:'UNAUTHENTICATED'},{status:401});
   if(step.mode==='hang'){await new Promise(r=>setTimeout(r,12000));return MfResponse.json({status:'credited',points:stub.points,code:'RP-LOCALE',emailSent:true,mail:'accepted'});}
   if(step.mode==='lost')return new MfResponse('',{status:502});
   const pending=step.mail==='pending';
   return MfResponse.json({status:step.mode,points:step.points??stub.points,code:'RP-LOCALE',emailSent:!pending&&step.mode!=='already'||!!step.sentNow,mail:pending?'pending':'accepted'});}});
 const call=(path,init,h=host)=>mf.dispatchFetch(h+path,init);
 const html=readFileSync(new URL('../sito/v3/t.html',import.meta.url));
 const server=createServer(async(q,s)=>{try{
  const u=new URL(q.url,'http://x');
  if(u.pathname==='/'||u.pathname==='/t.html'){s.writeHead(200,{'content-type':'text/html; charset=utf-8'});return s.end(html);}
  if(u.pathname==='/v3.js'){s.writeHead(200,{'content-type':'application/javascript; charset=utf-8'});return s.end(readFileSync(new URL('./'+F[variant].v,import.meta.url)));}
  const chunks=[];for await(const c of q)chunks.push(c);
  const r=await call(u.pathname+u.search,{method:q.method,headers:{'content-type':q.headers['content-type']||'application/json','cookie':q.headers.cookie||'','cf-connecting-ip':'203.0.113.'+(1+Math.floor(Math.random()*200))},body:['GET','HEAD'].includes(q.method)?undefined:Buffer.concat(chunks),redirect:'manual'});
  const h={};r.headers.forEach((v,k)=>{if(!['content-encoding','transfer-encoding','content-length'].includes(k))h[k]=v;});
  s.writeHead(r.status,h);s.end(Buffer.from(await r.arrayBuffer()));
 }catch(e){s.writeHead(500);s.end(String(e));}});
 await new Promise(r=>server.listen(port,'127.0.0.1',r));
 return {mf,call,calls,quotes,blocked,stub,variant,server,port:server.address().port,db:()=>mf.getD1Database('DB'),kv:()=>mf.getKVNamespace('SITE'),stop:async()=>{server.close();await mf.dispose();}};
}
if(import.meta.url==='file://'+process.argv[1]){const b=await start({variant:process.argv[3]||'base',port:Number(process.argv[2]||8788)});await (await b.kv()).put('prize_live','1');console.log('banco locale ('+b.variant+') su http://127.0.0.1:'+b.port);}
