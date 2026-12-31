// Il banco come lo usano le prove: ordini, PIN e tabelle già pronti. Chiavi e nomi sono finti, nessuna rete in uscita (vedi bench.mjs).
import {start} from './bench.mjs';
export async function bench(opts){const b=await start(opts);let ipn=10,ph=470000001;
 const J=async(path,body,host)=>{const r=await b.call(path,{method:body?'POST':'GET',headers:{'content-type':'application/json','cf-connecting-ip':'198.51.100.'+(ipn++%250)},body:body?JSON.stringify(body):undefined},host);return {status:r.status,j:await r.json().catch(()=>null)};};
 const PIN='246813',O=(p,x,host)=>J('/api/banco/'+p,{pin:PIN,...x},host);
 const menu=(await J('/api/order/menu')).j,id=n=>menu.cat.find(x=>x.n===n).id;
 // gli orari si leggono a ogni ordine: una prova può averli cambiati (b.stub.hw) dopo l'avvio
 const body=async(mode,extra={})=>{const m=extra.slot?menu:(await J('/api/order/menu')).j,s=mode==='delivery'&&m.dslots?.length?m.dslots:m.slots;return {lang:'it',mode,pay:'cash',slot:s[2]||s[0],name:'Cliente Finto',phone:String(ph++),addr:mode==='delivery'?'Rue de la Preuve 1, 1400 Nivelles':'',note:'banco locale',email:'laura@x.be',pts:true,items:[{id:id('Margherita'),q:1},{id:id('Diavola'),q:1},{id:id('Coca-Cola'),q:1}],...extra};};
 const order=async(mode,extra)=>J('/api/order',await body(mode,extra));
 const rows=async(test=0)=>(await (await b.db()).prepare('SELECT id,num,code,status,total,sub,fee,email,pass,phone FROM site_orders WHERE test=?1 ORDER BY ts,num').bind(test).all()).results;
 const row=async oid=>(await b.db()).prepare('SELECT * FROM site_orders WHERE id=?1').bind(oid).first();
 const pin=async host=>{await (await b.kv()).put('prize_live','1');return (await J('/api/banco/setpin',{pin:PIN},host)).j;};
 const walk=async(oid,host)=>{for(const st of ['confirmed','preparing','ready'])await O('siteorder',{id:oid,status:st},host);};
 const done=(oid,host)=>O('siteorder',{id:oid,status:'done'},host);
 return {...b,J,O,menu,body,order,rows,row,pin,walk,done,retry:(oid,host)=>O('sopass',{id:oid},host)};
}
/* Nel carrello: sceglie un orario se nessuno è già scelto (il cliente deve farlo da sé). */
export async function ora(p){if(await p.evaluate(()=>{const e=document.getElementById('v3cw');return !e||!!e.value;}))return;const s=p.locator('#v3slw [data-sl]');if(!await s.count())throw Error('nessun orario nel carrello');await s.first().click();await p.waitForFunction(()=>document.getElementById('v3cw').value);}
