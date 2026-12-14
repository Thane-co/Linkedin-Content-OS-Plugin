---
name: linkedin-hook-writer
description: "Writes LinkedIn hooks for every stage of the funnel and always returns exactly 5 that pass the floor. TOFU and Lead magnet: 10 proven mechanics matched to the post's archetype, line 1 up to 62 characters, line 2 up to 50 (Lead magnet adds the value, FREE, Comment KEYWORD trifecta). MOFU Proof and Perspective, and BOFU Promo: the moment floor, a hook found in a real moment with at least 3 of Person, Location, Action, Cost, Era, Cost required, one paragraph of 100 to 160 characters. Never invents a number, name, quote or missing element. Every hook is screened by check.py and judged before it is shown. Also judges and rewrites an existing hook. Use for 'write hooks for this post', 'give me hooks', 'hooks for my proof post', 'a hook from something that happened to me', 'is this hook strong', 'rewrite my opener', 'what hook fits this topic'."
---

# LinkedIn Hook Writer: match the mechanic to the post, not to the biggest outlier

**Writing style:** apply `references/linkedin-writing-rules.md` and the person's
`voice.md` to everything this skill writes. That includes your own analysis and
reasoning text, not only the hook lines. No em dashes or en dashes anywhere: if one
slips into your commentary, replace it with a full stop, comma or colon before output,
the same way the hook lines do.

## Before you start: check the brand profile

Find the `linkedin-brand/` folder (current folder, then `~/linkedin-brand/`, then files with
these names in the chat or Project knowledge).

- Required: `voice.md`. If it is missing, stop. Say in one line that hooks must sound like
  the person and voice.md is where that lives, then offer to build it now with
  `linkedin-setup` (it goes straight to that step) and come back here when it's done.
- `voice.md` is never optional for writing. Without it, offer the 10 minute quick voice in
  `linkedin-setup` before anything else.
- Used if present: `icp.md` (the audience the judge scores for), `story-bank.md` (true
  numbers, scenes and moments). If one is missing, carry on with flagged [placeholders] and
  say which file would fill each one.
- Always read `feedback.md` if it exists. Its Likes, Rejects and Lessons beat your defaults.

Also read `references/hook-floor-check.md`, `references/linkedin-writing-rules.md` and
`references/hook-judge.md` fresh each time.

## Always 5 hooks

Every run returns exactly 5 hooks, and every one has passed the floor for its stage:
when the finish line calls this skill (`references/finish-line.md`, step 2) and when the
person asks on their own ("give me hooks for this"). If the person asks for a different
number, give that number under the same rules. Never pad with a failing hook to reach 5.

## Pick the floor first

| Stage and type | Floor | Section |
|---|---|---|
| TOFU (every archetype) | `tofu`: line 1 up to 62 characters, line 2 up to 50 | The 10 mechanics |
| BOFU Lead magnet | `tofu` plus the trifecta (line 3, the Comment CTA, exempt from length) | Lead magnet mode |
| MOFU Proof, MOFU Perspective, BOFU Promo | `moment`: one paragraph, 100 to 160 characters | Moment mode (PLACE) |
| MOFU Edutainment | `moment` (the writer skill says which PLACE rules to swap for its own) | Moment mode |
| BOFU Roast offer | `tofu`, with the Comment line exempt like a Lead magnet | Lead magnet mode |
| MOFU One-liner | `oneliner`: the whole post, 140 characters target, 220 max, no CTA | The writer's own templates |

If the stage or type isn't given, infer it from the post or brief and state it in one
line. Don't ask.

## The person's Never and Allowed lists

