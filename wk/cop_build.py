# Copertine dei reel già usciti + registro delle modifiche ai post approvati (30/12/2026). Da wk312 a wk313 (vero), da wk310t-r1030 a wk313t (prova).
import json
W='/home/claude/rosso-media/wk/'
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:110]);return s.replace(a,b)
SRV=r"""/* Copertina di un reel già uscito (30/12/2026, Maurizio: «voglio che sistemi le cover di quelli precedenti»). Una riga in soc_job per ogni lavoro, con chi l'ha approvato: senza «ok» non parte.
   «lista» legge i reel della Pagina, «cop» mette la copertina: non pubblica, non cancella, non tocca testo o video. Ripeterla rimette la stessa immagine. */
async function socJob(env,tt){try{const D=env.DB,now=Date.now();if(!await D.prepare("SELECT 1 AS n FROM sqlite_master WHERE type='table' AND name='soc_job'").first())return;await D.prepare("UPDATE soc_job SET st='wait' WHERE test=?1 AND st='run' AND nx<?2").bind(tt,now-3e5).run();
  const Q=(await D.prepare("SELECT * FROM soc_job WHERE test=?1 AND st='wait' AND nx<=?2 ORDER BY ts,id LIMIT 2").bind(tt,now).all()).results||[];if(!Q.length)return;const cfg=await socCfg(env,tt),c=await socConn(env,tt,cfg),fine=(j,st,x)=>D.prepare('UPDATE soc_job SET st=?2,err=?3,res=?4,nx=?5 WHERE id=?1').bind(j.id,st,x.err||null,x.res||null,x.nx||Date.now()).run();
  for(const j of Q){if(!(await D.prepare("UPDATE soc_job SET st='run',nx=?2,try=try+1 WHERE id=?1 AND st='wait'").bind(j.id,now).run()).meta.changes)continue;const ko=m=>fine(j,j.try<3&&!/^!/.test(m)?'wait':'err',{err:m.replace(/^!/,''),nx:Date.now()+6e4});
   try{if(!j.ok){await ko('!manca l’approvazione');continue;}if(!c.p){await ko('Pagina non collegata');continue;}const tok=c.p.tok;
    if(j.kind==='lista'){const r=await socMeta(tok,c.p.id+'/video_reels?fields=id,description,updated_time,permalink_url&limit=50',null,20000);if(!r.j){await ko(r.err||r.lost);continue;}await fine(j,'done',{res:JSON.stringify((r.j.data||[]).map(v=>({id:v.id,t:v.updated_time,l:v.permalink_url,d:String(v.description||'').slice(0,160)})))});continue;}
    if(j.kind!=='cop'||!/^\d{5,25}$/.test(j.vid||'')||!ciUrl(cfg,j.img,'jpg')){await ko('!lavoro scritto male');continue;}
    const g=await ciGet(j.img,0,SOC_MAXI+1);if(g.b>SOC_MAXI||g.b<100){await ko('!copertina oltre 8 MB');continue;}const id=meHex(16),x=await ciPut(env,id,g.r,0,g.b);if(x.first[0]!==0xff||x.first[1]!==0xd8){await ko('!la copertina non è un JPEG');continue;}await env.SITE.put('soc_m_'+id,JSON.stringify({t:'image/jpeg',b:g.b,n:x.n}));
    const w=await socCov(env,tok,j.vid,id);if(w){await ko('Facebook: '+w);continue;}const v=await socMeta(tok,j.vid+'?fields=permalink_url,thumbnails%7Bid,is_preferred,width,height%7D'),T=v.j&&v.j.thumbnails&&v.j.thumbnails.data||[],l=String(v.j&&v.j.permalink_url||'');
    await fine(j,'done',{res:JSON.stringify({link:/^https:/.test(l)?l:'https://www.facebook.com'+(l[0]==='/'?l:'/reel/'+j.vid),scelta:(T.find(t=>t.is_preferred)||{}).id||'',quante:T.length,lette:!!v.j,img:id})});await D.prepare('INSERT INTO soc_log(ts,code,chi,cosa) VALUES(?1,?2,?3,?4)').bind(Date.now(),'fb-'+j.vid,j.ok,'cover').run();
   }catch(e){await ko(socSay(e));}}}catch(e){}}
"""
TX={'it':{"mod":"Modificato","mt":{"text":"testo","at":"ora","media":"file","cover":"copertina","stop":"fermato","go":"ripreso"},"mo":"dall’Office","mx":"da fuori dell’Office"},
'fr':{"mod":"Modifié","mt":{"text":"texte","at":"heure","media":"fichier","cover":"couverture","stop":"arrêté","go":"repris"},"mo":"depuis l’Office","mx":"hors de l’Office"}}
def office(s,l):
    i=s.index("const SOC=(()=>{const T=")+len("const SOC=(()=>{const T=");T,k=json.JSONDecoder().raw_decode(s[i:])
    for a,b in TX[l].items():
        assert a not in T,a;T[a]=b
    s=s[:i]+json.dumps(T,ensure_ascii=False)+s[i+k:]
    return one(s,"+T.stopped+'</b></span>':'')+p.out.map(ST).join('')","+T.stopped+'</b></span>':'')+(p.log||[]).map(g=>'<small class=\"so-lg\">✏️ '+T.mod+' '+esc(dn(iso(g.ts)))+' '+hm(g.ts)+': '+esc(g.cosa.split(',').map(x=>T.mt[x]||x).join(', '))+' · '+esc(g.chi==='office'?T.mo:g.chi==='fuori'?T.mx:g.chi)+'</small>').join('')+p.out.map(ST).join('')")
