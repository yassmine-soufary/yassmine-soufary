#!/usr/bin/env python3
"""Generates every SVG in assets/ (except activity.svg, see build_activity.py).

Run from the repo root:  python scripts/build_assets.py
Pure standard library. All motion is CSS/SMIL inside the SVGs, which GitHub renders
when they are used through <img>. No scripts, no external requests, no web fonts.
"""
import math, random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / "assets"

INK, PANEL, PANEL2 = "#14121a", "#1a1722", "#221e2d"
LAV, LAV2 = "#B9A7DA", "#8F7BB8"
ROSE, ROSE2 = "#D9A3B2", "#B87689"
OFF, SILVER, SAND = "#F3EEE7", "#A8A7B2", "#E4D3C1"

BASE_CSS = """
.mono{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace}
.serif{font-family:'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,'Times New Roman',serif}
.sans{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif}
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
@keyframes drift{0%,100%{transform:translate(0,0)}50%{transform:translate(-16px,12px)}}
@keyframes driftb{0%,100%{transform:translate(0,0)}50%{transform:translate(14px,-10px)}}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes flow{to{stroke-dashoffset:-48}}
.rise{animation:rise 1.1s cubic-bezier(.2,.7,.2,1) backwards}
.dA{animation:drift 17s ease-in-out infinite}
.dB{animation:driftb 23s ease-in-out infinite}
.dC{animation:drift 29s ease-in-out infinite reverse}
.blink{animation:blink 2.4s ease-in-out infinite}
.fb{transform-box:fill-box;transform-origin:center}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def svg(w, h, body, css="", defs="", label=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">\n'
        f"<defs>{defs}</defs>\n<style>{BASE_CSS}{css}</style>\n{body}\n</svg>\n"
    )


def panel(w, h, glow=(), rx=28):
    g = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{gid})"/>' for x, y, r, gid in glow
    )
    return (
        f'<rect width="{w}" height="{h}" rx="{rx}" fill="url(#bg)"/>{g}'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx - .5}" fill="none" stroke="{LAV}" stroke-opacity=".18"/>'
    )


def radial(gid, color, op=.35):
    return (
        f'<radialGradient id="{gid}"><stop offset="0" stop-color="{color}" stop-opacity="{op}"/>'
        f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
    )


BG_DEF = f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{INK}"/></linearGradient>'


def write(rel, content):
    p = A / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")


# --------------------------------------------------------------------------- HERO
def hero():
    W, H = 1200, 520
    rnd = random.Random(11)
    Q = (880, 262)
    NODES = [(748, 176, "RAG", 0), (1046, 138, "LLMs", .35), (1008, 396, "ML", .7)]
    keep_out = [Q] + [(x, y) for x, y, *_ in NODES]
    pts = []
    while len(pts) < 84:
        left = rnd.random() < .14
        if left:
            x = rnd.uniform(30, 560)
            y = rnd.choice([rnd.uniform(24, 96), rnd.uniform(448, 496)])
            op = rnd.uniform(.15, .3)
        else:
            x, y = rnd.uniform(600, 1172), rnd.uniform(24, 498)
            op = rnd.uniform(.35, .9)
        if any(math.hypot(x - a, y - b) < 46 for a, b in keep_out):
            continue
        pts.append((x, y, rnd.choice([1.6, 2, 2.4, 3]), rnd.choice([LAV, LAV, ROSE, SILVER, OFF]), op))
    layers = [[], [], []]
    for i, p in enumerate(pts):
        layers[i % 3].append(p)
    layer_svg = ""
    for li, cls in enumerate(["dA", "dB", "dC"]):
        lines = ""
        L = layers[li]
        for i, a in enumerate(L):
            for b in L[i + 1:]:
                d = math.hypot(a[0] - b[0], a[1] - b[1])
                if d < 150:
                    lines += (
                        f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" '
                        f'stroke="{LAV}" stroke-opacity="{.16 * min(a[4], b[4]):.2f}" stroke-width="1"/>'
                    )
        dots = "".join(
            f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" opacity="{op:.2f}"/>' for x, y, r, c, op in L
        )
        layer_svg += f'<g class="{cls}">{lines}{dots}</g>'

    retr = ""
    for (x, y, lab, dl) in NODES:
        retr += (
            f'<path d="M{Q[0]},{Q[1]} L{x},{y}" pathLength="1" class="retr" style="animation-delay:{dl}s" '
            f'fill="none" stroke="{ROSE}" stroke-width="1.6" stroke-dasharray="1"/>'
            f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{LAV}" stroke-width="1.5" class="halo" style="animation-delay:{dl}s"/>'
            f'<circle cx="{x}" cy="{y}" r="6" fill="{LAV}"/>'
            f'<text x="{x}" y="{y - 36}" text-anchor="middle" class="mono" font-size="22" fill="{OFF}" opacity=".9">{lab}</text>'
        )
    css = """
