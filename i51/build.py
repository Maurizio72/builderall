#!/usr/bin/env python3
"""I-51 · Prova «metà e metà» del menu (N-24): la metà si assegna SOLO a chi ha scelto «Accetta».
Nota c dell'ispettore, 1/1/2027 ore 01:16: prima la scelta a/b si scriveva nel telefono (sessionStorage `rosso_ms`)
anche a chi aveva rifiutato i cookie, mentre il conteggio voleva già il consenso.
Ora senza «Accetta»: menu di oggi, niente scritto, nessuna parte. Chi accetta entra nella prova dalla pagina dopo.
Solo la pagina del cliente. Uso: python3 i51/build.py <pagina src> <pagina dst>"""
import sys
src,dst=sys.argv[1:];s=open(src,newline='',encoding='utf8').read()
a="if(m!=='prova')return 0;try{v=sessionStorage.getItem('rosso_ms')||'';}catch(_){}"
b="if(m!=='prova')return 0;if(!(window.rossoCk&&rossoCk.get()==='y'))return 0;try{v=sessionStorage.getItem('rosso_ms')||'';}catch(_){}"
assert s.count(a)==1,s.count(a);s=s.replace(a,b)
open(dst,'w',newline='',encoding='utf8').write(s)
