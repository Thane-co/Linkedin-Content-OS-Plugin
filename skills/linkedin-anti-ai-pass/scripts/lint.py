#!/usr/bin/env python3
"""
Deterministic anti-AI linter for LinkedIn drafts. Plain Python 3, no dependencies.

Two tiers:
  HARD   -- banned words/phrases: any hit is a defect, always remove. No judgment.
  STRUCT -- structural AI moves: counted, not auto-failed. The BUDGET rule is
            "at most ONE structural move per post, and only if it carries real
            specifics." This script COUNTS them and flags when the budget (>1) is
            exceeded; a human or model still judges whether the one that is kept
            earns its place. Stacking (2+) is the machine tell and is always flagged.

Optional: --voice <voice.md> reads two sections of the person's voice file:
  "## Never"    quoted phrases are hard-banned. On each line, only quotes that come
                before "instead", "rather", "use", "say", "try" or an arrow count, so
                `- "utilize" (say "use" instead)` bans "utilize" and not "use".
  "## Allowed"  quoted words or phrases the person really uses. They are exempt from
                the built-in ban lists below (for example "actually" or "crucial").
Each section runs until the next "## " heading or end of file.

  python3 scripts/lint.py --voice-report linkedin-brand/voice.md [--samples linkedin-brand/writing-samples.md]
      No draft. Lists what the voice file bans and allows, warns when a Never phrase
      blocks a post type's main hook pattern, and (with --samples) lists built-in banned
      words the person uses in their own posts, as candidates for "## Allowed".

Usage (from the skill folder):
  python3 scripts/lint.py path/to/draft.txt
  python3 scripts/lint.py --stdin < draft.txt
  echo "text" | python3 scripts/lint.py --stdin
  python3 scripts/lint.py --voice linkedin-brand/voice.md draft.txt
  python3 scripts/lint.py --json draft.txt        # machine-readable

Exit code: 0 if clean (no HARD hits and structural budget not exceeded),
           1 if any HARD hit OR structural moves > 1 (budget blown),
           2 if the --voice file cannot be read.
This is a STYLE gate, not an anti-detection tool. See SKILL.md.
"""
import sys, re, json, argparse

# ---- TIER 1: HARD BANS (always remove) ----------------------------------
# Single words. Word-boundary, case-insensitive. A taste layer: these read
# as AI or marketing tells to human readers too.
HARD_WORDS = [
    # filler adverbs that AI drafts lean on
    "quietly", "silently", "actually",
    # the classic AI-vocabulary set
    "delve", "realm", "unlock", "tapestry", "paradigm",
    "cutting-edge", "revolutionize", "revolutionise", "landscape", "intricate",
    "crucial", "pivotal", "meticulously", "vibrant", "unparalleled", "leverage",
    "synergy", "innovative", "game-changer", "gamechanger", "testament",
    "groundbreaking", "foster", "showcase", "enhance", "holistic", "pioneering",
    "unleash", "transformative", "seamless", "empower", "streamline", "elevate",
    "effortless", "unprecedented", "reimagine",
    "utilize", "utilise", "moreover", "furthermore", "additionally",
    "consequently", "boost", "skyrocket", "profound", "nestled", "boasts",
    "vital", "notably", "importantly", "ultimately", "essentially",
    "fundamentally", "remarkable", "myriad", "plethora", "facilitate", "robust",
]

# Multi-word banned phrases (case-insensitive, whitespace-flexible).
HARD_PHRASES = [
    "whole game", "is the whole game", "that's the whole game",
    "the whole ballgame", "name of the game",
    "earns its keep", "earn its keep", "earns the keep", "earns their keep",
    "this is the part", "nobody talks about", "turns out",
    "heavy lifting", "and honestly", "here's why i think",
    "here's what that means", "at the end of the day", "when it comes to",
    "in a world where", "make no mistake", "let me be clear",
    "the real question is", "at its core", "in reality", "what really matters",
    "the deeper issue", "the heart of the matter", "let's dive in",
    "let's explore", "let's break this down", "here's what you need to know",
    "without further ado", "move the needle", "double down",
    "deep dive", "circle back", "take a step back", "lean into",
    "harness the power", "harness the potential", "harness the full",
    "in the digital landscape",
    # "epiphany hook" cliches: the fake sudden-clarity setup
    "made everything click", "made it all click", "makes everything click",
    "made it click", "and it all clicked", "then it clicked", "everything clicked",
    "the moment it clicked", "clicked for me",
    "the one thing that changed", "changed everything for me",
    "here's the thing",
    # stock phrases that read as machine-written
    "confidently wrong", "confidently incorrect", "confidently false",
    "confidently lie", "confidently lies", "confidently lying", "confidently lied",
    # the fake-profundity capper ("That last part is the whole point.")
    "is the whole point", "that's the whole point", "was the whole point",
    "that last part is",
]


