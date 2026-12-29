set -e; cd /home/claude/rosso-media/n29; B=/home/claude/rosso-local/bench
python3 build_n29.py client ../wk/wk288.js $B/v3.n29.js; python3 build_n29.py worker ../wk/wk294.js $B/worker.n29.js; python3 build_n29.py prova ../wk/wk294t.js $B/worker.n29t.js
node --check $B/v3.n29.js; for w in n29 n29t; do cp $B/worker.$w.js /tmp/$w.mjs; node --check /tmp/$w.mjs; done; grep -q "n29:" $B/bench.mjs || sed -i "7s/const F={/const F={n29:{w:'worker.n29.js',v:'v3.n29.js'},/" $B/bench.mjs; sha256sum $B/v3.n29.js $B/worker.n29.js $B/worker.n29t.js | cut -c1-12
