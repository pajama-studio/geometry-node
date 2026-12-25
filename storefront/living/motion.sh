#!/bin/sh
set -eu
# Complete loops use 48 rendered frames across six seconds.
test "$(find "$1" -name 'frame*.png' |wc -l | tr -d ' ')" -eq 48
ffmpeg -hide_banner -loglevel error -y -threads 1 -filter_complex_threads 1 -framerate 8 -pattern_type glob -i "$1/frame*.png" -filter_complex "fps=8,scale=${3:-512}:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors=160:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle" -loop 0 -final_delay 12 -threads 1 "$2"
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,duration,nb_frames:format=size -of default=noprint_wrappers=1 "$2"
