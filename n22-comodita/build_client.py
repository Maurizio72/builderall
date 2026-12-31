# N-22 lato pagina cliente, sopra N-21. Uso: build_client.py src dst
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import testi as X
s=open(sys.argv[1],newline='',encoding='utf8').read();j=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
c=open(D+'/client.js',encoding='utf8').read()
for k,x in (('DV',X.DV),('HO',X.HO),('FQ',X.FQ)): c=c.replace('__'+k+'__',j(x))
r("/* ---------- Home: la pagina del locale.",c+"/* ---------- Home: la pagina del locale.")
r("'</small></button></div>'+\n '<button type=\"button\" class=\"hf\" data-n7=\"book\">","'</small></button></div>'+(TAV?'':'<i id=\"v3dvs\" hidden></i>'+hoHtml())+\n '<button type=\"button\" class=\"hf\" data-n7=\"book\">")
r("esc(D3().call)+'</a></div>'+fFoot(fT());","esc(D3().call)+'</a></div>'+shHtml(mb)+fFoot(fT());")
r("if(v0&&v1)v1.replaceWith(v0);P.scrollTop=y;}lpPaint();","if(v0&&v1)v1.replaceWith(v0);var dv=$3('v3dvs');if(dv){dvPaint();var fo=DVB.contains(document.activeElement);dv.replaceWith(DVB);if(fo)$3('v3dvq').focus();}P.scrollTop=y;}lpPaint();")
r("setTimeout(function(){GEO.q='';geoCheck(true);","setTimeout(function(){var a0=$3('v3cad');if(a0&&!a0.value&&DVA)a0.value=DVA;GEO.q='';geoCheck(true);")
r("if(k==='pref')s.hidden=false;if(k==='ordini'","if(k==='pref')s.hidden=false;if(k==='faq')fqDraw();if(k==='ordini'")
r("function all3(){","function all3(){fqDraw();")
s=s.rstrip('\n')+"\n(function(){var s=document.createElement('style');s.id='v3n22';s.textContent="+j(open(D+'/style.css',encoding='utf8').read())+";document.head.appendChild(s);})();\n"
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
