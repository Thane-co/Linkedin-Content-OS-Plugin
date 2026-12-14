---
name: linkedin-anti-ai-pass
description: "Step 1 of the finish line on every LinkedIn draft in the kit, TOFU, MOFU and BOFU alike: strips AI tells before hooks, checks and grading. Runs automatically, never asks first. Hard-bans taste words that read as machine or marketing copy (quietly, leverage, actually, delve...) plus every quoted phrase in the person's voice.md Never list, and keeps their Allowed words. Allows at most ONE structural move per TOFU post (Most people... / It's not X, it's Y), and none on Proof, Perspective or Promo. A deterministic linter (scripts/lint.py) does the mechanical catches, a judgment layer does the rest. Also runs on its own: 'make this sound less AI', 'run the anti-AI pass', 'does this sound like ChatGPT', 'de-AI this post', 'clean up this draft'. A taste and voice gate, not an AI-detector bypass."
---

**Writing style:** this skill enforces `references/linkedin-writing-rules.md` and the
person's `voice.md`.

# LinkedIn anti-AI pass (budgeted)

**This is step 1 of the finish line** (`references/finish-line.md`). Every LinkedIn draft
in the kit, at every stage (TOFU, MOFU Proof and Perspective, BOFU Promo and Lead
magnet), runs through it after the writer skill drafts the body and before the hooks,
`references/check.py` and `linkedin-post-grader`. It runs without asking. Never say
"want me to run the anti-AI pass?". Do it, fix every hard hit, and report the count
("Anti-AI: 4 fixed") in the finish line's Checks run section.

Two tiers: one deterministic (the linter), one judgment (you).

## Before you start: check the brand profile

Find the `linkedin-brand/` folder (current folder, then `~/linkedin-brand/`, then files with
these names in the chat or Project knowledge).

- Required: none. This pass always runs.
- Used if present: `voice.md` (its `## Never` and `## Allowed` sections, passed to the
  linter with `--voice`), `story-bank.md` (to check the specifics are real). Without
  voice.md, run the linter without `--voice` and say in one line that the person's own
  banned phrases were not checked.
- Always read `feedback.md` if it exists. Its Likes, Rejects and Lessons beat your defaults.

## The rule: BUDGETED, not absolute

Strong LinkedIn hooks often USE these structures ("Everyone wants X. Nobody wants Y.",
"Most teams don't have an X problem..."). An absolute ban would delete good hooks. So the
rule is a budget, not a prohibition:

- **Taste words: hard-banned, unless the person allows them.** They read as AI or
  marketing tells to human readers. Remove every one, except words quoted in the
  `## Allowed` section of their `voice.md` (words they really use, like "actually"). The
  linter skips those when run with `--voice`. Never remove an Allowed word.
- **The person's own Never list: hard-banned, always.** Every quoted phrase in the
  `## Never` section of their `voice.md`. On each line only quotes before "instead",
  "say", "use", "try" or an arrow count, so a suggested alternative is not banned.
- **Proof, Perspective and Promo: zero structural moves.** Their hook is a real moment,
  so a "That's not X, that's Y" or "Most people think X" line has no job to do and reads
  as a lesson. `references/check.py` fails both on those types. Rewrite them as plain
  sentences about what happened.
- **TOFU and Lead magnet structural moves: at most ONE per post, and only when it carries real specifics.**
  One move is fine as the scroll-stopping hook. What reads as machine is STACKING two,
  three or four of them with generic filler in between and nothing only the author could
  have written. A good post uses one move, then fills the body with details only the
  author has (a real number, a named tool that broke, a dated moment). An AI draft stacks
  four hollow moves. Same patterns, opposite outcome. The difference is stacking and
  specificity, not whether the pattern exists.

> One-line test: does the post lean on the STRUCTURE to feel smart, or on a real specific
> only the author could supply? Structure carrying the weight = AI. Specific carrying it =
> human. One structural move is a frame; two or more is a crutch.

## Procedure (run every time, automatically, never wait to be asked)

### 1. Run the deterministic linter first

Run from this skill's folder:
```bash
python3 scripts/lint.py --voice <path-to>/linkedin-brand/voice.md <draft-file>
# check a voice file (no draft): what it bans and allows, post types whose usual hook it
# blocks, and built-in banned words the person uses in their own writing:
#        python3 scripts/lint.py --voice-report <path-to>/voice.md --samples <path-to>/writing-samples.md
# or:  echo "<draft text>" | python3 scripts/lint.py --stdin --voice <path-to>/voice.md
# or:  python3 scripts/lint.py --json <draft-file>     (machine-readable)
# no profile yet: python3 scripts/lint.py <draft-file>
```
It needs plain `python3`, no installs. Exit 0 = clean (no hard hits, structural moves
at most 1, fewer than 3 one-word sentences). Exit 1 = needs work. Exit 2 = the voice file
could not be read.

The linter reports: HARD banned words and phrases (always remove), voice.md Never
phrases (always remove), the structural move COUNT (budget = 1), and rhythm flags
(-ing tails, rule of three, em or en dashes, one-word sentences).

If there is no way to run code (for example a plain chat), apply the same checks by
reading the draft against the lists in `scripts/lint.py` and the person's Never list,
and say the linter was not run.

The linter is mechanical and will over- and under-catch. It is the floor, not the
ceiling. It cannot tell whether the one kept structural move earns its place. That is
step 2.

