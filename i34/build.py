#!/usr/bin/env python3
"""I-34 · Ogni tocco sui post lascia nome e ora (31/12/2026, documento dell'ispettore delle 21:05).
Prima «approvato» teneva solo l'ora e «ferma» scriveva la parola fissa «office». Adesso: chi = la persona riconosciuta dall'Office (whoIs, la stessa degli Interruttori); se nessuno è riconosciuto si scrive «PIN del titolare», mai un nome inventato.
Il segreto con cui si chiudono i collegamenti non ha più una parola di riserva: se manca, la funzione si ferma.
Uso: python3 i34/build.py <src> <dst>. Vale su wk338 (vero) e wk338t-n23 (prova). Niente sul sito vero senza la parola di Maurizio."""
import json,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
T={'it':('ripreso','"ok":"approvato","no":"scartato","on":"acceso ogni giorno","off":"spento"','"tT":"Post del tiramisù ogni giorno"'),'fr':('repris','"ok":"approuvé","no":"écarté","on":"allumé chaque jour","off":"éteint"','"tT":"Post du tiramisu chaque jour"')}
def office(v,l):
    a,b,c=T[l];v=one(v,'"go": "'+a+'"}','"go": "'+a+'",'+b+'},'+c)
    # le storie approvate mostrano chi e quando, come i video
    v=one(v,"function queue(){const K=storie(1)+ciro()+sgq()+storie(0),","const soLog=L=>(L||[]).map(g=>'<small class=\"so-lg\">'+(/^(ok|no)$/.test(g.cosa)?(g.cosa==='ok'?'✓ ':'✕ ')+T.mt[g.cosa]+' '+esc(dn(iso(g.ts)))+' '+hm(g.ts):'✏️ '+T.mod+' '+esc(dn(iso(g.ts)))+' '+hm(g.ts)+': '+esc(g.cosa.split(',').map(x=>T.mt[x]||x).join(', ')))+' · '+esc(g.chi==='office'?T.mo:g.chi==='fuori'?T.mx:g.chi)+'</small>').join('');\nfunction queue(){const K=storie(1)+ciro()+sgq()+storie(0),")
    i=v.index("+(p.log||[]).map(g=>'<small class=\"so-lg\">");e="'</small>').join('')";j=v.index(e,i)+len(e);v=v[:i]+'+soLog(p.log)'+v[j:]
    v=one(v,"+(s?' · <span class=\"x\">'+T.stopped+'</span>':'')+'</p>'+L.map((p,i)=>","+(s?' · <span class=\"x\">'+T.stopped+'</span>':'')+'</p>'+soLog(L[0].log)+L.map((p,i)=>")
    return v
