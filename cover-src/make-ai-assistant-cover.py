"""Dec 29, 2026 cover: How a Small Landlord Built an AI Property Management Assistant in Claude (LIGHT).
Claude (white logo from logos/claude.svg on a coral disc) connected to five house cards, Jeremy's five units.
A blue coin on one card is the money it found. No words.
Writes cover-src/<slug>.html; render at 1200x675 (see CLAUDE.md), then images/blog/<slug>--cover.webp."""
import os
import re
from cover_kit import page, LIGHT, NAVY, EDGE, BLUE, icon

SLUG = "ai-property-management-assistant-claude"
LINE = "#7d97ab"
CORAL = "#D97757"           # Claude's own color
HERE = os.path.dirname(os.path.abspath(__file__))
CLAUDE = re.search(r'<path d="([^"]+)"', open(os.path.join(HERE, "logos", "claude.svg")).read()).group(1)
LOGO = 136                  # logo size in px
XS = [176, 388, 600, 812, 1024]
HY, W = 486, 164          # house cards: center y, size
SX, SY, SR = 600, 200, 112  # assistant disc


def house(cx):
    x, y = cx - W / 2, HY - W / 2
    return (f'<rect x="{x}" y="{y}" width="{W}" height="{W}" rx="28" fill="{NAVY}" stroke="{EDGE}" '
            f'stroke-width="2" filter="url(#lift)"/>' + icon("house", cx, HY, 92, "#fff", 1.7))


def wire(cx):
    top = HY - W / 2
    if cx == SX:
        return f'<path d="M{SX} {SY} V{top}" stroke="{LINE}" stroke-width="7"/>'
    s = 1 if cx > SX else -1
    return (f'<path d="M{SX} {SY} H{cx - s * 40} a40 40 0 0 {1 if s > 0 else 0} {s * 40} 40 V{top}" '
            f'stroke="{LINE}" stroke-width="7"/>')


body = f"""
<ellipse cx="{SX}" cy="{SY}" rx="380" ry="230" fill="url(#glowO)" opacity=".8"/>
<ellipse cx="{XS[3]}" cy="{HY - 40}" rx="230" ry="190" fill="url(#glowB)"/>
{"".join(wire(x) for x in XS)}
<circle cx="{SX}" cy="{SY}" r="{SR}" fill="{CORAL}" filter="url(#lift)"/>
<path transform="translate({SX - LOGO / 2} {SY - LOGO / 2}) scale({LOGO / 24})" d="{CLAUDE}" fill="#fff"/>
{"".join(house(x) for x in XS)}
<circle cx="{XS[3] + 76}" cy="{HY - 76}" r="46" fill="{BLUE}" stroke="#ffffff" stroke-width="7"/>
{icon("dollar", XS[3] + 76, HY - 76, 52, "#fff", 2.6)}
"""

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{SLUG}.html")
    open(out, "w", encoding="utf-8").write(page(LIGHT, body))
    print("wrote", SLUG)
