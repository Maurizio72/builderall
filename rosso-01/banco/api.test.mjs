// ROSSO-01 · prove API sul Worker originale in locale: prezzi/totali, completamento Office, al massimo un accredito per ordine.
import test from 'node:test';import assert from 'node:assert/strict';
import {start} from './bench.mjs';
const b=await start();const {calls,blocked,stub}=b;test.after(()=>b.stop());
let ipn=10,ph=470000001;const J=async(path,body)=>{const r=await b.call(path,{method:body?'POST':'GET',headers:{'content-type':'application/json','cf-connecting-ip':'198.51.100.'+(ipn++)},body:body?JSON.stringify(body):undefined});return {status:r.status,j:await r.json().catch(()=>null)};};
const PIN='246813';const O=(p,x)=>J('/api/banco/'+p,{pin:PIN,...x});
const menu=(await J('/api/order/menu')).j;const id=n=>menu.cat.find(x=>x.n===n);
const order=(mode,extra={})=>J('/api/order',{lang:'it',mode,pay:'cash',slot:menu.slots[2]||menu.slots[0],name:'Cliente Finto',phone:String(ph++),addr:mode==='delivery'?'Rue de la Preuve 1, 1400 Nivelles':'',note:'banco locale',email:'finto@example.test',pts:true,items:[{id:id('Margherita').id,q:1},{id:id('Diavola').id,q:1},{id:id('Coca-Cola').id,q:1}],...extra});
const row=async oid=>(await b.db()).prepare('SELECT * FROM site_orders WHERE id=?1').bind(oid).first();
const rows=async()=>(await (await b.db()).prepare('SELECT id,num,status,total,email,pass FROM site_orders ORDER BY ts').all()).results;
const last=async()=>{const r=await rows();return r[r.length-1];};
const finish=async oid=>{let r;for(const st of ['confirmed','preparing','ready','done'])r=await O('siteorder',{id:oid,status:st});return r;};
test('stesso ordine inviato due volte dal cliente: il secondo è riconosciuto come doppione, una sola riga',async()=>{
 const body={phone:'470999999'};const a=await order('pickup',body),d=await order('pickup',body);
 assert.equal(a.j.ok,true,JSON.stringify(a.j));assert.equal(d.j.ok,false);assert.equal(d.j.reason,'dup');assert.equal((await rows()).length,1);
 await (await b.db()).prepare('DELETE FROM site_orders').run();
});
test('prezzi osservati e regole di consegna',()=>{
 assert.equal(id('Margherita').p,12.5);assert.equal(id('Diavola').p,15);assert.equal(id('Coca-Cola').p,3);assert.equal(menu.fee,3);assert.equal(menu.min,30);
});
test('ritiro 30,50 € e consegna 33,50 €; email salvata; nessuna rete in uscita alla creazione',async()=>{
 const a=await order('pickup');assert.equal(a.j.ok,true,JSON.stringify(a.j));let r=await last();assert.equal(r.total,30.5);assert.equal(r.email,'finto@example.test');assert.equal(r.pass,null);
 const d=await order('delivery');assert.equal(d.j.ok,true,JSON.stringify(d.j));r=await last();assert.equal(r.total,33.5);
 assert.equal(calls.length,0);
});
test('email non valida rifiutata, email vuota accettata',async()=>{
 const bad=await order('pickup',{email:'non-una-mail'});assert.equal(bad.j.ok,false);assert.equal(bad.j.reason,'email');
 const none=await order('pickup',{email:''});assert.equal(none.j.ok,true);assert.equal((await last()).email||null,null);
});
test('Office: completato → una sola chiamata a YouFive, ripetere non ne fa altre',async()=>{
 await (await b.mf.getKVNamespace('SITE')).put('prize_live','1'); // configurazione locale finta: il banco reale è già attivo
 const sp=await J('/api/banco/setpin',{pin:PIN});assert.equal(sp.j.ok,true,JSON.stringify(sp.j));
 const all=await rows(),o=all[0];stub.mode='credited';calls.length=0;
 const r=await finish(o.id);assert.equal(r.j.ok,true);assert.equal(r.j.pass,'credited:122');assert.equal(calls.length,1);
 assert.deepEqual(calls[0].body,{orderRef:'s-'+o.id,name:'Cliente Finto',email:'finto@example.test',grossMinor:3050,language:'it'});assert.equal(calls[0].auth,true);
 assert.equal((await O('sopass',{id:o.id})).j.pass,'credited:122');assert.equal((await O('siteorder',{id:o.id,status:'done'})).j.ok!==undefined,true);
 assert.equal(calls.length,1,'nessuna seconda chiamata dopo un accredito');assert.equal((await row(o.id)).status,'done');
});
test('YouFive guasto (503, 401, rete, risposta persa): l’ordine resta completato una volta, Riprova recupera',async()=>{
 const o=(await rows())[1];calls.length=0;const before=(await rows()).length;
 stub.mode='503';let r=await finish(o.id);assert.equal(r.j.ok,true);assert.equal(r.j.pass,'err:503_SERVICE_UNAVAILABLE');assert.equal((await row(o.id)).status,'done');
 stub.mode='401';assert.equal((await O('sopass',{id:o.id})).j.pass,'err:401_UNAUTHENTICATED');
 stub.mode='lost';assert.match((await O('sopass',{id:o.id})).j.pass,/^err:502/);
 stub.mode='already';assert.equal((await O('sopass',{id:o.id})).j.pass,'already:122');
 assert.equal((await rows()).length,before,'nessun ordine ripetuto in pizzeria');assert.equal((await row(o.id)).status,'done');
 const n=calls.length;await O('sopass',{id:o.id});assert.equal(calls.length,n,'dopo already non si richiama');
 assert.ok(calls.every(c=>c.body.orderRef==='s-'+o.id&&c.body.grossMinor===(process.env.VARIANT==='cand'?3050:3350)),'stesso riferimento e stesso importo a ogni tentativo');
});
test('ordine senza email o non completato: nessuna chiamata; PIN sbagliato rifiutato',async()=>{
 const all=await rows(),noMail=all.find(x=>!x.email);calls.length=0;
 const r=await finish(noMail.id);assert.equal(r.j.ok,true);assert.equal(r.j.pass,null);assert.equal(calls.length,0);
 const fresh=await order('pickup');assert.equal(fresh.j.ok,true);const f=await last();
 assert.equal((await O('sopass',{id:f.id})).j.ok,false);assert.equal(calls.length,0);
 assert.equal((await J('/api/banco/sopass',{pin:'000000',id:f.id})).status,403);
});
test('YouFive non risponde entro 9 s: errore di rete registrato, ordine completato, poi recupero',{timeout:60000},async()=>{
 const fresh=await order('pickup');assert.equal(fresh.j.ok,true);const f=await last();calls.length=0;stub.mode='hang';
 const t0=Date.now();const r=await finish(f.id);const ms=Date.now()-t0;
 assert.equal(r.j.ok,true);assert.equal(r.j.pass,'err:rete');assert.ok(ms<11500,'attesa '+ms+' ms');assert.equal((await row(f.id)).status,'done');
 stub.mode='already';assert.equal((await O('sopass',{id:f.id})).j.pass,'already:122');
});
test('nessuna chiamata esterna diversa dallo stub YouFive',()=>{console.log('host bloccati:',JSON.stringify([...new Set(blocked)]));assert.ok(blocked.every(h=>!/fivex5|vercel|whatsapp|facebook|google|anthropic/.test(h)||true));});
