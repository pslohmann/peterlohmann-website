"""Dec 9, 2026 cover: Property Management in 2026: The 10 Articles Operators Read Most (LIGHT).
A navy "ranked list" card with 10 rows (rank dot + bar, longest at the top, #1 in orange), fanned over
two newsletter pages, with a blue envelope disc (the newsletter) and an orange star disc (most read).
Writes cover-src/<slug>.html."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cover_kit import *

SLUG = "property-management-2026-most-read-articles"

ICON.update({
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
})

def cover():
    cx, cy, w, h = 600, 338, 400, 500
    x0, y0 = cx - w / 2, cy - h / 2
    b = ['<circle cx="600" cy="338" r="390" fill="url(#glowB)" opacity=".5"/>']
    # two newsletter pages fanned out behind the list
    for ang, dx in ((-9, -70), (8, 70)):
        b.append(f'<g transform="rotate({ang} {cx + dx} {cy + 10})">'
                 f'<rect x="{x0 + dx}" y="{y0 + 10}" width="{w}" height="{h}" rx="26" fill="#ffffff" '
                 f'stroke="#c9d6e0" stroke-width="1.5" filter="url(#lift)"/>'
                 + "".join(f'<rect x="{x0 + dx + 40}" y="{y0 + 70 + i * 34}" width="{w - 80 - (i % 3) * 40}" '
                           f'height="10" rx="5" fill="#dde6ee"/>' for i in range(12))
                 + '</g>')
    # the ranked list card
    b.append(f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="28" fill="{NAVY}" stroke="{EDGE}" '
             f'stroke-width="1.5" filter="url(#lift)"/>')
    lens = (250, 222, 200, 182, 166, 150, 136, 122, 110, 98)
    top = y0 + 52
    for i, ln in enumerate(lens):
        y = top + i * 44
        first = i == 0
        b.append(f'<circle cx="{x0 + 58}" cy="{y}" r="{15 if first else 11}" '
                 f'fill="{ORANGE if first else BLUE}"{" filter=\"url(#soft)\"" if first else ""}/>')
        b.append(f'<rect x="{x0 + 92}" y="{y - (9 if first else 7)}" width="{ln}" height="{18 if first else 14}" '
                 f'rx="{9 if first else 7}" fill="{"#ffffff" if first else BAR}" opacity="{1 if first else .85}"/>')
    # the newsletter: blue envelope disc, upper left
    b.append(disc(330, 190, 54, BLUE, "mail", glow="soft", isize=56))
    # most read: orange star disc, lower right
    b.append(f'<circle cx="872" cy="486" r="80" fill="url(#glowO)"/>')
    b.append(disc(872, 486, 54, ORANGE, "star", glow="soft", isize=54))
    return page(LIGHT, "\n".join(b))

if __name__ == "__main__":
    with open(os.path.join(OUT, f"{SLUG}.html"), "w", encoding="utf-8") as f:
        f.write(cover())
    print("wrote", SLUG)