Before choosing a hook mechanic, read `## Never` and `## Allowed` in `voice.md`.
- A Never phrase can switch off a mechanic (banning "most people" rules out the "Most people
  think X" opener; banning "it's not" rules out the binary flip). Skip those mechanics and
  pick the next best one for the archetype. If that leaves the archetype without a strong
  hook, tell the person in one line: "Your voice file bans <phrase>, which is this post
  type's usual opener, so I used <mechanic> instead."
- Words in `## Allowed` are theirs: never strip them as AI tells.

## Why this skill works the way it does

The easy way to write hooks is to copy whichever hook has the highest recorded reach.
That fails: a hook that went 1,000x viral about a supermarket copying someone's products
doesn't help a person writing a resource roundup. The number is seductive, the mechanic
is irrelevant.

This skill inverts the selection: **first identify the post's archetype and the real
substance it has (a name? a number? a contrast? a scene?), THEN pick the mechanics that
fit both.** It offers several genuine options, not one copy of the biggest outlier.

**This is a hook writer, not a post drafter.** Output is 5 hook options. To draft the
full post, hand off to the matching writer skill (`linkedin-tofu-*`,
`linkedin-mofu-proof`, `linkedin-mofu-perspective`, `linkedin-bofu-promo`,
`linkedin-bofu-lead-magnet`), or to `linkedin-post-orchestrator` if the type is unclear.

The sections from here down to the cross-tab are the TOFU floor (and the base of Lead
magnet mode). For Proof, Perspective and Promo, go to Moment mode below.

The mechanics below were reverse-engineered from about 360 real outlier hooks by many
creators, each performing 2x to over 4,000x their author's usual reach. Every mechanic
shows examples from across that range (low, mid and high outliers), because a mechanic
is proven by working across a range, not by one famous post. The examples are other
people's public hooks. **Copy the structure, never the wording or facts.**

---

## The core rule: substance first, mechanic second

Never ask "which hook has the biggest number?" Always ask, in this order:

1. **What archetype and structure family is this post?** Map it before writing:
   `argument` = contrarian, surprising number. `teach` = explainer, how-to, news
   breakdown. `list` = resource roundup, meme. `reframe` = relatable mirror.
   Proof, Perspective and Promo don't use this map: they use Moment mode.
2. **Know what the loop must withhold for that family.** Read the family rule under
   check 1 in `references/hook-floor-check.md`. Don't grade every family with one
   strict curiosity-gap rule: an argument hook may state its stance, a teach hook may
   name what will be taught, a list hook may preview the count.
3. **What real substance does this post have?** Inventory its checkable number, named
   source, real contrast, lived scene, countable list and true contradiction. Facts
   about the person come only from the brief, the draft or `story-bank.md`. Reject any
   mechanic with no real substance behind it.
4. **Which mechanics fit both the archetype and the substance?** Filter with the
   cross-tab below, then write a PRIVATE pool of 8 to 12 candidates across 2 to 4
   mechanics. Never show this raw pool.
5. **Run the admission loop below.** Only candidates that pass every check reach the
   person. Generate breadth privately; show quality publicly.

---

## The 10 mechanics (fixed template, slot test, real spread)

Each mechanic has fixed words with the slot described inside the brackets, a slot test,
a note on why it works, and 3 real examples from low, mid and high outliers.

### 1. Counter Opinion
**Template:** "[The thing or group everyone currently praises or assumes]. [Flip into
the author's genuine dissent or reframe, stated flatly]."
**Slot test:** the "everyone believes X" claim must be a real, checkable consensus, not
a strawman invented to sound edgy. The dissent must be something the author would
defend in the comments.
**Why it works:** readers who privately share the doubt feel validated; readers who
don't get a real argument to push against. Either way, comments follow.
**Real spread:**
- Low outlier: "Everyone's excited about the LinkedIn Year in Review but is the data fake?"
- Mid outlier: "This is my claim: The busier you are, the worse a leader you are!"
- High outlier: "Last week, I had coffee with someone who works at a big consulting firm. She spent twenty minutes explaining her role to me. Not because it was complex, but because she was trying to convince herself it existed"
**Archetype fit:** Contrarian (direct match, this IS the contrarian mechanic). Also
Relatable Mirror if the flip empathizes rather than prosecutes.

### 2. Perception vs. Reality
**Template:** "[The assumed goal or reason people think X exists for]. [The real, truer
goal or reason, stated as a correction]."
**Slot test:** both halves must be different claims about the SAME thing, not two
unrelated observations. The reader must feel their assumption corrected, not just
informed of a new fact.
**Why it works:** a small "oh" moment. The reader re-files something they thought they
understood, which is shareable ("I didn't think of it that way").
**Real spread:**
- Low outlier: "We live in a world / Where the things that sell..."
- Mid outlier: "Why being right isn't everything"
- High outlier: "The content you create isn't about forcing everyone to like you. / It's about putting out content for those who are looking for you."
**Archetype fit:** Explainer (the "most people think X, they're wrong" hook IS this
mechanic), Contrarian, Relatable Mirror (when the correction is about a felt
experience, not an argued position).

