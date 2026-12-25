"""Shared native file presentation."""
from studio import *
GUIDE="""Town at Work    /    Pajama Miniatures
100 occupations · pose controls for Blender

Each role has its own collection. Select its armature first. The character root
is at ground level. To switch from the studio view, press Numpad 0. If the rig
is not visible, enable Overlays and Bones in the 3D Viewport. Choose In Front
in Armature Data > Viewport Display and enter Pose Mode with Ctrl+Tab.

FK  ·  The unkeyed characters start in forward kinematics. Select a bone and
press R. Each finger has three joints. Twist a hand on its own Y axis for a
distributed turn. Curl.L and Curl.R move whole sets of fingers on local X.

IK  ·  Start in the supplied work pose. In Object Properties > Custom
Properties, set Arm IK.L or Arm IK.R to 1. Move Hand.IK.L or Hand.IK.R with G.
The matching Elbow.pole sets the bend. For a two-handed load, enable both
arms and move Carry to reposition both wrists as a pair. For the legs set
Leg IK.L and Leg IK.R to 1. Move Hips down a little to bend both knees with
the feet planted. Foot.IK goals and Knee.pole controls are independent.

MOTION  ·  Open a file in Motions and press Space. Each performer has a
four-second moment. The GLB character files include the baked motion and
skin. For a pose without keys, start with Teams or First-Shift.

LIMITS  ·  The optional Town panel matches the current pose for IK and FK
on an unkeyed character. A raw slider does not match poses. Stay in reach.
Check palms and fabric after large moves. Equipment follows the carrying
wrist. No facial controls. The extra pose controls are Blender-only.

RESET  ·  On a rig without animation, select all visible bones with A and use Alt+G,
Alt+R and Alt+S. Set all four IK values back to 0. For a complete reset of a
modified rig, append the original collection from the team file again.
"""
def presentation(people):
    setup_view()
    ctx.scene.render.filepath='//Render/Town-at-Work.png'
    for o in ctx.scene.objects:
        if o.type in ('LIGHT','CAMERA') or o.name=='Paper floor':o.hide_set(True)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                v=area.spaces.active
                v.overlay.show_bones=False
                v.overlay.show_outline_selected=False
                if hasattr(v.overlay,'show_cursor'):v.overlay.show_cursor=False
    bpy.ops.object.select_all(action='DESELECT')
    ctx.view_layer.objects.active=people[0];people[0].select_set(True)
    note=bpy.data.texts.new('START HERE')
    note.write(GUIDE)
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type=='TEXT_EDITOR':area.spaces.active.text=note
    for root in people:
        root.data.name=root['tw_code']+' • Work rig'
    ctx.view_layer.update()

