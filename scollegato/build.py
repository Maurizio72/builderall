# «Google scollegato» nella banda del Live, tasto Ricollega, mese della cassa, colori della Corsa. Uso: build.py src dst (vero o prova)
import sys,json,re
src,dst=sys.argv[1:3];s=open(src,newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:120]);s=s.replace(a,b)
# server: «scollegato» si dice solo quando è il permesso a mancare; un errore di rete resta «riprovo da solo»
r("async function ofAdsSrc(env,key,sqlPrev,read){","const perOff=e=>/expired or revoked|invalid_grant|unauthorized_client|non collegato|Meta 190\\b/i.test(String(e||''));\nasync function ofAdsSrc(env,key,sqlPrev,read){")
r("return c.at?{at:c.at,spend:c.spend,clicks:c.clicks,camp:c.camp,old:t-c.at>1200000}:{at:0};}","const off=perOff(c.err)?{off:1}:{};return c.at?{at:c.at,spend:c.spend,clicks:c.clicks,camp:c.camp,old:t-c.at>1200000,...off}:{at:0,...off};}")
r("!(gt&&gt.refresh&&String(gt.scope||'').includes('auth/adwords'))?null:ofAdsSrc(env,'ads_live_g'","!(gt&&gt.refresh&&String(gt.scope||'').includes('auth/adwords'))?(cfg.gads_customer?{at:0,off:1}:null):ofAdsSrc(env,'ads_live_g'")
T={'it':dict(o='{s} scollegato',t='tocca per ricollegare',c='🔗 Collega',rc='🔗 Ricollega',w='Il permesso è scaduto. I dati già letti restano.',n="'nessun budget acceso'",nl='budget non letto'),'fr':dict(o='{s} déconnecté',t='touchez pour reconnecter',c='🔗 Connecter',rc='🔗 Reconnecter',w='L’autorisation a expiré. Les données déjà lues restent.',n="'aucun budget actif'",nl='budget non lu')}
CSS=".ig-on{outline:2px solid #22d3ee;outline-offset:2px;box-shadow:0 0 22px -4px rgba(34,211,238,.8)}.ig-r{display:block;width:100%;min-height:52px;margin:10px 0 6px;border-radius:14px;border:1.5px solid #ff8a90;background:#c8102e;color:#fff;font:800 1.05rem Inter,system-ui,sans-serif;box-shadow:0 0 22px -4px rgba(255,80,90,.9)}"
i=s.index('#v3',0) if False else None
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    t=T[l];p=s.index('const '+k+'="');q=s.index('\n',p);m=json.loads(s[p+len('const '+k+'='):q].rstrip('\r').rstrip(';'))
    def z(a,b,n=1):
        global m
        assert m.count(a)==n,(k,m.count(a),a[:110]);m=m.replace(a,b)
    z("const bad=now?(k!=='eur'&&A&&!A.at)||(A&&A.old):H2.err;","const off=!!(now&&A&&A.off),bad=now?off||(k!=='eur'&&A&&!A.at)||(A&&A.old):H2.err;")
    z("if(A&&A.at)v=A.spend;const off=","if(A&&A.at)v=A.spend;else if(A&&A.off)v=null;const off=")
    z("let s;if(v==null)s=bad||H2.err?","let s;if(off)s='"+t['t']+"';else if(v==null)s=bad||H2.err?")
    z("const top=now?(k==='eur'","const oT=off?'"+t['o']+"'.replace('{s}',k==='gg'?'Google':'Facebook'):'',top=now?(k==='eur'")
    z("'+LL+'<small>","'+(oT||LL)+'<small>")
    z(t['n'],"(D&&D.bud&&D.bud[k]===null?"+t['n']+":'"+t['nl']+"')")
    z("const AR=k!=='eur'&&D&&D.ar","const AR=!off&&k!=='eur'&&D&&D.ar")
    z("$(id).onclick=()=>{LVW.ads=LVW.ads===k?0:k;","$(id).onclick=()=>{const a=H2.p!=='now'?null:k==='fb'?ADL:k==='gg'?ADL&&ADL.g:null;if(a&&a.off)return igGo(k==='gg'?'gads':'meta');LVW.ads=LVW.ads===k?0:k;")
    # dal Live al tasto: apre Integrazioni e porta la scheda giusta davanti agli occhi
    z("function adsDraw(){","/* Scollegato: un tocco porta al tasto Ricollega di quel servizio. */\nlet IGT='';function igGo(id){IGT=id;dvib(8);go('stato');}\nfunction igSee(){const e=IGT&&$('ig_'+IGT),o=$('integOut');if(!e||!o)return;IGT='';SUBSEL[dKey(PG)]=subTitle(o);if(o.classList.contains('ac-c'))o.click();e.classList.add('ig-on');const v=n=>{if(o.classList.contains('ac-c'))o.click();(e.querySelector('.ig-r')||e).scrollIntoView({block:'center'});if(n)setTimeout(()=>v(n-1),150);};setTimeout(()=>v(3),60);}\nfunction adsDraw(){")
    z("'<div class=\"card\" style=\"border-left:6px solid '+COL[x.color]","'<div class=\"card\" id=\"ig_'+x.id+'\" style=\"border-left:6px solid '+COL[x.color]")
    # scaduto: il tasto sta in cima alla scheda, grande; gli altri comandi restano dove sono
    i=m.index("+x.color.toUpperCase()+");j=m.index('</span></div><table>',i);assert j-i<30;Q=m[j-1];j+=len('</span></div>')
    m=m[:j]+(Q+"+(!ro&&x.err&&x.actions.includes('connect')&&/expired or revoked|invalid_grant|non collegato|Meta 190/i.test(x.err)?'<button type=\"button\" class=\"ig-r\" data-ic=\"'+x.id+'\">"+t['rc']+"</button><small>"+t['w']+"</small>':'')+"+Q)+m[j:]
    z("el.innerHTML=h;\nconst HELP={","el.innerHTML=h;igSee();\nconst HELP={")
    # mese della cassa: «Nessuna differenza» solo se davvero non ce ne sono (nota del LETTORE SITO)
    z(".filter(Boolean).join(' · '):KF_T.z)+'</small></div>'",".filter(Boolean).join(' · '):m.g||m.r?'':KF_T.z)+'</small></div>'")
    s=s[:p]+'const '+k+'='+json.dumps(m,ensure_ascii=False)+';'+s[q:]
r('.dk-b .dk-i{position:relative}','.dk-b .dk-i{position:relative}'+CSS)
if "wait:'#39ff88',ok:'#ffcf3f'" in s:s=s.replace("wait:'#39ff88',ok:'#ffcf3f'","wait:'#ffcf3f',ok:'#39ff88'")
else:print('CORSA: da fare a parte')
open(dst,'w',newline='',encoding='utf8').write(s)
