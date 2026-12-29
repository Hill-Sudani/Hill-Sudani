#!/usr/bin/env python3
"""Generate every SVG in assets/ from data/metrics.json.

The contribution grid is the one exception: it reads data/contributions.json.

Nothing in assets/ is hand-edited. Change a number in data/metrics.json, run
this, and the images follow. scripts/verify.py re-runs this into a temporary
directory and byte-diffs the result against assets/, so a stale asset is a
check failure rather than something a reader has to notice.

    python scripts/generate_assets.py

Every asset is emitted twice, once per theme, so the README can serve them
through <picture> with prefers-color-scheme.
"""

from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
METRICS = ROOT / "data" / "metrics.json"
CONTRIBUTIONS = ROOT / "data" / "contributions.json"
ASSETS = ROOT / "assets"

MONO = ("ui-monospace,SFMono-Regular,'SF Mono','JetBrains Mono',"
        "'Cascadia Mono',Menlo,Consolas,'Liberation Mono',monospace")
SANS = ("-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,Roboto,"
        "'Helvetica Neue',Arial,sans-serif")

# Dark is the design; light is a derived variant with the accents darkened
# far enough to stay legible on white.
THEMES = {
    "dark": {
        "bg": "#0A0E14",
        "panel": "#111823",
        "panel2": "#0D131C",
        "rule": "#1E2A38",
        "text": "#E6EDF3",
        "muted": "#8FA1B6",
        "dim": "#61738A",
        "amber": "#F2A93B",
        "cyan": "#3FC1C9",
        "violet": "#A78BFA",
        "rose": "#F2545B",
        "grid": "#141C27",
        "cell_mask": "0.30",
        "cell_on": "0.13",
    },
    "light": {
        "bg": "#FFFFFF",
        "panel": "#F6F8FA",
        "panel2": "#FBFCFD",
        "rule": "#D5DDE5",
        "text": "#0A0E14",
        "muted": "#44566B",
        "dim": "#66788D",
        "amber": "#9A6410",
        "cyan": "#0E7C86",
        "violet": "#5B37C7",
        "rose": "#BE2A31",
        "grid": "#EEF2F6",
        "cell_mask": "0.40",
        "cell_on": "0.24",
    },
}

# Presentation-only: station 02's headline number is a slowdown the author
# caused, so it is coloured as the negative result it is.
METRIC_TONE = {"cuda-matmul": "rose"}


def esc(s: str) -> str:
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def text(x, y, s, *, font=MONO, size=12, fill="#fff", weight=None,
         anchor="start", ls=None, opacity=None):
    attrs = [
        f'x="{x}"', f'y="{y}"',
        f'font-family="{font}"', f'font-size="{size}"', f'fill="{fill}"',
    ]
    if weight:
        attrs.append(f'font-weight="{weight}"')
    if anchor != "start":
        attrs.append(f'text-anchor="{anchor}"')
    if ls is not None:
        attrs.append(f'letter-spacing="{ls}"')
    if opacity is not None:
        attrs.append(f'opacity="{opacity}"')
    return f'<text {" ".join(attrs)}>{esc(s)}</text>'


def document(width: int, height: int, body: str, defs: str = "") -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img">\n'
        f'{defs}{body}\n</svg>\n'
    )


# ---------------------------------------------------------------- hero banner

