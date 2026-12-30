// R1030: si prende il codice dell'Office dal worker finito e si toccano davvero i tasti (ordSend). Rete finta, niente esce.
// Uso: W=wk/file.js node --test c4/c4.test.mjs
import test from 'node:test';import assert from 'node:assert/strict';import {readFileSync} from 'node:fs';import vm from 'node:vm';
const W=readFileSync(process.env.W,'utf8');
const office=n=>{const i=W.indexOf('const '+n+'="');assert.ok(i>=0,n);return vm.runInNewContext(W.slice(i+('const '+n+'=').length,W.indexOf('\n',i)).replace(/;\s*$/,''));};
const cut=(js,a)=>{const i=js.indexOf(a);assert.ok(i>=0,a);return js.slice(i,js.indexOf('\n',js.indexOf('return ',i)));};
const between=(js,a,b)=>{const i=js.indexOf(a),j=js.indexOf(b,i);assert.ok(i>=0&&j>i,a);return js.slice(i,j);};
const mk=n=>{const js=office(n),open=[],print=[];const sb={open,print,encodeURIComponent,Date,JSON,String,Number,Math,console,
 window:{open:u=>open.push(u)},localStorage:{getItem:()=>null}};vm.createContext(sb);
 vm.runInContext(`const eur=x=>x+' €',n0=x=>Number(x)||0,OPEN=['pending','new','proposed','confirmed','accepted','preparing','ready','delivering'],TKNEW=o=>o.status==='pending';const OS={rows:[],shut:{}};
 const api=async()=>({ok:true}),api0=api,ordAck=()=>{},ordBadge=()=>{},ordPaint=()=>{},ordPoll=async()=>{},ordWhy=()=>'';function ordPrint(o){print.push(o);}`,sb);
 vm.runInContext(between(js,'const CMSG={','function ordSort('),sb);vm.runInContext(between(js,'async function ordSend(','const sayOf='),sb);
 return {open,run:x=>vm.runInContext(x,sb),sb};};
const txt=u=>decodeURIComponent(u.split('&text=')[1]);
for(const n of ['OFFICE_JS','OFFICE_JS_FR'])for(const lang of ['fr','it','en','nl']){
 const go=async(slot,steps)=>{const o=mk(n);o.sb.row={id:'a',code:'R1030',num:1,lang,phone:'+32470111111',total:20,slot,status:'pending',ts:Date.now(),mode:'pickup'};o.run('OS.rows=[row]');for(const [s,t] of steps)await o.run(`ordSend('a',${JSON.stringify(s)}${t?','+JSON.stringify(t):''})`);return o.open.map(txt);};
 test(n+' '+lang+': proposta 12:30 accettata → 12:30, mai 12:00',async()=>{const m=await go('12:00',[['proposed','12:30'],['confirmed']]);assert.equal(m.length,2);assert.match(m[0],/12:30/);assert.match(m[1],/R1030.* · 12:30\./);assert.doesNotMatch(m[1],/12:00|[{}]/);});
 test(n+' '+lang+': senza proposta → come oggi',async()=>assert.match((await go('12:00',[['confirmed']]))[0],/ · 12:00\./));
 test(n+' '+lang+': prima possibile → nessuna ora; con proposta accettata → quella',async()=>{assert.doesNotMatch((await go('asap',[['confirmed']]))[0],/\d\d:\d\d| · /);assert.match((await go('asap',[['proposed','12:30'],['confirmed']]))[1],/ · 12:30\./);});
 test(n+' '+lang+': due proposte → vale l’ultima; altro giorno → il giorno resta',async()=>{assert.match((await go('12:00',[['proposed','12:30'],['proposed','12:45'],['confirmed']]))[2],/ · 12:45\./);assert.match((await go('31/12 12:00',[['proposed','12:30'],['confirmed']]))[1],/ · 31\/12 12:30\./);});
}
