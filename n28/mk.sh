set -e; cd /home/claude/rosso-media/n28; B=/home/claude/rosso-local/bench
python3 build_n28.py ../wk/wk292.js $B/worker.n28.js; python3 build_n28.py ../wk/wk292t.js $B/worker.n28t.js; cp ../wk/wk288.js $B/v3.n28.js; cp n28.test.mjs $B/
for w in n28 n28t; do cp $B/worker.$w.js /tmp/$w.mjs; node --check /tmp/$w.mjs; done
sha256sum $B/worker.n28.js $B/worker.n28t.js | cut -c1-12
