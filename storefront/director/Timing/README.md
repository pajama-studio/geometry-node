# Who leads?

A 12-second timing comparison for the private Studio review. The first two four-second takes share the same two people, hand placement, room, camera and spoon performance. The last four seconds put them next to each other. Watch the dancer's right heel and listen for the quieter landing. Each mark denotes a chosen pose in a continuous loop.

## Try either version

Open Town-at-Work-Studio/Duets/START.html. Paste a timing code under the camera and choose Apply. Play both choices at full speed before studying the cue markers. In Blender use Duet director with the matching catalogue, apply the same code and stage the pair at frame 1 with markers enabled.

| First cue | Code | Spoon | Heel |
| --- | --- | --- | --- |
| Luc | 013/045/+32/24/0 | 56 | 67 |
| Ana | 013/045/0/24/0 | 56 | 35 |

The first is the saved pairing. The second is an edit made using the controls already in Studio. The mix follows the moved shoe and repositioned accent. The final view pans the first mix left and the second right. The short and technical proof are separate from the existing buyer ZIP.

## Rebuild

Use the verified Studio source and the work directory described in its private README. The original 96 full-size frames of the first duet and the extracted archive must be available. Place this source folder beside the other scripts within director as Timing. Run from director.

    node Timing/export.cjs
    "$B" -b --factory-startup -t 2 --python-exit-code 1 -P Timing/timing.py --
    node Timing/lettering.cjs
    "$QPY" Timing/mix.py
    node Timing/film.cjs
    "$QPY" Timing/verify.py

The comparison uses original Blender geometry. The alternative take moves the 46 animated curves of the second performer and their Bezier handles by 32 frames and retains the cycle modifiers. The Blender plug-in independently builds each pair from the codes. The readback compares both downloaded GLBs against those armatures and compares the actual render setup with the second native staging. The output includes a full-frame time check, decoded images against their original exposures, stereo and chapter checks and SHA-256 sums. Editing changes either side of the comparison and requires a new scratch directory.

