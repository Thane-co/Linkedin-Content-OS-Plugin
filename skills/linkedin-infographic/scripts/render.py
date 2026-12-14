#!/usr/bin/env python3
"""Fill a wireframe, apply the brand, and export a 1080x1350 PNG (and optionally a GIF).

Usage:
  python3 scripts/render.py <wireframe.html> --list-slots
  python3 scripts/render.py <wireframe.html> --out <name> --brand linkedin-brand/infographic-brand.json --slots slots.json [--gif] [--loop]
  python3 scripts/render.py <finished.html> --out <name> [--gif]       (render as is, no fill)

What it does:
  1. Fill: every data-slot element gets its text from slots.json ({"title": "...", ...}).
     A slot set to null is hidden. "_hide_reveal": [6, 7] hides the blocks with those
     data-reveal numbers (for a wireframe with more cards than the post has items).
     Footer slots come from the brand file: footer-name, footer-cta, footer-avatar.
  2. Brand: injects a :root override of the wireframe's CSS variables from the brand file,
     plus the Google Font link. No hand edits to the HTML.
  3. Export: <name>.html, <name>.png at exactly 1080x1350 (Playwright, else Chrome headless).
     --gif also writes <name>.gif: frame 1 is the whole graphic in grey at 80% opacity, then
     blocks light up one at a time in data-reveal order and stay lit. Plays once and stops
     on the finished frame (--loop to repeat). Needs Playwright and ffmpeg.

Exit 1 on a hard problem (slot over its data-max, wrong export size, missing tool).
Standard library only, plus Playwright (Python) when available. Pillow is used if present.
"""
import argparse, base64, colorsys, html, json, os, re, shutil, struct, subprocess, sys, tempfile
from pathlib import Path

W, H = 1080, 1350
RADIUS = {"rounded": "16px", "soft": "8px", "square": "2px"}
problems, notes = [], []


# ---------- colors ----------
def hex_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02X}" for c in rgb)


def mix(a, b, t):
    """t of color b mixed into color a."""
    ra, rb = hex_rgb(a), hex_rgb(b)
    return rgb_hex(tuple(x + (y - x) * t for x, y in zip(ra, rb)))


