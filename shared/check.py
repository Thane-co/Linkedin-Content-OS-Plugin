#!/usr/bin/env python3
"""
check.py: mechanical checks for a LinkedIn hook or a full LinkedIn draft.
Plain Python 3, standard library only, no installs.

It catches what code can catch reliably: hook geometry, banned words and phrases,
dashes, bold in the hook, CTA count and shape per post type, links, placeholders,
reading level. Judgment (is it a real moment, is the cost felt, is there one point)
stays with linkedin-post-grader and linkedin-hook-writer.

Usage (from the skill folder):
  python3 references/check.py --hook "<hook>" --floor tofu|moment [--voice voice.md]
  python3 references/check.py <draft.txt> --type <type> [--voice voice.md]
    types: tofu, proof, perspective, promo, lead-magnet, oneliner, and the aliases
    edutainment (= perspective), roast-offer (= lead-magnet), how-i-work (= proof, kept for
    old drafts; the skill is retired)
  python3 references/check.py - --type proof < draft.txt        (draft from stdin)

Hooks with more than one line: pass real line breaks, or write \\n between lines.

Hook floors:
  tofu    line 1 up to 62 characters, line 2 up to 50, no bold or italics in the hook.
          Used for every TOFU type and for lead-magnet (whose line 3, the Comment
          CTA, is exempt from the length limits).
  moment  one paragraph with no line break inside, 1 or 2 sentences, 100 to 160
          characters is the target, 161 to 180 WARN, over 180 FAIL. Used for proof,
          perspective and promo.
  oneliner  (draft only) the whole post is the hook: up to 2 lines, 140 characters is
          the target, 141 to 220 WARN, over 220 FAIL. No CTA, link, hashtag or bold.

--voice voice.md reads two sections of the person's voice file:
  "## Never"    quoted phrases are FAILs. On each line only quotes that come before
                "instead", "rather", "use", "say", "try", "prefer" or an arrow count, so
                `- "utilize" (say "use" instead)` bans "utilize" and not "use".
  "## Allowed"  quoted words the person really uses. They are exempt from the built-in
                word and phrase lists below.

Output: a markdown table of FAIL / WARN / PASS rows, then a one-line summary.
Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = a file could not be read.
"""
import argparse
import re
import sys

TOFU_L1, TOFU_L2 = 62, 50          # characters, hard limits
MOMENT_OK, MOMENT_MAX = 160, 180   # characters: target ceiling, hard ceiling
MOMENT_MIN = 100                   # below this, the moment usually lacks an element
TOFU_MIN_CHARS = 1500              # TOFU length floor (an archetype may set its own)
MOMENT_TYPES = ("proof", "perspective", "promo")
ONELINER_OK, ONELINER_MAX = 140, 220   # characters for the whole one-liner post
# Newer post types reuse the checks of the closest base type.
ALIASES = {"edutainment": "perspective", "how-i-work": "proof", "roast-offer": "lead-magnet"}
ALL_TYPES = ("tofu",) + MOMENT_TYPES + ("lead-magnet", "oneliner") + tuple(ALIASES)

# ---- built-in word and phrase lists (generic, anyone's LinkedIn) ---------------
# (regex, label). Matched case-insensitively. Exempt if the label's word is Allowed.
AI_WORDS = [
    "delve", "leverage", "unlock", "elevate", "empower", "foster", "facilitate",
    "streamline", "seamless", "robust", "transformative", "innovative",
    "cutting-edge", "tapestry", "myriad", "plethora", "synergy", "game-changer",
    "ultimately", "essentially", "fundamentally",
]
AI_PHRASES = [
    "in the digital landscape", "here's the thing", "the kicker", "move the needle",
    "stop the scroll", "let's dive in", "at the end of the day",
]
SENTENCE_START_FILLER = ["furthermore", "moreover", "additionally"]

