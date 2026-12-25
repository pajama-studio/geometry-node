from studio import *
clean()
m=material('Print 001')
img=bpy.data.images['Print 001']
print(img.size[:],img.packed_file.size, img.filepath, img.pixels[:4])

q=img.packed_files[0]
print(q,q.filepath,q.is_property_readonly("filepath"),[x.identifier for x in q.bl_rna.properties])
