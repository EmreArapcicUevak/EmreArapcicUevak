#!/usr/bin/env python3
"""
make_readme_assets.py - the smaller SVG pieces of the profile README, drawn in
the same style as the banner (make_banner.py, which this script imports).

    python3 tools/make_readme_assets.py            # writes into ./assets

Everything is plain SVG with CSS animation: no scripts, no external fonts or
images. Text widths are pinned with textLength, so the layout holds whichever
serif or monospace font the reader's system picks.
"""
import json
import math
import pathlib
import random
import sys
from xml.sax.saxutils import escape

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import make_banner as mb  # noqa: E402

C = mb.C
SERIF = "Georgia, 'Iowan Old Style', 'Times New Roman', serif"
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
GOLD_DEEP = "#c4912f"   # gold that still reads on a white page
INK_CARD = "#1b1522"


# ----------------------------------------------------------------- helpers --
def svg_open(w, h, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{escape(label)}"><title>{escape(label)}</title>')


def card_frame(w, h, uid="card"):
    """Ink background, thin gold border, heavier corners: the banner's frame."""
    a, b, r = 7, 34, 14
    corners = (
        f"M{a},{b} V{a + r} A{r},{r} 0 0 1 {a + r},{a} H{b} "
        f"M{w - b},{a} H{w - a - r} A{r},{r} 0 0 1 {w - a},{a + r} V{b} "
        f"M{w - a},{h - b} V{h - a - r} A{r},{r} 0 0 1 {w - a - r},{h - a} H{w - b} "
        f"M{b},{h - a} H{a + r} A{r},{r} 0 0 1 {a},{h - a - r} V{h - b}"
    )
    bg = f'<rect width="{w}" height="{h}" rx="20" fill="url(#sky)"/>'
    border = (f'<rect x="7" y="7" width="{w - 14}" height="{h - 14}" rx="14" fill="none" stroke="{C["gold"]}" '
              f'stroke-width="1" opacity=".35"/>'
              f'<path d="{corners}" fill="none" stroke="{C["gold"]}" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>')
    return bg, border


def stars(rng, w, h, n, y_max=None, avoid=()):
    out = []
    y_max = y_max or h - 16
    k = 0
    while k < n:
        x, y = rng.uniform(18, w - 18), rng.uniform(14, y_max)
        if any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in avoid):
            continue
        r = rng.choice([0.6, 0.7, 0.8, 0.9, 1.1, 1.3])
        dur = rng.uniform(2.2, 5.5)
        col = rng.choice(["#ffffff", "#ffffff", C["gold_pale"], "#cfd8ff"])
        out.append(f'<circle class="tw" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}" '
                   f'style="animation-duration:{dur:.1f}s;animation-delay:{-rng.uniform(0, dur):.1f}s"/>')
        k += 1
    return "".join(out)


def sparkle(x, y, k, rng):
    dur = rng.uniform(3, 6)
    return (f'<path class="tw" transform="translate({x},{y}) scale({k})" fill="{C["gold_pale"]}" '
            f'd="M0,-5 L1.1,-1.1 L5,0 L1.1,1.1 L0,5 L-1.1,1.1 L-5,0 L-1.1,-1.1Z" '
            f'style="animation-duration:{dur:.1f}s;animation-delay:{-rng.uniform(0, dur):.1f}s"/>')


