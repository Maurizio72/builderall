/* ===== N-23 · offerta del momento nel carrello (Maurizio, 31/12/2026: 17:24 «prendi anche questo», 17:26 «le cose che si vendono meno», 20:33 i prodotti scorrono e chi aggiunge quello su cui si fermano ne riceve il valore in punti, 20:39 tre al giorno in tutto il locale).
   Punti, mai sconti. NON è un sorteggio: il prodotto lo decide la classifica dei meno venduti ed è lo stesso per tutti quel giorno. Un pezzo solo, un premio per ordine (o l'offerta o il tiramisù), una volta al giorno per cliente.
   PD_LIVE resta falso finché YouFive non assegna davvero i punti e l'avvocato non ha letto le regole: sul sito vero non si può accendere, nemmeno dall'Office. ===== */
const PD_LIVE=false,PD_DAYS=30,PD_NEW=14,PD_MAIN='pz',PD_ALC=/bi[eè]re|\bbirr|\bbeers?\b|\bbier|\bvins?\b|\bvin[oi]\b|\bwines?\b|\bwijn|alcoo?l|spritz|cocktail|liquor|liqueur|likeur|prosecco|champagne/i;
/* 1 punto = 1 centesimo: il valore del prodotto in punti. */
const pdVal=p=>Math.round(p*100),PD_MAX=20,PD_ALIVE="(o.id IS NULL AND p.ts>?3 OR o.status NOT IN ('refused','cancelled'))";
let PDM={k:'',t:0,v:null};
const pdOn=async(env,test)=>(test||PD_LIVE)&&(await env.SITE.get('pd_on',{cacheTtl:30}))==='1';
/* La classifica del giorno: si fa una volta sola, alla prima richiesta, e resta quella fino a domani. */
async function pdDay(env,test,ctx,fresh){await fvLoad(env,test,ctx);const day=pzDay(Date.now()),k=day+(test?1:0);if(!fresh&&PDM.k===k&&Date.now()-PDM.t<60000)return PDM.v;
 let v=null;try{v=JSON.parse(await env.SITE.get('pd_day')||'null');}catch(e){}
 if(!v||v.day!==day){const now=Date.now(),n={};await soTable(env);
  for(const r of (await env.DB.prepare('SELECT items FROM site_orders WHERE test=?1 AND ts>?2 AND status IN '+SO_OKS+' LIMIT 5000').bind(test?1:0,now-PD_DAYS*864e5).all()).results||[])try{for(const i of JSON.parse(r.items||'[]')){const id=String(i.id||'').split('~')[0];if(id)n[id]=(n[id]||0)+(Number(i.q)||0);}}catch(e){}
  /* da quando una voce è nel menu: le voci della prima lettura sono già vecchie */
  let seen=null;try{seen=JSON.parse(await env.SITE.get('pd_seen')||'null');}catch(e){}const first=!seen;seen=seen||{};let ch=first;for(const c of CATL)if(seen[c.id]==null){seen[c.id]=first?0:now;ch=true;}if(ch)await env.SITE.put('pd_seen',JSON.stringify(seen));
  v={day,n,young:Object.keys(seen).filter(i=>now-seen[i]<PD_NEW*864e5)};await env.SITE.put('pd_day',JSON.stringify(v));}
 PDM={k,t:Date.now(),v};return v;}
const pdExcl=async env=>{try{const a=JSON.parse(await env.SITE.get('pd_no')||'[]');return Array.isArray(a)?a.map(String):[];}catch(e){return [];}};
/* Meno venduto per primo; a parità il più caro. Mai la categoria principale, mai alcolici, mai voci nuove o escluse. CATL contiene solo ciò che si può ordinare adesso. */
function pdRank(v,no){const txt=new Map();if(FVS.menu)for(const i of FVS.menu.items||[])txt.set(FVS.map[i.id],i.name+' '+(i.description||''));
 return CATL.filter(c=>c.c!==PD_MAIN&&c.c!=='vi'&&c.c!=='ck'&&c.p>0&&!PD_ALC.test(c.n+' '+(txt.get(c.id)||''))&&!v.young.includes(c.id)&&!no.includes(c.id)).map(c=>({id:c.id,n:c.n,p:c.p,q:v.n[c.id]||0})).sort((a,b)=>a.q-b.q||b.p-a.p||(a.id<b.id?-1:1));}