def build_hero(theme: str, m: dict) -> str:
    c = THEMES[theme]
    p = m["profile"]
    W, H = 1000, 300
    out = []

    defs = (
        '<defs>\n'
        f'  <clipPath id="frame"><rect x="0" y="0" width="{W}" height="{H}" rx="14"/></clipPath>\n'
        '  <radialGradient id="halo" cx="50%" cy="50%" r="50%">\n'
        f'    <stop offset="0%" stop-color="{c["amber"]}" stop-opacity="{0.13 if theme == "dark" else 0.10}"/>\n'
        f'    <stop offset="100%" stop-color="{c["amber"]}" stop-opacity="0"/>\n'
        '  </radialGradient>\n'
        '  <style>\n'
        '    @keyframes shimmer { 0%, 100% { opacity: .28 } 46% { opacity: 1 } }\n'
        '    .sig { animation: shimmer 3.4s ease-in-out infinite; }\n'
        '    @media (prefers-reduced-motion: reduce) { .sig { animation: none; opacity: .82 } }\n'
        '  </style>\n'
        '</defs>\n'
    )

    out.append('<g clip-path="url(#frame)">')
    out.append(f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>')

    # Hairline grid, kept faint enough to read as texture rather than content.
    for gx in range(0, W, 40):
        out.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="{c["grid"]}" stroke-width="1"/>')
    for gy in range(0, H, 40):
        out.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="{c["grid"]}" stroke-width="1"/>')

    out.append(f'<circle cx="847" cy="158" r="190" fill="url(#halo)"/>')
    out.append(f'<rect x="0" y="0" width="5" height="{H}" fill="{c["amber"]}"/>')

    # ---- identity block
    out.append(text(52, 66,
                    f'CS JUNIOR   {chr(183)}   ARIZONA STATE UNIVERSITY   {chr(183)}   GPA 3.83',
                    size=12, fill=c["amber"], ls=3.4, weight=600))
    out.append(text(50, 130, p["name"].upper(), font=SANS, size=53,
                    fill=c["text"], weight=700, ls=1.5))
    out.append(f'<rect x="52" y="152" width="66" height="3" rx="1.5" fill="{c["amber"]}"/>')
    out.append(text(52, 192,
                    f'mechanistic interpretability {chr(183)} GPU systems {chr(183)} quantitative research',
                    size=14.5, fill=c["muted"]))

    # ---- status chips
    chips = [p["graduation"].upper(), p["work_authorization"].upper(),
             f'TARGETING {p["targeting"].upper()}']
    cx = 52
    for label in chips:
        w = len(label) * 6.9 + 26
        out.append(f'<rect x="{cx}" y="{222}" width="{w:.1f}" height="28" rx="14" '
                   f'fill="{c["panel"]}" stroke="{c["rule"]}"/>')
        out.append(text(cx + w / 2, 240, label, size=10.5, fill=c["dim"],
                        anchor="middle", ls=1.4))
        cx += w + 10

    # ---- attention-pattern motif: the two halves of an induction circuit
    n, cell, gap = 12, 17, 1.6
    x0, y0 = 736, 44
    span = n * (cell + gap) - gap
    out.append(f'<rect x="{x0 - 10}" y="{y0 - 10}" width="{span + 20}" height="{span + 20}" '
               f'rx="8" fill="{c["panel2"]}" stroke="{c["rule"]}"/>')
    prev_k = ind_k = 0
    for i in range(n):
        for j in range(n):
            px = x0 + j * (cell + gap)
            py = y0 + i * (cell + gap)
            if j > i:  # causal mask
                out.append(f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="2" '
                           f'fill="{c["rule"]}" opacity="{c["cell_mask"]}"/>')
            elif j == i - 1:  # layer-0 previous-token head
                out.append(f'<rect class="sig" x="{px}" y="{py}" width="{cell}" height="{cell}" '
                           f'rx="2" fill="{c["cyan"]}" style="animation-delay:{prev_k * 0.13:.2f}s"/>')
                prev_k += 1
            elif j == i - 5:  # layer-1 induction stripe
                out.append(f'<rect class="sig" x="{px}" y="{py}" width="{cell}" height="{cell}" '
                           f'rx="2" fill="{c["amber"]}" style="animation-delay:{ind_k * 0.13 + 0.55:.2f}s"/>')
                ind_k += 1
            else:
                out.append(f'<rect x="{px}" y="{py}" width="{cell}" height="{cell}" rx="2" '
                           f'fill="{c["muted"]}" opacity="{c["cell_on"]}"/>')

    cap_y = y0 + span + 26
    out.append(f'<rect x="{x0}" y="{cap_y - 9}" width="9" height="9" rx="2" fill="{c["cyan"]}"/>')
    out.append(text(x0 + 15, cap_y, "L0 previous-token", size=9.5, fill=c["dim"]))
    out.append(f'<rect x="{x0 + 118}" y="{cap_y - 9}" width="9" height="9" rx="2" fill="{c["amber"]}"/>')
    out.append(text(x0 + 133, cap_y, "L1 induction", size=9.5, fill=c["dim"]))

    out.append('</g>')
    out.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" '
               f'fill="none" stroke="{c["rule"]}"/>')
    return document(W, H, "\n".join(out), defs)