# ----------------------------------------------------------- section header --
def header(title):
    """A slim centred heading: fading gold rules, two lilies, the title between
    them. Transparent, in colours that read on both a light and a dark page."""
    w, h, size = 1200, 64, 31
    tw = round(len(title) * size * 0.5)
    x0, x1 = w / 2 - tw / 2, w / 2 + tw / 2
    gap = 40
    ll, rl = x0 - gap - 24, x1 + gap + 24   # inner ends of the rules
    css = ("@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}"
           ".gl{transform-origin:100% 50%;transform-box:fill-box;animation:grow 1.6s ease-out both}"
           ".gr{transform-origin:0% 50%;transform-box:fill-box;animation:grow 1.6s ease-out both}"
           "@keyframes tw{from{opacity:.25}to{opacity:1}}.tw{animation:tw 2.8s ease-in-out infinite alternate}"
           "@media (prefers-reduced-motion:reduce){.gl,.gr,.tw{animation:none}}")
    return f"""{svg_open(w, h, title)}
<defs>
  <linearGradient id="fl" x1="0" x2="1"><stop offset="0" stop-color="{GOLD_DEEP}" stop-opacity="0"/><stop offset="1" stop-color="{GOLD_DEEP}"/></linearGradient>
  <linearGradient id="fr" x1="0" x2="1"><stop offset="0" stop-color="{GOLD_DEEP}"/><stop offset="1" stop-color="{GOLD_DEEP}" stop-opacity="0"/></linearGradient>
</defs>
<style>{css}</style>
<rect class="gl" x="70" y="31.3" width="{ll - 70:.1f}" height="1.4" fill="url(#fl)"/>
<rect class="gr" x="{rl:.1f}" y="31.3" width="{w - 70 - rl:.1f}" height="1.4" fill="url(#fr)"/>
<g fill="{GOLD_DEEP}">
  <circle cx="{ll + 7:.1f}" cy="32" r="2"/><circle cx="{rl - 7:.1f}" cy="32" r="2"/>
  <path class="tw" d="M{ll - 120:.1f},32 l4,-4 l4,4 l-4,4Z"/><path class="tw" style="animation-delay:-1.4s" d="M{rl + 112:.1f},32 l4,-4 l4,4 l-4,4Z"/>
</g>
{mb.lily(x0 - gap, 31.5, 0.86, GOLD_DEEP)}{mb.lily(x1 + gap, 31.5, 0.86, GOLD_DEEP)}
<text x="{w / 2}" y="42.5" text-anchor="middle" textLength="{tw}" lengthAdjust="spacingAndGlyphs"
      font-family="{SERIF}" font-size="{size}" fill="{C["red"]}">{escape(title)}</text>
</svg>
"""


