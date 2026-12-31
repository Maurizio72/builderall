#!/usr/bin/env python3
"""Pronta per il sito vero, tutto in un comando: wk/<online>.js + N-30 B+C+A + E+F + incassi + uscite + schede + apertura + freno (I-33) + c6-storie (storie di Ciro, COSTRUTTORE 4).
Uso: python3 n30e/compone.py wk314.js <uscita>.js [cartella delle storie]

c6 è obbligatoria (COSTRUTTORE 4, 31/12/2026): senza, una storia approvata e non ancora uscita partirebbe come post normale.
ONLINE dal 31/12/2026 10:57: wk327 = 04c356027277, Cloudflare 3dae3067. Ritorni: f37f96d3 (wk324, 10:42), 30212ec8 (stanotte). Tutte con le storie.
Prima di tornare a una versione senza c6: Office, «Ferma tutte». Le storie sono online dal 31/12/2026 01:08 (wk314 + storie = ed014be6228a, Cloudflare 30212ec8). Base sempre wk314.js pulito. Niente sul sito vero senza l'«invia» di Maurizio."""
import os,subprocess,sys,tempfile
R='/home/claude/rosso-media/';sys.path[:0]=[R+'wk',R+'n30e',R+'i33']
import n30b_build as B, build as E, incassi, uscite, schede, apertura, pausa, frena
C6='ciro_in_','photo_stories'
c6=(sys.argv[3] if len(sys.argv)>3 else R+'c6-storie')+'/build_c6.py'
if not os.path.exists(c6) or 'photo_stories' not in open(c6,encoding='utf8').read():sys.exit('FERMO: manca c6-storie (storie di Ciro). Senza non si pubblica.')
s=E.srv(B.srv(sys.argv[1]))
for m in (incassi,uscite,schede,apertura,pausa,frena):s=m.srv(s)
if 'photo_stories' in s:sys.exit('FERMO: la base contiene già le storie, c6 non va messa due volte.')
with tempfile.TemporaryDirectory() as d:
    a,b=d+'/a.js',d+'/b.js';open(a,'w',newline='',encoding='utf8').write(s);subprocess.run([sys.executable,c6,a,b],check=True);s=open(b,newline='',encoding='utf8').read()
if any(x not in s for x in C6):sys.exit('FERMO: c6 non risulta nel file finale.')
open(R+'wk/'+sys.argv[2],'w',newline='',encoding='utf8').write(s)
