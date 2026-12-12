#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tools/build_assets.py — regenerate assets/signal.svg from live GitHub data.

Fetches the public contribution calendar of the profile owner, computes
stats and renders the SIGNAL panel (heat grid + stat cards).

Usage (from repo root):   python3 tools/build_assets.py
Override output dir:      OUT_DIR=somewhere python3 tools/build_assets.py
"""
import datetime
import os
import re
import sys
import urllib.request

USER = os.environ.get("GH_USER", "Daronely")
URL = f"https://github.com/users/{USER}/contributions"
OUT_DIR = os.environ.get("OUT_DIR", "assets")

# ------------------------------------------------------------------ palette
BG = "#0D1117"; PANEL = "#161B22"; BORDER = "#30363D"
TEXT = "#E6EDF3"; MUTED = "#8B949E"; FAINT = "#6E7681"
TEAL = "#14B8A6"; TEAL_P = "#5EEAD4"; GREEN = "#3FB950"
RAMP = ["#161B22", "#0F3D3A", "#115E59", "#0D9488", "#2DD4BF"]
SANS = "Segoe UI, Arial, Helvetica, sans-serif"
MONO = "ui-monospace, 'Cascadia Code', 'SF Mono', Consolas, Menlo, monospace"

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def text(x, y, s, size=16, fill=TEXT, family=SANS, weight="400", anchor="start", ls=None, opacity=None):
    a = [f'x="{x}"', f'y="{y}"', f'font-family="{family}"', f'font-size="{size}"', f'fill="{fill}"']
    if weight != "400": a.append(f'font-weight="{weight}"')
    if anchor != "start": a.append(f'text-anchor="{anchor}"')
    if ls: a.append(f'letter-spacing="{ls}"')
    if opacity is not None: a.append(f'opacity="{opacity}"')
    return f'<text {" ".join(a)}>{esc(s)}</text>'

def rrect(x, y, w, h, rx, fill, stroke=None, sw=1, opacity=None):
    a = [f'x="{x}"', f'y="{y}"', f'width="{w}"', f'height="{h}"', f'rx="{rx}"', f'fill="{fill}"']
    if stroke: a += [f'stroke="{stroke}"', f'stroke-width="{sw}"']
    if opacity is not None: a.append(f'opacity="{opacity}"')
    return f'<rect {" ".join(a)}/>'

def circle(cx, cy, r, fill, opacity=None):
    a = [f'cx="{cx}"', f'cy="{cy}"', f'r="{r}"', f'fill="{fill}"']
    if opacity is not None: a.append(f'opacity="{opacity}"')
    return f'<circle {" ".join(a)}/>'

# ------------------------------------------------------------------ fetch
def fetch_days():
    req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (profile-assets)"})
    html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    tds = re.findall(
        r'data-date="([0-9-]+)" id="contribution-day-component-(\d+)-(\d+)" data-level="(\d+)"', html)
    tips = re.findall(
        r'for="contribution-day-component-(\d+)-(\d+)"[^>]*>([^<]+)</tool-tip>', html)
    counts = {}
    for w, d, txt in tips:
        m = re.match(r"(\d+) contributions?", txt)
        counts[(int(w), int(d))] = int(m.group(1)) if m else 0
    days = []
    for date, w, d, level in tds:
        days.append({"date": date,
                     "count": counts.get((int(w), int(d)), 0),
                     "level": int(level),
                     "dow": int(w), "week": int(d)})  # DOM order: day-of-week, week
    if not days:
        raise SystemExit("no contribution data found — page layout changed?")
    return days

# ------------------------------------------------------------------ stats
def compute_stats(days):
    by_date = {d["date"]: d["count"] for d in days}
    total = sum(by_date.values())
    dates = sorted(datetime.date.fromisoformat(x) for x in by_date)
    # current streak: walk back from the latest date in the data
    cur, d = 0, dates[-1]
    while by_date.get(d.isoformat(), 0) > 0:
        cur += 1
        d -= datetime.timedelta(days=1)
    longest = run = 0
    for dd in dates:
        run = run + 1 if by_date[dd.isoformat()] > 0 else 0
        longest = max(longest, run)
    best = max(days, key=lambda x: x["count"])
    return {"total": total, "cur": cur, "longest": longest, "best": best}

# ------------------------------------------------------------------ signal.svg
def build_signal(days, stats):
    first = datetime.date.fromisoformat(days[0]["date"])
    # column/row from real dates (Sunday-first weeks like GitHub)
    info = []
    for d in days:
        dt = datetime.date.fromisoformat(d["date"])
        row = (dt.weekday() + 1) % 7  # Mon=0 ... Sun=6 -> Sunday=0
        info.append((dt, (dt - first).days // 7, row, d))
    ncols = max(c for _, c, _, _ in info) + 1

    W, H = 1000, 420
    x0, y0, cell, pitch = 58, 82, 13, 16
    p = []
    p.append(rrect(1, 1, W - 2, H - 2, 18, BG, BORDER, 1.5))
    # header
    p.append(text(30, 41, "$", 13, TEAL, family=MONO, weight="600"))
    p.append(text(42, 41, f"git log --since=1.year --author={USER}", 13, MUTED, family=MONO))
    p.append(circle(858, 36, 4, fill=GREEN))
    p.append(f'<circle cx="858" cy="36" r="4" fill="{GREEN}" opacity="0.5">'
             '<animate attributeName="r" values="4;7.5;4" dur="2.2s" repeatCount="indefinite"/>'
             '<animate attributeName="opacity" values="0.5;0;0.5" dur="2.2s" repeatCount="indefinite"/></circle>')
    p.append(text(870, 41, "live signal", 12, GREEN, family=MONO))
    # month labels: walk columns chronologically, label when month changes
    col_first = {}
    for dt, c, r, d in info:
        if c not in col_first or dt < col_first[c]:
            col_first[c] = dt
    prev_month = None
    for c in sorted(col_first):
        dt = col_first[c]
        if dt.month != prev_month:
            p.append(text(x0 + c * pitch, 72, dt.strftime("%b"), 10, FAINT, family=MONO))
            prev_month = dt.month
    # weekday labels (Mon/Wed/Fri = rows 1/3/5)
    for r, lab in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        p.append(text(50, y0 + r * pitch + 10, lab, 10, FAINT, family=MONO, anchor="end"))
    # heat cells
    best = stats["best"]
    for dt, c, r, d in info:
        p.append(rrect(x0 + c * pitch, y0 + r * pitch, cell, cell, 3, RAMP[d["level"]]))
    # pulsing ring on busiest day
    for dt, c, r, d in info:
        if d["date"] == best["date"]:
            bx, by = x0 + c * pitch, y0 + r * pitch
            p.append(f'<rect x="{bx - 3}" y="{by - 3}" width="{cell + 6}" height="{cell + 6}" rx="5" '
                     f'fill="none" stroke="{TEAL_P}" stroke-width="1.6">'
                     '<animate attributeName="opacity" values="1;0.15;1" dur="2.2s" repeatCount="indefinite"/></rect>')
    # scan sweep (hidden if SMIL unsupported)
    p.append(f'<g opacity="0">'
             f'<rect x="{x0}" y="{y0 - 4}" width="14" height="{7 * pitch - 1}" rx="4" fill="{TEAL_P}">'
             f'<animate attributeName="opacity" values="0;0.10;0" dur="1.6s" begin="0.4s" repeatCount="2"/>'
             f'<animateTransform attributeName="transform" type="translate" '
             f'from="0 0" to="{(ncols - 1) * pitch} 0" dur="1.6s" begin="0.4s" repeatCount="2"/></rect></g>')
    # legend
    p.append(text(820, 216, "less", 10, FAINT, family=MONO, anchor="end"))
    for i in range(5):
        p.append(rrect(828 + i * 15, 206, 11, 11, 2.5, RAMP[i], BORDER if i == 0 else None, 0.8))
    p.append(text(910, 216, "more", 10, FAINT, family=MONO))
    # stat cards
    def stat(x, label, value, sub, icon):
        b = [rrect(x, 248, 222, 128, 12, PANEL, BORDER, 1.5)]
        b.append(icon(x + 24, 272))
        b.append(text(x + 56, 286, label, 11, TEAL, family=MONO, ls="2"))
        b.append(text(x + 24, 336, value, 34, TEXT, weight="800"))
        b.append(text(x + 24, 360, sub, 12, MUTED, family=MONO))
        return "".join(b)

    def ico_pulse(x, y):
        return (f'<g fill="none" stroke="{TEAL}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
                f'<path d="M{x} {y + 11} h4 l3 -8 3 14 3 -8 h4"/></g>')

    def ico_bolt(x, y):
        return (f'<path d="M{x + 12} {y} L{x + 3} {y + 12} h6 L{x + 8} {y + 21} '
                f'L{x + 18} {y + 9} h-6 L{x + 15} {y} Z" fill="{TEAL}"/>')

    def ico_trophy(x, y):
        return (f'<g fill="none" stroke="{TEAL}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
                f'<path d="M{x + 5} {y + 3} h10 v5 a5 5 0 0 1 -10 0 z"/>'
                f'<path d="M{x + 5} {y + 5} h-4 a4 4 0 0 0 4 5 M{x + 15} {y + 5} h4 a4 4 0 0 1 -4 5"/>'
                f'<path d="M{x + 10} {y + 13} v3 M{x + 7} {y + 19} h6 M{x + 8} {y + 16} h4"/></g>')

    def ico_bars(x, y):
        return (f'<g stroke-linecap="round">'
                f'<path d="M{x + 3} {y + 19} v-6" stroke="{MUTED}" stroke-width="3"/>'
                f'<path d="M{x + 10} {y + 19} v-11" stroke="{TEAL}" stroke-width="3"/>'
                f'<path d="M{x + 17} {y + 19} v-17" stroke="{TEAL_P}" stroke-width="3"/></g>')

    best_dt = datetime.date.fromisoformat(best["date"]).strftime("%b %d, %Y").replace(" 0", " ")
    cards = [
        (35, "CONTRIBUTIONS", str(stats["total"]), "last 365 days", ico_pulse),
        (271, "CURRENT STREAK", str(stats["cur"]), "days and counting", ico_bolt),
        (507, "LONGEST STREAK", str(stats["longest"]), "days in a row", ico_trophy),
        (743, "BUSIEST DAY", str(best["count"]), f"on {best_dt}", ico_bars),
    ]
    for x, label, value, sub, icon in cards:
        p.append(stat(x, label, value, sub, icon))
    p.append(rrect(14, H - 12, W - 28, 5, 2.5, "url(#teal-h)"))

    defs = ('<defs><linearGradient id="teal-h" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>'
            '</linearGradient></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'font-family="{SANS}">{defs}{"".join(p)}</svg>')

# ------------------------------------------------------------------ activity.svg
def build_activity(days):
    """Weekly contribution bars — a self-hosted replacement for the public
    activity-graph services, which are rate-limited and go down."""
    first = datetime.date.fromisoformat(days[0]["date"])
    weeks: dict[int, int] = {}
    for d in days:
        col = (datetime.date.fromisoformat(d["date"]) - first).days // 7
        weeks[col] = weeks.get(col, 0) + d["count"]
    cols = sorted(weeks)
    peak = max(weeks.values()) or 1

    W, H = 1000, 300
    x0, y0, bw, pitch = 58, 78, 11, 16
    base = 232
    p = [rrect(1, 1, W - 2, H - 2, 18, BG, BORDER, 1.5)]
    p.append(text(30, 41, "$", 13, TEAL, family=MONO, weight="600"))
    p.append(text(42, 41, f"git log --graph --since=1.year --author={USER}", 13, MUTED, family=MONO))
    p.append(text(970, 41, f"peak {peak}/week", 12, FAINT, family=MONO, anchor="end"))

    prev_month = None
    for c in cols:
        dt = first + datetime.timedelta(days=c * 7)
        if dt.month != prev_month:
            p.append(text(x0 + c * pitch, 70, dt.strftime("%b"), 10, FAINT, family=MONO))
            prev_month = dt.month

    for c in cols:
        n = weeks[c]
        h = max(2, round((base - y0) * n / peak))
        level = 0 if n == 0 else min(4, 1 + int(4 * n / peak))
        p.append(rrect(x0 + c * pitch, base - h, bw, h, 3, RAMP[level]))

    p.append(rrect(14, H - 12, W - 28, 5, 2.5, "url(#teal-h)"))
    defs = ('<defs><linearGradient id="teal-h" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0" stop-color="{TEAL}"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>'
            '</linearGradient></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
            f'font-family="{SANS}">{defs}{"".join(p)}</svg>')

# ------------------------------------------------------------------ main
def main():
    print(f"fetching {URL} ...")
    days = fetch_days()
    stats = compute_stats(days)
    print(f"days: {len(days)}  total: {stats['total']}  cur: {stats['cur']}  "
          f"longest: {stats['longest']}  best: {stats['best']}")
    os.makedirs(OUT_DIR, exist_ok=True)
    for name, svg in (("signal.svg", build_signal(days, stats)),
                      ("activity.svg", build_activity(days))):
        out = os.path.join(OUT_DIR, name)
        with open(out, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"wrote {out} ({len(svg)} bytes)")

if __name__ == "__main__":
    main()