# ------------------------------------------------------------------ journey --
def journey(stops, seed=9):
    """A dotted map of Europe with the places that matter so far, and a short
    timeline beside it. Each stop is a dict: city, when, note, where, kind
    ("home", "past", "now" or "next") and at (a key of the map's cities).
    A "next" stop with label=False gets a star on the map but no name there.
    The map data comes from tools/europe_map.json (built once by
    build_europe_map.py from Natural Earth, public domain)."""
    rng = random.Random(seed)
    data = json.loads((pathlib.Path(__file__).resolve().parent / "europe_map.json").read_text())
    w, h = 1200, 548
    mx, my = 470, 44                      # where the map sits inside the card
    bg, border = card_frame(w, h)
    named_next = any(s_["kind"] == "next" and s_.get("label", True) for s_ in stops)

    # land as dots: one path per colour and fade tier, each dot a zero-length round-capped stroke
    colours = {"land": "#54466a", "ba": C["gold"], "es": "#b8695c", "ch": "#a394bd" if named_next else "#54466a"}
    fade = [1, 0.6, 0.28]
    dots = []
    for key, pts in data["dots"].items():
        for tier in range(3):
            d = "".join(f"M{x},{y}h0" for x, y, t in pts if t == tier)
            if d:
                dots.append(f'<path d="{d}" stroke="{colours[key]}" opacity="{fade[tier]}"/>')
    outlines = (
        f'<path d="{data["outline"]["es"]}" fill="#cf4a38" fill-opacity=".05" stroke="#d9796a" stroke-width=".8" stroke-opacity=".55"/>'
        f'<path d="{data["outline"]["ba"]}" fill="{C["gold"]}" fill-opacity=".14" stroke="{C["gold"]}" stroke-width="1" stroke-opacity=".9"/>'
    )
    if named_next:
        outlines += (f'<path d="{data["outline"]["ch"]}" fill="none" stroke="{C["gold_pale"]}" stroke-width=".8" '
                     f'stroke-opacity=".55" stroke-dasharray="2.5 2.5"/>')

    def halo(x, y, text, size=20):
        return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{SERIF}" font-size="{size}" fill="{C["cream"]}" '
                f'stroke="#17121d" stroke-width="5" stroke-linejoin="round" paint-order="stroke">{escape(text)}</text>')

    star = "M0,-9 L2,-2 L9,0 L2,2 L0,9 L-2,2 L-9,0 L-2,-2Z"

    def marker(kind, x, y, big=True):
        if kind == "home":
            return (f'<circle cx="{x}" cy="{y}" r="7" fill="#17121d"/><circle cx="{x}" cy="{y}" r="6.5" fill="none" stroke="{C["gold"]}" stroke-width="1.1"/>'
                    f'<circle cx="{x}" cy="{y}" r="3.2" fill="{C["gold_pale"]}"/>')
        if kind == "past":
            return (f'<circle cx="{x}" cy="{y}" r="10" fill="#17121d"/><circle cx="{x}" cy="{y}" r="9.5" fill="none" stroke="{C["gold"]}" stroke-width="1.2"/>'
                    f'<circle cx="{x}" cy="{y}" r="5" fill="{C["gold"]}"/>')
        if kind == "now":
            return (f'<circle cx="{x}" cy="{y}" r="11" fill="#17121d" opacity=".8"/>'
                    f'<g transform="translate({x},{y})"><circle class="pulse" r="7" fill="none" stroke="#ff7a5c" stroke-width="1.4"/></g>'
                    f'<circle cx="{x}" cy="{y}" r="6" fill="{C["red"]}" stroke="#ffd9cc" stroke-width="1.4"/>')
        return (f'<circle cx="{x}" cy="{y}" r="11" fill="#17121d" opacity=".7"/>'
                f'<g transform="translate({x},{y})"><path class="tws" d="{star}" fill="{C["gold_pale"]}"/></g>')

    # the road so far: straight between the early stops, one long arc into the current one
    done = [s_ for s_ in stops if s_["kind"] != "next"]
    nxt = [s_ for s_ in stops if s_["kind"] == "next"]
    pts = [data["cities"][s_["at"]] for s_ in done]
    route = f"M{pts[0][0]},{pts[0][1]}"
    for a_, b_ in zip(pts, pts[1:]):
        if math.hypot(b_[0] - a_[0], b_[1] - a_[1]) < 60:
            route += f" L{b_[0]},{b_[1]}"
        else:
            route += f" Q{(a_[0] + b_[0]) / 2:.1f},{max(a_[1], b_[1]) + 92:.1f} {b_[0]},{b_[1]}"
    onward = ""
    if nxt:
        here, there = pts[-1], data["cities"][nxt[0]["at"]]
        onward = (f'<path class="jdash" d="M{here[0]},{here[1]} Q{here[0] + 14:.1f},{there[1] + 22:.1f} {there[0]},{there[1]}" fill="none" '
                  f'stroke="{C["gold_pale"]}" stroke-width="1.4" stroke-dasharray="1.5 6" stroke-linecap="round" opacity=".85"/>')
    label_at = {"home": (11, -9), "past": (15, 17), "now": (16, -9), "next": (13, -11)}
    marks, labels = [], []
    for s_ in stops:
        x, y = data["cities"][s_["at"]]
        marks.append(marker(s_["kind"], x, y))
        if s_.get("label", True):
            dx, dy = label_at[s_["kind"]]
            labels.append(halo(x + dx, y + dy, s_["city"], 17 if s_["kind"] == "home" else 20))
    the_map = f"""
<g transform="translate({mx},{my})">
  <g fill="none" stroke-width="3" stroke-linecap="round">{"".join(dots)}</g>
  {outlines}
  <path class="jdraw" pathLength="1" d="{route}" fill="none" stroke="{C["gold"]}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
  <path class="jrun" pathLength="1" d="{route}" fill="none" stroke="#fff6dc" stroke-width="3" stroke-linecap="round"/>
  {onward}
  {"".join(marks)}
  {"".join(labels)}
</g>"""

    # timeline on the left
    n = len(stops)
    top, gap = 100, (h - 100 - 112) / max(n - 1, 1)
    ys = [top + i * gap for i in range(n)]
    x0 = 84
    legend = []
    for i in range(n - 1):
        if stops[i + 1]["kind"] == "next":
            legend.append(f'<path d="M{x0},{ys[i]:.0f} V{ys[i + 1]:.0f}" stroke="{C["gold_pale"]}" stroke-width="1.4" '
                          f'stroke-dasharray="1.5 6" stroke-linecap="round" opacity=".85"/>')
        else:
            legend.append(f'<path d="M{x0},{ys[i]:.0f} V{ys[i + 1]:.0f}" stroke="{C["gold"]}" stroke-width="1.4"/>')
    for st, y in zip(stops, ys):
        y = round(y)
        tx = x0 + 34
        legend.append(marker(st["kind"], x0, y))
        legend.append(f'<text x="{tx}" y="{y - 24}" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{C["gold"]}" '
                      f'textLength="{len(st["when"]) * 11.2:.0f}" lengthAdjust="spacing">{escape(st["when"].upper())}</text>')
        italic = ' font-style="italic"' if st["kind"] == "next" else ""
        size = 28 if st["kind"] == "next" else 31
        legend.append(f'<text x="{tx - 1}" y="{y + 9}" font-family="{SERIF}" font-size="{size}"{italic} fill="{C["cream"]}" '
                      f'textLength="{len(st["city"]) * size * 0.5:.0f}" lengthAdjust="spacingAndGlyphs">{escape(st["city"])}</text>')
        if st.get("note"):
            legend.append(f'<text x="{tx}" y="{y + 33}" font-family="{SERIF}" font-style="italic" font-size="16.5" fill="{C["gold_pale"]}" '
                          f'textLength="{min(len(st["note"]) * 7.9, 330):.0f}" lengthAdjust="spacingAndGlyphs">{escape(st["note"])}</text>')
        if st.get("where"):
            legend.append(f'<text x="{tx}" y="{y + 53}" font-family="{MONO}" font-size="11.5" letter-spacing="2" fill="#a99bb8">{escape(st["where"].upper())}</text>')

    css = (mb.styles(rng) +
           "@keyframes jdraw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
           ".jdraw{stroke-dasharray:1;animation:jdraw 2.6s ease-in-out .4s both}"
           "@keyframes jrun{0%,12%{stroke-dashoffset:.07;opacity:0}16%{opacity:.95}58%{opacity:.95}62%,100%{stroke-dashoffset:-1;opacity:0}}"
           ".jrun{stroke-dasharray:.07 1;stroke-dashoffset:.07;opacity:0;animation:jrun 7s ease-in-out 3s infinite}"
           "@keyframes tws{from{opacity:.55;transform:scale(.9)}to{opacity:1;transform:scale(1.08)}}.tws{animation:tws 2.4s ease-in-out infinite alternate}"
           "@keyframes jdash{to{stroke-dashoffset:-30}}.jdash{animation:jdash 3.2s linear infinite}"
           "@keyframes pulse{0%{transform:scale(1);opacity:.9}70%,100%{transform:scale(2.4);opacity:0}}"
           ".pulse{animation:pulse 2.4s ease-out infinite}"
           "@media (prefers-reduced-motion:reduce){.jdraw,.jdash,.pulse,.tws{animation:none}.jrun{display:none}}")
    label = "; ".join(f'{s_["city"]}' + (f': {s_["note"]}' if s_.get("note") else "") + f' ({s_["when"]})' for s_ in stops)
    return f"""{svg_open(w, h, label)}
<defs>{mb.DEFS}<clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs>
<style>{css}</style>
<g clip-path="url(#frame)">
  {bg}
  {sparkle(432, 60, 0.8, rng)}{sparkle(52, h - 46, 0.7, rng)}{sparkle(404, h - 50, 0.6, rng)}
  {the_map}
  {"".join(legend)}
  {border}
</g>
</svg>
"""


