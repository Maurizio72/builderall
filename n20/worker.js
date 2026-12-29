/* N-19 (29/12/2026): chi risponde dall'Office. La persona entra una volta su quel telefono con la sua email YouFive e un codice; nome e permesso li dà
   YouFive ogni volta. «chi_need» = 1: prenotazioni, comande e conti si toccano solo da entrati. Sul sito di prova nasce acceso, sul vero spento. */
const CH_DAYS=30;let CH_READY=false;
async function chTable(env){if(CH_READY)return;await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_me (h TEXT PRIMARY KEY,ft TEXT,ts INTEGER,exp INTEGER)').run();CH_READY=true;}
const chNeed=async(env,tt)=>{const v=await env.SITE.get('chi_need'+tt);return v===null||v===undefined?tt===1:v==='1';};
const chTok=req=>{const m=/(?:^|;\s*)roc=([0-9a-f]{64})(?:;|$)/.exec(req.headers.get('cookie')||'');return m?m[1]:null;};
async function chSess(env,req){const t=chTok(req);if(!t)return null;await chTable(env);const x=await env.DB.prepare('SELECT ft FROM office_me WHERE h=?1 AND exp>?2').bind(await pzSha('ch'+t),Date.now()).first();return x&&/^[0-9a-f]{64}$/.test(x.ft||'')?x.ft:null;}
const chDrop=async(env,req)=>{const t=chTok(req);if(t){await chTable(env);await env.DB.prepare('DELETE FROM office_me WHERE h=?1').bind(await pzSha('ch'+t)).run();}};
const chJ=(o,cookie)=>{const h={'content-type':'application/json; charset=utf-8','cache-control':'no-store','x-content-type-options':'nosniff'};if(cookie!==undefined)h['set-cookie']='roc='+cookie+'; Path=/; HttpOnly; Secure; SameSite=Strict; Max-Age='+(cookie?CH_DAYS*86400:0);return new Response(JSON.stringify(o),{headers:h});};
async function chOffice(req,env,u,b,role,ip){const tt=u.hostname.endsWith('workers.dev')?1:0,op=String(b.op||'me');
 const view=async(ft,cookie)=>{const need=await chNeed(env,tt);if(!ft)return chJ({ok:true,in:false,need},cookie);const r=await taFive(env,'/site-room',{action:'who',as:ft});if(r.s===200)return chJ({ok:true,in:true,name:String(r.j.name||'').slice(0,40),can:r.j.can===true,need},cookie);
  if(r.j&&r.j.error==='SESSION_EXPIRED'){await chDrop(env,req);return chJ({ok:true,in:false,need},'');}return chJ({ok:false,reason:'net',need});};
 if(op==='me')return view(await chSess(env,req));
 if(role==='analyst')return chJ({ok:false,reason:'sola_lettura'});
 if(op==='set'){if(role!=='admin')return chJ({ok:false,reason:'forbidden'});await env.SITE.put('chi_need'+tt,b.on===true?'1':'0');return view(await chSess(env,req));}
 if(op==='out'){const ft=await chSess(env,req);if(ft)await taFive(env,'/site-points',{action:'end',token:ft});await chDrop(env,req);return view(null,'');}
 const email=String(b.email||'').trim().toLowerCase();if(email.length>200||!/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]{2,}$/.test(email))return chJ({ok:false,reason:'ch_mail'});
 if(!await pzRate(env,'ch_',(await pzSha('ch'+ip+pzDay())).slice(0,16),30,900))return chJ({ok:false,reason:'ch_wait'});
 if(op==='start'){if(!await pzRate(env,'cm_',(await pzSha('cm'+email)).slice(0,24),3,900))return chJ({ok:false,reason:'ch_wait'});
  const x=await taFive(env,'/site-points',{action:'start',email,language:b.lang==='it'?'it':'fr'});return x.s===200&&x.j.sent===true?chJ({ok:true}):chJ({ok:false,reason:x.j&&x.j.error==='CODE_WAIT'?'ch_wait':'net'});}
 if(op==='verify'){const code=String(b.code||'');if(!/^\d{6}$/.test(code))return chJ({ok:false,reason:'ch_code'});const v=await taFive(env,'/site-points',{action:'verify',email,code});
  if(v.s!==200||!/^[0-9a-f]{64}$/.test(v.j.token||''))return chJ({ok:false,reason:v.j&&v.j.error==='CODE_WRONG'?'ch_code':v.j&&v.j.error==='CODE_EXPIRED'?'ch_late':'net'});
  await chDrop(env,req);await chTable(env);const t=meHex(32),now=Date.now();await env.DB.prepare('INSERT INTO office_me(h,ft,ts,exp) VALUES(?1,?2,?3,?4)').bind(await pzSha('ch'+t),v.j.token,now,now+CH_DAYS*864e5).run();await env.DB.prepare('DELETE FROM office_me WHERE exp<?1').bind(now).run();return view(v.j.token,t);}
 return chJ({ok:false,reason:'bad'});}
