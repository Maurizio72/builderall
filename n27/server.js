/* Chiusura di cassa (29/12/2026, Maurizio): chi chiude conta cassetto e POS e li confronta con la cassa del locale. Ogni salvataggio è una riga nuova:
   una correzione non cancella il conto di prima. Le cifre di sito e sala le legge il server, non il telefono. Importi in centesimi. */
let KX_OK=false;
async function kxTable(env){if(KX_OK)return;await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_cash (id TEXT PRIMARY KEY,test INTEGER,day TEXT,ts INTEGER,who TEXT,ver INTEGER,fl INTEGER,dr INTEGER,pos INTEGER,tc INTEGER,tk INTEGER,sys TEXT,note TEXT)').run();
 for(const c of ['pz TEXT','via TEXT','code TEXT','pay TEXT','snt INTEGER','chk INTEGER'])try{await env.DB.prepare('ALTER TABLE office_cash ADD COLUMN '+c).run();}catch(e){}
 await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_sign (id TEXT PRIMARY KEY,test INTEGER,day TEXT,ts INTEGER,who TEXT,via TEXT)').run();
 await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_open (id TEXT PRIMARY KEY,test INTEGER,day TEXT,ts INTEGER,who TEXT,via TEXT,fl INTEGER,pz TEXT)').run();KX_OK=true;}
/* Chi conta scrive quanti pezzi ha per taglio (e le monete in euro): il totale lo fa il server. */
const KX_N=[100,50,20,10,5],KX_ID=/^[0-9a-f]{24}$/;
function kxPz(p){if(!p||typeof p!=='object'||Array.isArray(p))return null;const o={};let t=0;for(const n of KX_N){const q=p[n]===undefined?0:p[n];if(!Number.isInteger(q)||q<0||q>999)return null;o[n]=q;t+=q*n*100;}const m=p.m===undefined?0:p.m;if(!Number.isInteger(m)||m<0||m>1000000)return null;o.m=m;return {t:t+m,o};}
/* La firma vale per la giornata di cassa. «turno» = il nome viene dal QR turni di YouFive; «mano» = scritto dal dipendente. */
const kxSign=async(env,test,sg,day)=>KX_ID.test(String(sg||''))?await env.DB.prepare('SELECT id,who,via,ts FROM office_sign WHERE id=?1 AND test=?2 AND day=?3').bind(sg,test,day).first():null;
async function kxWho(env,test,sg){if(!KX_ID.test(String(sg||'')))return '';try{await kxTable(env);const x=await kxSign(env,test,sg,kxDay(Date.now()));return x?x.who.split(' ')[0]:'';}catch(e){return '';}}
async function kxShift(env){const r=await taFive(env,'/site-room',{action:'onShift'},5000);return r.s===200&&Array.isArray(r.j.people)?[...new Set(r.j.people.map(x=>pzClean(x&&x.name,40)).filter(x=>x.length>1))]:[];}
/* La giornata di cassa finisce alle 5 del mattino: chi chiude dopo mezzanotte chiude ancora la sera di prima. */
const kxDay=t=>pzDay(t-5*3600000);
async function kxSys(env,test,now){const day=kxDay(now),o={site:{cash:0,card:0,n:0},room:null,open:0};
 const rows=(await env.DB.prepare("SELECT status,pay,total,hist,day,mode FROM site_orders WHERE test=?1 AND ts>?2 AND mode<>'table'").bind(test,now-5*86400000).all()).results||[];
 for(const r of rows){if(r.status!=='done'){if(r.day===day&&!['cancelled','refused'].includes(r.status))o.open++;continue;}let h=[];try{h=JSON.parse(r.hist||'[]');}catch(e){}const d=h.filter(x=>x&&x[0]==='done').pop();if(!d||kxDay(Number(d[1]))!==day)continue;o.site[r.pay==='card'?'card':'cash']+=Math.round((Number(r.total)||0)*100);o.site.n++;}
 /* YouFive dà i tavoli chiusi dalla mezzanotte: prima delle 5 la sera è già passata e il dato non c'è, quindi non si scrive zero. */
 if(pzDay(now)===day){const r=await taFive(env,'/site-room',{action:'room'},6000);if(r.s===200&&Array.isArray(r.j.closed)){o.room={cash:0,card:0,n:0};for(const c of r.j.closed){const m=Number(c.totalMinor)||0;if(m<=0||kxDay(Date.parse(c.closedAt))!==day)continue;o.room[c.paymentMethod==='card'?'card':'cash']+=m;o.room.n++;}}}
 return o;}
const kxJ=x=>{try{return JSON.parse(x||'null');}catch(e){return null;}},kxRow=r=>({id:r.id,day:r.day,ts:r.ts,who:r.who,via:r.via||'mano',fl:r.fl,dr:r.dr,pos:r.pos,tc:r.tc,tk:r.tk,sys:kxJ(r.sys)||{},note:r.note||'',pz:kxJ(r.pz),pay:kxJ(r.pay)||[],code:r.code||'',chk:r.chk||0}),kxPaid=l=>l.reduce((a,x)=>a+x.a,0),kxTot=y=>y.site.cash+y.site.card+(y.room?y.room.cash+y.room.card:0);
/* Paghe prese dal cassetto: nome e importo, al massimo sei. */
const kxPay=p=>{if(p===undefined)return [];if(!Array.isArray(p)||p.length>6)return null;const o=[];for(const x of p){const n=pzClean(x&&x.n,40);if(n.length<2||!Number.isInteger(x.a)||x.a<1||x.a>10000000)return null;o.push({n,a:x.a});}return o;};
/* Il codice da scrivere sulla busta: giorno, mese e tre lettere che non si confondono. Una busta al giorno: se il conto si rifà, il codice resta quello. */
async function kxCode(env,test,day){const x=await env.DB.prepare('SELECT code FROM office_cash WHERE test=?1 AND day=?2 AND code IS NOT NULL LIMIT 1').bind(test,day).first();if(x)return x.code;const A='ABCDEFGHJKLMNPRSTUVXYZ';return day.slice(8)+'-'+day.slice(5,7)+'-'+[...crypto.getRandomValues(new Uint8Array(3))].map(v=>A[v%A.length]).join('');}
/* La busta arriva al titolare anche come notifica di YouFive. Se YouFive non risponde riprova il lavoro di ogni minuto, venti volte; nell'Office c'è comunque. */
async function kxSend(env,r){const x=kxRow(r),p=kxPaid(x.pay),a=await env.DB.prepare('SELECT 1 k FROM office_cash WHERE test=?1 AND day=?2 AND ts<?3 LIMIT 1').bind(r.test,r.day,r.ts).first();
 const f=await taFive(env,'/site-room',{action:'cashLetter',id:x.id,code:x.code,who:x.who||'Office',again:!!a,cashMinor:Math.max(0,x.dr-x.fl),cardMinor:x.pos,paidMinor:p,diffMinor:x.dr+p-x.fl-x.tc+x.pos-x.tk,unbilledMinor:Math.max(0,kxTot(x.sys)-x.tc-x.tk)},6000);
 await env.DB.prepare('UPDATE office_cash SET snt=CASE WHEN ?2=1 THEN 1 ELSE COALESCE(snt,0)-1 END WHERE id=?1').bind(x.id,f.s===200?1:0).run();}
async function kxFlush(env){try{const L=(await env.DB.prepare('SELECT * FROM office_cash WHERE code IS NOT NULL AND COALESCE(snt,0)<=0 AND COALESCE(snt,0)>-20 AND ts>?1 ORDER BY ts LIMIT 3').bind(Date.now()-864e5).all()).results||[];for(const r of L)await kxSend(env,r);}catch(e){/* la tabella nasce alla prima chiusura */}}
async function kxOffice(env,u,b,role,req){const test=u.hostname.endsWith('workers.dev')?1:0,now=Date.now(),day=kxDay(now),bad=x=>SOJ({ok:false,reason:x});if(role==='analyst')return SOJ({ok:false,reason:'sola_lettura'},403);await kxTable(env);await soTable(env);
 const all=async(q,...v)=>((await env.DB.prepare(q).bind(...v).all()).results||[]),one=async(q,...v)=>(await all(q,...v))[0]||null,id=String(b.id||'');
 if(b.op==='chi')return SOJ({ok:true,day,sign:await kxSign(env,test,b.sg,day),people:await kxShift(env),names:(await all('SELECT who,MAX(ts) t FROM office_sign WHERE test=?1 AND ts>?2 GROUP BY who ORDER BY t DESC LIMIT 6',test,now-30*86400000)).map(x=>x.who)});
 if(['sign','open','save','check'].includes(b.op)&&!KX_ID.test(id))return bad('bad');
 if(b.op==='sign'){const who=pzClean(b.who,40);if(who.length<2)return bad('who');const via=b.turno===true&&(await kxShift(env)).includes(who)?'turno':'mano';if(via==='mano'&&!/\S \S/.test(who))return bad('cogn');
  await env.DB.prepare('INSERT OR IGNORE INTO office_sign (id,test,day,ts,who,via) VALUES (?1,?2,?3,?4,?5,?6)').bind(id,test,day,now,who,via).run();return SOJ({ok:true,sign:await kxSign(env,test,id,day)});}
 /* Il dipendente firma sempre; il titolare entra col suo PIN e basta quello. */
 const sg=await kxSign(env,test,b.sg,day),who=sg?sg.who:'',via=sg?sg.via:'pin';if(['open','save'].includes(b.op)){if(!sg&&role!=='admin')return bad('firma');if(b.day!==day)return bad('day');}
 if(b.op==='open'){const p=kxPz(b.pz);if(!p)return bad('num');await env.DB.prepare('INSERT OR IGNORE INTO office_open (id,test,day,ts,who,via,fl,pz) VALUES (?1,?2,?3,?4,?5,?6,?7,?8)').bind(id,test,day,now,who,via,p.t,JSON.stringify(p.o)).run();return SOJ({ok:true,open:await one('SELECT day,ts,who,via,fl,pz FROM office_open WHERE id=?1 AND test=?2',id,test)});}
 const op=await one('SELECT day,ts,who,via,fl,pz FROM office_open WHERE test=?1 AND day=?2 ORDER BY ts DESC LIMIT 1',test,day);
 if(b.op==='save'){const old=await one('SELECT * FROM office_cash WHERE id=?1 AND test=?2',id,test);if(old)return SOJ({ok:true,row:kxRow(old)});
  const p=kxPz(b.pz),pay=kxPay(b.pay),fl=op?op.fl:b.fl,V=[fl,b.pos,b.tc,b.tk];if(!p||!pay||!V.every(x=>Number.isInteger(x)&&x>=0&&x<=10000000))return bad('num');
  const sys=await kxSys(env,test,now),[,pos,tc,tk]=V,dr=p.t,note=pzClean(b.note,300),tot=kxTot(sys);
  if((dr+kxPaid(pay)-fl!==tc||pos!==tk||tc+tk<tot)&&note.length<3)return SOJ({ok:false,reason:'note',sys});
  await env.DB.prepare('INSERT OR IGNORE INTO office_cash (id,test,day,ts,who,ver,fl,dr,pos,tc,tk,sys,note,pz,via,pay,code) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12,?13,?14,?15,?16,?17)').bind(id,test,day,now,who,via==='turno'?1:0,fl,dr,pos,tc,tk,JSON.stringify(sys),note,JSON.stringify(p.o),via,JSON.stringify(pay),await kxCode(env,test,day)).run();
  const nw=await one('SELECT * FROM office_cash WHERE id=?1 AND test=?2',id,test);try{await kxSend(env,nw);}catch(e){}return SOJ({ok:true,row:kxRow(nw)});}
 if(b.op==='check'){if(role!=='admin')return bad('forbidden');await env.DB.prepare('UPDATE office_cash SET chk=COALESCE(chk,?3) WHERE id=?1 AND test=?2').bind(id,test,now).run();return SOJ({ok:true});}
 const from=role==='admin'?kxDay(now-35*86400000):day,L=t=>all('SELECT * FROM '+t+' WHERE test=?1 AND day>=?2 ORDER BY ts DESC LIMIT 200',test,from);
 return SOJ({ok:true,day,sys:await kxSys(env,test,now),open:op,rows:(await L('office_cash')).map(kxRow),...(role==='admin'?{signs:(await L('office_sign')).map(x=>({day:x.day,ts:x.ts,who:x.who,via:x.via})),opens:(await L('office_open')).map(x=>({day:x.day,ts:x.ts,who:x.who,via:x.via,fl:x.fl}))}:{})});}
