#!/usr/bin/env python3
"""
make_banner.py - generate an animated SVG banner for a GitHub profile README.

Style: ink-black night, vermilion sun, gold filigree, a plum branch in snow,
drifting petals, and a small deer-spirit mascot with an idle animation.

The output is a single self-contained SVG: no scripts, no external fonts or
images, only CSS keyframes. That is what GitHub allows inside a README image.

Usage:
    python3 make_banner.py                              # banner.svg + mascot.svg
    python3 make_banner.py --name "Ada" --tagline "compilers · type theory"
    python3 make_banner.py --petals 40 --seed 7 --out my_banner.svg
"""
import argparse
import math
import random
from xml.sax.saxutils import escape

W, H = 1200, 340
GROUND = 297  # y of the snow line the mascot sits on

# ----------------------------------------------------------------- palette --
C = dict(
    ink="#15111b",
    ink2="#2a1520",
    red="#d8402f",
    red_deep="#9f231f",
    red_dark="#6f1717",
    gold="#e2b866",
    gold_pale="#f3dca8",
    cream="#fbf3e6",
    snow="#f6f3f1",
    snow_shade="#d6cfdb",
    blossom="#f6bcc4",
    pink="#ee8c9c",
    jade="#4fb3a5",
    branch="#5b3c40",
    fur="#e9c49b",
    fur_dark="#d6a97f",
    brown="#4a2f2a",
    antler="#6e4837",
)

PETAL_COLOURS = [C["blossom"], C["pink"], "#ffffff", "#f9d7dc", "#e96a72"]
N_FALL_VARIANTS = 6


# ------------------------------------------------------------------ pieces --
def blossom(x, y, r=1.0, colour=None, rot=0):
    """A five-petal plum blossom centred on (x, y)."""
    colour = colour or C["blossom"]
    petals = "".join(
        f'<circle cx="{5.6 * math.cos(math.radians(a)):.2f}" '
        f'cy="{5.6 * math.sin(math.radians(a)):.2f}" r="4.6"/>'
        for a in range(-90, 270, 72)
    )
    stamens = "".join(
        f'<circle cx="{3.4 * math.cos(math.radians(a)):.2f}" '
        f'cy="{3.4 * math.sin(math.radians(a)):.2f}" r="0.7"/>'
        for a in range(-54, 306, 72)
    )
    return (
        f'<g transform="translate({x},{y}) rotate({rot}) scale({r})">'
        f'<g fill="{colour}">{petals}</g>'
        f'<circle r="2.6" fill="{C["gold"]}"/>'
        f'<g fill="{C["red_deep"]}">{stamens}</g></g>'
    )


def bud(x, y, r=3.2):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C["red"]}"/>'


def plum_branch():
    """Branch reaching in from the top-right corner, with blossoms and buds."""
    main = "M1215,34 C1130,22 1075,66 990,50 S850,26 742,60"
    twigs = [
        ("M1085,50 C1070,36 1052,24 1040,6", 4),
        ("M1010,52 C1020,72 1040,84 1062,96", 3.4),
        ("M880,38 C866,26 850,16 842,2", 3.4),
        ("M820,40 C806,54 786,62 770,84", 3),
        ("M1150,32 C1160,50 1172,62 1190,72", 3.4),
    ]
    out = [
        f'<g fill="none" stroke="{C["branch"]}" stroke-linecap="round">',
        f'<path d="{main}" stroke-width="7"/>',
    ]
    out += [f'<path d="{d}" stroke-width="{w}"/>' for d, w in twigs]
    out.append("</g>")
    # a thin line of snow resting on the main branch
    out.append(
        f'<path d="M1200,29 C1130,18 1075,61 990,45 S860,22 760,50" fill="none" '
        f'stroke="{C["snow"]}" stroke-width="2.4" stroke-linecap="round" opacity=".85"/>'
    )
    flowers = [
        (1040, 8, 1.25, C["blossom"], 10),
        (1088, 50, 1.45, "#ffffff", 40),
        (1062, 96, 1.2, C["pink"], 0),
        (990, 50, 1.5, C["blossom"], 25),
        (842, 4, 1.15, "#ffffff", 0),
        (880, 38, 1.35, C["pink"], 50),
        (770, 84, 1.2, C["blossom"], 15),
        (742, 60, 1.3, "#ffffff", 30),
        (1190, 72, 1.25, C["blossom"], 0),
        (1150, 32, 1.3, C["pink"], 20),
        (936, 40, 1.1, C["blossom"], 5),
    ]
    out += [blossom(*f) for f in flowers]
    out += [bud(*b) for b in [(1022, 28, 3.4), (1034, 78, 3), (800, 52, 3.2),
                              (858, 18, 3), (1120, 30, 3.2), (962, 46, 2.8),
                              (1170, 56, 3)]]
    return "".join(out)


def lily(x, y, scale=1.0, fill=None):
    """The Bosnian lily (ljiljan), the heraldic golden fleur-de-lis.
    Drawn about 22 wide and 26 tall around its centre."""
    fill = fill or C["gold"]
    side = "M-1.9,2 C-2.6,-3 -5.6,-7.4 -8.8,-6.6 C-11.8,-5.8 -11.6,-1.2 -8.4,-0.6 C-8.9,-2.6 -6.9,-3.4 -5.6,-1.6 C-4.8,-0.4 -4.4,0.8 -4.2,2Z"
    foot = "M-1.9,4.6 C-2.8,7.2 -4.8,9.2 -7.6,8.8 C-6.2,7.8 -5.4,6.2 -4.8,4.6Z"
    return (
        f'<g transform="translate({x},{y}) scale({scale})" fill="{fill}">'
        f'<path d="M0,-13.5 C3.4,-8.5 3.8,-3 1.7,2 H-1.7 C-3.8,-3 -3.4,-8.5 0,-13.5Z"/>'
        f'<path d="{side}"/><path d="{side}" transform="scale(-1,1)"/>'
        f'<rect x="-5.8" y="2" width="11.6" height="2.6" rx="1.1"/>'
        f'<path d="M-1.6,4.6 H1.6 L0,12.5Z"/>'
        f'<path d="{foot}"/><path d="{foot}" transform="scale(-1,1)"/>'
        f"</g>"
    )


def lily_flower(x, y, scale=1.0, rot=0):
    """One nodding bloom of Lilium bosniacum: golden petals curled back and up,
    stamens with rust-red anthers hanging below."""
    petal = "M0,0 C-5,6 -15,7 -17.5,-3 C-18.5,-8 -14.5,-11 -12,-8.5 C-13.5,-3.5 -8,0.5 0,-1.5Z"
    light, mid, deep = "#f8cf3a", "#efb321", "#dd9614"
    stamens = ""
    for dx, ln in ((-8, 13), (-4.5, 15.5), (-1.5, 16.5), (2, 16), (5.5, 14.5), (9, 12.5)):
        stamens += (
            f'<path d="M0,1 Q{dx * 0.35:.1f},{ln * 0.6:.1f} {dx},{ln}" fill="none" stroke="#dfe6a8" stroke-width=".9"/>'
            f'<ellipse cx="{dx}" cy="{ln + 1.2}" rx="1.2" ry="2.4" fill="#cf4f22" transform="rotate({dx * -4:.0f} {dx} {ln + 1.2})"/>'
        )
    return (
        f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot}) scale({scale})">'
        f'<g fill="{deep}"><path d="{petal}" transform="rotate(38)"/><path d="{petal}" transform="scale(-1,1) rotate(38)"/></g>'
        f'<path d="M0,0 C-4.5,-4 -4,-13 0,-16.5 C4,-13 4.5,-4 0,0Z" fill="{mid}"/>'
        f"{stamens}"
        f'<g fill="{light}"><path d="{petal}"/><path d="{petal}" transform="scale(-1,1)"/></g>'
        f'<path d="M-9,1.5 C-13,1 -15.5,-2 -16,-5" fill="none" stroke="{mid}" stroke-width=".8" stroke-linecap="round"/>'
        f'<path d="M9,1.5 C13,1 15.5,-2 16,-5" fill="none" stroke="{mid}" stroke-width=".8" stroke-linecap="round"/>'
        f'<circle r="2.8" fill="{light}"/>'
        f"</g>"
    )