# ------------------------------------------------------------------- the arc

def build_arc(theme: str, m: dict) -> str:
    c = THEMES[theme]
    W, H = 1000, 726
    spine_x, spine_top, spine_bot = 68, 62, 542
    stations = [92, 232, 372, 512]
    divider_y, off_y = 580, 648
    span = spine_bot - spine_top
    out = []

    defs = [
        '<defs>\n',
        '  <linearGradient id="spine" x1="0" y1="0" x2="0" y2="1">\n',
        f'    <stop offset="0%" stop-color="{c["cyan"]}" stop-opacity="0.85"/>\n',
        f'    <stop offset="100%" stop-color="{c["amber"]}" stop-opacity="0.85"/>\n',
        '  </linearGradient>\n',
        '</defs>\n',
    ]

    out.append(f'<rect width="{W}" height="{H}" rx="14" fill="{c["bg"]}" stroke="{c["rule"]}"/>')
    out.append(f'<line x1="{spine_x}" y1="{spine_top}" x2="{spine_x}" y2="{spine_bot}" '
               f'stroke="url(#spine)" stroke-width="2"/>')

    def station(y, entry, accent, *, numbered=True):
        rows = []
        rows.append(f'<circle cx="{spine_x}" cy="{y}" r="15" fill="{c["panel"]}" '
                    f'stroke="{accent}" stroke-width="2"/>')
        if numbered:
            rows.append(text(spine_x, y + 4.5, entry["n"], size=11.5, fill=accent,
                             anchor="middle", weight=700))
        rows.append(text(104, y - 40, entry["level"], size=11,
                         fill=c["cyan"] if numbered else c["violet"], ls=2.8, weight=600))
        rows.append(text(104, y - 14, entry["repo"], size=18, fill=c["text"], weight=600))
        rows.append(text(104, y + 8, entry["question"], font=SANS, size=13.5, fill=c["muted"]))
        rows.append(text(104, y + 28, entry["result_line_1"], font=SANS, size=12, fill=c["dim"]))
        rows.append(text(104, y + 45, entry["result_line_2"], font=SANS, size=12, fill=c["dim"]))

        tone = METRIC_TONE.get(entry["repo"])
        metric_fill = c[tone] if tone else accent
        rows.append(f'<rect x="744" y="{y - 38}" width="204" height="76" rx="10" '
                    f'fill="{c["panel"]}" stroke="{c["rule"]}"/>')
        rows.append(text(846, y - 2, entry["metric"], size=27, fill=metric_fill,
                         anchor="middle", weight=700))
        rows.append(text(846, y + 22, entry["metric_label"].upper(), size=9,
                         fill=c["dim"], anchor="middle", ls=1.8))
        return rows

    for idx, (y, entry) in enumerate(zip(stations, m["arc"])):
        out += station(y, entry, c["amber"])

        # pulse-synchronised halo: flashes as the travelling dot reaches it
        f = (y - spine_top) / span
        out.append(
            f'<circle cx="{spine_x}" cy="{y}" r="15" fill="none" stroke="{c["amber"]}" '
            f'stroke-width="2" opacity="0">'
            f'<animate attributeName="opacity" values="0;0;0.85;0;0" '
            f'keyTimes="0;{f - 0.03:.3f};{f:.3f};{f + 0.05:.3f};1" dur="7s" repeatCount="indefinite"/>'
            f'<animate attributeName="r" values="15;15;24;24;15" '
            f'keyTimes="0;{f - 0.03:.3f};{f:.3f};{f + 0.05:.3f};1" dur="7s" repeatCount="indefinite"/>'
            f'</circle>')

        if entry["handoff"] and idx + 1 < len(stations):
            mid = (y + stations[idx + 1]) / 2
            out.append(f'<path d="M {spine_x} {mid - 7} l 0 12 M {spine_x - 4} {mid + 2} '
                       f'l 4 5 l 4 -5" fill="none" stroke="{c["dim"]}" stroke-width="1.4"/>')
            out.append(text(104, mid + 3, entry["handoff"], size=10.5, fill=c["dim"], opacity=0.8))

    # travelling pulse
    out.append(f'<circle cx="{spine_x}" cy="{spine_top}" r="4.5" fill="{c["amber"]}">'
               f'<animate attributeName="cy" values="{spine_top};{spine_bot}" dur="7s" '
               f'repeatCount="indefinite" calcMode="linear"/>'
               f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.05;0.9;1" '
               f'dur="7s" repeatCount="indefinite"/></circle>')

    # the fifth repository, deliberately detached
    out.append(f'<line x1="40" y1="{divider_y}" x2="960" y2="{divider_y}" stroke="{c["rule"]}" '
               f'stroke-width="1" stroke-dasharray="4 6"/>')
    out.append(f'<line x1="{spine_x}" y1="{spine_bot}" x2="{spine_x}" y2="{off_y - 15}" '
               f'stroke="{c["violet"]}" stroke-width="1.5" stroke-dasharray="3 5" opacity="0.55"/>')
    out += station(off_y, m["off_arc"], c["violet"], numbered=False)
    out.append(f'<circle cx="{spine_x}" cy="{off_y}" r="4.5" fill="{c["violet"]}"/>')

    return document(W, H, "\n".join(out), "".join(defs))


