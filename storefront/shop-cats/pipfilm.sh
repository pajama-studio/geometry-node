#!/bin/sh
set -eu
cd "$C"
mkdir -p "$OUT/Listing/Preview"
d="$W/frames/Double-Take"
test "$(find "$d" -name '*.png'|wc -l)" -eq 133
ffmpeg -loglevel error -nostdin -y -threads 3 -framerate 24 -i "$d/%03d.png" -c:v libx264 -threads 4 -preset medium -crf 16 -pix_fmt yuv420p -movflags +faststart "$OUT/Listing/Preview/Pip-Double-Take.mp4"
for v in 600-16-208 550-15-192 520-14-176 500-12-160 460-12-144 430-12-144 400-12-144 380-11-136;do
  width=${v%%-*};t=${v#*-};fps=${t%%-*};colors=${v##*-}
  file="$W/plates/clip-$v.gif"
  ffmpeg -loglevel error -nostdin -y -threads 3 -framerate 24 -i "$d/%03d.png" -filter_threads 3 -vf "fps=$fps,scale=$width:-2:flags=lanczos,split[s0][s1];[s0]palettegen=max_colors=$colors:stats_mode=full[p];[s1][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle" -loop 0 "$file"
  n=$(wc -c < "$file")
  echo "$v $n"
  if test "$n" -le 2880000;then cp "$file" "$M/18-Pip-Double-Take.gif";break;fi
done
test -s "$M/18-Pip-Double-Take.gif"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,nb_frames,duration -of default=nw=1 "$M/18-Pip-Double-Take.gif"
