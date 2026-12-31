#!/usr/bin/env python3
"""N-32 · Richiami clienti (richiesta di Maurizio, 31/12/2026 ore 18:58). Solo punti, mai sconti. Tutto dentro Clienti › Richiami.
1. «Nuovo cliente» e «Non ordina da tanto» con i punti veri: il saldo lo legge YouFive e va solo nell'email. A zero punti il testo di prima.
2. «Non ordina da tanto»: da 30 a 21 giorni (il secondo resta a 60).
3. Casella nel riepilogo dell'ordine, mai già spuntata: «Prévenez-moi par e-mail quand j'ai des points à utiliser.» È un permesso a parte dalle offerte: chi dà solo questo non riceve mai un'email senza punti.
4. /points: la strada del cartoncino, porta a «I miei punti» e si conta come QR · cartoncino_scatola.
Prima di pubblicare: la PR di YouFive con «points» deve essere già online, altrimenti questi due richiami non partono.
Uso: python3 n32/build.py server <src> <dst> · python3 n32/build.py pagina <src> <dst>. Niente sul sito vero senza l'«invia» di Maurizio."""
import json,os,sys
def one(s,a,b,n=1):
    c=s.count(a);assert c==n,(c,a[:160]);return s.replace(a,b)
PN={'fr':'Prévenez-moi par e-mail quand j’ai des points à utiliser.','it':'Avvisatemi via email quando ho punti da usare.','en':'Email me when I have points to use.','nl':'Verwittig me per e-mail wanneer ik punten kan gebruiken.'}
PRIV={'fr':(' Si vous cochez « Prévenez-moi par e-mail quand j’ai des points à utiliser », YouFive vous écrit pour nous quand vous avez des points : trois jours après votre première commande, puis après 21 et 60 jours sans commande. Base : votre accord, que vous pouvez retirer avec le lien de chaque e-mail.'),
'it':(' Se spunti «Avvisatemi via email quando ho punti da usare», YouFive ti scrive per noi quando hai punti: tre giorni dopo il primo ordine, poi dopo 21 e 60 giorni senza ordini. Base: il tuo consenso, che puoi togliere con il link in ogni email.'),
'en':(' If you tick “Email me when I have points to use”, YouFive writes to you on our behalf when you have points: three days after your first order, then after 21 and 60 days without an order. Basis: your consent, which you can withdraw with the link in every email.'),
'nl':(' Als je “Verwittig me per e-mail wanneer ik punten kan gebruiken” aanvinkt, schrijft YouFive je namens ons wanneer je punten hebt: drie dagen na je eerste bestelling, daarna na 21 en 60 dagen zonder bestelling. Basis: jouw toestemming, die je kunt intrekken met de link in elke e-mail.')}
OT={'it':{'new':'3 giorni dopo il primo ordine: grazie e «hai già N punti». Senza punti: grazie e link al menu.','back':'Dopo 21 e 60 giorni: «i tuoi N punti ti aspettano». Senza punti: «ci manchi».','who':'Va a chi ha detto sì alle offerte o ha chiesto l’avviso sui punti. Chi ha chiesto solo l’avviso riceve l’email soltanto se ha punti.','y':'⭐ Con punti','n':'Senza punti','cl':'⭐ Vuole l’avviso quando ha punti.'},
'fr':{'new':'3 jours après la première commande : merci et « vous avez déjà N points ». Sans points : merci et lien vers le menu.','back':'Après 21 et 60 jours : « vos N points vous attendent ». Sans points : « vous nous manquez ».','who':'Pour ceux qui ont accepté les offres ou demandé l’avis sur les points. Ceux qui n’ont demandé que l’avis reçoivent l’e-mail seulement s’ils ont des points.','y':'⭐ Avec points','n':'Sans points','cl':'⭐ Veut être prévenu quand il a des points.'}}
def office(v,l):
    T=OT[l];j=lambda x:json.dumps(x,ensure_ascii=False)
    v=one(v,'3 giorni dopo il primo ordine: grazie e link al menu. Solo ai verdi.' if l=='it' else NEWFR(v),T['new'])
    v=one(v,'Dopo 30 e 60 giorni: «ci manchi». Solo ai verdi.' if l=='it' else BACKFR(v),T['back'])
    v=one(v,"async function remPrev(k,s,l){RM.k=k+s;RM.l=l;RM.p='';renderRem();const r=await api('soremprev',{kind:k,step:s,lang:l});","const RMP="+j(T)+";RM.pt=true;\nasync function remPrev(k,s,l){RM.k=k+s;RM.l=l;RM.p='';renderRem();const r=await api('soremprev',{kind:k,step:s,lang:l,pts:RM.pt&&k!=='pass'});")
    v=one(v,"+'<button type=\"button\" data-rx=\"1\">✕</button></div>'+","+'<button type=\"button\" data-rx=\"1\">✕</button></div>'+(x[0]==='pass'?'':'<div class=\"rm-l\">'+[[1,RMP.y],[0,RMP.n]].map(z=>'<button type=\"button\" data-rq=\"'+z[0]+'\" aria-pressed=\"'+(!!z[0]===RM.pt)+'\" class=\"'+(!!z[0]===RM.pt?'on':'')+'\">'+z[1]+'</button>').join('')+'</div>')+")
    v=one(v," el.querySelectorAll('[data-rx]').forEach("," el.querySelectorAll('[data-rq]').forEach(b=>b.onclick=()=>{RM.pt=b.dataset.rq==='1';remPrev(RM.k.slice(0,-1),+RM.k.slice(-1),RM.l);});\n el.querySelectorAll('[data-rx]').forEach(")
    v=one(v,"+'</small>'+RMK.map(x=>{","+'</small><small class=\"rm-i\">'+RMP.who+'</small>'+RMK.map(x=>{")
    return one(v,"+'</p><div class=\"os-a\"><a class=\"b bk\" href=\"tel:'+esc(c.phone","+'</p>'+(c.pn&&!c.stop?'<p>'+RMP.cl+'</p>':'')+'<div class=\"os-a\"><a class=\"b bk\" href=\"tel:'+esc(c.phone")
