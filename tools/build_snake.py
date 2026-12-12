#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/build_snake.py — snk-style contribution snake, jar/teal theme.

Generates assets/snake.svg: an animated snake sweeping the contribution
grid and eating every dot, rendered with pure CSS keyframes (no scripts),
following the technique of https://github.com/Platane/snk.

Usage (from repo root):   python3 tools/build_snake.py
Override output dir:      OUT_DIR=somewhere python3 tools/build_snake.py
"""
import datetime
import os
import re
import urllib.request

USER = os.environ.get("GH_USER", "Daronely")
URL = f"https://github.com/users/{USER}/contributions"
OUT_DIR = os.environ.get("OUT_DIR", "assets")

# ------------------------------------------------------------------ palette
BG = "#0D1117"; BORDER = "#30363D"
TEXT = "#E6EDF3"; MUTED = "#8B949E"
TEAL = "#14B8A6"; TEAL_P = "#5EEAD4"; GREEN = "#3FB950"
RAMP = ["#161B22", "#0F3D3A", "#115E59", "#0D9488", "#2DD4BF"]
SANS = "Segoe UI, Arial, Helvetica, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', 'SF Mono', Consolas, Menlo, monospace"

# ------------------------------------------------------------------ layout
SIZE_CELL = 17          # grid pitch
SIZE_DOT = 13           # dot size
DOT_R = 3               # dot corner radius
COLS, ROWS = 53, 7
X0, Y0 = 32, 52
PANEL_W = 1000
PANEL_H = Y0 + ROWS * SIZE_CELL + 21
SEG_N = 10              # snake segments (head..tail)
STEP_MS = 30            # ms per grid step

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# ------------------------------------------------------------------ fetch
def fetch_days():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (profile-assets)"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    tds = re.findall(
        r'data-date="([0-9-]+)" id="contribution-day-component-(\d+)-(\d+)" data-level="(\d+)"', html)
    if not tds:
        raise SystemExit("no contribution data found — page layout changed?")
    days = [{"date": date, "level": int(level)} for date, w, d, level in tds]
    return days

# ------------------------------------------------------------------ grid
def build_grid(days):
    first = datetime.date.fromisoformat(days[0]["date"])
    grid = [[0] * ROWS for _ in range(COLS)]
    for d in days:
        dt = datetime.date.fromisoformat(d["date"])
        x = (dt - first).days // 7
        y = (dt.weekday() + 1) % 7          # Sunday=0 .. Saturday=6
        if 0 <= x < COLS:
            grid[x][y] = d["level"]
    return grid

# ------------------------------------------------------------------ path
def serpentine(cols, rows):
    path = []
    for y in range(rows):
        xs = range(cols) if y % 2 == 0 else range(cols - 1, -1, -1)
        for x in xs:
            path.append((x, y))
    return path

def drop_collinear(points):
    """keep only keyframes CSS cannot interpolate (turns + endpoints)"""
    keep = []
    for j, p in enumerate(points):
        if j == 0 or j == len(points) - 1:
            keep.append((j, p))
            continue
        a, b = points[j - 1], points[j + 1]
        if abs((a[0] + b[0]) / 2 - p[0]) < 0.01 and abs((a[1] + b[1]) / 2 - p[1]) < 0.01:
            continue
        keep.append((j, p))
    return keep

def pct(t):
    s = f"{t * 100:.2f}".rstrip("0").rstrip(".")
    return s + "%"

# ------------------------------------------------------------------ build
def build_snake_svg():
    days = fetch_days()
    grid = build_grid(days)
    path = serpentine(COLS, ROWS)
    P = len(path)
    DUR = P * STEP_MS

    # eat times: first time the head crosses a food cell
    eat = {}
    for k, (x, y) in enumerate(path):
        if grid[x][y] > 0 and (x, y) not in eat:
            eat[(x, y)] = (k / (P - 1), grid[x][y])

    css = []
    rects = []

    # ---- root vars + base classes
    css.append(
        f":root{{--cb:{BORDER};--cs:{TEAL_P};--ce:{RAMP[0]};"
        + "".join(f"--c{i}:{RAMP[i]};" for i in range(5))
        + "}")
    css.append(
        f".c{{shape-rendering:geometricPrecision;fill:var(--ce);stroke-width:1px;"
        f"stroke:var(--cb);animation:none {DUR}ms linear infinite;"
        f"width:{SIZE_DOT}px;height:{SIZE_DOT}px}}")
    css.append(
        f".s{{shape-rendering:geometricPrecision;fill:var(--cs);"
        f"animation:none {DUR}ms linear infinite}}")

    # ---- grid dots
    m = (SIZE_CELL - SIZE_DOT) / 2
    idx = 0
    for x in range(COLS):
        for y in range(ROWS):
            level = grid[x][y]
            if level > 0:
                name = f"c{idx}"
                idx += 1
                t, _ = eat[(x, y)]
                t0, t1 = max(0.0, t - 0.0001), min(1.0, t + 0.0001)
                css.append(
                    f"@keyframes {name}{{{pct(t0)}{{fill:var(--c{level})}}"
                    f"{pct(t1)},100%{{fill:var(--ce)}}}}")
                css.append(f".c.{name}{{fill:var(--c{level});animation-name:{name}}}")
                rects.append(f'<rect class="c {name}" x="{x*SIZE_CELL+m:.1f}" y="{y*SIZE_CELL+m:.1f}" rx="{DOT_R}" ry="{DOT_R}"/>')
            else:
                rects.append(f'<rect class="c" x="{x*SIZE_CELL+m:.1f}" y="{y*SIZE_CELL+m:.1f}" rx="{DOT_R}" ry="{DOT_R}"/>')

    # ---- snake segments
    d_min, d_max = SIZE_DOT * 0.8, SIZE_CELL * 0.9
    i_max = min(4, SEG_N)
    for i in range(SEG_N):
        u = (1 - min(i, i_max) / i_max) ** 2
        s = (1 - u) * d_min + u * d_max
        r = min(4.5, 4 * s / SIZE_DOT)
        off = (SIZE_CELL - s) / 2

        # segment i trails the head by i steps, clamped at the start of the path
        positions = [path[max(0, min(P - 1, k - i))] for k in range(P)]
        keyframes = drop_collinear(positions)

        name = f"s{i}"
        kf = "".join(
            f"{pct(j / (P - 1))}{{transform:translate({p[0]*SIZE_CELL}px,{p[1]*SIZE_CELL}px)}}"
            for j, p in keyframes)
        css.append(f"@keyframes {name}{{{kf}}}")

        head_extra = "fill:#F0FDFA;" if i == 0 else ""
        css.append(
            f".s.{name}{{{head_extra}transform:translate({positions[0][0]*SIZE_CELL}px,"
            f"{positions[0][1]*SIZE_CELL}px);animation-name:{name}}}")
        rects.append(
            f'<rect class="s {name}" x="{off:.1f}" y="{off:.1f}" '
            f'width="{s:.1f}" height="{s:.1f}" rx="{r:.1f}" ry="{r:.1f}"/>')

    # ---- panel chrome
    p = []
    p.append(f'<rect x="1" y="1" width="{PANEL_W-2}" height="{PANEL_H-2}" rx="18" fill="{BG}" stroke="{BORDER}" stroke-width="1.5"/>')
    p.append(f'<text x="30" y="38" font-family="{MONO}" font-size="13" fill="{TEAL}" font-weight="600">$</text>')
    p.append(f'<text x="42" y="38" font-family="{MONO}" font-size="13" fill="{MUTED}">snake --author={USER} --eat-everything</text>')
    p.append(f'<circle cx="852" cy="33" r="4" fill="{GREEN}"/>')
    p.append(f'<circle cx="852" cy="33" r="4" fill="{GREEN}" opacity="0.5">'
             '<animate attributeName="r" values="4;7.5;4" dur="2.2s" repeatCount="indefinite"/>'
             '<animate attributeName="opacity" values="0.5;0;0.5" dur="2.2s" repeatCount="indefinite"/></circle>')
    p.append(f'<text x="864" y="38" font-family="{MONO}" font-size="12" fill="{GREEN}">nom nom nom</text>')

    defs = ('<defs><linearGradient id="teal-h" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>'
            '</linearGradient></defs>')
    p.append(f'<rect x="14" y="{PANEL_H-12}" width="{PANEL_W-28}" height="5" rx="2.5" fill="url(#teal-h)"/>')

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {PANEL_W} {PANEL_H}" '
        f'width="{PANEL_W}" height="{PANEL_H}" font-family="{SANS}">'
        f'{defs}'
        '<desc>Contribution snake — technique from https://github.com/Platane/snk, jar theme by jar lab</desc>'
        f'<style>{chr(10).join(css)}</style>'
        f'{"".join(p)}'
        f'<g transform="translate({X0},{Y0})">{"".join(rects)}</g>'
        '</svg>')
    return svg, len(days), len(eat)


def main():
    svg, n_days, n_food = build_snake_svg()
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, "snake.svg")
    with open(out, "w", encoding="utf-8") as f:
        f.write(svg)
    print(f"days: {n_days}  food cells: {n_food}")
    print(f"wrote {out} ({len(svg)} bytes)")


if __name__ == "__main__":
    main()
