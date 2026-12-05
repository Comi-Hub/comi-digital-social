"""Trasforma le slide di un carosello (NN.jpg, 1080x1350) in un reel 1080x1920 con transizioni.

Uso: python3 tools/reel.py posts/2026-12-s2/03-ai-su-misura
Crea nella cartella del post: reel.mp4 (H.264 + traccia audio AAC muta, la musica la aggiunge
Metricool dal catalogo di Instagram) e reel-cover.jpg (copertina 1080x1920 dalla prima slide).
"""
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image, ImageDraw

W, H = 1080, 1920
BG = (5, 7, 20)
TRANS = 0.45  # secondi di transizione


def background():
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 60):
        d.line([(x, 0), (x, H)], fill=(11, 14, 28))
    for y in range(0, H, 60):
        d.line([(0, y), (W, y)], fill=(11, 14, 28))
    return im


def frame(slide_path, out):
    im = background()
    s = Image.open(slide_path).convert("RGB")
    top = (H - s.height) // 2
    im.paste(s, (0, top))
    im.save(out, quality=95)


def durations(n):
    return [3.0] + [2.6] * (n - 2) + [3.4] if n > 1 else [4.0]


def main(post_dir):
    post = Path(post_dir)
    slides = sorted(post.glob("[0-9][0-9].jpg"))
    if not slides:
        sys.exit("nessuna slide NN.jpg nella cartella")
    durs = durations(len(slides))
    with tempfile.TemporaryDirectory() as tmp:
        frames = []
        for i, s in enumerate(slides):
            f = Path(tmp) / f"f{i:02d}.jpg"
            frame(s, f)
            frames.append(f)
        Image.open(frames[0]).save(post / "reel-cover.jpg", quality=92)
        args = ["ffmpeg", "-y", "-loglevel", "error"]
        for f, d in zip(frames, durs):
            args += ["-loop", "1", "-t", f"{d + TRANS:.2f}", "-framerate", "30", "-i", str(f)]
        total = sum(durs) + TRANS
        args += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"]
        chains, prev, offset = [], "[0:v]", 0.0
        for i in range(1, len(frames)):
            offset += durs[i - 1]
            label = f"[v{i}]"
            chains.append(f"{prev}[{i}:v]xfade=transition=slideleft:duration={TRANS}:offset={offset:.2f}{label}")
            prev = label
        vf = ";".join(chains) + (";" if chains else "") + f"{prev}format=yuv420p,fps=30[vout]"
        args += ["-filter_complex", vf, "-map", "[vout]", "-map", f"{len(frames)}:a",
                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-profile:v", "high",
                 "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(post / "reel.mp4")]
        subprocess.run(args, check=True)
    print(post / "reel.mp4", f"{sum(durs):.1f}s")


if __name__ == "__main__":
    main(sys.argv[1])