### 3. Good vs. Bad (juxtaposition)
**Template:** "[Short claim about the surface-level or lesser version of a thing].
[Short claim about the deeper or real version], on its own line."
**Slot test:** both lines must be genuinely comparable categories ("influence vs
impact", "titles vs the real luxuries"), not two adjectives or a vague good vs bad.
**Why it works:** the rhythm of two short parallel lines does the work before the reader
processes the content. It reads as wisdom by its shape alone.
**Real spread:**
- Low outlier: "Stop shrinking yourself to make others comfortable with their limitations."
- Mid outlier: "I'm getting pickier about who I work with. / Not in an exclusive way."
- High outlier: "One image just disrupted a £22 billion fashion empire more effectively than a thousand sustainability reports."
**Archetype fit:** Contrarian (the two-line punch closer, reused as a hook), Relatable
Mirror (the short reframe shape), Explainer (as a metaphor-led hook).

### 4. Harsh Truths
**Template:** "[A blunt, uncomfortable fact about a group or situation, stated flatly] /
[A restatement in the slower, less comfortable version people avoid saying]."
**Slot test:** the truth must be something the audience privately knows but doesn't say
out loud. If a stranger would say "well, obviously", it's too soft. If they'd say
"...yeah, true", it's right.
**Why it works:** naming what people avoid saying builds instant credibility ("this
person gets it") and gives the reader permission to admit it too.
**Real spread:**
- Low outlier: "7 Things Nobody Mentions About Running a Dental Clinic (The parts dental school skipped)"
- Mid outlier: "Good employees don't just quit / They slowly walk out the door."
- High outlier: "AI is everywhere. In general, as many other (medical) illustrators I am sure, I have feared it will one day take our jobs."
**Archetype fit:** Contrarian, News Breakdown (when the harsh truth is what a named
source just revealed), Relatable Mirror (as the opening validation before the reframe).

### 5. Story-Open
**Template:** "[A time marker plus a mundane, specific setup detail]. [The turn that
doesn't fit the setup, creating the gap]."
**Slot test:** the setup must be ordinary, not already dramatic, so the turn has
somewhere to fall from. The turn must be a real, true event, never invented for drama.
**Why it works:** the intrigue comes from narrative momentum, not compression. The
reader is inside a scene and needs the next beat. On TOFU it still fits 62 and 50
characters. If the scene needs more room, the post is probably a Proof, Perspective or
Promo post, and Moment mode below is the right tool.
**Real spread:**
- Low outlier: "They called her a troublemaker. / A disruptor. / A threat to the system."
- Mid outlier: "Right before burnout, there's a feeling. / I call it 'crispy.'"
- High outlier: "A supermarket copied my products... so / I dressed like a thief."
**Archetype fit:** Relatable Mirror (the vulnerability-beat opener). If the story is
someone else's arc rather than the author's, it's News Breakdown instead.

### 6. Deep Dive / Cheat Sheet
**Template:** "[A real, checkable scale-of-effort marker: a page count, a time span, a
name-dense list]. [What the reader gets for that effort, stated as a payoff]."
**Slot test:** the scale marker must be real and verifiable (a genuine 160-page guide, a
genuine list of named sources). Inflating quick tips into "the deep dive" breaks the
promise on open.
**Why it works:** signals high, bookmarkable value before the reader opens it. This is a
save trigger, not a comment trigger.
**Real spread:**
- Low outlier: "160+ page guide covers top questions regarding Multi-AI Agents"
- Mid outlier: "Silicon Valley parents limit screen time / While selling infinite scroll to yours. / That should tell you everything."
- High outlier: "Tomorrow (Nov 3), LinkedIn is making a change that affects your data (and privacy). / And they're hoping you won't notice."
**Archetype fit:** Resource Roundup, Explainer (the "N layers" stack-map hook is a Deep
Dive variant), How-To (the setup-scale promise).

### 7. Feel Goods
**Template:** "[A warm, specific, small moment or memory, named concretely]. [The gentle
lesson it carries, stated simply, no lecture tone]."
**Slot test:** the moment must be specific enough to be real. A generic inspirational
platitude with no concrete anchor fails, even if it sounds warm.
**Why it works:** wins on likes and shares, not comments. Readers tap and pass it on
because it feels good, not because they want to argue.
**Real spread:**
- Low outlier: "Who remembers this legend? / Time to bring that energy back."
- Mid outlier: "The fastest way to learn anything? / Start before you feel ready."
- High outlier: a platform-native office-humor meme (a "corporate email dictionary" desk sign).
**Archetype fit:** Relatable Mirror (short reframe shape), Meme (the warm or humor
register, not the prosecuting one).

