# N-25 (29/12/2026, brief dell'ispettore): Office senza finestre del browser, nuovo orario a un tocco. Solo il server (l'Office vive lì). Uso: build_n25.py src dst (da wk285 / wk285t)
import sys,json,os,re
src,dst=sys.argv[1:3];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__));R=lambda f:open(Q+'/'+f).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r("async function soOffice(env,u,b){",R('server.js')+"async function soOffice(env,u,b){")
r("SELECT id,hist,status,five,frev FROM site_orders WHERE id=?1 AND test=?2').bind(id,test).first();if(!r0)return SOJ({ok:false,reason:'nf'});let h=[];","SELECT id,hist,status,five,frev,slot,day,ptime FROM site_orders WHERE id=?1 AND test=?2').bind(id,test).first();if(!r0)return SOJ({ok:false,reason:'nf'});let h=[];")
r("if(!pt)return SOJ({ok:false,reason:'time'});}","if(!pt)return SOJ({ok:false,reason:'time'});/* doppio tocco: la proposta è una */if(r0.status==='proposed'&&r0.ptime===pt)return SOJ({ok:true,pass:null});const why=await ptWhy(env,test,r0,pt);if(why)return SOJ({ok:false,reason:why});}")
r("cap:st.cap,load:st.load,wa:(await env.SITE.get('so_wa'))||SO_WA});}","cap:st.cap,load:st.load,tm:ptDays((await fvPause(env,test)).h),wa:(await env.SITE.get('so_wa'))||SO_WA});}")
T=[{"loc":"it-IT","two":"Tocca ancora per confermare","cl":"Chiudi","save":"Salva","ask":"Il cliente ha chiesto: {t}","asap":"prima possibile","pick":"Scegli un’ora","pro":"Proponi {t}","alt":"Già cambiato da YouFive o dal driver: ora vedi lo stato giusto.","shut":"A quell’ora siamo chiusi: scegli un’altra ora.","past":"Quell’ora è già passata: scegline un’altra.","err":"Non salvato: riprova.","wa":"Numero WhatsApp che riceve gli ordini, con prefisso (es. 32495883938)","num":"Numero non valido: scrivilo con il prefisso, es. 32495883938.","g":"Verde sotto il … %","o":"Rosso sopra il … %","bad":"Valori non validi: il verde deve essere più basso del rosso.","pop":"Il browser ha bloccato la finestra di stampa: consenti l’apertura per questo sito, poi tocca di nuovo Stampa.","pz":"YouFive non risponde: la pausa NON è cambiata. Riprova.","day":"Scegli il giorno","prev":"Mese prima","next":"Mese dopo"},
   {"loc":"fr-BE","two":"Touchez encore pour confirmer","cl":"Fermer","save":"Enregistrer","ask":"Le client a demandé : {t}","asap":"dès que possible","pick":"Choisissez une heure","pro":"Proposer {t}","alt":"Déjà modifié depuis YouFive ou par le livreur : vous voyez maintenant le bon état.","shut":"Nous sommes fermés à cette heure : choisissez-en une autre.","past":"Cette heure est déjà passée : choisissez-en une autre.","err":"Pas enregistré : réessayez.","wa":"Numéro WhatsApp qui reçoit les commandes, avec préfixe (ex. 32495883938)","num":"Numéro non valide : écrivez-le avec le préfixe, ex. 32495883938.","g":"Vert sous … %","o":"Rouge au-dessus de … %","bad":"Valeurs non valides : le vert doit être plus bas que le rouge.","pop":"Le navigateur a bloqué la fenêtre d’impression : autorisez-la pour ce site, puis touchez à nouveau Imprimer.","pz":"YouFive ne répond pas : la pause n’a PAS changé. Réessayez.","day":"Choisissez le jour","prev":"Mois précédent","next":"Mois suivant"}]
