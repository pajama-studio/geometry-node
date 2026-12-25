set -e
mkdir -p "$W/logs" "$M" "$R/Tests"
export SURFACE="${SURFACE:-$PWD/../surface-audit/build}"
mkdir -p "$SURFACE"
function grove_blender() {
  nice -n 11 "$BL" -b --factory-startup --disable-autoexec -t 6 --python-exit-code 1 --python-expr 'import os,sys;sys.dont_write_bytecode=True;sys.path.insert(0,os.getcwd())' -P "$@"
}
DIR=portraits PX=540 SAMPLES=10 CLEAR=1 grove_blender studio.py -- all >"$W/logs/portraits-final" 2>&1
node proof.cjs "$W/portraits" "$W/full.jpg" 10 150
cp "$W/full.jpg" "$H/Integration/Contact-sheet.jpg"
grove_blender native.py >"$W/logs/native-final" 2>&1
grove_blender gallery.py -- test probe export >"$W/logs/gallery-final" 2>&1
grove_blender photos.py -- group garden studies compare library >"$W/logs/photos-final" 2>&1
grove_blender photos.py -- video >"$W/logs/film-final" 2>&1
ffmpeg -hide_banner -loglevel error -y -framerate 24 -i "$W/frames/Pool-%04d.png" -an -c:v libx264 -pix_fmt yuv420p -movflags +faststart -crf 17 -threads 4 "$M/12-By-the-pool.mp4"
echo 'Rendered all portraits, native library, pool, studies and motion'
