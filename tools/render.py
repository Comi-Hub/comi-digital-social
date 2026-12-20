"""Render Comi Digital Instagram carousels (1080x1350) in the comidigital.com brand style.

Brand (from comidigital.com): bg #050714, text #E8F0FF, cyan #00E5FF, blue #0055FF,
green #00C39A, fonts Instrument Sans (headings 500, tight tracking) + Martian Mono (labels).
"""
import base64
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from visuals import VCSS, VISUALS

W, H = 1080, 1350
BRAND = Path(__file__).resolve().parent.parent / "brand"


def b64(p):
    return base64.b64encode((BRAND / p).read_bytes()).decode()


FONTS = f"""
@font-face {{ font-family: 'Instrument Sans'; font-weight: 400 700; font-stretch: 75% 100%;
  src: url(data:font/woff2;base64,{b64('instrument-sans-latin-wdth-normal.woff2')}) format('woff2-variations');
  unicode-range: U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD; }}
@font-face {{ font-family: 'Instrument Sans'; font-weight: 400 700; font-stretch: 75% 100%;
  src: url(data:font/woff2;base64,{b64('instrument-sans-latin-ext-wdth-normal.woff2')}) format('woff2-variations');
  unicode-range: U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF; }}
@font-face {{ font-family: 'Martian Mono'; font-weight: 100 800;
  src: url(data:font/woff2;base64,{b64('martian-mono-latin-wdth-normal.woff2')}) format('woff2-variations'); }}
"""

LOGO = f'<img class="logo" src="data:image/png;base64,{b64("logo.png")}">'

CROSS = """<svg class="cross" viewBox="0 0 28 28"><circle cx="14" cy="14" r="5" fill="none" stroke="#00E5FF" stroke-width="2"/>
<path d="M14 0v8M14 20v8M0 14h8M20 14h8" stroke="#00E5FF" stroke-width="2"/></svg>"""

