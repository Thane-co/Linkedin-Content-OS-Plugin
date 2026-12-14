---
name: linkedin-mofu-edutainment
description: "Draft or rewrite an Edutainment post: a light middle-of-funnel Relate format (goal: make the reader relate to the person) that teaches one real lesson through a mock 'diagnosis'. It names a made-up disease for one bad habit the person's field keeps repeating, lists 3 to 5 escalating symptoms, names the motive behind it, and closes on how the person actually works (the immunity line), so it sells without selling. No CTA, no offer. Never invents a stat, client or result. Use when the person says 'write an edutainment post', 'diagnosis post', 'make up a disease for this', 'satirize a bad habit in my industry', 'funny teaching post', or 'MOFU edutainment'. Not for a real lived moment or opinion (that's linkedin-mofu-perspective), the person's own frameworks or fixes (linkedin-mofu-proof), a client result (linkedin-bofu-promo), an image meme (linkedin-tofu-meme) or a single deadpan line (linkedin-mofu-oneliner)."
---

# LinkedIn MOFU Edutainment

Write an Edutainment post in the person's voice. It is a light format under the MOFU Relate goal (the reader thinks "they think like me"), next to the full Relate post in `linkedin-mofu-perspective`. It teaches something useful without reading like a lesson: a made-up disease for one recognizable bad habit, playful medical symptoms, the real root cause, and the person's own standard as the cure.

- **Job:** the reader laughs, recognizes the habit, and thinks "I want to work with the person who thinks like this". Judge it on comments and shares.
- **Voice:** "I". The person is the doctor who spotted the outbreak.
- **The soft sell:** lives in the root cause and the immunity line. The disease is the wrong way of working. The immunity is the person's real method. Never a pitch, a DM keyword or a link.
- **Length:** short. About 500 to 900 characters.

**Writing rules:** apply `references/linkedin-writing-rules.md` (formatting, sound-human rules, mobile line geometry, truth rules). The TOFU hook limits there and in `references/hook-floor-check.md` do not apply here.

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

How each file feeds this post:
- `voice.md`: the opening exclamation, how far the humor goes, whether they swear, casing, emoji. Swear only if `voice.md` or `writing-samples.md` shows they do.
- `positioning.md`: the beliefs and hot takes. The habit being mocked is usually the opposite of one of them.
- `icp.md`: the buyer's own words for the habit, so readers recognize themselves or their peers.
- `story-bank.md`: real proof for the immunity line (how the person really works).
- `writing-samples.md`: rhythm when a post lands. Match it, never copy it.

---

## Use it when
- The audience keeps seeing the same frustrating habit and will recognize it instantly.
- The person wants to criticize a trend without a dry list of rules.
- There is a practical takeaway, and the person can name the better standard they actually follow.

**Don't use it** when the topic touches a serious illness, a vulnerable person, or anything where satire would feel cruel. Never mock a named real person or company. Diagnose the behavior, not the people.

## Step 1. Get the two inputs

Ask, one at a time, only for what's missing:
1. **The one habit** they are sick of. One behavior, not a whole industry.
2. **How they actually work instead.** This becomes the immunity line. It must be real.

## Step 2. Name the disease

Short and obvious enough to get in one read: a habit plus a medical ending (-itis, fever, syndrome, flu, blindness, decay). Test: if it needs explaining, it's dead. Pick a new one.

## Step 3. Write 3 to 5 symptoms

Each one is a playful label plus a very specific behavior the reader has seen.
- Concrete, not vague. "Bad content" is not a symptom. "[A specific action you could film, e.g. sending the same proposal to every lead]" is.
- Escalate: mildly annoying first, the most damaging or absurd last.
- Every symptom is a real pattern the person has seen. No invented stats.

## Step 4. Root cause, then immunity

- **Root cause:** "mostly found in people who [the motive]". Name a motive (speed, status, attention, shortcuts), never blame a person.
- **Immunity:** how the person works, in one or two lines. A way of working, not a value. "I care about quality" is swappable. "[What the person really does, step by step]" is theirs. If they haven't told you, leave a [PLACEHOLDER] and ask.
- Close on the immunity line, or one short question that invites their own symptoms. Never both a question and a pitch.

