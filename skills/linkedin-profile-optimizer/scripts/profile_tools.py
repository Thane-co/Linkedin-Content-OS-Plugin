#!/usr/bin/env python3
"""Helpers for the LinkedIn profile optimizer. No dependencies.

  profile_tools.py check profile.json [--voice voice.md]
      Character limits, AI tells, voice.md "Never" phrases, missing UTM tags. Exit 1 on errors.

  profile_tools.py utm <url> --content <placement> [--campaign profile]
      The URL with utm_source=linkedin, utm_medium=profile, utm_campaign, utm_content.


profile.json shape (all text exactly as it will appear on LinkedIn):
{
  "goal": "followers|leads|sales",
  "headline": "...", "headline_options": ["...", "..."],
  "about_full": "...", "about_short": "...",
  "experience_current": {"title": "...", "description": "..."},
  "banner": {"main": "...", "proof": "...", "cta": "..."},
  "link": {"url": "...", "text": "..."},
  "featured": [{"title": "...", "description": "...", "url": "..."}],
  "skills": ["...", "..."]
}
"""
import argparse
import json
import re
import sys
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

LIMITS = {
    "headline": 220,
    "about_full": 2600,
    "about_short": 1300,
    "experience_current.title": 100,
    "experience_current.description": 2000,
}
AI_TELLS = [
    "\u2014", "\u2013", "passionate about", "unlock", "leverage", "game-changer", "game changer",
    "delve", "synergy", "cutting-edge", "in today's fast-paced", "elevate", "empower",
    "it's not just", "isn't just", "seamless", "world-class", "thought leader",
]


def get(d, path):
    for part in path.split("."):
        d = d.get(part, "") if isinstance(d, dict) else ""
    return d or ""


def voice_never(path):
    """Quoted phrases from the voice file's '## Never' section.

    On each line only quotes before "instead", "rather", "use", "say", "try" or an arrow
    count, so `- "utilize" (say "use" instead)` bans "utilize" and not "use".
    """
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return []
    m = re.search(r"^##\s+Never\b(.*?)(?=^##\s|\Z)", text, re.S | re.M)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        line = re.split(r"\b(?:instead|rather|use|say|try)\b|->|→", line, maxsplit=1, flags=re.I)[0]
        out += [p.lower() for p in re.findall(r"[\"“]([^\"”]{2,60})[\"”]", line)]
    return out


def cmd_check(args):
    p = json.load(open(args.profile, encoding="utf-8"))
    errors, warnings = [], []
    texts = {k: get(p, k) for k in LIMITS}
    for i, h in enumerate(p.get("headline_options", [])):
        texts[f"headline_options[{i}]"] = h
        LIMITS[f"headline_options[{i}]"] = 220
    for key, text in texts.items():
        n = len(text)
        if not text and key in ("headline", "about_full"):
            errors.append(f"{key}: empty")
        elif n > LIMITS[key]:
            errors.append(f"{key}: {n} characters, limit {LIMITS[key]}")
        else:
            print(f"{key}: {n}/{LIMITS[key]}")
    if p.get("headline"):
        print(f"headline first 60 characters: {p['headline'][:60]!r}")
    if p.get("about_full"):
        lines = [l for l in p["about_full"].splitlines() if l.strip()][:3]
        print("about before 'see more' (about 3 lines):", " / ".join(lines))
    never = voice_never(args.voice) if args.voice else []
    all_text = json.dumps(p, ensure_ascii=False).lower()
    for tell in AI_TELLS:
        if tell.lower() in all_text:
            warnings.append(f"AI tell found: {tell if tell.isascii() else 'em or en dash'!r} (keep only if voice.md shows the person uses it)")
    for phrase in never:
        if phrase in all_text:
            errors.append(f"voice.md Never phrase found: {phrase!r}")
    feats = p.get("featured", [])
    if len(feats) > 3:
        warnings.append(f"featured: {len(feats)} items, the checklist says 2 to 3")
    urls = [get(p, "link.url")] + [f.get("url", "") for f in feats]
    for u in urls:
        if u and "utm_" not in u:
            warnings.append(f"no UTM tags: {u}")
    if len(p.get("skills", [])) != 5:
        warnings.append(f"skills: {len(p.get('skills', []))}, expected 5")
    for w in warnings:
        print("WARN", w)
    for e in errors:
        print("ERROR", e)
    sys.exit(1 if errors else 0)


def cmd_utm(args):
    parts = urlparse(args.url)
    q = dict(parse_qsl(parts.query))
    q.update({"utm_source": "linkedin", "utm_medium": "profile",
              "utm_campaign": args.campaign, "utm_content": args.content})
    print(urlunparse(parts._replace(query=urlencode(q))))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("profile")
    c.add_argument("--voice")
    u = sub.add_parser("utm")
    u.add_argument("url")
    u.add_argument("--content", required=True)
    u.add_argument("--campaign", default="profile")
    args = ap.parse_args()
    {"check": cmd_check, "utm": cmd_utm}[args.cmd](args)


if __name__ == "__main__":
    main()