# ------------------------------------------------------------------ toolbox --
def toolbox(groups, seed=3):
    """A card of chips, one row per group, with a small gradient-descent
    drawing on the right: contour lines and a path stepping down to the minimum."""
    rng = random.Random(seed)
    w, row_h, top = 1200, 66, 70
    h = top + row_h * len(groups) + 14
    bg, border = card_frame(w, h)
    dots = [C["pink"], C["jade"], C["gold"], C["blossom"]]
    char_w, size = 11.6, 19
    rows = []
    for gi, (label, items) in enumerate(groups):
        y = top + gi * row_h
        rows.append(f'<text x="62" y="{y + 6}" font-family="{MONO}" font-size="15.5" letter-spacing="3.2" '
                    f'fill="{C["gold"]}" textLength="{len(label) * 12.8:.0f}" lengthAdjust="spacing">{escape(label)}</text>')
        x = 262
        for ii, item in enumerate(items):
            tw = len(item) * char_w
            cw = tw + 62
            delay = 0.25 + gi * 0.18 + ii * 0.09
            rows.append(
                f'<g class="rise" style="animation-delay:{delay:.2f}s">'
                f'<rect x="{x:.1f}" y="{y - 21}" width="{cw:.1f}" height="42" rx="21" fill="#ffffff" fill-opacity=".045" '
                f'stroke="{C["gold"]}" stroke-opacity=".6" stroke-width="1"/>'
                f'<circle cx="{x + 22:.1f}" cy="{y}" r="4" fill="{dots[gi % len(dots)]}"/>'
                f'<text x="{x + 38:.1f}" y="{y + 6.5}" font-family="{MONO}" font-size="{size}" fill="{C["cream"]}" '
                f'textLength="{tw:.1f}" lengthAdjust="spacingAndGlyphs">{escape(item)}</text></g>'
            )
            x += cw + 14

    # gradient descent on the right
    cx, cy = 1066, h / 2 - 4
    contours = "".join(
        f'<ellipse rx="{rx}" ry="{ry}" opacity="{op}"/>'
        for rx, ry, op in ((150, 86, 0.28), (112, 63, 0.36), (76, 42, 0.46), (42, 23, 0.58), (16, 9, 0.7))
    )
    steps = [(-128, -34), (-62, -46), (-74, -2), (-26, -22), (-34, 8), (-6, -6), (0, 0)]
    path = "M" + " L".join(f"{x},{y}" for x, y in steps)
    nodes = "".join(f'<circle cx="{x}" cy="{y}" r="2"/>' for x, y in steps[:-1])
    css = (mb.styles(rng) +
           "@keyframes gd{0%{stroke-dashoffset:1;opacity:1}45%,86%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
           ".gd{stroke-dasharray:1;animation:gd 9s ease-in-out infinite}"
           "@keyframes gdn{0%,8%{opacity:0}45%,86%{opacity:1}100%{opacity:0}}.gdn{animation:gdn 9s ease-in-out infinite}"
           "@keyframes pulse{0%,100%{transform:scale(1);opacity:.9}50%{transform:scale(1.9);opacity:0}}"
           ".pulse{animation:pulse 2.6s ease-out infinite}"
           "@media (prefers-reduced-motion:reduce){.gd,.gdn,.pulse{animation:none}}")
    descent = f"""
<g transform="translate({cx},{cy}) rotate(-14) scale(0.8)">
  <g fill="none" stroke="{C["gold_pale"]}" stroke-width="1">{contours}</g>
  <path class="gd" pathLength="1" d="{path}" fill="none" stroke="{C["gold"]}" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round"/>
  <g class="gdn" fill="{C["cream"]}">{nodes}</g>
  <circle r="3.6" fill="{C["gold"]}"/><circle class="pulse" r="5" fill="none" stroke="{C["gold"]}" stroke-width="1"/>
</g>
<text x="{w - 52}" y="{h - 34}" text-anchor="end" font-family="{SERIF}" font-style="italic" font-size="16" fill="{C["gold_pale"]}" opacity=".85">x<tspan dy="4" font-size="10.5">k+1</tspan><tspan dy="-4"> = x</tspan><tspan dy="4" font-size="10.5">k</tspan><tspan dy="-4"> &#8722; &#945; &#8711;f(x</tspan><tspan dy="4" font-size="10.5">k</tspan><tspan dy="-4">)</tspan></text>"""
    label = "; ".join(f"{g}: {', '.join(i)}" for g, i in groups)
    return f"""{svg_open(w, h, label)}
<defs>{mb.DEFS}<clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs>
<style>{css}</style>
<g clip-path="url(#frame)">
  {bg}
  {stars(rng, w, h, 34, avoid=[(40, 40, 940, h - 20)])}
  {sparkle(1150, 44, 0.9, rng)}{sparkle(962, h - 44, 0.7, rng)}
  {descent}
  {"".join(rows)}
  {border}
</g>
</svg>
"""


