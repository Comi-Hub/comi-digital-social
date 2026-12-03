"""Build one post folder: posts/<week>/<post>/spec.json (+ caption.txt) -> NN.jpg slides + preview PDF.

Usage: python3 tools/build_post.py posts/2026-12-s1/01-impiantisti [--pdf out.pdf]
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image

TOOLS = Path(__file__).resolve().parent


def main(post_dir, pdf=None):
    post = Path(post_dir)
    spec = json.loads((post / "spec.json").read_text())
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(TOOLS / "render.py"), str(post / "spec.json"), tmp], check=True)
        for old in post.glob("[0-9][0-9].jpg"):
            old.unlink()
        pngs = sorted(Path(tmp).glob(f"{spec['slug']}-[0-9][0-9].png"))
        for f in pngs:
            Image.open(f).convert("RGB").save(post / f"{f.stem[-2:]}.jpg", quality=92, optimize=True)
        if pdf:
            caps = Path(tmp) / "captions.json"
            caps.write_text(json.dumps({spec["slug"]: (post / "caption.txt").read_text().strip()}, ensure_ascii=False))
            subprocess.run([sys.executable, str(TOOLS / "preview.py"), spec["slug"], tmp, str(caps), pdf], check=True)
    print(f"{post}: {len(pngs)} slide")


if __name__ == "__main__":
    args = sys.argv[1:]
    pdf = args[args.index("--pdf") + 1] if "--pdf" in args else None
    main(args[0], pdf)
