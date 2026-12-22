"""Dec 22, 2026 cover: The Forte Outage: Why Property Managers Need a Backup for ACH Payments (DARK).
A house card and a bank card joined by a payment line. The processor in the middle is down (orange alert,
line broken on both sides). A solid blue backup line runs underneath with a check. No words.
Writes cover-src/<slug>.html; render at 1200x675 (see CLAUDE.md), then images/blog/<slug>--cover.webp."""
import os
from cover_kit import page, DARK, NAVY, NAVY2, EDGE, BLUE, ORANGE, BAR, icon, ICON

SLUG = "forte-outage-ach-payments-property-managers"
ICON["bank"] = '<path d="M3 9.5 12 4l9 5.5"/><path d="M4 9.5h16"/><path d="M6.5 12.5v5M10.2 12.5v5M13.8 12.5v5M17.5 12.5v5"/><path d="M3.5 20.5h17"/>'
CY = 262


def card(cx, w, h, name, isize):
    x, y = cx - w / 2, CY - h / 2
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="32" fill="{NAVY}" stroke="{EDGE}" stroke-width="2"/>'
    return f'<g filter="url(#rim)">{r}</g><g filter="url(#lift)">{r}</g>' + icon(name, cx, CY, isize, "#fff", 1.7)


body = f"""
<ellipse cx="600" cy="{CY}" rx="300" ry="240" fill="url(#glowO)" opacity=".75"/>
<ellipse cx="600" cy="520" rx="420" ry="150" fill="url(#glowB)"/>
<path d="M220 {CY + 90} V470 a50 50 0 0 0 50 50 H930 a50 50 0 0 0 50 -50 V{CY + 90}" stroke="#7FB4DD" stroke-width="13" filter="url(#soft)"/>
<path d="M310 {CY} H400" stroke="{BAR}" stroke-width="12"/>
<path d="M438 {CY} H452" stroke="{BAR}" stroke-width="12" opacity=".45"/>
<path d="M800 {CY} H890" stroke="{BAR}" stroke-width="12"/>
<path d="M748 {CY} H762" stroke="{BAR}" stroke-width="12" opacity=".45"/>
{card(220, 210, 210, "house", 122)}
{card(980, 210, 210, "bank", 128)}
<circle cx="600" cy="{CY}" r="104" fill="{ORANGE}" filter="url(#halo)"/>
{icon("alert", 600, CY, 150, "#fff", 2.6)}
<circle cx="600" cy="520" r="54" fill="{BLUE}" stroke="#142838" stroke-width="9"/>
{icon("check", 600, 520, 62, "#fff", 2.8)}
"""

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{SLUG}.html")
    open(out, "w", encoding="utf-8").write(page(DARK, body))
    print("wrote", SLUG)
