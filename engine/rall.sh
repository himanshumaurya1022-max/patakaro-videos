cd /home/claude/g
for n in "$@"; do [ -f $n/DONE ] && continue; (cd $n; rm -f god_p*.mp4 god_*.jpg; cp ../eng2.js ../snd.py .; NODE_PATH=$(npm root -g) node ts.js god >/dev/null 2>&1; python3 snd.py god >/dev/null; bash run.sh god >/dev/null 2>&1; bash join.sh god $n.mp4 > out.txt 2>&1 && touch DONE); done