# --------------------------------------------------------- contribution grid

def build_contributions(theme: str, cal: dict) -> str:
    c = THEMES[theme]
    weeks = cal["weeks"]
    start = datetime.date.fromisoformat(cal["start"])
    W, H = 1000, 216
    cell, step, x0, y0 = 14, 17, 62, 48
    x1 = x0 + len(weeks) * step - (step - cell)
    dur = 7
    levels = [None, "0.30", "0.52", "0.76", "1"]
    out = []

    # A scan line crosses the year; each active day brightens as it passes.
    defs = (
        '<defs><style>\n'
        '  @keyframes scan-cell { 0%, 14%, 100% { fill: ' + c["amber"] + ' } 2% { fill: ' + c["cyan"] + ' } }\n'
        f'  @keyframes scan-line {{ from {{ transform: translateX(0) }} to {{ transform: translateX({x1 - x0}px) }} }}\n'
        f'  .day {{ fill: {c["amber"]}; animation: scan-cell {dur}s linear infinite backwards; }}\n'
        f'  .scan {{ animation: scan-line {dur}s linear infinite; }}\n'
        '  @media (prefers-reduced-motion: reduce) { .day { animation: none } .scan { display: none } }\n'
        '</style></defs>\n'
    )

    out.append(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="14" '
               f'fill="{c["bg"]}" stroke="{c["rule"]}"/>')
    for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        out.append(text(x0 - 10, y0 + row * step + 11, label, size=10,
                        fill=c["dim"], anchor="end"))

    for i, week in enumerate(weeks):
        x = x0 + i * step
        for j, level in enumerate(week):
            y = y0 + j * step
            day = start + datetime.timedelta(days=i * 7 + j)
            if day.day == 1 and x + 24 < W:
                out.append(text(x, y0 - 12, day.strftime("%b"), size=10, fill=c["dim"]))
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" '
                       f'fill="{c["panel"]}" stroke="{c["rule"]}" stroke-width="0.6"/>')
            if level != "0":
                delay = dur * (x - x0) / (x1 - x0)
                out.append(f'<rect class="day" x="{x}" y="{y}" width="{cell}" height="{cell}" '
                           f'rx="3" opacity="{levels[int(level)]}" '
                           f'style="animation-delay:{delay:.2f}s"/>')

    out.append(f'<rect class="scan" x="{x0 - 1}" y="{y0 - 5}" width="2" '
               f'height="{7 * step + 7}" rx="1" fill="{c["cyan"]}" opacity="0.7"/>')

    ly = y0 + 7 * step + 16
    lx = x1 - 5 * step - 34
    out.append(text(lx - 8, ly + 11, "Less", size=10, fill=c["dim"], anchor="end"))
    for k, op in enumerate(levels):
        x = lx + k * step
        out.append(f'<rect x="{x}" y="{ly}" width="{cell}" height="{cell}" rx="3" '
                   f'fill="{c["panel"]}" stroke="{c["rule"]}" stroke-width="0.6"/>')
        if op:
            out.append(f'<rect x="{x}" y="{ly}" width="{cell}" height="{cell}" rx="3" '
                       f'fill="{c["amber"]}" opacity="{op}"/>')
    out.append(text(lx + 5 * step + 5, ly + 11, "More", size=10, fill=c["dim"]))
    return document(W, H, "\n".join(out), defs)