def lum(h):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (ch(c) for c in hex_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def shift_hue(h, deg):
    r, g, b = (c / 255 for c in hex_rgb(h))
    hh, l, s = colorsys.rgb_to_hls(r, g, b)
    r, g, b = colorsys.hls_to_rgb((hh + deg / 360) % 1, l, s)
    return rgb_hex((r * 255, g * 255, b * 255))


# ---------- brand ----------
def brand_tokens(brand):
    c = brand.get("colors", {})
    bg = c.get("bg") or c.get("page_bg") or "#F4F4F2"
    ink = c.get("ink") or ("#F5F5F5" if lum(bg) < 0.3 else "#16181D")
    dark = lum(bg) < 0.3
    surface = c.get("surface") or mix(bg, "#FFFFFF", 0.10 if dark else 0.6)
    accent = c.get("accent") or ink
    t = {
        "--bg": bg,
        "--surface": surface,
        "--ink": ink,
        "--muted": c.get("muted") or mix(ink, bg, 0.38),
        "--accent": accent,
        "--accent-2": c.get("accent_2") or shift_hue(accent, 30),
        "--accent-3": c.get("accent_3") or shift_hue(accent, -30),
        "--hairline": c.get("hairline") or mix(bg, ink, 0.16),
        "--radius": RADIUS.get(brand.get("corner_style", "soft"), "8px"),
    }
    # Extra, optional: readable text on the accent (footer bar). Wireframes may use it.
    t["--on-accent"] = "#FFFFFF" if contrast("#FFFFFF", accent) >= contrast("#111111", accent) else "#111111"
    font = brand.get("font") or "Inter"
    label = brand.get("label_font")  # unset keeps the wireframe's own label font
    t["--font"] = f"'{font}', -apple-system, 'Helvetica Neue', Arial, sans-serif"
    if label:
        t["--label-font"] = f"'{label}', -apple-system, 'Helvetica Neue', Arial, sans-serif"
    for a, b, need, what in [("--ink", "--bg", 7, "text on page"), ("--ink", "--surface", 7, "text on cards"),
                             ("--muted", "--bg", 4.5, "muted text on page")]:
        r = contrast(t[a], t[b])
        if r < need:
            notes.append(f"contrast {what} is {r:.1f}:1 (want {need}:1). Change lightness, not hue, and tell the person.")
    fonts = []
    for f in dict.fromkeys(x for x in [font, label] if x):
        if f.lower() not in ("arial", "helvetica", "georgia", "system-ui"):
            fonts.append("family=" + f.replace(" ", "+") + ":wght@" + brand.get("font_weights", "400;500;600;700;800;900"))
    link = ""
    if fonts:
        link = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
                '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
                f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{"&".join(fonts)}&display=swap">')
    return t, link


def avatar_src(brand, brand_dir):
    f = brand.get("avatar")
    p = (brand_dir / f) if f else None
    if p and p.is_file():
        data = p.read_bytes()
        mime = "image/png" if data[:4] == b"\x89PNG" else "image/webp" if data[8:12] == b"WEBP" else "image/jpeg"
        return f"data:{mime};base64," + base64.b64encode(data).decode()
    if f:
        notes.append(f"avatar file {f} not found next to the brand file, using initials")
    name = brand.get("name") or "?"
    initials = "".join(w[0] for w in name.split()[:2]).upper() or "?"
    c = brand.get("colors", {})
    ink = c.get("ink") or "#16181D"
    bg = c.get("bg") or c.get("page_bg") or "#FFFFFF"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="{ink}"/>'
           f'<text x="50" y="50" dy=".35em" text-anchor="middle" font-family="Arial, sans-serif" font-weight="800" '
           f'font-size="40" fill="{bg}">{html.escape(initials)}</text></svg>')
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


# ---------- slots ----------
ATTRS = r"""(?:[^>"']|"[^"]*"|'[^']*')*"""  # tag attributes, even with ">" inside quotes
SLOT_RE = r'(<(\w+)\b' + ATTRS + r'\bdata-slot="{name}"' + ATTRS + r'>)(.*?)(</\2\s*>)'


def list_slots(doc):
    out = []
    for m in re.finditer(r'<(\w+)\b(' + ATTRS + r'\bdata-slot="([^"]+)"' + ATTRS + r')>', doc):
        mx = re.search(r'data-max="(\d+)"', m.group(2))
        rev = re.search(r'data-reveal="(\d+)"', m.group(2))
        inner = re.match(r"(.*?)</" + m.group(1), doc[m.end():], re.S)
        text = re.sub(r"<[^>]+>", "", inner.group(1)).strip() if inner and m.group(1) != "img" else ""
        out.append((m.group(3), int(mx.group(1)) if mx else None, rev.group(1) if rev else "", text))
    return out


