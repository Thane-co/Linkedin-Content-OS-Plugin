#!/usr/bin/env python3
"""Turn one tab's Markdown into Google Docs API requests that write it into an EMPTY tab.

Usage:
  python3 md2docs.py <tab.md> --tab <tabId> --revision <revisionId> [--start N] > requests.json

Pass the output as the `requests` and `writeControl` of one Docs `update_doc` call (the
connector's batchUpdate). The tab must be new and empty: a fresh tab holds one empty
paragraph, so writing starts at index 1.

Covers what the ICP study tabs use: # to ###### headings, paragraphs, - and 1. lists (one
level), pipe tables (header row bold), > quotes (italic, indented), **bold**, *italic*,
[text](url) links. No dependencies.

How positions are tracked: content is written front to back, always into the empty last
paragraph, so every index computed for a block stays valid for the rest of the batch.
Table layout follows the Google Workspace helper (docs_index.py new-table), measured on live
Google Docs: inserted at index i, the table starts at S = i + 1, cell (r, c)'s paragraph
starts at S + 3 + r * (2C + 1) + 2c, and the paragraph after the table starts at
S + 2 + R * (2C + 1). Inserting into the empty last paragraph leaves one empty paragraph
above each table, which Google keeps before every table anyway.
"""
import argparse
import json
import re
import sys


def u16(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


INLINE = re.compile(
    r"\[(?P<ltext>[^\]]+)\]\((?P<url>https?://[^)\s]+)\)"
    r"|\*\*(?P<bold>.+?)\*\*"
    r"|(?<![\w*])\*(?P<ital>[^*\s](?:.*?[^*\s])?)\*(?![\w*])"
    r"|`(?P<code>[^`]+)`"
)


def inline(md: str):
    """Strip inline Markdown. Returns (plain text, [(start, end, kind, url)]) in UTF-16 offsets."""
    out, spans, pos, at = [], [], 0, 0
    for m in INLINE.finditer(md):
        before = md[pos:m.start()]
        out.append(before)
        at += u16(before)
        if m.group("ltext") is not None:
            txt, kind, url = m.group("ltext"), "link", m.group("url")
        elif m.group("bold") is not None:
            txt, kind, url = m.group("bold"), "bold", None
        elif m.group("ital") is not None:
            txt, kind, url = m.group("ital"), "italic", None
        else:
            txt, kind, url = m.group("code"), None, None
        # one level of nesting: bold or link text may itself carry italic/bold markers
        inner, inner_spans = inline(txt) if kind in ("bold", "link") else (txt, [])
        out.append(inner)
        n = u16(inner)
        if kind:
            spans.append((at, at + n, kind, url))
        spans += [(at + s, at + e, k, u) for s, e, k, u in inner_spans]
        at += n
        pos = m.end()
    out.append(md[pos:])
    return "".join(out), spans


def cells(row: str):
    row = row.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|"):
        row = row[:-1]
    return [c.strip() for c in row.split("|")]


def parse(md: str):
    """Blocks: ('p', style, text) paragraphs grouped into runs, and ('table', rows)."""
    lines = md.splitlines()
    blocks, i = [], 0
    while i < len(lines):
        s = lines[i].strip()
        if not s or re.match(r"^(-{3,}|\*{3,}|_{3,})$", s):
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            blocks.append(("p", f"HEADING_{len(m.group(1))}", m.group(2)))
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|?\s*:?-{3,}", lines[i + 1].strip()):
            rows = [cells(s)]
            i += 2
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            width = max(len(r) for r in rows)
            blocks.append(("table", [r + [""] * (width - len(r)) for r in rows]))
            continue
        lm = re.match(r"^([-*]|\d+\.)\s+(.*)$", s)
        if lm:
            kind = "OL" if lm.group(1)[0].isdigit() else "UL"
            while i < len(lines):
                lm = re.match(r"^([-*]|\d+\.)\s+(.*)$", lines[i].strip())
                if not lm or ("OL" if lm.group(1)[0].isdigit() else "UL") != kind:
                    break
                item = lm.group(2)
                i += 1
                while (i < len(lines) and lines[i].startswith(("  ", "\t")) and lines[i].strip()
                       and not re.match(r"^([-*]|\d+\.)\s+", lines[i].strip())):
                    item += " " + lines[i].strip()
                    i += 1
                blocks.append(("p", kind, item))
            continue
        if s.startswith(">"):
            while i < len(lines) and lines[i].strip().startswith(">"):
                blocks.append(("p", "QUOTE", lines[i].strip()[1:].strip()))
                i += 1
            continue
        buf = [s]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,6}\s|\||>|[-*]\s|\d+\.\s)", lines[i].strip()):
            buf.append(lines[i].strip())
            i += 1
        blocks.append(("p", "NORMAL", " ".join(buf)))
    return blocks


