"""Dec 4, 2026 cover: Video Marketing for Property Managers: Where to Start and Why It's Hard (DARK).
A horizontal long-form video player (navy, light rim) and a vertical phone playing a short, each with a
person on screen (the "put a person on camera" point). Both progress bars are barely started, in orange,
with a "0:02" pill on the phone for the hook. A blue mic disc sits by the phone. Minimal words.
Writes cover-src/<slug>.html; render at 1200x675 (see CLAUDE.md), then images/blog/<slug>--cover.webp."""
import os
from cover_kit import page, DARK, NAVY, NAVY2, EDGE, BLUE, ORANGE, BAR, icon

SLUG = "property-management-video-marketing"
F = 'font-family="Inter, Helvetica Neue, Arial, sans-serif"'


def person(cx, top, s, opacity=".55"):
    """Head-and-shoulders silhouette: head centered at cx, top of head at `top`, scale s."""
    r = 34 * s
    hy = top + r
    sh_top = hy + r + 12 * s
    w = 92 * s
    return (f'<circle cx="{cx}" cy="{hy}" r="{r}" fill="{BAR}" opacity="{opacity}"/>'
            f'<path d="M{cx - w} {sh_top + 70 * s} a{w} {70 * s} 0 0 1 {2 * w} 0z" fill="{BAR}" opacity="{opacity}"/>')


def play(cx, cy, r):
    t = r * 0.42
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ORANGE}" filter="url(#soft)"/>'
            f'<path d="M{cx - t * 0.7} {cy - t} L{cx + t} {cy} L{cx - t * 0.7} {cy + t}z" fill="#fff"/>')


# Long-form player: 16:9 card
X, Y, W, H = 110, 150, 560, 340
landscape = f"""
<ellipse cx="{X + W / 2}" cy="{Y + H / 2}" rx="380" ry="260" fill="url(#glowB)"/>
<g filter="url(#rim)"><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="28" fill="{NAVY}" stroke="{EDGE}" stroke-width="2"/></g>
<g filter="url(#lift)"><rect x="{X}" y="{Y}" width="{W}" height="{H}" rx="28" fill="{NAVY}" stroke="{EDGE}" stroke-width="2"/></g>
<clipPath id="landClip"><rect x="{X + 22}" y="{Y + 22}" width="{W - 44}" height="{H - 92}" rx="16"/></clipPath>
<rect x="{X + 22}" y="{Y + 22}" width="{W - 44}" height="{H - 92}" rx="16" fill="{NAVY2}"/>
<g clip-path="url(#landClip)">{person(X + W / 2, Y + 64, 1.05)}</g>
{play(X + W / 2, Y + 22 + (H - 92) / 2, 46)}
<rect x="{X + 40}" y="{Y + H - 44}" width="{W - 80}" height="10" rx="5" fill="{BAR}" opacity=".35"/>
<rect x="{X + 40}" y="{Y + H - 44}" width="46" height="10" rx="5" fill="{ORANGE}"/>
<circle cx="{X + 86}" cy="{Y + H - 39}" r="11" fill="#fff"/>
"""

# Short-form phone: 9:16-ish
PX, PY, PW, PH = 790, 92, 270, 490
phone = f"""
<ellipse cx="{PX + PW / 2}" cy="{PY + PH / 2}" rx="240" ry="300" fill="url(#glowO)" opacity=".5"/>
<g filter="url(#rim)"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="40" fill="{NAVY}" stroke="{EDGE}" stroke-width="2"/></g>
<g filter="url(#lift)"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="40" fill="{NAVY}" stroke="{EDGE}" stroke-width="2"/></g>
<clipPath id="phoneClip"><rect x="{PX + 14}" y="{PY + 14}" width="{PW - 28}" height="{PH - 28}" rx="30"/></clipPath>
<rect x="{PX + 14}" y="{PY + 14}" width="{PW - 28}" height="{PH - 28}" rx="30" fill="{NAVY2}"/>
<g clip-path="url(#phoneClip)">{person(PX + PW / 2, PY + 120, 1.15)}</g>
<rect x="{PX + PW / 2 - 34}" y="{PY + 28}" width="68" height="10" rx="5" fill="#0f2230"/>
<rect x="{PX + 40}" y="{PY + PH - 112}" width="{PW - 80}" height="14" rx="7" fill="{BAR}" opacity=".55"/>
<rect x="{PX + 40}" y="{PY + PH - 86}" width="{PW - 130}" height="14" rx="7" fill="{BAR}" opacity=".35"/>
<rect x="{PX + 14}" y="{PY + PH - 48}" width="{PW - 28}" height="8" fill="{BAR}" opacity=".3"/>
<rect x="{PX + 14}" y="{PY + PH - 48}" width="30" height="8" fill="{ORANGE}"/>
<g filter="url(#soft)"><rect x="{PX + PW - 112}" y="{PY + 52}" width="88" height="44" rx="22" fill="{ORANGE}"/></g>
<text x="{PX + PW - 68}" y="{PY + 83}" {F} font-weight="800" font-size="25" fill="#fff" text-anchor="middle">0:02</text>
"""

mic = f"""
<circle cx="{PX - 62}" cy="{PY + PH - 6}" r="46" fill="{BLUE}" stroke="#142838" stroke-width="6"/>
{icon("mic", PX - 62, PY + PH - 6, 46, "#fff", 2.2)}
"""

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{SLUG}.html")
    css = '\n  @import url("https://fonts.googleapis.com/css2?family=Inter:wght@700;800&display=block");'
    open(out, "w", encoding="utf-8").write(page(DARK, landscape + phone + mic, css))
    print("wrote", SLUG)