def srv(src):
    w=open(W+src).read();L=w.split('\n')
    for n,l in enumerate(L):
        for v,k in(('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
            if l.startswith(v):
                i=len(v);t,e=json.JSONDecoder().raw_decode(l[i:]);L[n]=l[:i]+json.dumps(office(t,k),ensure_ascii=False)+l[i+e:]
    w='\n'.join(L)
    w=one(w,'"CREATE TABLE IF NOT EXISTS soc_ok(','"CREATE TABLE IF NOT EXISTS soc_job(id TEXT PRIMARY KEY,test INTEGER,kind TEXT,vid TEXT,img TEXT,ok TEXT,st TEXT DEFAULT \'wait\',try INTEGER DEFAULT 0,nx INTEGER DEFAULT 0,err TEXT,res TEXT,ts INTEGER)","CREATE TABLE IF NOT EXISTS soc_log(ts INTEGER,code TEXT,chi TEXT,cosa TEXT)","CREATE INDEX IF NOT EXISTS soc_log_i ON soc_log(code,ts)","CREATE TABLE IF NOT EXISTS soc_ok(')
    w=one(w,"['reel','INTEGER'],['ia','INTEGER']])","['reel','INTEGER'],['ia','INTEGER'],['who','TEXT'],['wts','INTEGER']])")
    # Registro: scatta nell'archivio stesso, quindi vede anche chi scrive senza passare dall'Office.
    w=one(w,"throw e;}SOC_T.add(env.DB);}","throw e;}await env.DB.prepare(SOC_TRG).run();SOC_T.add(env.DB);}")
    w=one(w,"async function socTab(env){","""/* Un post approvato che cambia lascia scritto chi, cosa e quando (ispettore, 30/12/2026). */
const SOC_TRG="CREATE TRIGGER IF NOT EXISTS soc_mod AFTER UPDATE ON soc_post WHEN OLD.okt>0 AND (NEW.text IS NOT OLD.text OR NEW.at IS NOT OLD.at OR NEW.media IS NOT OLD.media OR NEW.cover IS NOT OLD.cover OR NEW.stop IS NOT OLD.stop) BEGIN INSERT INTO soc_log(ts,code,chi,cosa) VALUES(CAST(unixepoch('subsec')*1000 AS INTEGER),NEW.code,CASE WHEN NEW.wts IS NOT OLD.wts THEN COALESCE(NEW.who,'fuori') ELSE 'fuori' END,trim(CASE WHEN NEW.text IS NOT OLD.text THEN 'text,' ELSE '' END||CASE WHEN NEW.at IS NOT OLD.at THEN 'at,' ELSE '' END||CASE WHEN NEW.media IS NOT OLD.media THEN 'media,' ELSE '' END||CASE WHEN NEW.cover IS NOT OLD.cover THEN 'cover,' ELSE '' END||CASE WHEN NEW.stop IS NOT OLD.stop THEN CASE WHEN NEW.stop=1 THEN 'stop,' ELSE 'go,' END ELSE '' END,',')); END";
async function socTab(env){""")
    w=one(w,"""\"UPDATE soc_post SET stop=?3 WHERE code=?1 AND test=?2 AND (kind<>'ciro' OR okt>0)\").bind(String(b.code||''),tt,op==='stop'?1:0)""","""\"UPDATE soc_post SET stop=?3,who='office',wts=?4 WHERE code=?1 AND test=?2 AND (kind<>'ciro' OR okt>0)\").bind(String(b.code||''),tt,op==='stop'?1:0,now)""")
    w=one(w,"/* Ogni minuto, dal cron che già c'è. Spento:",SRV+"/* Ogni minuto, dal cron che già c'è. Spento:")
    w=one(w,"socCiro(env,0,0,ev.scheduledTime)])","socCiro(env,0,0,ev.scheduledTime),socJob(env,0)])")
    w=one(w,"await socCiro(env,tt,1);await socTick(env,tt,site);","await socCiro(env,tt,1);await socJob(env,tt);await socTick(env,tt,site);")
    w=one(w," let W=null,pv='',we='';"," const LG=((await env.DB.prepare('SELECT code,ts,chi,cosa FROM soc_log WHERE ts>?1 ORDER BY ts DESC LIMIT 60').bind(now-30*864e5).all()).results||[]);for(const p of P){const g=LG.filter(x=>x.code===p.code).slice(0,3);if(g.length)p.log=g;}\n let W=null,pv='',we='';")
    w=one(w,".so-w{display:grid;",".so-lg{display:block;color:#9aa4b2;font-size:.78rem;line-height:1.3;margin:2px 0}.so-w{display:grid;")
    return w
open(W+'wk313.js','w').write(srv('wk312.js'));open(W+'wk313t.js','w').write(srv('wk310t-r1030.js'))
