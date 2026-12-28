# Numeri › Live con bande, incassi, colori e storico. Uso: build_lv2.py <src> <dst>
import json,re,sys,os
H=os.path.dirname(os.path.abspath(__file__));src,dst=sys.argv[1:3];w=open(src).read();D=json.JSONDecoder()
def rr(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:150]);return s.replace(a,b)
def edit(name,fn):
    global w
    i=w.index('const '+name+'=')+len('const '+name+'=');s,n=D.raw_decode(w[i:]);w=w[:i]+json.dumps(fn(s),ensure_ascii=False)+w[i+n:]
def cut(s,a,b,new=''):
    i=s.index(a);j=s.index(b,i);return s[:i]+new+s[j:]
TX={'it':dict(LOC='it-IT',adesso='Adesso',ieri='Ieri',sett='Sett. scorsa',mese='Mese',daa='Da – a',incassi='incassi online',spesi='spesi oggi',spesa='spesi',riprovo='Non risponde: riprovo da solo',leggo='Leggo…',ordine1='ordine',ordini='ordini',migliore='record',medio='media',budget='di',nobudget='nessun budget acceso',clic='clic',sugli='degli incassi',noinc='nessun incasso',algiorno='media al giorno',giorno='tutta la giornata',visita='visita',visite='visite',contateda='contate dal',soloonline='chi ha accettato le statistiche',consegna='consegna',ritiro='ritiro',noord='Nessun ordine online.',notaeur='Solo gli ordini online accettati. La sala non passa da qui.',nospesa='Nessuna spesa.',notagg='Google aggiorna la spesa con qualche ora di ritardo.',notafb='Facebook e Instagram insieme, contati da Meta.',prima='Mese prima',dopo='Mese dopo',fine='Ora tocca l’ultimo giorno. Inizio:',inizio='Tocca il primo giorno, poi l’ultimo.',persone='persone online',visiteg='visite',media='media oggi'),
'fr':dict(LOC='fr-BE',adesso='Maintenant',ieri='Hier',sett='Sem. dernière',mese='Mois',daa='Du – au',incassi='encaissés en ligne',spesi='dépensés auj.',spesa='dépensés',riprovo='Pas de réponse : je réessaie',leggo='Lecture…',ordine1='cde',ordini='cdes',migliore='record',medio='moy.',budget='de',nobudget='aucun budget actif',clic='clics',sugli='des ventes',noinc='aucune vente',algiorno='moyenne par jour',giorno='toute la journée',visita='visite',visite='visites',contateda='comptées depuis le',soloonline='ceux qui ont accepté les statistiques',consegna='livraison',ritiro='à emporter',noord='Aucune commande en ligne.',notaeur='Seulement les commandes en ligne acceptées. La salle ne passe pas par ici.',nospesa='Aucune dépense.',notagg='Google met à jour la dépense avec quelques heures de retard.',notafb='Facebook et Instagram ensemble, comptés par Meta.',prima='Mois précédent',dopo='Mois suivant',fine='Touchez maintenant le dernier jour. Début :',inizio='Touchez le premier jour, puis le dernier.',persone='personnes en ligne',visiteg='visites',media='moyenne du jour')}
UI=open(H+'/ui.js').read()
def js(lg):
    T=TX[lg]
    def sub(a):
        a=a.replace("'LOC'","'"+T['LOC']+"'")
        for k in sorted(T,key=len,reverse=True): a=a.replace('@'+k,T[k])
        assert not re.search(r'@[a-z]',a),re.search(r'.{30}@[a-z]+',a).group(0);return a
    def f(s):
        # vecchie righe della spesa: sostituite dalle bande
        s=cut(s,"function adsDraw(){","setInterval(adsLive,60000);",sub(UI)+'\n')
        s=rr(s,"adsDraw();if(LVW.ads)liveDraw();}","adsDraw();}")
        i=s.index("+(ROLE==='admin'?'<button type=\"button\" class=\"lva\" id=\"liveA\"");j=s.index("+'<div id=\"liveX\"></div>",i)
        s=s[:i]+"+(ROLE==='admin'?[['liveA','','Facebook'],['liveAG',' gg','Google'],['liveE','',"+json.dumps(T['incassi'],ensure_ascii=False)+"]].map(q=>'<button type=\"button\" class=\"lva'+q[1]+'\" id=\"'+q[0]+'\" aria-label=\"'+q[2]+'\"></button>').join('')+'<div id=\"liveP\" role=\"group\"></div>':'')"+s[j:]
        s=rr(s,"function lvBand(n,neu){const b=$('liveB');","function lvBand(n,neu){const b=H2.p==='now'&&$('liveB');")
        i=s.index("  $('liveW').onclick=()=>{LVW.ads=0;");j=s.index("$('liveS').onclick=",i)
        s=s[:i]+"  $('liveW').onclick=()=>{LVW.ads=LVW.ads==='who'?0:'who';if(H2.p!=='now')return hGo('now');hDraw();};[['liveA','fb'],['liveAG','gg'],['liveE','eur']].forEach(([id,k])=>{if($(id))$(id).onclick=()=>{LVW.ads=LVW.ads===k?0:k;dvib(8);hDraw();};});hDraw();hLoad();"+s[j:]
        s=rr(s,"if(!LIVE||TAB!=='live')return;if(!c)","if(!LIVE||TAB!=='live'||H2.cal)return;if(!c)")
        s=rr(s,"$('liveBS').innerHTML='<b>'+","if(H2.p!=='now')hTop();else{$('liveBM').lastChild.textContent="+json.dumps(T['media'],ensure_ascii=False)+";$('liveBS').innerHTML='<b>'+")
        i=s.index(" const x=$('liveX'),y=$('liveY');");assert s[i-2:i]==';\n' ,repr(s[i-9:i]);s=s[:i-1]+'}'+s[i-1:]
        s=rr(s,"if(!L.graph)x.innerHTML='';else if(!$('liveG'))","if(!LGG())x.innerHTML=H2.p==='now'?'':'<div class=\"lvg lvg0\">'+(H2.err?"+json.dumps(T['riprovo'],ensure_ascii=False)+":"+json.dumps(T['leggo'],ensure_ascii=False)+")+'</div>';else if(!$('liveG'))")
        s=rr(s,"y.innerHTML=LVW.ads?adsList():'<div class","y.innerHTML=(LVW.ads&&LVW.ads!=='who')||H2.p!=='now'?hList():'<div class")
        s=rr(s," liveGraph();if(LGB)lgBig();}\n"," y.querySelectorAll('[data-day]').forEach(b=>b.onclick=()=>{H2.a=H2.b=b.dataset.day;hGo('da');});\n liveGraph();if(LGB)lgBig();}\n")
        # grafico
        s=rr(s,"function liveGraph(){const cv=$('liveG'),G=LIVE&&LIVE.graph;","function liveGraph(){const cv=$('liveG'),G=LGG();")
        s=rr(s,"H=Math.round(Math.min(230,Math.max(120,innerHeight*.23)))","H=Math.round(ROLE==='admin'?Math.min(260,Math.max(118,innerHeight<760?$('liveCard').getBoundingClientRect().bottom-cv.parentNode.getBoundingClientRect().top-(innerWidth>=700&&innerHeight>560?Math.max(110,innerHeight*.2):innerWidth>=700||H2.p==='now'?6:Math.min(120,innerHeight*.17)):innerHeight*.24)):Math.min(230,Math.max(120,innerHeight*.23)))")
        s=rr(s,"pr=big?16:10,","E=G.eur&&G.eur.length?1:0,pr=(big?16:10)+(E?34:0),")
        s=rr(s,"const fh=H-base,cx=W*.5","if(G.days){ticks.length=0;const kk=Math.max(1,Math.ceil((big?56:48)/(gw*G.step/Math.max(1,t1-t0))));for(let i=i1;i>=i0;i-=kk)ticks.push(G.from+i*G.step);}\n const mE=E?hTop2(G,t0,t1):0,Ye=v=>pt+gh*(1-v/(mE||1));const fh=H-base,cx=W*.5") if False else s
        # le tacche dei giorni vanno decise prima di disegnare la griglia
        s=rr(s,"t<=t1;t+=xs)ticks.push(t);","t<=t1&&!G.days;t+=xs)ticks.push(t);if(G.days){const kk=Math.max(1,Math.ceil((big?56:48)/Math.max(1,gw*G.step/Math.max(1,t1-t0))));for(let i=i1;i>=i0;i-=kk)ticks.push(G.from+i*G.step);}\n const mE=E?hTop2(G,t0,t1):0,Ye=v=>pt+gh*(1-v/(mE||1)),tl=t=>G.days?hFmt(G.days[Math.round((t-G.from)/G.step)]||G.days[0],{day:'numeric',month:'numeric'}):lgHM(t);")
        s=rr(s,"const ys=mx<=10&&(big||mx<=5)?1:5,","const ys=mx<=10&&(big||mx<=5)?1:[5,10,20,25,50,100,200,250,500,1000,2500,5000].find(k=>gh*k/mx>=(big?18:14))||10000,")
        s=rr(s,"ticks.forEach(t=>{const s=lgHM(t),","ticks.forEach(t=>{const s=tl(t),")
        s=rr(s,"x.textAlign='center';ticks.forEach(t=>{const s=tl(t)","if(mE){x.textAlign='left';x.fillStyle='#67e8f9';for(let k=0;k<=4;k++){const v=mE*k/4;if(big||k===0||k===2)x.fillText((v%1?v.toFixed(1).replace('.',','):v)+' €',W-pr+5,Ye(v));}}\n x.textAlign='center';ticks.forEach(t=>{const s=tl(t)")
        s=rr(s,"for(let i=i0;i<=i1;i++)P.push([X(G.from+i*G.step),Y(G.pts[i])]);","for(let i=i0;i<=i1;i++)if(G.pts[i]!=null)P.push([X(G.from+i*G.step),Y(G.pts[i])]);")
        s=rr(s,"x.strokeStyle='#dcfce7';x.lineWidth=1;x.shadowBlur=0;x.stroke();","x.strokeStyle='#dcfce7';x.lineWidth=1;x.shadowBlur=0;x.stroke();if(mE)hLines(x,G,X,Ye,big,W);")
        i=s.index("(G.orders||[]).forEach(o=>{if(o.t<t0");j=s.index("lgOv(cv,G,{pl,pr",i);b=s[i:j]
        b=b.replace("py=Y(at(o.t))","sE=(G.eur||[]).find(e=>e[0]==='eur'),py=mE&&sE?Ye(sE[1].reduce((a,p)=>p[0]<=o.t?p[1]:a,0)):Y(at(o.t))").replace("#22c55e","#22d3ee").replace("#04130a","#04222a");s=s[:i]+b+s[j:]
        s=rr(s,"x.save();x.beginPath();x.rect(M.pl-3,0,M.W-M.pl+3,M.base+6);x.clip();const len","if(pts.some(v=>v!=null)){x.save();x.beginPath();x.rect(M.pl-3,0,M.W-M.pl+3,M.base+6);x.clip();const len")
        s=rr(s,"x.lineTo(PX(a1),PY(a1));x.stroke();}x.restore();","x.lineTo(PX(a1),PY(a1));x.stroke();}x.restore();}")
        s=rr(s,"if(M.i1===n-1&&PX(n-1)<=M.W)","if(G.live&&M.i1===n-1&&PX(n-1)<=M.W)")
        i=s.index("const L=[[lgHM(t),'#bbf7d0','600 13px']");j=s.index("Object.entries(cnt)",i)
        s=s[:i]+"const L=[[G.days?hFmt(G.days[i],{weekday:'long',day:'numeric',month:'long'}):lgHM(t),'#bbf7d0','600 13px']];if(v!=null)L.push([v+' '+(G.days?"+json.dumps(T['visiteg'],ensure_ascii=False)+":"+json.dumps(T['persone'],ensure_ascii=False)+"),'#4ade80','800 19px']);(G.eur||[]).forEach(e=>{const z=G.days?(e[1][i]||[0,0])[1]:e[1].reduce((a,p)=>p[0]<=t+G.step/2?p[1]:a,0);L.push([({fb:'Facebook',gg:'Google',eur:"+json.dumps(T['incassi'].capitalize(),ensure_ascii=False)+"})[e[0]]+' '+eur(z),({fb:'#8fb0ff',gg:'#ff9d93',eur:'#67e8f9'})[e[0]],'800 14px']);});const l0=L.length;\n "+s[j:]
        s=rr(s,"if(L.length===2)L.push(","if(L.length===2&&!E0(G))L.push(")
        s=rr(s,"function lgDraw(now,ov){","const E0=G=>!!(G.days||(G.eur&&G.eur.length));\nfunction lgDraw(now,ov){")
        s=rr(s,"const l0=L.length;\n ","\n ")
        # a tutto schermo
        s=rr(s,"const LG_MIN=1200000;","const lgMin=()=>{const G=LGG();return G&&G.days?Math.min(2,G.days.length-1)*864e5:1200000;},lgPad=()=>{const G=LGG();return G&&G.eur&&G.eur.length?34:0;};")
        s=s.replace("LG_MIN","lgMin()")
        s=rr(s,"if(LGB||!LIVE||!LIVE.graph)return;","if(LGB||!LGG())return;")
        s=rr(s,"const G=LIVE.graph,end=G.from+(G.pts.length-1)*G.step;LGB={a:end-10800000,b:end,names:0,sel:null,till:0,m:180};","const G=LGG(),end=G.from+(G.pts.length-1)*G.step;LGB={a:G.live?end-10800000:G.from,b:end,names:0,sel:null,till:0,m:G.live?180:0};if(!G.live){d.classList.add('hist');$('liveGN').textContent='· '+(hRange(H2.p)?hSp(...hRange(H2.p)):'');$('liveGN').id='';}")
        s=s.replace("LIVE.graph","LGG()").replace("function LGG(){if(!LIVE)return null;if(H2.p==='now'){const G=LGG();","function LGG(){if(!LIVE)return null;if(H2.p==='now'){const G=LIVE.graph;")
        s=s.replace("el.clientWidth-52","el.clientWidth-52-lgPad()")
        return s
    return f
edit('OFFICE_JS',js('it'));edit('OFFICE_JS_FR',js('fr'))
m=json.dumps('/* Ticket (27/12/2026):',ensure_ascii=False)[1:-1];assert m in w
w=w.replace(m,json.dumps(open(H+'/ui.css').read()+"#liveBig.hist .lgb-f [data-m],#liveBig.hist .lgb-n{display:none}.lvg0{display:flex;align-items:center;justify-content:center;min-height:118px;color:#86efac;font:600 14px/1.3 Inter,system-ui,sans-serif}\n",ensure_ascii=False)[1:-1]+m)
w=rr(w,"async function ofAdsSrc(env,",open(H+'/srv.js').read()+"async function ofAdsSrc(env,")
w=rr(w,"if(p==='/api/banco/adslive')return PZJ(await ofAdsLive(env));","if(p==='/api/banco/adslive')return PZJ(await ofAdsLive(env));\nif(p==='/api/banco/livehist')return PZJ(await ofLiveHist(env,h,b));")
open(dst,'w').write(w)
