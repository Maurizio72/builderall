# Arrivi senza cookie: due righe nel grafico Live. Uso: build.py src dst (src = server vero bd0a69954fed, o server di prova)
import sys,os,json
D=os.path.dirname(os.path.abspath(__file__));src,dst=sys.argv[1:3]
s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
r('async function ofTrack(req,env,u){',open(D+'/server.js',encoding='utf8').read()+'async function ofTrack(req,env,u){')
r("o.gcl?1:0,o.fbc?1:0,S(o.ref,60),S(o.land,80),S(o.end,12)).run();}","o.gcl?1:0,o.fbc?1:0,o.rin?'interno':S(o.ref,60),S(o.land,80),S(o.end,12)).run();}")
# la pagina dice se ci si arriva da una pagina nostra: serve a contare la stessa cosa dalle due parti
r("OUT=OUT.replace(/\\/img\\/(v2js|v3js|v3jt)\\.png/g,","OUT=OUT.replace(\"if(ref===location.hostname)ref='';\",()=>\"var rin=ref===location.hostname||/^accounts[.]google[.]/.test(ref)?1:0;if(ref===location.hostname)ref='';\").replace(',ref:ref,land:(',()=>OUT.includes(\"if(ref===location.hostname)ref='';\")?',ref:ref,rin:rin,land:(':',ref:ref,land:(');\nOUT=OUT.replace(/\\/img\\/(v2js|v3js|v3jt)\\.png/g,")
r("OUT=beacOff(lkHtml(await hrSwap(env,test,await fvSwap(env,test,ctx,OUT)),true));return new Response(OUT.split('__ORIGIN__').join(u.origin),{headers:{...HD,","OUT=beacOff(lkHtml(await hrSwap(env,test,await fvSwap(env,test,ctx,OUT)),true));arCount(req,env,u,ctx,test);return new Response(OUT.split('__ORIGIN__').join(u.origin),{headers:{...HD,'cache-control':'no-cache',")
r(" const out=k=>({tot:r2(S[k].tot),"," const ar=await arRead(env,h,days).catch(()=>({since:null}));\n const out=k=>({tot:r2(S[k].tot),")
r("days:one?null:days,since:fd,arr,","days:one?null:days,since:fd,arr,ar,ck:h==='rossopizzeria.be'?'2026-12-27':null,")
r(".chx-b{display:flex;gap:4px;",".chlg{display:flex;gap:6px;overflow-x:auto;padding:5px 4px 0;background:#0b0f16;border-top:1px solid #1b2330;scrollbar-width:none}.chlg::-webkit-scrollbar{display:none}.chlg+.chx-b{border-top:0}.chlg button{flex:0 0 auto;min-height:36px;border-radius:9px;border:1px solid #2a3240;background:#121824;color:#fff;padding:0 10px;display:flex;align-items:center;gap:7px;font:700 12px/1.15 Inter,system-ui,sans-serif;white-space:nowrap}.chlg i{width:16px;border-top:3px solid var(--c)}.chlg .n i{border-top-style:dashed}.chlg b{font-size:14px}.chlg button[aria-pressed=false]{opacity:.45}.chlg button[aria-pressed=false] span{text-decoration:line-through}.chlg.low{position:absolute;right:4px;top:3px;z-index:2;padding:0;border:0;background:none;gap:5px;overflow:visible}.chlg.low button{position:relative;min-height:26px;padding:0 7px;gap:5px;border-radius:8px}.chlg.low button::after{content:'';position:absolute;inset:-4px -2px -12px}.chlg.low i{width:14px;border-top-width:2px}#liveGB:has(.chlg.low) .chx-r{left:8px}@media(max-width:349px){.chlg.low{gap:3px;right:2px}.chlg.low button{padding:0 5px;gap:4px;font-size:11px}#liveGB:has(.chlg.low) .chx-r{font-size:11px}}.chlg.low b{font-size:13px}.chx-b{display:flex;gap:4px;")
T={'it':dict(si='sì',nn='no',ac='hanno accettato',no='non hanno accettato',ord='Ordinato',day='oggi',mk='da qui si contano solo i cookie accettati',ar='arrivi',ra='arrivati',re='accettati',ra1='arr.',re1='acc.',arr='Arrivi',vis="row('Visite',q.p==null",nv="row('Hanno accettato',q.p==null",dz='Vedi i giorni',note='Arrivi = quante volte la pagina viene aperta. Chi torna conta di nuovo.'),
   'fr':dict(si='oui',nn='non',ac='ont accepté',no='n’ont pas accepté',ord='Commandé',day='aujourd’hui',mk='à partir d’ici, seuls les cookies acceptés comptent',ar='arrivées',ra='arrivés',re='acceptés',ra1='arr.',re1='acc.',arr='Arrivées',vis="row('Visites',q.p==null",nv="row('Ont accepté',q.p==null",dz='Voir les jours',note='Arrivées = nombre d’ouvertures de la page. Qui revient compte de nouveau.')}
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    t=T[l];p=s.index('const '+k+'="');q=s.index('\n',p);raw=s[p+len('const '+k+'='):q].rstrip('\r');m=json.loads(raw.rstrip(';'))
    def z(a,b,n=1):
        global m
        assert m.count(a)==n,(k,m.count(a),a[:100]);m=m.replace(a,b)
    # le righe spente si ricordano sul telefono, come il suono
    z("localStorage.setItem('of_live',JSON.stringify({snd:LVW.snd}))","localStorage.setItem('of_live',JSON.stringify({snd:LVW.snd,hid:CH.h}))")
    z("CH={a:0,b:0,","CH={h:(()=>{try{return JSON.parse(localStorage.getItem('of_live')||'{}').hid||{};}catch(e){return {};}})(),a:0,b:0,")
    # dati dei giorni
    z("q:r.arr?r.arr[f+i]:null,","q:r.arr?r.arr[f+i]:null,n:r.ar&&r.ar.na?r.ar.na[f+i]:null,")
    z("CH.dat=Date.now();CH.L=chMid(CH.days[0].d);","CH.dat=Date.now();CH.ck=r.ck;CH.L=chMid(CH.days[0].d);")
    # disegno
    i=m.index('function chPaint(ky)');j=m.index('/* Striscia di tutta la storia',i);c=m[i:j]
    def w(a,b,n=1):
        global c
        assert c.count(a)==n,(k,c.count(a),a[:100]);c=c.replace(a,b)
    w("for(const k of ['fb','gg','eur'])","for(const k of KS)",6)
    w("const dpr=","const KS=['fb','gg','eur'].filter(k=>!CH.h[k]),dpr=")
    w("mp=Math.max(mp,d.p||0,d.q||0);","mp=Math.max(mp,CH.h.p?0:Math.max(d.p||0,d.q||0),CH.h.n?0:d.n||0);")
    w("{if(c.pts){const i1=","{if(c.pts&&!CH.h.p){const i1=")
    w("cut(dd.filter((d,i)=>f0<0||i<=f0),d=>","cut(CH.h.p?[]:dd.filter((d,i)=>f0<0||i<=f0),d=>")
    w("x.setLineDash([]);cut(dd,d=>d.p==null?null:Y(d.p)).forEach(P=>area(P));","x.setLineDash([]);if(!CH.h.p)cut(dd,d=>d.p==null?null:Y(d.p)).forEach(P=>area(P));if(!CH.h.n)cut(dd,d=>d.n==null?null:Y(d.n)).forEach(P=>{x.strokeStyle='#fff';x.lineWidth=2;x.lineJoin='round';x.setLineDash([6,4]);x.beginPath();P.forEach((p,i)=>i?x.lineTo(p[0],p[1]):x.moveTo(p[0],p[1]));x.stroke();x.setLineDash([]);if(P.length<2||gw/(w/CD)>9)P.forEach(p=>{x.fillStyle='#05070a';x.beginPath();x.arc(p[0],p[1],3,0,6.3);x.fill();x.stroke();});});if(CH.ck&&!CH.h.p){const q=X(chMid(CH.ck)+CD),s='"+t['mk']+"';if(q>pl&&q<W-pr){x.strokeStyle='rgba(226,232,240,.55)';x.lineWidth=1;x.setLineDash([2,4]);x.beginPath();x.moveTo(q,pt);x.lineTo(q,base);x.stroke();x.setLineDash([]);if(gh>=90){x.font='700 10px Inter,system-ui,sans-serif';x.textAlign='center';const h=x.measureText(s).width/2+5,c=Math.min(W-pr-h,Math.max(pl+h,q));x.fillStyle='rgba(11,15,22,.9)';x.fillRect(c-h,pt+2,2*h,15);x.fillStyle='#e2e8f0';x.fillText(s,c,pt+10);}}}")
    w("{for(const c of C){if(c.pts){const P=[]","{for(const c of C){if(c.pts&&!CH.h.p){const P=[]")
    w("if(d.p!=null||d.q!=null)D(","if(d.n!=null&&!CH.h.n)D(Y(d.n),'#fff','n');if(!CH.h.p&&(d.p!=null||d.q!=null))D(")
    w("if(v!=null)D(Y(v),'#4ade80','p');","if(v!=null&&!CH.h.p)D(Y(v),'#4ade80','p');")
    w("chMini();return more;","chLeg();chMini();return more;")
    m=m[:i]+c+m[j:]
    # legenda: ogni voce accende o spegne la sua riga. In un giorno solo gli arrivi non hanno un'ora: il numero c'è, la riga sta nei giorni
    z("/* Striscia di tutta la storia","""function chLeg(){const el=$('chLg');if(!el)return;const low=!CH.full&&innerHeight<=720&&innerWidth<700;const ck=innerWidth<380?'':'🍪 ';el.classList.toggle('low',low);if(ROLE!=='admin'){el.hidden=true;return;}const big=chBig(CH.b-CH.a),D=H2.p==='now'?H2.t:H2.d,A=D&&D.ar&&D.ar.na?D.ar:null;let p=null,n=null;if(big&&CH.days){for(const d of CH.days)if(d.t>CH.a&&d.t<CH.b){if(d.p!=null)p=(p||0)+d.p;if(d.n!=null)n=(n||0)+d.n;}}else if(D&&D.one&&D.from===chDay((CH.a+Math.min(CH.b,Date.now()))/2)){p=D.vis.n;n=A?A.no:null;}
 const B=(k,c,s,v)=>'<button type="button" class="'+k+'" data-l="'+k+'" aria-pressed="'+!CH.h[k]+'" aria-label="'+s+(v==null?'':' '+v)+'" style="--c:'+c+'"><i></i><span>'+(low&&k==='p'?ck+'"""+t['si']+"""':low&&k==='n'?ck+'"""+t['nn']+"""':s)+'</span>'+(v==null?'':'<b>'+v+'</b>')+'</button>',h=B('p','#4ade80','"""+t['ac']+"""',p)+(n!=null||big?B('n','#fff','"""+t['no']+"""',n==null?'—':n):'')+(low?'':B('fb',CHC.fb,'Facebook')+B('gg',CHC.gg,'Google')+B('eur',CHC.eur,'"""+t['ord']+"""'));if(el.__h===h)return;el.__h=h;const x=el.scrollLeft;el.innerHTML=h;el.scrollLeft=x;
 el.querySelectorAll('button').forEach(b=>b.onclick=()=>{const k=b.dataset.l;dvib(8);if(k==='n'&&!chBig(CH.tb-CH.ta)){delete CH.h.n;lvSave();const e=chMid(hDay())+CD;chGo(e-14*CD,e);return;}if(CH.h[k])delete CH.h[k];else CH.h[k]=1;lvSave();chTip();chKick();});}
/* Striscia di tutta la storia""")
    z("""</div><div class="chx-b">'+[['p',""","""</div><div class="chlg" id="chLg" role="group"></div><div class="chx-b">'+[['p',""")
    # riquadro del giorno
    z(t['vis'],t['nv']);z("'—':q.p,'#4ade80','p'))+row(","'—':q.p,'#4ade80','p')+(q.n==null?'':row('"+t['no'][0].upper()+t['no'][1:]+"',q.n,'#fff','n')))+row(")
    # bande di Facebook e Google
    z("b.classList.toggle('bad',!!bad);b.setAttribute('aria-expanded',LVW.ads===k);","const AR=k!=='eur'&&D&&D.ar&&D.ar[k],LL=AR&&v!=null&&(AR.ar||AR.ac)?(()=>{const q=innerWidth<350,z=s.split(' · '),c=z.length>1?z.pop()+' · ':'';const l=now&&!top?L:L+' · '+z.join(' · ');s=c+AR.ar+' '+(q?'"+t['ra1']+"':'"+t['ra']+"')+' · '+Math.min(AR.ac,AR.ar)+' '+(q?'"+t['re1']+"':'"+t['re']+"');return l;})():L;b.classList.toggle('bad',!!bad);b.setAttribute('aria-expanded',LVW.ads===k);")
    z("'</b><span>'+L+'<small>'+s+'</small></span><em>'","'</b><span>'+LL+'<small>'+s+'</small></span><em>'")
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
open(dst,'w',newline='',encoding='utf8').write(s)
