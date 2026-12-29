// Cassa: conteggio di contanti e carta (29/12/2026): Office vero in locale. Nessuna finestra del browser, nuovo orario in due tocchi. Nessun dato vero.
import test from 'node:test';import assert from 'node:assert/strict';import {mkdirSync,readFileSync} from 'node:fs';import {bench} from './kit.mjs';import {chromium} from '/opt/npm-tools/node_modules/playwright/index.mjs';
const OUT='/tmp/n27',OH='https://office.rossopizzeria.be';mkdirSync(OUT,{recursive:true});let b,br,ip=1;const until=async(f,m='mai',t=40)=>{for(let i=0;i<t;i++){const v=await f();if(v)return v;await new Promise(r=>setTimeout(r,250));}throw Error(m);};
const iso=n=>new Intl.DateTimeFormat('sv-SE',{timeZone:'Europe/Brussels'}).format(new Date(Date.now()+n*864e5)),DM=n=>iso(n).slice(8)+'/'+iso(n).slice(5,7),run=async(q,...v)=>(await b.db()).prepare(q).bind(...v).run(),one=async(q,...v)=>(await b.db()).prepare(q).bind(...v).first();
const G=['sunday','monday','tuesday','wednesday','thursday','friday','saturday'];
test.before(async()=>{b=await bench({variant:'n27'});const t=new Date(iso(0)+'T12:00:00Z').getUTCDay();b.stub.hw=Object.fromEntries(G.map((d,i)=>[d,{closed:false,shifts:i===t?[{open:'00:00',close:'23:59'}]:[{open:'12:00',close:'14:30'},{open:'18:00',close:'22:00'}]}]));await b.pin();await b.pin(OH);await b.J('/api/banco/setadmin',{pin:'246813',newpin:'975310'});br=await chromium.launch();});
test.after(async()=>{await br?.close();await b?.stop?.();setTimeout(()=>process.exit(),300);});
const office=async({w=360,h=671,pin='246813',lang='it',tab='ord'}={})=>{const c=await br.newContext({viewport:{width:w,height:h},isMobile:w<700,hasTouch:w<700,deviceScaleFactor:2}),p=await c.newPage();p.errs=[];p.on('pageerror',e=>p.errs.push(e.message));p.on('dialog',d=>{p.errs.push('FINESTRA '+d.type());d.dismiss();});await p.addInitScript(k=>{sessionStorage.setItem('rp',k);localStorage.setItem('rosso_snd','0');window.__sh=[];if(!sessionStorage.getItem('nosh'))navigator.share=async x=>{window.__sh.push(x);};window.open=(...a)=>{(window.__w=window.__w||[]).push(a[0]);return null;};},pin);await p.route(/googletag|google-analytics|fonts|open-meteo|cloudflareinsights/,r=>r.abort());
 await p.route(OH+'/**',async r=>{const q=r.request(),u=new URL(q.url()),z=await b.call(u.pathname+u.search,{method:q.method(),headers:{'content-type':'application/json','cf-connecting-ip':'1.1.1.'+(ip++%250),cookie:'ol='+lang},...(q.method()==='POST'?{body:q.postData()}:{})},OH),h={};z.headers.forEach((v,k)=>{if(!['content-encoding','content-length','transfer-encoding','set-cookie'].includes(k))h[k]=v;});if(p.slow&&/siteorder$/.test(u.pathname))await new Promise(x=>setTimeout(x,500));await r.fulfill({status:z.status,headers:h,body:Buffer.from(await z.arrayBuffer())}).catch(()=>{});});
 await p.route(OH+'/api/banco/soitem',r=>r.fulfill({json:{ok:true,ready:true,items:ART}}));await p.route(OH+'/api/banco/sala',async r=>{const x=JSON.parse(r.request().postData());if(x.op==='room')return r.fulfill({json:ROOM});return r.fulfill({json:{ok:true}});});
 await p.goto(OH+'/office');await p.waitForSelector('#dkbar .dk-b',{timeout:15000});await p.evaluate(()=>{const a=document.getElementById('ordAl');if(a)a.className='';});if(tab)await p.evaluate(t=>{const x=document.querySelector('#dkbar [data-g="'+t+'"]')||document.querySelector('.tb[data-t="'+t+'"]');x.click();},tab);await p.waitForTimeout(700);return {p,c};};
