# Consegna a fasce di mezz'ora. Uso: build_server.py src dst (vero o prova)
import sys,json
src,dst=sys.argv[1:3]
s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("const SO_COLS=['code',","const SO_COLS=['win','wst','code',")
r("for(const c of ['code TEXT',","for(const c of ['win INTEGER','wst TEXT','code TEXT',")
r("async function soState(env,test,fresh){","""/* Consegna a fasce (2/1/2027): il cliente sceglie «12:00 – 12:30». `slot` resta l'inizio della fascia, `win` è la durata in minuti scritta quando l'ordine nasce, `wst` l'inizio per chi ha scelto «prima possibile». Senza `win` l'ordine vale a ora precisa, come prima. Impostazione del locale `so_fascia`, «durata/passo»: «30/15» se manca, «0» = ora precisa. */
async function faCfg(env){let v=null;try{v=await env.SITE.get('so_fascia');}catch(e){}const m=/^(\\d{1,2})(?:\\/(15|30|45|60))?$/.exec(v||'30/15');return {w:m&&(+m[1]===0||+m[1]>=15&&+m[1]<=90)?+m[1]:30,p:m&&+m[2]||15};}
const faMin=t=>{const m=/(\\d\\d):(\\d\\d)$/.exec(t||'');return m?+m[1]*60+ +m[2]:-1;},faB=(t,w)=>{const a=faMin(t);return w&&a>=0?t+' – '+soHm((a+w)%1440):t;},faT=o=>o.ptime||(o.slot==='asap'?o.win&&o.wst||'':o.slot||'');
async function soState(env,test,fresh){const FA=await faCfg(env),fP=t=>faMin(t)%FA.p===0;""")
r("slots.filter(t=>rvOk(t)&&!dp.has(t)&&!dT(t))","slots.filter(t=>fP(t)&&rvOk(t)&&!dp.has(t)&&!dT(t))",2)
r("x:dpause?[]:s.filter(t=>!v(t)).map(","x:dpause?[]:s.filter(t=>fP(t)&&!v(t)).map(")
r("&&!cM(t)&&!(dv&&dM(t))).map(","&&!cM(t)&&!(dv&&(dM(t)||!fP(t)))).map(")
r("cap,load,dslots,dopen,rv:RV};}","cap,load,dslots,dopen,rv:RV,win:FA.w};}")
r("prep:st.rv.p,dprep:st.rv.d,","prep:st.rv.p,dprep:st.rv.d,...(st.win?{win:st.win}:{}),")
# ordine: la fascia si scrive solo se il cliente l'ha vista
r(";const PZ0=await soPrize(env,test,day);",";const win_=mode==='delivery'&&b.fa===st.win&&st.win?st.win:null,wst=win_&&slot==='asap'?faAs(b.f0,st.rv.d):null;const PZ0=await soPrize(env,test,day);")
r("async function soFull(env,test,today,D1,D2){","/* «Prima possibile»: vale l'inizio che il cliente ha letto, se è quello di adesso con dieci minuti di gioco. */\nfunction faAs(f,d){const n=Math.ceil((Date.now()+d*6e4)/3e5)*3e5,a=soMinAt(n),b=/^([01]\\d|2[0-3]):[0-5][05]$/.test(f||'')?faMin(f):-1;return soHm(b>=0&&Math.abs(((b-a)%1440+2160)%1440-720)<=10?b:a);}\nasync function soFull(env,test,today,D1,D2){")
r("me,rf,cks,pn) SELECT ?1,","me,rf,cks,pn,win,wst) SELECT ?1,")
r("?31,?32,?33,?34,?35\")","?31,?32,?33,?34,?35,?36,?37\")")
r("(await ckCfg(env)).on?'waiting':null,pn).run()","(await ckCfg(env)).on?'waiting':null,pn,win_,wst).run()")
r("(o.slot==='asap'?W.asap:String(o.slot).replace(':','h'))","(o.win?(o.slot==='asap'?W.asap+' · ':'')+faB(faT(o),o.win).replace(/:/g,'h'):o.slot==='asap'?W.asap:String(o.slot).replace(':','h'))")
r("mode:o.mode,slot:o.slot,items:oi.map(","mode:o.mode,slot:o.slot,...(o.win?{win:o.win,wst:o.wst||''}:{}),items:oi.map(")
r("SELECT status,num,slot,mode,code,ptime,total,hist,","SELECT status,num,slot,win,wst,mode,code,ptime,total,hist,")
r("SELECT id,ts,day,num,status,mode,name,phone,addr,slot,pay,","SELECT id,ts,day,num,status,mode,name,phone,addr,slot,win,wst,pay,")
r("SELECT code,mode,slot,pay,total,used,items,status,ptime,ts,hist FROM site_orders","SELECT code,mode,slot,win,wst,pay,total,used,items,status,ptime,ts,hist FROM site_orders") if "SELECT code,mode,slot,pay,total,used,items,status,ptime,ts,hist FROM site_orders" in s else None
if "proposedTime:r.ptime||null,placedAt" in s:r("proposedTime:r.ptime||null,placedAt","...(r.win?{win:r.win,wst:r.wst||''}:{}),proposedTime:r.ptime||null,placedAt")
# ora viva: dentro la fascia non si annuncia nessun ritardo
r("function rvSay(s,e,now,out,C){C={...RV0,...C};","function rvSay(s,e,now,out,C){C={...RV0,...C};if(C.win)C.first=Math.max(C.first,C.win);")
r("SELECT id,ts,mode,slot,ptime,status,items,hist FROM site_orders WHERE test=?1 AND day=?2 AND mode IN","SELECT id,ts,mode,slot,win,wst,ptime,status,items,hist FROM site_orders WHERE test=?1 AND day=?2 AND mode IN")
r("const sl=String(o.ptime||o.slot||''),m=sl.match(/(\\d{1,2}):(\\d\\d)$/),ts=+o.ts,base={id:o.id,","const sl=String(o.win?faT(o)||o.slot:o.ptime||o.slot||''),m=sl.match(/(\\d{1,2}):(\\d\\d)$/),ts=+o.ts,base={id:o.id,win:o.win||0,")
r("!!(o.mode==='delivery'?o.h.delivering:o.h.ready));","!!(o.mode==='delivery'?o.h.delivering:o.h.ready),o.win?{win:o.win}:undefined);")
# Office
T={'it':dict(ot='🕒 PER LE ',en='entro le ',ap='⚡ PRIMA POSSIBILE',wa='Prima possibile',fa='🕒 ',dal='dalle '),'fr':dict(ot='🕒 POUR ',en='avant ',ap='⚡ DÈS QUE POSSIBLE',wa='Dès que possible',fa='🕒 ',dal='dès ')}
P={'fr':'🕒 ROSSO : pour votre commande #{c}, nous pouvons vous livrer dans ce créneau : {pt}. Répondez OUI pour confirmer.','it':'🕒 ROSSO: il tuo ordine #{c} può arrivare in questa fascia: {pt}. Rispondi SÌ per confermare.','en':'🕒 ROSSO: your order #{c} can arrive in this time window: {pt}. Reply YES to confirm.','nl':'🕒 ROSSO: uw bestelling #{c} kan in dit tijdvak komen: {pt}. Antwoord JA om te bevestigen.'}
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'));t=T[l]
    def z(a,b,n=1):
        global m
        assert m.count(a)==n,(k,m.count(a),a[:120]);m=m.replace(a,b)
    z("function ordDue(o){const ts=n0(o.ts),s=String(o.ptime||(o.slot==='asap'?'':o.slot)||''),","/* Fascia di consegna: `win` minuti dall'inizio. Senza `win` l'ordine è a ora precisa. */\nconst faT=o=>o.ptime||(o.slot==='asap'?(o.win&&o.wst)||'':o.slot||''),faB=(t,w)=>{const x=/(\\d\\d):(\\d\\d)$/.exec(t||'');if(!w||!x)return t;const e=(+x[1]*60+ +x[2]+n0(w))%1440;return t+'\u00a0–\u00a0'+String(Math.floor(e/60)).padStart(2,'0')+':'+String(e%60).padStart(2,'0');};\nfunction ordDue(o){const ts=n0(o.ts),s=String(faT(o)),")
    z("return {t:d.getTime(),late:d.getTime(),asap:0};}","return {t:d.getTime(),late:d.getTime()+n0(o.win)*60000,asap:o.win&&!o.ptime&&o.slot==='asap'?1:0};}")
    z(".replace('{pt}',o.ptime||'').replace('{t}',o.ptime||(o.slot&&o.slot!=='asap')?' · '+(o.ptime||o.slot):'')",".replace('{pt}',faB(o.ptime||'',o.win)).replace('{t}',faT(o)?' · '+faB(faT(o),o.win):'')")
    z("const m=(L[st]||'').replace('{c}'","const m=(st==='proposed'&&o.win&&CMSF[o.lang]||L[st]||'').replace('{c}'")
    z("function waCust(o,st){","const CMSF="+json.dumps(P,ensure_ascii=False)+";\nfunction waCust(o,st){")
    import re
    w="const when=o.ptime||(o.slot==='asap'?";i=m.index(w);j=m.index(';',i);old=m[i:j];lab=old[len(w):old.index(':o.slot)')]
    m=m[:i]+"const when=faT(o)?(o.win&&!o.ptime&&o.slot==='asap'?'⚡ ':'')+faB(faT(o),o.win):"+lab+m[j:]
    z("d.asap?'"+t['ap']+"':'"+t['ot']+"'+","d.asap?'"+t['ap'].split(' ')[0]+" '+(o.win?faB(ordHm(d.t),o.win):'"+t['ap'].split(' ',1)[1]+"'):(o.win?'"+t['fa']+"':'"+t['ot']+"')+")
    z("+' ':'')+ordHm(d.t))+'</b><span>'","+' ':'')+faB(ordHm(d.t),o.win))+'</b><span>'")
    z("d.asap?'"+t['en']+"'+ordHm(d.t):","d.asap?'"+t['en']+"'+ordHm(o.win?d.late:d.t):")
    z("?'<i class=\"dn-v\">✓</i>':'')+tt+'</b>'","?'<i class=\"dn-v\">✓</i>':'')+tt+(o.win&&o.status!=='done'?'<em class=\"tk-f\">– '+faB(tt,o.win).slice(-5)+'</em>':'')+'</b>'") if "?'<i class=\"dn-v\">✓</i>':'')+tt+'</b>'" in m else z("'<i class=\"dn-v\">✓</i>':'')+tt+'</b>","'<i class=\"dn-v\">✓</i>':'')+tt+(o.win&&o.status!=='done'?'<em class=\"tk-f\">– '+faB(tt,o.win).slice(-5)+'</em>':'')+'</b>")
    z("const evHm=o=>(/\\d\\d:\\d\\d$/.exec(o.ptime||'')||[''])[0],","const evHm=o=>faB((/\\d\\d:\\d\\d$/.exec(o.ptime||'')||[''])[0],o.win),")
    # proposta: una fascia, non un minuto
    z("h=/(\\d\\d:\\d\\d)$/.exec(s),n=k?-1:tmNow()","h=/(\\d\\d:\\d\\d)$/.exec(s==='asap'&&o.win?o.wst||'':s),n=k?-1:tmNow()")
    z("OS.pt={id:o.id,k,n,b:q>=0&&q>=n?q:Math.ceil(n/5)*5,a:NT.ask.replace('{t}',h?(k?k+' · ':'')+h[1]:NT.asap),","OS.pt={id:o.id,w:n0(o.win),k,n,b:o.win?Math.floor(Math.max(q,n)/15)*15:q>=0&&q>=n?q:Math.ceil(n/5)*5,a:NT.ask.replace('{t}',h?(k?k+' · ':'')+faB(h[1],o.win):NT.asap),")
    z("tmBox('data-tm=\"t\"',P.b,[10,15,20,30,45],ok,H.t.filter(ok),P.t)","tmBox('data-tm=\"t\"',P.b,P.w?[15,30,45,60,75]:[10,15,20,30,45],ok,H.t.filter(ok),P.t).replace(/>(\\d\\d:\\d\\d)<\\//g,(a,x)=>'>'+faB(x,P.w)+'</')")
    z("return '<div class=\"tm\"><p>'+esc(P.a)","return '<div class=\"tm'+(P.w?' fa':'')+'\"><p>'+esc(P.a)")
    z("NT.pro.replace('{t}',P.t)","NT.pro.replace('{t}',faB(P.t,P.w))")
    # ora che vede il cliente
    z("T.sees.replace('{t}','<b>'+rvHm(r.sh)+'</b>').replace('{o}',rvHm(r.due))","T.sees.replace('{t}','<b>'+faB(rvHm(r.sh),o.win)+'</b>').replace('{o}',faB(rvHm(r.due),o.win))")
    i=m.index("function rvTk(o){");j=m.index("document.addEventListener('click'",i);m=m[:i]+m[i:j].replace("<b>'+rvHm(t)+'</b>","<b>'+faB(rvHm(t),o.win)+'</b>")+m[j:]
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
# grafica
a=".tk-h i{font-style:normal;font-size:1rem;vertical-align:3px}";i=s.index(a)+len(a)
s=s[:i]+".tk-f{display:block;font-style:normal;font-size:.8rem;font-weight:800;letter-spacing:0;color:#9fe8ff;line-height:1.15;margin-top:3px}.tm.fa .tm-q{grid-template-columns:repeat(2,minmax(0,1fr))!important;display:grid!important}.tm.fa .tm-q button b{font-size:.95rem;white-space:nowrap}.tm.fa .tm-r button{white-space:nowrap}.tm.fa [data-tm=ok]{font-size:.92rem;padding-left:4px;padding-right:4px}"+s[i:]
open(dst,'w',newline='',encoding='utf8').write(s)