### 8. Listicle Promise
**Template:** "[A common assumption about what makes X valuable, named]. [The real,
quieter thing that matters], introducing a countable set."
**Slot test:** the count must be real. Decide the number before writing the hook, so the
list that follows delivers that count.
**Why it works:** the "everyone chases X but the real thing is Y" flip plus a countable
promise combines two proven triggers: the reframe and the scannable payoff.
**Real spread:**
- Low outlier: "Degrees impress. / But self-education transforms."
- Mid outlier: "Most people chase titles, salaries, and fancy job perks. / But the real career luxuries are far quieter."
- High outlier: "Past 12 months I paid Alex Hormozi, Iman Gadzhi & 8-figure entrepreneurs $80,000 in total. Here's what I learned"
**Archetype fit:** Resource Roundup, How-To (numbered steps), Relatable Mirror (numbered
reflections, not runnable actions).

### 9. Curated Resources / Authority-Stack
**Template:** "[A list of 2 or more REAL recognized names or institutions, named
directly]. [What they collectively teach or prove, or the effort spent curating them]."
**Slot test:** every named institution or person must be real and actually connected to
the resource. Never borrow a famous name for a list it has nothing to do with.
**Why it works:** stacks several authority borrows in one hook (each name is its own
scroll-stop), then "I did the curation work" adds an effort-based authority layer.
**Real spread:**
- Low outlier: "12 must-read supply chain playbooks, / From [Carrier A], [Carrier B], [Consultancy C], and others"
- Mid outlier: "MIT. Stanford. DeepMind. Berkeley. UMich. / 8 playlists that teach AI better than most $120k degrees"
- High outlier: "I curated and reviewed 16 AI strategy playbooks so you don't have to."
**Archetype fit:** Resource Roundup (direct match: the priced-thing-made-free and
named-institution mechanic).

### 10. Old vs. New / Named Threshold Event
**Template:** "[A real, named person, entity or system just crossed a threshold or
changed]. [The one-line implication, stated flat, no editorializing]."
**Slot test:** the event must be real, dated and verifiable. This mechanic borrows all
its authority from the event having happened.
**Why it works:** a real news trigger plus a flat, confident implication line that does
the reader's thinking in one beat.
**Real spread:**
- Low outlier: "AI changed the rules. / Most job seekers didn't."
- Mid outlier: "Yann LeCun just left Meta. / Let that sink in."
- High outlier: "SEO isn't dying. / It's mutating into something new."
**Archetype fit:** News Breakdown (direct match: the "[Name] just did X" hook), Surprising
Number (when the threshold is a number, not an event).

---

## Cross-tab: which mechanics fit which archetype

Consult this before offering any hook.

| Archetype | Primary mechanics (default) | Secondary (if the substance supports it) |
|---|---|---|
| Contrarian | Counter Opinion, Good vs. Bad, Harsh Truths | Perception vs. Reality |
| Explainer | Perception vs. Reality, Deep Dive / Cheat Sheet | Good vs. Bad (metaphor-led) |
| How-To | Listicle Promise, Deep Dive / Cheat Sheet | none |
| Resource Roundup | Curated Resources / Authority-Stack, Listicle Promise | Deep Dive |
| News Breakdown | Old vs. New / Named Threshold, Harsh Truths | Deep Dive |
| Surprising Number | Old vs. New (numeric threshold) | Harsh Truths (if the number IS the harsh truth) |
| Relatable Mirror | Story-Open, Good vs. Bad, Feel Goods | Counter Opinion (if empathizing, not prosecuting), Listicle Promise (reflections) |
| Meme | Feel Goods (humor register) | Good vs. Bad (visual contrast) |

If a topic's best mechanics span 2 or more archetypes (Perception vs. Reality fits both
Explainer and Contrarian), the same topic probably supports more than one archetype. Say
so and let the person choose, or hand back to `linkedin-post-orchestrator`, rather than
picking one silently.

---

## Reach ranking: when the goal is reach, prefer these mechanics (data-validated)

