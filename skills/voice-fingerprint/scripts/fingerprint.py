#!/usr/bin/env python3
"""Measure one person's voice across chats, transcripts, comments, posts and emails.

Keeps only the person's own words, then counts the habits a reader notices without
naming: emoji, punctuation, sentence length, laughter, hedges, fillers, openers,
closers and repeated phrases. Standard library only.

Usage:
  python3 fingerprint.py --me "Anna" --me "Anna Kowalska" FILE [FILE ...] --out DIR
  python3 fingerprint.py --list-speakers FILE [FILE ...]

FILE can be prefixed with a channel label to override detection:
  whatsapp:chat.txt  transcript:call.txt  comments:c.txt  posts:p.txt
  dms:d.txt  email:e.txt  notes:n.txt
Accepted inputs: WhatsApp exports (.txt or .zip), call transcripts (.txt, .vtt, .srt,
.md), LinkedIn data export CSVs (Comments.csv, Shares.csv, messages.csv) and plain text
the person wrote (posts, emails, notes), with pieces separated by blank lines or ---.

Writes DIR/stats.md (the numbers) and DIR/corpus-<channel>.txt (only the person's
words, emails, phone numbers and links masked) for close reading.
"""
import argparse
import collections
import csv
import io
import os
import re
import statistics
import sys
import zipfile

CHANNELS = ["whatsapp", "dms", "transcript", "comments", "posts", "email", "notes"]
SPOKEN = {"transcript"}

# ---------- text helpers ----------

EMOJI = re.compile(
    "(?:[\U0001F1E6-\U0001F1FF]{2})"
    "|(?:[\U0001F300-\U0001FAFF☀-➿⭐⭕⌚⌛⏩-⏺]"
    "[️\U0001F3FB-\U0001F3FF]*"
    "(?:‍[\U0001F300-\U0001FAFF☀-➿][️\U0001F3FB-\U0001F3FF]*)*)"
)
WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*")
SENT_SPLIT = re.compile(r"(?<=[.!?…])\s+|\n+")
URL = re.compile(r"https?://\S+|www\.\S+")
MAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
PHONE = re.compile(r"(?<!\w)\+?\d[\d\s().-]{7,}\d(?!\w)")

STOP = set("""a an the and or but so if then of to in on at for with from by as is are was were be
been being am i me my we our you your he she it its they them their this that these those
there here what which who whom when where why how not no yes do does did have has had will
would can could should just also than too very up out about into over all any some more most
one two s t it's i'm don't that's i've i'll you're we're can't isn't""".split())

HEDGES = ["maybe", "i think", "i guess", "kind of", "sort of", "probably", "perhaps",
          "i feel like", "not sure", "i suppose", "a bit", "a little", "somehow"]
INTENSIFIERS = ["really", "super", "totally", "absolutely", "literally", "honestly",
                "actually", "basically", "seriously", "definitely", "crazy", "insane"]
SPOKEN_FILLERS = ["um", "uh", "erm", "hmm", "like", "you know", "i mean", "right",
                  "so yeah", "okay so", "kind of", "sort of", "basically", "actually"]
LAUGH = re.compile(r"\b(?:a?ha(?:ha)+h?|he(?:he)+|hi(?:hi)+|lol+|lmao+|rofl|xd+|haha\w*|jaja+|kkk+)\b", re.I)
ABBREV = ["tbh", "btw", "imo", "imho", "idk", "ngl", "omg", "pls", "plz", "thx", "ty", "rn",
          "asap", "fyi", "irl", "tho", "bc", "w/", "smth", "sth", "u", "ur", "k", "ok", "okay"]
SWEARS = ["fuck", "fucking", "shit", "damn", "hell", "crap", "bloody", "wtf", "bs", "bullshit",
          "ass", "piss", "kurwa"]

WA_SYSTEM = re.compile(
    r"(omitted>?$|^<media omitted>|<attached:|this message was deleted|you deleted this message|"
    r"messages and calls are end-to-end encrypted|missed (voice|video) call|"
    r"created group|added you|changed the subject|changed this group|left$|joined using)",
    re.I,
)


def norm_emoji(e):
    return e.replace("️", "")


def words(text):
    return [w.lower().replace("’", "'") for w in WORD.findall(text)]


def sentences(text):
    return [s.strip() for s in SENT_SPLIT.split(text) if s and WORD.search(s)]


def mask(text):
    text = URL.sub("[link]", text)
    text = MAIL.sub("[email]", text)
    return PHONE.sub("[phone]", text)