def lily_plant(x, y, height, lean, blooms, delay=0.0, scale=1.0):
    """A Bosnian lily (Lilium bosniacum) growing out of the snow at (x, y).
    blooms is a list of (t, side): where on the stem (0..1) and which way it nods."""
    stem_c, leaf_a, leaf_b = "#5c9a7a", "#6aa886", "#4c876a"
    p0, p1, p2, p3 = (0, 0), (lean * 0.15, -height * 0.4), (lean * 1.25, -height * 0.72), (lean, -height)

    def at(t):
        u = 1 - t
        return tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d
                     for a, b, c, d in zip(p0, p1, p2, p3))

    out = [f'<path d="M0,0 C{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" '
           f'fill="none" stroke="{stem_c}" stroke-width="2.2" stroke-linecap="round"/>']
    # narrow leaves climbing the stem, alternating sides, shorter towards the top
    n_leaves = 8
    for i in range(n_leaves):
        t = 0.1 + 0.68 * i / (n_leaves - 1)
        lx, ly = at(t)
        size = 1.0 - 0.5 * t
        side = -1 if i % 2 else 1
        angle = -38 if side > 0 else -142
        out.append(
            f'<path d="M0,0 C6,-3.2 17,-3.6 24,0 C17,1.6 6,1.8 0,0Z" fill="{leaf_a if i % 3 else leaf_b}" '
            f'transform="translate({lx:.1f},{ly:.1f}) rotate({angle}) scale({size:.2f})"/>'
        )
    for t, side in blooms:
        sx, sy = at(t)
        ex, ey = sx + side * 17, sy + 5
        out.append(f'<path d="M{sx:.1f},{sy:.1f} Q{sx + side * 11:.1f},{sy - 13:.1f} {ex:.1f},{ey:.1f}" '
                   f'fill="none" stroke="{stem_c}" stroke-width="1.6" stroke-linecap="round"/>')
        out.append(lily_flower(ex, ey + 1.5, 0.92, side * 10))
    mound = f'<ellipse cx="0" cy="3" rx="15" ry="5" fill="{C["snow"]}"/>'
    return (f'<g transform="translate({x},{y}) scale({scale})">'
            f'<g class="lilysway" style="animation-delay:{delay}s">{"".join(out)}</g>{mound}</g>')


def lilies():
    """Two clumps of Bosnian lilies either side of the mascot."""
    return (
        lily_plant(806, 300, 62, -6, [(1.0, -1)], delay=-1.5, scale=0.9)
        + lily_plant(832, 301, 92, -9, [(1.0, -1), (0.86, 1)], delay=0)
        + lily_plant(1046, 302, 80, 8, [(1.0, 1), (0.85, -1)], delay=-2.6)
        + lily_plant(1072, 303, 52, 5, [(1.0, 1)], delay=-0.8, scale=0.88)
    )


def eth_building(cx, base, scale=1.0):
    """ETH Zurich's main building as a distant silhouette on the horizon:
    long wings, the columned centre block, and the dome with its lantern.
    A few windows are lit and the dome catches a little light from the sun."""
    rng = random.Random(1855)
    wall, wall_lit, glass = "#342940", "#40324c", C["gold_pale"]
    win = []
    for row_y in (-17, -9.5):
        x = -99
        while x < 99:
            if not (-29 < x < 27) and rng.random() < 0.62:
                win.append(f'<rect x="{x:.1f}" y="{row_y}" width="2.2" height="3.6" opacity="{rng.uniform(0.35, 0.85):.2f}"/>')
            x += 6.4
    arches = "".join(
        f'<path d="M{x - 2.4},-6 V-19 a2.4,2.4 0 0 1 4.8,0 V-6Z"/>' for x in (-14, 0, 14)
    )
    columns = "".join(f'<path d="M{x},-25 V-4"/>' for x in (-21, -7, 7, 21))
    drum = "".join(f'<rect x="{x - 1}" y="-35" width="2" height="3.4"/>' for x in (-10, -3.4, 3.4, 10))
    return f"""
<g transform="translate({cx},{base}) scale({scale})" opacity=".95">
  <g fill="{wall}">
    <rect x="-105" y="-22" width="210" height="70"/>
    <rect x="-105" y="-25" width="21" height="73"/><rect x="84" y="-25" width="21" height="73"/>
    <rect x="-27" y="-30" width="54" height="78"/>
    <rect x="-29" y="-32" width="58" height="2.4"/>
    <rect x="-17" y="-38" width="34" height="7"/>
    <path d="M-17,-38 C-17,-55 17,-55 17,-38Z"/>
    <rect x="-2.6" y="-56" width="5.2" height="6"/>
    <path d="M-3.4,-56 Q0,-61 3.4,-56Z"/>
    <path d="M0,-59 V-64" stroke="{wall}" stroke-width="1"/>
  </g>
  <g fill="{wall_lit}">
    <rect x="-105" y="-22" width="210" height="1.6"/>
    <rect x="-105" y="-25" width="21" height="1.6"/><rect x="84" y="-25" width="21" height="1.6"/>
  </g>
  <g fill="none" stroke="{wall_lit}" stroke-width="1">{columns}</g>
  <g fill="none" stroke="{wall_lit}" stroke-width=".7" opacity=".8">
    <path d="M-8,-39 C-8,-48 -4,-51 0,-51 M8,-39 C8,-48 4,-51 0,-51 M0,-38 V-51"/>
  </g>
  <path d="M-105,-25.4 h21 M-84,-22.4 H-29 M29,-22.4 H84 M84,-25.4 h21 M-29,-32.4 H29 M-16.4,-40 C-15,-48 -8,-51 -1,-51"
        fill="none" stroke="#efeaf3" stroke-width="1.1" stroke-linecap="round" opacity=".5"/>
  <path d="M2,-50.6 C11,-49.5 17,-45 17,-38" fill="none" stroke="{C["red"]}" stroke-width="1.1" opacity=".55" stroke-linecap="round"/>
  <g fill="{glass}">{"".join(win)}</g>
  <g fill="{glass}" opacity=".8">{arches}</g>
  <g fill="{glass}" opacity=".6">{drum}</g>
</g>"""


def flag_charm(x, y):
    """A small lucky charm hanging from the branch: the flag of Bosnia and
    Herzegovina in a gold frame, on a red cord with a tassel. Sways gently."""
    w, h = 50, 25  # the flag is 2:1
    blue, yellow = "#0a2f9c", "#fecb00"

    def star(cx, cy, r):
        pts = []
        for i in range(10):
            rr = r if i % 2 == 0 else r * 0.42
            a = math.radians(-90 + i * 36)
            pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
        return f'<polygon points="{" ".join(pts)}"/>'

    # yellow triangle: top edge from 26.5% to 76.5% of the width, down to the bottom
    x1, x2 = 0.265 * w, 0.765 * w
    # nine stars along the hypotenuse; the first and last are cut in half by the edge
    stars = "".join(star(x1 - 0.1 * w + t / 8 * (x2 - x1), t / 8 * h, 2.35) for t in range(9))
    tassel = "".join(
        f'<path d="M0,66 Q{dx * 0.6:.1f},76 {dx},{88 - abs(dx) * 0.5:.1f}"/>' for dx in (-6.5, -3.2, 0, 3.2, 6.5)
    )
    return f"""
<g transform="translate({x},{y})"><g class="charm">
  <path d="M0,0 V20" stroke="{C["red"]}" stroke-width="1.5"/>
  <circle cx="0" cy="19" r="2.7" fill="{C["gold"]}"/>
  <rect x="{-w / 2 - 2.5}" y="21.5" width="{w + 5}" height="{h + 5}" rx="4.5" fill="{C["gold"]}"/>
  <g transform="translate({-w / 2},24)">
    <clipPath id="flagclip"><rect width="{w}" height="{h}" rx="2.5"/></clipPath>
    <g clip-path="url(#flagclip)">
      <rect width="{w}" height="{h}" fill="{blue}"/>
      <path d="M{x1:.2f},0 H{x2:.2f} V{h}Z" fill="{yellow}"/>
      <g fill="#fff">{stars}</g>
    </g>
  </g>
  <circle cx="0" cy="54.5" r="2.4" fill="{C["gold"]}"/>
  <circle cx="0" cy="59.8" r="2.5" fill="{C["jade"]}"/>
  <rect x="-2.6" y="62.4" width="5.2" height="4" rx="1" fill="{C["gold"]}"/>
  <g fill="none" stroke="{C["red"]}" stroke-width="1.5" stroke-linecap="round">{tassel}</g>
</g></g>"""


