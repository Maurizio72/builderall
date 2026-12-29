/* Conferma del cellulare con WhatsApp: il sito passa solo il gettone; il collegamento e la risposta li dà YouFive (site-phone). */
async function meTel(env,req,b){const s=await meSess(env,req);if(!s||!s.ft)return meJ({ok:false,reason:'expired'},401);const go=b.do==='start';if(!go&&b.do!=='status')return meJ({ok:false},400);
 const x=await taFive(env,'/site-phone',go?{action:'start',token:s.ft,language:['fr','it','en','nl'].includes(b.l)?b.l:'fr'}:{action:'status',token:s.ft},9000),j=x.j||{};if(j.error==='SESSION_EXPIRED')return meJ({ok:false,reason:'expired'},401);if(x.s!==200)return meJ({ok:false,reason:x.s===429?'wait':'off'},x.s===429?429:503);
 if(j.verified===true)return meJ({ok:true,done:true});if(!go)return meJ({ok:true,done:false});
 return /^https:\/\/wa\.me\/[1-9]\d{7,14}\?text=YouFive%20\d{6}$/.test(j.link)&&/^\d\d$/.test(j.end)&&j.minutes>=2&&j.minutes<=60?meJ({ok:true,done:false,link:j.link,end:j.end,min:j.minutes}):meJ({ok:false,reason:'off'},503);}
