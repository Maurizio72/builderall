/* ===== N-23 · la ruota sul SITO VERO (parole di Maurizio, 1/1/2027 15:34 e 22:18). Regola: mai una promessa che YouFive non accredita.
   Qui il sito non decide niente: se YouFive non manda l'offerta nel menu, la ruota non esce, anche con l'interruttore del sito acceso. L'indirizzo tecnico (workers.dev) resta sempre chiuso. */
const pdOn=async(env,test)=>{if(test||!env.FIVE_SITE_PASS_SECRET||(await env.SITE.get('pd_on',{cacheTtl:30}))!=='1')return false;await fvLoad(env,false);return pdFive()!==undefined;};
