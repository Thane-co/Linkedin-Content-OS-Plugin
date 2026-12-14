---
name: linkedin-tofu-contrarian
description: "Draft or rewrite a contrarian top-of-funnel LinkedIn post in the person's own voice: the myth-bust that names a belief everyone holds and proves it wrong ('Everyone wants X. Nobody wants Y.' / 'Most people think X. They're wrong.'). One belief per post, a concrete proof, a two-line punch closer and a soft repost and follow footer. Hook line 1 max 62 characters, line 2 max 50. Judged on comments, not shares. External facts must be real and sourced. Uses the person's linkedin-brand profile. Use when the person says 'write a contrarian LinkedIn post', 'myth-bust post', 'hot take post', 'everyone is wrong about X', 'push back on this belief', or 'turn my hot take into a post'. Not for resource roundups, news breakdowns, how-to posts, memes or personal story and offer posts."
---

# LinkedIn TOFU Contrarian Myth-Bust Post

Write a contrarian top-of-funnel post in the person's voice: name a belief their audience
holds, then prove it is wrong. Across LinkedIn this is one of the strongest reach
structures, and it is judged differently from every other TOFU archetype: it wins on
comments, not reshares.

The goal of every post: a stranger stops scrolling because their own belief just got
challenged, reads the proof, and comments, either to defend the belief or to admit the gap.

## Before you start: check the brand profile

Find the `linkedin-brand/` folder (current folder, then `~/linkedin-brand/`, then files with
these names in the chat or Project knowledge).

- Required: `voice.md`. If it is missing, stop. Say in one line what it is and why this skill
  needs it, then offer to build it now with `linkedin-setup` (it goes straight to that step)
  and come back here when it's done.
- `voice.md` is never optional for writing. Without it, offer the 10 minute quick voice in
  `linkedin-setup` before anything else.
- Used if present: `profile.md`, `icp.md`, `positioning.md`, `story-bank.md`,
  `writing-samples.md`. If one is missing, carry on with flagged [placeholders] and say
  which file would fill each one.
- Always read `feedback.md` if it exists. Its Likes, Rejects and Lessons beat your defaults.

Also read `references/linkedin-writing-rules.md` (shared craft rules) and
`references/hook-floor-check.md` (hook checklist) before drafting.

**Where to look for a take.** `positioning.md` holds the person's beliefs and hot takes
("everyone says X, I believe Y") and the hill they would die on. Start there. `icp.md` tells
you which beliefs the buyer actually holds and the exact words they use for them. A
contrarian post aimed at a belief the buyer does not hold lands on nobody.

**Feedback.** Read `linkedin-brand/feedback.md` before drafting and apply anything relevant
from Likes, Rejects and Lessons. After the person reacts to a draft, append one dated line to
the right section. If their feedback is vague ("meh", "not quite"), ask one direct follow-up
before logging anything. Never log a bare reaction. If there is no writable folder (for
example a claude.ai chat), give them the line to paste into their feedback.md.

## Credibility beat: one line, before the proof, not a story

Every contrarian post should carry one line that shows the person is not theorizing. Pull it
from the `## Canonical facts` block in `story-bank.md` (or the expertise in
`positioning.md`) and place it in the bridge, after the hook and before the symptom list or
proof. This is a flat, factual authority anchor, not a confession.

