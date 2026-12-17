Publish one post on my Substack. I am already signed in to substack.com in this browser; if you are not signed in, stop and tell me, do not try to log in.

Publication: "Purpleleaf Production". Start a new post here: https://purpleleafstudio.substack.com/publish/post?type=newsletter

1. Open the link above.
2. Title = the line starting with "# ". Subtitle = the italic line under it (without the asterisks).
3. Body = everything after the subtitle, copied word for word. Do not rewrite, shorten, add emojis or add dashes. Turn "## " lines into Heading 2, **text** into bold, *text* into italic, "- " lines into a bullet list, and [text](url) into a link.
4. Audience: Everyone. Send as email to subscribers: yes. Leave every other setting as it is.
5. Before publishing, show me a screenshot of the finished post preview and wait for my "go". Then publish.
6. When it is published, give me the URL.

Do not change the About page, settings or any existing post.

===== POST =====

# A drawing cannot bend its knee

*One day, ten tries, and four legs that still would not walk*

Ok so I spent a whole day on legs. Four of them, belonging to one character, in one shot, and by the end of it I had learned something about drawings that I probably should have known already.

Some background. Bumble is our picture book character. He has a book, he has a short film, and he has a shot I have been chasing for weeks: he pushes a little cart along a path past a gnome village while the camera moves with him. Everything in that shot is built from the approved book drawing. That is the whole point of the method. We are not generating a cartoon from a text prompt and hoping it stays on model. We take the drawing that was approved, we cut it into parts, and we move the parts.

The day before, we had rebuilt the whole set in Blender. Paper, forest, gnome village, villagers, path. Closest to the book look we have got, with a real camera move and a stable character, and the review note was blunt about what was missing: no walk. He slid. So, give him a walk.

## Round two looked fine and wasn't

First attempt, I bent the approved leg lines into walk poses and animated on ones, which means a new drawing every single frame instead of every second or third. 131 poses. It played back smoothly and I was fairly pleased with it.

The note I got back was two words long. Legs need real drawings.

Which is correct, and it is the thing I had quietly skipped. Bending a line is not drawing a leg. A drawn leg has weight in it, hatching that follows the form, a shape that only makes sense from the angle it was drawn at. Bend it with a computer and you get a bent line.

## So we drew them

Twelve new leg cels. Four legs, three positions each: lift, pass, reach. Each one redrawn inside the approved picture with a masked edit, so the body stayed pixel for pixel the same and only the leg zone changed. Same set, same camera, same timeline as before, so I could put the two next to each other and judge only the legs.

Then the day turned into a loop.

Joints still look weird. So I pinned the hips, closed the belly, drew brace legs, six drawings per step instead of three. Then the walk read as a pair of legs with a body sitting on top, so the whole body had to move with it: hips and chest bob, a rock, a head nod, the tail and mane dragging a frame behind, breathing. Then the feet ghosted, so the cels went solid and the stray strokes came out. Then the lifted legs lost their shading, because a redrawn leg does not inherit the hatching of the leg it replaced. Then the legs disappeared behind the cart during the push. Then the knee got cut in the push, which is where I actually stopped.

Each of those was a real fix. The picture got better every time. And I was still, eight goes in, patching a problem that does not have a patch in it.

## The thing I had wrong

Here it is. A drawing is one view of a solid thing, and only that view. You can slide it, scale it, cover it, swap it for another drawing. You cannot bend it, and a knee bending is exactly what a walk is. Every round of the loop was me trying to make a flat shape pretend to be a joint, and every fix made the pretending slightly less obvious without ever making it stop being pretending.

So I went the other way. Build the thing in 3D, give it a proper rig, let it walk with planted feet so the joints are joints, and then have a video model redraw that 3D walk back into the drawing's look, frame by frame. The legs came out whole in every single frame, first try. Problem solved. New problem immediately: it was off model. My 3D version was a reasonable creature, just not the creature in the book.

Match the 3D to the book, came the note. Fair.

So the model got rebuilt against the book drawing, rigged, checked, redrawn with the book picture as the reference, and composited back into the Blender set. Legs whole. Body wrong. It read like a toy of Bumble rather than Bumble. Proportions off, eyes open when they should be shut, tail sticking out instead of hanging.

Fix the body. Right. Ears, hanging tail, eyes closed through the push, scaled the body without scaling the legs, fixed a hind leg that was folding the wrong way. Now the legs are clean and the size matches and it is sitting in the right set with the right camera.

And it is still lighter and smoother than the book is. Which is the next note, and I already know it is coming.

## What I am taking from the day

Nothing here was a bug. Every symptom was the method telling me what it could not do, and I kept hearing it as a defect to repair. Ghosting feet, vanishing hatching, a cut knee. Those were not faults in the work. They were the shape of flat drawings being asked to do a solid thing.

The useful question was never how do I fix the knee. It was what is a drawing actually for. Drawings are for the look. Solids are for the motion. Working out which one owns which part took me a day and about ten goes, and the fix was not better patching.

Next step is the boring one. I watch the thing at speed, with sound, and decide whether it is actually good or whether I have just fallen in love with the method again.
