export RS=.85 NODE_PATH=$(npm root -g);n=$1;for k in 0 1;do node r3.js $n go $k 2 > $n$k.log 2>&1 & done;wait
