// Consenso (27/12/2026, ispettore): visite, eventi, prestazioni e tocchi partono solo con rossoCk = 'y'. Lavora sulla chiave «patch» (testo JSON).
export function consenso(p){const r=(a,b)=>{if(p.split(a).length!==2)throw new Error('atteso una volta: '+a.slice(0,60)+' = '+(p.split(a).length-1));p=p.replace(a,()=>b);};
 r("ended='',inter=0;","ended='',inter=0;/* senza un si' alle statistiche non parte niente */function rCk(){try{return !!window.rossoCk&&rossoCk.get()==='y';}catch(_){return false;}}try{var ckS=rossoCk.set;rossoCk.set=function(v){var z=ckS.apply(rossoCk,arguments);if(v==='y')setTimeout(function(){if(vis)send();},300);return z;};}catch(_){}");
 r("for(var k2 in U)o[k2]=U[k2];try{navigator.sendBeacon('/a'","for(var k2 in U)o[k2]=U[k2];if(!rCk())return;try{navigator.sendBeacon('/a'");
 r("function ev(y,k,v,pos,item,bid){","function ev(y,k,v,pos,item,bid){if(!rCk())return;");
 r("function snd(fin){","function snd(fin){if(!rCk())return;");
 r("try{navigator.sendBeacon('/hit'","try{if(window.rossoCk&&rossoCk.get()==='y')navigator.sendBeacon('/hit'");
 JSON.parse(p);return p;}
