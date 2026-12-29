/* N-25: l'orario proposto deve stare negli orari del negozio di quel giorno (chiusura compresa). Senza orari letti da YouFive non si blocca nessuno. */
const ptIso=o=>{const m=/^(\d\d)\/(\d\d) /.exec(o.slot||'');if(m)for(let i=0;i<8;i++){const d=hrIso(o.day,i);if(d.slice(5)===m[2]+'-'+m[1])return d;}return pzDay();};
const ptRuns=(h,iso)=>h&&h.w?hrRun(h,iso):null;
async function ptWhy(env,test,o,t){const h=(await fvPause(env,test)).h,iso=ptIso(o),m=+t.slice(0,2)*60+ +t.slice(3),r=ptRuns(h,iso);return iso===pzDay()&&m<=soNow().m?'past':r&&!r.some(([a,b])=>m>=a&&m<=b)?'time':'';}
const ptDays=h=>Object.fromEntries([0,1,2].map(i=>{const d=hrIso(pzDay(),i),r=ptRuns(h,d);return [i?d.slice(8)+'/'+d.slice(5,7):'',{r,t:r?soSlots(h,d,0):[]}];}));
