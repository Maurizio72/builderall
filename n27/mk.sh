set -e; cd /home/claude/rosso-media/n27; B=/home/claude/rosso-local/bench
python3 build_n27.py ../wk/wk289.js $B/worker.n27.js; python3 build_n27.py ../wk/wk289t.js $B/worker.n27t.js; cp ../wk/wk288.js $B/v3.n27.js
for w in n27 n27t; do cp $B/worker.$w.js /tmp/$w.mjs; node --check /tmp/$w.mjs; done
python3 - <<'P'
import json,re
s=open('/tmp/n27.mjs',newline='').read()
for k in('OFFICE_JS','OFFICE_JS_FR'):open('/tmp/'+k+'.js','w').write(json.loads(re.search(r'^const '+k+r'=(".*?");\r?$',s,re.M)[1]))
P
node --check /tmp/OFFICE_JS.js; node --check /tmp/OFFICE_JS_FR.js; sha256sum $B/worker.n27.js $B/worker.n27t.js | cut -c1-12; echo costruito
