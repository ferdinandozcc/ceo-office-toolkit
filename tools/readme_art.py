"""Draws the README's images: the scorecard, the animated flow and how to adapt it.

  python tools/readme_art.py            # rewrite docs/readme/*.svg
  python tools/readme_art.py --check    # exit 1 if docs/readme/ is out of date (CI)

Every number in an image is counted here from the data inside docs/index.html, so an image can't say something
the page doesn't.
Text is drawn as outlines of Schibsted Grotesk (SIL Open Font Licence, tools/fonts), in a light and a dark version.
Needs fonttools and brotli (tools/requirements-art.txt).
"""
from __future__ import annotations

import sys
from functools import lru_cache
from html import escape
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs/readme"
FONT = ROOT / "tools" / "fonts" / "schibsted-grotesk.woff2"
W = 960

LIGHT = {"bg": "#F3F6F5", "card": "#FFFFFF", "line": "#D6DFDC", "ink": "#142326", "muted": "#55676A", "pine": "#173F44",
         "arrow": "#2C6A6F", "tint": "#E3EFED", "mark": "#E6F36B", "on_mark": "#173F44", "chip": "#FFFFFF"}
DARK = {"bg": "#10282C", "card": "#173F44", "line": "#2F5B5F", "ink": "#F3F6F5", "muted": "#A9C4C0", "pine": "#F3F6F5",
        "arrow": "#9FC0BB", "tint": "#1D4A50", "mark": "#E6F36B", "on_mark": "#173F44", "chip": "#173F44"}


@lru_cache
def _font(weight: int):
    font = instantiateVariableFont(TTFont(FONT), {"wght": weight})
    return font, font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm


def width(text: str, size: float, weight: int = 400) -> float:
    _, glyphs, cmap, upm = _font(weight)
    return sum(glyphs[cmap.get(ord(c), ".notdef")].width for c in text) * size / upm


def text(x: float, y: float, s: str, size: float, fill: str, weight: int = 400, anchor: str = "start") -> str:
    """One <path> with the outlines of s. y is the baseline."""
    _, glyphs, cmap, upm = _font(weight)
    k = size / upm
    x -= {"start": 0, "middle": width(s, size, weight) / 2, "end": width(s, size, weight)}[anchor]
    pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for c in s:
        g = glyphs[cmap.get(ord(c), ".notdef")]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g.width * k
    return f'<path fill="{fill}" d="{pen.getCommands()}"/>'


def wrap(s: str, size: float, weight: int, max_width: float) -> list[str]:
    lines, line = [], ""
    for word in s.split():
        trial = f"{line} {word}".strip()
        if line and width(trial, size, weight) > max_width:
            lines.append(line)
            line = word
        else:
            line = trial
    return lines + [line]


def svg(height: int, body: list[str], title: str, c: dict) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {height}" width="{W}" height="{height}" role="img" '
            f'aria-label="{escape(title)}"><title>{escape(title)}</title>'
            f'<rect width="{W}" height="{height}" rx="14" fill="{c["bg"]}"/>' + "".join(body) + "</svg>\n")


def scorecard(tiles: list[tuple[str, str, str]], c: dict) -> str:
    pad, gap = 24, 16
    tw = (W - 2 * pad - gap * 3) / 4
    rows = [(big, wrap(label, 15.5, 700, tw - 36), wrap(sub, 12.5, 400, tw - 36)) for big, label, sub in tiles]
    th = 92 + 20 * max(len(la) for _, la, _ in rows) + 16.5 * max(len(su) for _, _, su in rows)
    body = []
    for i, (big, labels, subs) in enumerate(rows):
        x = pad + i * (tw + gap)
        size = next(z for z in (42, 36, 31, 27, 23) if z == 23 or width(big, z, 800) <= tw - 40)
        body += [f'<rect x="{x:.1f}" y="24" width="{tw:.1f}" height="{th:.1f}" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>',
                 f'<rect x="{x + 20:.1f}" y="44" width="34" height="6" rx="3" fill="{c["mark"]}"/>',
                 text(x + 20, 98, big, size, c["pine"], 800)]
        y = 122.0
        for ln in labels:
            body.append(text(x + 20, y, ln, 15.5, c["ink"], 700))
            y += 20
        for ln in subs:
            body.append(text(x + 20, y, ln, 12.5, c["muted"], 400))
            y += 16.5
    return svg(round(th + 48), body, ". ".join(f"{a} {b}, {s}" for a, b, s in tiles) + ".", c)


def flow(label: str, boxes: list[tuple[str, str]], c: dict) -> str:
    n, pad, gap, top, bh = len(boxes), 24, 30, 66, 112
    bw = (W - 2 * pad - gap * (n - 1)) / n
    lw = width(label, 14.5, 700) + 28
    body = [f'<rect x="{pad}" y="20" width="{lw:.0f}" height="30" rx="15" fill="{c["mark"]}"/>',
            text(pad + 14, 40.5, label, 14.5, c["on_mark"], 700)]
    cycle = 1.5 * n                               # seconds for the highlight to walk the boxes and rest
    for i, (name, sub) in enumerate(boxes):
        x = pad + i * (bw + gap)
        body.append(f'<rect x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh}" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>')
        on, off = i / (n + 1), (i + 1) / (n + 1)
        times = ";".join(f"{t:.3f}" for t in (0, max(on - 0.02, 0), on, off, min(off + 0.02, 1), 1))
        values = "0;0;1;1;0;0" if i else "1;1;1;1;0;0"
        body.append(f'<rect x="{x:.1f}" y="{top}" width="{bw:.1f}" height="{bh}" rx="12" fill="none" stroke="{c["mark"]}" '
                    f'stroke-width="3" opacity="0"><animate attributeName="opacity" dur="{cycle}s" repeatCount="indefinite" '
                    f'keyTimes="{times}" values="{values}"/></rect>')
        names, subs = wrap(name, 17.5, 700, bw - 22), wrap(sub, 13.5, 400, bw - 18)
        y = top + (bh - (len(names) * 21 + 4 + len(subs) * 17)) / 2 + 16
        for ln in names:
            body.append(text(x + bw / 2, y, ln, 17.5, c["ink"], 700, "middle"))
            y += 21
        y += 2
        for ln in subs:
            body.append(text(x + bw / 2, y, ln, 13.5, c["muted"], 400, "middle"))
            y += 17
        if i < n - 1:
            ax, ay = x + bw + 5, top + bh / 2
            body.append(f'<path d="M{ax:.1f} {ay}h{gap - 14}" stroke="{c["arrow"]}" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
                        f'<path d="M{ax + gap - 16:.1f} {ay - 5.5}l7 5.5l-7 5.5" stroke="{c["arrow"]}" stroke-width="2.2" fill="none" '
                        f'stroke-linecap="round" stroke-linejoin="round"/>')
    return svg(top + bh + 26, body, label + ". " + ", ".join(f"{a} ({b})" for a, b in boxes) + ".", c)