Shapes that work (fill from the person's real facts only):
- "I've [built / run / sold] [the specific thing] for [real time period]. This is what I've seen break."
- "I [ran / led] [real role] at [real kind of company]. I've seen this failure from the inside."
- "I spent [real amount] finding out most of what I believed about this was wrong."
- "I've [shipped / done] [X]. I've also watched it fail exactly the way I'm about to describe."

Rotate: never use the same credibility line in two posts in a row (check
`writing-samples.md` and recent drafts in `feedback.md`). One line only. If it needs a second
sentence, it is becoming a story, and that belongs in a different post. Skip it when the
credibility is obvious from the topic (for example the post breaks down a named external
source). If the profile has no fact that fits, leave `[credibility line: from story-bank.md]`
and flag it. Never invent one.

---

## Classification: is this actually a Contrarian post?

A post is Contrarian when it asserts a belief is wrong. Check this before any other signal
(meme, resource link, dated news event, one jarring $ or % figure). If the real payload is a
link, a numbered how-to, a decoded concept or a single shocking number with no "X is wrong"
framing, it is a different archetype. Hand it to `linkedin-post-orchestrator` to route.

Test: can you write the belief being corrected as one sentence starting "Most people
think..." or "Everyone believes..."? If yes, and the body spends its length proving that
belief false, it is Contrarian.

A personal story or point of view is a MOFU post, and an offer is a BOFU post. Hand it
to `linkedin-post-orchestrator`, which routes a lived moment to `linkedin-mofu-perspective`,
a client or own result to `linkedin-mofu-proof`, a paid offer to `linkedin-bofu-promo` and a
free resource behind a comment keyword to `linkedin-bofu-lead-magnet`.

---

## The structure (skeleton)

The highest-performing shape for this archetype:

```
[HOOK, 2 lines: the belief, stated, then flipped]
Everyone wants [the shiny outcome].
Nobody wants [the unglamorous prerequisite].
  or
Most people think [X].
They're wrong.

[2 to 3 lines: the ambition, the hype, the credibility beat]

But ask one simple question:
"[the question that exposes the gap]"

Watch what happens.

Not "[the deflection]."
Not "[the other deflection]."

[the real question, again]

Most [orgs / people / builders] don't have a [X] problem.
They have a [Y] problem.

→ [symptom]
→ [symptom]
→ [symptom]
→ [symptom]

And everyone acts surprised when [the results keep coming back wrong].

[X] is not a [technical] problem.
It never was.
It's a [prioritization] problem hiding behind a [technical] one.

Someone has to [do the dull cleanup job] before anything else works.

Until that happens, every [initiative] is just
[the deflated version of the promise].

[The shortcut] doesn't fix [the real problem].
It [scales / speeds up] it.

Call it [a feature] if you want.
[The person who pays for it] calls it [a risk].

[engagement question]

----
♻️ Repost [if your network needs this]
➕ Follow me ([name from profile.md]) for more [topic]
```

Use when: the topic is a widely held belief that is actually false, provable with a concrete
symptom list or a real breakdown (data, setup, fundamentals over hype).

**Variants that still count as Contrarian:**
- "Most people think X. They're wrong." plus a diagram or decomposition that proves it.
- "[Belief], right? Wrong. Dead wrong." plus a short first-hand anecdote as the proof.
- "[Doing X]? You're doing it wrong." plus a comparison framework.
- A breakdown of a talk or expert source that reframes it as "most people don't have an X
  problem, they have a Y problem".

See `references/examples.md` for annotated skeletons and `references/hook-template-bank.md`
for 19 contrarian hook templates.

---

## Judge this archetype by its own metric: comments, not shares

This is the one rule that differs from every other TOFU archetype. In an analysis of
contrarian myth-bust posts, the median comment-to-like ratio was about 0.11, the highest of
any TOFU pattern, while the share-to-like ratio was only about 0.10 (below resource
roundups at about 0.14). A contrarian post that gets reshared like a resource list but draws
few comments has not succeeded on its own terms, even if likes are high.

Why: people argue with a take. They don't argue with a free course list. The engagement
question at the end must be sharp enough to make the reader want to defend or attack the
claim, not just nod and scroll.

When grading, weight the hook and the engagement question (the comment drivers) above
structural fidelity.

---

## Signature moves of the archetype

These are the moves that make a contrarian post work. Phrase them in the person's voice
(`voice.md`). If voice.md or writing-samples.md show their own version of a move, use theirs.

- **The two-line punch closer.** A short claim, then its flip, on two lines:
  "Call it [a feature] if you want. / [Whoever pays for it] calls it [a risk]." For example:
  "Call it a time saver if you want. / Your accountant calls it rework." · "Speed was never
  the target. / Clean books were."
- **"X doesn't fix Y. It scales it."** The shortcut amplifies the very problem it was meant
  to solve.
- **"Stop asking X. Start asking Y."** The reframe that ends a more explanatory contrarian.
- **"Ask one simple question... Watch what happens. Not [A]. Not [B]. [The real one]."** The
  rhetorical setup.
- **"Most [people] don't have a [X] problem. They have a [Y] problem."**
- **"[X] is not a [technical] problem. It never was. It's a [Y] problem hiding behind a
  [technical] one."** For example: "Scheduling is not a software problem. It never was.
  It's a front-desk problem hiding behind a software one."
- **"And everyone acts surprised when [the results keep coming back wrong]."** For
  example: "And everyone acts surprised when the pallet lands at the wrong dock."
- **Source credit.** Name the diagram or study author when a visual or a source backs the
  breakdown ("This diagram by [author]").

Reach for one or two that fit. Cramming all of them into one post reads as a template.

---

## Formatting

- One sentence per line. Heavy white space.
- Bold unicode (𝗕𝗼𝗹𝗱) for section headers or key phrases only if `voice.md` says the person
  uses it. Never in the hook.
- `↳` for sub-bullets; `→` or `•` for symptom lists.
- A `----` or `---` divider before the footer.
- Spelling: follow `profile.md` (US or UK) and stay consistent through the post.

## Footer (match the topic)

```
[engagement question]

----
♻️ Repost [if your network needs this]
➕ Follow me ([name from profile.md]) for more [topic]
```

Use the person's own footer if `voice.md` or `writing-samples.md` show one. If `profile.md`
says they post on a fixed schedule, a shorter variant works: "I post about [topic] every
[day/time]. Follow me ([name]) to get the next one." If they post while employed, an
"Opinions are my own" line is fine when profile.md asks for it.

No newsletter signup and no link in the footer by default. Keep the close a soft repost and
follow. Never a lead-magnet footer (no "Comment [WORD] and I'll DM you", no "FREE ↓", no
four-step Follow/Like/Repost/Subscribe block). That is a different kind of post.

---

## Hook rules (hard limits, checked by the grader)

- Line 1 max 62 characters. Line 2 max 50 characters. No bold or italics in the hook.
- Contrarian hook patterns: "Everyone wants X. Nobody wants Y." / "Most people think X.
  They're wrong." / "[Belief], right? Wrong. Dead wrong." / "[Doing X]? You're doing it
  wrong." More in `references/hook-template-bank.md`.
- **Two-part test:** line 1 states the belief (a contradiction, stakes or a name); line 2
  flips it or opens a curiosity gap ("They're wrong." / "Watch what happens.") the reader
  can't close without clicking "see more".
- **One reading only:** every "this", "most", "they" and "it" points at one thing.
- **Promise equals payoff:** the body must prove the belief wrong, not assert it twice.
- **The belief must be real.** Before using a "most people think" or "everyone says" hook,
  check the belief is actually held (see the verification steps in
  `references/hook-template-bank.md`). `icp.md` "exact words they use" is a good first source.

**Floor check before finalizing:** run `references/hook-floor-check.md`. Does the hook open
a real loop that is still open at the fold, is it concrete rather than abstract, does it use
direct address, is the register casual and punchy? Contrarian baselines from that analysis:
opens a loop about 65% of the time, takes a side about 84% (the highest of any archetype,
since this is the take-a-stance archetype), reads abstract about 86%. The checklist is a
quality floor, not a virality predictor. Whether the belief is charged enough to land is the
person's call.

---

## One point, zero filler

- **One belief corrected per post.** Name it in a sentence first. Cut anything that doesn't
  help prove it wrong. A second idea is a second post.
- **Every line earns its place.** Placeholder test: swap a line for `[generic filler]`. If
  nothing is lost, cut it.

## Length

Write to 1,800 to 2,400 characters. If a draft lands short, the cause is almost always
missing proof, not missing filler. Expand the symptom list with another named example, a
sub-bullet (↳), a tool name, a number or a quoted line. Never pad with adjectives or
repeated claims.

## Front-load the value

Hook 2 to 3 lines, setup max 6 lines, the proof or breakdown by about line 6 to 9.

## Mobile line geometry

- One clause per line; max 3 lines before a blank line.
- About 7 words or 40 characters per line; sentences rarely over 20 words.
- About a third of lines blank. Vary line length for rhythm.
- Lists: max 5 main items, max 3 sub-bullets each.

## Sound human

The full rules are in `references/linkedin-writing-rules.md`. Banned AI-tell vocabulary is
handled by `linkedin-anti-ai-pass`, so don't keep a word list here.
- **Break structural symmetry.** Vary sentence length hard. Uneven list items. At least one
  asymmetric structural move per post.
- **Shift register at least once.** A dry line next to a serious claim.
- **Specificity audit, the main check:** at least 2 details only this person could have
  supplied (from `story-bank.md`, `positioning.md` or what they told you). If the draft
  can't clear that bar, ask the person for the missing specific. Never invent one.
- **No cryptic fragments.** Two-line punch closers are fine because each line is a complete
  clause.
- **Show, don't tell.** Concrete beats abstract.
- Apply everything in the `## Never` section of `voice.md`.

---

## Humor and personality

Use the humor style in `voice.md`. If it says the person doesn't joke, skip humor. Otherwise
cap it at 2 beats per post; the argument leads.

Patterns that suit a contrarian post (pick 1 or 2, spaced apart, phrased in their voice):
- **Self-deprecating aside** aimed at the author, not the reader: "I've made this mistake
  enough times to franchise it."
- **One line of mock inner dialogue,** deflated fast.
- **Flat sarcastic beat right after the takeaway:** "Well, that's fun." "Cool, cool, cool."
- **An honest disclaimer:** "No, [company] isn't paying me. I checked."
- **A word from another field** dropped into a business line ("that's a blast radius").

**One confessional beat is allowed per post:** a single sentence admitting the author fell
for the exact trap the post names. One sentence, not a scene. If it needs a second sentence,
cut it back or save it for a story post.

Rules: never write the laugh (no lol, haha or 😂), never announce the joke ("here's a funny
thing"), never make the substance the joke, and drop humor on hard news or serious topics.
Self-deprecation punches at the author or a universal "we all do this", never at the reader.

## Personal stories: rarely

`story-bank.md` holds the person's stories. A contrarian reach post almost never needs one.
Default: write the post without one. The credibility beat above is a fact, not a story.

---

## Save-worthy gate

Even though this archetype wins on comments, the post must still:
- **Prove something concrete:** a framework, a real breakdown, a counter-intuitive truth with
  a reason, not just an opinion.
- **Be defensible:** a reader who disagrees can name exactly which claim they are arguing with.
- **Earn the comment:** the engagement question invites a real answer, not a nod.

---

## Truth and authorship (non-negotiable)

- External facts must be real and sourced. Never invent a stat, a launch or a quote.
- Credit diagram and study authors when a visual or source backs the breakdown.
- Never claim results, clients, products or launches the person doesn't have in
  `story-bank.md` or `profile.md`.
- Never fabricate their numbers (followers, hours, revenue, results). Leave a
  `[placeholder]` and flag it.

---

## Hard limits (you and the grader both check these)

The grader checks the hard limits above: hook line lengths, no formatting in the hook, length
range, footer, one point, and reading level (aim for grade 8 or lower).

## Finish line (automatic, every draft)

Run `references/finish-line.md` with stage = tofu and type = contrarian.
Don't ask first. Don't show the draft before it is done.

## Output format

The finish line sets what the person sees: the draft, the 5 hooks table, the grade, the
checks run and new story bank material. The post goes under its Draft heading. Add the
other archetype items below after it. Hook options and the grader table come from the
finish line, so don't repeat them.

Pattern selection, drafting and self-critique are internal. Show:

### 1. The post
Full text as it would appear on LinkedIn. Plain text, no code fences.

### 2. The belief being corrected
One sentence: "Most people think ___. This post proves ___ instead."

### 3. Facts to verify
Every stat, quote and credit the post asserts. Flag every `[placeholder]` and the brand
file that would fill it.

### 4. Self-check (voice and truth)
- Asserts one clear belief and proves it wrong, no second thread.
- Every external fact real and sourced; nothing fabricated; authors credited.
- No invented results or personal numbers.
- Sounds like `voice.md` and `writing-samples.md`; at least one signature move; humor 0 to 2
  beats, none announced.
- Specificity audit: at least 2 details only this person could supply.
- The engagement question invites disagreement or a real answer, not a reshare.

---

## What not to do

- Fabricating a stat, a launch or a quote.
- Burying the proof under a long wind-up.
- Correcting two beliefs in one post.
- A lead-magnet comment gate in the footer (that is `linkedin-bofu-lead-magnet`).
- Claiming results the person doesn't have, or inventing their numbers.
- Cramming every signature move into one post.
- AI-tell vocabulary, prose blocks, or bold unicode in the hook.
- Optimizing for reshares instead of comments.

## References

- `references/examples.md`: annotated skeletons of the archetype and its variants.
- `references/hook-template-bank.md`: 19 contrarian hook templates with slot tests and swipe
  examples, plus how to verify a belief is really common.
- `references/linkedin-writing-rules.md`: shared LinkedIn craft rules.
- `references/hook-floor-check.md`: hook and body checklist.