def fill(doc, slots, brand, brand_dir):
    maxes = {n: mx for n, mx, _, _ in list_slots(doc)}
    hide_css = []
    if brand is not None:
        slots.setdefault("footer-name", brand.get("name") or "[Your name]")
        slots.setdefault("footer-cta", brand.get("footer_cta") or "Follow for more")
    for name, text in slots.items():
        if name == "_hide_reveal":
            hide_css += [f'[data-reveal="{n}"]{{display:none!important}}' for n in text]
            continue
        if name not in maxes:
            notes.append(f"slot '{name}' is not in this wireframe, ignored")
            continue
        if text is None:
            hide_css.append(f'[data-slot="{name}"]{{display:none!important}}')
            continue
        text = str(text)
        if maxes[name] and len(text) > maxes[name]:
            problems.append(f"slot '{name}' is {len(text)} chars, max {maxes[name]}: shorten it")
        safe = html.escape(text).replace("\n", "<br>")
        doc, n = re.subn(SLOT_RE.format(name=re.escape(name)), lambda m: m.group(1) + safe + m.group(4), doc, flags=re.S)
    if brand is not None and re.search(r'data-slot="footer-avatar"', doc):
        src = avatar_src(brand, brand_dir)
        def put_src(m):
            tag = re.sub(r"""\ssrc=("[^"]*"|'[^']*')""", "", m.group(0))
            return re.sub(r"\s*/?>$", f' src="{src}">', tag)
        doc = re.sub(r'<img\b' + ATTRS + r'\bdata-slot="footer-avatar"' + ATTRS + '>', put_src, doc)
    left = [n for n, _, _, t in list_slots(doc) if t.startswith("[") and t.endswith("]")
            and n not in slots]
    if left:
        notes.append("placeholder slots left (fine if their block is hidden, else fill or null them): " + ", ".join(left))
    return doc, "".join(hide_css)


def inject_head(doc, extra):
    if re.search(r"</head>", doc, re.I):
        return re.sub(r"</head>", lambda m: extra + "</head>", doc, count=1, flags=re.I)
    return extra + doc


# ---------- export ----------
def png_size(p):
    with open(p, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def gif_size(p):
    with open(p, "rb") as f:
        head = f.read(10)
    return struct.unpack("<HH", head[6:10])


FIND_CANVAS = """() => {
  const all = [document.body, ...document.body.querySelectorAll('*')];
  const hit = all.find(e => { const r = e.getBoundingClientRect();
    return Math.round(r.width) === %d && Math.round(r.height) === %d; });
  (hit || document.body).setAttribute('data-ig-canvas', '1');
  return !!hit;
}""" % (W, H)

REVEAL_CSS = """
[data-reveal]{transition:none!important;animation:none!important}
html.ig-anim [data-reveal]:not(.ig-on):not(.ig-half){filter:grayscale(1);opacity:.8}
html.ig-anim [data-reveal].ig-half{filter:grayscale(.5);opacity:.9}
"""


def open_page(pw, path):
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": W + 200, "height": H + 200}, device_scale_factor=1)
    pg.goto(Path(path).resolve().as_uri())
    try:
        pg.wait_for_load_state("networkidle", timeout=15000)
    except Exception:
        notes.append("page did not settle in 15 s (offline? the font may be a fallback)")
    pg.evaluate("document.fonts.ready.then(() => true)")
    if not pg.evaluate(FIND_CANVAS):
        problems.append("no 1080x1350 element found in the page; the wireframe must have a fixed 1080x1350 canvas")
    return b, pg


def render_png_playwright(path, png):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b, pg = open_page(pw, path)
        pg.locator("[data-ig-canvas]").first.screenshot(path=str(png))
        b.close()


def find_chrome():
    for c in ["google-chrome", "chromium", "chromium-browser", "chrome"]:
        if shutil.which(c):
            return shutil.which(c)
    for c in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Chromium.app/Contents/MacOS/Chromium",
              r"C:\Program Files\Google\Chrome\Application\chrome.exe"]:
        if os.path.exists(c):
            return c
    return None


def render_png_chrome(path, png):
    chrome = find_chrome()
    if not chrome:
        return False
    doc = Path(path).read_text(encoding="utf-8")
    doc = inject_head(doc, "<style>html,body{margin:0!important;padding:0!important;display:block!important;"
                           "overflow:hidden!important}body>*:first-child{margin:0!important}</style>")
    tmp = Path(path).with_suffix(".chrome-tmp.html")
    tmp.write_text(doc, encoding="utf-8")
    subprocess.run([chrome, "--headless=new", "--hide-scrollbars", "--force-device-scale-factor=1",
                    f"--window-size={W},{H}", "--virtual-time-budget=8000", f"--screenshot={png}",
                    tmp.resolve().as_uri()], capture_output=True, timeout=90)
    tmp.unlink(missing_ok=True)
    return Path(png).exists()