import re
def NEWFR(v):return re.search(r'\["?\'?new\'?"?,\'🙏\',"[^"]*","([^"]*)"',v).group(1)
def BACKFR(v):return re.search(r"\['back','🍕',\"[^\"]*\",\"([^\"]*)\"",v).group(1)
def server(s):
    test='const simFive=async' in s
    for name,l in (('const OFFICE_JS=','it'),('const OFFICE_JS_FR=','fr')):
        i=s.index(name+'"')+len(name);v,n=json.JSONDecoder(strict=False).raw_decode(s[i:]);s=s[:i]+json.dumps(office(v,l),ensure_ascii=False)+s[i+n:]
    # il permesso: scritto con la lingua in cui l'ha letto, solo se c'è un'email
    s=one(s,"'ckq','an','so_rk'],SO_OK","'ckq','an','pn','so_rk'],SO_OK");s=one(s,"'ckq TEXT','an TEXT'])","'ckq TEXT','an TEXT','pn TEXT'])")
    s=one(s,"mkt=b.mkt===true?'v1:'+(['fr','it','en','nl'].includes(b.lang)?b.lang:'fr'):null;","mkt=b.mkt===true?'v1:'+(['fr','it','en','nl'].includes(b.lang)?b.lang:'fr'):null,pn=b.pn===true&&email?'v1:'+lang:null;")
    s=one(s,"jn,me,rf,cks) SELECT ?1,","jn,me,rf,cks,pn) SELECT ?1,");s=one(s,"?31,?32,?33,?34\").bind(id,k,now","?31,?32,?33,?34,?35\").bind(id,k,now");s=one(s,"(await ckCfg(env)).on?'waiting':null).run();","(await ckCfg(env)).on?'waiting':null,pn).run();")
    # la persona: basta un ordine con il permesso; un «basta» lo toglie
    s=one(s,"SELECT id,ts,name,phone,email,total,pass,mkt,status,lang,pts,passts,upd FROM site_orders","SELECT id,ts,name,phone,email,total,pass,mkt,pn,status,lang,pts,passts,upd FROM site_orders")
    s=one(s,"ok:false,okts:null,pass:'',","ok:false,okts:null,pn:false,pass:'',")
    s=one(s,"if(o.mkt&&!c.ok){c.ok=true;c.okts=o.ts;}","if(o.mkt&&!c.ok){c.ok=true;c.okts=o.ts;}if(o.pn)c.pn=true;")
    s=one(s,"if(c.stop)c.ok=false;","if(c.stop)c.ok=c.pn=false;")
    s=one(s,".map(({id,name,phone,email,n,tot,last,ok,okts,pass,stop})=>({id,name,phone,email,n,tot,last,ok,okts,pass,stop}))",".map(({id,name,phone,email,n,tot,last,ok,okts,pn,pass,stop})=>({id,name,phone,email,n,tot,last,ok,okts,pn,pass,stop}))")
    s=one(s,"  if(!c.ok)continue;const g=d(c.last);","  if(!c.ok&&!c.pn)continue;const g=d(c.last);")
    s=one(s,"if(g>=30&&g<60)add('back',1,c.id);","if(g>=21&&g<60)add('back',1,c.id);")
    s=one(s,"const REM_CRON=","/* Punti (31/12/2026): «also» = testo con i punti se ne ha, altrimenti quello di sempre; «only» = ha chiesto solo l'avviso sui punti, a zero non parte niente. */\nconst REM_BRAND='ROSSO',remPts=(k,c)=>k==='pass'?{}:{points:c.ok?'also':'only',brand:REM_BRAND};\nconst REM_CRON=")
    s=one(s,"stop:w.tok},12000);\n   if(r&&r.sent===true)st='sent';","stop:w.tok,...remPts(x.kind,x.c)},12000);\n   if(r&&r.sent===true)st='sent';")
    s=one(s,"language:b.lang,preview:true},8000);return r&&r.preview?PZJ({ok:true,subject:String(r.preview.subject),html:String(r.preview.html)}):PZJ({ok:false,reason:'youfive'});}\n/* «Basta»","language:b.lang,preview:true,...(b.pts===true&&b.kind!=='pass'?{points:'also',brand:REM_BRAND}:{})},8000);return r&&r.preview?PZJ({ok:true,subject:String(r.preview.subject),html:String(r.preview.html)}):PZJ({ok:false,reason:'youfive'});}\n/* «Basta»")
    s=one(s,"'/ici':['post_facebook','social','commentaire','#carte']}","'/ici':['post_facebook','social','commentaire','#carte'],'/points':['qr','offline','cartoncino_scatola','#/wallet']}")
    # privacy degli ordini: una frase nella parte dei punti
    i=s.index('const RPV=');e=s.index('\n',s.index("nl:[",i));e=s.index('function remPrivacy',i);r=s[i:e]
    for l,m in (('fr','Vos points'),('it','I tuoi punti'),('en','Your points'),('nl','Je punten')):
        a=r.index("['"+m+"','")+len("['"+m+"','");z=r.index("']",a);r=r[:z]+PRIV[l]+r[z:]
    s=s[:i]+r+s[e:]
    if test:
        s=one(s,"site-room|site-step|","site-room|site-reminder|site-step|")
        s=one(s," if(p==='site-step'){"," if(p==='site-reminder'&&b.preview===true){const m=SIM_REM[[b.kind,b.step,b.language,b.points?1:0].join('|')];return m?J({sent:false,preview:m}):J({error:'INVALID_REQUEST'},400);}\n if(p==='site-step'){")
        s=one(s,"const simFive=async(p,b)=>{","/* Anteprime fatte con il codice vero di YouFive (n32/anteprime.ts). */\nconst SIM_REM="+open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'anteprime.json')).read().strip()+";\nconst simFive=async(p,b)=>{")
    return s
