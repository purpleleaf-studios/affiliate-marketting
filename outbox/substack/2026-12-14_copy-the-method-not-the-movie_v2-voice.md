# Copy the method, not the movie

*Nine short films, each one borrowing somebody else's way of working*

I have started nine new projects at once, which is precisely the thing I keep warning myself against. I am aware of the irony. But this set of nine is different from my usual habit of opening too many doors at the same time, and I think the difference is worth explaining.

## Borrowing a system rather than a story

A number of productions have published how they actually made their work. Not a trailer or a press release, but the real pipeline. One AI short comes with roughly twenty eight minutes of making of footage. A well known open source animation studio runs its entire production system in public: the task tracker, the render farm, the version control, all of it. There are shorts built in Unreal and shorts built in Unity, a feature made entirely in open tools, and a project that uses photographed environments instead of modelled ones.

The plan is to make one short film per method, copying the system completely and the content not at all. Their stages, their order, their tools or our closest equivalent, and their way of checking the work. Our story, our characters and our look. Each run ends with a finished film and a notes file recording what that method actually cost us, in working hours and in GPU hours per finished minute. At the end I compare all nine and keep the one that earns its place.

## Why reading about pipelines was not enough

I have read a great deal about production pipelines and learned surprisingly little from it. Every write up describes the shape of the process: previs, then layout, then animation, then lighting, then compositing. What it rarely tells you is where it hurts. Which step quietly consumes a third of the schedule, which handoff breaks every single time, which review happens too late to change anything. My suspicion is that you only discover those things by standing inside the method for a few weeks with your own film in it.

For months I have been working the other way round. I make something, hit a wall, invent a fix, and then hit the next wall. It does work, but slowly, and every lesson costs me an entire project. Copying a proven system should be considerably cheaper, because somebody else has already paid for those lessons.

There is also a less noble reason. I have a bad habit of building for six months and releasing nothing. Nine small films are still nine films, so these runs are deliberately short: two minutes, five minutes, one of them up to fifteen. They are practice and output at the same time, and if a particular method turns out to be miserable, I still have a film at the end of it.

## The first run

The first method is the one closest to how I already work, so it serves as the baseline. The story is called Night Shift. It is somebody's first night on the job, a baby dragon hatches, and the whole film is about getting it hidden before morning. It has ninety nine shots and runs to about four minutes and ten seconds.

The first thing to change was the setting. I originally placed it in a museum, looked at it for a minute and realised I had essentially written Night at the Museum. So it moved to a parcel depot, with conveyor belts, cages, poor lighting and people who are not supposed to be in that aisle. It is a better setting anyway.

The second change is a deliberate departure from the reference. Their storyboards were drawn by hand, whereas ours are being generated on one of the smaller graphics cards in my AI server. That breaks the rule of copying the system completely, so it goes into the notes as a deviation, together with what it cost us and what we lost by doing it. The entire value of these runs depends on not pretending. If I quietly swap out the difficult parts, the comparison at the end becomes worthless.

Alongside Night Shift, I am setting up the open studio pipeline. That is mostly installing and configuring software on my own machines rather than rendering, so the two do not compete for the same card. It is also the limit I have set for myself: never more than two projects in a heavy phase at once. The other seven wait their turn.

## Two rules from the same week

Setting all of this up produced two rules that now apply to everything we make.

The first is that every 3D element we build, whether a character, a creature, a prop or a set, is built once as a library asset and then linked into shots. It is not rebuilt, and it is not baked into a single shot's script. The next production links it and adjusts it. I lost a considerable amount of time this year rebuilding things I already owned, simply because they were welded into the shot in which they were first made.

The second is that the quality bar is now led by 3D. Geometry, camera, lighting and effects are built properly first, and the generation happens on top of that with real control passes. Generation from prompts alone is for exploration and look tests, not for finished shots. And everything is judged at full speed and full resolution, without hiding faults behind darkness, blur, fast cuts or shallow focus. I should admit that this is exactly how I used to hide them.

That standard has a price. The Christmas film I wanted out in time for Christmas is now in doubt, because its direction changed to meet the new bar and the date no longer looks realistic. I would rather say that openly here than release something I would be embarrassed by a month later.

What interests me most about the whole exercise is the question underneath it. I have spent this year guessing which way of making these films is the right one for me, and every guess was shaped by whichever wall I had most recently hit. Nine methods, each tested with a real film and an honest record of its cost, should replace that guesswork with something closer to evidence. Whether the method I end up keeping is one of the nine, or something assembled from the parts of several, is a question I genuinely cannot answer yet.
