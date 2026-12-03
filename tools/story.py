"""Story 1080x1920 che rilancia un post: copertina del carosello + "Nuovo post, lo trovi sul profilo".

Uso: python3 tools/story.py posts/2026-12-s1/01-impiantisti/01.jpg posts/2026-12-s1/01-impiantisti/story.jpg
Le zone in alto e in basso (250 px) restano libere per l'interfaccia di Instagram.
"""
import base64
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from render import FONTS, LOGO, CROSS  # noqa: E402

CSS = """
* { margin:0; padding:0; box-sizing:border-box; }
html, body { width:1080px; height:1920px; }
body { background:#050714; color:#E8F0FF; font-family:'Instrument Sans',sans-serif; position:relative; overflow:hidden; }
.bg { position:absolute; inset:0; background:
  radial-gradient(circle at 100% 0%, rgba(0,229,255,0.10), transparent 40%),
  radial-gradient(circle at 0% 100%, rgba(0,85,255,0.12), transparent 45%),
  linear-gradient(rgba(232,240,255,0.025) 1px, transparent 1px) 0 0 / 60px 60px,
  linear-gradient(90deg, rgba(232,240,255,0.025) 1px, transparent 1px) 0 0 / 60px 60px, #050714; }
.wrap { position:absolute; left:0; right:0; top:250px; bottom:250px; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:44px; }
.brand { display:flex; align-items:center; gap:18px; font-weight:500; font-size:36px; }
.logo { height:48px; }
.kicker { display:flex; align-items:center; gap:16px; font-family:'Martian Mono',monospace; text-transform:uppercase; font-size:26px; letter-spacing:0.26em; color:#00E5FF; }
.cross { width:30px; height:30px; }
.cover { width:820px; border-radius:28px; overflow:hidden; box-shadow:0 50px 120px rgba(0,0,0,0.6), 0 0 0 2px rgba(0,229,255,0.25), 0 0 140px rgba(0,229,255,0.12); }
.cover img { width:100%; display:block; }
.cta { font-size:46px; font-weight:500; letter-spacing:-0.02em; text-align:center; }
.cta em { font-style:normal; background:linear-gradient(90deg,#5FD98C,#1BC0C9 45%,#0A6CF0); -webkit-background-clip:text; background-clip:text; color:transparent; }
.handle { font-family:'Martian Mono',monospace; font-size:28px; letter-spacing:0.12em; color:rgba(232,240,255,0.7); }
"""


def main(cover_path, out_path):
    img = base64.b64encode(Path(cover_path).read_bytes()).decode()
    html = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{FONTS}{CSS}</style></head><body><div class="bg"></div>'
            f'<div class="wrap"><div class="brand">{LOGO}Comi Digital</div><div class="kicker">{CROSS}Nuovo post</div>'
            f'<div class="cover"><img src="data:image/jpeg;base64,{img}"></div>'
            '<div class="cta">Lo trovi sul <em>profilo</em> →</div><div class="handle">@comi_digital</div></div></body></html>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.set_content(html)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(200)
        tmp = Path(out_path).with_suffix(".png")
        pg.screenshot(path=str(tmp))
        b.close()
    Image.open(tmp).convert("RGB").save(out_path, quality=92, optimize=True)
    tmp.unlink()
    print(out_path)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