# Structural tells: FAIL on proof/perspective/promo, WARN on TOFU types (where the
# anti-AI pass allows one structural move per post if real specifics sit behind it).
STRUCTURES = [
    (r"\b(that|it)'?s not [^.\n]{1,60}[,.;:]\s*(that|it)'?s\b", '"That\'s not X, that\'s Y"'),
    (r"\bno [\w-]+, no [\w-]+,? (just|only)\b", '"no X, no Y, just Z"'),
]
MOMENT_ONLY_FAILS = [
    (r"\bmost people think\b", '"Most people think X" (a lesson, not a moment)'),
    (r"\breach out\b", "CTA non-ask: reach out"),
    (r"\blet's talk\b", "CTA non-ask: let's talk"),
    (r"\bi'd love to chat\b", "CTA non-ask: I'd love to chat"),
    (r"\bthis is what i do\b", "CTA non-ask: this is what I do"),
    (r"\bcomment below\b", 'comment-bait CTA (nobody asks for help in public; use "DM me KEYWORD")'),
]
SCAFFOLDING = [
    (r"\bthis is that\b", 'scaffolding line: "This is that."'),
    (r"\bhere's what (she|he|they|i|we) (discovered|learned|found)\b", "scaffolding line: here's what X discovered"),
]

# Calls to action, by kind. Counted as distinct kinds, so one CTA said twice is one.
CTA_KINDS = {
    "dm": r"\b(dm me|send me a (dm|message)|message me)\b",
    "comment": r"\bcomment\s+(below|[\"'\[]|[A-Z]{2,}\b)",
    "link": r"\b(link (is )?in (the )?(comments|first comment)|visit my (website|site)|click the link)\b",
    "book": r"\b(book (a call|time|a slot|a spot)|grab (a|your) (spot|seat))\b",
    "signup": r"\b(sign up|register (here|now|today)|apply (here|now|today|by))\b",
}
SELLING_KINDS = ("link", "book", "signup")
URGENCY = (r"\b(\d+\s+(spots?|seats?|places?|clients?)|spots?|seats?|deadline|closes?|"
           r"until|by (monday|tuesday|wednesday|thursday|friday|saturday|sunday)|"
           r"january|february|march|april|may|june|july|august|september|october|"
           r"november|december|this week|next week|today|tomorrow|left|last chance|"
           r"price goes up|ends)\b")
GENERIC_KEYWORDS = {"FREE", "YES", "ME", "SEND", "LINKEDIN", "POST", "THANKS", "INFO", "DM"}

OPINION_OPENERS = r"^\s*(most people|everyone|here's|i think|i believe|in today's|the secret|the truth|the best|you need|stop)\b"
BOLD_RE = re.compile("[\U0001D400-\U0001D7FF]|\\*\\*[^*\n]+\\*\\*|__[^_\n]+__")
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⬀-⯿]")
DASHES = ("\u2014", "\u2013")


def _norm(s):
    """Curly quotes and apostrophes to straight ones, so don't == don’t."""
    return (s.replace("’", "'").replace("‘", "'")
             .replace("“", '"').replace("”", '"'))


def _phrase_regex(phrase):
    parts = [re.escape(p) for p in _norm(phrase).split()]
    body = r"\s+".join(parts)
    start = r"\b" if re.match(r"\w", phrase) else ""
    end = r"\b" if re.search(r"\w$", phrase) else ""
    return re.compile(start + body + end, re.I)


# ---- voice.md parsing (same rules as linkedin-anti-ai-pass/scripts/lint.py) ----
QUOTE_PATTERNS = [
    r'"([^"\n]+)"',
    r"“([^”\n]+)”",
    r"‘([^’\n]+)’",
    r"`([^`\n]+)`",
]
ALT_MARKER = re.compile(r"\b(?:instead|rather|use|say|try|prefer)\b|->|=>|→", re.I)


def _section_lines(path, heading_re):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    in_section, found, out = False, False, []
    for line in lines:
        if re.match(r"^##\s", line):
            if in_section:
                break
            if re.match(heading_re, line, re.I):
                in_section = found = True
            continue
        if in_section:
            out.append(line)
    return out, found


def _quoted(line):
    found = []
    for pat in QUOTE_PATTERNS:
        for m in re.finditer(pat, line):
            found.append((m.start(), m.group(1)))
    return [q for _, q in sorted(found)]


