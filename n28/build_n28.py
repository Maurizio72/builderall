# Guida del team dentro l'Office (Maurizio, 29/12/2026 16:21). Uso: build_n28.py src dst (da wk292 / wk292t)
import sys,json,os,re
src,dst=sys.argv[1:3];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__));rd=lambda f:open(Q+'/'+f).read()
for c in ('ofGuide','gdOpen','ofGd','data-guide','/img/ofg'):assert c not in s,c
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r('const L=fr?{sh:"📤 Partager à un employé",','const L=fr?{gd:"📘 Guide de l\'équipe",sh:"📤 Partager à un employé",');r('}:{sh:"📤 Condividi con un dipendente",','}:{gd:"📘 Guida del team",sh:"📤 Condividi con un dipendente",')
r("""'+L.sh+'</button></div><div id=\"ofInstTip\"""","""'+L.sh+'</button><button type=\"button\" id=\"ofGd\" data-guide=\"1\">'+L.gd+'</button></div><div id=\"ofInstTip\"""")
G=json.dumps(json.loads(rd('guide.json')),ensure_ascii=False,separators=(',',':'))
W={'it':{'t':'Guida del team','b':'Guida','x':'Chiudi','f':'Prima volta? Apri la guida'},'fr':{'t':'Guide de l’équipe','b':'Guide','x':'Fermer','f':'Première fois ? Ouvrez le guide'}}
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    m=re.search(r'^const '+k+r'=(".*?");(\r?)$',s,re.M);t=json.loads(m[1])
    def g(a,b,n=1):
        global t
        assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
    g("""<button type="button" data-fa="ch">'+KT.fc""","""<button type="button" class="gd-b" data-guide="1">📘 """+W[l]['b']+"""</button><button type="button" data-fa="ch">'+KT.fc""")
    g("data-fa=\"ok\">'+KT.fs+'</button></div></div>'","data-fa=\"ok\">'+KT.fs+'</button></div><button type=\"button\" class=\"gd-f\" data-guide=\"1\">📘 "+W[l]['f']+"</button></div>'")
    a={'it':' per averlo sul telefono:','fr':' pour l’avoir sur votre téléphone :'}[l]
    g(a,a[:-1].rstrip()+{'it':'. Dentro, in alto, c’è «📘 Guida»:','fr':'. Le guide est dedans, en haut : « 📘 Guide » :'}[l])
    g("bar.onclick=()=>{ordAck();go('ord');};","bar.onclick=()=>{gdShut();ordAck();go('ord');};")
    g("function ordBind(el){",rd('office.js').replace('__GD__',G).replace('__GW__',json.dumps(W[l],ensure_ascii=False))+"function ordBind(el){")
    s=s[:m.start(1)]+json.dumps(t,ensure_ascii=False)+s[m.end(1):]
m=re.search(r'^const OFFICE_CSS=(".*?");(\r?)$',s,re.M);s=s[:m.start(1)]+json.dumps(json.loads(m[1]).rstrip('\n')+rd('office.css'),ensure_ascii=False)+s[m.end(1):]
open(dst,'w',newline='').write(s)
