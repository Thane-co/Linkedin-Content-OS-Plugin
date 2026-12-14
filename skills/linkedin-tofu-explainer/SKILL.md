---
name: linkedin-tofu-explainer
description: "Draft or rewrite a conceptual explainer LinkedIn post (top of funnel) in the person's own voice. It demystifies one concept through one sticky metaphor and a layered 3 to 5 part breakdown, for example 'Most people think agentic AI is just ChatGPT plus tools. They're wrong. Think of it in 5 layers.' Moves: an oversimplification-rejected hook, one metaphor that organizes the whole post, bold numbered layers each with a job and a limit, a recap line per layer, then a vivid closer. Hard rules: hook line 1 max 62 characters, line 2 max 50; one concept, one metaphor; every layer needs a limit; external facts must be real and sourced; soft CTA only. Use when the person says 'write an explainer post', 'explain X on LinkedIn', 'break down this concept', 'demystify X'. Not for myth-busts with no breakdown, resource lists, news breakdowns or how-to posts."
---

## Writing rules

Apply the shared craft rules in `references/linkedin-writing-rules.md` (draft, check and
rewrite loop, formatting, hook hard limits, footer and CTA convention, credibility beat,
sound-human rules, mobile line geometry, truth and authorship) and the hook and body
checklist in `references/hook-floor-check.md`. This file only holds what is specific to
the Conceptual Explainer archetype. If a rule is not here, it is in those two files.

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

How each file is used here:
- `voice.md`: tone, humor, sentence rhythm, phrase bank, and the `## Never` list. It beats
  any generic phrasing suggested in this file.
- `icp.md`: which concepts the buyer name-drops but does not understand, and their words.
- `positioning.md`: pick a concept that sits inside one of the person's pillars.
- `story-bank.md`: the credibility beat. Use only facts listed there.
- `profile.md`: name and topic for the footer, spelling (US or UK).
- `feedback.md`: read Likes, Rejects and Lessons before drafting, and apply them.

# TOFU Conceptual Explainer

Write a conceptual explainer top-of-funnel post in the person's voice: the archetype that
takes a concept everyone name-drops but few understand, and demystifies it through ONE
sticky metaphor that organizes an N-layer breakdown. This is a teach-through-analogy post,
not a myth-bust and not a how-to.

The goal of every post: a stranger who has heard the term but never understood it says
"oh, THAT'S what that means", and saves the post to explain it to someone else later.

Source examples for this archetype were drawn from high-performing explainer posts (750+
likes, about 44 distinct authors). Exclude look-alikes when you hunt for your own
examples: posts that describe something cool without a layered decode are Relatable
Mirror or Resource posts, not this archetype.

---

## Classification: is this actually a Conceptual Explainer?

Test: can you name ONE metaphor that organizes the whole post (a body, a stack, a
hierarchy, an operating system), and does the post walk through N distinct layers or
parts of that metaphor, each with its OWN job and its OWN limit? If yes, it is this
archetype.

**Not this archetype if:**
- The post asserts a belief is wrong with no breakdown: Contrarian (`linkedin-tofu-contrarian`).
- The "layers" are really a numbered how-to a reader executes today: Tactical How-To (`linkedin-tofu-howto`).
- The payload is external links or resources: Resource Roundup (`linkedin-tofu-resource-list`).
- It is musing about something cool with no teach-the-concept structure: likely Relatable
  Mirror (`linkedin-tofu-relatable-mirror`).

A personal story or point of view is a MOFU post, and an offer is a BOFU post. Hand it
to `linkedin-post-orchestrator`, which routes a lived moment to `linkedin-mofu-perspective`,
a client or own result to `linkedin-mofu-proof`, a paid offer to `linkedin-bofu-promo` and a
free resource behind a comment keyword to `linkedin-bofu-lead-magnet`.

---

## The structure (near-verbatim skeleton)

```
[HOOK, 2 lines: the oversimplification, named and rejected]
Most people think [X] is just "[oversimplification]."
They're wrong.
(or)
[X] looks like a pile of jargon. Underneath, it's just [metaphor].
(e.g. "Payroll compliance looks like a pile of jargon. Underneath, it's just three deadlines.")
[the acronyms or parts, named]

[1 to 2 lines: the metaphor + a credibility beat]
[N] layers. [N] jobs. One system.
[credibility beat from story-bank.md, see references/linkedin-writing-rules.md]

Think of [X] in [N] layers:

𝟭/ 𝗟𝗮𝘆𝗲𝗿 𝗻𝗮𝗺𝗲 ([role])
[one line: what it is]
[1 to 2 lines: what it enables / where it hits its limit]

𝟮/ ... (repeat, 3 to 5 layers)

[THE REFRAME: one recap line per layer + a vivid image]
The [layer 1] does X. The [layer 2] does Y. The [layer 3] does Z.
Everyone reaches for [the flashy layer]. But [flashy layer] on top of a broken
[foundational layer] just [fails vividly].

[engagement question]

----
♻️ Repost [to help people in your network]
➕ Follow me ([name from profile.md]) for more on [topic from positioning.md]
```

Use when: a concept has genuinely distinct, nameable parts that build on each other, and
each part has a real failure mode when the layer below it is missing or broken.

### Annotated example skeleton

Copy the structure, never the wording or facts. Fictional author: a payroll software founder.