CSS = """
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1350px; }
body { font-family: 'Instrument Sans', sans-serif; color: #E8F0FF; background: #050714; position: relative; overflow: hidden; }
.bg { position: absolute; inset: 0;
  background:
    radial-gradient(circle at 100% 0%, rgba(0,229,255,0.07), transparent 40%),
    radial-gradient(circle at 0% 100%, rgba(0,85,255,0.08), transparent 45%),
    linear-gradient(rgba(232,240,255,0.025) 1px, transparent 1px) 0 0 / 60px 60px,
    linear-gradient(90deg, rgba(232,240,255,0.025) 1px, transparent 1px) 0 0 / 60px 60px,
    #050714; }
.slash { position: absolute; right: 70px; top: 300px; width: 2px; height: 760px; background: linear-gradient(rgba(0,229,255,0), rgba(0,229,255,0.35), rgba(0,229,255,0)); transform: rotate(24.6deg); transform-origin: center; }
.frame { position: absolute; inset: 0; padding: 72px 80px 68px; display: flex; flex-direction: column; }
header { display: flex; align-items: center; justify-content: space-between; padding-bottom: 36px; border-bottom: 1px solid rgba(232,240,255,0.12); }
.brand { display: flex; align-items: center; gap: 20px; font-weight: 500; font-size: 34px; letter-spacing: -0.01em; }
.logo { height: 46px; }
.mono { font-family: 'Martian Mono', monospace; text-transform: uppercase; }
.count { font-size: 28px; font-weight: 500; color: rgba(232,240,255,0.5); }
main { flex: 1; display: flex; flex-direction: column; justify-content: center; }
footer { display: flex; justify-content: space-between; align-items: center; padding-top: 32px; border-top: 1px solid rgba(232,240,255,0.12); font-size: 20px; letter-spacing: 0.22em; color: rgba(232,240,255,0.5); }
footer .next { color: #E8F0FF; }
footer .next b { color: #00E5FF; font-weight: 400; margin-right: 14px; }
em { font-style: normal; background: linear-gradient(90deg, #5FD98C, #1BC0C9 45%, #0A6CF0); -webkit-background-clip: text; background-clip: text; color: transparent; }
.kicker { display: flex; align-items: center; gap: 18px; font-size: 23px; letter-spacing: 0.26em; color: #00E5FF; margin-bottom: 52px; }
.cross { width: 28px; height: 28px; }
h1 { font-weight: 500; font-size: 96px; line-height: 1.03; letter-spacing: -0.035em; }
.sub { margin-top: 48px; font-size: 36px; line-height: 1.45; color: rgba(232,240,255,0.72); max-width: 860px; }
.num { font-weight: 600; font-size: 200px; line-height: 0.9; letter-spacing: -0.045em; margin-bottom: 40px; }
.bar { width: 120px; height: 8px; border-radius: 8px; background: linear-gradient(90deg, #5FD98C, #1BC0C9, #0A6CF0); margin: 48px 0 44px; }
h2 { font-weight: 500; font-size: 80px; line-height: 1.05; letter-spacing: -0.032em; max-width: 900px; }
.body { font-size: 40px; line-height: 1.48; color: rgba(232,240,255,0.72); max-width: 900px; }
.ctas { margin-top: 64px; display: flex; flex-direction: column; gap: 22px; align-items: flex-start; }
.btn { display: inline-flex; align-items: center; gap: 22px; padding: 30px 44px; font-size: 38px; font-weight: 500; letter-spacing: -0.01em; }
.btn.primary { background: #00E5FF; color: #050714; }
.btn.ghost { border: 1px solid rgba(0,229,255,0.55); color: #E8F0FF; }

.v main { justify-content: flex-start; padding-top: 52px; }
.v h1 { font-size: 74px; }
.v .sub { margin-top: 26px; font-size: 33px; }
.v .kicker { margin-bottom: 34px; }
.v .num { font-size: 120px; margin-bottom: 22px; }
.v h2 { font-size: 62px; }
.v .bar { margin: 30px 0 26px; }
.v .body { font-size: 34px; line-height: 1.42; }
.split { display: flex; gap: 40px; align-items: center; flex: 1; }
.split .txt { flex: 1; }
.v .split h2 { font-size: 66px; }
.v .ctas { margin-top: 40px; }
.v .btn { font-size: 32px; padding: 24px 34px; }
.ctas.h { flex-direction: row; gap: 18px; align-items: center; margin-top: 36px; }
.btn svg { flex: none; }
"""


BOOKMARK = ('<svg width="30" height="34" viewBox="0 0 24 28"><path d="M4 2.5h16v23l-8-6-8 6z" fill="none" stroke="currentColor" '
            'stroke-width="2.8" stroke-linejoin="round"/></svg>')


def accent_css(hexcol):
    """Tinta di accento del carosello: aloni, etichette, chip e bordi dei mockup (logo, font e numeri restano del brand)."""
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    rgb = f"{r},{g},{b}"
    return f"""
.bg {{ background:
    radial-gradient(circle at 100% 0%, rgba({rgb},0.16), transparent 42%),
    radial-gradient(circle at 0% 100%, rgba({rgb},0.10), transparent 46%),
    radial-gradient(circle at 50% 72%, rgba({rgb},0.08), transparent 55%),
    linear-gradient(rgba(232,240,255,0.025) 1px, transparent 1px) 0 0 / 60px 60px,
    linear-gradient(90deg, rgba(232,240,255,0.025) 1px, transparent 1px) 0 0 / 60px 60px,
    #050714; }}
.kicker {{ color: {hexcol}; }}
.cross circle, .cross path {{ stroke: {hexcol}; }}
.slash {{ background: linear-gradient(rgba({rgb},0), rgba({rgb},0.4), rgba({rgb},0)); }}
footer .next b {{ color: {hexcol}; }}
header {{ border-bottom-color: rgba({rgb},0.22); }}
.chip.info {{ background: linear-gradient(rgba({rgb},0.16), rgba({rgb},0.16)), #0B1226; color: {hexcol}; border-color: rgba({rgb},0.55); }}
.phone, .win, .search, .sheet, .biz, .zones, .rev, .tasks, .acc-card {{
  box-shadow: 0 40px 90px rgba(0,0,0,0.55), 0 0 0 1.5px rgba({rgb},0.35), 0 0 140px rgba({rgb},0.20); }}
.check, .tdl {{ border-color: rgba({rgb},0.35); }}
.btn.save {{ background: {hexcol}; color: #050714; }}
"""


