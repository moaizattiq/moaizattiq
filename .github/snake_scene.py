"""Put the contribution snake in the same mountain night as the header. Run by .github/workflows/snake.yml.
python3 snake_scene.py <snake.svg from Platane/snk> <out.svg>"""
import random, sys
src, out = sys.argv[1:]
s = open(src, encoding="utf-8").read()
X, Y, W, H = -32, -60, 912, 250
R = random.Random(5)
art = ('<defs><linearGradient id="night" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f1830"/><stop offset=".6" stop-color="#2c2b56"/><stop offset="1" stop-color="#8a4a63"/></linearGradient>'
       f'<clipPath id="frame"><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="17"/></clipPath></defs><g clip-path="url(#frame)"><rect x="{X}" y="{Y}" width="{W}" height="{H}" fill="url(#night)"/>')
for _ in range(60):
    art += f'<circle cx="{R.uniform(X, X + W):.0f}" cy="{R.uniform(Y + 5, -8):.0f}" r="{R.choice((.8, 1.1, 1.5))}" fill="#fff" fill-opacity="{R.uniform(.3, .85):.2f}"/>'
art += '<circle cx="806" cy="-32" r="13" fill="#ffe6a3"/>'
for base, amp, seed, col in ((150, 46, 9, "#4a3560"), (166, 34, 17, "#2b2548"), (184, 22, 6, "#161a33")):
    r = random.Random(seed); x, p = X, [f"{X} {base}"]
    while x < X + W:
        x += r.randint(36, 70); p.append(f"{x} {base - r.uniform(amp * .3, amp) if len(p) % 2 else base + r.uniform(0, amp * .2):.0f}")
    art += f'<path d="M{X} {Y + H}L' + "L".join(p) + f'L{X + W} {Y + H}z" fill="{col}"/>'
art += "</g>"
i = s.index("</style>") + len("</style>")
j = s.index(">", s.index("<svg")) + 1
head = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X} {Y} {W} {H}" width="{W}" height="{H}">'
open(out, "w", encoding="utf-8").write(head + s[j:i] + art + s[i:])
