# Video 1 v3 (23-12): zet de grimmige bewegende generaal van video 2 (v2-traded-privacy/out/grim_clip.mp4)
# in shot A (f0-129, band y218-410, onderrand vervaagt) en shot B (f269-311, band y244-395) van video 1 v2.
# Werkwijze: frames van Ollie_video1_generaal_v2.mp4 naar our/, clip naar clip/, origineel naar ref/ (ffmpeg, ref begint bij 0001),
# daarna dit script, dan ffmpeg -framerate 30 -i fr/%04d.png + audio van v2 (-c:a copy).
# Knipperen op f52 en f286 (zelfde mapping als video 2). Helderheid (L) gelijkgetrokken met het origineel; kleur van de clip behouden.
# Zie agent-video-1-logboek, run 3. Crops: CA=(6,20,1112,593), CB=(92,180,850,356).
