# I-35-b (29/12/2026, brief dell'ispettore): gradini spenti alla nascita, amico solo dal link di questa visita, «Diventa sponsor». Uso: build_n21.py client|worker src dst (da wk282 / wk283)
import sys,os
k,src,dst=sys.argv[1:4];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__))
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
if k=='worker':
    r("return {points:c.points!==false,invite:stNum(c.invite,3),passes:stNum(c.passes,1),home:c.home!==false,","return {points:c.points===true,invite:stNum(c.invite,0),passes:stNum(c.passes,1),home:c.home===true,")
    r("async function stCfg(env,tt){","/* Ogni gradino nasce spento: lo accende il locale dall'Office. Con tutti spenti YouFive non viene nemmeno chiamato e resta il sito di prima. */\nconst stOff=c=>!c.points&&!c.invite&&!c.home;\nasync function stCfg(env,tt){")
    r("const c=await stCfg(env,tt),rule=await stRule(env,tt,c);","const c=await stCfg(env,tt);if(stOff(c))return meJ(aft?{ok:true,step:-1}:{ok:true,step:0,friend:null});const rule=await stRule(env,tt,c);")
    r("return meJ(code||j.needsProfile===true?{ok:true,step:3,url:code?stLink(u,code):'',np:!code,tx:stTxt(c)}:{ok:true,step:1});","return meJ(code||stMis(j).length?{ok:true,step:3,url:code?stLink(u,code):'',np:!code,tx:stTxt(c)}:{ok:true,step:1});")
    i=s.index("/* L'amico che ha portato questo cliente:");j=s.index("async function stOffice(");s=s[:i]+"/* «Diventa sponsor»: i passi che mancano, come li dice YouFive. */\nconst stMis=j=>j.invite?[]:Array.isArray(j.missing)?j.missing.filter(x=>['email','profile','phone'].includes(x)):j.needsProfile===true?['profile']:[];\n"+s[j:]
    # chi ti ha portato è solo il link di questa visita: mai l'ultimo ordine con la stessa email
    r("ref:await stFriend(env,tt,email,b.ref)||undefined","ref:stRef(b.ref)||undefined")
    r("needsProfile:j.needsProfile===true,...(j.today","needsProfile:j.needsProfile===true,missing:stMis(j),po:j.phoneOpen===true,...(j.today")
