#!/usr/bin/env python3
"""I-33 · Il freno verso YouFive sta in un posto comune (31/12/2026).
Prima ogni copia del server del sito aveva il suo orologio in memoria: con dieci copie accese il freno di 8 secondi lasciava passare dieci chiamate.
Adesso una riga in D1 dice a tutte le copie quando si è chiamato l'ultima volta: chi arriva prima la prenota, le altre leggono la risposta già pronta."""
import sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
SRV=r"""/* Freno comune a tutte le copie del server (I-33): k = cosa, t = ultima chiamata, v = ultima risposta. «frnTake» lascia passare una copia sola ogni ms; se D1 non risponde si passa, come prima. */
let FRN_T=0;
async function frnTab(env){if(!FRN_T){await env.DB.prepare('CREATE TABLE IF NOT EXISTS so_gate (k TEXT PRIMARY KEY,t INTEGER,v TEXT)').run();FRN_T=1;}}
async function frnTake(env,k,ms){try{await frnTab(env);const n=Date.now(),r=await env.DB.prepare('INSERT INTO so_gate (k,t) VALUES (?1,?2) ON CONFLICT(k) DO UPDATE SET t=?2 WHERE so_gate.t<=?3').bind(k,n,n-ms).run();return !!(r.meta&&r.meta.changes>0);}catch(e){return true;}}
async function frnGet(env,k){try{await frnTab(env);const r=await env.DB.prepare('SELECT t,v FROM so_gate WHERE k=?1').bind(k).first();return r&&r.v?{t:Number(r.t),v:JSON.parse(r.v)}:null;}catch(e){return null;}}
const frnPut=async(env,k,v)=>{try{await frnTab(env);await env.DB.prepare('INSERT INTO so_gate (k,t,v) VALUES (?1,?2,?3) ON CONFLICT(k) DO UPDATE SET t=?2,v=?3').bind(k,Date.now(),JSON.stringify(v)).run();}catch(e){}};
/* Il locale lavora: da un'ora prima dell'apertura a un'ora dopo la chiusura. Orari sconosciuti = lavora. */
const FRN_DAY=3e4,FRN_NIGHT=6e5,frnWork=h=>{if(!h||!h.w)return true;const m=soMinAt(Date.now()),d=pzDay();return hrRun(h,d).some(([a,b])=>m>=a-60&&m<b+60)||hrRun(h,hrIso(d,1)).some(([a])=>m>=a+1380)||hrRun(h,hrIso(d,-1)).some(([,b])=>m<b-1380);};
"""
def server(s):
    s=one(s,"async function fvPause(env,test,fresh,set){",SRV+"async function fvPause(env,test,fresh,set){")
    # pausa e orari: una lettura ogni 30 secondi per tutte le copie, ogni 10 minuti a locale chiuso; chi ordina e chi comanda dall'Office legge sempre dal vivo (fresh)
    s=one(s," let j=null,err='';if(env.FIVE_SITE_PASS_SECRET)try{const r=await soFivePost(env,'/site-pause'",""" const fk='pausa'+(test?1:0);let life=FRN_DAY;if(!set&&!fresh){const g=await frnGet(env,fk);if(g){life=frnWork(g.v.h)?FRN_DAY:FRN_NIGHT;if(Date.now()-g.t<life||!await frnTake(env,fk,life)){FVZ={ts:Date.now(),...g.v};return {o:fvzEnd(FVZ.o,FVZ.p,'orders'),d:fvzEnd(FVZ.d,FVZ.p,'delivery'),p:FVZ.p,h:FVZ.h,ok:true};}}}
 let j=null,err='';if(env.FIVE_SITE_PASS_SECRET)try{const r=await soFivePost(env,'/site-pause'""")
    s=one(s,"FVZ={ts:Date.now(),...n};if(!same)await env.SITE.put(k,JSON.stringify(n));","FVZ={ts:Date.now(),...n};await frnPut(env,fk,n);if(!same)await env.SITE.put(k,JSON.stringify(n));")
    # di notte una lettura fallita non deve valere dieci minuti
    s=one(s," const c=await fvLast(env,k);return {o:fvzEnd(c.o,c.p,'orders')"," if(!set&&!fresh)try{await env.DB.prepare('UPDATE so_gate SET t=?2 WHERE k=?1').bind(fk,Date.now()-life+FRN_DAY).run();}catch(e){}\n const c=await fvLast(env,k);return {o:fvzEnd(c.o,c.p,'orders')")
    # stato degli ordini
    s=one(s,"/* Un annullo fatto nell'app si scopre rileggendo le consegnate dell'ultimo giorno e mezzo: solo con l'Office aperto e al massimo ogni 5 minuti, così YouFive può dormire. */\nlet SO_DN={0:0,1:0};\n",
"/* Ciò che si fa qui parte subito (soTell). Questo giro serve a sapere cosa si è fatto nell'app: ogni 20 secondi se un cliente aspetta la risposta o un cambio non è ancora arrivato di là, altrimenti ogni minuto.\n   Un annullo fatto nell'app si scopre rileggendo le consegnate dell'ultimo giorno e mezzo: solo con l'Office aperto, ogni 10 minuti. */\n")
    s=one(s,"async function soFiveSync(env,test,force){","async function soFiveSync(env,test,force,office){")
    s=one(s,"SO_SY[test]=now;const back=!force&&now-SO_DN[test]>3e5;if(back)SO_DN[test]=now;","SO_SY[test]=now;const back=!!office&&await frnTake(env,'annulli'+test,6e5);")
    s=one(s,".all()).results||[];if(!q.length)return;const cx=new Map();",".all()).results||[];if(!q.length||!await frnTake(env,'ordini'+test,q.some(o=>o.fq===1||o.status==='pending'||o.status==='proposed')?2e4:55e3)&&!back)return;const cx=new Map();")
    s=one(s,"await soFiveSync(env,t?1:0);})(","await soFiveSync(env,t?1:0,false,/siteorders$/.test(new URL(req.url).pathname));})(")
    # sala: a locale chiuso e senza tavoli aperti l'Office lasciato acceso guarda ogni 10 minuti; chi apre la Sala o torna sullo schermo legge subito
    s=one(s,"...(op==='room'?{test:u.hostname.endsWith('workers.dev')}:{})});}","...(op==='room'?{test:u.hostname.endsWith('workers.dev'),pausa:(r.j.tables||[]).some(t=>t&&t.session)||(r.j.bookings||[]).some(x=>x&&x.status==='pending')||frnWork((await fvPause(env,u.hostname.endsWith('workers.dev'))).h)?0:FRN_NIGHT}:{})});}")
    s=one(s,"if(!document.hidden||SA.d)salaPoll();},9000)","if((!document.hidden||SA.d)&&(saOn()||!(SA.nx>Date.now())))salaPoll();},9000)",2)
    s=one(s,"SA.err='';r.tables.sort(","SA.err='';SA.nx=r.pausa?Date.now()+r.pausa:0;r.tables.sort(",2)
    return s
srv=server
if __name__=='__main__':
    R='/home/claude/rosso-media/wk/';open(R+sys.argv[2],'w',newline='',encoding='utf8').write(server(open(R+sys.argv[1],newline='',encoding='utf8').read()))
