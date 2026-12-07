"""Reel 1080x1920 animato da una pagina HTML con una piccola storia (non dalle slide di un carosello).

Uso: python3 tools/reel_storia.py posts/2026-12-s2/03-sito-chiuso-subito [--frames <cartella> 2.6,6.8]

La cartella deve contenere storia.html, che definisce in JavaScript:
  window.SCENES = [[0, 3], [3, 7.6], ...]   tagli in secondi (uno spezzone video per scena)
  window.setT(t)                          disegna lo stato al secondo t
  window.setCover()                       (facoltativo) disegna la copertina
Nel file si possono usare {{FONTS}} e {{LOGO}} (font del brand e logo in base64).

Crea reel.mp4 (H.264 30 fps + traccia audio AAC muta: la musica la aggiunge Metricool
dal catalogo di Instagram) e reel-cover.jpg. Con --frames salva solo i fotogrammi indicati
come frame-<t>.jpg nella cartella temporanea indicata, per controllarli prima del render.
"""
import base64
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

W, H, FPS = 1080, 1920, 30
ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "brand"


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


def page_html(post):
    src = (post / "storia.html").read_text()
    return src.replace("{{FONTS}}", FONTS).replace("{{LOGO}}", f"data:image/png;base64,{b64('logo.png')}")


def open_page(p, post):
    browser = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    page = browser.new_page(viewport={"width": W, "height": H})
    page.set_content(page_html(post))
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(300)
    return browser, page


def shot(page, t):
    page.evaluate(f"window.setT({t})")
    return page.screenshot(type="jpeg", quality=92)


def encode_scene(page, a, b, out):
    tmp = out.with_name(out.stem + ".part.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-profile:v", "high",
                           "-pix_fmt", "yuv420p", "-r", str(FPS), str(tmp)], stdin=subprocess.PIPE)
    for f in range(round(a * FPS), round(b * FPS)):
        ff.stdin.write(shot(page, f / FPS))
    ff.stdin.close()
    if ff.wait() != 0:
        sys.exit(f"ffmpeg non riuscito sulla scena {a}-{b}")
    os.replace(tmp, out)


def main(post_dir, frames=None):
    post = Path(post_dir)
    with sync_playwright() as p:
        browser, page = open_page(p, post)
        if frames:
            out = Path(frames[0])
            for t in frames[1:]:
                (out / f"frame-{t}.jpg").write_bytes(shot(page, float(t)))
            if page.evaluate("typeof window.setCover === 'function'"):
                page.evaluate("window.setCover()")
                (out / "frame-cover.jpg").write_bytes(page.screenshot(type="jpeg", quality=92))
            browser.close()
            return
        scenes = page.evaluate("window.SCENES")
        with tempfile.TemporaryDirectory() as tmp:
            parts = []
            for i, (a, b) in enumerate(scenes):
                part = Path(tmp) / f"scena{i:02d}.mp4"
                encode_scene(page, a, b, part)
                parts.append(part)
            if page.evaluate("typeof window.setCover === 'function'"):
                page.evaluate("window.setCover()")
            else:
                page.evaluate("window.setT(0)")
            page.screenshot(path=str(post / "reel-cover.jpg"), type="jpeg", quality=92)
            browser.close()
            lst = Path(tmp) / "lista.txt"
            lst.write_text("".join(f"file '{x}'\n" for x in parts))
            video = Path(tmp) / "video.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video)], check=True)
            total = scenes[-1][1]
            final = post / "reel.part.mp4"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video), "-f", "lavfi", "-t", f"{total:.2f}",
                            "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-map", "0:v", "-map", "1:a",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(final)], check=True)
            os.replace(final, post / "reel.mp4")
    print(post / "reel.mp4", f"{total:.1f}s")


if __name__ == "__main__":
    args = sys.argv[1:]
    fr = None
    if "--frames" in args:
        i = args.index("--frames")
        fr = [args[i + 1]] + args[i + 2].split(",")
    main(args[0], fr)