def _clean_phrases(raw):
    out = []
    for p in raw:
        p = p.strip().strip(".,;:!?").strip()
        if p and p.lower() not in (x.lower() for x in out):
            out.append(p)
    return out


def voice_never_phrases(path):
    lines, found = _section_lines(path, r"^##\s+never\b")
    raw = []
    for line in lines:
        m = ALT_MARKER.search(line)
        raw += _quoted(line[:m.start()] if m else line)
    return _clean_phrases(raw), found


def voice_allowed_phrases(path):
    lines, found = _section_lines(path, r"^##\s+(?:always\s+)?allowed\b")
    raw = []
    for line in lines:
        raw += _quoted(line)
    return [p.lower() for p in _clean_phrases(raw)], found


# ---- helpers --------------------------------------------------------------------
def sentences(s):
    return [x for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x.strip()]


def nonblank_lines(text):
    return [l.rstrip() for l in text.splitlines() if l.strip()]


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]


def body_before_footer(text):
    """Text above the first '---' divider line (the footer sits below it)."""
    parts = re.split(r"(?m)^\s*-{3,}\s*$", text, maxsplit=1)
    return parts[0]


def comment_cta(line):
    """Return the keyword if the line is a Comment KEYWORD CTA, else None."""
    m = re.search(r"\bcomment\s+\"?([A-Za-z][A-Za-z0-9 ]{0,24}?)\"?(?=\s+(and|below|for|to|&)\b|[\s.,!]*$|\")",
                  _norm(line), re.I)
    return m.group(1).strip() if m else None


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee", "ye")) and n > 1:
        n -= 1
    return max(n, 1)


def fk_grade(text):
    """Flesch-Kincaid grade. Each line counts as a sentence end, as LinkedIn reads."""
    clean = re.sub(r"https?://\S+", " ", body_before_footer(text))
    clean = EMOJI.sub(" ", clean)
    units = []
    for line in clean.splitlines():
        units += [s for s in re.split(r"[.!?]+", line) if re.search(r"[A-Za-z]", s)]
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", clean)
    if not units or len(words) < 30:
        return None
    syl = sum(syllables(w) for w in words)
    return 0.39 * (len(words) / len(units)) + 11.8 * (syl / len(words)) - 15.59


# ---- checks ---------------------------------------------------------------------
class Rows:
    def __init__(self):
        self.rows = []

    def add(self, level, check, detail):
        self.rows.append((level, check, str(detail).replace("|", "/").replace("\n", " ")))


def hook_tofu(r, hook_lines, lead_magnet=False):
    if not hook_lines:
        r.add("FAIL", "Hook: present", "no hook text found")
        return
    l1 = hook_lines[0]
    l2 = hook_lines[1] if len(hook_lines) > 1 else ""
    n1, n2 = len(l1), len(l2)
    r.add("PASS" if n1 <= TOFU_L1 else "FAIL", f"Hook line 1 (<= {TOFU_L1} chars)", f"{n1} chars: {l1[:70]}")
    if l2:
        # On a lead magnet, line 2 may itself be the Comment CTA: exempt.
        if lead_magnet and comment_cta(l2):
            r.add("PASS", "Hook line 2 (Comment CTA, exempt from length)", f"{n2} chars")
        else:
            r.add("PASS" if n2 <= TOFU_L2 else "FAIL", f"Hook line 2 (<= {TOFU_L2} chars)", f"{n2} chars: {l2[:60]}")
    else:
        r.add("WARN", "Hook line 2", "only one line; line 2 usually opens the curiosity gap")
    hook_text = "\n".join(hook_lines[:2])
    if BOLD_RE.search(hook_text):
        r.add("FAIL", "Hook: no bold or italics", "bold or italic characters in lines 1 to 2")
    else:
        r.add("PASS", "Hook: no bold or italics", "none")
    if l1.rstrip().endswith("?"):
        r.add("WARN", "Hook: question lead", "question_lead is a gamble (about 20% high tier, 27% low tier)")
    if lead_magnet and len(hook_lines) > 2:
        l3 = hook_lines[2]
        if comment_cta(l3):
            r.add("PASS", "Hook line 3 (Comment CTA, exempt from length)", f"{len(l3)} chars")


