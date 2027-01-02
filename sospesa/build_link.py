# SOLO sito di prova: il link «?ruota=1» fa ricomparire la ruota anche a chi ha già preso l'offerta oggi o ha un ordine in corso, con una Margherita nel carrello. Uso: build_link.py src dst
import sys
s=open(sys.argv[1],newline='',encoding='utf8').read()
a="try{CART=JSON.parse(localStorage.getItem('rosso_cart')||'{}')||{};}catch(_){}";assert s.count(a)==1
s=s.replace(a,"if(location.hostname==='rosso-test.rosso-group.workers.dev'&&/[?&]ruota=1/.test(location.search))try{['rosso_pdh','rosso_pd','rosso_last'].forEach(function(k){localStorage.removeItem(k);});['rosso_pdn','rosso_pdv','rosso_pdq'].forEach(function(k){sessionStorage.removeItem(k);});localStorage.setItem('rosso_cart','{\"b5a0023e-b11b-43c0-93d3-b98347513bfb\":1}');}catch(_){}\n"+a)
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
