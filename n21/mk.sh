set -e; cd /home/claude/rosso-media/n21; B=/home/claude/rosso-local/bench
python3 build_n21.py worker ../wk/wk283.js $B/worker.n21.js; python3 build_n21.py client ../wk/wk282.js $B/v3.n21.js
python3 build_n21.py worker ../wk/wk283t.js /tmp/t21.js; python3 build_prova21.py /tmp/t21.js $B/worker.n21t.js
node --check $B/v3.n21.js; for w in n21 n21t; do cp $B/worker.$w.js /tmp/$w.mjs; node --check /tmp/$w.mjs; done; sha256sum $B/v3.n21.js $B/worker.n21.js $B/worker.n21t.js | cut -c1-12,65-; echo costruito
