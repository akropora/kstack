---
name: design-system
description: Creates a distinct visual identity for a project and builds with it - palette, type, layout, motion - from the user's references and answers. Use for "make a design system", "design my site or landing page", "make this look professional" or "less AI-generated", "pick colours or fonts", "match this reference", and for any video, reel or motion graphic, where it makes a storyboard of reference frames for approval before rendering. NOT for charts inside an existing look, copy edits, or what a post should say (use reel).
---

# design-system

A design system is a set of decisions about one subject, written down so the next session
makes the same ones. This skill supplies the method and the tools. The look comes from the
user's subject and references, so two projects that use it should not look related.

Scripts are in `${CLAUDE_SKILL_DIR}/scripts`: `palette` (colours) and `shots` (pictures of
your work, needs Chrome). Each prints its usage with no arguments or `--help`.

## 0. Is there already a system?

- `design/DESIGN.md` exists: follow it and go to step 5. Change it only if the user asks.
- The project has a look but no document: read its CSS and main page, write down what is
  there in `design/DESIGN.md`, and ask before you change any of it.
- Neither: start at step 1.

## 1. Ask, once

Read the repo first, so you never ask what it already answers. Then ask one round of up to
four questions (AskUserQuestion), choosing the ones whose answers would change the design:

- **Subject:** who looks at this, and what is the one thing they should do or remember?
- **References:** any sites, images, films, objects or places they like? What do they like in each?
- **Fixed points:** a logo, colours, fonts or a platform that must stay?
- **Distance:** familiar for the field, or unlike anything in it? Anything they hate?

For a video, also ask Gate 1 of `reference/video.md` in the same round: where it plays, how
long, what footage exists, who makes the music.

Offer concrete options drawn from their subject, never "modern / minimal / bold". **Then wait for
the answers.** With no question tool, put the questions in your reply and end the turn there.
Work from stated assumptions only when the user has told you to go ahead without them.

## 2. Read the references

- A site: `shots <url> refs/<name> 1440x900`, then look at the picture.
- An image, or that screenshot: look at it, then `palette from <file>` for its real colours.
- A film: `ffmpeg -i ref.mp4 -vf "select='gt(scene,.3)',scale=480:-1,tile=4x4" -frames:v 1 ref.png`

For each one, write down the *principle* you take (its pacing, its one huge element, how it
rules a table) and what you leave. Use at least two sources for a look, and never lift a
layout, mark, illustration or typeface-and-colour pairing whole. With no references, collect
from the subject's own world: its tools, signage, packaging, materials, printed matter.

## 3. Show three directions

Read `reference/craft.md` first. Build three first screens as real HTML files,
`design/directions/a.html`, `b.html` and `c.html`, using the user's own words and content.
For a video, each file is one key frame at the film's size.
They must differ in at least three of: ground colour, type character, composition, imagery,
density. One should be the direction you would pick; one should be a risk.

Colours: `palette make --ground … --accent … > tokens.css`. `palette list` has starting
schemes to shift towards the subject. Shoot all three, fix what looks wrong, then show the
user the pictures with one line each on the idea, and say which you recommend. **Stop here for
their choice.** Mixing two is a normal answer.

## 4. Write the system down

Copy `templates/DESIGN.md` to `design/DESIGN.md` and fill it in; put the tokens in
`design/tokens.css`. Record decisions with reasons, not a component catalogue. Then
`palette check design/tokens.css`: it must pass, and a "looks like" warning means move the
ground or accent, unless that look is the user's own brand. Point the project's `CLAUDE.md`
at the file in one line, so later sessions find it. Delete the directions not chosen.

## 5. Build

- **Page or app:** one screen at a time, the most important first. Get a yes on it before
  you carry it to the rest.
- **Video, reel, motion graphic:** read `reference/video.md`. **Never start a full render
  before the user has approved the reference frames.**

Aim for finished work, not a wireframe with colours: real content, real imagery or drawing,
considered hover, focus, empty and small-screen states.

## 6. Look, then fix

`shots <page> design/shots` and open the pictures. Judge them as a stranger would, against
the list at the end of `reference/craft.md`. Name the weakest thing on the screen, fix it,
shoot again. Two rounds at least; stop when the next fix would be taste, not a fault.

## Verify

Show the final pictures, and report the output of `palette check` and what you changed after
looking. Commit `design/` and the page by path.
