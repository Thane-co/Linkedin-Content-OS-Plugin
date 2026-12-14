#!/usr/bin/env python3
"""Helpers for the LinkedIn company Page optimizer. No dependencies.

  page_tools.py check page.json [--voice voice.md]
      Character limits, AI tells, voice "Never" phrases, missing UTM tags, a bare home-page
      button. Exit 1 on errors.

  page_tools.py utm <url> --content <placement> [--campaign company-page]
      The URL with utm_source=linkedin, utm_medium=company_page, utm_campaign, utm_content.


page.json shape (all text exactly as it will appear on LinkedIn):
{
  "goal": "followers|leads|sales",
  "name": "...",
  "tagline": "...", "tagline_options": ["...", "..."],
  "overview_full": "...", "overview_short": "...",
  "button": {"type": "Visit website|Contact us|Learn more|Register|Sign up|Custom", "url": "..."},
  "website": "...",
  "specialties": ["...", "..."],
  "cover": {"main": "...", "proof": "...", "cta": "..."},
  "pinned_post": {"text": "...", "url": "..."},
  "services": [{"name": "...", "description": "..."}],
  "lead_form": {"offer": "...", "headline": "...", "owner": "..."}
}
"""
import argparse
import json
import re
import sys
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

# Checked November 2026. LinkedIn changes these; confirm in the Page admin view.
LIMITS = {
    "name": 100,
    "tagline": 120,
    "overview_full": 2000,
    "overview_short": 700,
    "pinned_post.text": 3000,
}
MAX_SPECIALTIES = 20
COVER_MAIN_WORDS = 12
AI_TELLS = [
    "\u2014", "\u2013", "passionate about", "unlock", "leverage", "game-changer", "game changer",
    "delve", "synergy", "cutting-edge", "in today's fast-paced", "elevate", "empower",
    "it's not just", "isn't just", "seamless", "world-class", "thought leader",
    "solutions provider", "best-in-class", "one-stop shop",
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


def is_bare_home(url):
    p = urlparse(url)
    return bool(p.netloc) and p.path in ("", "/")


def cmd_check(args):
    p = json.load(open(args.page, encoding="utf-8"))
    errors, warnings = [], []
    limits = dict(LIMITS)
    texts = {k: get(p, k) for k in limits}
    for i, t in enumerate(p.get("tagline_options", [])):
        key = f"tagline_options[{i}]"
        texts[key], limits[key] = t, LIMITS["tagline"]
    for key, text in texts.items():
        n = len(text)
        if not text and key in ("tagline", "overview_full"):
            errors.append(f"{key}: empty")
        elif n > limits[key]:
            errors.append(f"{key}: {n} characters, limit {limits[key]}")
        elif text:
            print(f"{key}: {n}/{limits[key]}")
    if p.get("overview_full"):
        lines = [l for l in p["overview_full"].splitlines() if l.strip()][:3]
        print("overview before 'see more' (about 3 lines):", " / ".join(lines))
    main = get(p, "cover.main")
    if main and len(main.split()) > COVER_MAIN_WORDS:
        warnings.append(f"cover.main: {len(main.split())} words, keep it to {COVER_MAIN_WORDS}")
    specs = p.get("specialties", [])
    if len(specs) > MAX_SPECIALTIES:
        errors.append(f"specialties: {len(specs)}, limit {MAX_SPECIALTIES}")
    elif not specs:
        warnings.append("specialties: none")
    button_url = get(p, "button.url")
    if not button_url:
        warnings.append("button: no URL")
    elif is_bare_home(button_url) and p.get("goal") in ("leads", "sales"):
        warnings.append(f"button points at the home page for a {p['goal']} goal: {button_url}")
    if p.get("goal") in ("leads", "sales") and not p.get("pinned_post", {}).get("text"):
        warnings.append("pinned_post: empty")
    all_text = json.dumps(p, ensure_ascii=False).lower()
    for tell in AI_TELLS:
        if tell.lower() in all_text:
            warnings.append(f"AI tell found: {tell if tell.isascii() else 'em or en dash'!r} (keep only if the brand voice uses it)")
    for phrase in voice_never(args.voice) if args.voice else []:
        if phrase in all_text:
            errors.append(f"voice Never phrase found: {phrase!r}")
    for u in [button_url, get(p, "website"), get(p, "pinned_post.url")]:
        if u and "utm_" not in u:
            warnings.append(f"no UTM tags: {u}")
    for w in warnings:
        print("WARN", w)
    for e in errors:
        print("ERROR", e)
    sys.exit(1 if errors else 0)


def cmd_utm(args):
    parts = urlparse(args.url)
    q = dict(parse_qsl(parts.query))
    q.update({"utm_source": "linkedin", "utm_medium": "company_page",
              "utm_campaign": args.campaign, "utm_content": args.content})
    print(urlunparse(parts._replace(query=urlencode(q))))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("page")
    c.add_argument("--voice")
    u = sub.add_parser("utm")
    u.add_argument("url")
    u.add_argument("--content", required=True)
    u.add_argument("--campaign", default="company-page")
    args = ap.parse_args()
    {"check": cmd_check, "utm": cmd_utm}[args.cmd](args)


if __name__ == "__main__":
    main()