# ---------------------------------------------------------------- languages --
def roundel(kind, r=19):
    """Small round flags, drawn inside a circle of radius r centred on (0, 0)."""
    d = 2 * r
    if kind == "ba":
        st = "".join(
            f'<circle cx="{-r * 0.62 + t * r * 0.2:.1f}" cy="{-r + t * r * 0.286:.1f}" r="{r * 0.075:.2f}"/>' for t in range(8))
        body = (f'<rect x="{-r}" y="{-r}" width="{d}" height="{d}" fill="#0a2f9c"/>'
                f'<path d="M{-r * 0.34:.1f},{-r} H{r * 0.86:.1f} V{r * 0.72:.1f}Z" fill="#fecb00"/><g fill="#fff">{st}</g>')
    elif kind == "gb":
        body = (f'<rect x="{-r}" y="{-r}" width="{d}" height="{d}" fill="#012169"/>'
                f'<path d="M{-r},{-r} L{r},{r} M{r},{-r} L{-r},{r}" stroke="#fff" stroke-width="{r * 0.34:.1f}"/>'
                f'<path d="M{-r},{-r} L{r},{r} M{r},{-r} L{-r},{r}" stroke="#c8102e" stroke-width="{r * 0.13:.1f}"/>'
                f'<path d="M0,{-r} V{r} M{-r},0 H{r}" stroke="#fff" stroke-width="{r * 0.56:.1f}"/>'
                f'<path d="M0,{-r} V{r} M{-r},0 H{r}" stroke="#c8102e" stroke-width="{r * 0.32:.1f}"/>')
    elif kind == "us":
        sh = d / 13
        stripes = "".join(f'<rect x="{-r}" y="{-r + i * sh:.2f}" width="{d}" height="{sh + 0.05:.2f}" fill="{"#b22234" if i % 2 == 0 else "#fff"}"/>' for i in range(13))
        st = "".join(f'<circle cx="{-r * 0.78 + c * r * 0.26:.1f}" cy="{-r * 0.74 + q * r * 0.26:.1f}" r="{r * 0.055:.2f}"/>'
                     for q in range(3) for c in range(4))
        body = (f'{stripes}<rect x="{-r}" y="{-r}" width="{r * 1.08:.1f}" height="{sh * 7:.2f}" fill="#3c3b6e"/><g fill="#fff">{st}</g>')
    elif kind == "de":
        t = d / 3
        body = (f'<rect x="{-r}" y="{-r}" width="{d}" height="{t + 0.1:.2f}" fill="#111"/>'
                f'<rect x="{-r}" y="{-r + t:.2f}" width="{d}" height="{t + 0.1:.2f}" fill="#dd0000"/>'
                f'<rect x="{-r}" y="{-r + 2 * t:.2f}" width="{d}" height="{t:.2f}" fill="#ffce00"/>')
    else:  # ch
        a, b = r * 0.56, r * 0.18
        body = (f'<rect x="{-r}" y="{-r}" width="{d}" height="{d}" fill="#da291c"/>'
                f'<path d="M{-b},{-a} H{b} V{-b} H{a} V{b} H{b} V{a} H{-b} V{b} H{-a} V{-b} H{-b}Z" fill="#fff"/>')
    uid = f"rc-{kind}"
    return (f'<clipPath id="{uid}"><circle r="{r}"/></clipPath><g clip-path="url(#{uid})">{body}</g>'
            f'<circle r="{r}" fill="none" stroke="{C["gold"]}" stroke-width="1.3"/>')


