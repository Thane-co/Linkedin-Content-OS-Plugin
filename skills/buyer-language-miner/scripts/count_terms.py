#!/usr/bin/env python3
"""Count words and phrases across buyer-language source files.

Usage:
  python3 count_terms.py <folder> [--top 40] [--min-sources 1] [--json]

<folder> holds plain-text files prepared by the skill, one per source, named
  <track>__<source-id>.txt
where <track> is one of:
  buyer   = only what buyers said or wrote (call turns, RFP requirements, tickets, reviews, LinkedIn)
  seller  = the company's own marketing copy (website, one-pagers, decks)
  won     = text from proposals that won
  comp    = competitor marketing copy (optional)

Prints, per track: top single words, 2-word, 3-word and 4-word phrases with
mentions (total times said) and sources (how many files used it).
Also prints the overlap: buyer phrases that the seller copy never uses, and
seller phrases buyers never use.
"""
import sys, os, re, json, argparse
from collections import Counter, defaultdict

STOP = set("""a about above after again against all am an and any are aren't as at be because been before being below
between both but by can can't cannot could couldn't did didn't do does doesn't doing don't down during each few for from
further had hadn't has hasn't have haven't having he he'd he'll he's her here here's hers herself him himself his how
how's i i'd i'll i'm i've if in into is isn't it it's its itself let's me more most mustn't my myself no nor not of off
on once only or other ought our ours ourselves out over own same shan't she she'd she'll she's should shouldn't so some
such than that that's the their theirs them themselves then there there's these they they'd they'll they're they've this
those through to too under until up very was wasn't we we'd we'll we're we've were weren't what what's when when's where
where's which while who who's whom why why's with won't would wouldn't you you'd you'll you're you've your yours yourself
yourselves um uh yeah okay ok like just really so well know mean think gonna got get also yes thing things lot kind sort
going right one two us said says say""".split())

def tokens(text):
    text = text.lower().replace("’", "'")
    return re.findall(r"[a-z0-9][a-z0-9'\-\./]*[a-z0-9]|[a-z0-9]", text)

def ngrams(toks, n):
    out = []
    for i in range(len(toks) - n + 1):
        g = toks[i:i + n]
        if g[0] in STOP or g[-1] in STOP:
            continue
        if n == 1 and (g[0] in STOP or len(g[0]) < 3 or g[0].isdigit()):
            continue
        out.append(" ".join(g))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--top", type=int, default=40)
    ap.add_argument("--min-sources", type=int, default=1)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    mentions = defaultdict(lambda: defaultdict(Counter))   # track -> n -> Counter
    sources = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))  # track -> n -> term -> {src}
    files = defaultdict(int)
    for fn in sorted(os.listdir(a.folder)):
        if not fn.endswith(".txt") or "__" not in fn:
            continue
        track, src = fn[:-4].split("__", 1)
        files[track] += 1
        toks = tokens(open(os.path.join(a.folder, fn), encoding="utf-8", errors="ignore").read())
        for n in (1, 2, 3, 4):
            for g in ngrams(toks, n):
                mentions[track][n][g] += 1
                sources[track][n][g].add(src)

    result = {"files": dict(files), "tracks": {}}
    for track in mentions:
        result["tracks"][track] = {}
        for n in (1, 2, 3, 4):
            rows = [(t, c, len(sources[track][n][t])) for t, c in mentions[track][n].items()
                    if len(sources[track][n][t]) >= a.min_sources and (n == 1 or c >= 2)]
            rows.sort(key=lambda r: (-r[2], -r[1], r[0]))
            result["tracks"][track][f"{n}-word"] = [{"term": t, "mentions": c, "sources": s} for t, c, s in rows[:a.top]]

    # Gaps between buyer and seller language (2-4 word phrases)
    def phrase_set(track, min_src):
        out = {}
        for n in (2, 3, 4):
            for t, c in mentions[track][n].items():
                s = len(sources[track][n][t])
                if s >= min_src and c >= 2:
                    out[t] = (c, s)
        return out
    if "buyer" in mentions and "seller" in mentions:
        b = phrase_set("buyer", max(2, a.min_sources)); sl = phrase_set("seller", 1)
        seller_all = set(mentions["seller"][2]) | set(mentions["seller"][3]) | set(mentions["seller"][4])
        buyer_all = set(mentions["buyer"][2]) | set(mentions["buyer"][3]) | set(mentions["buyer"][4])
        result["buyer_not_seller"] = sorted([{"term": t, "mentions": v[0], "sources": v[1]} for t, v in b.items() if t not in seller_all],
                                            key=lambda r: (-r["sources"], -r["mentions"]))[:a.top]
        result["seller_not_buyer"] = sorted([{"term": t, "mentions": v[0]} for t, v in sl.items() if t not in buyer_all],
                                            key=lambda r: -r["mentions"])[:a.top]

    if a.json:
        print(json.dumps(result, indent=1)); return
    print("Files per track:", dict(files))
    for track, grams in result["tracks"].items():
        print(f"\n===== {track.upper()} =====")
        for k, rows in grams.items():
            print(f"\n-- {k} (term | mentions | sources) --")
            for r in rows:
                print(f"{r['term']} | {r['mentions']} | {r['sources']}")
    for key in ("buyer_not_seller", "seller_not_buyer"):
        if key in result:
            print(f"\n===== {key.replace('_', ' ').upper()} =====")
            for r in result[key]:
                print(" | ".join(str(v) for v in r.values()))

if __name__ == "__main__":
    main()
