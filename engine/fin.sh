# fin.sh v clipname outfile
n=story_$1;O=/home/claude/$3;cd /home/claude/v/h
python3 snd.py $n; if [ -n "$2" ];then rm -f clips/$2_*;ffmpeg -y -v error -i ../r3/$2.mp4 -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.4${4:+,$4}" -q:v 2 clips/$2_%04d.jpg;fi
export FPS=24;rm -f ${n}_p*.mp4;bash run3.sh $n;grep -hE "ERR|Error" ${n}?.log
bash join.sh $n x_$1.mp4 && ffmpeg -y -v error -i x_$1.mp4 -c:v libx264 -preset medium -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a copy -movflags +faststart $O; ls -l $O;ffmpeg -y -v error -i $O -vf "fps=1/2.05,scale=200:-1,tile=12x2" -frames:v 1 m_$1.jpg;ffmpeg -hide_banner -i $O -af loudnorm=print_format=summary -f null - 2>&1 | grep -E "Input Int|Duration"