def languages(items, seed=5):
    """One card, a column per language: round flags, the name in its own
    language, and the English name underneath in small gold capitals."""
    rng = random.Random(seed)
    w, h = 1200, 148
    bg, border = card_frame(w, h)
    n = len(items)
    col = (w - 120) / n
    out = []
    for i, (name, english, flags) in enumerate(items):
        cx = 60 + col * (i + 0.5)
        tw = len(name) * 17.2
        fw = 38 + (len(flags) - 1) * 30
        total = fw + 18 + tw
        x = cx - total / 2
        for fi, f in enumerate(flags):
            out.append(f'<g transform="translate({x + 19 + fi * 30:.1f},{h / 2 - 3})">{roundel(f)}</g>')
        tx = x + fw + 18
        out.append(f'<text x="{tx:.1f}" y="{h / 2 + 3}" font-family="{SERIF}" font-size="32" fill="{C["cream"]}" '
                   f'textLength="{tw:.1f}" lengthAdjust="spacingAndGlyphs">{escape(name)}</text>')
        out.append(f'<text x="{tx + 1:.1f}" y="{h / 2 + 29}" font-family="{MONO}" font-size="13" letter-spacing="1.7" '
                   f'fill="{C["gold"]}">{escape(english.upper())}</text>')
        if i:
            dx = 60 + col * i
            out.append(f'<path d="M{dx},42 V{h - 42}" stroke="{C["gold"]}" stroke-width="1" opacity=".45"/>'
                       f'<path d="M{dx},{h / 2 - 5} l5,5 l-5,5 l-5,-5Z" fill="{C["gold"]}"/>')
    label = ", ".join(f"{n_} ({e})" for n_, e, _ in items)
    return f"""{svg_open(w, h, label)}
<defs>{mb.DEFS}<clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs>
<style>{mb.styles(rng)}</style>
<g clip-path="url(#frame)">
  {bg}
  {stars(rng, w, h, 30)}
  {"".join(out)}
  {border}
</g>
</svg>
"""