## Step 5. Pick a template, then self-check

Pick from the bank below. Don't repeat the template from the last post (check `feedback.md`). Then confirm:
- disease name is instant
- 3 to 5 symptoms, each specific, escalating
- root cause names a motive
- immunity line is a real way of working
- no CTA, no offer, no link, no hashtags
- nothing in `voice.md` > `## Never`, no dashes in sentences

## Finish line (automatic, every draft)

Run `references/finish-line.md` with stage = mofu and type = edutainment.
Don't ask first. Don't show the draft before it is done.

How the finish line applies to this type:
- **check.py:** run with `--type perspective`. Its rules fit: no DM keyword, no selling CTA, one statement or one question at the end, moment-floor length on the opening paragraph.
- **Hooks:** the hook is the opening paragraph ("[exclamation], I've diagnosed..."). Check each of the 5 with `--floor moment`. Keep it to 1 or 2 sentences, 100 to 160 characters, one paragraph. Skip the moment judgment (Person, Location, Action, Cost, Era). Judge instead: the field is named, the disease name is instant, and the line could only come from someone in this field.
- **Grader:** grade with the Perspective rubric, but skip the rows for a lived moment, Cost in the hook, and the Moment, Real Block and Callback beats of the Story Spine. Grade the five checks in Step 5 in their place.

When you log feedback, include the template used (T1 to T3).

---

## Template bank

Fixed words are literal starting points. Brackets say what goes there. `voice.md` overrides any fixed word that doesn't sound like the person. Copy the structure, never invent the facts.

### T1. The outbreak

> [Exclamation from voice.md], I've diagnosed a massive outbreak in [the person's field or platform]: [disease name]. Symptoms include:
>
> - [Symptom label]: [a recognizable, mildly annoying habit].
> - [Symptom label]: [a second habit people see all the time].
> - [Symptom label]: [a lazy shortcut or cliche].
> - [Symptom label]: [the most damaging or absurd version].
>
> It's spreading [fast / everywhere], highly contagious, and mostly found in people [the motive behind it].
>
> The good news? I'm immune, because [how the person really works, one line].

- **Needs:** one habit, 3 to 5 real symptoms, and a real working method for the immunity line.
- **Why it works:** the outbreak frame is instantly funny, the escalation keeps people reading, and the immunity line shows the person's standard without pitching.

### T2. The cure is boring

> I've diagnosed a growing condition in [the field]: [disease name].
>
> Symptoms include:
> [3 to 5 symptom lines, same format as T1].
>
> It mostly affects [who, by role] who confuse [the shortcut] with [the real thing].
>
> The cure is less glamorous: [the person's method in 3 short steps, comma separated].
>
> What [habit] do you wish would disappear from your feed?

- **Needs:** a method the reader can apply, so the cure doubles as the lesson.
- **Why it works:** "less glamorous" undercuts the hype the symptoms mocked. The closing question pulls in the reader's own symptoms as comments.

### T3. The patient file

> Patient: [the buyer type from icp.md].
> Presenting complaint: "[what they say is wrong, in the buyer's own words]."
>
> Symptoms observed:
> [3 to 4 symptom lines, escalating].
>
> Diagnosis: [disease name]. Cause: [the motive or the wrong belief].
> Prescription: [what the person does instead, one or two lines].
> Prognosis: [the outcome, stated plainly, no invented numbers].

- **Needs:** the buyer's real words for the complaint (from `icp.md` or the person). Without them, use T1.
- **Why it works:** a chart format puts the reader in the patient's chair, and the prescription is the person's method in disguise.

---

## What NOT to do
- A disease name that needs a second sentence to explain it.
- Vague symptoms, or all symptoms at the same intensity.
- Mocking a real named person, a serious illness or a vulnerable group.
- A values statement as the immunity line instead of a way of working.
- Inventing a stat, client, result or method the person doesn't use.
- Any selling: no DM keyword, no offer, no link, no "book a call".
- Explaining the joke after the close.
