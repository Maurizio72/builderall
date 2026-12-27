# Riquadro punti: «Iscriviti» per prima con la clausola in vista, poi «Già iscritto» (Maurizio, 27/12/2026 22:06)
R='/home/claude/rosso-media/wk/';B='/home/claude/rosso-local/bench/'
c=open(R+'wk209.js').read()
def r(a,b,n=1):
    global c
    assert c.count(a)==n,(c.count(a),a[:90]); c=c.replace(a,b)
r("RWT={fr:['Déjà inscrit','Je m’inscris','Points seuls','Sans'],it:['Già iscritto','Mi iscrivo','Solo punti','Senza'],en:['Member','Sign up','Points only','None'],nl:['Al lid','Inschrijven','Alleen punten','Zonder']}","RWT={fr:['S’inscrire','Déjà inscrit','Points seuls','Sans'],it:['Iscriviti','Già iscritto','Solo punti','Senza'],en:['Sign up','Member','Points only','None'],nl:['Inschrijven','Al lid','Alleen punten','Zonder']}")
r("['a','j','p','n'].map(function(k,i)","['j','a','p','n'].map(function(k,i)")
r("AUT=true;RWV='';}else if(k==='n')","AUT=true;RWV='a';}else if(k==='n')")
# si apre su «Iscriviti»; la spunta sulla scheda compare solo per ciò che il cliente ha scelto
r("st=rwSt(),v=RWV||st,d=DQ(),n=RWT","st=rwSt(),v=RWV||(st==='a'?'j':st),d=DQ(),n=RWT")
r("if(v==='j'&&!JN&&!jnOk())v=st;","if(v==='j'&&!JN&&!jnOk())v=st;if(st==='a'&&v!=='a')st='';")
open(R+'wk212.js','w').write(c);open(B+'v3.chiaro.js','w').write(c)