const zitto=p=>p.evaluate(()=>{const a=document.getElementById('ordAl');if(a)a.className='';});
const fuori=(p,s)=>p.evaluate(s=>{const o=[],a=document.querySelector(s);if(!a)return ['manca '+s];for(const e of [a,...a.querySelectorAll('*')]){const r=e.getBoundingClientRect();if(e.closest('.tm-r')&&!e.matches('.tm-r')||!r.width)continue;if(r.left<-1||r.right>innerWidth+1||e.clientWidth&&getComputedStyle(e).display!=='inline'&&!e.matches('.tm-r')&&e.scrollWidth>e.clientWidth+2)o.push('taglio '+e.className+' '+e.textContent.slice(0,20));if(e.matches('button')&&r.height<43)o.push('basso '+e.textContent+r.height);}return o;},s);
const ordine=async(slot,name)=>{const r=await b.order('pickup',{slot,name});assert.ok(r.j.ok,JSON.stringify(r.j));const id=r.j.id;return {id,k:r.j.k};};
const card=(p,id)=>'#osc_'+id,apri=async(p,id)=>{await until(()=>p.locator('#osc_'+id).count(),'comanda');await zitto(p);if(!await p.locator('#osc_'+id+'.on').count())await p.click('#osc_'+id+' .tk-b');await p.waitForSelector('#osc_'+id+' [data-st="proposed"]');};


