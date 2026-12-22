"""Generate the animated SVGs used by the profile README.

Run: python3 assets/build.py   (writes into assets/)
Everything is plain SVG + CSS so GitHub renders it with no outside service.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent

BG_TOP = "#0b1020"
BG_BOTTOM = "#141a33"
ACCENT = "#ff7a45"   # signal orange
ACCENT_2 = "#7dd3fc"  # sky
TEXT = "#e6edf3"
MUTED = "#8b98b5"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"


def defs(card_id: str) -> str:
    return f"""<defs>
    <linearGradient id="bg-{card_id}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG_TOP}"/><stop offset="1" stop-color="{BG_BOTTOM}"/>
    </linearGradient>
    <linearGradient id="accent-{card_id}" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT_2}"/>
    </linearGradient>
    <pattern id="grid-{card_id}" width="28" height="28" patternUnits="userSpaceOnUse">
      <path d="M28 0H0V28" fill="none" stroke="#ffffff" stroke-opacity="0.04"/>
    </pattern>
  </defs>"""


def header() -> str:
    w, h = 1000, 250
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Moaiz Attiq, CS at UT Dallas">
  {defs("h")}
  <style>
    .rise {{ animation: rise .9s ease-out both; }}
    .d1 {{ animation-delay: .1s; }} .d2 {{ animation-delay: .5s; }} .d3 {{ animation-delay: .9s; }} .d4 {{ animation-delay: 1.3s; }}
    @keyframes rise {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: translateY(0); }} }}
    .scan {{ animation: scan 6s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateX(-300px); }} to {{ transform: translateX(1100px); }} }}
    .pulse {{ animation: pulse 1.6s ease-in-out infinite; transform-origin: 72px 210px; }}
    @keyframes pulse {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .25; }} }}
    .cursor {{ animation: blink 1s step-end infinite; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
  </style>
  <rect width="{w}" height="{h}" rx="18" fill="url(#bg-h)"/>
  <rect width="{w}" height="{h}" rx="18" fill="url(#grid-h)"/>
  <rect class="scan" x="0" y="0" width="220" height="{h}" fill="url(#accent-h)" opacity="0.06"/>
  <rect x="0" y="{h - 4}" width="{w}" height="4" fill="url(#accent-h)"/>

  <text class="rise d1" x="56" y="62" font-family="{MONO}" font-size="16" fill="{MUTED}">~/github/moaizattiq <tspan fill="{ACCENT}">$</tspan> whoami<tspan class="cursor" fill="{ACCENT}">▍</tspan></text>
  <text class="rise d2" x="54" y="124" font-family="{SANS}" font-size="64" font-weight="800" fill="{TEXT}" letter-spacing="-1.5">Moaiz Attiq</text>
  <text class="rise d3" x="56" y="164" font-family="{SANS}" font-size="22" fill="{MUTED}">CS @ <tspan fill="{TEXT}" font-weight="600">UT Dallas</tspan>  ·  builds things from scratch, then measures them</text>

  <g class="rise d3" font-family="{MONO}" font-size="13" fill="{MUTED}" text-anchor="end">
    <text x="944" y="62"><tspan fill="{ACCENT_2}">739</tspan> tests in OneFlow</text>
    <text x="944" y="86"><tspan fill="{ACCENT_2}">388,588</tspan> calls in the forecast data</text>
  </g>
</svg>
"""


TERMINAL_LINES = [
    ("cmd", "whoami"),
    ("out", "moaiz attiq · cs @ ut dallas · class of 2029"),
    ("cmd", "cat recent.txt"),
    ("out", "→ led a 6-person forecasting team for Vets4Warriors"),
    ("out", "→ wrote a search engine from scratch"),
]


def terminal() -> str:
    w = 1000
    line_h = 26
    top = 70
    h = top + line_h * len(TERMINAL_LINES) + 30
    rows = []
    for i, (kind, text) in enumerate(TERMINAL_LINES):
        y = top + i * line_h
        delay = 0.35 + i * 0.45
        body = escape(text)
        if kind == "cmd":
            content = f'<tspan fill="{ACCENT}">❯</tspan> <tspan fill="{TEXT}">{body}</tspan>'
        elif kind == "win":
            content = f'<tspan fill="#3fb950">{body}</tspan>'
        elif kind == "motto":
            content = f'<tspan fill="{ACCENT_2}" font-style="italic">{body}</tspan>'
        else:
            content = f'<tspan fill="{MUTED}">{body}</tspan>'
        rows.append(
            f'  <text class="ln" style="animation-delay:{delay:.2f}s" x="36" y="{y}" '
            f'font-family="{MONO}" font-size="15">{content}</text>'
        )
    last_y = top + (len(TERMINAL_LINES)) * line_h
    cursor_delay = 0.35 + len(TERMINAL_LINES) * 0.45
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Terminal: who I am, what I am doing now, wins">
  {defs("t")}
  <style>
    .ln {{ animation: show .25s ease-out both; }}
    @keyframes show {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    .cursor {{ animation: blink 1s step-end infinite {cursor_delay:.2f}s; }}
    @keyframes blink {{ 50% {{ opacity: 0; }} }}
  </style>
  <rect width="{w}" height="{h}" rx="14" fill="url(#bg-t)"/>
  <rect width="{w}" height="{h}" rx="14" fill="url(#grid-t)"/>
  <rect width="{w}" height="38" rx="14" fill="#ffffff" fill-opacity="0.04"/>
  <circle cx="26" cy="19" r="6" fill="#ff5f57"/><circle cx="46" cy="19" r="6" fill="#febc2e"/><circle cx="66" cy="19" r="6" fill="#28c840"/>
  <text x="{w // 2}" y="24" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">moaiz@utd: ~</text>
{chr(10).join(rows)}
  <text class="cursor" x="36" y="{last_y}" font-family="{MONO}" font-size="15" fill="{ACCENT}">❯ ▍</text>
</svg>
"""


def main() -> None:
    (OUT / "header.svg").write_text(header(), encoding="utf-8")
    (OUT / "terminal.svg").write_text(terminal(), encoding="utf-8")
    print("wrote header.svg and terminal.svg")


if __name__ == "__main__":
    main()