const pdCap=async env=>{const n=parseInt(await env.SITE.get('pd_cap',{cacheTtl:30}));return n>=1&&n<=PD_MAX?n:3;};
async function pdTab(env){await soTable(env);await env.DB.prepare('CREATE TABLE IF NOT EXISTS site_plus(oid TEXT PRIMARY KEY,test INTEGER,day TEXT,item TEXT,n TEXT,pts INTEGER,who TEXT,ts INTEGER)').run();}
/* Presi oggi: gli ordini rifiutati o annullati liberano il posto; un posto preso da un ordine mai scritto si libera dopo due minuti. */
const pdUsed=async(env,tt)=>{await pdTab(env);return (await env.DB.prepare('SELECT COUNT(*) n FROM site_plus p LEFT JOIN site_orders o ON o.id=p.oid WHERE p.test=?1 AND p.day=?2 AND '+PD_ALIVE).bind(tt,pzDay(Date.now()),Date.now()-12e4).first()).n;};
async function pdList(env,test,ctx){await fvLoad(env,test,ctx);const y=pdFive();return y!==undefined?y:pdRank(await pdDay(env,test,ctx),await pdExcl(env)).slice(0,3).map(c=>({id:c.id,x:pdVal(c.p)}));}
/* Il posto si prende con un comando solo, prima di scrivere l'ordine: due ordini insieme non superano mai il numero del giorno. Il cliente è un'impronta che cambia ogni giorno, mai il numero. */
async function pdTake(env,test,ctx,id,oid,items,phone){const tt=test?1:0;if(!await pdOn(env,test)||!items.some(i=>i.id===id))return null;const l=(await pdList(env,test,ctx)).find(x=>x.id===id),c=CATL.find(x=>x.id===id);if(!l||!c)return null;await pdTab(env);const day=pzDay(Date.now()),who=await pzSha('plus'+day+soPh(phone));
 const q=await env.DB.prepare('INSERT INTO site_plus(oid,test,day,item,n,pts,who,ts) SELECT ?4,?1,?2,?5,?6,?7,?8,?9 WHERE (SELECT COUNT(*) FROM site_plus p LEFT JOIN site_orders o ON o.id=p.oid WHERE p.test=?1 AND p.day=?2 AND '+PD_ALIVE+')<?10 AND NOT EXISTS(SELECT 1 FROM site_plus p LEFT JOIN site_orders o ON o.id=p.oid WHERE p.test=?1 AND p.day=?2 AND p.who=?8 AND '+PD_ALIVE+')').bind(tt,day,Date.now()-12e4,oid,id,c.n,l.x,who,Date.now(),await pdCap(env)).run();return q.meta.changes?{n:c.n,x:l.x}:null;}
const pdDrop=(env,oid)=>env.DB.prepare('DELETE FROM site_plus WHERE oid=?1').bind(oid).run().catch(()=>{});
const pdOf=async(env,test,oid)=>test||PD_LIVE?env.DB.prepare('SELECT n,pts x FROM site_plus WHERE oid=?1').bind(oid).first().catch(()=>null):null;
/* Quando YouFive manda il suo prodotto del giorno nel menu (campo «double», SPEC_PUNTI_DOPPI, PR 813) vale quello, e la scelta fatta qui non serve più. undefined = YouFive non ne parla; elenco vuoto = ne parla ma oggi niente. */
function pdFive(){const d=FVS.menu&&FVS.menu.double;if(d===undefined)return undefined;const c=d&&CATL.find(x=>x.id===FVS.map[d.itemId]);return c&&Number.isSafeInteger(d.points)&&d.points>0&&Number.isSafeInteger(d.times)&&d.times>=2&&d.times<=5?[{id:c.id,x:d.points,e:d.points/100,m:d.times}]:[];}
/* Per il carrello: al massimo tre, così se il primo è già dentro si passa al secondo. left = quante offerte restano oggi, vero: finite, la banda propone il prodotto senza premio. t = oggi c'è anche il tiramisù in regalo, e chi prende l'offerta non vi partecipa. */
async function pdCart(env,u,ctx){const test=u.hostname.endsWith('workers.dev');if(!await pdOn(env,test))return SOJ({ok:true,on:false});const l=await pdList(env,test,ctx),left=Math.max(0,await pdCap(env)-await pdUsed(env,test?1:0));return SOJ({ok:true,on:true,left,t:(await soPrize(env,test)).left>0,l});}
async function pdOffice(env,u,b,ctx){const test=u.hostname.endsWith('workers.dev'),can=test||PD_LIVE;if(b.set!==undefined){if(typeof b.set!=='boolean')return PZJ({ok:false,reason:'bad'},400);if(b.set&&!can)return PZJ({ok:false,reason:'lock'},409);await env.SITE.put('pd_on',b.set?'1':'0');}
 if(b.cap!==undefined){if(!Number.isInteger(b.cap)||b.cap<1||b.cap>PD_MAX)return PZJ({ok:false,reason:'bad'},400);await env.SITE.put('pd_cap',String(b.cap));}
 await fvLoad(env,test,ctx);let no=await pdExcl(env);if(b.no!==undefined||b.si!==undefined){const id=String(b.no!==undefined?b.no:b.si);if(!CATL.some(c=>c.id===id)&&!no.includes(id))return PZJ({ok:false,reason:'bad'},400);no=no.filter(x=>x!==id);if(b.no!==undefined)no.push(id);await env.SITE.put('pd_no',JSON.stringify(no.slice(-200)));}
 const r=pdRank(await pdDay(env,test,ctx,true),no),host=test?u.hostname:'rossopizzeria.be',s=t=>env.DB.prepare('SELECT COUNT(DISTINCT sid) n FROM ev WHERE host=?1 AND ts>?2 AND type=?3').bind(host,Date.now()-30*864e5,t).first().then(x=>x&&x.n||0).catch(()=>0);
 return PZJ({ok:true,can,test,on:b.set!==undefined?b.set:(await env.SITE.get('pd_on'))==='1'&&can,cap:b.cap!==undefined?b.cap:await pdCap(env),max:PD_MAX,used:can?await pdUsed(env,test?1:0):0,top:r[0]?{...r[0],x:pdVal(r[0].p)}:null,next:r.slice(1,3),no:no.map(id=>({id,n:(CATL.find(c=>c.id===id)||{n:id}).n})),v:await s('plus_view'),a:await s('plus_add')});}

