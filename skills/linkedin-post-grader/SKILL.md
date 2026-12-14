---
name: linkedin-post-grader
description: "One grader for every LinkedIn post in the kit: TOFU (contrarian, explainer, how-to, news breakdown, resource list, relatable mirror, surprising number, meme), MOFU (relate: Perspective, Edutainment, One-liner; trust: Proof) and BOFU (the next step: Lead magnet and Roast offer for something free, Promo for your offer). Runs the mechanical checker first, classifies the post, gives the hook verdict, then grades check by check against the rubric for that stage and type, plus a voice name test against the person's voice.md and writing samples. Returns a table (Check, Pass/Fail, Fix) and a plain verdict. It diagnoses; the finish line fixes. Works blind on a draft alone, and on other people's posts. Use for 'grade this post', 'is this ready', 'tear this apart', 'review my draft', 'grade my proof post', 'grade this perspective post', 'check my promo post', 'grade my lead magnet post', 'why did this post work'."
---

# LinkedIn Post Grader: one rubric per stage, one row per check

This skill grades a draft against the job of its post type, not against generic LinkedIn
advice. It runs every check in order with an explicit verdict, because grading from a
general impression is where real misses happen (for example, passing a hook that previews
a count but also gives away the outcome).

**It diagnoses. It does not rewrite.** The Fix column names the problem and the direction
of the fix, and asks a question when the fix needs something only the person has. The
finish line (`references/finish-line.md`, step 4) does the fixing and calls this grader
again. Rewrite only if the person asks for it directly.

**It runs without asking.** Never ask "want me to grade it?" or "what type is this?".
Classify, state your read, grade.

**It works blind.** Everything it needs is the draft, the stage and type (if given) and
these rule files. Read them fresh every time; if anything here disagrees with them, the
reference file wins:
- `references/check.py`: the mechanical checker. Always run first.
- `references/hook-floor-check.md`: hook checklist, archetype baselines, template
  reliability, body checks and per-family structure checks, with the data behind each.
- `references/linkedin-writing-rules.md`: hook hard limits, formatting, length, footer
  and CTA, sound-human rules, truth rules.
- `references/finish-line.md`: where this grader sits in the loop.

## Before you start: check the brand profile

Find the `linkedin-brand/` folder (current folder, then `~/linkedin-brand/`, then files with
these names in the chat or Project knowledge).

- Required: none. The grader always runs. Without `voice.md`, grade everything else and
  mark the voice rows "Not checked, no voice.md". Say so in one line under the table.
- Used if present: `voice.md` (Never and Allowed lists, the name test), `icp.md` (whose
  pain the post must name, and the core topic test), `writing-samples.md` (the name test),
  `story-bank.md` (canonical facts for the truth rows), `profile.md` (spelling, the real
  offer and links). If one is missing, grade with what you have and mark the rows that
  needed it "Not checked, no <file>".
- Always read `feedback.md` if it exists. Its Likes, Rejects and Lessons beat your defaults.
  A check the person has overridden twice there is softened or skipped, and you say so.

When called blind by the finish line you may get only the draft, the stage, the type and
these rule files. That is enough. Grade with what you have.

## Whose post is this?

Infer it, don't ask. Default: **Own post**.

