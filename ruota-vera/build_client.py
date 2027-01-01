# La ruota sulla pagina vera in linea (wk345p-grafica, a8e6f4a49650). Uso: build_client.py src dst. Solo n23-punti e la frase per l'ordine arrivato a posti finiti.
import sys,os,json,subprocess,importlib.util as iu
D=os.path.dirname(os.path.abspath(__file__));sp=iu.spec_from_file_location('tv',D+'/testi.py');X=iu.module_from_spec(sp);sp.loader.exec_module(X)
subprocess.run([sys.executable,D+'/../n23-punti/build_client.py',*sys.argv[1:3]],check=True)
s=open(sys.argv[2],newline='',encoding='utf8').read()
a="||o==='closed')return '';return '<p class=\"v3pdd\""
assert s.count(a)==1
s=s.replace(a,"||o==='closed')return '';if(o==='full'){var fl="+json.dumps(X.FULL,ensure_ascii=False)+";return '<p class=\"v3pdd\" role=\"status\">'+esc(fl[L()]||fl.fr)+'</p>';}return '<p class=\"v3pdd\"")
for no in ("v3qs","Mandami il link","shBand"):assert no not in s,no
open(sys.argv[2],'w',newline='',encoding='utf8').write(s)
subprocess.run([sys.executable,D+'/../girato/build_client.py',sys.argv[2],sys.argv[2]],check=True) # telefono girato: il tasto «avanti» si raggiunge
