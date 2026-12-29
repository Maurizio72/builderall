# «Condividi con un dipendente» nelle Impostazioni dell'Office, accanto a «Installa app» (Maurizio, 29/12/2026 14:49). Uso: build_n26.py src dst (da wk287 / wk287t)
import sys,json,os,re
src,dst=sys.argv[1:3];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__))
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
for c in ('ofSh','of-ib','of-ad','shGo','shCopy','shInit'):assert c not in s,c
r('const L=fr?{b:"📲 Installer l\'app",','const L=fr?{sh:"📤 Partager à un employé",b:"📲 Installer l\'app",');r('}:{b:"📲 Installa app",','}:{sh:"📤 Condividi con un dipendente",b:"📲 Installa app",')
r("return '<div style=\"text-align:center\"><button type=\"button\" id=\"ofInst\"","return '<div style=\"text-align:center\"><div class=\"of-ib\"><button type=\"button\" id=\"ofInst\"")
r("'+L.b+'</button><div id=\"ofInstTip\"","'+L.b+'</button><button type=\"button\" id=\"ofSh\">'+L.sh+'</button></div><div id=\"ofInstTip\"")
T=[{"tx":"Ciao! Questo è l’Office ({n}). Apri il link, scrivi il PIN del team e tocca «Installa app» per averlo sul telefono:","ok":"Fatto. Il PIN del team diglielo a voce: il tuo, da titolare, non darlo.","cp":"Link copiato: incollalo dove vuoi. Il PIN del team diglielo a voce: il tuo, da titolare, non darlo."},
   {"tx":"Bonjour ! Voici l’Office ({n}). Ouvrez le lien, tapez le PIN de l’équipe et touchez « Installer l’app » pour l’avoir sur votre téléphone :","ok":"C’est fait. Donnez le PIN de l’équipe de vive voix : jamais le vôtre, celui du titulaire.","cp":"Lien copié : collez-le où vous voulez. Donnez le PIN de l’équipe de vive voix : jamais le vôtre, celui du titulaire."}]
for k,l in (('OFFICE_JS',0),('OFFICE_JS_FR',1)):
    m=re.search(r'^const '+k+r'=(".*?");(\r?)$',s,re.M);t=json.loads(m[1])
    for a,b in (("function dockInit(){if(DKS.inited)return;DKS.inited=1;","function dockInit(){if(DKS.inited)return;DKS.inited=1;shInit();"),("function ordBind(el){",open(Q+'/office.js').read().replace('__SH__',json.dumps(T[l],ensure_ascii=False))+"function ordBind(el){")):
        assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
    s=s[:m.start(1)]+json.dumps(t,ensure_ascii=False)+s[m.end(1):]
css="\n.of-ib{display:flex;justify-content:center;gap:8px}.of-ib>button{flex:0 1 auto;min-height:48px;padding:9px 16px!important;margin:4px 0 12px!important;font-size:.95rem!important;line-height:1.15!important}#ofSh{display:none;border-radius:999px;border:1.5px solid #22d3ee;background:#0b2b33;color:#fff;font:700 .95rem/1.15 Inter,system-ui,sans-serif;cursor:pointer}body.dk-ready.st-on.of-ad #ofSh{display:inline-block}body.dk-ready:not(.st-on) .of-ib,body.dk-ready:not(.st-on) .of-ib~.of-nt{display:none}.of-ib~.of-nt{max-width:440px;margin:0 auto 14px}"
m=re.search(r'^const OFFICE_CSS=(".*?");(\r?)$',s,re.M);s=s[:m.start(1)]+json.dumps(json.loads(m[1]).rstrip('\n')+css,ensure_ascii=False)+s[m.end(1):]
open(dst,'w',newline='').write(s)
