set -e; cd /home/claude/rosso-media/n20
python3 build_n20.py worker ../wk/wk281.js /home/claude/rosso-local/bench/worker.n20.js
python3 build_n20.py client ../wk/wk280.js /home/claude/rosso-local/bench/v3.n20.js
node --check /home/claude/rosso-local/bench/v3.n20.js; cp /home/claude/rosso-local/bench/worker.n20.js /tmp/w20.mjs; node --check /tmp/w20.mjs; echo costruito