def hook_moment(r, hook):
    h = hook.strip()
    if not h:
        r.add("FAIL", "Hook: present", "no hook text found")
        return
    if "\n" in h:
        r.add("FAIL", "Hook: one paragraph, no line break inside", "the hook spans several lines")
    else:
        r.add("PASS", "Hook: one paragraph, no line break inside", "one paragraph")
    flat = re.sub(r"\s*\n\s*", " ", h)
    n = len(flat)
    if n > MOMENT_MAX:
        lvl = "FAIL"
    elif n > MOMENT_OK:
        lvl = "WARN"
    elif n < MOMENT_MIN:
        lvl = "WARN"
    else:
        lvl = "PASS"
    note = f"{n} chars" + (" (short: check it holds 3 of Person, Location, Action, Cost, Era)" if n < MOMENT_MIN else "")
    r.add(lvl, f"Hook length ({MOMENT_MIN} to {MOMENT_OK}, max {MOMENT_MAX})", note)
    ns = len(sentences(flat))
    r.add("PASS" if ns <= 2 else ("WARN" if ns == 3 else "FAIL"), "Hook: 1 or 2 sentences", f"{ns} sentences")
    first = sentences(flat)[0] if ns else flat
    if first.rstrip().endswith("?"):
        r.add("FAIL", "Hook: no rhetorical question opener", first[:70])
    if re.match(OPINION_OPENERS, _norm(flat), re.I):
        r.add("WARN", "Hook opens on an opinion or lesson, not a moment", flat[:60])
    if BOLD_RE.search(h):
        r.add("FAIL", "Hook: no bold or italics", "bold or italic characters in the hook")


def word_checks(r, text, ptype, allowed, never):
    low = _norm(text)
    allowed = set(allowed or [])
    hits = []
    for w in AI_WORDS:
        if w in allowed:
            continue
        n = len(re.findall(r"\b" + re.escape(w) + r"\b", low, re.I))
        if n:
            hits.append(f"{w} x{n}")
    for p in AI_PHRASES:
        if p in allowed:
            continue
        n = len(_phrase_regex(p).findall(low))
        if n:
            hits.append(f"{p} x{n}")
    for w in SENTENCE_START_FILLER:
        if w in allowed:
            continue
        n = len(re.findall(r"(?:^|[.!?]\s+|\n\s*)" + w + r"\b", low, re.I))
        if n:
            hits.append(f"{w} (filler transition) x{n}")
    r.add("FAIL" if hits else "PASS", "AI-tell words and phrases", "; ".join(hits) if hits else "none")

    if never is not None:
        vh = [p for p in never if _phrase_regex(p).search(low)]
        r.add("FAIL" if vh else "PASS", "voice.md Never phrases",
              ", ".join(f'"{p}"' for p in vh) if vh else f"none of {len(never)} found")

    struct_level = "FAIL" if ptype in MOMENT_TYPES else "WARN"
    for rx, label in STRUCTURES:
        n = len(re.findall(rx, low, re.I))
        if n:
            note = f"{n}x" + ("" if struct_level == "FAIL" else " (one structural move allowed if real specifics sit behind it)")
            r.add(struct_level, f"Structural tell: {label}", note)
    for rx, label in SCAFFOLDING:
        n = len(re.findall(rx, low, re.I))
        if n:
            r.add("FAIL", label, f"{n}x")
    if ptype in MOMENT_TYPES:
        for rx, label in MOMENT_ONLY_FAILS:
            n = len(re.findall(rx, low, re.I))
            if n:
                r.add("FAIL", label, f"{n}x")


