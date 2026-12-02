#!/usr/bin/env python3
"""Regenerates assets/activity.svg from the public GitHub contribution calendar.

Stdlib only. If GitHub can't be reached, the existing SVG is left untouched.
Usage: python scripts/build_activity.py [username]
"""
import html, math, re, sys, urllib.request
from datetime import date
from pathlib import Path

USER = sys.argv[1] if len(sys.argv) > 1 else "yassmine-soufary"
OUT = Path(__file__).resolve().parent.parent / "assets" / "activity.svg"

LAV, ROSE, OFF, SILVER = "#B9A7DA", "#D9A3B2", "#F3EEE7", "#A8A7B2"


def fetch_days(user):
    req = urllib.request.Request(
        f"https://github.com/users/{user}/contributions",
        headers={"User-Agent": "Mozilla/5.0 (profile-activity-pulse)"},
    )
    page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    tips = {}
    for m in re.finditer(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>([^<]*)</tool-tip>', page):
        n = re.match(r"\s*(\d+)\s+contribution", html.unescape(m.group(2)))
        tips[m.group(1)] = int(n.group(1)) if n else 0
    days = []
    for m in re.finditer(r"<td\b[^>]*>", page):
        tag = m.group(0)
        d = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
        i = re.search(r'\bid="([^"]+)"', tag)
        if d and i:
            days.append((date.fromisoformat(d.group(1)), tips.get(i.group(1), 0)))
    days.sort()
    return days


def render(days):
    W, H = 1200, 400
    left, right, base = 70, 1130, 262
    # weekly totals (Sunday-first, like the GitHub calendar)
    weeks = []
    for d, n in days:
        if not weeks or d.weekday() == 6:
            weeks.append([d, 0])
        weeks[-1][1] += n
    total = sum(n for _, n in days)
    active_days = sum(1 for _, n in days if n)
    step = (right - left) / max(len(weeks) - 1, 1)

    dots = []
    path = f"M{left},{base}"
    for i, (d, n) in enumerate(weeks):
        x = left + i * step
        if n:
            h = min(46 * math.sqrt(n), 170)
            path += f" L{x - step * .38:.1f},{base} L{x:.1f},{base - h:.1f} L{x + step * .38:.1f},{base}"
            dots.append((x, base - h, n))
    path += f" L{right},{base}"

    months, last = [], None
    for i, (d, n) in enumerate(weeks):
        if d.month != last:
            # a first, partial week that starts at month end would collide with the next label
            if not (i == 0 and d.day > 20):
                months.append((left + i * step, d.strftime("%b").upper()))
            last = d.month
    mtxt = "".join(
        f'<text x="{x:.1f}" y="{base + 46}" class="mono" font-size="20" fill="{SILVER}" opacity=".7">{m}</text>'
        for x, m in months
    )
    dtxt = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4 + min(n, 4)}" fill="{ROSE}" class="pop" style="animation-delay:{1.4 + .05 * i:.2f}s"/>'
        for i, (x, y, n) in enumerate(dots)
    )
    span = f"{days[0][0].strftime('%b %Y')} – {days[-1][0].strftime('%b %Y')}" if days else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Contribution activity over the last 12 months">
<title>Public GitHub activity, last 12 months</title>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a1722"/><stop offset="1" stop-color="#14121a"/></linearGradient>
<linearGradient id="beam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{LAV}" stop-opacity="0"/><stop offset="1" stop-color="{LAV}" stop-opacity=".35"/></linearGradient>
</defs>
<style>
.mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace}}
.serif{{font-family:'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif}}
@keyframes draw{{from{{stroke-dashoffset:1}}to{{stroke-dashoffset:0}}}}
@keyframes scan{{0%{{transform:translateX(0)}}100%{{transform:translateX({right - left - 90}px)}}}}
@keyframes pop{{from{{opacity:0;transform:scale(.2)}}to{{opacity:1;transform:scale(1)}}}}
.line{{stroke-dasharray:1;animation:draw 3.2s cubic-bezier(.5,0,.2,1) backwards}}
.pop{{transform-box:fill-box;transform-origin:center;animation:pop .6s ease backwards}}
.scan{{animation:scan 7s linear infinite}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect width="{W}" height="{H}" rx="28" fill="url(#bg)"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="27.5" fill="none" stroke="{LAV}" stroke-opacity=".18"/>
<text x="60" y="84" class="serif" font-size="46" font-style="italic" fill="{OFF}">Signal</text>
<text x="60" y="118" class="mono" font-size="22" fill="{SILVER}">public contributions · {span}</text>
<text x="1140" y="84" class="mono" font-size="40" fill="{ROSE}" text-anchor="end">{total}</text>
<text x="1140" y="116" class="mono" font-size="20" fill="{SILVER}" text-anchor="end">on {active_days} days</text>
<line x1="{left}" y1="{base}" x2="{right}" y2="{base}" stroke="{SILVER}" stroke-opacity=".25" stroke-dasharray="2 8"/>
<path d="{path}" pathLength="1" class="line" fill="none" stroke="{LAV}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
{dtxt}
<g class="scan"><rect x="{left}" y="150" width="90" height="{base - 150}" fill="url(#beam)"/><line x1="{left + 90}" y1="150" x2="{left + 90}" y2="{base}" stroke="{LAV}" stroke-opacity=".7"/></g>
{mtxt}
</svg>
'''


if __name__ == "__main__":
    try:
        days = fetch_days(USER)
        if len(days) < 300:
            raise RuntimeError(f"unexpected calendar size: {len(days)} days")
    except Exception as exc:  # keep last good file
        print(f"activity: skipped ({exc})")
        sys.exit(0)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(render(days), encoding="utf-8")
    print(f"activity: wrote {OUT} ({sum(n for _, n in days)} contributions)")
