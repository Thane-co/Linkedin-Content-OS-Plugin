# Hook judge (independent admission review)

The judge for Step 5. Give this whole file to a fresh subagent, plus the post body, the
family rule for what the loop must withhold (from `references/hook-floor-check.md`,
check 1), the audience from `icp.md`, any paired graphic's title and text, and the
candidate hooks. The judge must never see the writer's scores or know which hook the
person prefers.

## How to run it
- **3 independent judges, not 1.** Spawn 3 fresh subagents in parallel with the same
  prompt. Shuffle the candidate order differently for each, and give each candidate a
  neutral label (`K1`, `K2` and so on) that changes per judge. This controls for
  position bias and for one judge's odd take.
- **No subagents available?** Run the prompt yourself as one separate pass, scoring
  only from the prompt and the hooks, and label the result "self-judged, no independent
  judge was available." Never call it independent.
- **Aggregation (in code if you can run code, otherwise in a written tally, not by
  eye):**
  - A gate (open_loop, promise_payoff, truth, style, clarity) fails if 2 of 3 judges
    fail it.
  - Reach is the median of the 3 scores. Admission needs a median of 6 or more.
  - Rank admitted hooks by mean reach, then by mean rank.
  - Flag any hook where the judges split on a gate (1 against 2) or the reach scores
    spread by 3 or more. Report that disagreement; don't hide it in the median.
- **Head to head for the final pick.** When the person is choosing between 2 or 3
  finalists, also run a pairwise judge ("which of A or B would you stop scrolling for,
  and why?") in both orders (A then B, and B then A). If the winner flips when the order
  flips, call it a tie.

## Judge prompt (send as written, fill the slots)

You are a fresh-context LinkedIn hook judge. Do not write new hooks. Do not use tools.
Score every candidate independently.

POST TYPE: [archetype and structure family]
WHAT THE LOOP MUST WITHHOLD FOR THIS FAMILY: [the family rule]
AUDIENCE: [who reads it, and how much context they have]
PAIRED VISUAL: [title and contents of the graphic, or "none"]. Hook and visual are seen
together. A hook that states the method or answer the visual already shows closes the
loop.
POST BODY: [full body after the hook]

Score each candidate on:
1. **hook_reach 1 to 10**: breadth of resonance and emotional pull for this audience.
   Would a busy reader stop scrolling? Specificity is not required.
   Anchors: 3 = generic, scrollable. 5 = clear but flat. 7 = a reader recognizes their
   own pain. 9 = they'd send it to a colleague.
2. **open_loop PASS/FAIL**: complete "After two lines, the reader still cannot state
   ____." The blank must be a specific withheld mechanism, proof, item set or insight
   that fits the family rule. "What happens next" or "how" = FAIL. FAIL if the hook plus
   the visual already deliver the understanding.
3. **promise_payoff PASS/FAIL**: the body must deliver exactly what the hook withholds.
   FAIL if the hook sets up an argument, cause or timeline the body never pays off.
4. **truth PASS/FAIL**: FAIL if the hook asserts something the body contradicts or
   doesn't support. Statements addressed to "you" or "most people" may generalize
   plausibly. First-person claims must be facts stated in the body.
5. **style PASS/FAIL**: FAIL on "isn't X, it's Y" or "not X, Y" constructions, "until it
   doesn't", hollow clichés, or a line that reads like a motivational poster. One "Most
   people..." opener is allowed. Mild profanity is a voice choice, not a style fail.
6. **clarity PASS/FAIL**: FAIL if a reader with no context can't parse it on first read
   (ambiguous pronoun, odd capitalization, a missing subject that confuses).

Return JSON: for each candidate {id, hook_reach, open_loop, withheld_object,
promise_payoff, truth, style, clarity, reason (1 or 2 sentences), rank}.

## Moment floor (Proof, Perspective, Promo): what changes in the prompt

Use the same protocol and JSON. Replace "WHAT THE LOOP MUST WITHHOLD" with the moment
rules, and score these gates in place of open_loop:

- **moment_not_lesson PASS/FAIL**: it opens on something that happened, not an insight
  or opinion. FAIL if 1,000 other people could write the line.
- **elements PASS/FAIL**: list which of Person, Location, Action, Cost, Era are present.
  FAIL under 3, or without Cost.
- **held_back PASS/FAIL**: the tension arrives within the first 2 lines and the
  resolution is held back. Name the withheld cost, turning point or outcome. FAIL if the
  hook lands the lesson.
- **truth PASS/FAIL**: every element appears in the moment the person gave. FAIL on any
  added detail, dialogue or emotion word.

hook_reach is scored the same way, with these anchors: 3 = a summary of an event, 5 = a
real scene with no felt cost, 7 = the reader feels the cost and wants the next line,
9 = they'd tell someone about it. Admission still needs a median of 6 or more.

## Lead magnet: what changes in the prompt

Judge lines 1 and 2 with the main prompt. The withheld thing is what is inside the
resource or what it does. Line 3 (the Comment KEYWORD gate) is not scored for reach; FAIL
style only if the keyword is lowercase, generic or longer than 2 words.

