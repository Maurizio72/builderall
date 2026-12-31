/* ===== N-23 (31/12/2026, Maurizio: «prendi anche questo e ci sono punti doppi»; «l'algoritmo deve scegliere le cose che si vendono meno»). Punti, mai sconti.
   Il doppio vale su un pezzo solo del prodotto proposto, solo per il cliente. Quanti punti sono lo dice YouFive, con la stessa stima del carrello.
   PD_LIVE resta falso finché YouFive non li assegna davvero: sul sito vero la banda non si può accendere, nemmeno dall'Office. ===== */
const PD_LIVE=false,PD_DAYS=30,PD_NEW=14,PD_MAIN='pz',PD_ALC=/bi[eè]re|\bbirr|\bbeers?\b|\bbier|\bvins?\b|\bvin[oi]\b|\bwines?\b|\bwijn|alcoo?l|spritz|cocktail|liquor|liqueur|likeur|prosecco|champagne/i;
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
async function pdPts(env,test,l){return (await Promise.all(l.map(async c=>{const q=await soQv(env,test,Math.round(c.p*100));return q.ok?{...c,x:q.points,e:q.eur}:null;}))).filter(Boolean);}
/* Quando YouFive manda il suo prodotto del giorno nel menu (campo «double», SPEC_PUNTI_DOPPI, PR 813) vale quello, e la scelta fatta qui non serve più. undefined = YouFive non ne parla; elenco vuoto = ne parla ma oggi niente. */
function pdFive(){const d=FVS.menu&&FVS.menu.double;if(d===undefined)return undefined;const c=d&&CATL.find(x=>x.id===FVS.map[d.itemId]);return c&&Number.isSafeInteger(d.points)&&d.points>0&&Number.isSafeInteger(d.times)&&d.times>=2&&d.times<=5?[{id:c.id,x:d.points,e:d.points/100,m:d.times}]:[];}
/* Per il carrello: al massimo tre, così se il primo è già dentro si passa al secondo. Senza la stima di YouFive non si promette niente. */
async function pdCart(env,u,ctx){const test=u.hostname.endsWith('workers.dev');if(!await pdOn(env,test))return SOJ({ok:true,on:false});await fvLoad(env,test,ctx);const y=pdFive();if(y!==undefined)return SOJ({ok:true,on:true,l:y});const l=await pdPts(env,test,pdRank(await pdDay(env,test,ctx),await pdExcl(env)).slice(0,3));return SOJ({ok:true,on:true,l:l.map(({id,x,e})=>({id,x,e}))});}
async function pdOffice(env,u,b,ctx){const test=u.hostname.endsWith('workers.dev'),can=test||PD_LIVE;if(b.set!==undefined){if(typeof b.set!=='boolean')return PZJ({ok:false,reason:'bad'},400);if(b.set&&!can)return PZJ({ok:false,reason:'lock'},409);await env.SITE.put('pd_on',b.set?'1':'0');}
 await fvLoad(env,test,ctx);let no=await pdExcl(env);if(b.no!==undefined||b.si!==undefined){const id=String(b.no!==undefined?b.no:b.si);if(!CATL.some(c=>c.id===id)&&!no.includes(id))return PZJ({ok:false,reason:'bad'},400);no=no.filter(x=>x!==id);if(b.no!==undefined)no.push(id);await env.SITE.put('pd_no',JSON.stringify(no.slice(-200)));}
 const v=await pdDay(env,test,ctx,true),r=pdRank(v,no),l=await pdPts(env,test,r.slice(0,1)),host=test?u.hostname:'rossopizzeria.be',s=t=>env.DB.prepare('SELECT COUNT(DISTINCT sid) n FROM ev WHERE host=?1 AND ts>?2 AND type=?3').bind(host,Date.now()-30*864e5,t).first().then(x=>x&&x.n||0).catch(()=>0);
 return PZJ({ok:true,can,test,on:b.set!==undefined?b.set:(await env.SITE.get('pd_on'))==='1'&&can,top:l[0]||r[0]||null,next:r.slice(1,3),no:no.map(id=>({id,n:(CATL.find(c=>c.id===id)||{n:id}).n})),v:await s('plus_view'),a:await s('plus_add')});}