const now=Date.now(),at=m=>new Date(now-m*6e4).toISOString(),tm=(d,h)=>iso(d)+'T'+h+':00+01:00';
const ln=(n,q,p)=>({name:n,quantity:q,qty:q,unitMinor:p,totalMinor:p*q,mods:[],modifiers:[],extras:[],removed:[],note:''});
const ses=(id,min,cov,tot,o,x={})=>({id,status:'open',openedAt:at(min),covers:cov,people:cov,waiterCalled:false,billMethod:null,totalMinor:tot,orders:o,...x});
const ord=(id,st,min,tot,lines)=>({id,status:st,guest:'Client 1',member:false,createdAt:at(min),totalMinor:tot,notes:'',lines,by:'',via:null});
const TB=[[1,2],[2,2],[3,4],[4,2],[5,2]].map(([n,cap],i)=>({id:'t'+n,number:String(n),room:'Salle',room_id:'s1',table_number:String(n),position_x:60+(i%3)*310,position_y:60+Math.floor(i/3)*280,shape:'square',width:230,height:190,rotation:0,note:'',capacity:cap,hasQr:true,session:null}));
TB[1].session=ses('S2',35,2,3750,[ord('o2','accepted',30,3750,[ln('Margherita',1,1250),ln('Diavola',1,1500),ln('Coca-Cola',2,300),ln('Eau plate',1,400)])]);
TB[2].session=ses('S3',6,3,2800,[ord('o3','pending',1,2800,[ln('Margherita',1,1250),ln('Capricciosa',1,1550)])]);
TB[3].session=ses('S4',52,2,4100,[ord('o4','served',45,4100,[ln('Bermuda',1,1700),ln('Diavola',1,1500),ln('Tiramisù',1,900)])],{billMethod:'card'});
const BK=(id,st,d,h,name,g)=>({id,at:tm(d,h),name,phone:'+32470000003',guests:g,status:st,note:'',event:false,site:true,by:'',via:null,proposed:null,tableIds:[],tables:st==='confirmed'?['3']:[]});
const ROOM={ok:true,today:{closedCount:2,closedMinor:6550},closed:[],propose:true,bookings:[BK('b1','pending',0,'19:30','Sophie L.',2),BK('b2','confirmed',0,'20:00','Thomas D.',4)],rooms:[{id:'s1',name:'Salle'}],items:[],tables:TB,test:false};
const ART=[['Margherita',1250],['4 Formaggi',1500],['Capricciosa',1550],['Parmigiana',1550],['Diavola',1500],['Rosso',1600],['Tahiti',1500],['Bermuda',1700]].map(([name,priceMinor],i)=>({id:'a'+i,name,category:'pizzas',priceMinor,state:'available'})).concat([{id:'a9',name:'Tiramisù',category:'desserts',priceMinor:900,state:'available'}]);
const D='/tmp/tuto/s/';
test('scatti',async()=>{
 const mk=async(mode,pay,name,slot,note='')=>{const r=await b.order(mode,{pay,name,slot,note,email:'client@exemple.be',lang:'fr',addr:mode==='delivery'?'Rue de l’Exemple 1, 1400 Nivelles':''});assert.ok(r.j.ok,JSON.stringify(r.j));return r.j.id;};
 const st=async(id,...L)=>{for(const x of L)await b.O('siteorder',{id,status:x},OH);};
 // accesso
 {const q=await br.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}),x=await q.newPage();await x.route('**/*',async r=>{const u=new URL(r.request().url());if(u.origin!==OH)return r.abort();const z=await b.call(u.pathname,{headers:{cookie:'ol=fr'}},OH);await r.fulfill({status:z.status,contentType:z.headers.get('content-type')||'',body:Buffer.from(await z.arrayBuffer())});});await x.goto(OH+'/office');await x.waitForTimeout(900);await x.screenshot({path:D+'pin.png'});await q.close();}
 const n1=await mk('delivery','cash','Sophie L.','asap');
 const {p,c}=await office({w:390,h:844,lang:'fr'});const shot=async n=>{await p.waitForTimeout(500);await p.screenshot({path:D+n+'.png'});};
 {await p.click('#dkbar [data-g="sala"]');const n0=await mk('pickup','card','Thomas D.','asap');await p.waitForSelector('#ordAl.on',{timeout:20000});await shot('allarme');console.log('ALL',(await p.innerText('#ordAl')).replace(/\s+/g,' '));await p.addStyleTag({content:'#ordAl{display:none!important}'});await st(n0,'confirmed','preparing','ready','done');await p.click('#dkbar [data-g="ord"]');await p.waitForTimeout(8500);}
 const open=async id=>{await zitto(p);if(!await p.locator('#osc_'+id+'.on').count())await p.click('#osc_'+id+' .tk-b');await p.waitForTimeout(300);};
 await open(n1);await shot('nuovo');
 await p.click('#osc_'+n1+' [data-st="proposed"]');await p.waitForSelector('.tm');await p.locator('.tm-q button').nth(1).click();await shot('orario');await p.click('.tm [data-tm="x"]');
 await p.click('#osc_'+n1+' [data-st="refused"]');await shot('rifiuta');await p.waitForTimeout(4000);
 await st(n1,'confirmed');await p.waitForTimeout(8500);await open(n1);await shot('accettato');
 await st(n1,'preparing');await p.waitForTimeout(8500);await open(n1);await shot('prepara');
 await st(n1,'delivering');await p.waitForTimeout(8500);await open(n1);await shot('consegna');
 const n2=await mk('pickup','card','Thomas D.',DM(1)+' 19:15'),n3=await mk('pickup','cash','Julie M.','asap');await st(n3,'confirmed','preparing');await p.waitForTimeout(8500);await zitto(p);await shot('lista');
 const sb=async t=>{await zitto(p);await p.locator('#subnav button',{hasText:t}).click();await p.waitForTimeout(700);};
 await sb(/^Pause/);await shot('pausa');await p.click('#ordPz');await shot('pausa2');
 await sb(/^Articles/);await shot('art');await p.locator('.ar-b').first().click();await shot('art2');
 await sb(/^Bilan/);await shot('bilan');
 await zitto(p);await p.click('#dkbar [data-g="sala"]');await shot('sala');
 for(const [t,n] of [['t3','sala_o'],['t2','sala_t'],['t4','sala_c']]){await p.click('.sa-map [data-sa="'+t+'"]');await shot(n);}
 await zitto(p);await p.click('#dkbar [data-g="pren"]');await shot('pren');
 await zitto(p);await p.click('#dkbar [data-g="ord"]');await sb(/^Caisse/);
 await st(n1,'done');await st(n3,'ready','done');
 await p.fill('[data-kx="fl"]','150,00');await p.fill('[data-kx="dr"]','480,00');await p.fill('[data-kx="pos"]','620,00');await p.evaluate(()=>document.activeElement.blur());await shot('c1');await p.click('[data-kb="next"]');await p.fill('[data-kx="tc"]','342,00');await p.fill('[data-kx="tk"]','620,00');await p.evaluate(()=>document.activeElement.blur());await shot('c2');await p.click('[data-kb="next"]');await p.fill('[data-kx="who"]','Marc');await p.fill('[data-kx="note"]','eau achetée 12 €');await p.evaluate(()=>document.activeElement.blur());await shot('c3');await p.click('[data-kb="save"]');await p.waitForSelector('.kx-c');await shot('c4');
 console.log('ERR',JSON.stringify(p.errs));await c.close();});
