# U-2 · la verifica in linea (1/1/2027). Uso: build_client.py src dst (dopo amico)
import sys,os
D=os.path.dirname(os.path.abspath(__file__))+'/'
s=open(sys.argv[1],newline='',encoding='utf8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:110]);s=s.replace(a,b)
r("""  '<div class="v3rw" id="v3rw" hidden></div>'+
  '<label class="v3ck pn" id="v3pnr"'+(TAV||!f.email?' hidden':'')+'><input type="checkbox" id="v3pnc"'+(PNT?' checked':'')+'><span>'+esc(PNX[L()]||PNX.fr)+'</span></label>'+
  '<label class="v3ck mk"><input type="checkbox" id="v3mk"'+(MKT?' checked':'')+'><span>'+esc(rwC().mk)+' <a href="/confidentialite/commandes?lang='+(RWC[L()]?L():'fr')+'" target="_blank" rel="noopener">'+esc(rwC().pv)+'</a></span></label><p class="v3pn">'+esc(d.payN)+'</p><label class="v3ck"><input type="checkbox" id="v3chk"'+(CHK?' checked':'')+'><span>'+esc(d.confirmTxt)+'</span></label><p class="v3wn" id="v3ce" style="display:none"></p></div>'+""",
"""  '<p class="v3wn" id="v3ce" style="display:none"></p><div class="v3qs" id="v3qs" data-o="'+QO+'"><button type="button" class="v3qr" id="v3qr" data-q="r" aria-controls="v3rw" aria-expanded="'+(QO==='r')+'" hidden></button><div class="v3rw" id="v3rw" hidden></div>'+
  qRow('p','v3pnc',PNT,'pn',TAV||!f.email,PNX[L()]||PNX.fr)+
  qRow('m','v3mk',MKT,'mk',false,rwC().mk,' <a href="/confidentialite/commandes?lang='+(RWC[L()]?L():'fr')+'" target="_blank" rel="noopener">'+esc(rwC().pv)+'</a>')+
  qRow('c','v3chk',CHK,'cf',false,d.confirmTxt)+'</div></div>'+""")
r("var PNX={",open(D+'verifica.js',encoding='utf8').read()+"var PNX={")
r("function rwPaint(){rwDraw();if(CS==='check')ckFit();}","function rwPaint(){rwDraw();qsPaint();}")
r("var we=CS==='check'?$3('v3rwr')","var we=CS==='check'?(qsOpen('r'),$3('v3rwr'))")
r("window.__form=f;CS='check';renderCart();return;","window.__form=f;CS='check';QO='';renderCart();return;")
css=''.join(open(D+'verifica.css',encoding='utf8').read().splitlines());assert '"' not in css and '\\' not in css
e=s.rindex("document.head.appendChild(s);})();");e+=len("document.head.appendChild(s);})();")
s=s[:e]+"\n(function(){var s=document.createElement('style');s.id='v3qsc';s.textContent=\""+css+"\";document.head.appendChild(s);})();"+s[e:]
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