# ------------------------------------------------------------------ buttons --
GLYPHS = {
    "mail": '<rect x="0" y="0" width="27" height="19" rx="3.2"/><path d="M1.4,2.2 L13.5,11.4 L25.6,2.2"/>',
    "person": '<circle cx="13" cy="5.6" r="5.2"/><path d="M2.4,20.5 C2.4,12.2 23.6,12.2 23.6,20.5"/>',
    "page": '<path d="M3.5,-1.5 H15.5 L22.5,5.5 V21.5 H3.5Z"/><path d="M15.5,-1.5 V5.5 H22.5 M8,10.5 H18 M8,15 H18"/>',
}


def button(text, glyph):
    """A pill in the banner's ink and gold, used as a link image."""
    h = 64
    tw = len(text) * 13.6
    w = round(30 + 27 + 16 + tw + 34)
    return f"""{svg_open(w, h, text)}
<rect x="1.5" y="1.5" width="{w - 3}" height="{h - 3}" rx="{h / 2 - 1.5}" fill="{INK_CARD}" stroke="{C["gold"]}" stroke-width="1.5"/>
<rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="{h / 2 - 6}" fill="none" stroke="{C["gold"]}" stroke-width=".7" opacity=".4"/>
<g transform="translate(30,22.5)" fill="none" stroke="{C["gold"]}" stroke-width="1.9" stroke-linejoin="round" stroke-linecap="round">{GLYPHS[glyph]}</g>
<text x="{30 + 27 + 16}" y="{h / 2 + 8.5}" font-family="{SERIF}" font-size="25" fill="{C["cream"]}" textLength="{tw:.1f}" lengthAdjust="spacingAndGlyphs">{escape(text)}</text>
</svg>
"""