def _norm(s):
    """Normalize curly apostrophes and quotes so don't == don\u2019t."""
    return (s.replace("\u2019", "'").replace("\u2018", "'")
             .replace("\u201c", '"').replace("\u201d", '"'))


def _phrase_regex(phrase):
    """Case-insensitive, whitespace-flexible, word-bounded where it makes sense."""
    parts = [re.escape(p) for p in _norm(phrase).split()]
    body = r"\s+".join(parts)
    start = r"\b" if re.match(r"\w", phrase) else ""
    end = r"\b" if re.search(r"\w$", phrase) else ""
    return re.compile(start + body + end, re.I)


# ---- --voice: quoted phrases in the voice file's "## Never" section -----
QUOTE_PATTERNS = [
    r'"([^"\n]+)"',            # "straight double"
    r"\u201c([^\u201d\n]+)\u201d",  # curly double
    r"\u2018([^\u2019\n]+)\u2019",  # curly single
    r"`([^`\n]+)`",            # `backticks`
]


ALT_MARKER = re.compile(r"\b(?:instead|rather|use|say|try|prefer)\b|->|=>|\u2192", re.I)


def _section_lines(path, heading_re):
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    in_section, found, out = False, False, []
    for line in lines:
        if re.match(r"^##\s", line):              # any level-2 heading
            if in_section:
                break                             # next "## " heading ends it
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
    """Quoted phrases from '## Never', ignoring quoted alternatives after 'instead' etc."""
    lines, found = _section_lines(path, r"^##\s+never\b")
    raw = []
    for line in lines:
        m = ALT_MARKER.search(line)
        raw += _quoted(line[:m.start()] if m else line)
    return _clean_phrases(raw), found


def voice_allowed_phrases(path):
    """Quoted words from '## Allowed': exempt from the built-in ban lists."""
    lines, found = _section_lines(path, r"^##\s+(?:always\s+)?allowed\b")
    raw = []
    for line in lines:
        raw += _quoted(line)
    return [p.lower() for p in _clean_phrases(raw)], found


# Never phrases that switch off a post type's main hook pattern.
HOOK_PATTERNS = {
    "most people": ["contrarian", "explainer", "howto", "relatable-mirror"],
    "everyone wants": ["contrarian"], "nobody wants": ["contrarian"],
    "it's not": ["contrarian"], "that's not": ["contrarian"],
    "stop": ["contrarian"], "you don't need": ["contrarian"],
    "here's": ["howto", "resource-list", "news-breakdown"],
    "just dropped": ["news-breakdown", "resource-list"],
    "just launched": ["news-breakdown", "resource-list"],
    "free": ["resource-list"], "save this": ["resource-list", "howto"],
    "repost": ["resource-list", "howto", "explainer", "surprising-number"],
}


def voice_report(voice_path, samples_path=None):
    never, nf = voice_never_phrases(voice_path)
    allowed, af = voice_allowed_phrases(voice_path)
    L = [f"Never ({len(never)}): " + (", ".join(f'"{p}"' for p in never) if never else "none" if nf else "no '## Never' section"),
         f"Allowed ({len(allowed)}): " + (", ".join(f'"{p}"' for p in allowed) if allowed else "none" if af else "no '## Allowed' section")]
    blocked = {}
    for p in never:
        for pat, types in HOOK_PATTERNS.items():
            if pat in _norm(p).lower():
                for t in types:
                    blocked.setdefault(t, []).append(p)
    if blocked:
        L.append("Post types affected by the Never list (their usual hook pattern is banned; the skills will use another hook mechanic):")
        for t, ps in sorted(blocked.items()):
            L.append(f"    - linkedin-tofu-{t}: " + ", ".join(f'"{p}"' for p in sorted(set(ps))))
    clash = [p for p in never if p.lower() in allowed]
    if clash:
        L.append("CONFLICT, in both Never and Allowed: " + ", ".join(clash))
    if samples_path:
        with open(samples_path, encoding="utf-8") as f:
            text = _norm(f.read())
        used = {}
        for w in HARD_WORDS:
            n = len(re.findall(r"\b" + re.escape(w) + r"\b", text, re.I))
            if n and w not in allowed:
                used[w] = n
        for ph in HARD_PHRASES:
            n = len(_phrase_regex(ph).findall(text))
            if n and ph not in allowed:
                used[ph] = n
        if used:
            L.append("Built-in banned words found in the person's own writing (ask whether to add them to '## Allowed'):")
            L.append("    " + ", ".join(f'"{w}" x{n}' for w, n in sorted(used.items(), key=lambda x: -x[1])))
        else:
            L.append("No built-in banned words found in the writing samples.")
    return "\n".join(L)


