# Finish line

Every LinkedIn draft in this kit runs through these steps before the person sees it.
They are automatic. Don't ask "want me to grade it?" or "want me to check it?". Do it.
Don't show a draft, a partial draft or a hook list until step 5.

Inputs: the body draft from the writer skill, `stage` (tofu, mofu or bofu) and `type`
(the archetype, proof, perspective, promo, lead-magnet, edutainment, oneliner or
roast-offer).

Goal first: TOFU gets seen. MOFU makes them relate to you (perspective, edutainment,
oneliner) or trust you (proof), and ends with a statement or one easy question, never a
door. BOFU gets the next step (lead-magnet, roast-offer: something free; promo: your
offer) and ends with exactly one door. MOFU runs on the Story Spine (Moment, Mess, Real
Block, Turn, Callback). BOFU runs on the Result Spine (Result, Before, Fix, Receipts, Door).

| Type | Hook floor | check.py `--type` | Grader rubric |
|---|---|---|---|
| every TOFU type | `tofu` | `tofu` | A |
| proof, perspective, promo | `moment` | same as type | B |
| edutainment | `moment` | `edutainment` (checked as perspective) | B, with the writer's own checks |
| oneliner | `oneliner` | `oneliner` | the writer's own checks, plus truth and voice |
| lead-magnet, roast-offer | `tofu` | same as type (roast-offer is checked as lead-magnet) | C |

## 1. Anti-AI pass

Run `linkedin-anti-ai-pass` on the body. Fix every hard hit. Words in `voice.md` > `## Allowed`
are the person's own and stay. Phrases in `## Never` always go.

## 2. Five hooks, every one passing the floor

Run `linkedin-hook-writer` for this post, stage and type. It must return exactly 5 hooks.

- Check each one with `python3 references/check.py --hook "<hook>" --floor <floor>`.
  A hook with a FAIL is replaced, never shown. If code can't run, check the floor by hand.
- Then judge each one against the floor's judgment rules (in `linkedin-hook-writer`).
- Up to 3 attempts to reach 5 passing hooks. If the material can't support 5, show the ones
  that pass and say in one line what's missing ("A Cost element would unlock 2 more: what
  did this cost them?"). Never pad with a failing hook.
- The draft opens with the strongest hook (hook 1). The others go in the table.

## 3. Mechanical check

Save the full draft to a temp file and run
`python3 references/check.py <file> --type <type> --voice <path to voice.md>`.
Fix every FAIL. Keep WARNs for the person to see.

## 4. Grade on autopilot

Run `linkedin-post-grader` on the full draft with its stage and type.

- If a subagent is available, have it grade blind: it gets only the draft, the stage and
  type, and the rules files. Not your reasoning, not the brief.
- Fix every failed check and grade again. Up to 3 rounds.
- After each fix, rerun step 3, so a fix never brings a FAIL back.
- A check that needs something only the person has (a real number, a quote, a name) is not
  fixed by guessing. Leave a flagged [placeholder] and list it in the verdict.

## 5. Show the person

Show the full draft in the chat, never only as a file path or a summary:

```
### Draft
<full post, opening with hook 1>

### 5 hooks (all pass the <floor> floor)
| # | Hook | Chars | Floor | Why it works |
|---|---|---|---|---|

### Grade
<grader table>
Rounds: <n>. Verdict: <ready to post / needs your input on: ...>

### Checks run
Anti-AI: <n> fixed. check.py: <n> FAIL, <n> WARN (<list the WARNs>).

### Not in your story bank yet
<new real facts or stories the person told you this session, one line each, or "Nothing new.">
```

If a section is missing, the finish line didn't run. Go back and run it.

For resource-list, explainer, how-to and Proof (Playbook) posts, add one line after the table: "Want this
as an infographic? Say so and `linkedin-infographic` will make it in your brand." Offer once.

## 6. Capture (closes the loop)

**Stories.** If the person gave you a real moment, number, quote or result that isn't in
`story-bank.md`, ask once at the end: "Want me to add these to your story bank?" On yes,
append each one in the story bank's format, in their words, dated, with "Source: post
session". Numbers go in `## Canonical facts` only if they confirm they're happy to cite it.
Never add anything you inferred. Only what they said.

**Feedback.** When the person reacts to the draft or a hook, append one dated line to the
right section of `feedback.md` (`## Likes`, `## Rejects` or `## Lessons`) without asking.
Include the type and the hook number. If the reaction is vague ("meh"), ask one direct
question to find the reason first. If the person edits the draft themselves, compare and log
what they changed: that's the strongest signal there is.

**Patterns.** When the same reject or the same hand edit shows up twice in `feedback.md`,
say so and propose one change (a Never phrase in `voice.md`, a template to drop, a check to
add). Make it only on yes.

No writable folder (a regular claude.ai chat): give the person the exact lines to paste into
`story-bank.md` and `feedback.md` instead.