def render_gif(path, gif, loop):
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        problems.append("ffmpeg is not installed, so no GIF. Offer the PNG only; install ffmpeg only if the person says yes.")
        return
    from playwright.sync_api import sync_playwright
    work = Path(tempfile.mkdtemp(prefix="ig-gif-"))
    frames = []  # (file, seconds)
    with sync_playwright() as pw:
        b, pg = open_page(pw, path)
        pg.add_style_tag(content=REVEAL_CSS)
        pg.evaluate("document.documentElement.classList.add('ig-anim')")
        steps = pg.evaluate("""() => [...new Set([...document.querySelectorAll('[data-reveal]')]
            .filter(e => getComputedStyle(e).display !== 'none')
            .map(e => Number(e.dataset.reveal)))].sort((a, b) => a - b)""")
        canvas = pg.locator("[data-ig-canvas]").first

        def shot(sec):
            f = work / f"f{len(frames):03d}.png"
            canvas.screenshot(path=str(f))
            frames.append((f, sec))

        shot(1.0)
        for n in steps:
            sel = f'[data-reveal="{n}"]'
            pg.evaluate("s => document.querySelectorAll(s).forEach(e => e.classList.add('ig-half'))", sel)
            shot(0.08)
            pg.evaluate("s => document.querySelectorAll(s).forEach(e => { e.classList.remove('ig-half'); e.classList.add('ig-on') })", sel)
            shot(0.7)
        pg.evaluate("document.documentElement.classList.remove('ig-anim')")
        if steps:
            frames.pop()  # the last reveal frame is replaced by the clean finished frame
        shot(3.0)
        b.close()
    if not steps:
        notes.append("no data-reveal elements, so the GIF is a still frame")
    lst = work / "list.txt"
    lines = [f"file '{f}'\nduration {d}" for f, d in frames]
    lst.write_text("\n".join(lines) + "\n")
    pal = work / "palette.png"
    run = lambda args: subprocess.run([ffmpeg, "-v", "error", "-y", *args], capture_output=True, text=True)
    r1 = run(["-f", "concat", "-safe", "0", "-i", str(lst), "-vf", "palettegen=stats_mode=full", str(pal)])
    r2 = run(["-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(pal), "-lavfi",
              "paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle", "-fps_mode", "vfr",
              "-loop", "0" if loop else "-1",
              "-final_delay", str(int(frames[-1][1] * 100)), str(gif)])
    if r1.returncode or r2.returncode or not Path(gif).exists():
        problems.append("ffmpeg failed: " + (r1.stderr + r2.stderr).strip()[:300])
    shutil.rmtree(work, ignore_errors=True)


def compare_last_frame(gif, png):
    try:
        from PIL import Image, ImageChops, ImageStat
    except ImportError:
        notes.append("Pillow not installed: open the GIF and check the last frame by eye")
        return
    g = Image.open(gif)
    g.seek(g.n_frames - 1)
    a, b = g.convert("RGB"), Image.open(png).convert("RGB")
    if a.size != b.size:
        problems.append(f"GIF last frame is {a.size}, PNG is {b.size}")
        return
    diff = sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3
    msg = f"GIF last frame vs PNG: mean difference {diff:.1f} of 255 over {g.n_frames} frames"
    (notes if diff < 6 else problems).append(msg + ("" if diff < 6 else ": the finished frame does not match"))


