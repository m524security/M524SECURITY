"""Shared palette and SVG helpers for the profile artwork."""
import json, textwrap
from pathlib import Path
from xml.sax.saxutils import escape as e

ROOT = Path(__file__).resolve().parent.parent
USER = "m524security"
PORTFOLIO = "https://me-pink-mu.vercel.app"
C = dict(bg="#0a0f1e", panel="#111830", panel2="#171f3e", edge="#26325c", ink="#e8ecff", mut="#9aa6d0",
         dim="#5a6892", cy="#22d3ee", vi="#a78bfa", gr="#34d399", og="#fb923c", pk="#f472b6",
         am="#fbbf24", bl="#60a5fa")
SANS = "font-family=\"'Segoe UI',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif\""
MONO = "font-family=\"ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace\""
BASE_DEFS = ('<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
             '<path d="M24 0H0V24" fill="none" stroke="#fff" stroke-opacity=".04"/></pattern>'
             '<linearGradient id="bgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0a0f1e"/>'
             '<stop offset="1" stop-color="#161c3c"/></linearGradient>')
ICONS = json.loads((ROOT / "tools" / "icons.json").read_text())

# 24x24 stroke glyphs
GLYPH = {
 "commit": '<circle cx="12" cy="12" r="4"/><path d="M1 12h7M16 12h7"/>',
 "pr": '<circle cx="18" cy="18" r="3"/><circle cx="6" cy="6" r="3"/><path d="M13 6h3a2 2 0 0 1 2 2v7M6 9v12"/>',
 "repo": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5V22h16"/>',
 "star": '<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 "bolt": '<path d="M13 2L3 14h9l-1 8 10-12h-9z"/>',
 "award": '<circle cx="12" cy="8" r="6"/><path d="M15.5 13.9L17 23l-5-3-5 3 1.5-9.1"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "globe": '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/>',
 "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "restore": '<path d="M5 12a7 7 0 1 1 2 5M5 12V7m0 5h5M12 9v3.5l2.5 1.5"/>',
 "pulse": '<path d="M2 13h4l2.5-6 4 11L16 5l2 8h4"/>',
 "hive": '<path d="M12 3l7.8 4.5v9L12 21l-7.8-4.5v-9z"/><circle cx="12" cy="12" r="2.5"/><path d="M12 3v6.5M19.8 16.5l-5.6-3.2M4.2 16.5l5.6-3.2"/>',
 "target": '<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="1.5"/><path d="M12 2v5M12 17v5M2 12h5M17 12h5"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7.5a4 4 0 0 1 8 0V11M12 15v2"/>',
 "terminal": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M13 15h4"/>',
 "tree": '<path d="M12 21V6M12 14L6 10V8M12 12l6-4V7"/><circle cx="12" cy="4" r="2"/><circle cx="6" cy="6" r="2"/><circle cx="18" cy="5" r="2"/>',
 "book": '<path d="M12 6C9 4 6 4 3 5v14c3-1 6-1 9 1 3-2 6-2 9-1V5c-3-1-6-1-9 1zm0 0v14"/>',
 "key": '<circle cx="8" cy="12" r="4.5"/><path d="M12.5 12H21M18 12v4M21 12v3"/>',
 "registry": '<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
}


def svg(w, h, body, label, css="", defs=""):
    style = f"<style>{css}</style>" if css else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{e(label)}"><defs>{BASE_DEFS}{defs}</defs>{style}{body}</svg>\n')


def panel(w, h, r=16, stroke=None, fill=None):
    return (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" fill="{fill or "url(#bgg)"}" '
            f'stroke="{stroke or C["edge"]}"/><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{r}" fill="url(#grid)"/>')


def text(x, y, s, size, fill=None, weight=400, mono=False, anchor="start", extra=""):
    fam = MONO if mono else SANS
    return (f'<text x="{x}" y="{y}" {fam} font-size="{size}" font-weight="{weight}" fill="{fill or C["ink"]}" '
            f'text-anchor="{anchor}" {extra}>{e(s)}</text>')


def glyph(name, x, y, size, colour, width=1.8):
    return (f'<g transform="translate({x} {y}) scale({size/24:.3f})" fill="none" stroke="{colour}" '
            f'stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">{GLYPH[name]}</g>')


def _lum(hexc):
    r, g, b = (int(hexc[i:i+2], 16) / 255 for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def logo(slug, x, y, size):
    """Brand logo from simple-icons. Very dark brand colours are lightened so they show on the dark panel."""
    i = ICONS[slug]
    col = i["h"] if _lum(i["h"]) > 0.2 else C["ink"]
    return (f'<g transform="translate({x} {y}) scale({size/24:.3f})"><path d="{i["p"]}" fill="{col}"/></g>')


def pill(x, y, s, colour, size=12, pad=10, h=24, filled=True):
    w = int(len(s) * size * 0.6 + pad * 2)
    fill = f'fill="{colour}" fill-opacity=".14"' if filled else 'fill="none"'
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h//2}" {fill} stroke="{colour}" stroke-opacity=".55"/>'
            + text(x + w / 2, y + h / 2 + size * 0.36, s, size, colour, 600, True, "middle")), w


def heading(title, comment, colour):
    """A dark bar, so the title is readable on both light and dark GitHub themes."""
    w, h = 900, 48
    body = (panel(w, h, 12) + f'<rect x="14" y="12" width="5" height="24" rx="2.5" fill="{colour}"/>'
            + text(32, 32, title, 21, C["ink"], 700) + text(w - 20, 30, comment, 12.5, C["dim"], 400, True, "end")
            + f'<rect x="1" y="{h-3}" width="140" height="2" rx="1" fill="{colour}"><animate attributeName="x" values="1;759;1" dur="9s" repeatCount="indefinite"/></rect>')
    return svg(w, h, body, title)


def wrap(s, width, maxlines):
    lines = textwrap.wrap(s, width)
    if len(lines) > maxlines:
        lines = lines[:maxlines]
        lines[-1] = lines[-1].rstrip(".,; ") + "…"
    return lines