# -------------------------------------------------------------- section rules

def build_section(theme: str, label: str, accent_key: str) -> str:
    c = THEMES[theme]
    accent = c[accent_key]
    W, H = 1000, 46
    out = [
        f'<defs><linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0%" stop-color="{c["rule"]}" stop-opacity="0"/>'
        f'<stop offset="45%" stop-color="{c["rule"]}" stop-opacity="1"/>'
        f'<stop offset="100%" stop-color="{c["rule"]}" stop-opacity="1"/>'
        f'</linearGradient></defs>',
        f'<rect x="0" y="11" width="4" height="24" rx="2" fill="{accent}"/>',
        text(20, 29, label.upper(), size=15, fill=c["text"], weight=600, ls=3.2),
        f'<line x1="250" y1="23" x2="952" y2="23" stroke="url(#fade)" stroke-width="1"/>',
        f'<rect x="964" y="19" width="7" height="7" rx="1.5" fill="{accent}"/>',
        f'<rect x="976" y="19" width="7" height="7" rx="1.5" fill="{accent}" opacity="0.55"/>',
        f'<rect x="988" y="19" width="7" height="7" rx="1.5" fill="{accent}" opacity="0.25"/>',
    ]
    return document(W, H, "\n".join(out))


SECTIONS = [
    ("arc", "The Arc", "amber"),
    ("repos", "Repositories", "cyan"),
    ("negative", "Negative Results", "rose"),
    ("toolchain", "Toolchain", "violet"),
    ("activity", "Activity", "amber"),
]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=str(ASSETS),
                    help="output directory (default: assets/)")
    args = ap.parse_args()

    out_dir = pathlib.Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    m = json.loads(METRICS.read_text(encoding="utf-8"))
    cal = json.loads(CONTRIBUTIONS.read_text(encoding="utf-8"))

    written = []
    for theme in THEMES:
        written.append((f"hero-{theme}.svg", build_hero(theme, m)))
        written.append((f"arc-{theme}.svg", build_arc(theme, m)))
        written.append((f"contributions-{theme}.svg", build_contributions(theme, cal)))
        for slug, label, accent in SECTIONS:
            written.append((f"section-{slug}-{theme}.svg",
                            build_section(theme, label, accent)))

    for name, svg in written:
        (out_dir / name).write_text(svg, encoding="utf-8", newline="\n")

    print(f"wrote {len(written)} SVGs to {out_dir}")
    for name, svg in sorted(written):
        print(f"  {name:34s} {len(svg):>7,d} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
