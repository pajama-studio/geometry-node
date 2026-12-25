set -e
export SURFACE="$PWD/../surface-audit/build"
grove_blender native.py >build/logs/native 2>&1
grove_blender gallery.py -- test probe export >build/logs/gallery 2>&1
tail -4 build/logs/gallery
