// N-12: la pagina Rete vera (testi, disegno e filtro del server presi dai file costruiti). Uso: CLIENT=… WORKER=… CHROME=/usr/bin/google-chrome node --test n12/n12.test.mjs (serve puppeteer-core)
import test from 'node:test';import assert from 'node:assert/strict';import {readFileSync,writeFileSync} from 'node:fs';import {createRequire} from 'node:module';
const puppeteer=createRequire(process.env.PPTR??import.meta.url)('puppeteer-core');
const c=readFileSync(process.env.CLIENT,'utf8'),w=readFileSync(process.env.WORKER,'utf8'),css=readFileSync(new URL('../a4/rete.css',import.meta.url),'utf8');
const cut=(s,a,b)=>{const i=s.indexOf(a);assert.ok(i>=0,a);return s.slice(i,s.indexOf(b,i+a.length));};
const base={member:true,people:55,invited:47,levels:[5,25,24,1,0],points:12860,monthPoints:437,invite:'https://invito.fivex5.app/ref/ROSSO7K2Q',needsProfile:false};
test('il server del sito passa solo numeri veri; con la porta di prima i dati mancano, non diventano zero',async()=>{
 const f=new Function('meSess','taFive','meJ',cut(w,'async function meNet(','\nasync function meProf(')+';return meNet;');
 const net=j=>f(async()=>({ft:'x'}),async()=>({s:200,j}),(b,s=200)=>({b,s}))({}, {}).then(r=>r.b.n);
 let n=await net({...base,active:14,newToday:2,name:'Segreto'});assert.deepEqual([n.active,n.newToday,n.name],[14,2,undefined]);
 n=await net(base);assert.ok(!('active' in n)&&!('newToday' in n));n=await net({...base,active:'14',newToday:'<b>'});assert.ok(!('active' in n)&&!('newToday' in n));
});
test('si legge intera su ogni schermo, in quattro lingue',async()=>{
 const js=cut(c,'var RTT=','var RT={}')+"function rtT(){return RTT[LG];}function rtN(n){return String(n).replace(/\\B(?=(\\d{3})+$)/g,'\\u00a0');}"+cut(c,'function rtDraw(){','\nSEC.rete.lastChild.addEventListener');
 writeFileSync('/tmp/n12.html','<meta charset=utf8><meta name=viewport content="width=device-width"><style>*{box-sizing:border-box}body{margin:0;background:#0b0d12;color:#fff;font-family:Inter,Arial}.v3net{display:grid;gap:10px;padding:12px}'+css+'</style><div id=v3><section class=v3net id=x></section></div><script>var LG,V,SEC={rete:document.getElementById("x")},WOP=false;function esc(s){return String(s).replace(/</g,"&lt;");}function L(){return LG;}function meIn(){return true;}function mnT(){return new Proxy({},{get:()=>"x"});}function rtBox(){return {v:V};}function walDraw(){}function qrSvg(){return "";}function n7(){return new Proxy({},{get:()=>"x"});}function $3(){return SEC.rete;}var MEK=true,ME={};\n'+js+'</script>');
 const br=await puppeteer.launch({executablePath:process.env.CHROME,args:['--no-sandbox']});
 try{for(const [W,H] of [[320,568],[360,560],[360,671],[390,844],[894,487]])for(const l of ['it','fr','en','nl']){const p=await br.newPage();await p.setViewport({width:W,height:H,deviceScaleFactor:2});await p.goto('file:///tmp/n12.html');
  const r=await p.evaluate((l,v)=>{LG=l;V=v;rtDraw();const b=document.querySelector('.rh');return {t:b.innerText,out:[...document.querySelectorAll('.rh *')].filter(e=>e.getBoundingClientRect().right>innerWidth+.5||e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!=='inline').length};},l,{...base,active:14,newToday:2});
  assert.equal(r.out,0,l+W);assert.match(r.t,/14 /);assert.match(r.t,{it:/2 nuove oggi/,fr:/2 nouvelles aujourd’hui/,en:/2 new today/,nl:/2 nieuw vandaag/}[l]);
  const old=await p.evaluate(v=>{V=v;rtDraw();return document.querySelector('.rh').innerText;},base);assert.doesNotMatch(old,/undefined|NaN|oggi|aujourd|today|vandaag/);
  if(l==='it'&&W===360&&H===671){await p.evaluate(v=>{V=v;rtDraw();},{...base,active:14,newToday:2});await p.screenshot({path:'/tmp/n12.png'});}await p.close();}}finally{await br.close();}
});
