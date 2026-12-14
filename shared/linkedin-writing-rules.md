# LinkedIn writing rules

The shared craft rules for every LinkedIn post this kit writes. The archetype skill holds
the skeleton for its post type; this file holds what applies to all of them. Where a rule
depends on how the person writes, it says "per the person's voice.md" and their
`linkedin-brand/` files win.

The person's brand profile lives in `linkedin-brand/`: `profile.md`, `voice.md`, `icp.md`,
`positioning.md`, `story-bank.md`, `writing-samples.md`, `feedback.md`.

---

## The draft, check, rewrite loop (mandatory)

Every skill that drafts a post follows this loop, not a single-shot draft:

1. **Write the draft.**
2. **Check the hook against `hook-floor-check.md`.** Find the strongest hook option for
   this draft's real substance, using the archetype's own hook rules.
3. **Rewrite the draft around that hook.**
4. **Check the full draft against every other condition:** the archetype's own hard rules
   (length, structure, footer), the body checks in `hook-floor-check.md` (reading level at
   grade 8 or below, one point, no filler), and this file (formatting, humor budget, truth
   and authorship).
5. **If anything fails, rewrite and re-run step 4.**

**Budget: 3 rewrite loops per post.** Stop as soon as every check passes. If a check
still fails after 3 loops, stop, show the draft, name the failing check, and say what
would close the gap (a missing specific, a sharper stance, more concrete substance).
Never silently ship a draft that fails a check, and never loop forever.

Then, before showing the draft:
1. Run `linkedin-anti-ai-pass` on the draft and fix every hard hit.
2. Run `linkedin-post-grader` on the result. Fix every failed check and grade again, up
   to 3 rounds. If a subagent is available, have it grade blind (it sees only the draft
   and the rules, not your reasoning).
3. Show the person the final draft, the hook options and the grader's table, in the chat.

---

## The funnel split

- **TOFU (reach):** broad, scroll-stopping, save-and-reshare posts for strangers who
  have never heard of the person. Contrarian takes, explainers, how-tos, resource lists,
  surprising numbers, relatable mirrors, memes, and breakdowns of someone ELSE's news. A
  universal point, or a distillation of a real external event.
- **MOFU (trust):** the person's own lived experience. Failure arcs, lessons learned,
  their own milestones ("I just launched X"). Always about them specifically.
- **BOFU (convert):** something is offered. A resource for a comment, a service, a
  client result, a direct ask.

This kit covers top-of-funnel posts. For a personal story, opinion or offer post, say so
and the orchestrator will suggest the closest TOFU angle.

**The person's own news is not TOFU.** A big company announcing its launch can work as
reach because strangers learn about the world. When an individual announces something
they did, a stranger learns about that person, which is personal content however small
the update. Never route "I just did/shipped/finished X" into a TOFU archetype as news.

**Personality is allowed on TOFU.** Humor and texture (per the person's voice.md) season
TOFU posts too. What separates TOFU from a story post is scope and structure: TOFU makes
a universal point for strangers; a story post tells a specific story with a cost and a
turning point. Don't smuggle a story arc into a TOFU post to add personality.

---

## Formatting

- **One sentence per line.** Heavy white space. Almost every line stands alone.
- **Bold unicode** (mathematical bold characters) is allowed for section headers and key
  phrases, only if the person's voice.md uses it. **Never in the hook.**
- **List markers:** numbered emoji (1️⃣ 2️⃣ 3️⃣) or "1/" for steps, ↳ for sub-points, → or •
  for short lists. Use whichever the person's voice.md or writing-samples.md show; keep
  one style per post.
- **`---` divider** before the footer.
- **Spelling:** US or UK, per `profile.md`. Never mix them in one post.
- **No em or en dashes.** Use commas, full stops, colons or parentheses.

## Hook rules (hard limits)

- **Line 1: 62 characters or fewer. Line 2: 50 characters or fewer.** Count both, every
  time, including spaces and emoji.
- No bold or italics in the hook.
- **Two-part test:** line 1 stops the scroll (a contradiction, a number, a name, a claim);
  line 2 opens a curiosity gap the reader can't close without clicking "see more".
- **One reading only:** every "this", "most", "they" and "it" points at one thing.
- **Promise = payoff:** the body delivers exactly what the hook opens, no more, no less.

## Hook floor-check

After the hard limits above, run the hook through `hook-floor-check.md` before
finalizing. It is a structural finding from the general LinkedIn corpus, not a voice
rule: a real unresolved loop, concrete over abstract language, and the register the
archetype needs. It is a quality floor against wasted execution, not a virality predictor.

---

## Footer and CTA

```
[one engagement question tied to the post's point]

---
♻️ Repost if [your network needs this]
➕ Follow [name from profile.md] for more [topic from positioning.md]
```

- Fill the name and topic from `profile.md` and `positioning.md`. Never leave them generic.
- **Links come only from `profile.md`.** Default TOFU close is the soft repost and follow
  with no link. If the person's posting goal in `profile.md` calls for one (newsletter
  growth, bookings), add ONE line with ONE link from their profile.md links, for example
  "📬 [newsletter name]: [newsletter link from profile.md]". Never invent a URL, never
  guess one, and never add more than one link.
- **No lead-magnet mechanics on a TOFU post.** No "Comment [WORD] and I'll DM you", no
  "FREE ↓", no Follow/Like/Repost/Subscribe stack. That is an offer post, outside this kit.
- If `profile.md` says the person posts while employed by someone else, offer the line:
  "Opinions expressed are my own and do not represent the views of my employer."

## Signature moves

