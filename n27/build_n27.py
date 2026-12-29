# «Cassa» nell'Office: chiusura con conteggio contanti e carta (Maurizio, 29/12/2026 15:05). Uso: build_n27.py src dst (da wk289 / wk289t)
import sys,json,os,re
src,dst=sys.argv[1:3];s=open(src,newline='').read();Q=os.path.dirname(os.path.abspath(__file__));rd=lambda f:open(Q+'/'+f).read()
for c in ('kx-','kxLoad','KX_OK','office_cash','p_cassa',"/api/banco/cassa'",'const KT='):assert c not in s,c
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:140]);s=s.replace(a,b)
r('id=\\"p_art\\" hidden><div id=\\"art\\"></div></div>','id=\\"p_art\\" hidden><div id=\\"art\\"></div></div><div class=\\"pane\\" id=\\"p_cassa\\" hidden><div id=\\"cassa\\"></div></div>',s.count('id=\\"p_art\\" hidden><div id=\\"art\\"></div></div>'))
r("if(u.pathname==='/api/banco/chi')return chOffice(","if(u.pathname==='/api/banco/cassa')return kxOffice(env,u,b,role,req);\nif(u.pathname==='/api/banco/chi')return chOffice(")
r("async function taOffice(env,u,b,role,req){",rd('server.js')+"async function taOffice(env,u,b,role,req){")
r("h.push([b.status,now,pt||'']);","const by=await kxWho(env,test,b.sg);h.push(by?[b.status,now,pt||'',by]:[b.status,now,pt||'']);")
if 'Sala FINTA' in s:r("  if(b.action==='room')return J({today:","  if(b.action==='onShift')return J({people:[{name:'Marco Prova',since:new Date(Date.now()-36e5).toISOString()}]});if(b.action==='cashLetter')return J({received:true,repeated:false});\n  if(b.action==='room')return J({today:")
r("Promise.all([soRing(env,0),","Promise.all([kxFlush(env),soRing(env,0),")
T=json.loads(rd('testi.json'))
for k,l in (('OFFICE_JS','it'),('OFFICE_JS_FR','fr')):
    m=re.search(r'^const '+k+r'=(".*?");(\r?)$',s,re.M);t=json.loads(m[1])
    def g(a,b,n=1):
        global t
        assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
    assert not (set(T['it'])^set(T['fr']))
    t,n=re.subn(r"(\['art','🍕 [^']+'\])",lambda x:x[1]+",['cassa','💰 "+T[l]['tab']+"']",t);assert n==2,n
    t,n=re.subn(r'(\{l:"[^"]+",t:"serv",f:"oggi"\})',lambda x:x[1]+',{l:"'+T[l]['tab']+'",t:"cassa",f:""}',t);assert n==1,n
    g("ALL.filter(t=>!['banco','post','soc'].includes(t[0]))","ALL.filter(t=>!['banco','post','soc','cassa'].includes(t[0]))")
    g("art:()=>loadArt(),","art:()=>loadArt(),cassa:()=>kxLoad(),")
    g("if(pane.id==='p_art'||","if(pane.id==='p_art'||pane.id==='p_cassa'||");g("free=TAB==='art'||","free=TAB==='art'||TAB==='cassa'||")
    g("nav.classList.toggle('many',ps.length>4);","nav.classList.toggle('many',ps.length>5);nav.classList.toggle('kx-5',ps.length===5);")
    g("JSON.stringify(Object.assign({pin:PIN},b||{}))","JSON.stringify(Object.assign({pin:PIN},window.OFSG?{sg:window.OFSG}:{},b||{}))")
    g("ordStart();salaStart();}","ordStart();salaStart();fmStart();}")
    t,n=re.subn(r"(esc\(ordSrc\(o\)\)\+'</b>)(</small></div>')",r"\1'+kxBy(o)+'\2",t);assert n==1,n
    g("function ordBind(el){",rd('office.js').replace('__KT__',json.dumps(T[l],ensure_ascii=False))+"function ordBind(el){")
    s=s[:m.start(1)]+json.dumps(t,ensure_ascii=False)+s[m.end(1):]
m=re.search(r'^const OFFICE_CSS=(".*?");(\r?)$',s,re.M);s=s[:m.start(1)]+json.dumps(json.loads(m[1]).rstrip('\n')+rd('office.css'),ensure_ascii=False)+s[m.end(1):]
open(dst,'w',newline='').write(s)