def motifs(seed):
    """Faint gold 'constellations' in the night sky, one for each field. They
    take turns: each draws itself, holds for a few seconds and fades out.
      1. linear model  - a scatter of stars with its least-squares line
      2. generalised linear model - 0/1 data with its logistic curve
      3. statistics    - a normal density with mu and +/- sigma marked
      4. operations research - an LP feasible region, simplex path to the optimum
    """
    rng = random.Random(seed + 1000)
    line, star = C["gold_pale"], C["cream"]
    serif = "Georgia, 'Times New Roman', serif"

    def label(x, y, body, size=13):
        return (f'<text x="{x}" y="{y}" font-family="{serif}" font-style="italic" '
                f'font-size="{size}" fill="{line}">{body}</text>')

    sup_t = '<tspan dy="-5" font-size="9">T</tspan><tspan dy="5">'

    # 1 -- linear model: points, residuals, and the actual OLS fit through them
    xs = [14 + i * 15.5 + rng.uniform(-5, 5) for i in range(10)]
    ys = [86 - 0.46 * x + rng.uniform(-13, 13) for x in xs]
    n, mx, my = len(xs), sum(xs) / len(xs), sum(ys) / len(ys)
    b1 = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    b0 = my - b1 * mx
    fit = lambda x: b0 + b1 * x
    pts = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.9"/>' for x, y in zip(xs, ys))
    resid = "".join(f'M{x:.1f},{y:.1f} V{fit(x):.1f}' for x, y in zip(xs, ys))
    regression = f"""
<g class="motif m1" transform="translate(528,114)">
  <path d="M0,0 V100 H172" fill="none" stroke="{line}" stroke-width=".8" opacity=".55"/>
  <path d="{resid}" stroke="{line}" stroke-width=".8" opacity=".6"/>
  <path class="trace" pathLength="1" d="M4,{fit(4):.1f} L168,{fit(168):.1f}" fill="none" stroke="{line}" stroke-width="1.2"/>
  <g fill="{star}">{pts}</g>
  {label(92, 92, "y = X&#946; + &#949;")}
</g>"""

    # 2 -- generalised linear model: binary outcomes and the logistic mean curve
    lo, hi = 58, 8
    sig = lambda x: lo - (lo - hi) / (1 + math.exp(-(x - 82) / 12))
    scurve = "M" + " L".join(f"{x},{sig(x):.1f}" for x in range(0, 165, 4))
    zeros = "".join(f'<circle cx="{x}" cy="{lo}" r="1.8"/>' for x in (10, 24, 38, 52, 66, 93))
    ones = "".join(f'<circle cx="{x}" cy="{hi}" r="1.8"/>' for x in (73, 100, 114, 128, 142, 156))
    glm = f"""
<g class="motif m2" transform="translate(540,34)">
  <path d="M0,{lo} H164" stroke="{line}" stroke-width=".8" opacity=".55"/>
  <path d="M0,{hi} H164" stroke="{line}" stroke-width=".8" stroke-dasharray="2 3" opacity=".55"/>
  <path class="trace" pathLength="1" d="{scurve}" fill="none" stroke="{line}" stroke-width="1.2"/>
  <g fill="{star}">{zeros}{ones}</g>
  {label(4, 32, "g(&#956;) = X&#946;")}
</g>"""

    # 3 -- statistics: normal density
    mu, sd, top, base = 86, 27, 54, 60
    dens = lambda x: base - top * math.exp(-((x - mu) / sd) ** 2 / 2)
    curve = "M" + " L".join(f"{x},{dens(x):.1f}" for x in range(0, 173, 4))
    normal = f"""
<g class="motif m3" transform="translate(336,26)">
  <path d="M0,{base} H172" stroke="{line}" stroke-width=".8" opacity=".55"/>
  <path d="M{mu},{base} V{dens(mu):.1f} M{mu - sd},{base} V{dens(mu - sd):.1f} M{mu + sd},{base} V{dens(mu + sd):.1f}"
        stroke="{line}" stroke-width=".8" stroke-dasharray="2 3" opacity=".7"/>
  <path class="trace" pathLength="1" d="{curve}" fill="none" stroke="{line}" stroke-width="1.2"/>
  <g fill="{star}"><circle cx="{mu}" cy="{dens(mu):.1f}" r="1.9"/>
    <circle cx="{mu - sd}" cy="{dens(mu - sd):.1f}" r="1.5"/><circle cx="{mu + sd}" cy="{dens(mu + sd):.1f}" r="1.5"/></g>
  {label(126, 20, "N(&#956;, &#963;&#178;)")}
</g>"""

    # 4 -- operations research: feasible region and the simplex walk to the optimum
    poly = [(8, 106), (8, 44), (36, 16), (76, 32), (92, 78), (62, 106)]
    opt = poly[3]
    region = "M" + " L".join(f"{x},{y}" for x, y in poly) + "Z"
    walk = "M" + " L".join(f"{x},{y}" for x, y in poly[:4])
    verts = "".join(f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x, y in poly)
    lp = f"""
<g class="motif m4" transform="translate(1084,128)">
  <path d="M8,0 V106 H104" fill="none" stroke="{line}" stroke-width=".8" opacity=".55"/>
  <path d="{region}" fill="{line}" fill-opacity=".1" stroke="{line}" stroke-width=".8" opacity=".8"/>
  <path d="M{opt[0] - 30},{opt[1] - 22} L{opt[0] + 26},{opt[1] + 19}" stroke="{line}" stroke-width=".8" stroke-dasharray="2 3"/>
  <path class="trace" pathLength="1" d="{walk}" fill="none" stroke="{C["gold"]}" stroke-width="1.6" stroke-linejoin="round"/>
  <g fill="{star}">{verts}</g>
  <circle cx="{opt[0]}" cy="{opt[1]}" r="3.2" fill="{C["gold"]}"/>
  <circle cx="{opt[0]}" cy="{opt[1]}" r="6.5" fill="none" stroke="{C["gold"]}" stroke-width=".8"/>
  {label(22, 76, "Ax &#8804; b", 12)}
  {label(28, -6, "max c" + sup_t + "x</tspan>")}
</g>"""
    return regression + glm + normal + lp


def mascot():
    """
    The deer spirit, drawn around a local origin at the middle of its feet
    (y = 0 is the ground, negative y is up). Roughly 130 wide and 185 tall.
    """
    c = C

    def ear(side):
        x, rot = (40 * side, 66 * side)
        cls = "ear-twitch" if side > 0 else "ear-twitch late"
        return (
            f'<g transform="translate({x},-124) rotate({rot})"><g class="{cls}">'
            f'<path d="M0,2 C-15,-8 -13,-36 0,-48 C13,-36 15,-8 0,2Z" fill="{c["fur_dark"]}"/>'
            f'<path d="M0,-5 C-8,-12 -7,-31 0,-39 C7,-31 8,-12 0,-5Z" fill="#f2b3ad"/>'
            f"</g></g>"
        )

    def antler(side):
        s = side
        return (
            f'<g fill="none" stroke="{c["antler"]}" stroke-width="6" stroke-linecap="round">'
            f'<path d="M{14 * s},-140 C{17 * s},-156 {27 * s},-166 {36 * s},-176"/>'
            f'<path d="M{23 * s},-159 C{21 * s},-169 {16 * s},-176 {11 * s},-182" stroke-width="5"/>'
            f"</g>"
            f'<circle cx="{11 * s}" cy="-182" r="3" fill="{c["gold"]}"/>'
        )

    def eye(side):
        return (
            f'<g transform="translate({21 * side},-110)"><g class="blink">'
            f'<ellipse rx="5.6" ry="7.2" fill="{c["brown"]}"/>'
            f'<circle cx="1.9" cy="-2.6" r="2" fill="#fff"/>'
            f'<circle cx="-1.6" cy="2.4" r="1" fill="#fff" opacity=".7"/>'
            f"</g></g>"
        )

    collar = "".join(
        f'<circle cx="{x}" cy="{-65 - abs(x) * 0.1:.1f}" r="12"/>'
        for x in (-36, -24, -12, 0, 12, 24, 36)
    )

    return f"""
<g class="mascot">
  <ellipse cx="0" cy="3" rx="60" ry="7" fill="#4b3a5c" opacity=".28"/>
  <g transform="translate(44,-20)"><g class="wag">
    <ellipse cx="9" cy="-3" rx="12" ry="8.5" fill="{c["cream"]}" transform="rotate(-28)"/>
  </g></g>
  <g class="breathe">
    <path d="M-28,-82 C-52,-62 -58,-26 -52,-5 Q0,9 52,-5 C58,-26 52,-62 28,-82Z" fill="url(#cloak)"/>
    <path d="M-53,-13 Q0,1 53,-13" fill="none" stroke="{c["gold"]}" stroke-width="3"/>
    <path d="M-50,-22 Q0,-9 50,-22" fill="none" stroke="{c["gold"]}" stroke-width="1" opacity=".7"/>
    {lily(-25, -35, 0.82)}{lily(25, -35, 0.82)}
    <ellipse cx="-17" cy="-1" rx="10" ry="6" fill="{c["brown"]}"/>
    <ellipse cx="17" cy="-1" rx="10" ry="6" fill="{c["brown"]}"/>
    <g fill="#ffffff">{collar}</g>
    <g fill="{c["snow_shade"]}" opacity=".55">
      <circle cx="-30" cy="-60" r="3"/><circle cx="-7" cy="-57" r="3"/><circle cx="19" cy="-58" r="3"/>
    </g>
  </g>
  <g class="bob">
    {antler(-1)}{antler(1)}
    {blossom(37, -177, 1.0, c["blossom"], 12)}
    {bud(-37, -177, 3.4)}
    {ear(-1)}{ear(1)}
    <ellipse cx="0" cy="-108" rx="47" ry="41" fill="url(#fur)"/>
    <ellipse cx="0" cy="-93" rx="27" ry="20" fill="{c["cream"]}"/>
    <g fill="{c["cream"]}" opacity=".85">
      <circle cx="-11" cy="-135" r="2.6"/><circle cx="0" cy="-139" r="2.6"/><circle cx="11" cy="-135" r="2.6"/>
    </g>
    <ellipse cx="-33" cy="-96" rx="7.5" ry="4.6" fill="{c["pink"]}" opacity=".55"/>
    <ellipse cx="33" cy="-96" rx="7.5" ry="4.6" fill="{c["pink"]}" opacity=".55"/>
    {eye(-1)}{eye(1)}
    <ellipse cx="0" cy="-100" rx="5.2" ry="3.7" fill="{c["brown"]}"/>
    <path d="M-5.5,-92 Q-2.7,-88.6 0,-92 Q2.7,-88.6 5.5,-92" fill="none" stroke="{c["brown"]}" stroke-width="1.7" stroke-linecap="round"/>
  </g>
  <g transform="translate(0,-57)"><g class="bell">
    <path d="M-7,-2 L0,3 L7,-2" fill="none" stroke="{c["red_deep"]}" stroke-width="2.4" stroke-linecap="round"/>
    <circle cx="0" cy="8" r="6.2" fill="{c["gold"]}"/>
    <path d="M-3.6,9 h7.2 M0,9 v3.4" stroke="{c["red_dark"]}" stroke-width="1.3" stroke-linecap="round"/>
    <circle cx="-2" cy="5.6" r="1.4" fill="#fff" opacity=".8"/>
  </g></g>
</g>"""