### 2. Apply the judgment layer (what the linter can't)
- **Every HARD hit: remove it.** Replace it with the plain word you'd say out loud.
  "quietly released" becomes "released". "leverage X" becomes "use X". "actually": cut it.
  ("harness" is NOT banned as a word, since it is normal vocabulary in some fields. Only
  the marketing phrase "harness the power/potential of X" is banned.)
- **Every voice.md Never hit: remove it** and use what the person would say instead,
  per the rest of their `voice.md`.
- **Structural moves == 0:** fine, ship (if the specificity gate below passes).
- **Structural moves == 1:** keep it ONLY if the post also carries at least 2 specifics
  nobody else could generate (a real number, a named breakage, a dated moment, a person, a
  lived detail). A structural hook on a post full of generic claims is still AI: the move
  was supposed to frame a specific, not replace one. If there's no specific behind it,
  turn the move into plain prose or, better, ask the person for the missing specific.
  Never invent one.
- **Structural moves of 2 or more (budget blown):** keep the strongest ONE (usually the
  hook) and rewrite the others as plain sentences. See the worked example below.

### 3. Rhythm and structural tells
Flag and fix even when the linter is silent:
- **Rule of three** ("Agents. Automations. Workflows."). Cut to two or expand to four or
  more. Groups of exactly three are a tell.
- **-ing tails** at sentence ends (highlighting, showcasing, demonstrating). Rewrite as a
  real clause.
- **Fancy verbs for "is"** (serves as, stands as, represents, embodies). Use "is".
- **Filler transitions** (Additionally, Furthermore, Moreover, Consequently). Delete them
  or connect the thought the way you would out loud.
- **Wrap-up summary at the end** ("In conclusion...", a tidy bow). Cut it and end on the
  last real point.
- **Em and en dashes.** Never. Use commas, full stops or parentheses.
- **Rhetorical question answered immediately.** State the point directly.
- **One-word sentences** ("Simple." "Done."). At most 2 per post, ideally 0 or 1. Three or
  more fails the linter. Merge them into full sentences. A two-line punch closer made of
  full clauses does not count.

### 4. Specificity gate (the real anti-AI move)
The structural budget kills the surface tell. Specificity is what makes the post read
as the person. Before shipping, count details ONLY the author could have supplied:
- At least 2 per post. Pull them from `story-bank.md` (start with `## Canonical facts`).
- If the draft can't clear the bar, **ask the person for the specific, never fabricate
  one.** A made-up specific is a lie, and it usually reads as AI anyway.

### 5. Read it out loud (the final human check)
"If you would not say it out loud, do not write it." A line that sounds like a poster, a
press release or a LinkedIn-guru caption gets cut or folded into a real sentence.

## Worked example (budget blown, then budgeted)

Copy the structure, never the wording or facts. Illustrative draft by a fictional
payroll software founder, which stacks 2 moves (the linter flags it):
> Everyone wants to automate payroll. Nobody wants to clean the employee data. [wants_split]
> ... That's not a software problem. That's a records problem. [binary_flip]

Budgeted fix: keep the hook (move 1, the scroll-stopper) and rewrite the closing flip as
plain prose with a concrete image:
> Everyone wants to automate payroll. Nobody wants to clean the employee data.
> ...
> Point automation at [a spreadsheet with three spellings of the same name] and it pays
> the wrong person faster, with a receipt that looks official.

The insight still lands, through a plain sentence and a concrete image instead of a
second "not X, it's Y". One move, carried by specifics. That's the target.

## How this wires into the writing skills

Every writer skill in the kit (the eight `linkedin-tofu-*` skills, `linkedin-mofu-proof`,
`linkedin-mofu-perspective`, `linkedin-bofu-promo`, `linkedin-bofu-lead-magnet`) ends with
the finish line, and this pass is its step 1, in the same turn, unprompted.
`linkedin-hook-writer` also runs it on every hook candidate. After this pass the finish
line runs `references/check.py` (mechanical checks per post type) and
`linkedin-post-grader`. The writer skills still teach their signature moves; this pass
enforces the budget so a draft never ships with moves stacked or tell words in.

## Pitfalls
- **Don't over-apply to a proven hook.** One structural move IS allowed. The linter
  flagging a single move as "verify" does not mean delete it. It means confirm a specific
  sits behind it. Deleting every hook turns the voice into flat oatmeal.
- **Don't fabricate a specific to pass the specificity gate.** Ask the person.
  Fabrication is the worse failure.
- **The linter is a STYLE gate, not anti-detection.** You cannot beat a neural AI detector
  with a word list, and chasing that is a treadmill. The goal is copy that reads like the
  person to a human. Don't sell it as detector-proofing.
- **Regex over- and under-catches.** "everyone" mid-sentence is not always a crowd split;
  "most people" inside a quoted source is not the author's move. Read the flag, don't obey
  it blindly.

## Verification
- [ ] Linter run (with `--voice` when voice.md exists), exit code checked. Every HARD hit
  and Never hit removed (re-run to confirm 0).
- [ ] Structural moves at most 1, and the one kept has at least 2 specifics behind it.
- [ ] Rhythm tells (rule of three, -ing tails, dashes, wrap-up bow) fixed.
- [ ] One-word sentences at most 2, ideally 0 or 1.
- [ ] Specificity gate met, or the missing specific was asked for.
- [ ] Read out loud once; nothing sounds like a poster.