def phrase_count(lower_text, phrase):
    return len(re.findall(r"(?<![\w'])" + re.escape(phrase) + r"(?![\w'])", lower_text))


# ---------- readers: each returns [(speaker or None, text)] ----------

WA_IOS = re.compile(r"^\[(\d{1,4}[./-]\d{1,2}[./-]\d{2,4}),?\s+(\d{1,2}[:.]\d{2}(?:[:.]\d{2})?(?:\s?[APap]\.?\s?[Mm]\.?)?)\]\s+([^:]{1,60}?):\s?(.*)$")
WA_ANDROID = re.compile(r"^(\d{1,4}[./-]\d{1,2}[./-]\d{2,4}),?\s+(\d{1,2}[:.]\d{2}(?:[:.]\d{2})?(?:\s?[APap]\.?\s?[Mm]\.?)?)\s+[-–]\s+([^:]{1,60}?):\s?(.*)$")

TS = r"\[?\(?\d{1,2}:\d{2}(?::\d{2})?(?:[.,]\d+)?\)?\]?"
TR_INLINE = re.compile(r"^(?:" + TS + r"\s*[-–]?\s*)?([A-ZÀ-ɏ][\w .'\-]{0,40}?)\s*(?:" + TS + r")?\s*:\s*(.*)$")
TR_HEADER = re.compile(r"^(?:" + TS + r"\s*[-–]?\s*)?([A-ZÀ-ɏ][\w .'\-]{0,40}?)\s+[-–|]?\s*" + TS + r"\s*$")
TR_NOISE = re.compile(r"^(WEBVTT|NOTE\b|\d+$|[\d:.,]+\s*-->\s*[\d:.,]+.*|" + TS + r"$)")


