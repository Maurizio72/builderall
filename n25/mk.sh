set -e; cd /home/claude/rosso-media/n25; B=/home/claude/rosso-local/bench
python3 build_n25.py ../wk/wk285.js $B/worker.n25.js; python3 build_n25.py ../wk/wk285t.js $B/worker.n25t.js; cp ../wk/wk284.js $B/v3.n25.js
for w in n25 n25t; do cp $B/worker.$w.js /tmp/$w.mjs; node --check /tmp/$w.mjs; done
python3 - <<'P'
import json,re
s=open('/tmp/n25.mjs',newline='').read()
for k in('OFFICE_JS','OFFICE_JS_FR'):open('/tmp/'+k+'.js','w').write(json.loads(re.search(r'^const '+k+r'=(".*?");\r?$',s,re.M)[1]))
P
node --check /tmp/OFFICE_JS.js; node --check /tmp/OFFICE_JS_FR.js; sha256sum $B/worker.n25.js $B/worker.n25t.js | cut -c1-12; echo costruito
