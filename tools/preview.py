"""Build a phone-friendly preview PDF per carousel: slides + a final page with the caption."""
import html
import json
import sys
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright

CAPTION_CSS = """
* { margin:0; padding:0; box-sizing:border-box; }
body { width:1080px; height:1350px; background:#F4F6FA; font-family:'Inter',sans-serif; color:#0F172A; padding:80px; }
.label { font-size:26px; font-weight:700; letter-spacing:.18em; text-transform:uppercase; color:#2563EB; margin-bottom:36px; }
.cap { white-space:pre-wrap; font-size:31px; line-height:1.5; }
"""


def main(slug, slides_dir, captions_path, out_pdf):
    caption = json.loads(Path(captions_path).read_text())[slug]
    cap_png = Path(slides_dir) / f"{slug}-caption.png"
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.set_content(f'<html><head><meta charset="utf-8"><style>{CAPTION_CSS}</style></head><body>'
                       f'<div class="label">Testo del post</div><div class="cap">{html.escape(caption)}</div></body></html>')
        # le caption lunghe si rimpiccioliscono finché stanno nella pagina
        pg.evaluate("""() => { const c = document.querySelector('.cap'); let f = 31;
            while (document.body.scrollHeight > 1350 && f > 18) { f -= 1; c.style.fontSize = f + 'px'; } }""")
        pg.screenshot(path=str(cap_png))
        b.close()
    slides = sorted(Path(slides_dir).glob(f"{slug}-[0-9][0-9].png"))
    imgs = [Image.open(x).convert("RGB") for x in slides + [cap_png]]
    imgs[0].save(out_pdf, save_all=True, append_images=imgs[1:], resolution=150, quality=85)
    print(out_pdf, len(imgs), "pages")


if __name__ == "__main__":
    main(*sys.argv[1:5])
