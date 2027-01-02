# Consegna a fasce di mezz'ora, pagina del cliente. Uso: build_client.py src dst (vero o prova)
import sys,json
src,dst=sys.argv[1:3]
s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
assert 'function fsB(' not in s
T={'fr':dict(h='Votre commande arrive dans ce créneau.',p='Nous pouvons vous livrer dans ce créneau : {t}. Cela vous convient ?',o='Créneau confirmé : {t}',e='Arrivée prévue : {t}'),
'it':dict(h='Il tuo ordine arriva in questa fascia.',p='Il tuo ordine può arrivare in questa fascia: {t}. Ti va bene?',o='Fascia confermata: {t}',e='Arrivo previsto: {t}'),
'en':dict(h='Your order arrives within this time window.',p='Your order can arrive in this time window: {t}. Is that OK?',o='Confirmed window: {t}',e='Expected: {t}'),
'nl':dict(h='Uw bestelling komt aan in dit tijdvak.',p='Uw bestelling kan in dit tijdvak komen: {t}. Past dat?',o='Bevestigd tijdvak: {t}',e='Verwacht: {t}')}
r("var SLK=0;","""var SLK=0;
/* Consegna a fasce (2/1/2027): `slot` è l'inizio, `win` la durata. Il ritiro e gli ordini di prima restano a ora precisa. */
var FST="""+json.dumps(T,ensure_ascii=False)+""";function fsX(){return FST[L()]||FST.fr;}function fsW(){return CMODE==='delivery'&&SO&&SO.win||0;}
function fsB(t,w){var m=/(\\d\\d):(\\d\\d)$/.exec(t||'');if(!w||!m)return t;var e=(+m[1]*60+ +m[2]+w)%1440,z=function(n){return ('0'+n).slice(-2);};return t+'\\u00a0–\\u00a0'+z(Math.floor(e/60))+':'+z(e%60);}
/* L'ora di un ordine già inviato: quella proposta, quella scelta o l'inizio scritto per «prima possibile». */
function fsO(o,pt){var t=pt||(o.slot==='asap'?(o.win&&o.wst)||'':o.slot||'');return fsB(t,o.win);}
""")
r("function slName(v){var d=SLD();return d&&v!=='asap'&&SDY.test(v)?d[slDay(v)].n+' · '+v.replace(SDY,''):v;}","function slName(v){var d=SLD(),w=fsW();return d&&v!=='asap'&&SDY.test(v)?d[slDay(v)].n+' · '+fsB(v.replace(SDY,''),w):fsB(v,w);}")
r("(v===t?'on':'')+'\">'+t.replace(SDY,'')+'</button>';},as=SOP()","(v===t?'on':'')+'\">'+fsB(t.replace(SDY,''),fsW())+'</button>';},as=SOP()")
i=s.index("function slHtml(v){");j=s.index("/* Cambiare giorno non sceglie",i);f=s[i:j]
for a,b in (("'<div class=\"v3sl\">'","'<div class=\"v3sl'+(fsW()?' fa':'')+'\">'"),("'<div class=\"v3sl v3sq v3s1r\" role=\"group\">'","'<div class=\"v3sl v3sq v3s1r'+(fsW()?' fa':'')+'\" role=\"group\">'"),("(SO.rv?'≈ '+asH():asN()+' min')","(fsW()?fsB(asH(),fsW()):SO.rv?'≈ '+asH():asN()+' min')"),("'\">'+t.replace(SDY,'')+'</button>';}).join('')+'</div>';}","'\">'+fsB(t.replace(SDY,''),fsW())+'</button>';}).join('')+'</div>'+(fsW()?'<small class=\"v3fh\">🛵 '+esc(fsX().h)+'</small>':'');}")):
    assert f.count(a)==1,(a,f);f=f.replace(a,b)