def chibi():
    """A chibi self-portrait mascot: tousled wavy dark hair with a side-swept
    fringe, thick brows, clean-shaven, a navy and red hooded rain jacket, one
    hand waving. Same local frame as the deer (feet at y = 0)."""
    c = C
    skin, skin_sh = "#f5d5b8", "#e8bd9c"
    hair, hair_hi = "#35261f", "#5c4436"
    navy, navy_hi, navy_lo = "#26335f", "#35447c", "#1a2344"
    steel, cord = "#b9c2d6", "#e9ecf5"
    torso = "M-27,-80 C-43,-66 -45,-36 -41,-16 Q0,-8 41,-16 C45,-36 43,-66 27,-80Z"

    def eye(side):
        return (
            f'<g transform="translate({17.5 * side},-107)"><g class="blink">'
            f'<ellipse rx="5.2" ry="6.6" fill="#3a2418"/>'
            f'<circle cx="1.8" cy="-2.4" r="1.9" fill="#fff"/>'
            f'<circle cx="-1.5" cy="2.2" r=".9" fill="#fff" opacity=".7"/>'
            f"</g></g>"
        )

    def sleeve():
        # drawn hanging down from the shoulder at (0, 0)
        return (
            f'<rect x="-9" y="-2" width="18" height="37" rx="9" fill="{navy}"/>'
            f'<rect x="-9" y="17" width="18" height="8" fill="url(#cloak)"/>'
            f'<rect x="-9" y="29" width="18" height="6" rx="2.5" fill="{navy_lo}"/>'
        )

    return f"""
<g class="mascot">
  <ellipse cx="0" cy="3" rx="54" ry="7" fill="#4b3a5c" opacity=".28"/>
  <g class="breathe">
    <!-- legs and shoes -->
    <rect x="-21" y="-22" width="17" height="20" rx="5" fill="#2d2d38"/>
    <rect x="4" y="-22" width="17" height="20" rx="5" fill="#2d2d38"/>
    <ellipse cx="-14" cy="-1" rx="12" ry="6" fill="{c["brown"]}"/>
    <ellipse cx="14" cy="-1" rx="12" ry="6" fill="{c["brown"]}"/>
    <!-- hood resting on the shoulders -->
    <path d="M-41,-73 C-50,-92 -42,-110 -30,-114 L30,-114 C42,-110 50,-92 41,-73 C24,-63 -24,-63 -41,-73Z" fill="{navy_lo}"/>
    <!-- jacket: navy shell, red chest band -->
    <clipPath id="jacket"><path d="{torso}"/></clipPath>
    <path d="{torso}" fill="{navy}"/>
    <g clip-path="url(#jacket)">
      <path d="M-50,-53 Q0,-62 50,-53 V-31 Q0,-40 -50,-31Z" fill="url(#cloak)"/>
      <path d="M-50,-53 Q0,-62 50,-53" fill="none" stroke="{cord}" stroke-width="1.5"/>
      <path d="M-50,-21 Q0,-13 50,-21 V0 H-50Z" fill="{navy_lo}"/>
    </g>
    <path d="M0,-72 V-12" stroke="{steel}" stroke-width="1.3"/>
    <!-- resting arm, with the watch -->
    <g transform="translate(-37,-67) rotate(9)">
      {sleeve()}
      <circle cx="0" cy="42" r="7" fill="{skin}"/>
      <rect x="-7.5" y="35.5" width="15" height="3.6" rx="1.4" fill="#20202a"/>
      <rect x="-3" y="34.6" width="6" height="5.2" rx="1.3" fill="#cfc9bf"/>
    </g>
    <path d="M17,-38.5 h12" stroke="{navy_lo}" stroke-width="1.5" stroke-linecap="round"/>
    <rect x="16" y="-40" width="2.4" height="3.6" rx=".8" fill="{steel}"/>
  </g>
  <!-- waving arm -->
  <g transform="translate(34,-66)"><g class="wave">
    <g transform="rotate(-142)">
      {sleeve()}
      <circle cx="0" cy="41" r="7.6" fill="{skin}"/>
      <path d="M-5,45 q1,5 2.4,0 M-1.2,46.5 q1,5 2.4,0 M2.6,45 q1,5 2.4,0" fill="{skin}" stroke="{skin_sh}" stroke-width=".8"/>
    </g>
  </g></g>
  <g class="bob">
    <!-- hair behind the head: some lift on top, close at the sides -->
    <path fill="{hair}" d="M-45,-112 C-51,-124 -49,-141 -38,-151 C-34,-158 -24,-162 -14,-158
      C-8,-165 6,-167 12,-160 C22,-165 36,-160 40,-150 C50,-141 51,-124 45,-112Z"/>
    <g fill="{hair}">
      <path d="M-5,-162 q3,-8 11,-8 q-5,4 -3,9Z"/><path d="M24,-159 q8,-8 15,-3 q-8,1 -9,9Z"/>
    </g>
    <!-- ears, head -->
    <circle cx="-43" cy="-103" r="7.5" fill="{skin}"/><circle cx="43" cy="-103" r="7.5" fill="{skin}"/>
    <circle cx="-43.5" cy="-103" r="3.6" fill="{skin_sh}"/><circle cx="43.5" cy="-103" r="3.6" fill="{skin_sh}"/>
    <ellipse cx="0" cy="-106" rx="43.5" ry="39" fill="{skin}"/>
    <!-- side locks over the ears -->
    <g fill="{hair}">
      <path d="M-46,-124 C-49,-117 -48,-111 -45,-106 C-45,-112 -43,-117 -40,-121Z"/>
      <path d="M46,-124 C49,-117 48,-111 45,-106 C45,-112 43,-117 40,-121Z"/>
    </g>
    <!-- fringe: wavy locks swept to one side -->
    <path fill="{hair}" d="M-44.5,-110 C-48,-128 -42,-146 -22,-149 C-8,-152 10,-152 24,-149 C42,-146 48,-128 44.5,-110
      C43,-114 41,-117 38,-120 C30,-121 30,-128 26,-130 C23,-126 20,-125 21,-121
      C13,-122 9,-129 5,-131 C2,-127 -1,-124 0,-120 C-8,-121 -13,-129 -17,-131
      C-20,-127 -23,-125 -22,-121 C-30,-122 -34,-127 -38,-129 C-41,-124 -43,-117 -44.5,-110Z"/>
    <g fill="none" stroke="{hair_hi}" stroke-width="1.5" stroke-linecap="round" opacity=".9">
      <path d="M-32,-145 C-20,-150 -9,-146 -3,-135"/><path d="M-12,-154 C5,-157 16,-149 20,-137"/>
      <path d="M12,-155 C26,-153 34,-145 37,-134"/><path d="M-41,-136 C-38,-144 -33,-147 -28,-142"/>
      <path d="M-22,-140 C-18,-136 -17,-132 -19,-128"/>
    </g>
    <!-- brows, eyes, nose, mouth -->
    <g fill="none" stroke="#2b1e18" stroke-width="3.6" stroke-linecap="round">
      <path d="M-26,-118 Q-18,-122 -10,-118.5"/><path d="M26,-118 Q18,-122 10,-118.5"/>
    </g>
    <ellipse cx="-31" cy="-95" rx="7" ry="4.2" fill="{c["pink"]}" opacity=".45"/>
    <ellipse cx="31" cy="-95" rx="7" ry="4.2" fill="{c["pink"]}" opacity=".45"/>
    {eye(-1)}{eye(1)}
    <g fill="none" stroke="#2b1e18" stroke-width="1.5" stroke-linecap="round" opacity=".85">
      <path d="M-23.5,-110.5 Q-17.5,-115 -11.5,-110.5"/><path d="M23.5,-110.5 Q17.5,-115 11.5,-110.5"/>
    </g>
    <path d="M-2,-98 q2.2,2.6 4.4,0" fill="none" stroke="{skin_sh}" stroke-width="1.8" stroke-linecap="round"/>
    <path d="M-6.5,-88 Q0,-83 6.5,-88" fill="none" stroke="#a5533f" stroke-width="1.9" stroke-linecap="round"/>
  </g>
  <!-- collar zipped up to the chin, drawstrings -->
  <path d="M-26,-77 C-14,-69 14,-69 26,-77 L28,-64 C14,-55 -14,-55 -28,-64Z" fill="{navy_hi}"/>
  <path d="M0,-71 V-57" stroke="{steel}" stroke-width="1.3"/>
  <rect x="-1.6" y="-70" width="3.2" height="5" rx="1" fill="{steel}"/>
  <g fill="none" stroke="{cord}" stroke-width="1.3" stroke-linecap="round">
    <path d="M-10,-60 q-2,8 -1,15"/><path d="M10,-60 q2,8 1,14"/>
  </g>
  <rect x="-12.2" y="-45.5" width="2.6" height="4" rx="1" fill="{steel}"/><rect x="9.8" y="-46.5" width="2.6" height="4" rx="1" fill="{steel}"/>
</g>"""