@keyframes pulse{0%{transform:scale(.15);opacity:.7}100%{transform:scale(1);opacity:0}}
@keyframes retr{0%{stroke-dashoffset:1;opacity:1}16%{stroke-dashoffset:0;opacity:1}84%{stroke-dashoffset:0;opacity:1}95%{stroke-dashoffset:0;opacity:0}100%{stroke-dashoffset:1;opacity:0}}
@keyframes halo{0%,12%{opacity:0;transform:scale(.4)}22%{opacity:1;transform:scale(1)}84%{opacity:1;transform:scale(1)}95%,100%{opacity:0;transform:scale(1.25)}}
.ring{transform-box:fill-box;transform-origin:center;animation:pulse 3.6s ease-out infinite}
.retr{animation:retr 9s ease-in-out infinite}
.halo{transform-box:fill-box;transform-origin:center;animation:halo 9s ease-in-out infinite}
"""
    defs = BG_DEF + radial("gl", LAV, .22) + radial("gr", ROSE, .16)
    body = f"""{panel(W, H)}
<circle cx="930" cy="120" r="360" fill="url(#gl)" class="dB"/>
<circle cx="760" cy="470" r="300" fill="url(#gr)" class="dA"/>
{layer_svg}
{retr}
<g>
<circle cx="{Q[0]}" cy="{Q[1]}" r="130" fill="none" stroke="{ROSE}" stroke-width="1.4" class="ring"/>
<circle cx="{Q[0]}" cy="{Q[1]}" r="130" fill="none" stroke="{ROSE}" stroke-width="1.4" class="ring" style="animation-delay:1.2s"/>
<circle cx="{Q[0]}" cy="{Q[1]}" r="130" fill="none" stroke="{ROSE}" stroke-width="1.4" class="ring" style="animation-delay:2.4s"/>
<circle cx="{Q[0]}" cy="{Q[1]}" r="9" fill="{ROSE}"/>
<circle cx="{Q[0]}" cy="{Q[1]}" r="16" fill="none" stroke="{ROSE}" stroke-opacity=".5"/>
<text x="{Q[0]}" y="{Q[1] + 50}" text-anchor="middle" class="mono" font-size="22" fill="{ROSE}">query: PFE_2027</text>
</g>
<text x="72" y="112" class="mono rise" style="animation-delay:.2s" font-size="20" letter-spacing="3" fill="{SILVER}">COMPUTER ENGINEERING · DATA &amp; AI</text>
<text x="66" y="258" class="serif rise" style="animation-delay:.5s" font-size="112" fill="{OFF}">Yassmine</text>
<text x="186" y="372" class="serif rise" style="animation-delay:.85s" font-size="112" font-style="italic" fill="{LAV}">Soufary</text>
<g class="rise" style="animation-delay:1.3s">
<circle cx="78" cy="446" r="6" fill="{ROSE}" class="blink"/>
<text x="98" y="453" class="mono" font-size="24" fill="{OFF}" opacity=".88">open to a six-month PFE · from February 2027</text>
<text x="72" y="488" class="mono" font-size="20" fill="{SILVER}">Casablanca, Morocco</text>
</g>
<text x="1160" y="50" text-anchor="end" class="mono" font-size="18" fill="{SILVER}" opacity=".6">33.57°N 7.59°W</text>"""
    write("hero.svg", svg(W, H, body, css, defs, "Yassmine Soufary, computer engineering student in data science and AI"))


# --------------------------------------------------------------------------- SECTION HEADERS
def headers():
    items = [
        ("who", "01", "WHO I AM", "a short introduction"),
        ("explore", "02", "WHAT I EXPLORE", "the questions I keep coming back to"),
        ("build", "03", "WHAT I BUILD", "projects, with the repositories"),
        ("toolkit", "04", "MY TOOLKIT", "what I reach for"),
        ("beyond", "05", "BEYOND THE CODE", "competitions, teams and field work"),
        ("connect", "06", "LET'S CONNECT", "the next conversation"),
    ]
    modes = {
        "dark": dict(text=OFF, outline=LAV, line=SILVER, dot=ROSE, sub=SILVER),
        "light": dict(text=INK, outline=LAV2, line="#6f6a7a", dot=ROSE2, sub="#6f6a7a"),
    }
    css = """