def dash_bold_checks(r, text):
    found = False
    for i, line in enumerate(text.splitlines(), 1):
        if any(d in line for d in DASHES):
            r.add("FAIL", "No em or en dashes", f"line {i}: {line.strip()[:50]}")
            found = True
    if not found:
        r.add("PASS", "No em or en dashes", "none")
    for i, line in enumerate(text.splitlines(), 1):
        if re.search(r"\*\*\w+\*\*", line):
            r.add("FAIL", "Bold on one word", f"line {i}: {line.strip()[:50]}")


def cta_kinds(text):
    t = _norm(text)
    kinds = set()
    for k, rx in CTA_KINDS.items():
        flags = 0 if k == "comment" else re.I
        if k == "comment":
            if re.search(r"\b[Cc]omment\s+(below|[\"'\[]|[A-Z]{2,}\b)", t):
                kinds.add(k)
        elif re.search(rx, t, flags):
            kinds.add(k)
    return kinds


def type_checks(r, text, ptype, min_chars):
    low = _norm(text).lower()
    kinds = cta_kinds(text)
    n_chars = len(text.strip())

    if ptype == "tofu":
        lim = TOFU_MIN_CHARS if min_chars is None else min_chars
        if n_chars < lim:
            r.add("FAIL", f"Length (TOFU floor {lim} chars)", f"{n_chars} chars. Pass --min-chars if the archetype sets a shorter target")
        elif n_chars > 2400:
            r.add("WARN", "Length (TOFU target 1,800 to 2,400)", f"{n_chars} chars")
        else:
            r.add("PASS", "Length", f"{n_chars} chars")
        gate = [l for l in nonblank_lines(text) if comment_cta(l) and re.search(r"[A-Z]{2,}", l)]
        if gate or re.search(r"\bfree\s*↓", low) or re.search(r"\bcomment\b[^.\n]{0,40}\b(i'll|i will) (send|dm)", low):
            r.add("FAIL", "TOFU: no lead-magnet comment gate", "Comment KEYWORD / FREE gate belongs on a lead-magnet post")
        if not re.search(r"(?m)^\s*-{3,}\s*$", text):
            r.add("WARN", "Footer divider", "no --- line before the footer")
        links = re.findall(r"https?://\S+", text)
        if len(links) > 1:
            r.add("FAIL", "At most one link (from profile.md)", f"{len(links)} links")

    if ptype in MOMENT_TYPES:
        # MOFU (perspective = relate, proof = trust) ends with a statement or one easy question.
        # No door of any kind: the door is what makes a post BOFU.
        if ptype in ("perspective", "proof"):
            label = "Relate post (Perspective)" if ptype == "perspective" else "Trust post (Proof)"
            if kinds:
                r.add("FAIL", f"{label}: no door", f"found {', '.join(sorted(kinds))}. A door makes it BOFU: route to linkedin-bofu-promo")
            last = paragraphs(body_before_footer(text))
            q = last[-1].count("?") if last else 0
            if q > 1:
                r.add("FAIL", f"{label}: ends with one statement or one question", f"{q} questions in the last paragraph")
        if len(kinds) > 1:
            r.add("FAIL", "Exactly one CTA", f"{len(kinds)} different calls to action: {', '.join(sorted(kinds))}")
        if ptype == "proof" and re.search(r"\b(my|our|a) client\b", low):
            r.add("WARN", "Client in a Trust post", "a client's result is selling: it belongs in linkedin-bofu-promo (open with a result). A Trust post is the person's own work")
        if ptype == "promo":
            if not kinds:
                r.add("FAIL", "Offer post (Promo): exactly one door", "no door found. Without one it is still a MOFU post")
            if not re.search(URGENCY, low):
                r.add("WARN", "Promo: urgency signal", "no date, spots or deadline found. Urgency must be real, never invented")
            if n_chars < 900:
                r.add("WARN", "Promo: depth", f"{n_chars} chars. A thin promo reads as an ad")
        lines = nonblank_lines(text)
        if lines:
            solo = sum(1 for l in lines if len(sentences(l)) == 1 and len(l) < 70
                       and not re.match(r"^\s*([-•*→]|/\d|\d+[.)/])", l))
            if solo / len(lines) > 0.6 and len(lines) > 8:
                r.add("WARN", "Staccato (one short sentence per line)", f"{solo} of {len(lines)} lines")
        e = len(EMOJI.findall(text))
        if e > 3:
            r.add("WARN", "Emoji overload", f"{e} emoji")
        if re.search(r"https?://", text):
            r.add("WARN", "External link in the body", "a DM door usually works better on BOFU; MOFU needs no link")

    if ptype == "lead-magnet":
        lines = nonblank_lines(text)
        gates = [(i, comment_cta(l)) for i, l in enumerate(lines) if comment_cta(l)]
        if not gates:
            r.add("FAIL", 'Lead magnet: Comment "KEYWORD" CTA', "no Comment KEYWORD line found")
        else:
            kws = [k for _, k in gates]
            bad = [k for k in kws if k != k.upper()]
            if bad:
                r.add("FAIL", "Lead magnet: keyword in ALL CAPS", ", ".join(f'"{k}"' for k in bad))
            else:
                r.add("PASS", "Lead magnet: keyword in ALL CAPS", ", ".join(sorted(set(kws))))
            kw = kws[0].upper()
            if len(kw.split()) > 2:
                r.add("WARN", "Lead magnet: keyword 1 or 2 words", f'"{kw}"')
            if kw in GENERIC_KEYWORDS:
                r.add("WARN", "Lead magnet: keyword is topical, not generic", f'"{kw}" pollutes the comments')
            if gates[0][0] > 4:
                r.add("WARN", "Lead magnet: gate near the top", f"first Comment CTA is on line {gates[0][0] + 1}")
            if len(gates) < 2:
                r.add("WARN", "Lead magnet: keyword restated near the bottom", "stated once; most strong posts say it twice")
        links = re.findall(r"https?://\S+", text)
        if len(links) > 1:
            r.add("WARN", "Links", f"{len(links)} links")

    # every type
    tags = len(re.findall(r"(?<!\w)@\w+", text))
    if tags > 3:
        r.add("WARN", "More than 3 people tagged", f"{tags} tags")
    if re.search(r"(?<!\w)#[A-Za-z]\w*", text):
        r.add("WARN", "Hashtags", "check they earn their place")
    if re.search(r"\b47\b", text):
        r.add("WARN", "The number 47", "a common AI-flavoured figure. Check it is real")
    longest = max((len(p) for p in paragraphs(text)), default=0)
    if longest > 400:
        r.add("WARN", "Wall of text", f"a paragraph has {longest} chars")
    g = fk_grade(text)
    if g is not None:
        r.add("PASS" if g <= 8 else "WARN", "Reading level (grade 8 or below)", f"about grade {g:.1f} (estimate)")
    ph = re.findall(r"\[[^\]\n]{2,}\]", text)
    if ph:
        r.add("WARN", "Unfilled placeholders", f"{len(ph)}: " + "; ".join(p[:40] for p in ph[:5]))


