# Aggiunge al solo sito di prova uno YouFive FINTO per gli articoli: il menu si legge da quello vero (sola lettura), lo stato resta nell'archivio della prova. Uso: src dst
import sys
s=open(sys.argv[1]).read()
def rr(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
rr(" if(!ok){const q=/"," if(PR_DB&&/\\/api\\/public\\/site-(item|menu)$/.test(p))return simItem(u,p,o);\n if(!ok){const q=/")
rr("let PR_DB=null;","""let PR_DB=null;
/* Articoli FINTI (N-06): togli, pausa e riattiva cambiano solo questa prova; il locale vero non cambia. «Fino a domani» qui è sempre le 11:00 del giorno dopo. */
const simItem=async(u,p,o)=>{const J=(x,s)=>new Response(JSON.stringify(x),{status:s||200,headers:{'content-type':'application/json'}}),r=await globalThis.fetch(u.href.replace(/site-item$/,'site-menu'),{...o,body:'{}'});if(!r.ok)return r;
 const m=await r.json(),all=m.items.map(i=>[i,false]).concat((m.tableItems||[]).map(i=>[i,true])),T=JSON.parse(await kvG('sim_items')||'{"n":0,"s":{}}'),rev=m.revision*1000+T.n%1000,now=Date.now(),day=n=>new Date(now+n*864e5).toLocaleDateString('sv-SE',{timeZone:'Europe/Brussels'}),at=(d,h)=>{const g=Date.parse(d+'T'+h+':00Z'),z=new Date(g).toLocaleTimeString('sv-SE',{timeZone:'Europe/Brussels',hour:'2-digit',minute:'2-digit'}).split(':'),k=h.split(':');return g-(((+z[0]-+k[0]+24)%24)*60+(+z[1]-+k[1]))*6e4;};
 const st=id=>{const x=T.s[id];return !x||(x.state==='paused'&&x.until&&Date.parse(x.until)<=now)?{id,state:'available',manual:false,until:null}:{id,...x};},on=i=>st(i.id).state==='available';
 if(/site-menu$/.test(p))return J({...m,revision:rev,items:m.items.filter(on),...(m.tableItems?{tableItems:m.tableItems.filter(on)}:{})});
 const b=JSON.parse(o.body);if(b.action==='list')return J({pauseReady:true,revision:rev,items:all.map(([i,t])=>({...st(i.id),name:i.name,category:i.category,priceMinor:i.priceMinor,tableOnly:t}))});
 if(b.action==='check')return J({revision:rev,unavailable:b.itemIds.flatMap(id=>{const f=all.find(x=>x[0].id===id);return f&&on(f[0])?[]:[{id,name:f?f[0].name:''}];})});
 if(!all.some(x=>x[0].id===b.itemId))return J({error:'ITEM_NOT_FOUND'},404);let v=null;if(b.command==='hide')v={state:'hidden',manual:false,until:null};else if(b.command==='pause'){const e=b.until==='manual'?0:b.until==='tomorrow'?at(day(1),'11:00'):at(day(0),b.until);if(e&&e<=now)return J({error:'ITEM_PAUSE_PAST'},409);v={state:'paused',manual:!e,until:e?new Date(e).toISOString():null};}
 if(v)T.s[b.itemId]=v;else delete T.s[b.itemId];T.n++;await kvS('sim_items',JSON.stringify(T));return J({revision:m.revision*1000+T.n%1000,item:st(b.itemId)});};
""")
open(sys.argv[2],'w').write(s)