The spreads above show a mechanic CAN work. They don't rank mechanics by how reliably
they pull raw reach. A study of about 9,600 real posts measured which mechanic families
over-index for reach, and checked that the winners came from SMALLER accounts (so it is
not a follower-count effect). Full findings are in `references/hook-floor-check.md`.

| Mechanic family | Reach skew | Verdict for reach |
|---|---|---|
| Story-Open / status scene | **+9 points** | strongest for reach |
| Emotional resonance (Harsh Truths, Feel Goods, Perception reframe) | **+6 points** | strong for reach |
| Counter Opinion / contrarian | +1 point | neutral |
| Curiosity gap / Listicle Promise | -2 points | neutral to weak |
| Named Threshold Event | **-12 points** | weak for raw reach |
| Curated Resources / Authority-Stack list | **-12 points** | weakest for reach, even from accounts over 1M followers |

**How this changes selection:** reach rewards BROAD emotional resonance over
specificity. When the goal is reach and the substance allows it, lean toward the
personal-scene and emotional mechanics, and treat named-event and authority-list hooks
as weaker reach bets even when their outliers look big. This never overrides the truth
gate or archetype fit (a News Breakdown still needs a real event). It reorders the
shortlist within what archetype and substance already allow.

**Reach is not the only goal.** This ranking is for raw reach and likes. If the posting
goal in `profile.md` is buyers or right-fit followers, specificity and authority may
serve better and this ranking does not apply (that version was not measured). If the
goal is unclear, ask: reach or right-fit?

---

## Moment mode: Proof, Perspective and Promo (the `moment` floor)

A good moment hook isn't written. It's found. It pulls the line out of something that
really happened, so two people can't produce the same hook: the inputs are theirs.

### The five elements (PLACE)
- **Person:** who is in it. One human, not a company or a crowd.
- **Location:** where it happened. One spot, not "at work".
- **Action:** the main thing that took place.
- **Cost:** what went wrong or what was at stake: money, time, dignity, a relationship.
- **Era:** when. "Tuesday morning" beats "recently".

### Step M1: Get a real moment
The moment comes from `story-bank.md` or from the person in the chat. Never invent one.
- If the brief or draft already holds a moment, use it.
- If there is none (standalone, no draft), mine for one. Ask the person to list a few
  plain moments from the last 7 days: where they were, who with, what changed, how it
  felt. Push back on any moment that arrives already shaped as a lesson. Pick the one
  with the most emotional voltage: the one they'd hesitate to tell at a dinner party.
- Inside the finish line, don't stop to mine. Work with the moment the writer skill used.

### Step M2: Tag PLACE
Write each element in one line, in the person's words. **If an element isn't there,
write "missing". Never fill it with something plausible.** A made-up cost or place breaks
the method: it stops being their moment.
- Standalone: ask for the missing elements with direct questions, and wait for the
  answer before writing if Cost is missing. Questions that work: "Who exactly was in the
  room?" "Where were you when it happened?" "What did it cost you, in money, time or
  pride?" "When was this, roughly?" "What did they say, word for word?"
- Inside the finish line: don't wait. Write the hooks the real elements support, and
  report what's missing in the one-line note ("A Cost element would unlock 2 more: what
  did this cost them?").
- Three or more missing: the moment isn't sharp enough. Say so and ask for another one.

### Step M3: Write the hidden pool (8 to 12)
Every candidate must pass all of these:
- **One paragraph, no line break inside. 1 or 2 sentences. 100 to 160 characters.**
- **At least 3 of the 5 elements, and Cost is one of them.**
- **One concrete physical detail** you could see, hear or touch (a car park at 7am, a
  spreadsheet with 212 rows, the 11 minute mark of a call). An abstract restatement
  doesn't count.
- **A moment, not a lesson or an opinion.** Test: could 1,000 other people write this
  line? Then it fails.
- **Tension within the first 2 lines,** and the resolution held back. If a hook explains
  the outcome or lands the lesson, cut that part and leave the gap open.
- **One reason leads.** One cause or detail, not three stacked.
- **People, not companies.** "A CFO pulled me aside" beats "a [sector] company".
- **Proof and Promo: the core topic is in sentence 1.** The thing the person sells, or
  the buyer's pain from `icp.md`.
- **Their words only.** No invented dialogue or emotion words they didn't use.
- **Banned:** a rhetorical question as the opener, "stop the scroll", and every phrase
  in the person's `## Never` list.
