# Solo sito di prova: spesa, visite e incassi FINTI per la pagina Live, con la scritta «finti» sulle bande. Uso: src dst
import sys,json
s=open(sys.argv[1]).read()
def rr(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
rr("let PR_DB=null;","""let PR_DB=null;
/* Live FINTA (28/12/2026): numeri inventati ma sempre uguali per lo stesso giorno; niente parte verso Meta o Google. */
const smR=(d,k)=>{let h=2166136261;for(const c of d+k)h=Math.imul(h^c.charCodeAt(0),16777619);return ((h>>>0)%1000)/1000;},smDay=(d,k)=>Math.round((k==='fb'?13+smR(d,k)*15:4+smR(d,k)*5)*100)/100,smNow=k=>{const f=(Date.now()-ofMid(pzDay()))/864e5;return Math.round((k==='fb'?30:10)*(.25+.65*f)*100)/100;},smOn=d=>d>='2026-12-01'&&d<=pzDay();
const smHours=(d,k)=>{if(!smOn(d))return [];const now=d===pzDay(),tot=now?smNow(k):smDay(d,k),n=now?Math.floor((Date.now()-ofMid(d))/36e5)+1:24;return Array.from({length:n},(_,i)=>[i,tot/n]);},smLive=()=>{const c=k=>{const x=smNow(k);return {at:Date.now(),old:false,spend:x,clicks:Math.round(x*1.7),camp:[{id:k,name:'FINTA · '+(k==='fb'?'Facebook':'Google'),spend:x,clicks:Math.round(x*1.7),total:x+60}]};};return {ok:true,...c('fb'),g:c('gg')};};
const smOrd=(d,a,b)=>{if(!smOn(d))return [];const now=d===pzDay(),n=now?2:Math.floor(smR(d,'n')*5);return Array.from({length:n},(_,i)=>({t:now?a+(Date.now()-a)*(i?.75:.35):a+(18+i*.7)*36e5,e:Math.round((24+smR(d,'e'+i)*50)*2)/2,k:smR(d,'k'+i)>.5?'Livraison':'Retrait'}));},smVis=(d,a)=>smOn(d)&&d>='2026-12-10'?Array.from({length:d===pzDay()?0:35+Math.floor(smR(d,'v')*40)},(_,i)=>{const t=a+(10+13*smR(d,'s'+i))*36e5;return {id:'f'+d+i,ts:t,upd:t+2e5,ch:smR(d,'c'+i)>.4?'Facebook':'Google',dev:smR(d,'m'+i)>.2?'m':'d',lang:'fr'};}):[],smEv=v=>v.filter(r=>/^f2/.test(r.id)).flatMap((r,i)=>{const P=['Margherita','Diavola','Bufalona','Parmigiana'],e=(o,type,k,item)=>({ts:r.ts+o*1e3,sid:r.id,type,k,item:item||''});return [e(3,'menu_open','menu'),e(20,'item_pick','x',P[i%4]),e(50,'item_pick','x',P[(i+1)%4])].concat(i%6?[]:[e(80,'add_to_cart','x',P[(i+1)%4]),e(95,'begin_checkout','x')],i%12?[]:[e(120,'step','info')]);});""")
rr("async function ofAdsLive(env){","async function ofAdsLive(env){return smLive();")
rr("async function lhMeta(env,day){","async function lhMeta(env,day){return smHours(day,'fb');")
rr("const lhGoogle=(env,day)=>","const lhGoogle=async(env,day)=>smHours(day,'gg'),lhGoogleV=(env,day)=>")
rr("const lhBudget=env=>","const lhBudget=async()=>({fb:30,gg:10}),lhBudgetV=env=>")
rr("for(const e of await A(\"SELECT ts,sid,type,k,item","for(const e of (await A(\"SELECT ts,sid,type,k,item");rr("ORDER BY ts LIMIT 8000\",h,t0,t1)){","ORDER BY ts LIMIT 8000\",h,t0,t1)).concat(smEv(vis)).sort((x,y)=>x.ts-y.ts)){")
rr("const lhPast=(env,fd)=>","const lhPast=async(env,fd)=>{const o={};for(let d='2026-09-01';d<fd;d=ofAdd(d,1))o[d]=[Math.round(50+smR(d,'q')*90),0];return o;},lhPastV=(env,fd)=>");
rr("const fd=first[0]&&first[0].d||null,mk=","const fd='2026-12-10';for(const d of days){const a=ofMid(d);if(smOn(d)&&d!==today)for(const [p,k] of [['Meta Ads','fb'],['Google Ads','gg']])spd.push({day:d,p,c:'FINTA · '+(k==='fb'?'Facebook':'Google'),s:smDay(d,k)});ords.push(...smOrd(d,a));const q=smVis(d,a);if(one){vis.push(...q);vis.sort((x,y)=>x.ts-y.ts);}else if(q.length){const o=vis.find(x=>x.day===d);if(o)o.n+=q.length;else vis.push({day:d,n:q.length});}}ords.sort((x,y)=>x.t-y.t);best[0]={m:240};const mk=")
D=json.JSONDecoder()
for nm,T in (('OFFICE_JS',[("spesi oggi","finti oggi"),("'spesi'","'finti'"),("incassi online","incassi finti")]),('OFFICE_JS_FR',[("dépensés auj.","fictifs auj."),("'dépensés'","'fictifs'"),("encaissés en ligne","ventes fictives")])):
    i=s.index('const '+nm+'=')+len(nm)+7;t,n=D.raw_decode(s[i:])
    for a,b in T: assert a in t,a;t=t.replace(a,b)
    s=s[:i]+json.dumps(t,ensure_ascii=False)+s[i+n:]
open(sys.argv[2],'w').write(s)
