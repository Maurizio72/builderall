set -e; cd /home/claude/rosso-media/n30; B=/home/claude/rosso-local/bench
python3 build_n30.py client ../wk/wk288.js $B/v3.n30.js; python3 build_n30.py worker ../wk/wk294.js $B/worker.n30.js; python3 build_n30.py prova ../wk/wk294t.js $B/worker.n30t.js
node --check $B/v3.n30.js; for w in n30 n30t; do cp $B/worker.$w.js /tmp/$w.mjs; node --check /tmp/$w.mjs; done; grep -q "n30:" $B/bench.mjs || sed -i "7s/const F={/const F={n30:{w:'worker.n30.js',v:'v3.n30.js'},/" $B/bench.mjs; sha256sum $B/v3.n30.js $B/worker.n30.js $B/worker.n30t.js | cut -c1-12
