# Conferma del cellulare con WhatsApp nel sito (Maurizio, 29/12/2026 18:04: strada A). Uso: build_n29.py client|worker|prova src dst (da wk288 / wk294 / wk294t)
import sys,os,re
k,src,dst=sys.argv[1:4];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__));rd=lambda f:open(Q+'/'+f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
if k=='client':
    for c in ('WAP','WAT','waBox','waGo','waOk','v3wer'):assert not re.search(r'\b'+c+r'\b',s),c
    r("nx==='phone'&&!v.po?'<small>'+esc(t.n)+'</small>':'')","nx!=='phone'?'':v.po?waBox():'<small>'+esc(t.n)+'</small>')")
    r("vib(10);if(b.getAttribute('data-sp')==='qr')spGo();else{","vib(10);var k=b.getAttribute('data-sp');if(k==='qr')spGo();else if(k==='wa'){WAP.sent=1;setTimeout(qrDraw,400);}else if(k==='wck')waChk();else if(k==='wre'){WAP={};qrDraw();}else{")
    r("/* Nella Rete una riga sola: i passi stanno nel QR",rd('client.js')+"/* Nella Rete una riga sola: i passi stanno nel QR")
    # mentre si aspetta il messaggio la spiegazione generale lascia il posto ai due bottoni
    r("return '<div class=\"v3bs\"><b>🤝 '+esc(t.t)+'</b><p>'+esc(t.s)+'</p><ol>'","return '<div class=\"v3bs\"><b>🤝 '+esc(t.t)+'</b>'+(WAP.sent?'':'<p>'+esc(t.s)+'</p>')+'<ol>'")
    r("#v3qr .qz .v3b.red{min-height:44px}}","#v3qr .qz .v3b.red,#v3qr .v3bs .v3b{min-height:44px}}@media(max-height:600px) and (max-width:699px){.v3bs:has(.wa) ol{grid-template-columns:1fr 1fr}.v3bs:has(.wa) li{padding:4px 9px;gap:7px;font-size:12.5px}.v3bs:has(.wa) li.on{grid-column:1/-1;font-size:15px}}@media(max-height:500px) and (min-width:700px){.v3bs:has([data-sp=wck]){grid-template-columns:1fr 1fr}.v3bs:has([data-sp=wck])>:not(.v3b){grid-column:1/-1}}")
    r(".v3bs{display:grid;gap:8px;",".v3bs .v3wer{color:#ff9aa0!important}.v3bs .v3b[disabled]{opacity:.45}.v3bs{display:grid;gap:8px;")
else:
    assert 'meTel' not in s
    r("async function meProf(env,req,b,tt){",rd('server.js')+"async function meProf(env,req,b,tt){")
    r(" if(p==='/api/me/profile')return meProf(env,req,b,tt);"," if(p==='/api/me/tel')return meTel(env,req,b);\n if(p==='/api/me/profile')return meProf(env,req,b,tt);")
    if k=='prova':
        # Solo sito di prova: WhatsApp FINTO. Nessun messaggio parte e nessun numero vero viene chiamato.
        r("return /^https:\\/\\/wa\\.me\\/[1-9]\\d{7,14}\\?text=YouFive%20\\d{6}$/.test(j.link)","return /^\\/whatsapp-finto\\?c=\\d{6}$/.test(j.link)")
        r("|site-step|site-reservation)$/","|site-step|site-reservation|site-phone)$/")
        r("phoneOpen:false,needsProfile:false,","phoneOpen:true,needsProfile:false,")
        r(" /* Profilo FINTO del cliente inventato (A3)"," if(p==='site-phone')return b.action==='start'?J((await kvG('sim_sp'))==='1'?{verified:true}:{verified:false,link:'/whatsapp-finto?c='+String(1e5+crypto.getRandomValues(new Uint32Array(1))[0]%9e5),end:'01',minutes:10}):J({verified:(await kvG('sim_sp'))==='1'});\n /* Profilo FINTO del cliente inventato (A3)")
        r("if(u.pathname==='/nuovo'){","if(u.pathname==='/whatsapp-finto'){if(req.method==='POST'){await kvS('sim_sp','1');return SOJ({ok:true});}const c=u.searchParams.get('c')||'';if(!/^\\d{6}$/.test(c))return PG('<h1>Collegamento non valido</h1>');return PG('<h1>🟢 WhatsApp finto</h1><p>Sul sito vero qui si apre WhatsApp con il messaggio già scritto. Nella prova non parte niente.</p><dl><dt>A</dt><dd>YouFive</dd><dt>Messaggio</dt><dd>YouFive '+c+'</dd></dl><button id=\"g\">Invia ➤</button><script>document.getElementById(\"g\").onclick=async function(){this.disabled=true;await fetch(\"/whatsapp-finto\",{method:\"POST\"});this.textContent=\"Inviato ✓ Torna alla pagina di prima\";setTimeout(function(){window.close();},900);}</script>');}\nif(u.pathname==='/nuovo'){")
open(dst,'w',newline='').write(s)
