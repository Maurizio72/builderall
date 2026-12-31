#!/usr/bin/env python3
"""«Pausa fino a un'ora, e intanto si ordina per dopo» (Maurizio 31/12/2026 10:30: «mettere in pausa il pranzo ma la gente può prendere gli ordini dalle 18 di oggi»).
La pausa resta una sola e vive in YouFive (duration 'until'). Qui si segna solo che, per QUELLA fine, il sito continua a prendere ordini per dopo.
Le altre pause (1 ora, 2 ore, 1 giorno, finché non riapro, chiusure programmate) restano identiche."""
import json,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
SRV=r"""/* «Fino alle 18:00, e intanto si ordina per dopo» (31/12/2026): vale solo per la pausa che finisce proprio a quell'ora. Pausa tolta o cambiata altrove = non vale più. */
async function pzDopo(env,test,end){if(!end)return false;try{const r=await env.DB.prepare("SELECT v FROM office_cfg WHERE test=?1 AND k='dopo'").bind(test?1:0).first();return !!r&&Date.parse(r.v)===Date.parse(end);}catch(e){return false;}}
async function pzPre(env,test,at,who){const t=new Date(),day=pzDay();if(!/^\d\d:(00|30)$/.test(at)||at<=soHm(soNow().m))return SOJ({ok:false,reason:'PAUSE_PAST'});
 let z=await fvPause(env,test,true);if(!z.ok)return SOJ({ok:false,reason:z.err||'five'});const end=day+'T'+at;
 /* Una chiusura programmata che comincia prima di quell'ora terrebbe chiuso anche dopo: chi sceglie l'ora la sostituisce (lo schermo lo dice prima). */
 for(const p of (z.p||[]).filter(p=>p.scope==='orders'&&Date.parse(p.from)>Date.now()&&fvzL(p.from)<=end)){z=await fvPause(env,test,true,{scope:'orders',duration:'unplan',planId:p.id});if(!z.ok&&z.err!=='PAUSE_PLAN_NOT_FOUND')return SOJ({ok:false,reason:z.err||'five'});}
 await env.DB.prepare('CREATE TABLE IF NOT EXISTS office_cfg (test INTEGER,k TEXT,v TEXT,who TEXT,ts INTEGER,PRIMARY KEY(test,k))').run();
 z=await fvPause(env,test,true,{scope:'orders',duration:'until',at:end});if(!z.ok)return SOJ({ok:false,reason:z.err||'five'});
 await env.DB.prepare("INSERT INTO office_cfg (test,k,v,who,ts) VALUES (?1,'dopo',?2,?3,?4) ON CONFLICT(test,k) DO UPDATE SET v=?2,who=?3,ts=?4").bind(test?1:0,String(z.o),who,t.getTime()).run();
 return SOJ({ok:true,pause:!!z.o,pre:await pzDopo(env,test,z.o),pzf:(await soState(env,test)).slots[0]||'',puntil:z.o,dpause:!!z.d,dpuntil:z.d,plan:z.p});}
"""
JS=r"""
/* Pausa fino a un'ora di oggi: chiudo adesso, i clienti ordinano già per dopo. */
const PDT=__T__,pdPlan=t=>(OS.plan||[]).filter(p=>p.scope==='orders'&&plL(p.from)<=plL(Date.now()).slice(0,10)+'T'+t);
const pdX=()=>'<button type="button" class="b bg" data-pzd="">✕ '+PLT.back+'</button>';
const pdCard=()=>{const t=OS.pzt,p=t?pdPlan(t):[];return '<div class="card pz-n" style="margin:10px 0"><b>'+PDT.z+'</b><small style="display:block;margin:12px 0 0">🍽 <b>'+PDT.h+'</b> '+PDT.s+'</small><div class="nd">'+OS.pzh.map(x=>'<button type="button" data-pdo="'+x+'" class="'+(t===x?'on':'')+'" aria-pressed="'+(t===x)+'">'+x+'</button>').join('')+'</div>'+(t?'<div class="sum" role="status">'+PDT.r.split('{t}').join(t)+(p.length?'<br>'+PDT.p.replace('{p}',p.map(q=>plF(q.until?PLT.lp:PLT.lo,plW(plL(q.from)),q.until?plW(plL(q.until)):'')).join(' · ')):'')+'</div><div class="sv-g">'+pdX()+'<button type="button" class="b br" data-pdo="ok">'+PDT.ok.replace('{t}',t)+'</button></div>':'<small style="display:block;margin:16px 0 0">⏱ <b>'+PDT.d+'</b> '+PDT.ds+'</small><div class="sv-g">'+PDT.k.map(x=>'<button type="button" class="b bk" data-pzd="'+x[0]+'">'+x[1]+'</button>').join('')+'</div><div class="sv-g" style="grid-template-columns:1fr!important;margin:0">'+pdX()+'</div>')+'</div>';};
/* Le due conferme: la pausa c'è, e il cliente trova davvero quell'ora (la dice il server, non lo schermo). */
const pdOk=()=>{if(!OS.pause)return '';const a=OS.pre?PDT.c1.replace('{t}',plL(OS.puntil).slice(11)):PDT.f+' · '+pzTill(OS.puntil),k=!OS.pre||!OS.pzf;return '<div class="pd-ok'+(k?' ko':'')+'" role="status"><b>'+(OS.pre?'✓ ':'⏸ ')+a+'</b><b>'+(OS.pre?OS.pzf?'✓ '+PDT.c2.replace('{t}',OS.pzf):'⚠️ '+PDT.c0:PDT.f2)+'</b></div>';};
async function pdGo(v,b){if(v!=='ok'){OS.pzt=v;return renderServ();}b.disabled=true;const r=await api0('sopause',{scope:'orders',duration:'dopo',at:OS.pzt});if(r.ok){pzSet(r);OS.sm='';OS.pzq='';OS.pzt='';}else OS.sm=PLT.e[r.reason]||PLT.e.five;renderServ();}
"""
T={'it':{'c1':'Pausa attiva fino alle {t}','c2':'Sul sito si ordina già. Primo orario: {t}','c0':'Sul sito non c’è nessun orario libero','f':'Ordini fermi','f2':'Il sito non prende ordini','z':'⏸ Pausa ordini (app e sito)','d':'Oppure per quanto tempo?','ds':'Il sito non prende ordini finché dura.','k':[['1h','1 ora'],['2h','2 ore'],['1d','1 giorno'],['indefinite','Finché non riapro']],'h':'Riapro oggi alle…','s':'Chiudo adesso. I clienti ordinano già per quell’ora e dopo.','r':'Adesso fermo. Si riapre da solo alle {t}. Sul sito si ordina già per le {t} e dopo. App e tavoli aspettano le {t}.','p':'Tolgo la chiusura programmata: {p}.','ok':'✓ Pausa fino alle {t}','on':'Pausa fino alle {t} · sul sito si ordina già per dopo'},
'fr':{'c1':'Pause active jusqu’à {t}','c2':'Sur le site, on commande déjà. Premier horaire : {t}','c0':'Aucun horaire libre sur le site','f':'Commandes en pause','f2':'Le site ne prend pas de commandes','z':'⏸ Pause commandes (appli et site)','d':'Ou pour combien de temps ?','ds':'Le site ne prend aucune commande pendant ce temps.','k':[['1h','1 heure'],['2h','2 heures'],['1d','1 jour'],['indefinite','Jusqu’à réouverture']],'h':'Je rouvre aujourd’hui à…','s':'Je ferme maintenant. Les clients commandent déjà pour cette heure et après.','r':'En pause maintenant. Réouverture automatique à {t}. Sur le site, on commande déjà pour {t} et après. L’appli et les tables attendent {t}.','p':'La fermeture programmée est retirée : {p}.','ok':'✓ Pause jusqu’à {t}','on':'Pause jusqu’à {t} · sur le site, on commande déjà pour après'}}
def server(s):
    s=one(s,"async function soState(env,test,fresh){",SRV+"async function soState(env,test,fresh){")
    s=one(s,"const pause=!!PZS.o,dpause=!!PZS.d;const n=soNow(),H=PZS.h;","const pause=!!PZS.o,dpause=!!PZS.d,pre=pause&&ov!=='closed'&&await pzDopo(env,test,PZS.o),preT=pre?fvzL(PZS.o):'',pIn=iso=>{const f=fvzIn(PZS.p,'orders',iso);return pre?t=>f(t)||iso+'T'+t<preT:f;};const n=soNow(),H=PZS.h;")
    s=one(s,"if(ov!=='closed'&&!pause){for(const [a,b] of sl){if(n.m>=a&&n.m<b-soLast(b))open=true;}","if(ov!=='closed'&&(!pause||pre)){for(const [a,b] of sl){if(n.m>=a&&n.m<b-soLast(b))open=!pre;}")
    s=one(s,"cT=fvzIn(PZS.p,'orders',today),cM=fvzIn(PZS.p,'orders',tom),","cT=pIn(today),cM=pIn(tom),")
    s=one(s,"if(ov==='open'&&!open){open=true;}","if(ov==='open'&&!open&&!pre){open=true;}")
    s=one(s,"o=fvzIn(PZS.p,'orders',iso),v=fvzIn(PZS.p,'delivery',iso)","o=pIn(iso),v=fvzIn(PZS.p,'delivery',iso)")
    s=one(s," return {open,slots,pause,puntil:PZS.o,"," return {open,slots,pause,pre,pzh:soSlots(H,pzDay(),n.m+1).filter(t=>/:(00|30)$/.test(t)),puntil:PZS.o,")
    s=one(s,"days:st.days,pause:st.pause,puntil:st.puntil,","days:st.days,pause:st.pause&&!st.pre,puntil:st.puntil,")
    s=one(s,"if(st.pause||st.closed)return SOJ({ok:false,reason:'closed'});if(mode==='delivery'","if(st.pause&&!st.pre||st.closed)return SOJ({ok:false,reason:'closed'});if(mode==='delivery'")
    s=one(s,"pause:st.pause,puntil:st.puntil,dpause:st.dpause,dpuntil:st.dpuntil,plan:st.plan,open:st.open,hrs:","pause:st.pause,pre:st.pre,pzf:st.pre?st.slots[0]||'':'',pzh:st.pzh,puntil:st.puntil,dpause:st.dpause,dpuntil:st.dpuntil,plan:st.plan,open:st.open,hrs:")
    s=one(s,"duration=String(b.duration||'');const T=/^\\d{4}","duration=String(b.duration||'');if(scope==='orders'&&duration==='dopo')return pzPre(env,test,String(b.at||''),'office');const T=/^\\d{4}")
    s=one(s,"\\n.pz-n .sv-g{grid-template-columns:1fr 1fr!important}","\\n.pd-ok{margin:10px 0 12px;padding:13px 14px;border-radius:14px;border:2px solid #18a957;background:rgba(24,169,87,.16);box-shadow:0 0 18px rgba(24,169,87,.25);color:#fff}.pd-ok b{display:block;font-size:1.12rem;line-height:1.35}.pd-ok b+b{margin-top:7px}.pd-ok.ko{border-color:#ff5a62;background:#331317;box-shadow:none}\\n.pz-n .sv-g{grid-template-columns:1fr 1fr!important}")
    return s
