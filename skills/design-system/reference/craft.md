# Craft

Read before you compose. These are defaults that hold up; break one on purpose, with a reason.

## Contents
Composition · Colour · Type · Imagery · Words · Surfaces · Motion · Access · Looks to avoid · The look-again list

## Composition
- Decide the one thing the screen must say. Give it most of the space.
- One large element, taken from the subject, holds the first screen. Big enough to crop, and it
  reaches an edge. A small decoration faded into a corner holds nothing.
- Give each section a composition that fits its content. The same block repeated down the page
  is the clearest sign nobody designed it.
- A list of things is usually a ruled list or a table, not a grid of cards. Use a card when the
  thing is an object you can pick up, move or buy.
- Draw a result as its own units (21 tasks, 21 marks), with the finding as the heading.
- Show the content. Carousels, tabs and looping fake terminals hide it.
- Set one page gutter and one spacing scale, and align to them. Uneven gaps read as mistakes.

## Colour
- Take the ground from the subject. The ground is the largest decision in the palette, and
  white, cream and near-black are only three of the options.
- One accent doing one job (what you can act on) is stronger than four. Give a second colour its
  own job or leave it out. Failure and success colours are for failure and success only.
- Use colour in whole fields as well as in small marks. Neighbouring fields should differ.
- Text uses `--ink`, `--mute`, `--accent-text`. Raw `--accent` is for fills, with `--on-accent` on it.
- Tint images to the palette (a two-ink map in ffmpeg: shadows to ink, lights to ground) when
  they come from different places.

## Type
- Choose a face for a reason you can say in a sentence about the subject: how its signs, forms,
  labels or books are set. Then check it has the weights, figures and languages you need.
- Two families at most, or one with a wide range. Two or three weights. Real contrast in size:
  a headline three to eight times the body, not one and a half.
- Starting places, by character. Look further than these.
  - Working, plain: Hanken Grotesk, Instrument Sans, Schibsted Grotesk, Public Sans
  - Wide, narrow or loud: Archivo (width axis), Big Shoulders, Barlow Condensed, Anybody
  - Bookish: Literata, Newsreader, Alegreya, Source Serif 4
  - Sturdy, printed: Zilla Slab, Bitter, Rokkitt, Young Serif
  - Technical: IBM Plex, Martian Mono, Sometype Mono, Spline Sans Mono
- Large type gets tighter tracking and a line height near 1. Body is 16px or more, 1.45-1.65,
  45-75 characters a line. Columns of numbers use `font-variant-numeric: tabular-nums`.
- Sentence case. An all-caps, letter-spaced label over every heading is a habit, not a design.

## Imagery
- Best first: the user's real photos, product or data; a drawing made for this page (SVG, canvas,
  shader); public-domain material from the subject's history, with its source noted.
- Never ship a grey box, a stock handshake, or emoji used as icons. No good image? Make the type
  or the data the image.

## Words
- One short headline and at most one support line for each section. Cut whatever restates it.
- Every claim is true and every number carries its caveat. Never invent logos, quotes or metrics.
- Buttons say what happens: "Book a repair", not "Get started".

## Surfaces
- Pick one way to separate things (space, a rule, a tone, a shadow) and use it everywhere.
- Shadows are for things that float. Corner radius is one decision for the whole system, zero included.
- Texture and gradients need a source in the subject.

## Motion
- Motion explains: where a thing came from, what changed, what to look at. Under 200 ms for
  feedback, 200-500 ms for a move, ease out. One memorable moment beats a fade on every block.
- Content must be visible without the animation. Respect `prefers-reduced-motion`.

## Access
- `palette check` passes. A visible focus ring on everything you can reach by keyboard. Real
  buttons, links, labels and headings. Touch targets 44px. Nothing is said by colour alone.

## Looks to avoid
Each was somebody's good idea and is now a default. Landing on one by accident reads as a template:
- cream paper, a serif headline and a terracotta accent
- a purple-to-blue gradient, glass panels, glowing blobs
- near-black with one acid accent and monospace labels
- white, indigo buttons and three equal cards with an icon on each
- newspaper hairlines and numbered eyebrows ("01 / About") on something that is not a newspaper
- warm paper, one deep blue, Inter with Space Mono, old engravings of sea life: that is
  Akropora, where kstack was made. Take the method and leave the look.

## The look-again list
Ask these of the screenshots, not of the code:
1. Cover the logo. Could this belong to a competitor? What on the screen is only theirs?
2. What do you see first, second, third? Is that the right order?
3. Which element is the weakest? Would the page be better without it?
4. Does any section repeat the one above it?
5. Is anything cut off, overlapping, misaligned or unevenly spaced, at each width?
6. Does the small screen have its own layout, or is it the wide one squeezed?
7. Is there a sentence nobody would miss?
