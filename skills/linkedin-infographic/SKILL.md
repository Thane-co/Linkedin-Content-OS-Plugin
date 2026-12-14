---
name: linkedin-infographic
description: "Turns a LinkedIn post or notes into a branded 4:5 infographic PNG (1080x1350) with the person's photo, name and follow line in the footer. Picks the best layout from a pool of wireframes, or builds a new wireframe from a sample infographic the person likes and saves it to their own pool. Writes the slot copy only from the post (shortened, never invented), shows it for a quick OK, then fills the wireframe, applies the person's colors and font, and exports the PNG. Offers an animated GIF that reveals one card at a time. First run asks a few brand questions and can pull the LinkedIn profile photo through Apify. Use when the person says 'make an infographic', 'turn this post into a visual', 'infographic in my brand', 'use this graphic as a template', 'make it a GIF', or pastes a post or a sample graphic."
---

# LinkedIn infographic

One post in, one branded 1080 x 1350 PNG out (plus an optional GIF). The layout comes from a
wireframe, the words from the post, the look from the person's brand file. Scripts do the
filling and exporting, so the HTML is never edited by hand.

## Fixed rules (never configurable)

- **Always 4:5 portrait, 1080 x 1350 px.** No other size or ratio. If content doesn't fit,
  cut copy or pick another wireframe. The canvas never changes.
- **Always the footer bar:** profile photo, name, follow line. Never removed, shrunk or
  hidden to make room. No photo yet means an initials circle, never no footer.
- **Truth:** every word, number and name on the graphic comes from the post, the notes or the
  person. Shorten, never add. No invented stats, logos, quotes or examples. A slot with no
  real content gets hidden, not filled.
- Copy follows `references/linkedin-writing-rules.md` (plain words, no em or en dashes).

## Before you start: check the brand profile

Find the `linkedin-brand/` folder (current folder, then `~/linkedin-brand/`, then files with
these names in the chat or Project knowledge).

- Required: none. This skill builds its own `infographic-brand.json` on first run.
- Used if present: `profile.md` (name, LinkedIn URL, to prefill onboarding), `voice.md` (for
  any wording you shorten or write, such as the title), `feedback.md`.
- Always read `feedback.md` if it exists. Its Likes, Rejects and Lessons beat your defaults.

## Where things live

| What | Where |
|---|---|
| Brand file | `linkedin-brand/infographic-brand.json` (example: `references/brand-profile.example.json`) |
| Photo | `linkedin-brand/avatar.jpg` (or `.png`) |
| Starter wireframes | `references/wireframes/<id>.html` + `<id>.png`, index in `references/wireframes/pool.md` |
| The person's wireframes | `linkedin-brand/infographic-wireframes/<id>.html` + `<id>.png` + `pool.md` |
| Skeleton for new wireframes | `references/template.html` |
| Scripts | `scripts/fetch-avatar.mjs` (photo), `scripts/render.py` (fill, brand, PNG, GIF) |
| Output | the working folder: `<name>.html`, `<name>.slots.json`, `<name>.png`, `<name>.gif` |

`scripts/` and `references/` are inside this skill's folder. Run scripts from the folder
that holds `linkedin-brand/`, using the full path to the script.

## The flow

### 1. Brand

**`infographic-brand.json` exists:** load it silently and confirm in one line: "Using your
saved brand (navy page, blue accent, soft corners). Say 'update my infographic brand' to
change it." Never re-interview a returning person.

**It doesn't exist:** onboard. One question per message, each skippable, plain words. If
`profile.md` has the name or LinkedIn URL, show it and ask to confirm instead of asking.

1. **Name** as it should read in the footer.
2. **Photo.** "Want me to pull your LinkedIn profile photo? It uses your Apify token and
   costs under a cent. Or drop a photo here." See "Getting the photo" below.
3. **Colors:** page background, main accent, text color. Hex, names, or "take them from
   this image" (pull 4 to 5 colors: background, accent, darkest text, card fill, a grey;
   show the hex codes and let them correct). Up to two extra accents are optional.
4. **Font:** any Google Font. Skip means Inter.
5. **Corners:** rounded, slightly soft, or square.
6. **Follow line:** "Follow for more on ___", 56 characters at most.

Only background, accent and text color matter; `render.py` derives the rest. Save the file
(schema below). If `linkedin-brand/` doesn't exist and the folder is writable, create it. In
a plain chat with nothing writable, show the JSON and ask them to save it as
`linkedin-brand/infographic-brand.json`. Then: "Saved your infographic brand. Building now."

**Updating:** on "update my infographic brand", "new colors", "new photo", ask only about
what changes and patch the file.

**Getting the photo** (never block on it; the graphic can ship with initials):
1. Needs Node (`node -v`) and an Apify token. Check the token without printing it:
   `test -n "$APIFY_TOKEN" -o -s ~/.config/icp-profile/apify_token && echo ok`
