---
name: linkedin-mofu-oneliner
description: "Draft or sharpen a One-liner post: a light middle-of-funnel Relate format (goal: make the reader relate to the person), a text-only LinkedIn post that is a single deadpan line, usually an announcement parody ('thrilled to announce [a true, petty win]') or a dry quip about the person's field or LinkedIn itself. No body, no CTA, no hashtags. The joke has to come from the person's own world, and any 'win' in it must be true. Offered only when the idea really is one line. Use when the person says 'write a one-liner', 'announcement parody', 'thrilled to announce post', 'a short funny post', 'deadpan LinkedIn post', or 'one line post'. Not for posts that carry an image or meme (that's linkedin-tofu-meme), ideas that need a body to land (linkedin-mofu-perspective) or teaching satire (linkedin-mofu-edutainment)."
---

# LinkedIn MOFU One-liner

Write a one-line post in the person's voice. It is a light format under the MOFU Relate goal (the reader thinks "they think like me"), next to the full Relate post in `linkedin-mofu-perspective`. The irony is instant and needs no setup. Its job is likes, comments and relatability. The brand link is implicit: only someone in the person's world could make this joke.

- **Text only.** If an image carries the joke, use `linkedin-tofu-meme`.
- **One line.** At most two short lines for the "me: / also me:" frame. No body, no explanation.
- **No selling.** No CTA, no link, no hashtags. A one-liner that sells stops being funny.

**Writing rules:** apply the truth and sound-human rules in `references/linkedin-writing-rules.md`. Its length targets, footer convention and the hook limits in `references/hook-floor-check.md` do not apply.

## Before you start: check the brand profile

Find the `linkedin-brand/` folder (current folder, then `~/linkedin-brand/`, then files with
these names in the chat or Project knowledge).

- Required: `voice.md`. If one is missing, stop. Say in one line what it is and why this skill
  needs it, then offer to build it now with `linkedin-setup` (it goes straight to that step)
  and come back here when it's done.
- `voice.md` is never optional for writing. Without it, offer the 10 minute quick voice in
  `linkedin-setup` before anything else.
- Used if present: `positioning.md`, `icp.md`, `story-bank.md`, `writing-samples.md`, `feedback.md`. If one is missing, carry on with flagged [placeholders] and say
  which file would fill each one.
- Always read `feedback.md` if it exists. Its Likes, Rejects and Lessons beat your defaults.

`voice.md` decides casing (all lowercase or not), swearing and emoji. `positioning.md` and `icp.md` supply the field's cliches worth mocking. `story-bank.md` holds the true petty wins.

---

## Step 1. Is it really one line?

If the idea has a point that needs explaining, say so in one line and point to `linkedin-mofu-perspective` (a full Relate post built on a lived moment) or `linkedin-mofu-edutainment` (a habit to satirize). Don't pad a one-liner into a post, and don't force a post into a one-liner. Most ideas are not one-liners.

## Step 2. Get the true ingredient

Ask once for whichever is missing:
- **Parody:** a real, small, honest win or confession from this week.
- **Quip:** a cliche, trend or habit on LinkedIn or in their field that everyone has noticed.

Never invent a win, even as a joke. The humor comes from a true petty win or a true shared feeling.

## Step 3. Pick a template and write it

Write it once, then cut every word that isn't doing work. No setup line, no payoff line.

## Step 4. Self-check
- one line (two for T3), nothing after it
- specific to the person's world, not "Mondays, am I right"
- any win or confession is true
- no CTA, no link, no hashtags
- casing, swearing and emoji match `voice.md`

## Finish line (automatic, every draft)

Run `references/finish-line.md` with stage = mofu and type = oneliner.
Don't ask first. Don't show the draft before it is done.

How the finish line applies to this type (the line is the whole post):
- **Hooks:** the 5 hooks are 5 versions of the line, across at least 2 templates. Check each with `--floor oneliner`. Skip the moment judgment (Person, Location, Action, Cost, Era). Judge each against Step 4 instead.
- **check.py:** run with `--type oneliner`. It checks length (140 target, 220 max), at most 2 lines, and no CTA, link, hashtag or bold. Fix every FAIL.
- **Grader:** grade the truth and voice rows, plus Step 4. Skip the Story Spine rows (Moment, Mess, Real Block, Turn, Callback) and the length rows.
- **Anti-AI pass:** still runs.

When you log feedback, include the template used (T1 to T3).

---

## Template bank

Fixed words are literal starting points. `voice.md` overrides any that don't sound like the person. Copy the structure, never invent the facts.

### T1. Announcement parody

> [thrilled / humbled / honored / relieved] to announce [a true, petty, honest or absurd win or confession from the person's week]

- **Needs:** a real win or confession. The subversion only works if it's true.
- **Why it works:** it hijacks the most worn LinkedIn opener, so the reader is already expecting a humblebrag. The honest twist lands in the same breath.

### T2. Deadpan cliche quip

> [one dry sentence that names or riffs on a LinkedIn or industry cliche everyone in the field has seen]

Shapes that work: mock surprise at a cliche ("[the cliche], said no [buyer type] ever"), a "POV:" line that states the cliche with a straight face then undercuts it with a true counterpoint, or a short straight-faced question to the whole feed about a trend.

- **Needs:** a cliche the audience sees weekly. If you have to explain which one, it isn't shared enough.
- **Why it works:** no setup means no friction. The reader supplies the context, which is why they comment.

### T3. Me / also me

> me: [a sensible statement about the person's work or habits]
> also me: [the true, slightly ridiculous opposite behavior]

- **Needs:** a real contradiction in the person's own behavior.
- **Why it works:** self-mockery reads as confident and human, and readers tag themselves in.

---

## What NOT to do
- A second beat that explains the joke. That's a different post.
- A generic joke anyone in any field could post.
- A made-up achievement, even as satire.
- A CTA, link, hashtag or offer.
- Forcing it. If it isn't one line, send it to the right skill.
- Leaning on an image. Text only; images go to `linkedin-tofu-meme`.