def zurich_skyline(extras=True):
    """Zurich on the horizon at dusk. Left to right: St. Peter with its big clock
    face, the slender spire of the Fraumunster, the twin towers of the
    Grossmunster, and ETH's domed main building up on its hill."""
    rng = random.Random(1351)
    rng2 = random.Random(2026)  # flicker choices, kept apart so the town layout never changes
    far, near, near_hi, glass = "#2b2237", "#3a2e48", "#463853", C["gold_pale"]
    roofs = []  # snow lying on the roofs
    base = 288
    deep = 60  # walls run down behind the snowbank

    def windows(x0, x1, y_top, rows, step=5.2, p=0.5):
        out = ""
        for r in range(rows):
            x = x0 + 2
            while x < x1 - 3:
                if rng.random() < p:
                    flick = ""
                    if extras and rng2.random() < 0.3:
                        d = rng2.uniform(2.5, 6)
                        flick = f' class="tw" style="animation-duration:{d:.1f}s;animation-delay:{-rng2.uniform(0, d):.1f}s"'
                    out += (f'<rect x="{x:.1f}" y="{y_top + r * 6.2:.1f}" width="1.9" height="3" '
                            f'opacity="{rng.uniform(0.3, 0.85):.2f}"{flick}/>')
                x += step
        return out

    shapes, lights = [], []

    # old-town houses, gabled, in a row
    x = 404
    while x < 648:
        w = rng.uniform(9, 15)
        h = rng.uniform(11, 19)
        top = base - h
        if rng.random() < 0.7:
            shapes.append(f'<path d="M{x:.1f},{base + deep} V{top:.1f} L{x + w / 2:.1f},{top - w * 0.45:.1f} L{x + w:.1f},{top:.1f} V{base + deep}Z"/>')
            roofs.append(f"M{x + 0.6:.1f},{top:.1f} L{x + w / 2:.1f},{top - w * 0.45:.1f} L{x + w - 0.6:.1f},{top:.1f}")
        else:
            shapes.append(f'<rect x="{x:.1f}" y="{top - 3:.1f}" width="{w:.1f}" height="{h + 3 + deep:.1f}"/>')
            roofs.append(f"M{x + 0.6:.1f},{top - 3:.1f} H{x + w - 0.6:.1f}")
        lights.append(windows(x, x + w, top + 2.5, 2, step=4.2, p=0.45))
        x += w + rng.uniform(-1, 0.8)

    # St. Peter: square tower, big clock face, pointed spire
    sp = 452
    shapes.append(f'<rect x="{sp - 5.5}" y="{base - 36}" width="11" height="{36 + deep}"/>')
    shapes.append(f'<path d="M{sp - 6.5},{base - 36} L{sp},{base - 56} L{sp + 6.5},{base - 36}Z"/>')
    shapes.append(f'<path d="M{sp + 5},{base + deep} V{base - 17} L{sp + 17},{base - 23} L{sp + 29},{base - 17} V{base + deep}Z"/>')
    clock = (f'<circle cx="{sp}" cy="{base - 27.5}" r="3.9" fill="{glass}" opacity=".85"/>'
             f'<path d="M{sp},{base - 27.5} v-2.6 M{sp},{base - 27.5} h1.9" stroke="{far}" stroke-width=".7"/>')

    # Fraumunster: tower with a very slender spire, steep nave roof
    fm = 508
    shapes.append(f'<rect x="{fm - 4.5}" y="{base - 30}" width="9" height="{30 + deep}"/>')
    shapes.append(f'<path d="M{fm - 5},{base - 30} L{fm},{base - 60} L{fm + 5},{base - 30}Z"/>')
    shapes.append(f'<path d="M{fm - 30},{base + deep} V{base - 15} L{fm - 17},{base - 25} L{fm - 4},{base - 15} V{base + deep}Z"/>')
    lights.append(f'<rect x="{fm - 1}" y="{base - 25}" width="2" height="5" opacity=".7"/>')

    # Grossmunster: twin towers with small domed caps, nave behind
    gm = 590
    for tx in (gm - 8, gm + 8):
        shapes.append(f'<rect x="{tx - 5}" y="{base - 37}" width="10" height="{37 + deep}"/>')
        shapes.append(f'<rect x="{tx - 3.8}" y="{base - 44}" width="7.6" height="8"/>')
        shapes.append(f'<path d="M{tx - 4.4},{base - 44} C{tx - 4.4},{base - 51} {tx + 4.4},{base - 51} {tx + 4.4},{base - 44}Z"/>')
        shapes.append(f'<path d="M{tx},{base - 49} v-4.5" stroke="{near}" stroke-width="1"/>')
        lights.append(f'<rect x="{tx - 1}" y="{base - 42.5}" width="2" height="4" opacity=".75"/>'
                      f'<rect x="{tx - 1}" y="{base - 30}" width="2" height="4.5" opacity=".5"/>')
    shapes.append(f'<path d="M{gm + 12},{base + deep} V{base - 20} L{gm + 26},{base - 29} L{gm + 40},{base - 20} V{base + deep}Z"/>')

    # snow on the landmark roofs
    roofs += [
        f"M{sp - 6},{base - 36.4} L{sp},{base - 55.5}",
        f"M{sp + 5.6},{base - 17} L{sp + 17},{base - 23} L{sp + 28.4},{base - 17}",
        f"M{fm - 4.6},{base - 30.4} L{fm},{base - 59.5}",
        f"M{fm - 29.4},{base - 15} L{fm - 17},{base - 25} L{fm - 4.6},{base - 15}",
        f"M{gm + 12.6},{base - 20} L{gm + 26},{base - 29} L{gm + 39.4},{base - 20}",
    ]
    for tx in (gm - 8, gm + 8):
        roofs.append(f"M{tx - 4.2},{base - 45} C{tx - 4.2},{base - 51} {tx + 1},{base - 51} {tx + 2},{base - 50}")

    # the Alps, far behind everything, with a little snow on the peaks
    peaks_l = [(-10, 292), (30, 278), (62, 286), (104, 270), (146, 282), (196, 268), (244, 280), (296, 266),
               (344, 278), (398, 260), (446, 272), (492, 254), (538, 268), (584, 252), (640, 266), (700, 300)]
    peaks_r = [(1056, 310), (1086, 274), (1112, 284), (1146, 262), (1176, 276), (1212, 258)]
    ridge = ("M-10,340 L" + " L".join(f"{x},{y}" for x, y in peaks_l) + " V340Z "
             "M" + " L".join(f"{x},{y}" for x, y in peaks_r) + " V340 H1056Z")
    caps = "".join(
        f'<path d="M{x - 7},{y + 5.4} L{x},{y} L{x + 7},{y + 5.4} L{x + 3},{y + 3.6} L{x},{y + 6.4} L{x - 3},{y + 3.6}Z"/>'
        for x, y in peaks_l[1:-1:2] + [(1146, 262)]
    )
    alps = f'<path d="{ridge}" fill="#231a2e"/><g fill="#3d3149" opacity=".9">{caps}</g>' if extras else ""

    # a blue and white tram gliding past the old town
    tram_windows = "".join(f'<rect x="{x}" y="-6.5" width="2.6" height="2.5"/>'
                           for x in (1.6, 5.3, 9, 12.7, 19.7, 23.4, 27.1, 30.8))
    tram = f"""
  <g class="tram"><g transform="rotate(-2.5)">
    <rect x="0" y="-7.6" width="17" height="7.6" rx="1.7" fill="#eef1f7"/>
    <rect x="18.2" y="-7.6" width="17" height="7.6" rx="1.7" fill="#eef1f7"/>
    <rect x="16.4" y="-6.6" width="2.4" height="6" fill="#3a4150"/>
    <path d="M0,-3 H17 V-1.4 A1.4,1.4 0 0 1 15.6,0 H1.4 A1.4,1.4 0 0 1 0,-1.4Z M18.2,-3 H35.2 V-1.4 A1.4,1.4 0 0 1 33.8,0 H19.6 A1.4,1.4 0 0 1 18.2,-1.4Z" fill="#2f62b8"/>
    <g fill="{glass}">{tram_windows}</g>
    <path d="M8,-7.6 l3,-3.8 l3,3.8" fill="none" stroke="#8b93a8" stroke-width=".7"/>
    <circle cx="35.4" cy="-1.6" r=".9" fill="#fff3c4"/>
  </g></g>""" if extras else ""

    snow_on_roofs = (f'<path d="{" ".join(roofs)}" fill="none" stroke="#efeaf3" stroke-width="1" '
                     f'stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>') if extras else ""

    return f"""
<clipPath id="above-snow"><path d="M0,301 C150,271 330,301 520,287 C710,273 860,263 1010,287 C1160,311 1140,297 1200,281 V0 H0Z"/></clipPath>
<g clip-path="url(#above-snow)">
  {alps}
  <path d="M560,{base + deep} V282 C610,278 660,266 712,262 S800,266 850,280 V{base + deep}Z" fill="{far}" opacity=".9"/>
  {eth_building(718, 268, 0.78)}
  <g fill="{near}"><rect x="404" y="{base - 9}" width="246" height="{deep}"/>{"".join(shapes)}</g>
  <g fill="none" stroke="{near_hi}" stroke-width=".8">
    <path d="M{sp - 6.5},{base - 36} h13 M{fm - 5},{base - 30} h10 M{gm - 13},{base - 37} h10 M{gm + 3},{base - 37} h10"/>
  </g>
  {snow_on_roofs}
  <g fill="{glass}">{"".join(lights)}</g>
  {clock}{tram}
</g>"""