def check_hook(hook, floor, never, allowed):
    r = Rows()
    hook = hook.replace("\\n", "\n").strip("\n")
    if floor == "moment":
        hook_moment(r, hook)
    elif floor == "oneliner":
        check_oneliner(r, hook)
    else:
        lines = [l.strip() for l in hook.splitlines() if l.strip()]
        hook_tofu(r, lines, lead_magnet=True)
        extra = lines[3:] if len(lines) > 2 and comment_cta(lines[2]) else lines[2:]
        if extra:
            r.add("WARN", "Hook: lines after line 2", f"{len(extra)} extra line(s) not checked for length")
    dash_bold_checks(r, hook)
    word_checks(r, hook, "proof" if floor == "moment" else "tofu", allowed, never)
    return r.rows


def check_oneliner(r, text):
    lines = nonblank_lines(text)
    flat = " ".join(l.strip() for l in lines)
    n = len(flat)
    if len(lines) > 2:
        r.add("FAIL", "One-liner: at most 2 lines", f"{len(lines)} lines")
    lvl = "PASS" if n <= ONELINER_OK else "WARN" if n <= ONELINER_MAX else "FAIL"
    r.add(lvl, f"One-liner length (target {ONELINER_OK}, max {ONELINER_MAX})", f"{n} chars")
    kinds = cta_kinds(text)
    r.add("FAIL" if kinds else "PASS", "One-liner: no CTA", ", ".join(sorted(kinds)) or "none")
    if re.search(r"https?://|www\.", text):
        r.add("FAIL", "One-liner: no links", "link found")
    if re.search(r"(^|\s)#\w", text):
        r.add("FAIL", "One-liner: no hashtags", "hashtag found")
    if BOLD_RE.search(text):
        r.add("FAIL", "One-liner: no bold or italics", "bold or italic characters")