.num{paint-order:stroke}
@keyframes trace{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
.tr{stroke-dasharray:1;animation:trace 2.4s cubic-bezier(.5,0,.2,1) backwards}
"""
    for key, num, title, sub in items:
        for mode, c in modes.items():
            title_x = 200
            body = f"""
<text x="0" y="104" class="serif num" font-size="118" font-style="italic" fill="none" stroke="{c['outline']}" stroke-width="1.6">{num}</text>
<text x="{title_x}" y="66" class="sans rise" font-size="38" font-weight="600" letter-spacing="9" fill="{c['text']}">{title.replace("'", "’").replace("&", "&amp;")}</text>
<text x="{title_x}" y="104" class="mono rise" style="animation-delay:.2s" font-size="22" fill="{c['sub']}">{sub}</text>
<path id="p" d="M760,60 L1190,60" pathLength="1" class="tr" fill="none" stroke="{c['line']}" stroke-opacity=".55" stroke-width="1.4"/>
<line x1="1190" y1="48" x2="1190" y2="72" stroke="{c['dot']}" stroke-width="2"/>
<circle r="5" fill="{c['dot']}"><animateMotion dur="5s" repeatCount="indefinite" path="M760,60 L1190,60" keyPoints="0;1;0" keyTimes="0;.5;1" calcMode="linear"/></circle>"""
            write(f"sections/{key}-{mode}.svg", svg(1200, 124, body, css, "", f"{num} {title.title()}"))


# --------------------------------------------------------------------------- RAG DIAGRAM
def rag():
    W, H = 1200, 500
    cx = [130, 365, 600, 835, 1070]
    cy = 270
    labels = ["documents", "embed", "retrieve", "generate", "answer"]
    css = """
@keyframes packet{0%{opacity:0}8%{opacity:1}92%{opacity:1}100%{opacity:0}}
.flow{stroke-dasharray:8 16;animation:flow 2.2s linear infinite}
@keyframes lit{0%,100%{opacity:.35}50%{opacity:1}}
.lit{animation:lit 4.5s ease-in-out infinite}
"""
    defs = BG_DEF + radial("g1", LAV, .2)
    parts = [panel(W, H, [(600, 230, 420, "g1")])]
    parts.append(f'<text x="60" y="86" class="serif rise" font-size="48" font-style="italic" fill="{OFF}">From a question to a grounded answer</text>')
    parts.append(f'<text x="60" y="124" class="mono" font-size="22" fill="{SILVER}">retrieval-augmented generation, as I picture it</text>')
    # connectors: one dashed segment + one packet per gap, so nothing runs through the icons
    for i in range(4):
        a, b = cx[i] + 84, cx[i + 1] - 84
        parts.append(f'<path d="M{a},{cy} L{b},{cy}" fill="none" stroke="{LAV}" stroke-opacity=".5" stroke-width="2" class="flow"/>')
        parts.append(
            f'<circle r="6" fill="{ROSE}"><animateMotion dur="2.4s" begin="{i * .6}s" repeatCount="indefinite" path="M{a},{cy} L{b},{cy}"/></circle>'
        )
    for i, (x, lab) in enumerate(zip(cx, labels)):
        parts.append(f'<text x="{x}" y="{cy - 96}" text-anchor="middle" class="mono" font-size="20" fill="{SILVER}">0{i + 1}</text>')
        parts.append(f'<text x="{x}" y="{cy + 128}" text-anchor="middle" class="mono" font-size="30" fill="{OFF}">{lab}</text>')
    # 1 documents
    x = cx[0]
    parts.append(
        f'<g>'
        f'<rect x="{x - 44}" y="{cy - 58}" width="68" height="88" rx="8" fill="{PANEL2}" stroke="{SILVER}" stroke-opacity=".5"/>'
        f'<rect x="{x - 30}" y="{cy - 46}" width="68" height="88" rx="8" fill="{PANEL2}" stroke="{SILVER}" stroke-opacity=".7"/>'
        f'<rect x="{x - 16}" y="{cy - 34}" width="68" height="88" rx="8" fill="{PANEL2}" stroke="{LAV}"/>'
        + "".join(f'<line x1="{x - 4}" y1="{cy - 14 + k * 16}" x2="{x + 38 - (k % 2) * 14}" y2="{cy - 14 + k * 16}" stroke="{LAV}" stroke-opacity=".7" stroke-width="3" stroke-linecap="round"/>' for k in range(4))
        + "</g>"
    )
    # 2 embed: scatter
    x = cx[1]
    sc = [(-48, -30, LAV), (-20, 18, ROSE), (10, -44, LAV), (34, 6, SILVER), (-6, 44, LAV), (52, -22, ROSE), (-52, 34, SILVER), (26, 40, LAV)]
    parts.append(f'<g>{"".join(f"<circle cx=\"{x + dx}\" cy=\"{cy + dy}\" r=\"7\" fill=\"{c}\" class=\"lit fb\" style=\"animation-delay:{k * .35}s\"/>" for k, (dx, dy, c) in enumerate(sc))}')
    parts.append(f'<path d="M{x - 48},{cy - 30} L{x - 20},{cy + 18} L{x - 52},{cy + 34}" fill="none" stroke="{LAV}" stroke-opacity=".3"/></g>')
    # 3 retrieve
    x = cx[2]
    parts.append(
        f'<g><circle cx="{x}" cy="{cy}" r="58" fill="none" stroke="{ROSE}" stroke-opacity=".5" stroke-dasharray="3 7"/>'
        f'<circle cx="{x}" cy="{cy}" r="8" fill="{ROSE}"/>'
        + "".join(
            f'<line x1="{x}" y1="{cy}" x2="{x + dx}" y2="{cy + dy}" stroke="{ROSE}" stroke-opacity=".7"/><circle cx="{x + dx}" cy="{cy + dy}" r="8" fill="{LAV}"/>'
            for dx, dy in [(-44, -30), (40, -34), (30, 44)]
        )
        + f'<circle cx="{x - 52}" cy="{cy + 40}" r="6" fill="{SILVER}" opacity=".6"/><circle cx="{x + 62}" cy="{cy + 6}" r="6" fill="{SILVER}" opacity=".6"/></g>'
    )
    # 4 generate
    x = cx[3]
    parts.append(
        f'<g><rect x="{x - 66}" y="{cy - 44}" width="132" height="88" rx="22" fill="{PANEL2}" stroke="{LAV}" stroke-width="1.5"/>'
        f'<text x="{x}" y="{cy + 12}" text-anchor="middle" class="mono" font-size="34" fill="{LAV}">LLM</text>'
        f'<circle cx="{x - 20}" cy="{cy + 80 - 24}" r="0" fill="none"/></g>'
    )
    # 5 answer
    x = cx[4]
    parts.append(
        f'<g><path d="M{x - 62},{cy - 44} h124 a20,20 0 0 1 20,20 v52 a20,20 0 0 1 -20,20 h-76 l-26,24 v-24 h-22 a20,20 0 0 1 -20,-20 v-52 a20,20 0 0 1 20,-20 z" transform="translate(-6,0)" fill="{PANEL2}" stroke="{ROSE}" stroke-width="1.5"/>'
        f'<path d="M{x - 30},{cy - 2} l18,18 l36,-38" fill="none" stroke="{ROSE}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>'
    )
    write("explore-rag.svg", svg(W, H, "\n".join(parts), css, defs, "Diagram: documents, embeddings, retrieval, generation, grounded answer"))


# --------------------------------------------------------------------------- PROJECT CARDS
def hexpath(cx, cy, r):
    pts = [(cx + r * math.cos(math.radians(60 * k - 30)), cy + r * math.sin(math.radians(60 * k - 30))) for k in range(6)]
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"


def v_chat(acc):
    return f"""
<circle cx="220" cy="140" r="122" fill="none" stroke="{acc}" stroke-opacity=".5" stroke-dasharray="4 11" class="spinslow fb"/>
<rect x="150" y="86" width="210" height="84" rx="26" fill="{acc}" fill-opacity=".14" stroke="{acc}"/>
<circle cx="204" cy="128" r="7" fill="{acc}" class="td"/><circle cx="232" cy="128" r="7" fill="{acc}" class="td" style="animation-delay:.25s"/><circle cx="260" cy="128" r="7" fill="{acc}" class="td" style="animation-delay:.5s"/>
<rect x="80" y="186" width="170" height="56" rx="22" fill="none" stroke="{ROSE}"/>
<line x1="106" y1="206" x2="214" y2="206" stroke="{ROSE}" stroke-opacity=".7" stroke-width="4" stroke-linecap="round"/>
<line x1="106" y1="222" x2="172" y2="222" stroke="{ROSE}" stroke-opacity=".45" stroke-width="4" stroke-linecap="round"/>
<g class="offtopic"><rect x="372" y="60" width="62" height="34" rx="12" fill="{SILVER}" fill-opacity=".2" stroke="{SILVER}" stroke-opacity=".7"/><path d="M394,70 l18,14 m0,-14 l-18,14" stroke="{SILVER}" stroke-width="2.5" stroke-linecap="round"/></g>
"""


def v_k8s(acc):
    api = (220, 140)
    ring = [(220 + 92 * math.cos(math.radians(a)), 140 + 92 * math.sin(math.radians(a))) for a in (-90, -30, 30, 90, 150, 210)]
    out = f'<path d="{hexpath(*api, 46)}" fill="{acc}" fill-opacity=".22" stroke="{acc}" stroke-width="1.6"/><text x="{api[0]}" y="{api[1] + 8}" text-anchor="middle" class="mono" font-size="22" fill="{acc}">api</text>'
    for i, (x, y) in enumerate(ring):
        cls = "hpa fb" if i % 2 else ""
        out = f'<line x1="{api[0]}" y1="{api[1]}" x2="{x:.0f}" y2="{y:.0f}" stroke="{acc}" stroke-opacity=".25"/>' + out
        out += f'<path d="{hexpath(x, y, 24)}" fill="{PANEL2}" stroke="{acc}" stroke-opacity=".9" class="{cls}" style="animation-delay:{i * .4}s"/>'
    out += (
        f'<circle cx="50" cy="52" r="16" fill="none" stroke="{ROSE}" stroke-width="1.6"/><text x="50" y="30" text-anchor="middle" class="mono" font-size="19" fill="{ROSE}">minio</text>'
        f'<circle cx="396" cy="236" r="16" fill="none" stroke="{SILVER}" stroke-width="1.6"/><text x="396" y="276" text-anchor="middle" class="mono" font-size="19" fill="{SILVER}">redis</text>'
        f'<path d="M66,58 L150,100" stroke="{ROSE}" stroke-dasharray="3 8" class="flowa"/><path d="M382,228 L300,180" stroke="{SILVER}" stroke-dasharray="3 8" class="flowa"/>'
    )
    return out


def v_docker(acc):
    left = "".join(
        f'<rect x="50" y="{206 - i * 34}" width="120" height="26" rx="6" fill="{SILVER}" fill-opacity="{.38 - i * .03:.2f}"/>' for i in range(5)
    )
    right = "".join(
        f'<rect x="282" y="{206 - i * 34}" width="120" height="26" rx="6" fill="{acc}" fill-opacity="{.85 - i * .12:.2f}" class="shed" style="animation-delay:{i * .15}s"/>' for i in range(3)
    )
    return f"""{left}{right}
<text x="110" y="262" text-anchor="middle" class="mono" font-size="28" fill="{SILVER}">264 MB</text>
<text x="342" y="262" text-anchor="middle" class="mono" font-size="28" fill="{acc}">173 MB</text>
<path d="M190,150 L262,150" stroke="{ROSE}" stroke-width="2.5" stroke-linecap="round"/><path d="M252,140 L264,150 L252,160" fill="none" stroke="{ROSE}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="226" y="126" text-anchor="middle" class="mono" font-size="30" fill="{ROSE}">−34%</text>
<text x="226" y="34" text-anchor="middle" class="mono" font-size="24" fill="{OFF}" opacity=".85">rebuild 11.8s → 2.8s</text>"""


def v_farm(acc):
    trays = ""
    for k, y in enumerate((120, 178, 236)):
        trays += f'<rect x="120" y="{y}" width="290" height="12" rx="6" fill="{acc}" fill-opacity=".28"/>'
        for j in range(5):
            x = 150 + j * 56
            trays += (
                f'<g class="sway fb" style="animation-delay:{(k * 5 + j) * .3}s"><line x1="{x}" y1="{y}" x2="{x}" y2="{y - 24}" stroke="{acc}" stroke-width="3" stroke-linecap="round"/>'
                f'<ellipse cx="{x - 8}" cy="{y - 24}" rx="9" ry="5" fill="{acc}" fill-opacity=".85" transform="rotate(-30 {x - 8} {y - 24})"/>'
                f'<ellipse cx="{x + 8}" cy="{y - 28}" rx="9" ry="5" fill="{acc}" fill-opacity=".6" transform="rotate(30 {x + 8} {y - 28})"/></g>'
            )
    return f"""{trays}
<rect x="14" y="132" width="62" height="44" rx="8" fill="{PANEL2}" stroke="{ROSE}" stroke-width="1.6"/>
<text x="45" y="160" text-anchor="middle" class="mono" font-size="18" fill="{ROSE}">ESP32</text>
<circle cx="76" cy="154" r="10" fill="none" stroke="{ROSE}" class="ping fb"/><circle cx="76" cy="154" r="10" fill="none" stroke="{ROSE}" class="ping fb" style="animation-delay:1s"/>
<path d="M200,40 L240,62 L280,30 L320,54 L360,22 L410,44" pathLength="1" fill="none" stroke="{acc}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" class="spark"/>
<text x="120" y="48" class="mono" font-size="20" fill="{SILVER}">live</text>"""


def v_stock(acc):
    hs = [150, 118, 86, 58, 22, 132, 100]
    thr = 236 - 52
    bars = ""
    for i, h in enumerate(hs):
        x = 40 + i * 58
        c = ROSE if h < 52 else acc
        bars += f'<rect x="{x}" y="{236 - h}" width="38" height="{h}" rx="8" fill="{c}" fill-opacity=".8" class="grow fb" style="animation-delay:{i * .12}s"/>'
    return f"""{bars}
<line x1="24" y1="{thr}" x2="430" y2="{thr}" stroke="{ROSE}" stroke-dasharray="6 8" stroke-opacity=".8"/>
<line x1="24" y1="22" x2="64" y2="22" stroke="{ROSE}" stroke-dasharray="6 8"/><text x="76" y="29" class="mono" font-size="20" fill="{ROSE}">critical threshold</text>
<g class="alert fb" transform="translate(272 150)"><rect x="-22" y="-15" width="44" height="30" rx="6" fill="{PANEL2}" stroke="{ROSE}" stroke-width="1.6"/><path d="M-22,-12 L0,6 L22,-12" fill="none" stroke="{ROSE}" stroke-width="1.6"/></g>"""


def v_bus(acc):
    route = "M30,236 C110,60 190,270 270,150 S400,60 420,100"
    stops = [(30, 236), (150, 160), (270, 150), (420, 100)]
    out = f'<path d="{route}" fill="none" stroke="{acc}" stroke-opacity=".35" stroke-width="3" stroke-dasharray="2 10" stroke-linecap="round"/>'
    for i, (x, y) in enumerate(stops):
        out += f'<circle cx="{x}" cy="{y}" r="9" fill="{PANEL2}" stroke="{acc}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="9" fill="none" stroke="{acc}" class="ping fb" style="animation-delay:{i * .9}s"/>'
    out += (
        f'<g><rect x="-17" y="-11" width="34" height="22" rx="6" fill="{ROSE}"/><rect x="-11" y="-6" width="9" height="7" rx="2" fill="{PANEL}"/><rect x="2" y="-6" width="9" height="7" rx="2" fill="{PANEL}"/>'
        f'<animateMotion dur="9s" repeatCount="indefinite" path="{route}"/></g>'
    )
    return out


CARD_CSS = """
@keyframes tdots{0%,100%{opacity:.25}50%{opacity:1}}
@keyframes off{0%,10%{transform:translate(70px,0);opacity:0}25%{opacity:1}55%{transform:translate(-4px,70px);opacity:1}70%{transform:translate(8px,80px);opacity:.9}85%,100%{transform:translate(70px,150px);opacity:0}}
@keyframes hpa{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(.2);opacity:.1}}
@keyframes shed{0%,100%{transform:translateX(0)}50%{transform:translateX(5px)}}
@keyframes sway{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
@keyframes ping{0%{transform:scale(1);opacity:.8}100%{transform:scale(3.4);opacity:0}}
@keyframes grow{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.82)}}
@keyframes alertp{0%,100%{transform:translate(272px,150px) scale(1)}50%{transform:translate(272px,144px) scale(1.15)}}
@keyframes spark{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
.td{animation:tdots 1.6s ease-in-out infinite}
.offtopic{animation:off 7s ease-in-out infinite}
.spinslow{animation:spin 30s linear infinite}
.hpa{animation:hpa 5s ease-in-out infinite}
.shed{animation:shed 4s ease-in-out infinite}
.sway{transform-origin:bottom center;animation:sway 3.8s ease-in-out infinite}
.ping{animation:ping 3s ease-out infinite}
.grow{transform-origin:bottom center;animation:grow 4.5s ease-in-out infinite}
.alert{animation:alertp 2.2s ease-in-out infinite}
.spark{stroke-dasharray:1;animation:spark 3s cubic-bezier(.5,0,.2,1) infinite alternate}
.flowa{animation:flow 2s linear infinite}
"""


def cards():
    data = [
        ("studymate", 1, "StudyMate AI", "NLP · EDUCATION", ["A study chatbot that stays on topic", "and admits what it doesn't know."], "Python · FastAPI · React · Groq API", LAV, v_chat, False,
         "StudyMate AI: a study chatbot with guardrails"),
        ("kubernetes", 2, "ML on Kubernetes", "KUBERNETES-BREAST-CANCER", ["A tumour classifier shipped as a real", "cluster: API, UI, storage, autoscaling."], "FastAPI · Streamlit · MinIO · Redis · Minikube", ROSE, v_k8s, True,
         "Kubernetes Breast Cancer: a machine learning stack on Minikube"),
        ("docker", 3, "Lean ML containers", "DOCKERIZED-ML-INFERENCE-API", ["What makes an ML image heavy and slow", "to rebuild? Measure it, then fix it."], "scikit-learn · FastAPI · Docker · Dive", SAND, v_docker, False,
         "Dockerized ML Inference API: image from 264 MB to 173 MB"),
        ("farm", 4, "Vertical Farming", "IOT · FULL STACK", ["ESP32 sensors turned into a live", "dashboard and plant alerts."], "ESP32 · Node.js · Socket.io · React", LAV, v_farm, True,
         "Vertical Farming: ESP32 sensors to a live dashboard"),
        ("stock", 5, "StockAppAI", "INVENTORY · ALERTS", ["Inventory that warns suppliers", "before the shelf runs empty."], "Python · FastAPI · SQLAlchemy", SILVER, v_stock, False,
         "Stock AI management: stock levels and supplier alerts"),
        ("navette", 6, "Navette Pro", "UNIVERSITY MOBILITY", ["University shuttles with live GPS,", "ETAs and three roles in one app."], "Java · Spring Boot · MySQL · JavaScript", SAND, v_bus, True,
         "Navette Pro: university shuttle tracking"),
    ]
    W, H = 1200, 360
    for key, n, title, eyebrow, tag, stack, acc, vis, flip, label in data:
        tx = 600 if flip else 64
        vx = 40 if flip else 720
        defs = BG_DEF + radial("g", acc, .18)
        body = (
            panel(W, H, [(vx + 220, 180, 300, "g")])
            + f'<g transform="translate({vx} 40)">{vis(acc)}</g>'
            + f'<text x="{tx}" y="82" class="mono rise" font-size="21" letter-spacing="2" fill="{acc}">{n:02d} — {eyebrow}</text>'
            + f'<text x="{tx}" y="160" class="serif rise" style="animation-delay:.15s" font-size="56" fill="{OFF}">{title}</text>'
            + f'<text x="{tx}" y="218" class="sans rise" style="animation-delay:.3s" font-size="29" fill="{OFF}" opacity=".82">{tag[0]}</text>'
            + f'<text x="{tx}" y="256" class="sans rise" style="animation-delay:.35s" font-size="29" fill="{OFF}" opacity=".82">{tag[1]}</text>'
            + f'<text x="{tx}" y="316" class="mono rise" style="animation-delay:.5s" font-size="20" fill="{acc}" opacity=".9">{stack}</text>'
        )
        write(f"projects/{key}.svg", svg(W, H, body, CARD_CSS, defs, label))


# --------------------------------------------------------------------------- TOOLKIT
def toolkit():
    groups = [
        ("PROGRAMMING", LAV, ["Python", "Java", "JavaScript", "SQL", "C"]),
        ("AI & DATA", ROSE, ["Machine Learning", "Scikit-learn", "NumPy", "Pandas", "Generative AI", "LLMs", "RAG"]),
        ("DEVELOPMENT", SILVER, ["FastAPI", "Flask", "React", "HTML", "CSS"]),
        ("INFRASTRUCTURE", SAND, ["Docker", "Kubernetes", "Git", "GitHub"]),
    ]
    W = 1200
    x0, xmax = 320, 1160
    fs, ch, gap = 32, 58, 14
    y = 70
    parts, idx = [], 0
    for name, col, items in groups:
        row_x, row_y = x0, y
        parts.append(f'<text x="60" y="{y + 40}" class="mono" font-size="22" letter-spacing="3" fill="{col}">{name.replace("&", "&amp;")}</text>')
        for it in items:
            w = int(len(it) * fs * .6 + 62)
            if row_x + w > xmax:
                row_x, row_y = x0, row_y + ch + gap
            parts.append(
                f'<g class="chip fb" style="animation-delay:{idx * .28:.2f}s"><rect x="{row_x}" y="{row_y}" width="{w}" height="{ch}" rx="{ch // 2}" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-opacity=".75"/>'
                f'<circle cx="{row_x + 24}" cy="{row_y + ch // 2}" r="4.5" fill="{col}"/>'
                f'<text x="{row_x + 40}" y="{row_y + 39}" class="sans" font-size="{fs}" fill="{OFF}">{it}</text></g>'
            )
            row_x += w + gap
            idx += 1
        y = row_y + ch + 44
        parts.append(f'<line x1="60" y1="{y - 22}" x2="{W - 60}" y2="{y - 22}" stroke="{col}" stroke-opacity=".18"/>')
    H = y
    css = "@keyframes chip{0%,100%{opacity:.78}50%{opacity:1}}.chip{animation:chip 6s ease-in-out infinite}"
    defs = BG_DEF + radial("g", LAV, .12)
    body = panel(W, H, [(1000, 120, 380, "g")]) + "\n".join(parts)
    write("toolkit.svg", svg(W, H, body, css, defs, "Toolkit: Python, Java, JavaScript, SQL, C; machine learning, scikit-learn, NumPy, Pandas, generative AI, LLMs, RAG; FastAPI, Flask, React, HTML, CSS; Docker, Kubernetes, Git, GitHub"))


# --------------------------------------------------------------------------- NXP CUP
def nxp():
    W, H = 1200, 400
    track = "M700,236 C690,120 820,84 930,114 C1040,144 1110,92 1130,172 C1150,262 1040,306 940,276 C860,250 830,336 760,316 C712,302 706,266 700,236 Z"
    defs = BG_DEF + radial("g", ROSE, .18) + f'<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ROSE}" stop-opacity=".5"/><stop offset="1" stop-color="{ROSE}" stop-opacity="0"/></linearGradient>'
    body = f"""{panel(W, H, [(930, 200, 320, "g")])}
<path d="{track}" fill="none" stroke="#2a2535" stroke-width="30" stroke-linejoin="round"/>
<path d="{track}" fill="none" stroke="{SILVER}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="10 12" class="flowa"/>
<g><polygon points="12,-4 74,-30 74,30 12,4" fill="url(#beam)"/><rect x="-14" y="-8" width="28" height="16" rx="5" fill="{ROSE}"/><rect x="2" y="-5" width="8" height="10" rx="2" fill="{PANEL}"/>
<animateMotion dur="10s" repeatCount="indefinite" rotate="auto" path="{track}"/></g>
<text x="64" y="88" class="mono rise" font-size="22" letter-spacing="3" fill="{ROSE}">NXP CUP 2025</text>
<text x="56" y="232" class="serif rise" style="animation-delay:.2s" font-size="168" font-style="italic" fill="{OFF}">2nd</text>
<text x="370" y="232" class="serif rise" style="animation-delay:.35s" font-size="60" fill="{LAV}">place</text>
<text x="64" y="296" class="sans rise" style="animation-delay:.5s" font-size="29" fill="{OFF}" opacity=".82">Autonomous car racing: a line-scan camera</text>
<text x="64" y="334" class="sans rise" style="animation-delay:.55s" font-size="29" fill="{OFF}" opacity=".82">and a PID loop keep it on the track.</text>"""
    write("nxp.svg", svg(W, H, body, "@keyframes flow{to{stroke-dashoffset:-44}}.flowa{animation:flow 2s linear infinite}", defs, "NXP Cup 2025, second place, autonomous car"))


# --------------------------------------------------------------------------- FOOTER
def footer():
    W, H = 1200, 420
    rnd = random.Random(5)
    ps = ""
    for i in range(46):
        x = rnd.uniform(660, 1170)
        y = rnd.uniform(250, 392)
        r = rnd.choice([1.6, 2, 2.6, 3.2])
        c = rnd.choice([LAV, LAV, ROSE, SILVER, OFF])
        dur = rnd.uniform(8, 15)
        ps += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{c}" class="up" style="animation-duration:{dur:.1f}s;animation-delay:-{rnd.uniform(0, dur):.1f}s"/>'
    css = """
@keyframes up{0%{transform:translateY(40px);opacity:0}15%{opacity:.9}100%{transform:translateY(-250px);opacity:0}}
@keyframes horizon{0%,100%{opacity:.45}50%{opacity:1}}
.up{animation-name:up;animation-iteration-count:infinite;animation-timing-function:linear}
.hz{animation:horizon 6s ease-in-out infinite}
"""
    defs = BG_DEF + radial("g", ROSE, .2) + f'<linearGradient id="hl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{LAV}" stop-opacity="0"/><stop offset=".5" stop-color="{ROSE}"/><stop offset="1" stop-color="{LAV}" stop-opacity="0"/></linearGradient>'
    body = f"""{panel(W, H, [(900, 420, 420, "g")])}
{ps}
<rect x="60" y="388" width="1080" height="2" fill="url(#hl)" class="hz"/>
<text x="76" y="112" class="mono rise" font-size="22" letter-spacing="4" fill="{ROSE}">NEXT QUERY →</text>
<text x="70" y="246" class="serif rise" style="animation-delay:.25s" font-size="124" font-style="italic" fill="{OFF}">Let’s talk.</text>
<text x="76" y="306" class="mono rise" style="animation-delay:.5s" font-size="25" fill="{OFF}" opacity=".88">six-month PFE · February 2027 · Data Science &amp; AI</text>
<text x="76" y="348" class="mono rise" style="animation-delay:.6s" font-size="20" fill="{SILVER}">Casablanca, Morocco</text>"""
    write("footer.svg", svg(W, H, body, css, defs, "Let's talk. Six-month PFE starting February 2027"))


if __name__ == "__main__":
    hero(); headers(); rag(); cards(); toolkit(); nxp(); footer()
    print("assets generated in", A)