def adapt(cards: list[tuple[str, str]], c: dict) -> str:
    pad, gap = 24, 16
    tw = (W - 2 * pad - gap) / 2
    body, y0, th = [], 24, 96
    for i, (name, line) in enumerate(cards):
        x, y = pad + (i % 2) * (tw + gap), y0 + (i // 2) * (th + gap)
        body += [f'<rect x="{x:.1f}" y="{y}" width="{tw:.1f}" height="{th}" rx="12" fill="{c["card"]}" stroke="{c["line"]}"/>',
                 f'<rect x="{x:.1f}" y="{y + 20}" width="5" height="{th - 40}" rx="2.5" fill="{c["mark"]}"/>',
                 text(x + 24, y + 34, name, 17.5, c["ink"], 700)]
        ty = y + 56
        for ln in wrap(line, 13.5, 400, tw - 48):
            body.append(text(x + 24, ty, ln, 13.5, c["muted"], 400))
            ty += 17.5
    return svg(y0 + 2 * th + gap + 24, body, " ".join(f"{a}. {b}" for a, b in cards), c)


# ---------------------------------------------------------------- this repo
import re  # noqa: E402


def facts() -> dict:
    page = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")

    def block(name: str) -> str:
        return re.search(rf"^const {name}=\[(.*?)^\];", page, re.S | re.M).group(1)

    def rows(name: str) -> int:
        return len(re.findall(r"^\s*[\[{]", block(name), re.M))

    return {"countries": rows("C"), "acquired": rows("ACQ"), "synergies": rows("SYN"), "schools": rows("SCH"),
            "calls": rows("OPP")}


def tiles(f: dict) -> list[tuple[str, str, str]]:
    return [("2", "fictional companies, one CEO office", f"a health distributor and a group of {f['schools']} schools"),
            (str(f["countries"]), "countries scored for the launch", "on public data, with weights leadership can change"),
            (str(f["acquired"]), "acquired companies on a 100-day plan", f"{f['synergies']} synergy lines against the deal case"),
            (str(f["calls"]), "tenders and grants, go or no-go", "by a rule agreed before anything is scored")]


FLOW_LABEL = "How a question becomes a decision that gets done"
FLOW = [("A question", "where to launch, what to buy, which call to answer"), ("Evidence", "every figure tagged as evidence or assumption"),
        ("A rule set first", "go or no-go is agreed before the scoring"), ("One page", "a recommendation, what would change it, what to decide"),
        ("Owners and dates", "every decision is tracked until it closes")]
ADAPT = [("Your rhythm", "Weekly priorities, a monthly review and quarterly objectives, with every commitment given an owner and a date."),
         ("Your weights", "Markets and regions scored on weights leadership can move. The memo says which weight would change the answer."),
         ("Your numbers", "The data sits inside the page and every tab reads the same one, so two views never disagree."),
         ("Your updates", "An investor update is checked before it is sent. A number that isn't in the metrics blocks it.")]


def build() -> dict[str, str]:
    f = facts()
    files = {}
    for theme, c in (("light", LIGHT), ("dark", DARK)):
        files[f"scorecard-{theme}.svg"] = scorecard(tiles(f), c)
        files[f"flow-{theme}.svg"] = flow(FLOW_LABEL, [(a.format(**f), b.format(**f)) for a, b in FLOW], c)
        files[f"adapt-{theme}.svg"] = adapt(ADAPT, c)
    return files


def alts() -> dict[str, str]:
    """The words of each image, for the README's alt text."""
    f = facts()
    return {"scorecard": ". ".join(f"{a} {b}, {s}" for a, b, s in tiles(f)) + ".",
            "flow": FLOW_LABEL + ". " + ", ".join(f"{a.format(**f)} ({b.format(**f)})" for a, b in FLOW) + ".",
            "adapt": " ".join(f"{a}. {b}" for a, b in ADAPT)}


def main() -> int:
    files = build()
    if "--check" in sys.argv:
        stale = [n for n, s in files.items() if not (OUT / n).exists() or (OUT / n).read_text(encoding="utf-8") != s]
        print(f"{OUT.relative_to(ROOT)}/ is out of date ({', '.join(stale)}): run python tools/readme_art.py" if stale
              else f"{OUT.relative_to(ROOT)}/ is up to date")
        return 1 if stale else 0
    OUT.mkdir(parents=True, exist_ok=True)
    for name, s in files.items():
        (OUT / name).write_text(s, encoding="utf-8")
    print(f"wrote {len(files)} images to {OUT.relative_to(ROOT)}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