def pagina(c):
    c=one(c,"var PTS=false,PTC=false,MKT=false,RWQ=null;","var PTS=false,PTC=false,MKT=false,PNT=false,RWQ=null;\n/* Avviso sui punti (31/12/2026): permesso a parte, mai già spuntato. Serve un'email: senza, la riga non c'è. */\nvar PNX="+json.dumps(PN,ensure_ascii=False)+";function pnPaint(){var r=$3('v3pnr');if(r)r.hidden=TAV||!(window.__form||{}).email;}")
    c=one(c,"rel=\"noopener\">'+esc(rwC().pv)+'</a></span></label><p class=\"v3pn\">'+esc(d.payN)+'</p><label class=\"v3ck\"><input type=\"checkbox\" id=\"v3chk\"'","rel=\"noopener\">'+esc(rwC().pv)+'</a></span></label><p class=\"v3pn\">'+esc(d.payN)+'</p><label class=\"v3ck\"><input type=\"checkbox\" id=\"v3chk\"'")
    c=one(c,"  '<label class=\"v3ck mk\"><input type=\"checkbox\" id=\"v3mk\"'","  '<label class=\"v3ck pn\" id=\"v3pnr\"'+(TAV||!f.email?' hidden':'')+'><input type=\"checkbox\" id=\"v3pnc\"'+(PNT?' checked':'')+'><span>'+esc(PNX[L()]||PNX.fr)+'</span></label>'+\n  '<label class=\"v3ck mk\"><input type=\"checkbox\" id=\"v3mk\"'")
    c=one(c,"function rwPaint(){var b=$3('v3rw');if(!b)return;","function rwPaint(){pnPaint();var b=$3('v3rw');if(!b)return;")
    c=one(c," if(t.closest('#v3mk')){MKT=$3('v3mk').checked;return;}"," if(t.closest('#v3mk')){MKT=$3('v3mk').checked;return;}\n if(t.closest('#v3pnc')){PNT=$3('v3pnc').checked;return;}")
    c=one(c,"mkt:MKT,lang:L(),mode:CMODE","mkt:MKT,pn:PNT&&f.email?true:undefined,lang:L(),mode:CMODE")
    c=one(c,"PTS=PTC=JN=MKT=UPO=UPW=false;","PTS=PTC=JN=MKT=PNT=UPO=UPW=false;")
    # chi scansiona il cartoncino trova subito il campo dell'email; chi è già entrato vede i suoi punti. Una volta sola per visita.
    c=one(c,"function meBtn(){","var PTQ=/[?&]utm_campaign=cartoncino_scatola(&|$)/.test(location.search);function ptDoor(){if(!PTQ||!MEK)return;PTQ=false;try{if(sessionStorage.getItem('rosso_ptq'))return;sessionStorage.setItem('rosso_ptq','1');}catch(_){}if(meIn()||dirAt()!=='wallet')return;MNEXT=null;MNEW=false;MST='mail';meOpen();}\nfunction meBtn(){")
    c=one(c,"meUse();meBtn();meSync();bkFill();}).catch(function(){MEK=true;meSync();});}","meUse();meBtn();meSync();bkFill();setTimeout(ptDoor,300);}).catch(function(){MEK=true;meSync();});}")
    c=one(c,".v3ck.mk a{color:#7db8ff",".v3ck[hidden]{display:none!important}@media(max-width:340px) and (max-height:620px){#v3cart .v3cb .v3ck{padding:4px 9px;font:500 .74rem/1.2 Inter,sans-serif!important}#v3cart .v3cb .v3rv.k{padding-top:4px;padding-bottom:4px}#v3cart .v3cb .v3rv.k div{line-height:1.18}#v3cart .v3cb{gap:3px;padding-top:3px;padding-bottom:3px}#v3cart .v3cb>*{margin-top:0!important;margin-bottom:0!important}#v3cart .v3cb .v3tt{padding-top:3px;padding-bottom:3px}#v3cart .v3cb .v3rw .v3au{font-size:.72rem;line-height:1.2;padding:5px 9px}}.v3ck.mk a{color:#7db8ff")
    return c
if __name__=='__main__':
    k,a,b=sys.argv[1:4];s=open(a,encoding='utf-8').read();open(b,'w',encoding='utf-8').write(server(s) if k=='server' else pagina(s))