else:
    # i nomi di stile nuovi non devono esistere già: il 29/12 «v3sp» era quello dei passi del carrello e li ha messi in colonna
    import re
    for c in set(re.findall(r'v3bs\w*',open(Q+'/client.js').read()+open(__file__).read())):assert not re.search(r'\b'+c+r'\b',s),c
    r("function doneDraw(){",open(Q+'/client.js').read()+"function doneDraw(){")
    r("/* Il codice dell'amico resta sul telefono 90 giorni, o finché la persona non è nella rete; vale l'ultimo link aperto. */","/* Il codice dell'amico vale per questa visita (la scheda aperta), finché la persona non è nella rete. */")
    r("(function(){try{var q=new URLSearchParams(location.search),c=q.get('amico');","(function(){try{localStorage.removeItem('rosso_amico');var q=new URLSearchParams(location.search),c=q.get('amico');")
    r("localStorage.setItem('rosso_amico',JSON.stringify({c:c,t:Date.now()}));","sessionStorage.setItem('rosso_amico',c);")
    r("var a=JSON.parse(localStorage.getItem('rosso_amico')||'null');return a&&Date.now()-a.t<7776e6&&/^[A-Za-z0-9_-]{4,64}$/.test(a.c)&&!(meIn()&&ME.member)?a.c:undefined;","var a=sessionStorage.getItem('rosso_amico');return a&&/^[A-Za-z0-9_-]{4,64}$/.test(a)&&!(meIn()&&ME.member)?a:undefined;")
    # gradino Home spento: resta il bottone «aggiungi» di prima, dove c'era
    r("ins=grHome()&&SGF<2&&!(LAST.g&&LAST.g.s>2&&meIn());","ins=SGF<2&&(SO&&SO.gs&&!SO.gs[2]?!instApp()&&!!window.__bip:grHome()&&!(LAST.g&&LAST.g.s>2&&meIn()));")
    # «Diventa sponsor» nella conferma, nella Rete e nel QR «Invita»
    r("<b>'+esc(t.g3)+'</b><small>'+esc(g.np?t.g3n:t.g3s)+'</small>","<b>'+esc(g.np?spT().t:t.g3)+'</b><small>'+esc(g.np?spT().s:t.g3s)+'</small>")
    r("data-grb=\"prof\">'+esc(t.g3p)+'</button>'","data-grb=\"qr\">'+esc(spT().g)+'</button>'")
    r(" else if(a==='prof'){pfBox().tab='me';go3('sub','prof');}\n","")
    import re
    for x in ("g3p","g3n"):
        s,n=re.subn(r"(?<=,)"+x+r":'[^']*',","",s);assert n==4,(x,n)
    a="'<div class=\"ri\"><b>'+esc(t.ti)+'</b><p>'+esc(v.needsProfile?t.np:v.invite?t.ex:t.no)+'</p>'+(v.needsProfile?'<button type=\"button\" class=\"v3b red\" data-rb=\"prof\">'+esc(t.nb)+'</button>':v.invite?"
    r(a,"'<div class=\"ri\">'+(spMis(v).length?spRow():'<b>'+esc(t.ti)+'</b><p>'+esc(v.invite?t.ex:t.no)+'</p>'+(v.invite?")
    r("data-mn=\"rt\">'+esc(m.rt)+'</button>')+'</div>'+\n  '<p class=\"rn\">'","data-mn=\"rt\">'+esc(m.rt)+'</button>'))+'</div>'+\n  '<p class=\"rn\">'")
    r("if(!v.invite)return '<div class=\"qz\"><i>➕</i><b>'+esc(v.needsProfile?r.np:t.x)+'</b>'+(v.needsProfile?'<button type=\"button\" class=\"v3b red\" data-qp=\"1\">'+esc(r.nb)+'</button>':'')+'</div>';","if(spMis(v).length)return '<div class=\"qz\">'+spBox(v)+'</div>';if(!v.invite)return '<div class=\"qz\"><i>➕</i><b>'+esc(t.x)+'</b></div>';")
    r("closest('#v3qr [data-qv],#v3qr [data-qp]')","closest('#v3qr [data-qv]')");r("if(b.hasAttribute('data-qp')){pfBox().tab='me';go3('sub','prof');return;}","")
    r("if(a==='prof'){pfBox().tab='me';go3('sub','prof');return;}","")
    for x in ("np","nb"):
        s,n=re.subn(","+x+":'[^']*'(?=,n[bo]:)","",s);assert n==4,(x,n)
    r(".v3ap{position:relative",'.v3bsr{display:flex!important;align-items:center;justify-content:space-between;gap:10px}.v3bsr b{font:800 15px/1.15 Inter,sans-serif;min-width:0}.v3bsr .v3b{flex:none;padding:0 16px}.v3bs{display:grid;gap:8px;text-align:left;width:100%;max-width:420px}#v3qr .qz .v3bs>b{font:800 19px/1.2 Inter,sans-serif;max-width:none}#v3 .v3bs p,.v3bs p{margin:0;font-size:13.5px;line-height:1.3;color:#b9c1cc;text-align:left}.v3bs ol{list-style:none;margin:0;padding:0;display:grid;gap:7px}.v3bs li{display:flex;align-items:center;gap:10px;min-height:44px;padding:4px 12px;border-radius:14px;border:1px solid #2a3240;background:#0d1118;font:700 15px/1.2 Inter,sans-serif;color:#c6cbd4}#v3qr .qz .v3bs li i{font-style:normal;font-size:13px;line-height:22px;width:22px;height:22px;flex:none;text-align:center;border-radius:50%;border:0;box-shadow:none;background:#2a3240;color:#fff}.v3bs li.on{border-color:#22d3ee;color:#fff}#v3qr .qz .v3bs li.on i{background:#22d3ee;color:#04222a}.v3bs li.ok{border-color:#2ee59d88;color:#9df3cf}#v3qr .qz .v3bs li.ok i{background:#2ee59d;color:#04261a}.v3bs small{font-size:12.5px;line-height:1.3;color:#b9c1cc}.v3net .ri:has(.v3bsr){align-self:start}@media(max-height:600px){#v3 .wd .ws{display:none!important}.v3bs{gap:6px}.v3bs ol{gap:5px}.v3bs li{min-height:36px}#v3 .v3bs p,.v3bs p{font-size:12.5px}#v3qr .qz .v3b.red{min-height:44px}}@media(max-height:500px) and (min-width:700px){.v3bs{max-width:760px}.v3bs ol{grid-template-columns:repeat(3,1fr)}#v3qr .qz:has(.v3bs){padding-top:12px}}.v3ap{position:relative')
open(dst,'w',newline='').write(s)
