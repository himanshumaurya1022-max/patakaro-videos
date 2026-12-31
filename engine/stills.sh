cd /home/claude/g
for n in $@; do (cd $n; rm -f god_*.jpg; bash st.sh god 5 $(python3 -c "import json;print(*json.load(open('mid.json')))") 2>&1 | grep -v "montage\|proxy")& [ $(jobs -r | wc -l) -ge 2 ] && wait -n; done; wait
montage $(for n in $@;do echo $n/m.jpg;done) -tile 1x -geometry +0+4 a.jpg
