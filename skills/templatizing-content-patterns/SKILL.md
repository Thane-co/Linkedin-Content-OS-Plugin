---
name: templatizing-content-patterns
description: "Turns real example posts (hooks, CTAs, full post structures) into reusable templates with literal fixed words and checkable slots, not vague descriptions of a mechanic. Groups examples by mechanism, writes the slot description inside each bracket, adds slot tests, a why-it-works note and a self-test, and never fills a slot with an invented quote, stat or credential. Saves the bank to linkedin-brand/templates.md. Use when the person says 'templatize this post', 'turn these posts into templates', 'extract templates from my swipe file', 'build a hook template bank', 'make a CTA template bank', or 'what's the template behind this post'."
---

# Templatizing content patterns from real examples

Turns real posts the person admires, or their own best posts, into templates a writer can
fill the same way every time.

## Before you start: check the brand profile

Find the `linkedin-brand/` folder (current folder, then `~/linkedin-brand/`, then files with
these names in the chat or Project knowledge).

- Required: nothing. This skill works on the examples the person gives you.
- Used if present: `voice.md` (so templates don't lock in phrases from its `## Never` list)
  and `writing-samples.md` (their own best posts, a good source of examples).
- Always read `feedback.md` if it exists. Its Likes, Rejects and Lessons beat your defaults.

## The failure this skill prevents

Asked to extract "templates" from a set of examples, the default output is a description of
a mechanic dressed up as a template: "three-beat escalation: activity, gap, consequence" or
"mimic a corporate cliche, then deflate it". These are not templates. They describe a
pattern with no fixed words and no real limit on the slots. Handed to a writer, they produce
inconsistent, often weak output, because nothing locks the rhythm in place. A real template
leaves no room for reinterpretation except in the spans that genuinely vary.

## What a real template needs (all five, every time)

1. **Literal fixed words locked in place, with the description written INSIDE the
   bracket.** This is the most common way it goes wrong. Writing `[SLOT A]` and putting the
   detail in a separate paragraph below is still not a usable template: a writer reading
   only the bracketed line has no idea what goes there. Compare:
   - Fails (generic label, description elsewhere): "Everyone wants [SLOT A]. Almost nobody
     wants [SLOT B]." plus a separate "SLOT A: the outcome, must be..." paragraph.
   - Passes (description inside the bracket): "Everyone wants [the shiny, status outcome
     people are chasing]. Almost nobody wants [the concrete, assignable task that outcome
     actually depends on]."
   A writer must be able to fill the slot correctly from the bracket text alone. If a
   bracket says only `[SLOT A]` or `[X]`, it isn't finished: write the description into
   the bracket.

2. **Slot tests are a second layer, for what a bracket can't hold.** The bracket text
   should already be concrete enough to fill on its own. Add a separate slot test only for
   checks that can't fit inline: is the quote real, is the belief actually common, does the
   task pass a "could you do this on Monday morning?" check. If you rely on the test
   paragraph to explain what the slot even means, the bracket is under-specified. Fix the
   bracket first.

3. **A verification step for any slot that claims a shared belief.** Templates built on
   "most people think X" or "everyone says Y" must never assume it is true. Verify, in
   order of rigor:
   - Does the belief appear stated as a given in 2 or more independent real examples (not
     just implied, actually asserted as a premise)?
   - Is there comment, reply or engagement evidence that someone holds it or reacted to it?
   - If neither, don't proceed quietly. Tell the person: "I believe X is common but
     haven't verified it. Use this anyway, or pick a different template?"

4. **A "why it works" note, kept separate from the fixed words.** It explains the effect
   (why the gap creates curiosity, why borrowed authority works). Useful context for a
   writer, but never a substitute for requirement 1. A good note without fixed words is
   still an incomplete template.

5. **A self-test before you finish: strip the slots and read only the fixed words.** Do
   they form a recognizable, repeatable rhythm on their own? If the pattern can only be
   described in the abstract ("escalating stakes", "borrowed authority") with no literal
   wording connecting the slots, it isn't a template yet. Do another pass.

## Content safety rules for every slot

- **Never fill a slot with an invented credential, quote, stat or named person.** If a
  template needs a real, sourced quote or a checkable credential and the writer doesn't
  have one, pick a different template. Never invent something plausible. Write this as a
  hard rule on each slot type that needs it, not as a general reminder at the end. The
  typical mistake: inventing "I ran growth for years" to fill an insider-credential slot
  for someone who never held that role.
- Flag any slot the writer can't fill with something checkable, rather than filling it
  with something "close enough".

## Workflow: building a template bank from real examples

1. **Gather the examples.** Posts the person pastes, a swipe file, or their own best posts
   from `writing-samples.md`. Take each unit you're templatizing (hooks, CTAs, full
   structures) with enough of the post around it to see the real mechanism, not just the
   first line.
2. **Group by distinct mechanism, not surface wording.** Two posts that both open "Everyone
   wants X" but do different things (one an ambition gap, one a versus framing) are
   different templates. Don't split two identical mechanisms into separate templates to
   inflate the count either.
3. **Draft each template** in this order: fixed pattern with the description inside each
   bracket, slot tests, why it works, the source example it came from, when to use it, and
   a verification note if it needs a shared-belief claim.
4. **Run the self-test (requirement 5) on every entry** before presenting the bank. Do it
   as an explicit pass, not by assuming quality from steps 1 to 3.
5. **Don't pad to a round number.** If an honest review gives 18 distinct mechanisms,
   report 18 and say why. Distinct and usable beats a round count.
6. **Treat "too vague" as a precise signal.** When the person flags an entry as "that's an
   explanation, not a template", tighten the slot into a concrete test and lock down more
   literal wording. Don't add more explanation around the same vague slot. Re-run the
   self-test on the fixed version.

Templates are for structure only. When the examples come from other creators, strip their
names and their facts, and mark the bank: "Copy the structure, never the wording or facts."

## Where the templates go

- **By default:** save the bank to `linkedin-brand/templates.md`, one heading per
  template, newest at the bottom. Create the file if it doesn't exist. With no writable
  folder (a regular claude.ai chat), give the person the finished text to save there.
- **Into a writer skill's own bank, only if the person asks** ("add these to my
  contrarian hooks"). Then append to the template bank in that skill's `references/`
  folder (for example `hook-template-bank.md`), in the same format as the entries already
  there, and tell them which file changed. If the skill has no bank file, say so and save
  to `linkedin-brand/templates.md` instead. Never do this on your own.

## Output format

```
### Template bank: <unit, for example hooks> from <source>
Copy the structure, never the wording or facts.

#### <n>. <short name of the mechanism>
**Template:** <fixed words with [the description inside each bracket]>
**Slot tests:** <only what a bracket can't hold>
**Why it works:** <one or two lines>
**From:** <the source example, with names and facts stripped if it isn't the person's>
**Use when:** <one line>
**Verify first:** <only for shared-belief slots>

### Self-test
<one line per template: fixed words read alone, pass or fail, and what you changed>

Saved to: linkedin-brand/templates.md
```

## Works beyond hooks

The same five requirements and the self-test apply to CTA templates, full post structures
(top, middle or bottom of funnel), newsletter subject lines, or any recurring pattern taken
from real examples. Only the examples and the unit change.
