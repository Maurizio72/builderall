// Consenso (574, 28/12/2026): senza «Accetta» nessuna pagina manda niente a /a o /hit e il contatore Cloudflare non si carica.
import test from 'node:test';import assert from 'node:assert/strict';import {gzipSync} from 'node:zlib';import {readFileSync} from 'node:fs';
import {bench} from './kit.mjs';import {browser} from '../m638/ui.mjs';import {consenso} from '../../rosso-media/i26/patch_consenso.mjs';
let b,br,base;const V=process.env.VARIANTE||'ck28',TAG=`<script defer src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{"token":"fa9e00cc94c94dac834916dee02ac78c"}'></script>`;
const PAG=['/','/#/menu','/?utm_source=facebook','/pizza','/pizza?utm_source=facebook&utm_medium=paid&z=margherita','/pizza?l=it','/pizza-nivelles','/it/privacy','/franchising','/regolamento-tiramisu'];
test.before(async()=>{b=await bench({variant:V});br=await browser();base='http://127.0.0.1:'+b.port;const kv=await b.kv();
 let h=JSON.parse(consenso(JSON.stringify(readFileSync('/home/claude/v3/t.html','utf8').replace(/<script>window\.dataLayer[\s\S]*?<\/script>/,''))));assert.match(h,/beacon\.min\.js/);
 const z=gzipSync(h).toString('base64');await kv.put('p1',z);await kv.put('p2','');await kv.put('fz_css','');await kv.put('fz_js','');await kv.put('fz_body','<main>franchising</main>'+TAG);await kv.put('patch','[]');await kv.put('v3js_img',readFileSync(new URL('./v3.ck.js',import.meta.url)));await kv.put('v3js_type','application/javascript');
 const pg=l=>({lang:l,ld:{},title:'P',desc:'d',body:'<main><h2>Pizza</h2><a href="/">ROSSO</a><!--ck--></main>'});await kv.put('seo',JSON.stringify({css:'body{}',groups:{},pages:{'/pizza-nivelles':pg('fr'),'/it/privacy':pg('it')}}));});
test.after(async()=>{await br.close();await b.stop();});
async function visita(path,ck){const c=await br.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (Linux; Android 14) Chrome/140 Mobile'}),visti=[];
 await c.addInitScript(k=>{Object.defineProperty(Navigator.prototype,'webdriver',{get:()=>false});try{if(k)localStorage.setItem('rosso_ck',k);}catch(e){}const o=navigator.sendBeacon.bind(navigator);navigator.sendBeacon=(u,d)=>{(window.__inv=window.__inv||[]).push(String(u));return o(u,d);};},ck);
 await c.route(u=>u.origin!==base,r=>{visti.push(r.request().url());return r.abort();});c.on('request',r=>{const u=new URL(r.url());if(u.origin===base&&(u.pathname==='/a'||u.pathname==='/hit'))visti.push(u.pathname);});
 await c.route(u=>u.origin===base&&u.pathname==='/',async r=>{const u=new URL(r.request().url());return r.fulfill({body:await (await b.call('/'+u.search)).text(),contentType:'text/html; charset=utf-8'});});
 const p=await c.newPage();const res=await p.goto(base+path);await p.waitForTimeout(5600);
 await p.evaluate(()=>{const a=[...document.querySelectorAll('a[data-c],a')].find(x=>x.offsetParent);if(a){a.addEventListener('click',e=>e.preventDefault());a.click();}});await p.waitForTimeout(300);
 const inv=await p.evaluate(()=>window.__inv||[]);await p.goto('about:blank');await p.waitForTimeout(200);await c.close();
 return {status:res.status(),a:[...new Set([...inv,...visti.filter(x=>x==='/a'||x==='/hit')])],beacon:visti.some(x=>/cloudflareinsights/.test(x))};}
test('cookie rifiutati, scelta mancante o scaduta: zero richieste a /a e /hit, niente contatore, su tutte le pagine',async()=>{
 for(const ck of ['n:'+Date.now(),'','y:'+(Date.now()-181*864e5)])for(const x of PAG){const v=await visita(x,ck);assert.equal(v.status,200,x);assert.deepEqual([v.a,v.beacon],[[],false],x+' con «'+ck.slice(0,1)+'»');}});
test('con «Accetta» le pagine degli annunci e la Home misurano ancora, e il contatore si carica una volta',async()=>{for(const x of ['/','/pizza','/pizza?z=margherita']){const v=await visita(x,'y:'+Date.now());assert.ok(v.a.includes('/a'),x);}
 for(const x of ['/','/pizza-nivelles','/franchising'])assert.equal((await visita(x,'y:'+Date.now())).beacon,true,x);});
