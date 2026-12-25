set -e
for tag in grove field; do
 python cross.py "$tag"
 build/contact build/meshes "build/cross-$tag" <"build/cross-$tag.txt"
done