def buttons(s):
    if s.get("save"):
        first = f'<div class="btn primary save">{BOOKMARK}Salva il post</div>'
        rest = s.get("ctas", [])
        return [first] + [f'<div class="btn ghost">{c}</div>' for c in rest]
    return [f'<div class="btn primary">{s["ctas"][0]} →</div>'] + [f'<div class="btn ghost">{c}</div>' for c in s["ctas"][1:]]


def slide_html(s, idx, total, reel=False, accent=None):
    kind = s["type"]
    vis = VISUALS[s["visual"]]() if s.get("visual") else ""
    vblock = f'<div class="visual">{vis}</div>' if vis else ""
    if vis and kind == "cta" and s.get("layout") == "split":
        btns = buttons(s)
        main = (f'<div class="split"><div class="txt"><div class="kicker mono">{CROSS}{s.get("kicker", "Parliamone")}</div>'
                f'<h2>{s["title"]}</h2><div class="bar"></div><p class="body">{s["body"]}</p><div class="ctas">{"".join(btns)}</div></div>'
                f'<div>{vis}</div></div>')
    elif vis and kind == "cta":
        btns = buttons(s)
        main = (f'<div class="kicker mono">{CROSS}{s.get("kicker", "Parliamone")}</div><h2>{s["title"]}</h2>'
                f'{vblock}<div class="ctas h">{"".join(btns)}</div>')
    elif vis and kind == "cover":
        main = (f'<div class="kicker mono">{CROSS}{s["kicker"]}</div><h1>{s["title"]}</h1>'
                + (f'<p class="sub">{s["sub"]}</p>' if s.get("sub") else "") + vblock)
    elif vis and kind == "point":
        main = (f'<div class="num"><em>{s["num"]}</em></div><h2>{s["title"]}</h2><div class="bar"></div>'
                f'<p class="body">{s["body"]}</p>{vblock}')
    elif kind == "cover":
        main = (f'<div class="kicker mono">{CROSS}{s["kicker"]}</div>'
                f'<h1>{s["title"]}</h1><p class="sub">{s["sub"]}</p>')
    elif kind == "point":
        main = (f'<div class="num"><em>{s["num"]}</em></div>'
                f'<h2>{s["title"]}</h2><div class="bar"></div><p class="body">{s["body"]}</p>')
    elif kind == "cta":
        btns = buttons(s)
        main = (f'<div class="kicker mono">{CROSS}{s.get("kicker", "Parliamone")}</div>'
                f'<h2>{s["title"]}</h2><div class="bar"></div><p class="body">{s["body"]}</p><div class="ctas">{"".join(btns)}</div>')
    else:
        raise ValueError(kind)
    # nei reel non si scorre: in basso a destra resta sempre il nome del profilo
    nxt = '<span class="next"><b>/</b>Scorri</span>' if idx < total and not reel else '<span class="next"><b>/</b>@comi_digital</span>'
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTS}{CSS}{VCSS}{accent_css(accent) if accent else ""}</style></head>
<body class="{'v' if vis else ''}"><div class="bg"></div><div class="frame">
<header><div class="brand">{LOGO}Comi Digital</div><div class="count">{idx}/{total}</div></header>
<main>{main}</main>
<footer class="mono"><span>comidigital.com</span>{nxt}</footer>
</div></body></html>"""


def main(spec_path, out_dir):
    spec = json.loads(Path(spec_path).read_text())
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    slides = spec["slides"]
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        page = browser.new_page(viewport={"width": W, "height": H})
        for i, s in enumerate(slides, 1):
            page.set_content(slide_html(s, i, len(slides), spec.get("reel", False), spec.get("accent")))
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(200)
            page.screenshot(path=str(out / f"{spec['slug']}-{i:02d}.png"))
        browser.close()
    print(f"rendered {len(slides)} slides to {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