def build(md: str, tab: str, start: int = 1):
    def loc(index):
        return {"index": index, "tabId": tab}

    def rng(start, end):
        return {"startIndex": start, "endIndex": end, "tabId": tab}

    reqs = []
    cur = start  # start of the empty last paragraph, where the next block is written
    blocks = parse(md)
    k = 0
    while k < len(blocks):
        if blocks[k][0] == "table":
            rows = blocks[k][1]
            k += 1
            n_rows, n_cols = len(rows), len(rows[0])
            plain = [[inline(c)[0] for c in r] for r in rows]
            start = cur + 1
            stride = 2 * n_cols + 1

            def cell_para(r, c):
                return start + 3 + r * stride + 2 * c

            after = start + 2 + n_rows * stride
            reqs.append({"insertTable": {"rows": n_rows, "columns": n_cols, "location": loc(cur)}})
            for r in range(n_rows - 1, -1, -1):
                for c in range(n_cols - 1, -1, -1):
                    if plain[r][c]:
                        reqs.append({"insertText": {"location": loc(cell_para(r, c)), "text": plain[r][c]}})
            # Final cell positions: each cell is shifted by the text of every earlier cell.
            shift = 0
            total = 0
            for r in range(n_rows):
                for c in range(n_cols):
                    s = cell_para(r, c) + shift
                    n = u16(plain[r][c])
                    if n and r == 0:
                        reqs.append({"updateTextStyle": {"range": rng(s, s + n), "textStyle": {"bold": True}, "fields": "bold"}})
                    elif n:
                        for a, b, kind, url in inline(rows[r][c])[1]:
                            style, fields = ({"link": {"url": url}}, "link") if kind == "link" else ({kind: True}, kind)
                            reqs.append({"updateTextStyle": {"range": rng(s + a, s + b), "textStyle": style, "fields": fields}})
                    shift += n
                    total += n
            cur = after + total
            continue

        # A run of consecutive paragraphs goes in with one insertText.
        run = []
        while k < len(blocks) and blocks[k][0] == "p":
            run.append(blocks[k])
            k += 1
        text_parts, paras = [], []
        at = cur
        for _, style, md_text in run:
            plain, spans = inline(md_text)
            text_parts.append(plain + "\n")
            paras.append((at, at + u16(plain), style, spans))
            at += u16(plain) + 1
        run_start, run_end = cur, at
        reqs.append({"insertText": {"location": loc(cur), "text": "".join(text_parts)}})
        # Inserted text copies the style around it; reset the run, then style it.
        reqs.append({"updateParagraphStyle": {"range": rng(run_start, run_end),
                                              "paragraphStyle": {"namedStyleType": "NORMAL_TEXT", "indentStart": {"unit": "PT"}, "indentFirstLine": {"unit": "PT"}},
                                              "fields": "namedStyleType,indentStart,indentFirstLine"}})
        reqs.append({"deleteParagraphBullets": {"range": rng(run_start, run_end)}})
        reqs.append({"updateTextStyle": {"range": rng(run_start, run_end), "textStyle": {},
                                         "fields": "bold,italic,link"}})
        for s, e, style, _ in paras:
            if style.startswith("HEADING_"):
                reqs.append({"updateParagraphStyle": {"range": rng(s, e + 1), "paragraphStyle": {"namedStyleType": style},
                                                      "fields": "namedStyleType"}})
            elif style == "QUOTE":
                reqs.append({"updateParagraphStyle": {"range": rng(s, e + 1),
                                                      "paragraphStyle": {"indentStart": {"magnitude": 24, "unit": "PT"},
                                                                         "indentFirstLine": {"magnitude": 24, "unit": "PT"}},
                                                      "fields": "indentStart,indentFirstLine"}})
                if e > s:
                    reqs.append({"updateTextStyle": {"range": rng(s, e), "textStyle": {"italic": True}, "fields": "italic"}})
        # Lists: one createParagraphBullets per consecutive group of the same kind.
        g = 0
        while g < len(paras):
            kind = paras[g][2]
            if kind in ("UL", "OL"):
                h = g
                while h + 1 < len(paras) and paras[h + 1][2] == kind:
                    h += 1
                preset = "BULLET_DISC_CIRCLE_SQUARE" if kind == "UL" else "NUMBERED_DECIMAL_ALPHA_ROMAN"
                reqs.append({"createParagraphBullets": {"range": rng(paras[g][0], paras[h][1]), "bulletPreset": preset}})
                g = h + 1
            else:
                g += 1
        for s, _, _, spans in paras:
            for a, b, kind, url in spans:
                style, fields = ({"link": {"url": url}}, "link") if kind == "link" else ({kind: True}, kind)
                reqs.append({"updateTextStyle": {"range": rng(s + a, s + b), "textStyle": style, "fields": fields}})
        cur = run_end
    return reqs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("markdown")
    ap.add_argument("--tab", required=True, help="tabId of the empty tab to fill")
    ap.add_argument("--revision", help="revisionId from a read taken after your last write")
    ap.add_argument("--start", type=int, default=1,
                    help="index of the tab's empty last paragraph (body end index - 1); 1 for a new tab. "
                         "Use it to send a long tab in two parts.")
    args = ap.parse_args()
    with open(args.markdown, encoding="utf-8") as f:
        reqs = build(f.read(), args.tab, args.start)
    out = {"requests": reqs}
    if args.revision:
        out["writeControl"] = {"requiredRevisionId": args.revision}
    else:
        print("no --revision: add writeControl.requiredRevisionId from a fresh read before sending", file=sys.stderr)
    json.dump(out, sys.stdout, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