def check_draft(text, ptype, never, allowed, min_chars):
    r = Rows()
    ptype = ALIASES.get(ptype, ptype)
    if ptype == "oneliner":
        check_oneliner(r, text)
        dash_bold_checks(r, text)
        word_checks(r, text, "tofu", allowed, never)
        return r.rows
    if ptype in MOMENT_TYPES:
        paras = paragraphs(text)
        hook_moment(r, paras[0] if paras else "")
    else:
        lines = [l.strip() for l in nonblank_lines(text)]
        hook_tofu(r, lines[:3], lead_magnet=(ptype == "lead-magnet"))
    dash_bold_checks(r, text)
    word_checks(r, text, ptype, allowed, never)
    type_checks(r, text, ptype, min_chars)
    return r.rows


def main():
    ap = argparse.ArgumentParser(description="Mechanical checks for LinkedIn hooks and drafts.")
    ap.add_argument("file", nargs="?", help="draft file, or - for stdin")
    ap.add_argument("--type", choices=ALL_TYPES, help="post type of the draft")
    ap.add_argument("--hook", help="check one hook instead of a draft")
    ap.add_argument("--floor", choices=("tofu", "moment", "oneliner"), default="tofu", help="hook floor for --hook")
    ap.add_argument("--voice", metavar="VOICE_MD", help="voice.md: Never phrases fail, Allowed words are exempt")
    ap.add_argument("--min-chars", type=int, help="TOFU only: an archetype's shorter length floor")
    a = ap.parse_args()

    never, allowed = None, None
    if a.voice:
        try:
            never, found = voice_never_phrases(a.voice)
            allowed, _ = voice_allowed_phrases(a.voice)
        except OSError as e:
            print(f"Cannot read voice file: {e}", file=sys.stderr)
            sys.exit(2)
        if not found:
            print(f"Note: no '## Never' section in {a.voice}.", file=sys.stderr)

    if a.hook is not None:
        rows = check_hook(a.hook, a.floor, never, allowed)
        head = f"check.py  hook  floor={a.floor}"
    else:
        if not a.type:
            ap.error("--type is required when checking a draft")
        try:
            text = sys.stdin.read() if a.file in (None, "-") else open(a.file, encoding="utf-8").read()
        except OSError as e:
            print(f"Cannot read draft: {e}", file=sys.stderr)
            sys.exit(2)
        rows = check_draft(text, a.type, never, allowed, a.min_chars)
        base = ALIASES.get(a.type, a.type)
        floor = "moment" if base in MOMENT_TYPES else "oneliner" if base == "oneliner" else "tofu"
        head = f"check.py  draft  type={a.type}" + (f" (checked as {base})" if base != a.type else "") + f"  floor={floor}"
    if never is None:
        head += "  (no --voice: the person's Never phrases were not checked)"

    order = {"FAIL": 0, "WARN": 1, "PASS": 2}
    print(head + "\n")
    print("| Level | Check | Detail |\n|---|---|---|")
    for lvl, c, d in sorted(rows, key=lambda x: order[x[0]]):
        print(f"| {lvl} | {c} | {d} |")
    fails = sum(1 for x in rows if x[0] == "FAIL")
    warns = sum(1 for x in rows if x[0] == "WARN")
    print(f"\n{fails} FAIL, {warns} WARN. Judgment checks (moment, cost, one point, voice) are not covered here.")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