assert [*T[0]]==[*T[1]]
STR=r"""(?:"(?:[^"\\]|\\.)*"|'(?:[^'\\]|\\.)*')"""
def office(t,L):
    def q(a,b,n=1):
        nonlocal t
        assert t.count(a)==n,(t.count(a),a[:140]);t=t.replace(a,b)
    def x(a,b,n=1):
        nonlocal t
        t,k=re.subn(a,lambda m:b if isinstance(b,str) else b(m),t);assert k==n,(k,a[:140])
    # ordini: riquadro dell'orario, secondo tocco, esito nella scheda
    x(r" el\.querySelectorAll\('\[data-os\]'\)\.forEach\(b=>b\.onclick=async\(\)=>\{const st=b\.dataset\.st;const o=.*\n"," el.querySelectorAll('[data-os]').forEach(b=>b.onclick=()=>{const st=b.dataset.st,id=b.dataset.os,o=OS.rows.find(x=>x.id===id);if(st==='proposed'&&o)return ptOpen(o);if((st==='refused'||st==='cancelled')&&!tw(b))return;b.disabled=true;ordSend(id,st);});\n el.querySelectorAll('[data-tm]').forEach(b=>b.onclick=()=>ptTap(b.dataset.tm,b.dataset.v));\n")
    q("(ROLE==='analyst'?'':'<div class=\"os-a\">'+ONX(o).map(","(ROLE==='analyst'?'':OS.pt&&OS.pt.id===o.id&&TKNEW(o)?ptBox():sayOf(o)+'<div class=\"os-a\">'+ONX(o).map(")
    q("function renderOrd(){const el=$('ord');if(!el)return;","function renderOrd(){const el=$('ord');if(!el||el.querySelector('.pr-q'))return;")
    q("const h=rvBar()+","const h=sayTop(act.concat(done))+rvBar()+")
    q("if(el._h===h)return;el._h=h;const was={};","if(el._h===h)return;el._h=h;const tr=el.querySelector('.tm-r'),tx=tr?tr.scrollLeft:-1,was={};")
    q("el.innerHTML=h;ordBind(el);\n","el.innerHTML=h;ordBind(el);const tq=el.querySelector('.tm-r');if(tq){const z=[...tq.children].find(c=>c.textContent>=tmH(OS.pt.b));tq.scrollLeft=tx>=0?tx:z?z.offsetLeft-tq.offsetLeft-8:0;}\n")
    q("OS.load=r.load||[];","OS.load=r.load||[];OS.tm=r.tm;")
    # servizio: numero WhatsApp, pause
    q("function renderServ(){const el=$('serv');if(!el)return;","function renderServ(){const el=$('serv');if(!el||el.querySelector('.pr-q')||el.contains(document.activeElement)&&document.activeElement.tagName==='INPUT')return;")
    q("esc(OS.wa||'')+'</button></div>'+plList()","esc(OS.wa||'')+'</button></div>'+(OS.sm?'<div class=\"res ko\" style=\"display:block\" role=\"status\">'+esc(OS.sm)+'</div>':'')+waForm()+plList()")
    x(r" \$\('ordWa'\)\.onclick=async\(\)=>\{.*\n"," waBind();\n")
    q("if(!p||!confirm(PLT.conf))return;","if(!p)return;OS.sm='';")
    q("else alert(PLT.e[r.reason]||PLT.e.five);return renderServ();","else OS.sm=PLT.e[r.reason]||PLT.e.five;return renderServ();")
    q("x.onclick=()=>plTap(x.dataset.pl,x.dataset.v)","x.onclick=()=>{if(x.dataset.pl!=='drop'||tw(x,PLT.conf))plTap(x.dataset.pl,x.dataset.v);}")
    x(r"\{scope,duration\}\);if\(r\.ok\)pzSet\(r\);else alert\("+STR+r"\);","{scope,duration});OS.sm=r.ok?'':NT.pz;if(r.ok)pzSet(r);")
    # stampa bloccata dal browser
    x(r"'width=420,height=700'\);if\(!w\)\{alert\("+STR+r"\);return;\}","'width=420,height=700');if(!w){OS.say={id:o.id,x:NT.pop};ordPaint();return;}")
    x(r"'width=520,height=720'\);if\(!w\)\{alert\("+STR+r"\);return;\}","'width=520,height=720');if(!w){SA.msg=NT.pop;SA.ko=1;salaR(1);return;}")
    # soglie dei recuperi
    x(r"\$\('recThr'\)\.onclick=async e=>\{.*?else alert\("+STR+r"\);\};","$('recThr').onclick=e=>{e.preventDefault();const a=$('recThr'),w=a.closest('small'),z=$('recF');if(z)return z.remove();w.insertAdjacentHTML('afterend','<div class=\"of-f\" id=\"recF\"><div class=\"g\"><label>'+NT.g+'<input id=\"recG\" type=\"number\" inputmode=\"decimal\" min=\"0\" max=\"100\" step=\"0.5\" value=\"'+t.g+'\"></label><label>'+NT.o+'<input id=\"recO\" type=\"number\" inputmode=\"decimal\" min=\"0\" max=\"100\" step=\"0.5\" value=\"'+t.o+'\"></label></div><div class=\"os-a\"><button type=\"button\" class=\"b bk\" id=\"recX\">'+NT.cl+'</button><button type=\"button\" class=\"b bg\" id=\"recS\">'+NT.save+'</button></div></div>');$('recX').onclick=()=>$('recF').remove();$('recS').onclick=async()=>{const b=$('recS'),x=await api('recthr',{g:Number($('recG').value),o:Number($('recO').value)});if(x.ok)loadRec();else nt(b,NT.bad);};};")
    # domande rimaste: secondo tocco, con la spiegazione sotto il bottone
    x(r"if\(!confirm\((.*?)\)\)return;(?=await api\('exps'|const x=await api\('(?:integ|backup)')",lambda m:"if(!tw(b,"+m[1]+"))return;",3)
    x(r"if\(on&&!confirm\((.*?\+v\.now)\)\)return;",lambda m:"if(on&&!tw(b,"+m[1]+"))return;")
    # segnalibro che lavora sulla pagina delle comande: scrive l'esito in una striscia, non in una finestra
    q("const code=\"(async()=>{try{","const code=\"(async()=>{const say=x=>{const d=document.createElement('div');d.textContent=x;d.style.cssText='position:fixed;z-index:99999;left:12px;right:12px;top:12px;padding:16px;border-radius:14px;background:#14181f;color:#fff;font:700 16px sans-serif';document.body.append(d);setTimeout(()=>d.remove(),9000)};try{")
    q("alert('ROSSO","say('ROSSO",3)
    # «Altra ora» delle prenotazioni: stesso riquadro
    q("'<div class=\"ns\">'+(d?d.times:[]).filter(z=>N.day!==bkDay(x.at)||z!==bkHour(x)).map(z=>'<button type=\"button\" data-pp=\"time\" data-v=\"'+z+'\" class=\"'+(z===N.time?'on':'')+'\">'+z+'</button>').join('')+'</div>'","tmBox('data-pp=\"time\"',N.day===bkDay(x.at)?tmM(bkHour(x)):-1,[15,30,45,60,90],z=>!!d&&d.times.includes(z),(d?d.times:[]).filter(z=>N.day!==bkDay(x.at)||z!==bkHour(x)),N.time)") if "'<div class=\"ns\">'+(d?d.times:[]).filter(" in t else q("</div><div class=\"ns\">'+(d?d.times:[]).filter(z=>N.day!==bkDay(x.at)||z!==bkHour(x)).map(z=>'<button type=\"button\" data-pp=\"time\" data-v=\"'+z+'\" class=\"'+(z===N.time?'on':'')+'\">'+z+'</button>').join('')+'</div>':","</div>'+tmBox('data-pp=\"time\"',N.day===bkDay(x.at)?tmM(bkHour(x)):-1,[15,30,45,60,90],z=>!!d&&d.times.includes(z),(d?d.times:[]).filter(z=>N.day!==bkDay(x.at)||z!==bkHour(x)),N.time):")
    q("const ns=document.querySelector('.bk-n .ns'),h=x&&bkHour(x),z=ns&&[...ns.children].find(q=>q.textContent>=h);if(z)ns.scrollTop=z.offsetTop-ns.offsetTop-44;return;}","const ns=document.querySelector('.bk-n .tm-r'),h=x&&bkHour(x),z=ns&&[...ns.children].find(q=>q.textContent>=h);if(z)ns.scrollLeft=z.offsetLeft-ns.offsetLeft-8;return;}")
    q("function ordBind(el){",R('office.js').replace('__NT__',json.dumps(L,ensure_ascii=False))+"function ordBind(el){")
    for w in ('prompt(','confirm(','alert('):assert w not in t,(w,t[t.index(w)-90:t.index(w)+60])
    return t
for k,l in (('OFFICE_JS',0),('OFFICE_JS_FR',1)):
    m=re.search(r'^const '+k+r'=(".*?");(\r?)$',s,re.M);s=s[:m.start(1)]+json.dumps(office(json.loads(m[1]),T[l]),ensure_ascii=False)+s[m.end(1):]
m=re.search(r'^const OFFICE_CSS=(".*?");(\r?)$',s,re.M);s=s[:m.start(1)]+json.dumps(json.loads(m[1]).rstrip('\n')+'\n'+R('office.css'),ensure_ascii=False)+s[m.end(1):]
open(dst,'w',newline='').write(s)
