/* Link dell'Office per un dipendente (29/12/2026): accanto a «Installa app», solo per il titolare. Nel messaggio c'è solo l'indirizzo: il PIN si dice a voce. */
const SH=__SH__;
async function shGo(){const b=$('ofSh'),u=location.origin+'/office',t=SH.tx.replace('{n}',document.title.replace(/ · /,' '));dvib(8);nt(b.parentElement,'');
 if(navigator.share){try{await navigator.share({title:document.title,text:t,url:u});nt(b.parentElement,SH.ok,1);}catch(e){if(e&&e.name!=='AbortError')shCopy(t+'\n'+u);}return;}shCopy(t+'\n'+u);}
async function shCopy(x){const b=$('ofSh').parentElement;try{await navigator.clipboard.writeText(x);nt(b,SH.cp,1);}catch(e){const i=document.createElement('textarea');i.value=x;i.style.cssText='position:fixed;opacity:0';document.body.append(i);i.select();const ok=document.execCommand('copy');i.remove();nt(b,ok?SH.cp:x,ok);}}
function shInit(){const b=$('ofSh');if(b&&ROLE==='admin'){document.body.classList.add('of-ad');b.onclick=shGo;}}
