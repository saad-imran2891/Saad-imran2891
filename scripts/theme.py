"""Shared visual identity. Change colours here, then run the build scripts."""
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BG, PANEL, LINE, CYAN, ICE, TEXT, DIM, VIOLET = "#070b16", "#0c1424", "#1b2a44", "#3ee6ff", "#b9f1ff", "#eaf6ff", "#8aa0bd", "#9d8cff"
MONO = "ui-monospace,SFMono-Regular,Consolas,Menlo,monospace"
SANS = "-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif"

def t(x, y, s, size=15, fill=TEXT, mono=True, extra=""):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    return f"<text x='{x}' y='{y}' font-family='{MONO if mono else SANS}' font-size='{size}' fill='{fill}' xml:space='preserve' {extra}>{s}</text>"

def save(path, h, body, css="", title="", w=600):
    out = ROOT / "assets" / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<title>{title}</title>
<style>{css}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important }} }}</style>
<defs><pattern id="g" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{LINE}" stroke-width=".6"/></pattern></defs>
<rect width="{w}" height="{h}" rx="14" fill="{BG}"/><rect width="{w}" height="{h}" rx="14" fill="url(#g)" opacity=".55"/>
{body}
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="none" stroke="{LINE}"/>
</svg>""", encoding="utf-8")