def server(s):
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    s=one(s,"||env.META_APP_SECRET||'rosso-office');const km=","||env.META_APP_SECRET||'');if(!base)throw new Error('manca il segreto del server');const km=")
    s=one(s,"?socOffice(env,u,b):socUp(env,b);","?socOffice(env,u,b,null,req):socUp(env,b);")
    s=one(s,"async function socOffice(env,u,b,ctx){","""/* Chi ha toccato, con nome e ora. Senza una persona riconosciuta si dice che è stato usato il PIN: mai un nome inventato. */
const socChi=(env,ts,code,chi,cosa)=>env.DB.prepare('INSERT INTO soc_log(ts,code,chi,cosa) VALUES(?1,?2,?3,?4)').bind(ts,code,chi,cosa).run().catch(()=>{});
async function socOffice(env,u,b,ctx,req){""")
    s=one(s,"now=Date.now(),op=b.op||'get';\n const H=SOC_H,","now=Date.now(),op=b.op||'get',WHO=/^(ok|no|gok|gno|stop|go|gstop|ggo|tira|tiv)$/.test(op)?(await whoIs(env,req,tt,b).catch(()=>null)||{}).n||'PIN del titolare':'';\n const H=SOC_H,")
    s=one(s,"SET stop=?3,who='office',wts=?4 WHERE code=?1 AND test=?2 AND (kind NOT IN ('ciro','storia') OR okt>0)\").bind(String(b.code||''),tt,op==='stop'?1:0,now).run();if(!r.meta.changes)return no('bad');}",
            "SET stop=?3,who=?5,wts=?4 WHERE code=?1 AND test=?2 AND (kind NOT IN ('ciro','storia') OR okt>0)\").bind(String(b.code||''),tt,op==='stop'?1:0,now,WHO).run();if(!r.meta.changes)return no('bad');if(!/^(ciro|storia)-/.test(String(b.code)))await socChi(env,now,String(b.code),WHO,op);}")
    s=one(s,"SET okt=?2,stop=0,at=?3,day=?4 WHERE code=?1 AND okt=0 AND text=?5 AND media=?6 AND cover=?7 AND at=?8\").bind(p.code,now,at,pzDay(at),p.text,p.media,p.cover,p.at).run();if(!r.meta.changes)return no('chg');",
            "SET okt=?2,stop=0,at=?3,day=?4,who=?9,wts=?2 WHERE code=?1 AND okt=0 AND text=?5 AND media=?6 AND cover=?7 AND at=?8\").bind(p.code,now,at,pzDay(at),p.text,p.media,p.cover,p.at,WHO).run();if(!r.meta.changes)return no('chg');await socChi(env,now,p.code,WHO,'ok');")
    s=one(s,"SET okt=-1,stop=1,dup=NULL WHERE code=?1 AND test=?2 AND kind='ciro' AND okt=0\").bind(String(b.code||''),tt).run();if(!r.meta.changes)return no('bad');",
            "SET okt=-1,stop=1,dup=NULL,who=?3,wts=?4 WHERE code=?1 AND test=?2 AND kind='ciro' AND okt=0\").bind(String(b.code||''),tt,WHO,now).run();if(!r.meta.changes)return no('bad');await socChi(env,now,String(b.code),WHO,'no');")
    s=one(s,"'UPDATE soc_post SET okt=?2,stop=0,at=?3,day=?4 WHERE code=?1 AND okt=0 AND media=?5 AND at=?6 AND ord=?7').bind(p.code,now,at,pzDay(at),p.media,p.at,p.ord)","'UPDATE soc_post SET okt=?2,stop=0,at=?3,day=?4,who=?8,wts=?2 WHERE code=?1 AND okt=0 AND media=?5 AND at=?6 AND ord=?7').bind(p.code,now,at,pzDay(at),p.media,p.at,p.ord,WHO)")
    s=one(s,"'UPDATE soc_post SET okt=-1,stop=1,dup=NULL WHERE code=?1 AND okt=0').bind(p.code).run();if(r.meta.changes){k++;","'UPDATE soc_post SET okt=-1,stop=1,dup=NULL,who=?2,wts=?3 WHERE code=?1 AND okt=0').bind(p.code,WHO,now).run();if(r.meta.changes){k++;await socChi(env,now,p.code,WHO,op==='gok'?'ok':'no');")
    s=one(s,"SET stop=?3,who='office',wts=?4 WHERE grp=?1 AND test=?2 AND kind='storia'","SET stop=?3,who=?5,wts=?4 WHERE grp=?1 AND test=?2 AND kind='storia'")
    s=one(s,".bind(String(b.g||''),tt,op==='gstop'?1:0,now).run()",".bind(String(b.g||''),tt,op==='gstop'?1:0,now,WHO).run()")
    s=one(s,"SELECT ?1,code,'office','media,cover' FROM soc_post WHERE test=?2 AND kind='tira' AND at>?1 AND media=?3\").bind(now,tt,c.vid)","SELECT ?1,code,?4,'media,cover' FROM soc_post WHERE test=?2 AND kind='tira' AND at>?1 AND media=?3\").bind(now,tt,c.vid,WHO)")
    # accendere o spegnere il post di ogni giorno: resta scritto chi e quando
    s=one(s,"if(b.reset===true){T.win=SOC_WIN;T.no=SOC_NO;}await socPut(env,tt,cfg);","if(b.reset===true){T.win=SOC_WIN;T.no=SOC_NO;}await socPut(env,tt,cfg);if(T.on!==was)await socChi(env,now,'tira',WHO,T.on?'on':'off');")
    return s
if __name__=='__main__':
    open(sys.argv[2],'w',newline='',encoding='utf8').write(server(open(sys.argv[1],newline='',encoding='utf8').read()))
