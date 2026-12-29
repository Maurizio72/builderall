/* Chiusura di cassa (29/12/2026, Maurizio): chi chiude conta cassetto e POS e li confronta con la cassa del locale. Ogni salvataggio è una riga nuova:
   una correzione non cancella il conto di prima. Le cifre di sito e sala le legge il server, non il telefono. Importi in centesimi. */
let KX_OK=false;
async function kxTable(env){if(KX_OK)return;await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_cash (id TEXT PRIMARY KEY,test INTEGER,day TEXT,ts INTEGER,who TEXT,ver INTEGER,fl INTEGER,dr INTEGER,pos INTEGER,tc INTEGER,tk INTEGER,sys TEXT,note TEXT)').run();KX_OK=true;}
/* La giornata di cassa finisce alle 5 del mattino: chi chiude dopo mezzanotte chiude ancora la sera di prima. */
const kxDay=t=>pzDay(t-5*3600000);
async function kxSys(env,test,now){const day=kxDay(now),o={site:{cash:0,card:0,n:0},room:null,open:0};
 const rows=(await env.DB.prepare("SELECT status,pay,total,hist,day,mode FROM site_orders WHERE test=?1 AND ts>?2 AND mode<>'table'").bind(test,now-5*86400000).all()).results||[];
 for(const r of rows){if(r.status!=='done'){if(r.day===day&&!['cancelled','refused'].includes(r.status))o.open++;continue;}let h=[];try{h=JSON.parse(r.hist||'[]');}catch(e){}const d=h.filter(x=>x&&x[0]==='done').pop();if(!d||kxDay(Number(d[1]))!==day)continue;o.site[r.pay==='card'?'card':'cash']+=Math.round((Number(r.total)||0)*100);o.site.n++;}
 /* YouFive dà i tavoli chiusi dalla mezzanotte: prima delle 5 la sera è già passata e il dato non c'è, quindi non si scrive zero. */
 if(pzDay(now)===day){const r=await taFive(env,'/site-room',{action:'room'},6000);if(r.s===200&&Array.isArray(r.j.closed)){o.room={cash:0,card:0,n:0};for(const c of r.j.closed){const m=Number(c.totalMinor)||0;if(m<=0||kxDay(Date.parse(c.closedAt))!==day)continue;o.room[c.paymentMethod==='card'?'card':'cash']+=m;o.room.n++;}}}
 return o;}
const kxRow=r=>{let y={};try{y=JSON.parse(r.sys||'{}');}catch(e){}return {id:r.id,day:r.day,ts:r.ts,who:r.who,ver:r.ver===1,fl:r.fl,dr:r.dr,pos:r.pos,tc:r.tc,tk:r.tk,sys:y,note:r.note||''};};
async function kxOffice(env,u,b,role,req){const test=u.hostname.endsWith('workers.dev')?1:0,now=Date.now(),day=kxDay(now);if(role==='analyst')return SOJ({ok:false,reason:'sola_lettura'},403);await kxTable(env);await soTable(env);
 const all=async(q,...v)=>((await env.DB.prepare(q).bind(...v).all()).results||[]);
 let me='';const ft=await chSess(env,req);if(ft){const r=await taFive(env,'/site-room',{action:'who',as:ft},6000);if(r.s===200)me=pzClean(r.j.name,40);}
 if(b.op==='save'){const id=String(b.id||'');if(!/^[0-9a-f]{24}$/.test(id))return SOJ({ok:false,reason:'bad'});
  const V=['fl','dr','pos','tc','tk'].map(k=>b[k]);if(!V.every(x=>Number.isInteger(x)&&x>=0&&x<=10000000))return SOJ({ok:false,reason:'num'});
  const old=(await all('SELECT * FROM office_cash WHERE id=?1 AND test=?2',id,test))[0];if(old)return SOJ({ok:true,row:kxRow(old)});
  if(b.day!==day)return SOJ({ok:false,reason:'day'});const who=me||pzClean(b.who,40);if(who.length<2)return SOJ({ok:false,reason:'who'});
  const sys=await kxSys(env,test,now),[fl,dr,pos,tc,tk]=V,note=pzClean(b.note,300),tot=sys.site.cash+sys.site.card+(sys.room?sys.room.cash+sys.room.card:0);
  if((dr-fl!==tc||pos!==tk||tc+tk<tot)&&note.length<3)return SOJ({ok:false,reason:'note',sys});
  await env.DB.prepare('INSERT OR IGNORE INTO office_cash (id,test,day,ts,who,ver,fl,dr,pos,tc,tk,sys,note) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13)').bind(id,test,day,now,who,me?1:0,fl,dr,pos,tc,tk,JSON.stringify(sys),note).run();
  return SOJ({ok:true,row:kxRow((await all('SELECT * FROM office_cash WHERE id=?1 AND test=?2',id,test))[0])});}
 const list=await all('SELECT * FROM office_cash WHERE test=?1 AND day>=?2 ORDER BY ts DESC LIMIT 120',test,role==='admin'?kxDay(now-35*86400000):day);
 const last=(await all('SELECT fl FROM office_cash WHERE test=?1 ORDER BY ts DESC LIMIT 1',test))[0],names=await all('SELECT who,MAX(ts) t FROM office_cash WHERE test=?1 AND ts>?2 GROUP BY who ORDER BY t DESC LIMIT 6',test,now-60*86400000);
 return SOJ({ok:true,day,sys:await kxSys(env,test,now),rows:list.map(kxRow),fl:last?last.fl:null,names:names.map(x=>x.who),me});}
