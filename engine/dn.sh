# dn.sh out n : join newest n saved results
ls -t /tmp/claude-tool-results/*/*.txt | head -$2 | tac | while read f; do jq -j '.data.stdout|gsub("\n";"")' $f; done | base64 -d > $1; ls -la $1
