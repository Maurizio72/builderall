/* Le regole stanno in YouFive e le cambia solo il titolare entrato con la sua email. Un tasto solo: accende YouFive e poi il sito; per spegnere prima il sito, che si ferma anche se YouFive non risponde. */
async function pdOffice(env,u,b,ctx,req){const test=u.hostname.endsWith('workers.dev'),J=(o,s)=>PZJ(o,s),T=k=>env.DB.prepare('SELECT COUNT(DISTINCT sid) n FROM ev WHERE host=?1 AND ts>?2 AND type=?3').bind('rossopizzeria.be',Date.now()-30*864e5,k).first().then(x=>x&&x.n||0).catch(()=>0);
 if(b.set!==undefined&&typeof b.set!=='boolean'||b.cap!==undefined&&(!Number.isInteger(b.cap)||b.cap<1||b.cap>PD_MAX))return J({ok:false,reason:'bad'},400);
 const M={ok:true,live:1,test:false,max:PD_MAX,v:await T('plus_view'),a:await T('plus_add'),can:false,on:false,cap:0,used:0,mine:[],cat:[],no:[],next:[],grp:[],mg:[],top:null},off=lk=>J(b.set!==undefined&&b.set||b.cap!==undefined||b.ok!==undefined||b.ko!==undefined||b.no!==undefined||b.si!==undefined?{ok:false,reason:lk}:{...M,lk});
 if(test)return off('no');if(b.set===false)await env.SITE.put('pd_on','0');
 const me=await ckAs(env,req);if(!me)return off('in');
 const ask=x=>taFive(env,'/site-offer',{...x,as:me.ft},8000),why=async r=>{const e=r.j&&r.j.error;if(e==='SESSION_EXPIRED'){await chDrop(env,req);return 'in';}return {CART_OFFER_FORBIDDEN:'own',CART_OFFER_UNAVAILABLE:'no',CART_OFFER_PRODUCT:'pr',CART_OFFER_AGREE:'agree'}[e]||(r.s===404?'no':'net');};
 let r=await ask({action:'settings'});if(r.s!==200||!r.j||!r.j.ready)return off(r.s===200?'no':await why(r));let s=r.j,n=null;
 const R=()=>n||(n={enabled:s.enabled,needOther:s.needOther,perDay:s.perDay,chosen:[...s.chosen],excluded:[...s.excluded],categories:[...s.categories]}),nota=i=>s.menu.some(x=>x.itemId===i);
 if(b.set===true){if(b.agree!==true)return J({ok:false,reason:'agree'});if(s.today.items.length&&!s.stock.enough)return J({ok:false,reason:'stock'});R().enabled=true;}else if(b.set===false&&s.enabled)R().enabled=false;
 if(b.cap!==undefined)R().perDay=b.cap;
 if(b.ok!==undefined){const i=String(b.ok);if(!nota(i)||s.chosen.length>=7&&!s.chosen.includes(i))return J({ok:false,reason:'bad'},400);R().chosen=s.chosen.filter(x=>x!==i).concat(i);}
 if(b.ko!==undefined)R().chosen=s.chosen.filter(x=>x!==String(b.ko));
 if(b.no!==undefined){const i=String(b.no);if(!nota(i))return J({ok:false,reason:'bad'},400);R().excluded=s.excluded.filter(x=>x!==i).concat(i).slice(-200);}
 if(b.si!==undefined)R().excluded=s.excluded.filter(x=>x!==String(b.si));
 if(n){/* un prodotto tolto dal menu farebbe rifiutare tutta la regola */n.chosen=n.chosen.filter(nota);const w=await ask({action:'set',rule:n,...(n.enabled&&b.agree===true?{agree:true}:{})});if(w.s!==200||!w.j||!w.j.ready)return J({ok:false,reason:await why(w)});s=w.j;}
 if(b.set===true)await env.SITE.put('pd_on','1');if(n)await fvMark(env,Date.now());
 await fvLoad(env,false,ctx);const gr=await pdGrp(env),cat=i=>(CATL.find(c=>c.id===FVS.map[i])||{}).c,nm=i=>(s.menu.find(x=>x.itemId===i)||{name:'?'}).name,it=s.today.items,o=x=>x&&{id:x.itemId,n:x.name,p:x.points/100,x:x.points,q:x.sold==null?0:x.sold},l=(s.chosen.length?s.chosen:it.map(x=>x.itemId)).map(cat),set=await env.SITE.get('pd_on');
 return J({...M,can:true,on:s.enabled&&(b.set===true||b.set===undefined&&set==='1'),cap:s.perDay,used:s.today.taken,left:s.today.left,mine:s.chosen.map(i=>{const x=s.menu.find(y=>y.itemId===i);return {id:i,n:x?x.name:i,p:x?x.points/100:0,off:!x};}),cat:s.menu.filter(x=>x.points>0&&!s.chosen.includes(x.itemId)).map(x=>({id:x.itemId,n:x.name,p:x.points/100})),no:s.excluded.filter(nota).map(i=>({id:i,n:nm(i)})),top:o(it[0])||null,next:it.slice(1,3).map(o),
  grp:gr.map(c=>{const x=it.slice(0,3).find(y=>c.includes(cat(y.itemId)));return x&&{c,n:x.name,x:x.points};}).filter(Boolean),mg:gr.filter(c=>!c.includes(PD_MAIN)&&!l.some(k=>c.includes(k))).map(c=>c[0]),low:it.length>0&&!s.stock.enough,mo:{n:s.month.paid,x:s.month.points,w:s.month.waiting},who:me&&1});}
