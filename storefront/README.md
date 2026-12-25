# Quayside · Model Boat Works

Independent Blender source and offline release tools. This directory has no application imports or service dependencies. The English buyer guide comes from START.html. The release script checks the guide, text files, seller copy, model metadata, local links and illustrations before replacing the ZIP.

## Rebuild notes

- Use an isolated Blender profile and factory startup. The development harness uses Blender 5.0.1 on Apple silicon, with Blender 3.6.4 as a second plugin test. No pip packages are needed in the add-on.
- Set BLENDER_USER_SCRIPTS and BLENDER_USER_CONFIG to dedicated subdirectories in build before invoking dev/qa.py. It tests the actual add-on installer. Use a different pair for each Blender version.
- With build present, run dev/studio.py via background Blender with SAVE=1 and arguments after -- such as 01,2400,1350,40. The four fields are camera, width, height and samples. Use PRESET=TIDAL or FEN for the alternate 01 views. BARE=1 removes the figures. ITCH=1 with 01,1260,1000,40 selects the dedicated framing.
- Run dev/parts.py, then dev/verify.py with GLBVIEW=1. Next run dev/street.py, dev/street_check.py and dev/street_render.py. Use VIEWS=Street-A BACK=1 for the reverse image.
- After rendering the gallery, run dev/layout.cjs with Node and sharp. Run dev/package.py with a Python environment containing Pillow and a destination folder argument. The packager reads the GPL text from the installed Blender 5 application. Run dev/extend_check.py in Blender with the destination following -- to check the extension recipe. The build directory is transient and excluded from version control.
