/* Arrivi senza cookie (2/1/2027, scheda 55): quante volte la pagina del cliente viene aperta. Solo giorno, provenienza e numero:
   niente cookie, indirizzo, impronta del telefono, orario o codice della persona. Parte dopo la risposta; se fallisce il cliente non lo sa.
   «interno» = si torna alla pagina da un'altra pagina nostra: contato a parte, non è un arrivo. «_da» = momento di accensione, per non confrontare mezza giornata con una intera. */
const AR_BOT=/bot|crawl|spider|slurp|preview|lighthouse|headless|facebookexternalhit|facebookcatalog|meta-external|inspectiontool|googleother|google-|mediapartners|python|curl|wget|axios|okhttp|go-http|java\/|node|scrapy|monitor|uptime|pingdom|semrush|ahrefs|^whatsapp\/|embedly|validator|feed|fetch/i;
const AR_OWN=/^accounts\.google\./;
function arSrc(req,u){const q=u.searchParams;let ref='';try{ref=new URL(req.headers.get('referer')||'').hostname;}catch(e){}if(ref===u.hostname||AR_OWN.test(ref))return 'interno';
 const c=ofChannel({src:(q.get('utm_source')||'').slice(0,60),um:(q.get('utm_medium')||'').slice(0,40),gcl:q.get('gclid')||q.get('gbraid')||q.get('wbraid')?1:0,ref:ref.slice(0,60)});
 return /^Facebook/.test(c)?(c==='Facebook Ads'?'facebook_ads':'facebook'):/^Instagram/.test(c)?(c==='Instagram Ads'?'instagram_ads':'instagram'):/^Google/.test(c)?(c==='Google Ads'?'google_ads':'google'):/^Diretto/.test(c)?'diretto':'altro';}
/* Una persona che apre la pagina: GET, pagina intera, niente robot dichiarati, anteprime o caricamenti in anticipo. */
function arOk(req){const h=k=>req.headers.get(k)||'',ua=h('user-agent'),d=h('sec-fetch-dest');return req.method==='GET'&&/^Mozilla\//.test(ua)&&!AR_BOT.test(ua)&&!(req.cf&&req.cf.verifiedBotCategory)&&(!d||d==='document')&&!/prefetch|prerender|preview/i.test(h('sec-purpose')+h('purpose')+h('x-purpose')+h('x-moz'));}
let AR_T=0;
async function arTable(env){if(AR_T)return;await env.DB.prepare('CREATE TABLE IF NOT EXISTS site_arrivals(day TEXT NOT NULL,test INTEGER NOT NULL,src TEXT NOT NULL,n INTEGER NOT NULL,PRIMARY KEY(day,test,src))').run();AR_T=1;}
function arCount(req,env,u,ctx,test){try{if(!env.DB||!arOk(req))return;const s=arSrc(req,u),t=Date.now();
 const p=(async()=>{await arTable(env);const P='INSERT INTO site_arrivals(day,test,src,n) ';await env.DB.batch([env.DB.prepare(P+"SELECT ?1,?2,'_da',?3 WHERE NOT EXISTS(SELECT 1 FROM site_arrivals WHERE test=?2 AND src='_da')").bind(pzDay(t),test?1:0,t),env.DB.prepare(P+'VALUES(?1,?2,?3,1) ON CONFLICT(day,test,src) DO UPDATE SET n=n+1').bind(pzDay(t),test?1:0,s)]);})().catch(()=>{});
 if(ctx&&ctx.waitUntil)ctx.waitUntil(p);}catch(e){}}
/* Per l'Office. Arrivi e accettati contano la stessa cosa: le aperture della pagina, dal momento di accensione, senza i passaggi interni. */
async function arRead(env,h,days){const no={since:null},test=h.endsWith('workers.dev')?1:0,f=days[0],l=days[days.length-1],A=(s,...q)=>env.DB.prepare(s).bind(...q).all().then(r=>r.results||[]);
 let d;try{d=(await A("SELECT day,n FROM site_arrivals WHERE test=?1 AND src='_da' LIMIT 1",test))[0];}catch(e){return no;}if(!d||l<d.day)return {since:d?d.day:null};
 const [a,s]=await Promise.all([A("SELECT day,src,n FROM site_arrivals WHERE test=?1 AND day BETWEEN ?2 AND ?3 AND src NOT IN ('_da','interno')",test,f,l),A("SELECT day,CASE WHEN ch IN ('Facebook Ads','Instagram Ads') THEN 'fb' WHEN ch='Google Ads' THEN 'gg' ELSE '' END c,COUNT(*) n FROM sess WHERE host=?1 AND path='/' AND day BETWEEN ?2 AND ?3 AND ts>=?4 AND COALESCE(ref,'')<>'interno' GROUP BY day,c",h,f,l,d.n).catch(e=>{if(/no such table/.test(String(e)))return [];throw e;})]);
 const ix=new Map(days.map((x,i)=>[x,i])),z=()=>days.map(x=>x<d.day?null:0),arr=z(),acc=z(),fb={ar:0,ac:0},gg={ar:0,ac:0};
 for(const r of a){arr[ix.get(r.day)]+=r.n;if(/^(facebook|instagram)_ads$/.test(r.src))fb.ar+=r.n;if(r.src==='google_ads')gg.ar+=r.n;}for(const r of s){acc[ix.get(r.day)]+=r.n;if(r.c)(r.c==='fb'?fb:gg).ac+=r.n;}
 const t=x=>x.reduce((p,q)=>p+(q||0),0),na=arr.map((x,i)=>x==null?null:Math.max(0,x-acc[i]));return {since:d.day,na,n:t(arr),ac:t(acc),no:t(na),fb,gg};}