The person's own signature moves live in their voice.md and writing-samples.md. Draw from
those first. General patterns that work for most people:

- **The two-line punch closer:** a short claim, then its flip, as two full clauses.
- **"X doesn't fix Y. It scales it."**
- **"Stop asking X. Start asking Y."** to end an explainer.
- **"Most [people] don't have an [X] problem. They have a [Y] problem."**
- **Credit the source:** name the diagram author or list curator when a visual or list
  isn't the person's.

Use one or two per post, never all of them. Each of these counts as a structural move,
so `linkedin-anti-ai-pass` allows only one per post. Overusing them makes posts feel
templated.

## Credibility beat: one line, before the meat

Every TOFU post carries ONE flat, factual authority line before the breakdown, list or
proof begins. Not a story, not a joke, just an anchor that the author isn't theorizing.

- Take it from the `## Canonical facts` block in `story-bank.md` (a result, a number, a
  role, a thing they built). Place it in the bridge, right after the hook.
- Rotate: don't use the same fact in two posts in a row (check `feedback.md` and recent
  posts if you have them).
- If the archetype's skeleton already has a builder line ("I've been doing X for N
  years"), that counts. Don't stack a second.
- **Skip it when redundant:** if the hook already borrows outside authority (a named
  institution or source), a personal line competes with it. One authority anchor per post.
- If story-bank.md has nothing that fits, leave `[credibility line: which fact?]` and ask.

---

## Humor and personality

The humor style, the phrases and the register are per the person's voice.md. If voice.md
says they don't use humor, don't add it. The rules that apply to everyone:

- **At most 2 humor beats per post.** The argument, topic or list always leads. Humor
  seasons; it never becomes the point.
- **Self-deprecating, never at the reader.** Jokes punch at the author or at a universal
  "we all do this", never at the person reading.
- Never write the laugh (no "lol", "haha", 😂) and never announce it ("here's a funny
  thing").
- Never make the substance the joke. The claim, the proof and the list stay real.
- Drop humor entirely on hard news or serious topics.
- A one-line confession that the author fell for the same trap is fine on TOFU. If it
  needs a second sentence to land, it is turning into a story post. Cut it back to one line.

---

## Sound human

- **Grade 7 to 8 reading level, always.** No unexplained jargon or acronyms. Swap the
  term for plain words or explain it in the same line. Test: would a smart 13-year-old
  follow every sentence? Product names that ARE the subject can stay, but say plainly
  what they do.
- **No AI-tell vocabulary.** delve, leverage, unlock, elevate, empower, foster,
  facilitate, streamline, seamless, robust, transformative, innovative, cutting-edge,
  tapestry, myriad, plethora, "in the digital landscape", filler transitions (Furthermore,
  Moreover, Additionally) and filler adverbs (ultimately, essentially, fundamentally).
  `linkedin-anti-ai-pass` holds the full list, plus the person's own `## Never` phrases
  from voice.md.
- **Break symmetry.** Vary sentence length hard. Uneven list items. At least one
  asymmetric move per post.
- **Shift register at least once.** A plain, dry line next to a real claim.
- **Specificity is the main gate.** At least 2 details only the author could have
  supplied, taken from story-bank.md or from the person directly. If the draft can't clear
  the bar, ask for the missing specific. Never invent one.
- **No cryptic fragments.** Punch closers are fine because they are full clauses.
- **Show, don't tell.** Concrete beats abstract.
- **Run `linkedin-anti-ai-pass` on every draft before showing it.** Hard-banned words and
  phrases always fail. The structural move budget is 1 per post, and the archetype's hook
  move counts as that one.

---

## Mobile line geometry

- One clause per line. At most 3 lines before a blank line.
- About 7 words or 40 characters per line. Sentences rarely over 20 words.
- About a third of lines blank. Vary line length for rhythm.
- **List caps:** at most 5 main items and 3 sub-points each on most archetypes. The
  resource list is the one exception (5 to 13 items, because the value IS the volume).

## Length targets

- **TOFU default: 1,800 to 2,400 characters.** Under 1,500 fails the length check. A
  short draft has almost always cut the proof or the specifics, not the filler.
- If an archetype skill sets its own target (a meme or a short mirror, for example), the
  archetype's number wins.

## Truth and authorship (non-negotiable)

- **External facts must be real and sourced.** Never invent a stat, a launch, a study, a
  course count or a quote. If you can't verify it, leave `[source needed]`.
- **Credit diagram authors and list curators** when a visual or list isn't the person's.
- **Never overstate what the person has done.** Claims about clients, launches and
  results must match `story-bank.md` and `profile.md` exactly. If it's not there, it
  didn't happen as far as the post is concerned.
- **Never fabricate the person's numbers** (followers, revenue, hours, results). Use the
  figures in `story-bank.md`'s `## Canonical facts`, never an older or rounded-up figure.
  If a number is missing, leave a `[placeholder]` and flag it.
- **Audience size** goes in a post only if `profile.md` says the person wants it used.

---

## What not to do

- Fabricating a stat, a launch, a client, a quote or a number.
- AI-tell vocabulary, long prose blocks, or bold unicode in the hook.
- Over-templating: cramming several signature moves into one post.
- Skipping `linkedin-anti-ai-pass` or `linkedin-post-grader` before showing a draft.
- Blurring TOFU and story posts: a universal point dressed as a personal story, or a real
  story flattened into a generic listicle.
- A lead-magnet comment gate on a TOFU post.
- Humor aimed at the reader.
- Any link that isn't in `profile.md`.
- Ignoring `feedback.md`. Its Rejects and Lessons beat your defaults.
