// Banco di prova del sito, prima in n30e/prove (I-36, 31/12/2026).
// ROSSO-01 · banco di prova LOCALE e isolato. Worker in Miniflare con KV e D1 locali vuoti; nessuna rete in uscita:
// YouFive è uno stub locale oppure (opzione five) il server vero di YouFive avviato in locale su PostgreSQL di prova.
// Varianti: base = rosso-media 8890e30 (byte per byte) · cand = correzioni candidate ROSSO-01.
import {Miniflare,Response as MfResponse} from 'miniflare';
import {createServer} from 'node:http';
import {readFileSync} from 'node:fs';
/* Quale server e quale pagina prova ogni variante: versioni.json. Una versione nuova si aggiunge lì, una riga. */
const F=JSON.parse(readFileSync(new URL('./versioni.json',import.meta.url),'utf8'));
const HWs=(...a)=>({closed:!a.length,shifts:a.map(x=>({open:x.slice(0,5),close:x.slice(6)}))}),HWK=Object.fromEntries(['monday','tuesday','wednesday','thursday','friday','saturday','sunday'].map((d,i)=>[d,i===0||i===6?HWs('18:00-22:00'):HWs('12:00-14:00','18:00-22:00')]));
export async function start({variant=process.env.VARIANT||'base',port=0,secret='chiave-finta-solo-locale-0000000000000000000000',passUrl='https://youfive.stub.invalid/api/public/site-pass',extra={},host='https://rossopizzeria.be',five=null,cap=false}={}){
 const calls=[],quotes=[],blocked=[],codes=[],balances=[],stub={mode:'credited',points:122,queue:[],dropNext:false,quote:'ok'};
 const bindings={...(secret?{FIVE_SITE_PASS_SECRET:secret}:{}),...(passUrl?{FIVE_PASS_URL:passUrl}:{}),...extra};
 const OPZ={modules:true,scriptPath:process.env.WK||new URL('./worker.'+variant+'.js',import.meta.url).pathname,compatibilityDate:'2026-08-01',kvNamespaces:['SITE'],d1Databases:['DB'],bindings,
  outboundService:async req=>{const u=new URL(req.url);
   if(u.hostname==='googleads.googleapis.com'&&typeof stub.gads==='function'){const r=stub.gads(JSON.parse(await req.text()).query);return r?MfResponse.json({results:r}):MfResponse.json({error:{}},{status:500});}
   if(u.hostname==='searchconsole.googleapis.com'&&stub.gsc)return MfResponse.json({rows:stub.gsc});
   if(u.hostname==='raw.githubusercontent.com'&&stub.raw)return stub.raw(u,req);
   if(u.hostname==='rupload.facebook.com'&&stub.fb)return stub.fb(u,req,'');
   if(u.hostname==='graph.facebook.com'&&stub.fb)return stub.fb(u,req,await req.text());
   if(u.hostname==='graph.facebook.com'&&typeof stub.meta==='function'){const r=stub.meta(u);return r?MfResponse.json({data:r}):MfResponse.json({error:{message:'x'}},{status:400});}
   if(u.hostname==='googleads.googleapis.com'&&stub.gads){stub.gadsN=(stub.gadsN||0)+1;stub.gadsBody=await req.text();return stub.gads==='ko'?MfResponse.json({error:{message:'x'}},{status:403}):MfResponse.json({results:stub.gads});}
   if(u.hostname==='graph.facebook.com'&&stub.meta){stub.metaN=(stub.metaN||0)+1;stub.metaUrl=u;return stub.meta==='ko'?MfResponse.json({error:{message:'x'}},{status:400}):MfResponse.json({data:stub.meta});}
   if(u.hostname!=='youfive.stub.invalid'){blocked.push(u.hostname+u.pathname);return new MfResponse('blocked',{status:599});}
   const text=await req.text();let body={};try{body=JSON.parse(text);}catch{}
   if(stub.tutto){if(stub.tutto==='giu')return new MfResponse('',{status:503});if(stub.senza&&u.pathname.endsWith(stub.senza))return MfResponse.json({},{status:404});const r=await fetch(stub.tutto+u.pathname,{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text}),o=await r.text();calls.push({path:u.pathname.split('/').pop(),body,status:r.status,out:o});return new MfResponse(o,{status:r.status,headers:{'content-type':'application/json'}});}
   if(five&&stub.vero&&/\/site-(pass|pass-quote|points|account|balance)$/.test(u.pathname)){const r=await fetch(five+u.pathname,{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text}),o=await r.text();calls.push({path:u.pathname.split('/').pop(),body,status:r.status,out:o});return new MfResponse(o,{status:r.status,headers:{'content-type':'application/json'}});}
   if(stub.n06&&/\/site-(item|menu|order)$/.test(u.pathname)){(stub.n06log||(stub.n06log=[])).push([u.pathname.split('/').pop(),body]);if(stub.n06==='giu')return new MfResponse('',{status:503});if(stub.nocheck&&body.action==='check')return new MfResponse('',{status:503});const r=await fetch(stub.n06+u.pathname,{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text});return new MfResponse(await r.text(),{status:r.status,headers:{'content-type':'application/json'}});}
   if(stub.ordini&&/\/site-order(-sync)?$/.test(u.pathname)){if(stub.ordini==='giu')return new MfResponse('',{status:503});if(typeof stub.ordini==='string'){const r=await fetch(stub.ordini+u.pathname,{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text});return new MfResponse(await r.text(),{status:r.status,headers:{'content-type':'application/json'}});}
    const O=stub.oo||(stub.oo=new Map());if(u.pathname.endsWith('/site-order')){if(!O.has(body.id))O.set(body.id,{status:'pending',rev:1});return MfResponse.json({received:true,repeated:false,rev:1});}
    return MfResponse.json({ready:true,missing:[],orders:body.orders.map(x=>{const o=O.get(x.id);if(o&&x.change){o.status=x.change.status;o.rev++;}return o?{id:x.id,status:o.status,rev:o.rev,time:null}:null;}).filter(Boolean)});}
   if(u.pathname.endsWith('/site-login-code')){codes.push({body,auth:(req.headers.get('authorization')||'').startsWith('Bearer ')});if(stub.code==='503')return MfResponse.json({error:'SERVICE_UNAVAILABLE'},{status:503});return MfResponse.json({sent:true});}
   if(u.pathname.endsWith('/site-profile')){(stub.profLog||(stub.profLog=[])).push(body);if(!stub.prof||stub.prof==='giu')return new MfResponse('',{status:503});const r=stub.prof(body);return MfResponse.json(r,{status:r.error?(r.error==='INVALID_REQUEST'?400:409):200});}
   if(u.pathname.endsWith('/site-network')){if(!stub.net||stub.net==='giu')return new MfResponse('',{status:503});const r=stub.net(body);return MfResponse.json(r,{status:r.error?409:200});}
   if(u.pathname.endsWith('/site-prize')){if(!stub.prize||stub.prize==='giu')return new MfResponse('',{status:503});const r=stub.prize(body);return MfResponse.json(r,{status:r.error?409:200});}
   if(stub.sala&&/\/site-(room|table)$/.test(u.pathname)){const r=await fetch(stub.sala+u.pathname,{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text});return new MfResponse(await r.text(),{status:r.status,headers:{'content-type':'application/json'}});}
   if(u.pathname.endsWith('/site-app')){(stub.appLog||(stub.appLog=[])).push(body);if(!stub.app||stub.app==='giu')return new MfResponse('',{status:503});if(typeof stub.app==='string'){const r=await fetch(stub.app+u.pathname,{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text});return new MfResponse(await r.text(),{status:r.status,headers:{'content-type':'application/json'}});}const r=stub.app(body);return MfResponse.json(r,{status:r.error?409:200});}
   if(u.pathname.endsWith('/site-qr')){if(!stub.qr||stub.qr==='giu')return new MfResponse('',{status:503});const r=stub.qr(body);return MfResponse.json(r,{status:r.error?409:200});}
   if(u.pathname.endsWith('/site-mine')){(stub.mineLog||(stub.mineLog=[])).push(body);if(stub.mine==='giu')return new MfResponse('',{status:503});const r=typeof stub.mine==='function'?stub.mine(body):{orders:[]};return MfResponse.json(r,{status:r.error?409:200});}
   if(u.pathname.endsWith('/site-balance')){balances.push({body,auth:(req.headers.get('authorization')||'').startsWith('Bearer ')});if(stub.balance==='503')return MfResponse.json({error:'SERVICE_UNAVAILABLE'},{status:503});return MfResponse.json(stub.bal||{member:true,points:1240,valueMinor:1240,pendingPoints:0,pendingValueMinor:0});}
   if(u.pathname.endsWith('/site-pass-quote')){ // stima per il riepilogo (sola lettura)
    quotes.push({body,auth:(req.headers.get('authorization')||'').startsWith('Bearer ')});
    if(five){const r=await fetch(five+'/api/public/site-pass-quote',{method:'POST',headers:{authorization:req.headers.get('authorization')||'','content-type':'application/json'},body:text});return new MfResponse(await r.text(),{status:r.status,headers:{'content-type':'application/json'}});}
    if(stub.quote==='hang'){await new Promise(r=>setTimeout(r,6000));}
    if(stub.quote==='503')return MfResponse.json({error:'SERVICE_UNAVAILABLE'},{status:503});
    if(stub.quote==='off')return MfResponse.json({available:false,points:0,valueMinor:0,validDays:30});
    const pts=Math.round(body.grossMinor*0.04);return MfResponse.json({available:true,points:pts,valueMinor:pts,validDays:30});}
   if(u.pathname.endsWith('/site-reservation')){const B=stub.bk||(stub.bk=[]);if(body.action==='create'){const x={id:'r'+B.length,k:body.key,at:new Date(body.day+'T'+body.time+':00+01:00').toISOString(),name:body.name,phone:body.phone,guests:body.guests,status:'pending',note:body.note,event:body.kind==='event',site:true,tables:[],day:body.day,time:body.time,kind:body.kind};B.push(x);return MfResponse.json({status:'pending',day:x.day,time:x.time,guests:x.guests,kind:x.kind});}const x=B.find(z=>z.k===body.key);if(!x)return MfResponse.json({error:'RESERVATION_NOT_FOUND'},{status:404});if(body.action==='cancel')x.status='cancelled';return MfResponse.json({status:x.status,day:x.day,time:x.time,guests:x.guests,kind:x.kind});}
   if(u.pathname.endsWith('/site-room')&&body.action==='cashLetter'){if(stub.bustaVecchia&&(body.outs||body.noOpen))return MfResponse.json({error:'INVALID_REQUEST'},{status:400});if(stub.bustaKo)return MfResponse.json({error:'X'},{status:503});(stub.buste||(stub.buste=[])).push(body);return MfResponse.json({received:true,repeated:false});}
   if(u.pathname.endsWith('/site-room')&&body.action==='cashOpen'){if(stub.bustaVecchia)return MfResponse.json({error:'INVALID_REQUEST'},{status:400});if(stub.bustaKo)return MfResponse.json({error:'X'},{status:503});(stub.aperture||(stub.aperture=[])).push(body);return MfResponse.json({received:true,repeated:false});}
   if(u.pathname.endsWith('/site-room')&&body.action==='who'&&stub.who)return MfResponse.json({name:stub.who,can:false});
   if(u.pathname.endsWith('/site-room')&&body.action==='onShift'){if(stub.turno==='giu')return MfResponse.json({error:'X'},{status:500});return MfResponse.json({people:(stub.turno===undefined?['Prova Prova']:stub.turno).map(name=>({name,since:new Date().toISOString()}))});}
   if(u.pathname.endsWith('/site-room')&&body.action==='bookingTimes')return MfResponse.json({days:Array.from({length:30},(_,i)=>({day:new Date(Date.now()+i*864e5).toISOString().slice(0,10),times:['12:00','12:15','12:30','12:45','13:00','13:15','13:30','18:00','18:15','18:30','18:45','19:00','19:15','19:30','19:45','20:00','20:15','20:30','20:45','21:00','21:15','21:30']}))});if(u.pathname.endsWith('/site-room')&&body.action==='bookingAdd'){const B=stub.bk||(stub.bk=[]);B.push({id:'t'+B.length+'x',k:'t',at:new Date(body.day+'T'+body.time+':00+01:00').toISOString(),name:body.name,phone:body.phone,guests:body.guests,status:'confirmed',note:body.note,event:false,site:false,tables:[]});return MfResponse.json({id:'t'});}if(u.pathname.endsWith('/site-room')&&(body.action==='room'||body.action==='booking')){const B=stub.bk||(stub.bk=[]);if(body.action==='booking'){const x=B.find(z=>z.id===body.reservationId);x.status=body.status;return MfResponse.json({id:x.id,status:x.status});}const T=[1,2,3,4,5,6].map(n=>({id:'t'+n,number:String(n),room:'Sala',room_id:'s1',table_number:String(n),position_x:80+((n-1)%3)*180,position_y:80+Math.floor((n-1)/3)*180,shape:'square',width:90,height:90,rotation:0,note:'',capacity:2,hasQr:true,session:null}));return MfResponse.json({today:{closedMinor:0,sessions:0},closed:stub.closed||[],bookings:B,tables:T,rooms:[{id:'s1',name:'Sala'}],items:[]});}
   if(u.pathname.endsWith('/site-pause')){const Z=stub.pz||(stub.pz={o:null,d:null}),D={'1h':36e5,'2h':72e5,'1d':864e5};if(stub.pause==='503')return MfResponse.json({error:'SERVICE_UNAVAILABLE'},{status:503});if(stub.pause409)return MfResponse.json({error:stub.pause409},{status:409});const U=x=>x?new Date(x+':00+01:00').toISOString():null;if(body.duration==='until'){const t=U(body.at);Z[body.scope==='orders'?'o':'d']=t;if(body.delivery)Z.d=t;}else if(body.duration==='plan')Z.plan=[...(Z.plan||[]),{id:crypto.randomUUID(),scope:body.scope,from:U(body.from),until:U(body.until)}];else if(body.duration==='unplan')Z.plan=(Z.plan||[]).filter(p=>p.id!==body.planId);else if(body.action==='set')Z[body.scope==='orders'?'o':'d']=body.duration==='resume'?null:body.duration==='indefinite'?'9999-12-31T00:00:00.000Z':new Date(Date.now()+D[body.duration]).toISOString();return MfResponse.json({ordersPausedUntil:Z.o,deliveryPausedUntil:Z.d,...(Z.old?{}:{plan:Z.plan||[]}),openingHours:stub.hw===undefined?HWK:stub.hw,specialHours:stub.hs||[]});}
   if(u.pathname.endsWith('/site-menu')){stub.menuCalls=(stub.menuCalls||0)+1;if(stub.menu==='503')return MfResponse.json({error:'SERVICE_UNAVAILABLE'},{status:503});if(stub.menu)return MfResponse.json(stub.menu);return MfResponse.json({error:'MENU_NOT_FOUND'},{status:404});}
   if(u.pathname.endsWith('/site-menu-image')){stub.fotoCalls=(stub.fotoCalls||0)+1;return MfResponse.json({jpeg:stub.foto||null});}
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
   return MfResponse.json({status:step.mode,points:step.points??stub.points,code:'RP-LOCALE',emailSent:!pending&&step.mode!=='already'||!!step.sentNow,mail:pending?'pending':'accepted'});}};const mf=new Miniflare(OPZ);
 const call=(path,init,h=host)=>mf.dispatchFetch(h+path,init);
 // Le prove nate prima del tetto mettono molti ordini sullo stesso orario: lavorano senza tetto (so_cap=0); la prova del tetto passa cap:true.
 if(!cap)await (await mf.getKVNamespace('SITE')).put('so_cap','0');
 const html=readFileSync(new URL('./casa.html',import.meta.url));
 const server=createServer(async(q,s)=>{try{
  const u=new URL(q.url,'http://x');
  if(u.pathname==='/'||u.pathname==='/t.html'){s.writeHead(200,{'content-type':'text/html; charset=utf-8'});return s.end(html);}
  if(u.pathname==='/v2.js'){s.writeHead(200,{'content-type':'application/javascript; charset=utf-8'});return s.end(readFileSync(new URL('../wk/v2.js',import.meta.url)));}
  if(u.pathname==='/v3.js'){s.writeHead(200,{'content-type':'application/javascript; charset=utf-8'});return s.end(readFileSync(process.env.V3||new URL('./v3.'+variant+'.js',import.meta.url)));}
  const chunks=[];for await(const c of q)chunks.push(c);
  const r=await call(u.pathname+u.search,{method:q.method,headers:{'content-type':q.headers['content-type']||'application/json','cookie':q.headers.cookie||'','cf-connecting-ip':'203.0.113.'+(1+Math.floor(Math.random()*200))},body:['GET','HEAD'].includes(q.method)?undefined:Buffer.concat(chunks),redirect:'manual'});
  const h={};r.headers.forEach((v,k)=>{if(!['content-encoding','transfer-encoding','content-length'].includes(k))h[k]=v;});
  const sc=r.headers.getSetCookie?.()||[];if(sc.length)h['set-cookie']=sc.map(z=>z.replace(/; Secure/i,''));/* il banco è in http */
  s.writeHead(r.status,h);s.end(Buffer.from(await r.arrayBuffer()));
 }catch(e){s.writeHead(500);s.end(String(e));}});
 await new Promise(r=>server.listen(port,'127.0.0.1',r));
 return {freddo:()=>mf.setOptions(OPZ),mf,call,calls,quotes,blocked,codes,balances,stub,variant,server,port:server.address().port,db:()=>mf.getD1Database('DB'),kv:()=>mf.getKVNamespace('SITE'),stop:async()=>{server.close();await mf.dispose();}};
}
if(import.meta.url==='file://'+process.argv[1]){const b=await start({variant:process.argv[3]||'base',port:Number(process.argv[2]||8788)});await (await b.kv()).put('prize_live','1');console.log('banco locale ('+b.variant+') su http://127.0.0.1:'+b.port);}