# ---- TIER 2: STRUCTURAL MOVES (budget = 1) ------------------------------
def _find(patterns, text, flags=re.I):
    out = []
    for p in patterns:
        for m in re.finditer(p, text, flags):
            out.append(m.group(0).strip())
    return out


def struct_moves(text):
    # Order matters: the paired "Everyone wants X / Nobody wants Y" hook is ONE
    # move. Detect it FIRST and mask its span so the generic everyone/nobody
    # crowd-split patterns below don't double-count the same two lines.
    moves = {}
    masked = text
    wants = r"\beveryone wants\b[^.\n]{0,50}[.\n]\s*(?:almost )?nobody wants\b[^.\n]{0,50}"
    ws = _find([wants], masked)
    if ws:
        moves["wants_split"] = ws
        masked = re.sub(wants, " ", masked, flags=re.I)

    # "It's not X. It's Y." / "Not X. Y." binary flip
    bf = _find([
        r"(?m)^\s*not\s+[^.\n]{1,60}\.\s*$",          # a line that is just "Not X."
        r"it'?s not [^.,\n]{1,50}[.,]\s*it'?s\s+[^.\n]{1,50}",
        r"that'?s not [^.,\n]{1,40}[.,]?\s*(?:that'?s|it'?s)\s+[^.\n]{1,40}",
    ], masked)
    if bf:
        moves["binary_flip / not-x-y"] = bf

    # "Most people X. The few who Y." crowd splits (masked text)
    cs = _find([
        r"\bmost (?:people|orgs|organizations|founders|builders|teams|companies|leaders|marketers)\b[^.\n]{0,80}",
        r"\bthe (?:ones|few|people) who\b[^.\n]{0,60}",
        r"\bnobody\b[^.\n]{0,40}\.\s",
        r"\beveryone\b[^.\n]{0,40}\.\s",
    ], masked)
    if cs:
        moves["crowd_split / most-people"] = cs

    # "Stop doing X. Start doing Y." switch
    moves["stop_start_switch"] = _find([
        r"\bstop [^.\n]{1,40}[.\n]\s*start [^.\n]{1,40}",
    ], masked)
    # "You don't need X. You need Y." minimalist smack
    moves["dont-need"] = _find([
        r"\byou don'?t need [^.\n]{1,50}[.\n]\s*you need [^.\n]{1,50}",
    ], text)
    # "If you're not doing X, you're already behind" FOMO
    moves["fomo_behind"] = _find([
        r"if you'?re not [^.\n]{1,50}(?:behind|falling behind|too late)",
    ], text)
    # "Here's the truth nobody tells you" fake reveal
    moves["fake_reveal"] = _find([
        r"here'?s the (?:truth|secret|part)[^.\n]{0,40}",
        r"nobody (?:tells|talks about|mentions)[^.\n]{0,40}",
    ], text)
    return {k: v for k, v in moves.items() if v}


# ---- rhythm tells that are always worth flagging (soft) -----------------
def rhythm_flags(text):
    flags = {}
    # -ing tails: a participle clause tacked on after a comma at the end of a
    # sentence (", making it easier to scale."). A noun at the end ("the checking.")
    # is not flagged.
    ing = [m.group(0).strip() for m in re.finditer(
        r",\s+(?:\w+ly\s+)?(\w+ing)\b[^.,;!?\n]{0,80}[.!?\n]", text)
        if m.group(1).lower() not in ("during", "nothing", "something", "everything",
                                      "anything", "morning", "evening", "thing")]
    if ing:
        flags["ing_tails"] = ing
    # Rule of three: three one-word fragments in a row ("Agents. Tools. Workflows.")
    r3 = re.findall(r"(?:\b[A-Z][a-z]+\.\s*){3}", text)
    if r3:
        flags["rule_of_three"] = [x.strip() for x in r3]
    # em and en dashes
    if "\u2014" in text or "\u2013" in text:
        flags["em_or_en_dash"] = ["em or en dash present"]
    # One-word sentences ("Simple." / "Done."): 1 is fine, 2 = soft flag,
    # 3+ = HARD fail (handled in analyze()).
    ows = re.findall(
        r"(?:(?<=[.!?])\s+|(?<=\n)|\A)([A-Za-z][A-Za-z'-]*)[.!?](?=\s|$)",
        text)
    ows = [w for w in ows if w.lower() not in ("i",)]
    if len(ows) >= 2:
        flags["one_word_sentences"] = [w + "." for w in ows]
    return flags


