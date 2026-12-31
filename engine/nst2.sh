cd /home/claude/g/$1; shift; bash st.sh god 6 $@ 2>&1 | grep -E "ERR|rror" | head -5