def night_sky(seed):
    """Twinkling stars, a few four-point sparkles, and a shooting star now and then."""
    rng = random.Random(seed + 77)
    sx, sy = 935, 168
    out = []
    n = 0
    while n < 56:
        x, y = rng.uniform(16, W - 16), rng.uniform(14, 232)
        if math.hypot(x - sx, y - sy) < 205:
            continue  # keep the sun and its halo clean
        r = rng.choice([0.6, 0.7, 0.8, 0.9, 1.1, 1.3])
        dur = rng.uniform(2.2, 5.5)
        col = rng.choice(["#ffffff", "#ffffff", C["gold_pale"], "#cfd8ff"])
        out.append(f'<circle class="tw" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}" '
                   f'style="animation-duration:{dur:.1f}s;animation-delay:{-rng.uniform(0, dur):.1f}s"/>')
        n += 1
    for x, y, k in [(48, 52, 1.0), (196, 36, 0.7), (300, 70, 0.85), (470, 116, 0.75),
                    (30, 196, 0.8), (432, 198, 0.7), (1168, 104, 0.9)]:
        dur = rng.uniform(3, 6)
        out.append(f'<path class="tw" transform="translate({x},{y}) scale({k})" fill="{C["gold_pale"]}" '
                   f'd="M0,-5 L1.1,-1.1 L5,0 L1.1,1.1 L0,5 L-1.1,1.1 L-5,0 L-1.1,-1.1Z" '
                   f'style="animation-duration:{dur:.1f}s;animation-delay:{-rng.uniform(0, dur):.1f}s"/>')
    out.append(
        '<linearGradient id="streak" gradientUnits="userSpaceOnUse" x1="-90" y1="0" x2="0" y2="0">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".95"/>'
        '</linearGradient>'
        '<g transform="translate(96,20) rotate(16)"><g class="shoot">'
        '<path d="M0,-1.1 L-90,0 L0,1.1Z" fill="url(#streak)"/><circle r="1.5" fill="#fff"/></g></g>'
    )
    return "".join(out)


def clouds():
    """Two flat, layered cloud bands drifting slowly across the face of the sun.
    They are clipped to the disc, like bands painted on it."""
    def band(x, y, k, delay):
        return (f'<g transform="translate({x},{y}) scale({k})"><g class="drift" style="animation-delay:{delay}s" '
                f'fill="#ffe3d6" opacity=".22">'
                f'<rect x="0" y="0" width="70" height="7" rx="3.5"/><rect x="16" y="-7" width="40" height="7" rx="3.5"/>'
                f'<rect x="-12" y="7" width="54" height="7" rx="3.5"/></g></g>')
    return ('<clipPath id="sun-disc"><circle cx="935" cy="168" r="116"/></clipPath>'
            f'<g clip-path="url(#sun-disc)">{band(806, 150, 1.0, 0)}{band(992, 104, 0.9, -9)}</g>')


def snow_details():
    """Warm light from the sun on the snow, a bright rim on the drift, and a
    trail of footprints leading up to where the mascot stands."""
    glow = ('<radialGradient id="snowglow"><stop offset="0" stop-color="#f0624a" stop-opacity=".30"/>'
            '<stop offset="1" stop-color="#f0624a" stop-opacity="0"/></radialGradient>'
            '<ellipse cx="935" cy="322" rx="240" ry="30" fill="url(#snowglow)"/>')
    rim = ('<path d="M0,316 C180,292 380,318 600,304 S900,290 1040,300 S1160,310 1200,300" fill="none" '
           'stroke="#fff" stroke-width="1.3" opacity=".75"/>')
    prints = []
    n = 13
    for i in range(n):
        t = i / (n - 1)
        x = 540 + t * 338
        y = 321 - t * 13.5 + (2.3 if i % 2 else -2.3)
        prints.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="5" ry="2.1" transform="rotate(-4 {x:.1f} {y:.1f})" '
                      f'opacity="{0.18 + 0.62 * t:.2f}"/>')
    return f'{glow}{rim}<g fill="#bdb3c9">{"".join(prints)}</g>'


def cat():
    """Snowflake: a small white cat sitting in the snow, tail flicking."""
    white, shade, line = "#fdfbf8", "#e6dfea", "#cdc4d5"

    def ear(side, cls):
        return (f'<g transform="translate({7.5 * side},-8)"><g class="{cls}">'
                f'<path d="M{-5.5 * side},1 L{-3.2 * side},-10.5 L{5.2 * side},-1.5Z" fill="{white}" stroke="{line}" stroke-width=".8" stroke-linejoin="round"/>'
                f'<path d="M{-3.2 * side},-0.6 L{-2.4 * side},-7.2 L{2.4 * side},-2Z" fill="#f4b7c0"/></g></g>')

    def eye(side):
        return (f'<g transform="translate({5.6 * side},-0.6)"><g class="blink" style="animation-delay:-2.3s">'
                f'<ellipse rx="1.9" ry="2.5" fill="#3a2a30"/><circle cx=".6" cy="-.9" r=".7" fill="#fff"/></g></g>')

    return f"""
<g class="cat">
  <ellipse cx="3" cy="2" rx="23" ry="4" fill="#4b3a5c" opacity=".22"/>
  <g transform="translate(12,-5)"><g class="cattail">
    <path d="M0,0 C13,4 20,-6 15,-17" fill="none" stroke="{line}" stroke-width="7.6" stroke-linecap="round"/>
    <path d="M0,0 C13,4 20,-6 15,-17" fill="none" stroke="{white}" stroke-width="6" stroke-linecap="round"/>
  </g></g>
  <path d="M-14,0 C-18,-13 -13,-27 0,-28 C13,-27 18,-13 14,0Z" fill="{white}" stroke="{line}" stroke-width=".8"/>
  <path d="M-7,-3 C-9,-12 -6,-19 0,-20 C6,-19 9,-12 7,-3Z" fill="{shade}" opacity=".5"/>
  <ellipse cx="-5.6" cy="-1.6" rx="5" ry="3.2" fill="{white}" stroke="{line}" stroke-width=".7"/>
  <ellipse cx="5.6" cy="-1.6" rx="5" ry="3.2" fill="{white}" stroke="{line}" stroke-width=".7"/>
  <g transform="translate(-1,-33) rotate(-7)">
    {ear(-1, "ear-twitch late")}{ear(1, "ear-twitch")}
    <ellipse rx="14" ry="11.8" fill="{white}" stroke="{line}" stroke-width=".8"/>
    <ellipse cx="-9" cy="3.4" rx="2.6" ry="1.6" fill="{C["pink"]}" opacity=".35"/>
    <ellipse cx="9" cy="3.4" rx="2.6" ry="1.6" fill="{C["pink"]}" opacity=".35"/>
    {eye(-1)}{eye(1)}
    <path d="M-1.5,3 h3 l-1.5,1.8Z" fill="{C["pink"]}"/>
    <path d="M0,4.8 q-1.7,2.1 -3.4,.5 M0,4.8 q1.7,2.1 3.4,.5" fill="none" stroke="#b08894" stroke-width=".8" stroke-linecap="round"/>
    <g stroke="{line}" stroke-width=".6" stroke-linecap="round">
      <path d="M-9,4 L-18,2.6 M-9,5.4 L-17.5,7 M9,4 L18,2.6 M9,5.4 L17.5,7"/>
    </g>
  </g>
  <path d="M-8.6,-23.4 Q0,-20 8.2,-24.6" fill="none" stroke="{C["jade"]}" stroke-width="2.1" stroke-linecap="round"/>
  <circle cx="-.4" cy="-20.4" r="1.7" fill="{C["gold"]}"/>
</g>"""