- **Rhythm:** lean, fat, lean. A short beat, a longer one that fills in the scene, a short
  one that lands it. Read it out loud: if it trips the tongue, it trips the eye.

### Step M4: Screen, judge, loop
Run Steps 4 to 7 of the loop below with `--floor moment`, and use the moment judge in
`references/hook-judge.md`. For each admitted hook, note the elements it uses and the one
doing the most work (usually Cost or Action, but name it).

### Common misses (name the one a hook trips, with the specific fix)
1. Names the lesson before the moment. Cut the lesson; drop the reader into the scene.
2. Sanitizes the cost. "A lot" becomes the real figure the person gave; "I felt
   overwhelmed" becomes what they actually did.
3. Blurs the location. One room or spot, not "at work".
4. Hides the era. A real timestamp, not "a while back".
5. Writes about people in general. One face, not a crowd.

Copy the structure, never the wording or facts. A fictional skeleton of the target shape:
"[Era: Monday, 11 minutes into a call], [Person: a client type] told me she almost
didn't [Action: book]. [Cost: the reason, in her words]." One face, one tension, no
resolution.

---

## Lead magnet mode (the `tofu` floor plus the trifecta)

Lines 1 and 2 follow every TOFU rule above (62 and 50 characters, no bold, a real loop).
The loop withholds what is inside the resource or what it does for the reader.

- **Line 1, the value claim:** the strongest real thing: a result, a number, a piece of
  news, or the resource's value. Real or a flagged [placeholder]. Never invented.
- **Line 2, the free promise:** for example "I'm giving it away for FREE ↓".
- **Line 3, the gate:** `Comment "KEYWORD" and I'll send it to you.` Exempt from the
  length limit, but keep it tight.
- **Keyword:** ALL CAPS, 1 word ideal and 2 at most, about 5 to 10 characters, topical
  (PLAYBOOK for a playbook, AUDIT for an audit), never generic (FREE, YES, ME, SEND) or a
  word people already type (LINKEDIN, POST, THANKS). If the person hasn't picked one,
  suggest 2 or 3 and use the first. Keep the same keyword across all 5 hooks.
- **Mechanics that fit:** Deep Dive / Cheat Sheet, Listicle Promise, Curated Resources,
  Old vs. New (a real launch), and Harsh Truths for a stat-led version.
- The 5 hooks vary lines 1 and 2. Screen each trifecta with
  `python3 references/check.py --hook "<line 1>\n<line 2>\n<line 3>" --floor tofu`.
- The resource must exist. If the person doesn't have the thing to send, say so and stop.

---

## Mode: judge and rewrite an EXISTING hook

Use when the person pastes a hook or a post and asks "is this hook strong?", "will this
land?" or "make this hook better."

The unit is hook plus rehook (line 1 through the fold, about lines 1 to 4), never line 1
alone. If given a full post, extract that block and judge only it. Score BLIND to likes
and follower counts: those are not hook quality, and hook signal only shows up within
one author's own posts, not across accounts.

1. Name the floor (tofu or moment) and the primary mechanic, or for a moment hook the
   PLACE elements present.
2. Run `python3 references/check.py --hook "<hook>" --floor <floor>`. Then apply the
   checklist in `references/hook-floor-check.md` (tofu) or the Step M3 checks (moment).
3. Score `hook_reach` 1 to 10 with the anchors in `references/hook-judge.md`. Below 4 is
   a FAIL. A 4 or 5 clears the floor but is too weak for new output: generated or
   rewritten hooks need **6 or more** to be shown. The buffer stops the skill returning
   hooks that technically pass but feel inert.
4. Grade `open_loop` PASS or FAIL. Privately complete: "After two lines, the reader
   still cannot state ______." The blank must name the family-specific withheld thing
   (argument: the proof or finding. teach: the mechanism or insight. list: the items or
   organizing insight. story: the cost, turning point or recovery). If the blank is vague
   ("what happens next", "more details", "how"), it fails.
5. Check promise and payoff: the body must deliver exactly what the hook withholds. A
   hook that creates curiosity the post never resolves is clickbait and fails.

Output:
```
Mechanic: <name>
Reach score: <n>/10  ->  PASS / FAIL
Why: <one line, in reach terms>
Weak spot: <lowest lever plus the fix, only if the score is under 7>
```

