# Video

A render is slow and a frame is cheap, so agree on the frames first. Each gate below ends with
the user saying yes. Do not pass one on your own, unless they told you to run straight through.

## Gate 1: the brief
Ask only what is not already known, in one round: where it will play (this sets the size and
whether sound is on), how long, the one thing to remember, what real footage, captures or data
exist, and who makes the music. Common sizes: 1920x1080, 1080x1920, 1080x1080, 1080x1350.

Then write the shot list as a table: time, what is on screen, the words, what moves, sound, and
how it becomes the next shot. For each shot, check:
- The first two seconds show something happening. They do not ask the viewer to read.
- One idea a shot. Words stay up long enough to read aloud twice.
- The pace changes. A film at one speed feels slow at any speed.
- The transitions are part of the idea: one thing becomes the next. Slides, wipes and fades between
  cards look like a presentation.

## Gate 2: reference frames
Copy `templates/storyboard.html` to `design/storyboard.html`. Set the size, link your
`tokens.css`, and draw each shot at its key moment, full size, in the real type, colours, words
and imagery. Add an extra frame halfway through any transition that carries the idea.

    shots design/storyboard.html design/frames --frames

This writes one PNG a frame and `sheet.png`, the whole film on one page. Look at them yourself
first. Read them at phone size for a vertical film, and check that text clears the areas the app
covers (for 1080x1920 keep it between y 220 and y 1600). Then show the user the sheet and give
them the HTML path. **Ask which frames to change, and stop.** Redraw only those frames.

## Gate 3: motion proof
Build the film with the tool the project already has. For a new project use Remotion (React,
renders to MP4; free for individuals and small companies, larger ones need a licence: check
remotion.dev/license). Put colours and fonts in one file and every time in one `cues.json`,
so picture and sound read the same clock. The approved frames are the target: match them.

Render the hardest transition only, two to four seconds at half size:

    npx remotion render <id> proof.mp4 --frames=120-300 --scale=0.5

Then stills of the real composition at each shot's time, and compare them with the frames:

    npx remotion still <id> still-3.png --frame=240 --scale=0.5

Show the proof and any still that moved away from its frame. **Stop for a yes.**

## The render
- Cut on the beat: at 120 bpm a beat is 0.5 s and a bar is 2 s. If the user makes the music,
  give them the BPM and the hit times first, and deliver a silent cut.
- Keep full-screen flashes under three a second. Put captions on anything spoken.
- A vertical version is a new layout with the same timing, not a crop.
- Afterwards, make a contact sheet of the finished file and look at it before you deliver:
  `ffmpeg -i out.mp4 -vf "fps=1,scale=320:-1,tile=6x6" -frames:v 1 check.png`
- Report the length, size and file size from `ffprobe`, not from the plan.