# ---------- main ----------
def main():
    ap = argparse.ArgumentParser(description="Fill a wireframe, brand it, export 1080x1350 PNG and GIF.")
    ap.add_argument("html")
    ap.add_argument("--out", help="output name without extension, for example ai-myths")
    ap.add_argument("--brand", help="linkedin-brand/infographic-brand.json")
    ap.add_argument("--slots", help="JSON file: slot name to text")
    ap.add_argument("--gif", action="store_true", help="also write <out>.gif")
    ap.add_argument("--loop", action="store_true", help="GIF repeats forever (default: plays once)")
    ap.add_argument("--list-slots", action="store_true", help="print the wireframe's slots and limits")
    a = ap.parse_args()

    src = Path(a.html)
    doc = src.read_text(encoding="utf-8")
    if a.list_slots:
        print("| slot | max chars | placeholder |\n|---|---|---|")
        for n, mx, _, t in list_slots(doc):
            print(f"| {n} | {mx or ''} | {t[:60]} |")
        rev = sorted({int(x) for x in re.findall(r'data-reveal="(\d+)"', doc)})
        print(f"\nreveal blocks (GIF order): {', '.join(map(str, rev)) or 'none'}")
        return 0
    if not a.out:
        ap.error("--out is required")

    out_html = Path(a.out + ".html")
    if a.brand or a.slots:
        brand, brand_dir = None, Path(".")
        if a.brand:
            bp = Path(a.brand)
            brand, brand_dir = json.loads(bp.read_text(encoding="utf-8")), bp.parent
        slots = json.loads(Path(a.slots).read_text(encoding="utf-8")) if a.slots else {}
        doc, hide = fill(doc, slots, brand, brand_dir)
        head = ""
        if brand is not None:
            tokens, link = brand_tokens(brand)
            head += link + "<style>:root{" + ";".join(f"{k}:{v}" for k, v in tokens.items()) + "}"
            # Footer text always readable on the accent bar, whatever the wireframe says.
            head += ('[data-slot="footer-name"],[data-slot="footer-cta"]{color:var(--on-accent)!important}'
                     '[data-slot="footer-avatar"]{border-color:var(--on-accent)!important}</style>')
        if hide:
            head += f"<style>{hide}</style>"
        doc = inject_head(doc, head)
        out_html.write_text(doc, encoding="utf-8")
        page = out_html
    else:
        page = src
        if src.resolve() != out_html.resolve():
            shutil.copyfile(src, out_html)

    if problems:
        print("STOP, fix before export:\n- " + "\n- ".join(problems), file=sys.stderr)
        return 1

    png = Path(a.out + ".png")
    try:
        import playwright  # noqa: F401
        render_png_playwright(page, png)
        how = "Playwright"
    except ImportError:
        if a.gif:
            notes.append("Playwright (Python) is missing, so no GIF. PNG via Chrome only.")
            a.gif = False
        if not render_png_chrome(page, png):
            print("No Playwright and no Chrome found. Manual export: open the HTML in Chrome, DevTools, "
                  "device toolbar at 1080 x 1350, right-click the canvas element, Capture node screenshot.",
                  file=sys.stderr)
            return 1
        how = "Chrome headless"

    size = png_size(png)
    if size != (W, H):
        problems.append(f"PNG is {size[0]}x{size[1]}, must be {W}x{H}")
    lines = [f"html: {out_html}", f"png:  {png} {size[0]}x{size[1]} ({how}, {png.stat().st_size // 1024} KB)"]

    if a.gif:
        gif = Path(a.out + ".gif")
        render_gif(page, gif, a.loop)
        if gif.exists():
            gs = gif_size(gif)
            if gs != (W, H):
                problems.append(f"GIF is {gs[0]}x{gs[1]}, must be {W}x{H}")
            lines.append(f"gif:  {gif} {gs[0]}x{gs[1]} ({gif.stat().st_size // 1024} KB, "
                         f"{'loops' if a.loop else 'plays once'})")
            compare_last_frame(gif, png)

    print("\n".join(lines))
    for n in notes:
        print("note: " + n)
    if problems:
        print("PROBLEMS:\n- " + "\n- ".join(problems), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