s=s[:i]+f+s[j:]
r("function asT(x){x=x.replace('{n}',asN());return ","function asT(x){x=x.replace('{n}',asN());if(fsW())return x.replace(/\\s*\\(.*\\)/,'')+' · '+fsB(asH(),fsW());return ")
r("esc(d.at.replace('{t}',t))+'</option>'","esc(d.at.replace('{t}',fsB(t,fsW())))+'</option>'")
r("mode:CMODE,pay:PAY,slot:f.slot,","mode:CMODE,pay:PAY,slot:f.slot,fa:fsW()||undefined,f0:fsW()&&f.slot==='asap'?f.f0||asH():undefined,")
# l'ora di «prima possibile» è quella letta nel riepilogo
r("esc(f.slot==='asap'?asT(d.asap):slName(f.slot))","esc(f.slot==='asap'?(f.f0=asH(),asT(d.asap)):slName(f.slot))")
r("slot:j.slot||(window.__form||{}).slot,","slot:j.slot||(window.__form||{}).slot,win:j.win||0,wst:j.wst||'',")
r("o.st=j.status;o.pt=j.ptime||o.pt;","o.st=j.status;o.pt=j.ptime||o.pt;o.win=j.win||0;o.wst=j.wst||'';")
r("(v&&s!=='ready'?' · '+v.t:'')","(v&&s!=='ready'?' · '+fsB(v.t,LAST.win):'')")
i=s.index("function rvP(s,d){");j=s.index("\n",i);f=s[i:j]
f=f.replace("esc(v.t)","esc(fsB(v.t,LAST.win))").replace("esc(v.d)","esc(fsB(v.d,LAST.win))")
for a,b in (("esc(t.e.replace('{t}',v.t))","esc((LAST.win?fsX().e:t.e).replace('{t}',fsB(v.t,LAST.win)))"),("LAST.slot==='asap'&&!LAST.pt?","LAST.slot==='asap'&&!LAST.pt&&!LAST.win?"),("esc(d.okH.replace('{t}',v.t))","esc((LAST.win?fsX().o:d.okH).replace('{t}',fsB(v.t,LAST.win)))+fsH()")):
    assert f.count(a)==1,(a,f);f=f.replace(a,b)
s=s[:i]+"function fsH(){return LAST.win?'</p><p class=\"v3fh\">🛵 '+esc(fsX().h):'';}\n"+f+s[j:]
r("esc(d.okH.replace('{t}',LAST.pt||(LAST.slot&&LAST.slot!=='asap'?LAST.slot:'~'+((SO&&SO.prep)||20)+' min')))+'</p>'","esc((LAST.win?fsX().o:d.okH).replace('{t}',fsO(LAST,LAST.pt)||'~'+((SO&&SO.prep)||20)+' min'))+fsH()+'</p>'")
r("esc(d.prop.replace('{t}',LAST.pt||''))","esc((LAST.win?fsX().p:d.prop).replace('{t}',fsB(LAST.pt||'',LAST.win)))")
r("esc(t.pr.replace('{t}',o.pt||''))","esc((o.win?fsX().p:t.pr).replace('{t}',fsB(o.pt||'',o.win)))")
r("(o.slot&&o.slot!=='asap'?' '+esc(o.pt&&s!=='proposed'?o.pt:o.slot):'')","(fsO(o,'')?' '+esc(fsO(o,s!=='proposed'?o.pt:'')):'')")
a=".v3sl button.w{grid-column:1/-1;font-size:.9rem}";assert s.count(a)==1
i=s.index(".v3co .v3sl button{flex:0 0 auto;padding:0 14px;white-space:nowrap}")+len(".v3co .v3sl button{flex:0 0 auto;padding:0 14px;white-space:nowrap}")
s=s[:i]+".v3co .v3s1r.fa{grid-template-columns:repeat(3,minmax(0,1fr))!important}.v3co .v3s1r.fa button{white-space:nowrap;letter-spacing:-.02em;font-size:.82rem!important}.v3co .v3s1r.fa .az{grid-column:span 1;letter-spacing:-.05em}@media(max-width:345px){.v3co .v3s1r.fa .az{font-size:.74rem!important}}.v3fh{display:block;margin:5px 0 0;font-size:.78rem;line-height:1.25;color:#9fe8b6;font-weight:600}.v3dh .v3fh{margin:2px 0 0}@media(min-width:800px){.v3co .v3s1r.fa{grid-template-columns:repeat(6,minmax(0,1fr))!important}}/* nome intero nel carrello a 320 px: si stringe, non si spezza */@media(max-width:345px){#v3cart .v3li3 .tx b{overflow-wrap:break-word;font-size:.76rem;letter-spacing:-.02em}#v3cart .v3li3{gap:4px;padding-left:5px;padding-right:7px}}"+s[i:]
open(dst,'w',newline='',encoding='utf8').write(s)
