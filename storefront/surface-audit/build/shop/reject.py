"""Deliberate defects in disposable in-memory copies, never in the deliverable."""
from shells import *
from roundtrip import read,roots,parts,geo,clearance
def run():
 read(W/'verify/Boardwalk/Blender/Boardwalk-100.blend')
 items=parts(roots()['001'])
 p=BOOK[0];r={}
 target=items['Front wheel R']
 def inspect():
  ctx.view_layer.update()
  return validate(p,items.items())
 def sound(q):
  return q['groups']==1 and not any(q[k] for k in ('unconnected','wrong_volume','collisions','self_crossings','nonmanifold','flat'))
 base=target.matrix_local.copy()
 assert sound(inspect())
 target.location.z+=.15
 q=inspect()
 assert q['groups']>1 and not sound(q)
 r['wheel_raised_150_mm']={'disconnected_groups':q['groups'],'loose_shells':len(q['unconnected'])}
 target.matrix_local=base
 target.location.z+=.043
 target.location.x*=.6
 q=inspect()
 assert q['collisions'] and not sound(q)
 r['wheel_into_deck']={'intersecting_pairs':q['collisions']}
 target.matrix_local=base
 original=target.data
 target.data=original.copy()
 target.data.flip_normals()
 q=inspect()
 assert len(q['wrong_volume']) and not sound(q)
 r['inverted_normals']={'inverted_shells':len(q['wrong_volume'])}
 target.data=original.copy()
 bm=bmesh.new();bm.from_mesh(target.data);bm.faces.ensure_lookup_table()
 bm.faces.remove(bm.faces[0]);bm.to_mesh(target.data);bm.free();target.data.update()
 q=inspect()
 assert q['nonmanifold'] and not sound(q)
 r['missing_face']={'boundary_edges':q['nonmanifold']}
 target.data=original
 assert sound(inspect())
 (R/'Checks/Negative-controls.json').write_text(json.dumps(dict(stock_pass=True,rejected=r,restored_pass=True),indent=2))
 print(r)
if __name__=='__main__':run()
