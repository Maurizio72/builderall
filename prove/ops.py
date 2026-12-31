# Differenza fra due file come elenco di pezzi [inizio, fine, testo] in unità UTF-16: per aggiornare il sito di prova partendo da ciò che c'è già online. Uso: ops.py vecchio nuovo uscita.json
import sys,json,re,difflib,hashlib
a,b=(open(p,newline='',encoding='utf8').read() for p in sys.argv[1:3])
u=lambda s:len(s.encode('utf-16-le'))//2
def diff(x,y,cut):
    X,Y=re.findall(cut,x,re.S),re.findall(cut,y,re.S)
    p=[0]
    for t in X:p.append(p[-1]+len(t))
    for tag,i,j,k,l in difflib.SequenceMatcher(None,X,Y,False).get_opcodes():
        if tag!='equal':yield p[i],p[j],''.join(Y[k:l])
ops=[]
for s,e,t in diff(a,b,r'[^\n]*\n|[^\n]+$'):
    o=a[s:e]
    if len(o)>400:
        # righe lunghissime (Office): si guarda dentro, riga per riga
        ol,tl=o.split('\n'),t.split('\n');n=len(tl)-len(ol);base=s
        m=difflib.SequenceMatcher(None,o,t,False) if len(o)<3000 else None
        for q in diff(o,t,r'[^;}]*[;}]|[^;}]+$'):ops.append((s+q[0],s+q[1],q[2]))
    else:ops.append((s,e,t))
r=a
for s,e,t in reversed(ops):r=r[:s]+t+r[e:]
assert r==b
out=[];pos=0;pu=0
for s,e,t in ops:
    pu+=u(a[pos:s]);su=pu;pu+=u(a[s:e]);pos=e;out.append([su,pu,t])
open(sys.argv[3],'w',encoding='utf8').write(json.dumps(out,ensure_ascii=False,separators=(',',':')))
print(len(out),'pezzi',sum(len(x[2]) for x in out),'caratteri',hashlib.sha256(b.encode()).hexdigest()[:12])