**Rewrite** (automatically when the hook FAILS, or on request): inventory the real
substance (a feeling, a scene, a stance, a number), pick the highest-reach mechanic that
substance genuinely supports (prefer status scene or emotional when a real feeling or
moment exists), write options in the person's voice, and run them through Steps 4 to 7
below until 5 pass. Recommend only a candidate that passes. If none pass, say so and don't
recommend a failed rewrite. Never invent a stat, name, quote or story to reach a
higher-reach mechanic. Rewrite only within what is true.

---

## The generate, judge, reject, regenerate loop

Moment mode replaces Steps 1 to 3 with Steps M1 to M3, then joins at Step 4.

### Step 1: Classify
Name the archetype and structure family. Have the family's withheld-thing rule from
`references/hook-floor-check.md` in front of you before writing any hook.

### Step 2: Inventory substance and mechanics
List only true assets from the brief, the post, or `story-bank.md`: number, scene,
quote, cost, contradiction, named source, countable payload. Keep only mechanics whose
slot tests those assets pass. Every selected mechanic must point to a real fact.

### Step 3: Write a hidden pool
Write 8 to 12 candidates across 2 to 4 supported mechanics. This is scratch work, never
shown. No candidate invents a fact, and every one meets line 1 up to 62 characters and
line 2 up to 50.

### Step 4: Self-screen every candidate
For each candidate, record privately:
- `hook_reach`: score plus a one-line reason. Generated hooks need 6 or more.
- `open_loop`: PASS or FAIL plus the exact withheld thing.
- `promise_payoff`: PASS or FAIL.
- `truth`: PASS or FAIL.
- `geometry`: PASS or FAIL.
- Moment floor only: `elements` (which of Person, Location, Action, Cost, Era, at least
  3 with Cost) and `moment_not_lesson` PASS or FAIL. For these hooks `open_loop` means
  the resolution is held back: name the withheld cost, turning point or outcome.

Run the deterministic checks for real, don't eyeball them. Screen every candidate with

```
python3 references/check.py --hook "<line 1>\n<line 2>" --floor <tofu|moment> --voice <path to voice.md>
```

(`\n` or a real line break separates lines; a moment hook is one line). Any FAIL means
reject. If code can't run, count characters line by line and check the floor by hand,
and say so. Then run `linkedin-anti-ai-pass` on the survivors. Any hard hit means reject.

If the post ships with a graphic, read its title: if the hook names the same
method or answer the graphic already shows, reject it, because the loop closes the
moment both are on screen.

Reject on ANY fail. Before a candidate survives, also apply:
- **No fake causality or intent.** Words like "lied", "learned to", "hid", "pretended"
  or "to get there" need direct support in the body. A wrong answer proves a wrong
  answer, not intent to deceive. A static failure doesn't prove anything learned or
  adapted.
- **Don't spend the turning point in the hook.** Compare each candidate with the body's
  pivot scene and punchline. A paraphrase of either is still giving it away.
- **Name the withheld thing precisely.** "What happens next", "the details" or "how"
  are not withheld things. Name the mechanism, cost, evidence, turning point, items or
  recovery.
- **Conflict is not automatically a loop.** A contradiction, defiance, or an
  unfinished-sounding sentence can still reveal the whole point. If the reader can
  narrate the payoff, reject it.

### Step 5: Independent admission review
Use `references/hook-judge.md`. It holds the judge prompt (reach anchors, open loop,
payoff, truth, style, clarity) and the protocol: 3 parallel fresh judges, shuffled order
and new neutral labels per judge, majority vote on gates, median reach of 6 or more, and
judge disagreement reported, not hidden.

Send the judge the post body, the archetype (or Proof, Perspective, Promo, Lead magnet),
the family rule or the moment rules, the audience from `icp.md`, and the anonymized
surviving hooks. The judge must not see your scores. Reject
any candidate the judge fails, scores under 6 on reach, or where you and the judge
disagree.

If subagents are available, use them as the judges. If they are not (for example in a
plain chat), run the judge prompt yourself as a separate pass, scoring only from the
prompt and the hooks, and label the output "self-judged, no independent judge was
available." Never call self-grading independent.