def analyze(text, voice_phrases=None, allowed=None):
    text = _norm(text)
    hard_word_hits = []
    allowed = set(allowed or [])
    for w in HARD_WORDS:
        if w in allowed:
            continue
        for m in re.finditer(r"\b" + re.escape(w) + r"\b", text, re.I):
            hard_word_hits.append(m.group(0))
    hard_phrase_hits = [p for p in HARD_PHRASES if p not in allowed and _phrase_regex(p).search(text)]
    # HARD-banned structure: "Not because X. Because Y." in every variant.
    # Unlike the budgeted moves, zero of these are allowed.
    for pat in [
        r"\bnot because\b[^.\n]{1,80}[.,;]\s*(?:but\s+)?because\b",
        r"(?m)^\s*not because\b[^.\n]{1,80}\.\s*\n\s*because\b",
    ]:
        for m in re.finditer(pat, text, re.I):
            hard_phrase_hits.append("not-because-X-because-Y: " + m.group(0)[:60])
    voice_hits = [p for p in (voice_phrases or []) if _phrase_regex(p).search(text)]
    moves = struct_moves(text)
    move_count = len(moves)  # count of DISTINCT move types present
    rhythm = rhythm_flags(text)
    ows_count = len(rhythm.get("one_word_sentences", []))
    clean = (not hard_word_hits and not hard_phrase_hits and not voice_hits
             and move_count <= 1 and ows_count < 3)
    return {
        "hard_word_hits": hard_word_hits,
        "hard_phrase_hits": hard_phrase_hits,
        "voice_never_hits": voice_hits,
        "voice_never_checked": voice_phrases is not None,
        "structural_moves": moves,
        "structural_move_count": move_count,
        "budget_exceeded": move_count > 1,
        "one_word_sentence_count": ows_count,
        "rhythm_flags": rhythm,
        "clean": clean,
    }


def render(res):
    L = []
    if res["hard_word_hits"]:
        L.append(f"HARD banned words ({len(res['hard_word_hits'])}): " +
                 ", ".join(sorted(set(w.lower() for w in res["hard_word_hits"]))))
    if res["hard_phrase_hits"]:
        L.append("HARD banned phrases: " + ", ".join(res["hard_phrase_hits"]))
    if res["voice_never_hits"]:
        L.append("HARD voice.md '## Never' phrases: " +
                 ", ".join(f'"{p}"' for p in res["voice_never_hits"]))
    elif res["voice_never_checked"]:
        L.append("voice.md '## Never' phrases: none found in draft")
    mc = res["structural_move_count"]
    if mc == 0:
        L.append("Structural moves: 0 (fine)")
    elif mc == 1:
        k = list(res["structural_moves"])[0]
        L.append(f"Structural moves: 1 ({k}), within budget IF it carries real specifics. Verify.")
    else:
        L.append(f"Structural moves: {mc}, BUDGET EXCEEDED (max 1). Stacking is the machine tell. Keep one, rewrite the rest:")
        for k, v in res["structural_moves"].items():
            L.append(f"    - {k}: {v[0][:70]}")
    for k, v in res["rhythm_flags"].items():
        L.append(f"rhythm: {k} -> {v[:4]}")
    if res.get("one_word_sentence_count", 0) >= 3:
        L.append(f"One-word sentences: {res['one_word_sentence_count']}, TOO MANY (max 2, ideally 0 or 1). Merge into full sentences.")
    L.append("VERDICT: " + ("CLEAN" if res["clean"] else "NEEDS WORK"))
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Anti-AI linter for LinkedIn drafts.")
    ap.add_argument("path", nargs="?", help="draft file (omit or use --stdin to read stdin)")
    ap.add_argument("--stdin", action="store_true", help="read the draft from stdin")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--voice", metavar="VOICE_MD",
                    help="voice.md: '## Never' phrases are banned, '## Allowed' words are exempt")
    ap.add_argument("--voice-report", metavar="VOICE_MD",
                    help="report on a voice.md (no draft needed)")
    ap.add_argument("--samples", metavar="SAMPLES_MD",
                    help="with --voice-report: the person's writing samples")
    a = ap.parse_args()

    if a.voice_report:
        try:
            print(voice_report(a.voice_report, a.samples))
        except OSError as e:
            print(f"Cannot read file: {e}", file=sys.stderr)
            sys.exit(2)
        sys.exit(0)

    voice_phrases, allowed = None, None
    if a.voice:
        try:
            voice_phrases, found = voice_never_phrases(a.voice)
            allowed, _ = voice_allowed_phrases(a.voice)
        except OSError as e:
            print(f"Cannot read voice file: {e}", file=sys.stderr)
            sys.exit(2)
        if not found:
            print(f"Note: no '## Never' section found in {a.voice}.", file=sys.stderr)

    if a.stdin or not a.path:
        text = sys.stdin.read()
    else:
        with open(a.path, encoding="utf-8") as f:
            text = f.read()
    res = analyze(text, voice_phrases, allowed)
    if voice_phrases is not None:
        res["voice_never_phrases"] = voice_phrases
        res["voice_allowed"] = sorted(allowed or [])
    print(json.dumps(res, ensure_ascii=False, indent=2) if a.json else render(res))
    sys.exit(0 if res["clean"] else 1)


if __name__ == "__main__":
    main()