def read_text(path):
    if path.lower().endswith(".zip"):
        with zipfile.ZipFile(path) as z:
            name = next((n for n in z.namelist() if n.lower().endswith(".txt")), None)
            if not name:
                raise SystemExit(f"No .txt chat inside {path}")
            raw = z.read(name)
    else:
        with open(path, "rb") as f:
            raw = f.read()
    for enc in ("utf-8-sig", "utf-16", "cp1252", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", "replace")


def parse_whatsapp(text):
    out = []
    for line in text.splitlines():
        line = line.replace("‎", "").replace("‏", "").rstrip()
        m = WA_IOS.match(line) or WA_ANDROID.match(line)
        if m:
            out.append([m.group(3).strip(), m.group(4)])
        elif out and line:
            out[-1][1] += "\n" + line
    clean = []
    for spk, msg in out:
        msg = re.sub(r"\s*<?This message was edited>?\s*$", "", msg, flags=re.I).strip()
        if msg and not WA_SYSTEM.search(msg):
            clean.append((spk, msg))
    return clean


def parse_transcript(text):
    out = []
    for line in text.splitlines():
        line = line.strip()
        if not line or TR_NOISE.match(line):
            continue
        h = TR_HEADER.match(line)
        if h:
            out.append([h.group(1).strip(), ""])
            continue
        m = TR_INLINE.match(line)
        if m and len(m.group(1).split()) <= 4:
            out.append([m.group(1).strip(), m.group(2)])
        elif out:
            out[-1][1] += (" " if out[-1][1] else "") + line
        else:
            out.append([None, line])
    return [(s, t.strip()) for s, t in out if t.strip()]


def parse_plain(text):
    parts = re.split(r"\n\s*(?:-{3,}|\*{3,}|_{3,})\s*\n|\n\s*\n", text)
    return [(None, p.strip()) for p in parts if p.strip()]


def parse_csv(text):
    lines = text.splitlines()
    start = 0
    for i, l in enumerate(lines[:10]):
        low = l.lower()
        if any(k in low for k in ("message", "sharecommentary", "content")):
            start = i
            break
    rows = list(csv.DictReader(io.StringIO("\n".join(lines[start:]))))
    if not rows:
        return None, []
    cols = {c.lower().strip(): c for c in rows[0].keys() if c}
    if "sharecommentary" in cols:
        return "posts", [(None, r[cols["sharecommentary"]]) for r in rows if r.get(cols["sharecommentary"])]
    if "content" in cols and "from" in cols:
        return "dms", [(r[cols["from"]], r[cols["content"]]) for r in rows if r.get(cols["content"])]
    if "message" in cols:
        return "comments", [(None, r[cols["message"]]) for r in rows if r.get(cols["message"])]
    return None, []


def guess_channel(path, text):
    low = os.path.basename(path).lower()
    wa_hits = sum(1 for l in text.splitlines()[:400]
                  if WA_IOS.match(l.replace("‎", "")) or WA_ANDROID.match(l))
    nonempty = sum(1 for l in text.splitlines()[:400] if l.strip())
    if wa_hits >= min(5, max(1, nonempty // 2)) or low.endswith(".zip") or "whatsapp" in low:
        return "whatsapp"
    if low.endswith((".vtt", ".srt")) or any(k in low for k in ("transcript", "call", "meeting", "otter", "fathom", "zoom")):
        return "transcript"
    speakers = collections.Counter()
    for l in text.splitlines()[:600]:
        m = TR_HEADER.match(l.strip()) or TR_INLINE.match(l.strip())
        if m and len(m.group(1).split()) <= 4:
            speakers[m.group(1).strip()] += 1
    if len(speakers) >= 2 and sum(speakers.values()) >= 6:
        return "transcript"
    for key, ch in (("comment", "comments"), ("post", "posts"), ("share", "posts"), ("dm", "dms"),
                    ("message", "dms"), ("email", "email"), ("mail", "email")):
        if key in low:
            return ch
    return "notes"


def load(spec):
    label, path = None, spec
    if ":" in spec and spec.split(":", 1)[0].lower() in CHANNELS and not os.path.exists(spec):
        label, path = spec.split(":", 1)
        label = label.lower()
    if not os.path.exists(path):
        raise SystemExit(f"Not found: {path}")
    text = read_text(path)
    if path.lower().endswith(".csv"):
        ch, units = parse_csv(text)
        return label or ch or "notes", units, path
    ch = label or guess_channel(path, text)
    if ch == "whatsapp":
        units = parse_whatsapp(text)
    elif ch == "transcript":
        units = parse_transcript(text)
    else:
        units = parse_plain(text)
    return ch, units, path


# ---------- measuring ----------

def is_me(speaker, mes):
    if speaker is None:
        return True
    s = speaker.lower().strip()
    return any(s == m or s.startswith(m + " ") or s == m.split()[0] for m in mes)


def ngrams(tokens, n):
    return zip(*(tokens[i:] for i in range(n)))


def measure(units):
    text = "\n".join(units)
    low = text.lower()
    toks = words(text)
    n = max(len(toks), 1)
    per_k = lambda c: round(c * 1000 / n, 1)
    sents = [s for u in units for s in sentences(u)]
    slen = [len(words(s)) for s in sents] or [0]
    ulen = [len(words(u)) for u in units] or [0]

    emojis = [norm_emoji(e) for e in EMOJI.findall(text)]
    emoji_units = sum(1 for u in units if EMOJI.search(u))
    emoji_end = sum(1 for u in units if EMOJI.search(u.strip()[-4:] if u.strip() else ""))
    emoji_runs = len(re.findall("(?:" + EMOJI.pattern + r"){2,}", text))

    def ending(u):
        u = u.strip()
        if not u:
            return "none"
        if EMOJI.search(u[-4:]):
            return "emoji"
        for mark, name in (("...", "..."), ("…", "..."), ("!", "!"), ("?", "?"), (".", "."),
                           (")", ")"), (":", ":")):
            if u.endswith(mark):
                return name
        return "no punctuation"

    lower_start = sum(1 for u in units if u.strip()[:1].islower())
    caps_words = collections.Counter(w for w in WORD.findall(text) if len(w) >= 3 and w.isupper())
    stretched = collections.Counter(m.group(0).lower() for m in re.finditer(r"\b\w*([a-z])\1{2,}\w*\b", text, re.I))

    grams = collections.Counter()
    for size in (2, 3, 4, 5):
        for u in units:
            ut = words(u)
            for g in ngrams(ut, size):
                if not all(w in STOP for w in g):
                    grams[" ".join(g)] += 1
    grams = {g: c for g, c in grams.items() if c >= 3}
    # drop a phrase when a longer phrase containing it occurs about as often
    keep = {}
    for g, c in sorted(grams.items(), key=lambda x: -len(x[0])):
        if not any(g in k and keep[k] >= c * 0.8 for k in keep):
            keep[g] = c
    top_grams = sorted(keep.items(), key=lambda x: (-x[1] * len(x[0].split()), x[0]))[:40]

    content = collections.Counter(w for w in toks if w not in STOP and len(w) > 2)
    openers = collections.Counter(" ".join(words(u)[:2]) for u in units if words(u))
    sent_open = collections.Counter(words(s)[0] for s in sents if words(s))
    closers = collections.Counter(" ".join(words(u)[-2:]) for u in units if len(words(u)) >= 2)

    def lex(lst):
        found = [(p, phrase_count(low, p)) for p in lst]
        return [(p, c, per_k(c)) for p, c in sorted(found, key=lambda x: -x[1]) if c]

    return {
        "units": len(units), "words": len(toks),
        "unit_len_median": statistics.median(ulen), "unit_len_mean": round(statistics.mean(ulen), 1),
        "sent_count": len(sents), "sent_median": statistics.median(slen),
        "sent_mean": round(statistics.mean(slen), 1),
        "sent_short": round(100 * sum(1 for x in slen if x <= 6) / max(len(sents), 1)),
        "sent_long": round(100 * sum(1 for x in slen if x >= 25) / max(len(sents), 1)),
        "questions": round(100 * sum(1 for s in sents if s.rstrip().endswith("?")) / max(len(sents), 1)),
        "emoji_total": len(emojis), "emoji_per_k": per_k(len(emojis)),
        "emoji_unit_share": round(100 * emoji_units / max(len(units), 1)),
        "emoji_end_share": round(100 * emoji_end / max(emoji_units, 1)),
        "emoji_runs": emoji_runs, "emoji_top": collections.Counter(emojis).most_common(20),
        "endings": collections.Counter(ending(u) for u in units).most_common(),
        "punct": [(name, c, per_k(c)) for name, c in (
            ("!", text.count("!")), ("!! or more", len(re.findall(r"!{2,}", text))),
            ("?", text.count("?")), ("?! / !?", len(re.findall(r"\?!|!\?", text))),
            ("... or …", len(re.findall(r"\.{3,}|…", text))), (".. (two dots)", len(re.findall(r"(?<!\.)\.\.(?!\.)", text))),
            ("em dash —", text.count("—")), ("en dash –", text.count("–")),
            ("spaced hyphen ' - '", text.count(" - ")), ("arrow → ->", text.count("→") + text.count("->")),
            ("( )", text.count("(")), (":", len(re.findall(r":(?!\d)", text))), (";", text.count(";")),
            ("quotes \" “", text.count('"') // 2 + text.count("“")), (":) :( :D ;)", len(re.findall(r"[:;]-?[)(DPp]", text))),
        ) if c],
        "lower_start": round(100 * lower_start / max(len(units), 1)),
        "caps_words": caps_words.most_common(10), "stretched": stretched.most_common(10),
        "laugh": collections.Counter(m.group(0).lower() for m in LAUGH.finditer(text)).most_common(8),
        "hedges": lex(HEDGES), "intens": lex(INTENSIFIERS), "abbrev": lex(ABBREV),
        "swears": lex(SWEARS), "fillers": lex(SPOKEN_FILLERS),
        "grams": top_grams, "content": content.most_common(30),
        "openers": openers.most_common(15), "sent_open": sent_open.most_common(15),
        "closers": closers.most_common(12),
    }


def example(units, phrase, limit=140):
    pat = re.compile(r"(?<![\w'])" + re.escape(phrase).replace(r"\ ", r"\W+") + r"(?![\w'])", re.I)
    for u in units:
        if pat.search(u):
            u = mask(" ".join(u.split()))
            i = pat.search(u).start()
            s = max(0, i - 50)
            return ("…" if s else "") + u[s:s + limit] + ("…" if len(u) > s + limit else "")
    return ""


def fmt_list(pairs, per_k=False):
    if not pairs:
        return "none"
    if per_k:
        return ", ".join(f"{p} {c} ({k}/1k)" for p, c, k in pairs)
    return ", ".join(f"{p} {c}" for p, c in pairs)


def report(ch, m, units):
    L = [f"## {ch}  ({'spoken' if ch in SPOKEN else 'written'})", ""]
    L.append(f"- Pieces: {m['units']}, words: {m['words']}. Words per piece: median {m['unit_len_median']}, mean {m['unit_len_mean']}.")
    L.append(f"- Sentences: {m['sent_count']}. Words per sentence: median {m['sent_median']}, mean {m['sent_mean']}. "
             f"Short (6 words or fewer): {m['sent_short']}%. Long (25+): {m['sent_long']}%. Questions: {m['questions']}%.")
    L.append(f"- Emoji: {m['emoji_total']} total, {m['emoji_per_k']}/1k words, in {m['emoji_unit_share']}% of pieces, "
             f"{m['emoji_end_share']}% of those at the very end, {m['emoji_runs']} runs of 2+.")
    L.append(f"- Top emoji: {fmt_list(m['emoji_top'])}")
    L.append(f"- How pieces end: {fmt_list(m['endings'])}")
    L.append(f"- Punctuation: {fmt_list(m['punct'], True)}")
    L.append(f"- Pieces starting lowercase: {m['lower_start']}%. ALL CAPS words: {fmt_list(m['caps_words'])}. Stretched words: {fmt_list(m['stretched'])}")
    L.append(f"- Laughter: {fmt_list(m['laugh'])}")
    L.append(f"- Hedges: {fmt_list(m['hedges'], True)}")
    L.append(f"- Intensifiers: {fmt_list(m['intens'], True)}")
    L.append(f"- Abbreviations: {fmt_list(m['abbrev'], True)}")
    L.append(f"- Swearing: {fmt_list(m['swears'], True)}")
    if ch in SPOKEN:
        L.append(f"- Spoken fillers: {fmt_list(m['fillers'], True)}")
    L.append(f"- Piece openers (first 2 words): {fmt_list(m['openers'])}")
    L.append(f"- Sentence first words: {fmt_list(m['sent_open'])}")
    L.append(f"- Piece closers (last 2 words): {fmt_list(m['closers'])}")
    L.append(f"- Most used content words: {fmt_list(m['content'])}")
    L += ["", "Repeated phrases (3+ times), with one example each:", ""]
    for g, c in m["grams"]:
        L.append(f"- \"{g}\" x{c}: {example(units, g)}")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--me", action="append", default=[], help="name as it appears in chats and transcripts; repeat for variants")
    ap.add_argument("--out", default="voice-work")
    ap.add_argument("--list-speakers", action="store_true")
    a = ap.parse_args()

    loaded = [load(f) for f in a.files]
    if a.list_speakers:
        for ch, units, path in loaded:
            c = collections.Counter(s for s, _ in units if s)
            print(f"{path} [{ch}]: " + (", ".join(f"{s} ({n})" for s, n in c.most_common(12)) or "no speaker labels, all treated as the author"))
        return
    if not a.me:
        raise SystemExit("Pass --me with the person's name as it appears in the chats (run --list-speakers first).")
    mes = [m.lower().strip() for m in a.me]

    by_ch = collections.defaultdict(list)
    log = []
    for ch, units, path in loaded:
        mine = [t for s, t in units if is_me(s, mes)]
        others = len(units) - len(mine)
        labelled = any(s for s, _ in units)
        log.append(f"- {os.path.basename(path)}: {ch}, {len(mine)} pieces kept"
                   + (f", {others} from other people dropped" if labelled else ", no speaker labels (all treated as theirs)"))
        if labelled and not mine:
            log[-1] += ". WARNING: no lines matched --me; check the name with --list-speakers"
        by_ch[ch].extend(mine)

    os.makedirs(a.out, exist_ok=True)
    out = ["# Voice fingerprint: the numbers", "",
           "Only the person's own words are counted. Rates are per 1,000 words, so channels compare fairly.",
           "Small samples (under ~500 words in a channel) make every number shaky.", "", "## Inputs", ""] + log + [""]
    order = [c for c in CHANNELS if c in by_ch]
    rows = ["| Channel | Words | Words/sentence (median) | Emoji/1k | Pieces with emoji | ! /1k | Questions |",
            "|---|---|---|---|---|---|---|"]
    results = {}
    for ch in order:
        m = measure(by_ch[ch])
        results[ch] = m
        bang = next((k for p, _, k in m["punct"] if p == "!"), 0)
        rows.append(f"| {ch} | {m['words']} | {m['sent_median']} | {m['emoji_per_k']} | {m['emoji_unit_share']}% | {bang} | {m['questions']}% |")
        with open(os.path.join(a.out, f"corpus-{ch}.txt"), "w", encoding="utf-8") as f:
            f.write("\n\n---\n\n".join(mask(u) for u in by_ch[ch]))
    allu = [u for ch in order for u in by_ch[ch]]
    if len(order) > 1:
        results["ALL"] = measure(allu)
    out += ["## Channels side by side", ""] + rows + [""]
    for ch in order + (["ALL"] if len(order) > 1 else []):
        out.append(report(ch, results[ch], allu if ch == "ALL" else by_ch[ch]))
    text = "\n".join(out)
    with open(os.path.join(a.out, "stats.md"), "w", encoding="utf-8") as f:
        f.write(text)
    total = sum(results[c]["words"] for c in order)
    print(f"Wrote {a.out}/stats.md and {len(order)} corpus files. {total} words of theirs across: {', '.join(order)}.")
    print("\n".join(log))


if __name__ == "__main__":
    main()
