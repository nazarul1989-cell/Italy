#!/bin/bash
# usage: grade.sh SRC IN DUR OUT [extra_vf]
SRC=$1; IN=$2; DUR=$3; OUT=$4; EXTRA=${5:-}
# per-clip exposure normalisation (lighting)
read Y L H <<<$(ffmpeg -nostdin -v error -ss $IN -t $DUR -i "$SRC" -vf "fps=2,scale=270:-2,signalstats,metadata=print:file=-" -f null - 2>/dev/null | awk -F= '/YAVG/{a+=$2;n++} /YLOW=/{l+=$2} /YHIGH/{h+=$2} END{printf "%.0f %.0f %.0f", a/n,l/n,h/n}')
B=$(awk -v y=$Y 'BEGIN{b=(118-y)/255*0.7; if(b>0.08)b=0.08; if(b<-0.03)b=-0.03; printf "%.3f", b}')
C=$(awk -v l=$L -v h=$H 'BEGIN{r=h-l; c=1.0+(120-r)/400; if(c<1.0)c=1.0; if(c>1.18)c=1.18; printf "%.3f", c}')
LOOK="eq=brightness=$B:contrast=$C:saturation=1.10,\
curves=master='0/0.03 0.18/0.15 0.5/0.52 0.82/0.85 1/0.96',\
colorbalance=rs=-0.02:gs=-0.03:bs=0.03:rm=0.035:gm=-0.025:bm=-0.01:rh=0.05:gh=0.0:bh=-0.03,selectivecolor=greens='0.15 -0.10 0.05 0':cyans='-0.10 0.10 -0.15 0':blues='0 0 0.05 0':reds='0 0.02 0.03 0':yellows='-0.03 0 -0.08 0',\
unsharp=5:5:0.35,vignette=angle=PI/5.5,noise=alls=3:allf=t"
ffmpeg -nostdin -v error -y -ss $IN -t $DUR -i "$SRC" -an \
 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30${EXTRA:+,$EXTRA},$LOOK,format=yuv420p" \
 -c:v libx264 -preset veryfast -crf 19 -g 15 -movflags +faststart "$OUT"
echo "$OUT Y=$Y L=$L H=$H B=$B C=$C"