- **Own post** (the person's draft, or anything the finish line hands over): run every
  check, including voice and truth.
- **Other people's post** (a reference, competitor or swipe post the person says is
  someone else's): drop the voice and truth rows. Someone else's post will never be in
  the person's voice, and on a test of 60 posts from established creators both checks
  pointed the wrong way in this mode (posts closest to a given voice did worse, and the
  truth check killed several of the best performers). So they are off, not softened.

## Step 0: Run check.py first

Save the draft to a temp file and run, from this skill's folder:

```
python3 references/check.py <draft-file> --type <tofu|proof|perspective|promo|lead-magnet> --voice <path to voice.md>
```

- Every TOFU archetype uses `--type tofu`. If the archetype skill sets a shorter length
  target (a meme or a short mirror, for example), pass it with `--min-chars <n>`.
- Leave out `--voice` if there is no voice.md.
- Every FAIL row becomes a Fail row in your table, prefixed "check.py". Every WARN goes in
  too, with a one-line reason. Don't re-judge a mechanical FAIL by eye: if the script says
  line 1 is 64 characters, it is.
- A word in the person's `## Allowed` list is never a fail, even if you would flag it.
- If code can't run (a plain chat), check the same things by hand: hook line lengths
  counted character by character, dashes, the AI-tell list in
  `references/linkedin-writing-rules.md`, the Never list, the CTA rules for the type. Say
  "check.py not run, checked by hand".

## Step 1: Classify (state it before scoring anything)

| Stage | Type | Reader should think | Ends with | Hook floor |
|---|---|---|---|---|
| TOFU | contrarian, explainer, how-to, news breakdown, resource list, relatable mirror, surprising number, meme | "useful, I'll follow" | per archetype, soft | `tofu` |
| MOFU, goal: relate | Perspective (Rebuild, Confession, Stance) | "they think like me" | one statement or one question, no door | `moment` |
| MOFU, goal: trust | Proof (Post-Mortem, Playbook, Mirror) | "they've done this before" | one statement or one question, no door | `moment` |
| BOFU, your offer | Promo (opens with a result, the doubt or the news) | "I need this person now" | exactly one door, real urgency only | `moment` |
| BOFU, something free | Lead magnet | "I want that resource" | Comment [KEYWORD] door | `tofu` (trifecta line 3 exempt) |

**The ending decides the stage.** MOFU never has a door. BOFU has exactly one. A draft with
an offer line but no door is MOFU: if it was meant to sell, fail "One post type" and name
the missing door. A client's result in a Trust post fails "One post type" too: it's selling,
so it belongs in Promo, opened with a result.

- Use the stage and type you were given. If none were given, infer them and state your
  read in one line ("Read as: MOFU trust, Proof (Post-Mortem), because the person's own
  mistake leads and it ends on one question").
- For TOFU, also name the archetype and the structure family from
  `references/hook-floor-check.md`: story, argument, teach, list or reframe.
- **One post type.** If the draft tries to do two jobs (a personal story that suddenly
  sells, a TOFU explainer with a comment gate), the first row is "One post type: Fail",
  naming both jobs.

Then run the rubric for the stage: A for TOFU, B for MOFU and BOFU Promo, C for Lead
magnet. Step 5 (body), Step 6 (voice) and Step 7 (truth) run on every post.

Newer types use the closest rubric plus the checks in their own writer skill:
- **Edutainment:** Rubric B. Skip the lived-moment, Cost-in-hook and Story Spine rows;
  grade the writer's own checks in their place.
- **Roast offer:** Rubric C.
- **One-liner:** no A, B or C. Grade truth, voice and the writer's own checks only.

---

## Rubric A: TOFU

### A1. Hook and rehook (line 1 through the fold, about lines 2 to 5)
One row each. Quote the hook in the reasoning.
1. **Opens a real loop.** Apply the count versus outcome sub-check: after the hook, can
   the reader already state what the post proves or delivers? If yes, fail, even if a
   count was previewed. Apply the family rule for what the loop must withhold (an
   argument hook may state its stance, a teach hook may name the topic, a list hook may
   preview the count).
2. **Loop still open at the end of the fold** (not resolved by line 4 or 5).
3. **Concrete, not abstract:** a named person, number or scene, not generic nouns.
4. **Direct address fits the archetype's baseline.** Don't force "you" where the
   archetype runs third person, such as News Breakdown.
5. **Register fits the archetype:** casual and punchy unless it genuinely calls for essay.
6. **Stands on its own:** cover everything below line 2. Fail if it names a person,
   object or situation a cold reader can't place.
7. **Template reliability tier:** name the template (direct_challenge,
   most_people_think_X, bare_claim, number_stat_lead, list_lead, personal_confession,
   question_lead, other) with its high and low rates from the table. `question_lead` or
   anything outside the reliable tier is GAMBLE, not Pass.
8. **Hook hard limits:** the check.py rows (line 1 up to 62, line 2 up to 50, no bold).

### A2. Structure (only the family from Step 1)
Run ONLY that family's checks from `references/hook-floor-check.md`. One row per check,
Pass, Fail or Partial, tied to the text. Weight the biggest levers: for argument, the
sharp punchline close and escalating proof; for teach, the "now it clicks" synthesis and
steps that build; for story, escalation before the turn. For list or reframe, say the
sample is thin (24 and 13 posts) and treat a fail as a hypothesis, not a confirmed problem.

### A3. Writing rules
One row each for the groups in `references/linkedin-writing-rules.md` that apply:
formatting and mobile line geometry, length target, footer and CTA convention (no
comment gate on TOFU), credibility beat, sound-human rules.

---

## Rubric B: MOFU (Perspective, Proof) and BOFU Promo

### B1. Hook verdict (always first, instant)
Give a one-line verdict on the hook, then why, in one breath. Then one row per check.

The five elements (PLACE): **Person** (who), **Location** (where), **Action** (what
happened), **Cost** (the stakes: money, time, dignity, a relationship), **Era** (when).
At least 3 of the 5, and Cost is required.

1. **Moment, not lesson.** It opens on something that happened, not an insight or an
   opinion. Test: could 1,000 other people write this line? If yes, fail.
2. **Element count.** List which of the five are present. Fail under 3, or without Cost.
   Never suggest inventing a missing element. The fix is a question ("What did this cost
   them?").
3. **Cost is felt.** Could the stakes be more physical? "Gave up", "went silent", "lied",
   "not built for this" beat "it was hard".
4. **Tension within 2 lines.** If the tension arrives on line 4, the punchline is buried.
5. **Resolution held back.** Fail if the hook gives away the plot or opens with the
   takeaway.
6. **One reason leads.** One cause or detail, not three stacked.
7. **People, not companies.** "A CFO pulled me aside" beats "a [sector] company". The
   buyer in `icp.md` must see themselves in it.
8. **Proof and Promo only: the core topic is in sentence 1.** The topic the person sells
   (from `profile.md` and `positioning.md`), or the buyer's pain from `icp.md`.
9. **Connected.** The hook leads to this post's message.
10. **Length and shape:** the check.py rows (one paragraph, no line break inside, 1 or 2
    sentences, 100 to 160 characters, 161 to 180 WARN, over 180 FAIL). These limits come
    from strong example hooks, not the person's own data. Once `feedback.md` shows where
    their best hooks sit, say so and suggest new limits.

### B2. The five non-negotiables
1. **The hook earns the scroll.** Carry the B1 verdict.
2. **One message.** Say the point in one sentence. If you can't, fail. Two ideas
   fighting means both lose: name the second as its own post. Merging someone else's
   story with the person's own fails; they should stick to theirs.
3. **Specificity.** Real numbers, names of things, exact words said. The emotion is
   shown through the moment, not summarized ("She didn't like the feedback" fails. "She
   closed the laptop and didn't speak for a full minute" passes). The buyer's pain is
   named specifically ("lacking clarity" fails, because who isn't?). A vague claim must
   say how.
4. **Voice.** See Step 6. Also: it sounds said, not written. Not stiffly professional,
   not preachy, no motivational-poster lines, no book words.
5. **Formatting.** Skimmable, with arrows, hyphen bullets or /1 /2 lists giving it room.
   Not huge blocks, and not one sentence per line either. Lean, fat, lean. No emoji
   overload.

### B2b. The spine (one row per beat, named exactly)
- **MOFU, the Story Spine:** Moment, Mess, Real Block, Turn, Callback. Fail a missing beat.
  Weight the Real Block most: what was actually stopping them, in the exact words in their
  head. Mess is the outside (what a camera could film), Real Block is the inside. Without
  it the Turn feels unearned. The lesson goes last.
- **BOFU Promo, the Result Spine:** Result, Before, Fix, Receipts, Door. Weight the Fix
  most. The Result locks the how. Receipts are real and approved. The Door says what's
  behind it.
Use these beat names in the Check column, so the person hears the same words every time.

### B3. Type checks

**Perspective (goal: relate)**
- Name the type: the Rebuild, the Confession or the Stance.
- Ties back to the reader's problems or the way they think. A story only about the person
  is a diary entry: fail, and ask where the reader is in it.
- Lived, not observed. The person is in the story, not commenting on "people" from above.
- Stays in the story. It doesn't open on a story and then go generic or therapy-poster.
- The realization is the post, not the life moment itself.
- A metaphor is earned in the first 2 lines. A far-fetched metaphor carrying the whole
  post fails. Fix direction: name the person's job or situation first.
- Flips to the reader around halfway ("if you're anything like me").
- Ends with one statement or one question. A brave statement ends on a full stop with no
  softening question. No wrap-up after the real closer.
- No door. No DM keyword, no comment gate, no link, no offer.
- Uncomfortable test, as a question in the Fix column: "Does this make you a little
  uncomfortable? If not, it may be too safe." Don't decide for them.

**Proof (goal: trust)**
- Name the type: the Post-Mortem, the Playbook or the Mirror.
- The person's own work only: what they built, ran, got wrong and fixed. A client's result
  is selling: fail and route to Promo, opened with a result.
- Shows how the person thinks and works: one specific moment of their skill, not a claim.
- One micro-topic tied to a problem the person's work solves. Competitor test: could a
  competitor paste the proof line on their page and it would still be true? If yes, fail.
- The Real Block is the most believable line: the decision that looked smart, why they
  kept the old way, or what they kept telling themselves.
- Post-Mortem: the mistake comes first, the exact fix after. Playbook: the framework is
  named and the version that failed first is in the post. Mirror: the reader recognizes
  their own cycle, step by step, before the way out.
- Frequency claims are true. Mid-post receipts are dropped in passing, not announced.
- No slide-deck bullets. Every bullet is something that happened or something to do.
- Ends with one statement or one easy question. No door, no offer P.S.

**Promo (goal: the next step, your offer)**
- Name the opening: with a result (a client's win), with the doubt (the #1 objection, in
  the buyer's words), or with the news (a launch or a real opening).
- The hook is a personal moment with proof stacked on it (a result, a number, a desired
  state).
- Agitate exists and has depth. It is the most skipped step: hook straight to method
  fails. It reveals the real problem through one of: a pain point, a myth, how others do
  it wrong, why now, or past versus desired state.
- Echoes the buyer's pain in their words from `icp.md`. Leads with the outcome, not the
  format.
- One method only, the person's own (from `positioning.md` or `profile.md`), in buyer
  language.
- Proof of a real result is in the post. Without a client result, valid receipts are
  years of experience, a real event they were at, a real effort signal or a real message
  from someone. Never a made-up one.
- Doubles down on the hook's proof near the end.
- Repels the wrong crowd ("not for you if...").
- Urgency is real and specific (spots, a date). Invented scarcity is an automatic fail.
- Exactly one door that names the buyer and the situation and says what's behind it.
  High-ticket: DM a keyword. Event or low-ticket: one link. Take-out-the-door test: if the
  post still stands without it, it was MOFU with a link stapled on.
- Not too thin: a promo without depth reads as an ad. Not scheduled for a Friday.

### B4. CTA and close
- Exactly one action. No three questions, no two competing CTAs.
- Never "comment below" to get help. Nobody admits they're struggling in public.
- No soft non-asks: reach out, let's talk, I'd love to chat.
- Closed loop: the close calls back to the hook.
- The last sentence sticks. Nothing undercuts it.

---

## Rubric C: BOFU Lead magnet

### C1. Hook (TOFU floor plus the trifecta)
- Run rows A1.1 to A1.8 on lines 1 and 2. The loop here withholds what is inside the
  resource or what it does, not the fact that it's free.
- **Trifecta:** line 1 the value claim (a real result, a real number or the resource's
  value), line 2 the free promise, line 3 the Comment [KEYWORD] CTA. Line 3 is exempt
  from the length limit but stays tight. A short punchy variant (hook, one line on the
  resource, the gate) or a news-led variant with the gate at the end also passes; say
  which shape it is.

### C2. Type checks
- **The resource is real.** The person has it to send. If the draft or brief doesn't
  show it exists, Fail and ask.
- **One resource.** Gating three things fails.
- **Keyword:** ALL CAPS, 1 word ideal and 2 at most, about 5 to 10 characters, topical,
  not generic (FREE, YES, ME, SEND) and not a word people already type (LINKEDIN, POST,
  THANKS).
- **Gate stated near the top and restated near the bottom.**
- **What's-inside list is concrete:** each item names a real thing the resource holds.
- **Problem framing** names the pain the resource solves, in the buyer's words.
- **Every number is real** (results, audience, "worth $X", test findings) or a flagged
  [placeholder].
- **Save callout** present. "Repost for priority" optional.
- **The connect plus comment double-ask** only if the person will really DM everyone.
- **Sources credited** if the resource bundles other people's work.
- A DM me CTA is not required here.

---

## Step 5: Body (every post)
1. **Reading level:** use the check.py estimate. Target grade 6 to 8. Above 8, name the
   sentences or words pushing it up.
2. **Single point:** state the payload in ONE sentence. Never count items: the container
   is the point. Fail only when an item would survive as its own post because it argues
   something different. A plug or a CTA is never a second point.
3. **No filler:** name any line that could go with no loss of information, detail or
   momentum. A concrete example or a number is never filler. Give a ratio; fail above
   about 15% to 20%.
4. **AI tells check.py can't see:** grand triplets, staccato scaffolding ("Why?", "Here's
   what happened next:"), bold on single words, passive voice, a suspiciously round
   figure. Quote the line. The full taste list is `linkedin-anti-ai-pass`, which runs
   before this grader.

## Step 6: Voice (Own post only)
- **Name test.** Delete the name from the top. Could someone who has read the person's
  `writing-samples.md` tell it's them? Name the line that sounds most like them and the
  line that sounds least like them.
- Does it match `voice.md`: tone, sentence length, punctuation, emoji, humor, signature
  moves, phrase bank? Fail on any `## Never` phrase, quoting it.
- A phrase the person wrote themselves, or a word in `## Allowed`, is never an AI tell.
- No voice.md: "Not checked, no voice.md".

## Step 7: Truth (Own post only)
- Every number, date, quote, client and result matches the brief or `story-bank.md`
  `## Canonical facts`. Fail any invented or changed figure.
- A [placeholder] passes but goes in the verdict for the person to fill. Never fill one.
- Reported figures stay attributed ("the client reports").
- A result that names a client gets a reminder to confirm it with that client first.
- **Approved to publish.** If `profile.md` has `## Approval rules`, one row: every client
  name, number, program and screenshot it covers is either approved or flagged
  `[needs approval: ...]`. Never assume approval.
- Spelling is US or UK as set in `profile.md`, never mixed.

---

## Output

```
Read as: <stage> / <type> (<archetype and family, TOFU only>) / <Own post or Other people's post>
Hook verdict: <one line>
Hook elements: Person? Location? Action? Cost? Era? -> <n>/5, Cost <yes/no>   (moment floor only)

| # | Check | Pass/Fail | Fix |
|---|---|---|---|
| 0.1 | check.py: Hook line 1 (<= 62 chars) | Fail | 64 chars. Cut "really" and "just" |
| B1.2 | Element count | Fail | Person, Action only. What did it cost them? |
| ... | ... | ... | ... |

Verdict: READY / READY WITH ONE FIX / NEEDS A REWRITE
Why: <one or two sentences naming the deciding checks>
Fix first: <the ONE change that matters most>
Needs the person: <every [placeholder] or question only they can answer, or "nothing">
What's working: <one specific thing the draft gets right>
```

Rules:
- **One row per check that applies, in order. Never merge rows.**
- **Pass/Fail uses only:** Pass, Fail, Gamble, Partial, or "Not checked" with the reason.
- **Fix column** for every non-Pass row: a concrete direction or a question, never
  "tighten this up". An example line is fine as a pointer; rewriting the draft is not
  this skill's job. For a Pass row, "None needed".
- When a fix needs a fact the person hasn't given, say which file would hold it
  (`story-bank.md`, `icp.md`, `profile.md`). Never invent the fact.
- **Verdict:** READY when every row is Pass, Partial on a thin-sample family, or Not
  checked. READY WITH ONE FIX for one Fail or Gamble fixable in a line or two. NEEDS A
  REWRITE for two or more Fails, or any Fail on: open loop (TOFU), moment or element
  count (MOFU and Promo), one post type, single point or one message, truth, invented
  urgency, a resource that doesn't exist, or the family's biggest lever.
- Don't average into a score out of 10. Never claim a check predicts virality: this is a
  floor that stops a good take from being executed weakly.

## When the finish line calls this grader
- Grade in Own post mode. If a subagent is available, the caller runs this skill blind:
  the subagent sees only the draft, stage, type and these rule files.
- Return the table and the verdict. The caller fixes every Fail, reruns check.py, and
  calls this again, up to 3 rounds.
- Grade each round fresh. Don't pass a row because it passed last round.
- Overrides and reactions are logged to `feedback.md` by the finish line (step 6). Don't
  ask "disagree with any of these?". If the person disagrees, the finish line logs it.

## What NOT to do
- Skip Step 0 or Step 1 and go straight to "the hook feels fine".
- Apply the TOFU 62 character limit to a Proof, Perspective or Promo hook, or the moment
  floor to a TOFU or Lead magnet hook.
- Apply the wrong family's structure checks (grading a resource list on "has a turning
  point").
- Pass a hook that previews a count without checking whether the outcome was also given.
- Fail single point on a plug or a CTA.
- Suggest an invented PLACE element, number or quote as a fix.
- Check voice or truth on someone else's post.
- Ask before grading.
