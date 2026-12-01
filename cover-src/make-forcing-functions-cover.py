"""Dec 1, 2026 cover: Willpower doesn't work: 3 ways I force myself to get better (LIGHT).
Three navy cards in a row, one per technique, joined by a dashed path that ends in an orange check:
  1. forcing function: a garage door with a backpack parked in front of it
  2. buying accountability: a dumbbell with an orange price tag hanging off it
  3. upgrading your environment: a house with an orange "one click up" chevron above it
Writes cover-src/<slug>.html."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cover_kit import *

SLUG = "forcing-functions-buying-accountability"
LINE = "#7d97ab"   # connector lines on a light ground (see CLAUDE.md)

ICON.update({
    "garage": '<path d="M2.5 9.5 12 3l9.5 6.5V21h-19z"/><path d="M6 21v-9h12v9M6 15h12M6 18h12"/>',
    "backpack": '<path d="M6 9a6 6 0 0 1 12 0v10.5a1.5 1.5 0 0 1-1.5 1.5h-9A1.5 1.5 0 0 1 6 19.5z"/><path d="M9.5 3.5V3a2.5 2.5 0 0 1 5 0v.5"/><path d="M8.5 13h7v4h-7z"/>',
    "dumbbell": '<path d="M7 7v10M4 9v6M17 7v10M20 9v6M7 12h10"/>',
    "tag": '<path d="M3 12V4a1 1 0 0 1 1-1h8l9 9-9 9z"/><circle cx="7.5" cy="7.5" r="1.4"/>',
    "up": '<path d="M5 15l7-7 7 7"/>',
})

def card(cx, cy, w=250, h=290):
    return (f'<rect x="{cx - w / 2}" y="{cy - h / 2}" width="{w}" height="{h}" rx="26" fill="{NAVY}" '
            f'stroke="{EDGE}" stroke-width="1.5" filter="url(#lift)"/>')

def cover():
    xs, cy = (270, 600, 930), 300
    b = ['<circle cx="600" cy="300" r="380" fill="url(#glowB)" opacity=".5"/>']
    # dashed path running under all three cards to the check
    b.append(f'<path d="M110 {cy + 215} H1050" stroke="{LINE}" stroke-width="2.5" stroke-dasharray="3 9"/>')
    for x in xs:
        b.append(f'<path d="M{x} {cy + 145} V{cy + 215}" stroke="{LINE}" stroke-width="2.5" stroke-dasharray="3 9"/>')
        b.append(f'<circle cx="{x}" cy="{cy + 215}" r="9" fill="{BLUE}" stroke="#fff" stroke-width="3"/>')
    for x in xs:
        b.append(card(x, cy))
    # 1. garage door with a backpack in front of it
    x = xs[0]
    b.append(icon("garage", x, cy - 20, 150, "#fff", 1.6))
    b.append(f'<circle cx="{x + 62}" cy="{cy + 72}" r="44" fill="{BLUE}" stroke="{NAVY}" stroke-width="6"/>')
    b.append(icon("backpack", x + 62, cy + 70, 50, "#fff", 2))
    # 2. dumbbell with an orange price tag
    x = xs[1]
    b.append(icon("dumbbell", x, cy - 10, 170, "#fff", 1.7))
    b.append(f'<circle cx="{x + 72}" cy="{cy + 82}" r="42" fill="{ORANGE}" filter="url(#soft)"/>')
    b.append(icon("dollar", x + 72, cy + 82, 40, "#fff", 2.4))
    # 3. house with a "click up" chevron above it
    x = xs[2]
    b.append(f'<circle cx="{x}" cy="{cy - 70}" r="36" fill="{ORANGE}" filter="url(#soft)"/>')
    b.append(icon("up", x, cy - 74, 44, "#fff", 3))
    b.append(icon("house", x, cy + 40, 140, "#fff", 1.6))
    # the finish: an orange check at the end of the path
    b.append(f'<circle cx="1090" cy="{cy + 215}" r="40" fill="url(#glowO)"/>')
    b.append(disc(1090, cy + 215, 30, ORANGE, "check", isize=32))
    return page(LIGHT, "\n".join(b))

if __name__ == "__main__":
    with open(os.path.join(OUT, f"{SLUG}.html"), "w", encoding="utf-8") as f:
        f.write(cover())
    print("wrote", SLUG)
