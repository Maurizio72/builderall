/* «Concluso» (2/1/2027, Maurizio): ogni chiusura o apertura è un fatto. Torna = verde da solo. Non torna = rosso finché il titolare scrive cosa si è deciso;
   poi resta giallo per sempre nello storico. Ogni gesto è una riga in più: niente si corregge e niente si cancella. Le cifre della cassa non si toccano. */
let KF_OK=false;
async function kfTable(env){if(KF_OK)return;await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_done (n INTEGER PRIMARY KEY AUTOINCREMENT,test INTEGER NOT NULL,id TEXT NOT NULL,op TEXT NOT NULL,ts INTEGER NOT NULL,who TEXT,w TEXT)').run();KF_OK=true;}
const kfSys=x=>x.sys&&x.sys.site?kxTot(x.sys):0;
/* le stesse tre righe dell'esito che legge chi chiude */
const kfDiff=x=>x.no===2?{c:0,k:x.pos-x.tk,m:Math.max(0,kfSys(x)-x.tc-x.tk)}:{c:x.dr+kxPaid(x.pay)-x.fl-x.tc,k:x.pos-x.tk,m:Math.max(0,kfSys(x)-x.tc-x.tk)},kfFine=x=>{const d=kfDiff(x);return !x.no&&!d.c&&!d.k&&!d.m;},koDif=x=>x.no||!x.left?0:x.fl-x.left.e;
/* vale l'ultimo conto del giorno: chi riconta riparte da un fatto nuovo */
const kfLast=l=>{const s=new Set();return l.filter(x=>!s.has(x.day)&&s.add(x.day));};
async function kfMarks(env,test){const m=new Map();for(const r of (await env.DB.prepare('SELECT id,op,ts,who,w FROM office_done WHERE test=?1 ORDER BY n').bind(test).all()).results||[])m.set(r.id,r);return m;}
/* v verde · g giallo · r rosso. La «busta controllata» di prima del 2/1 con una differenza vale come conclusa. */
const kfState=(fine,mark,chk)=>fine?{s:'v'}:mark?mark.op==='done'?{s:'g',ts:mark.ts,who:mark.who||'',w:mark.w||''}:{s:'r',re:mark.ts}:chk?{s:'g',ts:chk,who:'',w:''}:{s:'r'};
async function kfMonths(env,test,M,from){const q=async t=>((await env.DB.prepare('SELECT * FROM '+t+' WHERE test=?1 AND day>=?2 ORDER BY ts DESC LIMIT 1200').bind(test,from).all()).results||[]),o={},day={},rk={v:0,g:1,r:2};
 const put=(d,s,l)=>{day[d]=rk[s]>rk[day[d]||'v']?s:day[d]||'v';const m=o[d.slice(0,7)]=o[d.slice(0,7)]||{m:d.slice(0,7),v:0,g:0,r:0,less:0,more:0};for(const x of l)if(x<0)m.less-=x;else m.more+=x;};
 for(const r of kfLast((await q('office_cash')).map(kxRow))){const d=kfDiff(r);put(r.day,kfState(kfFine(r),M.get(r.id),r.chk).s,[d.c,d.k]);}
 for(const r of kfLast((await q('office_open')).map(koRow))){const d=koDif(r);put(r.day,kfState(!d,M.get(r.id),0).s,[d]);}
 for(const d in day)o[d.slice(0,7)][day[d]]++;return Object.values(o).sort((a,b)=>a.m<b.m?1:-1);}
/* Solo il titolare. Due telefoni insieme: la prima decisione resta, la seconda la legge. */
async function kfDo(env,test,b,role,who,now){const bad=x=>({ok:false,reason:x});if(role!=='admin')return bad('forbidden');await kfTable(env);const id=String(b.id),g=t=>env.DB.prepare('SELECT * FROM '+t+' WHERE id=?1 AND test=?2').bind(id,test).first(),c=await g('office_cash'),a=c?null:await g('office_open');if(!c&&!a)return bad('nf');
 const x=c?kxRow(c):koRow(a),l=await env.DB.prepare('SELECT id FROM '+(c?'office_cash':'office_open')+' WHERE test=?1 AND day=?2 ORDER BY ts DESC LIMIT 1').bind(test,x.day).first();if(!l||l.id!==id)return bad('vecchia');
 const st=async()=>kfState(c?kfFine(x):!koDif(x),(await kfMarks(env,test)).get(id),c?x.chk:0),s=await st();if(s.s==='v')return bad('torna');
 const w=pzClean(b.w,120);if(b.op==='done'){if(s.s==='g')return {ok:true,fin:s,gia:true};if(w.length<3)return bad('decisione');}else if(s.s!=='g')return {ok:true,fin:s};
 /* il controllo sta anche dentro la scrittura: due tocchi insieme fanno una riga sola */
 await env.DB.prepare("INSERT INTO office_done (test,id,op,ts,who,w) SELECT ?1,?2,?3,?4,?5,?6 WHERE COALESCE((SELECT op FROM office_done WHERE test=?1 AND id=?2 ORDER BY n DESC LIMIT 1),?7)<>?3").bind(test,id,b.op,now,who,b.op==='done'?w:'',c&&x.chk?'done':'undone').run();
 return {ok:true,fin:await st()};}
