#!/usr/bin/env bash
set -eu
media="$H/Listing/Media"
for x in {1..96}; do printf -v p "%03d" "$x";test -s "$W/motion/$p.png";done
ffmpeg -y -loglevel error -framerate 24 -start_number 1 -i "$W/motion/%03d.png" -an -pix_fmt yuv420p -movflags +faststart -preset slow -threads 4 -c:v libx264 -crf 16 -frames:v 96 "$media/19-Tread.mp4"
# Select a whole number of samples from the original four-second loop.
for px in 680 620 560 520 480
do
 ffmpeg -y -loglevel error -framerate 24 -start_number 1 -i "$W/motion/%03d.png" -filter_complex_threads 3 -filter_complex "fps=12,scale=$px:-2:flags=lanczos,split[a][b];[a]palettegen=stats_mode=full:max_colors=220[p];[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle" -gifflags +transdiff -loop 0 "$media/20-Tread-loop.gif"
 n=$(wc -c < "$media/20-Tread-loop.gif")
 if [ "$n" -lt 2850000 ];then break; fi
done
for m in "$media/19-Tread.mp4" "$media/20-Tread-loop.gif"
do
 ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration,r_frame_rate -of json "$m" > "$W/$(basename "$m").json"
 wc -c "$m"
done