2. Run `node scripts/fetch-avatar.mjs "<LinkedIn URL>" --out linkedin-brand/avatar.jpg`.
   It prints only the saved path (it may end in `.png` if LinkedIn serves a PNG). Put that
   file name in the brand file's `avatar` field. Look at the photo once.
3. No token, no Node, or the script fails: "Drop your photo in this chat or in the
   linkedin-brand folder." Save it as `linkedin-brand/avatar.<ext>`. Skipped: initials.
   Never ask anyone to paste a token into the chat.

### 2. Wireframe

**The person gives a sample infographic** (image or HTML) to use as a template:
1. Read its layout: zones top to bottom, grid (columns, rows, sizes), every element type,
   spacing rhythm, type sizes as ratios, alignment, decorations. Say it in 3 to 5 lines.
2. Build a wireframe from `references/template.html`: same structure, refit to 1080 x 1350
   if the sample has another shape. Layout only: never the sample's words, logos, images or
   colors. Follow the contract:
   - Colors, radius and fonts only through `--bg --surface --ink --muted --accent
     --accent-2 --accent-3 --hairline --radius --font --label-font`, grey defaults in `:root`.
   - Each text spot is a leaf element with `data-slot="<name>" data-max="<chars>"` and a
     `[bracketed placeholder]`. Set `data-max` to what fits at the type floors below.
   - Each card or block gets `data-reveal="<n>"` in reading order.
   - The footer block is copied unchanged (from a starter wireframe, else the template).
   - The design rules below apply. Fix the sample's flaws (tiny type, crowding) as you go.
3. Save as `linkedin-brand/infographic-wireframes/<id>.html` (short kebab-case id, such as
   `three-column-compare`). Render the grey preview:
   `python3 scripts/render.py linkedin-brand/infographic-wireframes/<id>.html --out linkedin-brand/infographic-wireframes/<id>`
4. Add a row to `linkedin-brand/infographic-wireframes/pool.md` (create it with the same
   table header as `references/wireframes/pool.md`): id, layout name, best for, good post
   types, slots.
5. Show the grey PNG: "Here's the layout I took from your sample. OK, or change something?"
   One round, then move on.

**No sample:** read `references/wireframes/pool.md` and the person's own `pool.md`. Use the
pool's "How to pick" rules: content shape (steps, comparison, list, single number), item
count, post type. The person's own wireframes win a tie. Say it in one line, with the
runner-up: "Using `vertical-timeline` (your post is 5 steps in order). Runner-up:
`numbered-list-2col`, say if you'd rather." Then go on unless they object.

**Item count:** the post's items must match the wireframe's blocks. Fewer items: hide the
spare blocks (step 4). More items than fit: pick a larger wireframe, or suggest cutting or
splitting into two graphics. Never cram, never pad with invented items.

### 3. Copy

1. List the slots and limits: `python3 scripts/render.py <wireframe>.html --list-slots`.
2. Write each slot from the post or notes: title, subtitle, then each block. Keep the
   person's wording where it fits; shorten to fit `data-max`; never add a fact. Use their
   `voice.md` for anything you reword. Headline: the post's core idea in as few words as
   possible. Footer slots are filled from the brand file, skip them.
3. Show it as one short table and ask for a quick OK. One round only, then render.

   | Slot | Text | Chars |
   |---|---|---|
   | title | Five rules for lean teams | 25/40 |

### 4. Apply

Write `<name>.slots.json` (slot name to text; `null` hides a slot;
`"_hide_reveal": [5, 6]` hides whole blocks by their reveal number), then run:

```
python3 scripts/render.py <wireframe>.html --out <name> --brand linkedin-brand/infographic-brand.json --slots <name>.slots.json
```

It fills the slots, fills the footer (name, follow line, photo as an embedded image, or
initials), injects the brand colors, radius and Google Font as a `:root` override, and writes
`<name>.html` and `<name>.png`. It stops with a list if a slot is over its `data-max`:
shorten that copy and run again. It notes contrast that falls short: change lightness, never
hue, and tell the person what moved.

### 5. Export and check the PNG

`render.py` uses Python Playwright (screenshot of the 1080 x 1350 canvas), else Chrome
headless, and checks the size is exactly 1080 x 1350. Never install anything without asking.
If neither is available, tell the person: open `<name>.html` in Chrome, DevTools, device
toolbar at 1080 x 1350, right-click the canvas element, "Capture node screenshot". Or offer to
install Playwright (`pip install playwright`, then `playwright install chromium`) if they
say yes.