# ------------------------------------------------------------------- footer --
def footer(line, sub, seed=11):
    """A quiet closing scene: snow, a few lilies, the cat, and a thank-you."""
    rng = random.Random(seed)
    w, h = 1200, 210
    bg, border = card_frame(w, h)
    css = mb.styles(rng)
    prints = []
    n = 11
    for i in range(n):
        t = i / (n - 1)
        x = 610 + t * 262
        y = 190 - t * 6 + (2.3 if i % 2 else -2.3)
        prints.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="2.1" transform="rotate(-3 {x:.1f} {y:.1f})" opacity="{0.15 + 0.6 * t:.2f}"/>')
    tw1 = len(line) * 17.4
    return f"""{svg_open(w, h, f"{line} - {sub}")}
<defs>{mb.DEFS}<clipPath id="frame"><rect width="{w}" height="{h}" rx="20"/></clipPath></defs>
<style>{css}</style>
<g clip-path="url(#frame)">
  {bg}
  {stars(rng, w, h, 46, y_max=150)}
  {sparkle(86, 50, 1.0, rng)}{sparkle(1128, 62, 0.8, rng)}{sparkle(330, 34, 0.7, rng)}{sparkle(842, 40, 0.7, rng)}
  <path d="M0,170 C160,146 360,172 560,160 S900,142 1040,160 S1150,168 1200,154 V{h} H0Z" fill="{C["snow_shade"]}" opacity=".35"/>
  <path d="M0,186 C190,166 380,188 600,176 S900,164 1040,174 S1160,182 1200,172 V{h} H0Z" fill="url(#snowbank)"/>
  <path d="M0,186 C190,166 380,188 600,176 S900,164 1040,174 S1160,182 1200,172" fill="none" stroke="#fff" stroke-width="1.3" opacity=".75"/>
  <g fill="#bdb3c9">{"".join(prints)}</g>
  {mb.lily_plant(196, 181, 70, -7, [(1.0, -1), (0.85, 1)], delay=0)}
  {mb.lily_plant(226, 182, 46, 5, [(1.0, 1)], delay=-1.6, scale=0.88)}
  {mb.lily_plant(1010, 174, 62, 7, [(1.0, 1), (0.84, -1)], delay=-2.2, scale=0.95)}
  <g transform="translate(916,180) scale(1.25)">{mb.cat()}</g>
  {mb.falling(9, 16, rng)}
  <g>
    <text x="{w / 2}" y="92" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-size="36" fill="{C["gold_pale"]}"
          textLength="{tw1:.0f}" lengthAdjust="spacingAndGlyphs">{escape(line)}</text>
    <text x="{w / 2}" y="124" text-anchor="middle" font-family="{MONO}" font-size="14.5" letter-spacing="5" fill="{C["gold"]}">{escape(sub.upper())}</text>
  </g>
  {mb.lily(w / 2 - tw1 / 2 - 34, 80, 0.8)}{mb.lily(w / 2 + tw1 / 2 + 34, 80, 0.8)}
  {border}
</g>
</svg>
"""


# --------------------------------------------------------------------- main --
def main():
    out = pathlib.Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    files = {
        "h-about.svg": header("About me"),
        "h-journey.svg": header("Journey"),
        "journey.svg": journey([
            dict(at="tuzla", kind="home", city="Tuzla", when="home", note="where it all started"),
            dict(at="sarajevo", kind="past", city="Sarajevo", when="2022 \u2013 2026", note="B.Sc. Computer Science and Engineering", where="International University of Sarajevo"),
            dict(at="barcelona", kind="now", city="Barcelona", when="2026 \u2013 now", note="M.Sc. Statistics and Operations Research", where="UPC \u00b7 UB"),
            # the star sits on Zurich; set label=True and city="Z\u00fcrich" to name it
            dict(at="zurich", kind="next", city="To be continued", when="next", label=False),
        ]),
        "h-toolbox.svg": header("Toolbox"),
        "h-languages.svg": header("Languages I speak \u00b7 Sprachen, die ich spreche"),
        "h-contact.svg": header("Find me"),
        "toolbox.svg": toolbox([
            ("LANGUAGES", ["Python", "Julia", "R", "C", "C++"]),
            ("ML & DATA", ["PyTorch", "scikit-learn", "pandas", "PySpark"]),
            ("OPTIMIZATION", ["Pyomo"]),
            ("TOOLING", ["pytest", "Git", "GitHub"]),
        ]),
        "languages.svg": languages([
            ("Bosanski", "Bosnian \u00b7 Bosnisch", ["ba"]),
            ("English", "English \u00b7 Englisch", ["gb", "us"]),
            ("Deutsch", "German \u00b7 Deutsch", ["de", "ch"]),
        ]),
        "btn-email.svg": button("Email", "mail"),
        "btn-linkedin.svg": button("LinkedIn", "person"),
        "btn-cv.svg": button("Academic CV", "page"),
        "footer.svg": footer("Hvala na posjeti", "thanks for stopping by"),
    }
    for name, svg in files.items():
        (out / name).write_text(svg, encoding="utf-8")
    print("wrote", ", ".join(files))


if __name__ == "__main__":
    main()