def office(v,l):
    v=one(v,"const pzSet=r=>{OS.pause=r.pause;","const pzSet=r=>{OS.pause=r.pause;OS.pre=!!r.pre;OS.pzf=r.pzf||'';if(Array.isArray(r.pzh))OS.pzh=r.pzh;")
    v=one(v,"const pzAsk=()=>OS.pzq?'<div class=\"card\"","const pzAsk=()=>OS.pzq==='orders'&&(OS.pzh||[]).length?pdCard():OS.pzq?'<div class=\"card\"")
    v=one(v,"/* La scelta resta in vista:",JS.strip('\n').replace('__T__',json.dumps(T[l],ensure_ascii=False))+"\n/* La scelta resta in vista:")
    v=one(v,"OS.enr||(OS.pause?","OS.enr||(OS.pause&&OS.pre?PDT.on.replace('{t}',plL(OS.puntil).slice(11)):OS.pause?")
    a=v.index("(OS.pause?'<button type=\"button\" class=\"tk-pz\" data-go=\"serv\">⏸ '+")+len("(OS.pause?'<button type=\"button\" class=\"tk-pz\" data-go=\"serv\">⏸ '+");e=v.index("+'</button>'",a);v=v[:a]+"(OS.pre?PDT.on.replace('{t}',plL(OS.puntil).slice(11)):"+v[a:e]+")"+v[e:]
    v=one(v,"el.querySelectorAll('[data-pzd]')","el.querySelectorAll('[data-pdo]').forEach(x=>x.onclick=()=>pdGo(x.dataset.pdo,x));el.querySelectorAll('[data-pzd]')")
    v=one(v,"OS.pzq=OS.pzq===scope?'':scope;","OS.pzq=OS.pzq===scope?'':scope;OS.pzt='';")
    i=v.index("let h='<div class=\"card\"><b>'+");j=v.index("+'</b>'+pzAsk()",i);assert j-i<80;v=v[:j]+"+'</b>'+pdOk()+pzAsk()"+v[j+len("+'</b>'+pzAsk()"):]
    return v
def srv(s):
    s=server(s)
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    return s
if __name__=='__main__':open(sys.argv[2],'w',newline='',encoding='utf8').write(srv(open(sys.argv[1],newline='',encoding='utf8').read()))