```
Most people think payroll is just "pay people on Friday."   <- hook L1: the oversimplification
They're wrong.                                              <- hook L2: flat rejection

Payroll works like a heart. 4 chambers. 4 jobs. One beat.   <- metaphor + compression line
[credibility beat: one real fact from story-bank.md]        <- why trust this person

Think of payroll in 4 layers:

𝟭/ 𝗧𝗶𝗺𝗲 𝗱𝗮𝘁𝗮 (the intake)                                 <- layer: name + role
[what it is, one line]                                      <- the job
[where it breaks: what happens when hours are wrong]        <- the limit

𝟮/ ... 𝟯/ ... 𝟰/ ...                                        <- same shape, each with a limit

[Time data feeds. Rules check. Tax files. Payment lands.]  <- recap, one beat per layer
[Everyone buys the shiny payment app. On top of bad time
data it just pays the wrong amount faster.]                 <- vivid closer

[engagement question]
```

**Swipe hooks from other creators' high-performing explainers** (copy the structure,
never the wording):
- "If your Claude Code feels weaker, the `.claude/` setup is not just config. It's where the real leverage lives."
- "Claude Code ships with 5 architectural layers most engineers never open. Layer 1: CLAUDE.md, the agent's constitution."
- "Not all AI processors are built for the same job. CPU: orchestration. GPU: parallelism. TPU: tensor. NPU: edge."
- "2026 RAG tech stack. Master these 9 agentic layers."

---

## Signature moves (archetype-specific)

- **The hook.** "Most people think X. They're wrong." is the default. For variety, pull a
  proven alternative from `references/hook-template-bank.md` (myth-bust, blunt-claim,
  named-comparison, numbered stack-map, question, process-journey, contrarian-reveal,
  everyone/few split): 8 fixed-word templates with slot tests. Fill the slots with
  something real for the concept at hand. Never copy verbatim.
- **The one sticky metaphor.** Body, operating system, stack, constitution, nervous
  system. Pick ONE and do not mix metaphors mid-post.
- **"N layers. N jobs. One system."** The compression line right after the hook.
- **Bold-unicode numbered layer headers** (𝟭/, 𝟮/ ...), each with a role in brackets.
  Never in the hook itself.
- **The recap mic drop.** One short sentence per layer, in order, then the vivid punch
  (the shape: "The intake collects. The rules check. The filing reports. ... A fast
  payment on top of bad data just pays the wrong amount faster.").
- **Credit the diagram author** when a visual backs the breakdown (truth and authorship
  rule in `references/linkedin-writing-rules.md`).
- **Voice.** Humor, signature phrases and banned words come from `voice.md`. Keep humor to
  0 to 2 beats unless `voice.md` says otherwise.

**Floor-check (run before finalizing):** use `references/hook-floor-check.md`. Does the
hook open a real loop that is still open at the fold, is it concrete not abstract, is the
register right. Conceptual Explainer baseline from that analysis: opens a loop about 82%
of the time, takes a side about 73%, reads abstract about 84%. This checklist is a
quality floor, not a virality predictor. Whether the concept itself is compelling enough
to save is the person's call, not something structure can supply.

---

## Judge this archetype by ITS success metric: saves, not comments or shares

An explainer wins when readers save it as a reference and share it as "the clearest
explanation of X I've seen." It is a save-and-share teaching asset, not a debate starter
(that is Contrarian) and not a curated list (that is Resource Roundup). If a draft ends
up arguing a point instead of teaching a structure, it has drifted into Contrarian. Pull
it back.

---

## Length target

Write to 1,600 to 2,200 characters. Each layer needs its own 2 to 3 line block (what it
is + where it hits its limit). A layer that is one bare line is under-built. If short,
expand a layer's limit or failure mode before padding the wind-up.

## Truth rules (archetype-specific)

- External facts about the concept must be real and sourced. List each one under "Facts
  to verify".
- Never claim the person built, shipped or sold something unless `story-bank.md` says so.
- The credibility beat uses only facts from `story-bank.md`. If none fits, use a
  [placeholder] and say so.

## What NOT to do

- ❌ Mixing metaphors mid-post (starting with "body", drifting to "stack").
- ❌ A layer with no limit or tension. Every layer needs its own failure mode, not just a definition.
- ❌ More than 5 layers (loses the mobile-skimmable shape). Pick the essential ones.
- ❌ Turning the explainer into an argument (that is Contrarian) or a numbered action list (that is How-To).
- ❌ Unicode bold in the hook. Banned AI-tell vocabulary is owned by `linkedin-anti-ai-pass`, so do not keep a word list here.
- ❌ A hard CTA. Soft CTA only, per the footer convention.

## Hard limits (you and the grader both check these)

Hard limits the draft and the grader must both check: hook line 1 max 62 characters,
line 2 max 50, no unicode bold in the hook, length 1,600 to 2,200 characters, reading
level grade 8 or below, footer present, 3 to 5 layers.

## Finish line (automatic, every draft)

Run `references/finish-line.md` with stage = tofu and type = explainer.
Don't ask first. Don't show the draft before it is done.

## Output format

The finish line sets what the person sees: the draft, the 5 hooks table, the grade, the
checks run and new story bank material. The post goes under its Draft heading. Add the
other archetype items below after it. Hook options and the grader table come from the
finish line, so don't repeat them.

### 1. The post
### 2. The metaphor + the N layers, named
### 3. Facts to verify
### 4. Self-check (voice + truth)
- ONE metaphor sustained throughout, no mixing ✅
- Every layer has a role AND a limit ✅
- Credibility beat present, taken from story-bank.md ✅
- Recap line per layer + vivid closer present ✅
- Humor and phrasing match voice.md, nothing from its `## Never` list ✅

## After the person reacts

Append one dated line to the right section of `linkedin-brand/feedback.md` (`## Likes`,
`## Rejects` or `## Lessons`), for example `- 2026-01-15: rejected the "operating system"
metaphor, too technical for my buyers`. If there is no writable folder (claude.ai chat),
give the person the line to paste into their feedback.md.