def frame_corners():
    """Slightly heavier gold corners on the thin inner border."""
    a, b, r = 7, 36, 14
    corners = (
        f"M{a},{b} V{a + r} A{r},{r} 0 0 1 {a + r},{a} H{b} "
        f"M{W - b},{a} H{W - a - r} A{r},{r} 0 0 1 {W - a},{a + r} V{b} "
        f"M{W - a},{H - b} V{H - a - r} A{r},{r} 0 0 1 {W - a - r},{H - a} H{W - b} "
        f"M{b},{H - a} H{a + r} A{r},{r} 0 0 1 {a},{H - a - r} V{H - b}"
    )
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.6"/>' for x, y in
                   [(b + 6, a), (a, b + 6), (W - b - 6, a), (W - a, b + 6),
                    (W - a, H - b - 6), (W - b - 6, H - a), (b + 6, H - a), (a, H - b - 6)])
    return (f'<path d="{corners}" fill="none" stroke="{C["gold"]}" stroke-width="1.6" stroke-linecap="round" opacity=".8"/>'
            f'<g fill="{C["gold"]}" opacity=".8">{dots}</g>')


def falling(n_petals, n_snow, rng):
    """Petals and snow specks. Each one picks a fall path, a speed and a
    negative delay, so the sky is already full on the first frame."""
    out = []
    for _ in range(n_petals):
        x = rng.uniform(-60, W)
        dur = rng.uniform(9, 17)
        delay = -rng.uniform(0, dur)
        v = rng.randrange(N_FALL_VARIANTS)
        s = rng.uniform(0.75, 1.5)
        col = rng.choice(PETAL_COLOURS)
        sway = rng.uniform(2.4, 4.2)
        out.append(
            f'<g transform="translate({x:.0f},0)">'
            f'<g class="fall f{v}" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s">'
            f'<g class="sway" style="animation-duration:{sway:.1f}s">'
            f'<path d="M0,-7 C5.5,-6 6.5,2 0,7 C-6.5,2 -5.5,-6 0,-7Z" fill="{col}" '
            f'opacity="{rng.uniform(0.7, 0.95):.2f}" transform="scale({s:.2f})"/>'
            f"</g></g></g>"
        )
    for _ in range(n_snow):
        x = rng.uniform(0, W)
        dur = rng.uniform(12, 24)
        delay = -rng.uniform(0, dur)
        out.append(
            f'<g transform="translate({x:.0f},0)">'
            f'<g class="fall snowfall" style="animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s">'
            f'<circle r="{rng.uniform(1, 2.4):.1f}" fill="#fff" opacity="{rng.uniform(0.35, 0.8):.2f}"/>'
            f"</g></g>"
        )
    return "".join(out)


def styles(rng):
    falls = []
    for i in range(N_FALL_VARIANTS):
        drift = rng.uniform(40, 190)
        spin = rng.choice([-1, 1]) * rng.uniform(200, 620)
        falls.append(
            f"@keyframes fall{i}{{0%{{transform:translate(0,-30px) rotate(0deg);opacity:0}}"
            f"6%{{opacity:1}}88%{{opacity:1}}"
            f"100%{{transform:translate({drift:.0f}px,{H + 30}px) rotate({spin:.0f}deg);opacity:0}}}}"
            f".f{i}{{animation-name:fall{i}}}"
        )
    return f"""
.fall{{animation:fall0 12s linear infinite}}
{"".join(falls)}
@keyframes snowfall{{0%{{transform:translate(0,-10px)}}100%{{transform:translate(46px,{H + 10}px)}}}}
.snowfall{{animation-name:snowfall}}
@keyframes sway{{from{{transform:translateX(-9px)}}to{{transform:translateX(9px)}}}}
.sway{{animation:sway 3s ease-in-out infinite alternate}}
@keyframes bob{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-3px)}}}}
.bob{{animation:bob 3.4s ease-in-out infinite}}
@keyframes breathe{{0%,100%{{transform:scale(1,1)}}50%{{transform:scale(1.012,1.022)}}}}
.breathe{{animation:breathe 3.4s ease-in-out infinite}}
@keyframes blink{{0%,91%,100%{{transform:scaleY(1)}}94%,96%{{transform:scaleY(.08)}}}}
.blink{{animation:blink 4.6s ease-in-out infinite}}
@keyframes twitch{{0%,78%,100%{{transform:rotate(0)}}82%{{transform:rotate(-13deg)}}86%{{transform:rotate(5deg)}}90%{{transform:rotate(-7deg)}}94%{{transform:rotate(0)}}}}
.ear-twitch{{animation:twitch 6.2s ease-in-out infinite}}
.ear-twitch.late{{animation-duration:9.4s;animation-delay:-3s}}
@keyframes wag{{0%,100%{{transform:rotate(-7deg)}}50%{{transform:rotate(11deg)}}}}
.wag{{animation:wag 1.5s ease-in-out infinite}}
@keyframes bell{{0%,100%{{transform:rotate(-5deg)}}50%{{transform:rotate(5deg)}}}}
.bell{{animation:bell 3.4s ease-in-out infinite}}
@keyframes charm{{from{{transform:rotate(-4.5deg)}}to{{transform:rotate(4.5deg)}}}}
.charm{{animation:charm 3.8s ease-in-out infinite alternate}}
@keyframes motif{{0%{{opacity:0}}5%,22%{{opacity:.8}}28%,100%{{opacity:0}}}}
.motif{{opacity:0;animation:motif 28s ease-in-out infinite}}
@keyframes trace{{0%,2%{{stroke-dashoffset:1}}15%,100%{{stroke-dashoffset:0}}}}
.trace{{stroke-dasharray:1;animation:trace 28s ease-out infinite}}
.m2,.m2 .trace{{animation-delay:-21s}}.m3,.m3 .trace{{animation-delay:-14s}}.m4,.m4 .trace{{animation-delay:-7s}}
@keyframes lilysway{{from{{transform:rotate(-1.6deg)}}to{{transform:rotate(1.6deg)}}}}
.lilysway{{animation:lilysway 4.6s ease-in-out infinite alternate}}
@keyframes wave{{0%,100%{{transform:rotate(-9deg)}}50%{{transform:rotate(13deg)}}}}
.wave{{animation:wave 1.1s ease-in-out infinite}}
@keyframes tw{{from{{opacity:.12}}to{{opacity:1}}}}
.tw{{animation:tw 3s ease-in-out infinite alternate}}
@keyframes shoot{{0%,93%{{transform:translateX(0);opacity:0}}94.5%{{opacity:1}}100%{{transform:translateX(250px);opacity:0}}}}
.shoot{{opacity:0;animation:shoot 19s linear infinite}}
@keyframes tram{{0%{{transform:translate(396px,291px);opacity:0}}5%,55%{{opacity:1}}60%,100%{{transform:translate(640px,280.5px);opacity:0}}}}
.tram{{opacity:0;animation:tram 30s linear infinite}}
@keyframes cattail{{0%,100%{{transform:rotate(-7deg)}}50%{{transform:rotate(12deg)}}}}
.cattail{{animation:cattail 3.2s ease-in-out infinite}}
@keyframes drift{{from{{transform:translateX(-12px)}}to{{transform:translateX(14px)}}}}
.drift{{animation:drift 17s ease-in-out infinite alternate}}
@keyframes glow{{0%,100%{{opacity:.5}}50%{{opacity:.95}}}}
.glow{{animation:glow 6s ease-in-out infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.ring{{animation:spin 90s linear infinite}}
@keyframes draw{{from{{stroke-dashoffset:300}}to{{stroke-dashoffset:0}}}}
.draw{{stroke-dasharray:300;animation:draw 2.2s ease-out both}}
@keyframes rise{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:translateY(0)}}}}
.rise{{animation:rise 1.2s ease-out both}}
.rise.d1{{animation-delay:.25s}}.rise.d2{{animation-delay:.9s}}
@media (prefers-reduced-motion:reduce){{.bob,.breathe,.blink,.ear-twitch,.wag,.bell,.glow,.ring,.sway,.charm,.lilysway,.wave,.tw,.cattail,.drift{{animation:none}}.shoot,.tram{{display:none}}.motif{{animation:none;opacity:.3}}.trace{{animation:none;stroke-dasharray:none}}}}
"""


