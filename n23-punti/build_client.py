# N-23 lato pagina cliente, sopra N-24. Uso: build_client.py src dst
import sys,json,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import testi as X
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
r("function smartSug(ids){","var PDT="+json.dumps(X.PD,ensure_ascii=False)+";\n"+open(D+'/ruota.js',encoding='utf8').read()+"function smartSug(ids){")
r("(sug.length?'<div class=\"v3sug v3s1\">","(pdHas()?'<div id=\"v3pdh\"></div>':sug.length&&!pdFull()?'<div class=\"v3sug v3s1\">")
r("cpPaint();cpLoad();g2Paint();","if(CS==='cart')pdLoad();cpPaint();cpLoad();g2Paint();")
r("var body={ref:amRef(),","var body={plus:pdOrd(),plusk:pdOrd()?PDK:undefined,ref:amRef(),")
r("if(k==='points'||k==='pointslog'){","if(k==='plus'){var pn=(cItem(PDS)||{}).n||'';pdSet('');/* non si ripropone in questa visita ciò che è appena stato rifiutato */PDN=true;try{sessionStorage.setItem('rosso_pdn','1');}catch(_){}PD.t=0;PD.left=0;pdLoad();window.__sig=null;CHK=false;renderCart();cErr((pdHad()?pdT().e1:pdT().er).replace('{n}',pn));return;}if(k==='points'||k==='pointslog'){")
r("prize:j.prize||null,id:j.id,","prize:j.prize||null,plus:(j.plus&&pdHad(1),j.plus||null),id:j.id,")
r("CART={};CHG=[];SNAP=null;CHK=false;PTS=PTC","pdSet('');PD.t=0;CART={};CHG=[];SNAP=null;CHK=false;PTS=PTC")
r("+sum+pzh+(s==='done'&&LAST.pts","+sum+pzh+pdDone(s)+(s==='done'&&LAST.pts")
css=''.join(l.strip() for l in open(D+'/ruota.css',encoding='utf8'))
k="bndPaint();"+("if(CS==='done')dnFit();" if "if(CS==='done')dnFit();" in s else '')+"if(CS==='info'){fitF();";r(k,"pdMount();"+k) # anche sopra la pagina di sola grafica
r("else CART[id]=Math.min(20,q);cSave();}","else CART[id]=Math.min(20,q);cSave();if(SO&&SO.pd)pdLoad();}")
r("var nv0=JSON.stringify([o.nv||null,o.pe||null]);o.nv=j.nv||null;o.pe=j.pe||null;","var nv0=JSON.stringify([o.nv||null,o.pe||null,o.po||null]);o.nv=j.nv||null;o.pe=j.pe||null;o.po=j.po||null;")
r("nv0!==JSON.stringify([o.nv,o.pe])","nv0!==JSON.stringify([o.nv,o.pe,o.po])")
r(".replace('{e}',eur(q.eur)+' €');}",".replace('{e}',eur(q.eur)+' €');if(ok&&$3('v3pdh')){var z=13;b.style.fontSize='13px';while(b.scrollWidth>b.clientWidth+1&&z>9.5){z-=.5;if(z<11&&/\\)$/.test(b.textContent)){b.textContent=b.textContent.replace(/\\s*\\([^)]*\\)$/,'');z=13;}b.style.fontSize=z+'px';}}}")
# i punti dell'offerta presa si sommano alla riga «vous gagnez»: 105 + 1 000
r("b.textContent='⭐ '+n7().earn.replace('{p}',rtN(q.points)).replace('{e}',eur(q.eur)+' €')","b.textContent='⭐ '+n7().earn.replace('{p}',rtN(q.points)+(pdOrd()?' + '+rtN(pdPick().x.x):'')).replace('{e}',eur(q.eur+(pdOrd()?pdPick().x.x/100:0))+' €')")
r('var CSS_STAGE="','var CSS_STAGE="'+css)
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