### Step 6: Loop until 5 pass (up to 3 attempts)
The target is exactly 5 admitted hooks (or the number the person asked for).
1. Count admitted hooks after Steps 4 and 5.
2. If fewer than 5, write a new hidden pool aimed at the gap. Use the rejection reasons
   ("names the method", "no withheld thing", "over 50 characters", "no Cost") as
   constraints, and favor supported mechanics not used yet so variety holds.
3. Run Steps 4 and 5 on the NEW candidates only. Admitted hooks stay admitted. Drop near
   duplicates (same mechanic and same withheld thing).
4. Stop at 5. At most 3 attempts (the first pool plus 2 refills).

Never pad. Never show a failed or borderline candidate to reach 5, and never show a list
that mixes passes and fails ("4 passed, 1 almost").

**If 3 attempts don't reach 5,** the material can't support more. Show the ones that
passed and say in one line what's missing and what it would unlock, for example: "A Cost
element would unlock 2 more: what did this cost them?" or "A real number would unlock a
number-led hook: how many?" Suggest adding the answer to `story-bank.md`.

### Step 7: Output only admitted hooks
Every displayed hook has passed check.py, truth, promise and payoff, the open loop (or
the moment checks) for its type, and the judge's bar.

---

## Output format

The same table every time, standalone or inside the finish line:

```
### 5 hooks (all pass the <tofu|moment> floor)
| # | Hook | Chars | Floor | Why it works |
|---|---|---|---|---|
| 1 | <line 1> / <line 2> | 41 / 37 | tofu | <mechanic, and what the loop withholds, in a few words> |
```

- Hook 1 is the strongest. The finish line opens the draft with it.
- Chars: line 1 / line 2 for the tofu floor (line 3 for a Lead magnet trifecta is shown
  but exempt). The single paragraph count for the moment floor.
- Why it works: the mechanic (TOFU) or the PLACE elements used and the one doing the most
  work (moment), in a few words.
- If fewer than 5 passed, the title says how many and the one-line "what's missing" note
  sits under the table.
- If Step 5 ran self-judged, add that one-line label under the table.

**Show more reasoning only if asked** ("explain your picks", "why these", "show your
work"): then add the archetype, the mechanics used and a recommendation tied to the
posting goal, for that turn only.

## The feedback loop

When this skill runs inside the finish line, the finish line does the capture (step 6).
Standalone: after the person reacts to the hooks (picks one, rejects some, says why), append one
dated line to the right section of `linkedin-brand/feedback.md` (`## Likes`, `## Rejects`
or `## Lessons`). Example: `2026-01-15: rejected question-led hooks, says they feel
needy.` If there is no writable folder (claude.ai chat), give them the line to paste into
their feedback.md.

---

## Hard rules (every hook must pass)

**Geometry (tofu floor):** line 1 up to 62 characters. Line 2 up to 50 characters. No
exceptions: a narrative hook that needs more room belongs to a Proof, Perspective or
Promo post and uses the moment floor instead.

**Geometry (moment floor):** one paragraph, no line break inside, 1 or 2 sentences, 100
to 160 characters (161 to 180 is a WARN, over 180 fails).

**The truth gate (non-negotiable):** every slot test above is a truth gate, not a style
note. Never fabricate a number, name, quote or contrast to force a mechanic. If the
substance inventory doesn't support a mechanic, drop it.

**Never import a number, price or stat that isn't in the brief, the post or
`story-bank.md`**, even flagged "verify before posting." A `[bracketed placeholder]` is
the only acceptable way to hold a slot open for a figure the person hasn't supplied.
Writing in a plausible number and flagging it afterwards is fabrication with a
disclaimer.

**Never present a swipe example's performance as the person's.** The outlier tiers in
the mechanic banks describe what that example did for someone else. They show a
mechanic is proven. They never mean the person's draft will do the same.

**Never justify a mechanic with only its highest outlier.** Each bank shows a low, mid
and high spread on purpose. Cite the spread.

---

## What NOT to do
- Offering hooks before naming the archetype. That defeats the point of this skill.
- Picking a mechanic because it has the biggest outlier, ignoring fit or substance.
- Forcing a mechanic whose slot test the topic can't pass (inventing a name, a number or
  a contrast).
- Writing all 5 hooks from 1 mechanic. Spread across 2 to 4 for real variety.
- Using the tofu floor on a Proof, Perspective or Promo post, or the moment floor on TOFU.
- Filling a missing PLACE element with something plausible.
- Copying a swipe example's wording or facts. Copy the structure only.