Then look at the PNG: no clipped or overlapping text, no text spilling out of a card, the
footer whole with photo, name and follow line, the font loaded (not a fallback serif),
blocks balanced. Fix by shortening copy and re-rendering. If the layout itself breaks, try
the runner-up wireframe. Never change the canvas size or drop the footer.

Show the PNG with its path and the one or two things most likely to need a tweak.

### 6. GIF (ask once)

Ask: "Want this as a GIF too?" If yes, run the same command with `--gif` (add `--loop` only
if they ask for a looping GIF). It writes `<name>.gif` at 1080 x 1350:

- Frame 1 shows the whole graphic, every block in readable grey at about 80% opacity. Never
  a blank frame.
- Blocks light up one at a time in `data-reveal` order (reading order) and stay lit.
- It plays once and stops on the finished design. The script checks the last frame matches
  the PNG.

If ffmpeg is missing, the script says so: tell the person and offer the PNG only. Don't
install ffmpeg unless they say yes. Look at the first and last frames before showing it.

### 7. Capture feedback

When the person reacts, append one dated line to `feedback.md` under Likes, Rejects or
Lessons (for example "Rejects: card titles in all caps"). With no writable folder, give them
the line to paste.

## Brand file and tokens

`linkedin-brand/infographic-brand.json` fields: `name`, `linkedin_url`, `avatar` (file name
inside `linkedin-brand/`, or null), `font`, `label_font` (optional), `font_weights`,
`colors` (`bg`, `accent`, `ink` needed; `surface`, `muted`, `accent_2`, `accent_3`,
`hairline` optional), `corner_style` (`rounded` | `soft` | `square`), `footer_cta`, `notes`.

| CSS variable | From | If missing |
|---|---|---|
| `--bg` | `colors.bg` | light grey |
| `--surface` | `colors.surface` | bg lifted toward white |
| `--ink` | `colors.ink` | near black, or near white on a dark page |
| `--muted` | `colors.muted` | ink blended toward bg |
| `--accent`, `--accent-2`, `--accent-3` | `colors.accent*` | accent hue shifted 30 degrees each way |
| `--hairline` | `colors.hairline` | bg blended a little toward ink |
| `--radius` | `corner_style` | rounded 16px, soft 8px, square 2px |
| `--font` | `font` | Inter |
| `--label-font` | `label_font` | the wireframe's own label font |
| `--on-accent` | derived | white or near black, whichever reads on the accent (footer text) |

On a dark page the ink must be near white. If their font has no heavy weight (800 or 900),
say so and suggest Inter for headlines.

## Design rules (for building wireframes and checking renders)

**Type floors at 1080 wide.** The graphic shows at about 360 to 400 px on a phone.

| Layer | Floor |
|---|---|
| Headline | 72px, 1 to 2 lines, line-height about 0.93, tight letter-spacing |
| Card or section title | 26px |
| Body | 17px |
| Label, caption | 15px |
| Footer text | 24px |

- **The headline wins every space fight.** As big as fits on two lines. Cut a kicker
  before shrinking it. The subtitle stays on one line.
- **8pt grid.** All spacing from 8, 16, 24, 32, 48, 64 px, as CSS variables.
- **Three levels of hierarchy at most:** one focal element, titles and labels, body. Use
  size, weight and color together.
- **Contrast.** Text on page and cards about 7:1; text on the accent at least 4.5:1.
- **CRAP.** Contrast (different things look very different), Repetition (same element,
  same gap, border and radius), Alignment (everything on a grid), Proximity (group with
  space, not boxes).
- **60/30/10.** Page 60%, cards and ink 30%, accent 10%. If everything is accent, nothing is.
- **Borders thin as you go in.** The outer canvas has no border, radius or shadow. Cards
  get a hairline or 2px border. Pills get none.
- **Robust CSS.** Grid and flex with `fr` units and `min-height:0`. Fixed heights with
  `overflow:hidden` clip silently, so set `data-max` from what really fits.
- **Less is more.** No decoration that doesn't carry meaning.

## What not to do

- Don't offer another size or ratio, or drop the footer, for any reason.
- Don't invent content, or carry over a sample's words, logos or colors.
- Don't hand-edit the filled HTML; change the slots file or the wireframe and re-render.
- Don't override the person's brand choices for taste.
- Don't re-interview a returning person, or run more than one copy round.
- Don't install Playwright, Chrome or ffmpeg without a yes.
- Don't print or ask for the Apify token in the chat.

## Checklist

- [ ] Brand loaded or onboarded; photo fetched, dropped in, or initials
- [ ] Wireframe picked (with reason and runner-up) or built from the sample and saved to the pool
- [ ] Every slot's text from the post, within `data-max`, approved in one round
- [ ] PNG exactly 1080 x 1350, looked at: no clipping, footer whole
- [ ] GIF offered once; if made, plays once and ends on the finished design
- [ ] Feedback line captured