DEFS = f"""
<linearGradient id="sky" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{C["ink"]}"/><stop offset=".55" stop-color="#1d1320"/>
  <stop offset="1" stop-color="{C["ink2"]}"/>
</linearGradient>
<radialGradient id="sun" cx=".4" cy=".35" r=".75">
  <stop offset="0" stop-color="#ee5a3e"/><stop offset=".6" stop-color="{C["red"]}"/>
  <stop offset="1" stop-color="{C["red_deep"]}"/>
</radialGradient>
<radialGradient id="halo">
  <stop offset=".55" stop-color="{C["red"]}" stop-opacity=".5"/>
  <stop offset="1" stop-color="{C["red"]}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="snowbank" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="{C["snow"]}"/><stop offset="1" stop-color="{C["snow_shade"]}"/>
</linearGradient>
<linearGradient id="cloak" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#e24a35"/><stop offset="1" stop-color="{C["red_deep"]}"/>
</linearGradient>
<radialGradient id="fur" cx=".5" cy=".35" r=".8">
  <stop offset="0" stop-color="#f0d0a8"/><stop offset="1" stop-color="{C["fur"]}"/>
</radialGradient>
"""


def fit_font(text, size, max_width, ratio=0.56, spacing=0, floor=28):
    """Rough width estimate so that long text shrinks instead of overflowing."""
    est = len(text) * (size * ratio + spacing)
    return size if est <= max_width else max(floor, int(size * max_width / est))


# ------------------------------------------------------------------ banner --
def build_banner(name, tagline, eyebrow, n_petals, n_snow, seed, flag=True, math_motifs=True, flowers=True, building=True, who="me", extras=True, pet=True):
    rng = random.Random(seed)
    serif = "Georgia, 'Iowan Old Style', 'Times New Roman', serif"
    name_size = fit_font(name, 78, 560)
    tag_size = fit_font(tagline, 20, 620, ratio=0.5, spacing=2, floor=11)
    sx, sy, sr = 935, 168, 116  # the sun

    ring_ticks = "".join(
        f'<circle cx="{(sr + 19) * math.cos(math.radians(a)):.1f}" '
        f'cy="{(sr + 19) * math.sin(math.radians(a)):.1f}" r="{2.2 if a % 90 == 0 else 1.2}"/>'
        for a in range(0, 360, 15)
    )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(name)} - {escape(tagline)}">
<title>{escape(name)}</title>
<defs>{DEFS}<clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath></defs>
<style>{styles(rng)}</style>
<g clip-path="url(#frame)">
  <rect width="{W}" height="{H}" fill="url(#sky)"/>
  {night_sky(seed) if extras else ""}

  <!-- sun -->
  <circle class="glow" cx="{sx}" cy="{sy}" r="{sr + 70}" fill="url(#halo)"/>
  <circle cx="{sx}" cy="{sy}" r="{sr}" fill="url(#sun)"/>
  <g transform="translate({sx},{sy})"><g class="ring">
    <circle r="{sr + 10}" fill="none" stroke="{C["gold"]}" stroke-width="1.2" opacity=".8"/>
    <circle r="{sr + 19}" fill="none" stroke="{C["gold"]}" stroke-width=".6" stroke-dasharray="2 7" opacity=".7"/>
    <g fill="{C["gold"]}">{ring_ticks}</g>
  </g></g>
  {clouds() if extras else ""}

  <!-- Zurich on the horizon -->
  {zurich_skyline(extras) if building else ""}

  <!-- snow -->
  <path d="M0,300 C150,270 330,300 520,286 S860,262 1010,286 S1140,296 1200,280 V{H} H0Z" fill="{C["snow_shade"]}" opacity=".35"/>
  <path d="M0,316 C180,292 380,318 600,304 S900,290 1040,300 S1160,310 1200,300 V{H} H0Z" fill="url(#snowbank)"/>
  {snow_details() if extras else ""}

  <!-- constellations -->
  {motifs(seed) if math_motifs else ""}

  <!-- plum branch -->
  {plum_branch()}
  {flag_charm(742, 64) if flag else ""}

  <!-- Bosnian lilies -->
  {lilies() if flowers else ""}

  <!-- mascot -->
  <g transform="translate({sx},{GROUND}){" scale(1.12)" if who == "me" else ""}">{chibi() if who == "me" else mascot()}</g>
  {f'<g transform="translate(1010,304) scale(1.15)">{cat()}</g>' if pet else ""}

  <!-- petals and snow -->
  {falling(n_petals, n_snow, rng)}

  <!-- text -->
  <g class="rise">
    {lily(86, 104, 0.78)}
    <text x="102" y="110" font-family="{serif}" font-size="15" letter-spacing="6" fill="{C["gold"]}">{escape(eyebrow.upper())}</text>
  </g>
  <text class="rise d1" x="76" y="188" font-family="{serif}" font-size="{name_size}" fill="{C["cream"]}">{escape(name)}</text>
  <g fill="none" stroke="{C["gold"]}" stroke-linecap="round">
    <path class="draw" d="M80,220 H360" stroke-width="1.4"/>
  </g>
  <g class="rise d2" fill="{C["gold"]}">
    {lily(381, 219.5, 0.9)}
    <circle cx="401" cy="220" r="2"/><circle cx="412" cy="220" r="1.3"/>
    <circle cx="80" cy="220" r="2.2"/>
  </g>
  <text class="rise d2" x="80" y="256" font-family="{serif}" font-size="{tag_size}" letter-spacing="2" fill="{C["gold_pale"]}">{escape(tagline)}</text>

  <rect x="7" y="7" width="{W - 14}" height="{H - 14}" rx="14" fill="none" stroke="{C["gold"]}" stroke-width="1" opacity=".35"/>
  {frame_corners() if extras else ""}
</g>
</svg>
"""


def build_mascot(seed, who="me"):
    """The mascot alone on a transparent background, for avatars and footers."""
    rng = random.Random(seed)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" width="240" height="240" role="img" aria-label="mascot">
<defs>{DEFS}</defs>
<style>{styles(rng)}</style>
<g transform="translate(120,226)">{chibi() if who == "me" else mascot()}</g>
</svg>
"""


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--name", default="Emre")
    p.add_argument("--tagline", default="operations research · statistics")
    p.add_argument("--eyebrow", default="hello, I'm", help="small line above the name")
    p.add_argument("--petals", type=int, default=28)
    p.add_argument("--snow", type=int, default=34)
    p.add_argument("--seed", type=int, default=14, help="change it for a different petal layout")
    p.add_argument("--no-flag", action="store_true", help="leave out the hanging flag charm")
    p.add_argument("--no-motifs", action="store_true", help="leave out the maths constellations")
    p.add_argument("--no-lilies", action="store_true", help="leave out the lily flowers in the snow")
    p.add_argument("--no-building", action="store_true", help="leave out the Zurich skyline")
    p.add_argument("--mascot", choices=["me", "deer"], default="me", help="chibi portrait or the deer spirit")
    p.add_argument("--no-cat", action="store_true", help="leave out the cat")
    p.add_argument("--no-extras", action="store_true", help="leave out stars, clouds, tram, Alps, footprints and frame corners")
    p.add_argument("--out", default="banner.svg")
    p.add_argument("--mascot-out", default="mascot.svg")
    a = p.parse_args()

    with open(a.out, "w", encoding="utf-8") as f:
        f.write(build_banner(a.name, a.tagline, a.eyebrow, a.petals, a.snow, a.seed, flag=not a.no_flag, math_motifs=not a.no_motifs, flowers=not a.no_lilies, building=not a.no_building, who=a.mascot,
                               extras=not a.no_extras, pet=not a.no_cat))
    with open(a.mascot_out, "w", encoding="utf-8") as f:
        f.write(build_mascot(a.seed, a.mascot))
    print(f"wrote {a.out} and {a.mascot_out}")


if __name__ == "__main__":
    main()
