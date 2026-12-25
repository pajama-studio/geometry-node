"""Assembled plans plus an independent append collection for adjoining Quayside."""
from neighbourhood import *

EAST='JOIN | Market Day east of Quayside'
WEST_EDGE=(82,148,*range(150,161))

def east_collection(roots,name):
    omit=west_ids(PLANS[name]())
    assert len(omit)==13
    # A dormant append collection. Uses the same meshes, no second street below the first.
    bundle=bpy.data.collections.new(EAST)
    bundle.use_fake_user=True
    for r in roots:
        if r['md_id'] in omit:
            assert r['md_code'] in (ROAD,CROSS)
            continue
        o=r.copy()
        o.name='East | '+r.name
        o.location.x+=39.
        bundle.objects.link(o)
        for c in r.children:
            child=c.copy()
            child.parent=o
            child.name='East | '+c.name
            bundle.objects.link(child)
    return bundle


