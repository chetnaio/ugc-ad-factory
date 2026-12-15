#!/usr/bin/env python3
"""One still -> a 1080x1920 30 fps reel with ffmpeg. Free, local.

  python3 still_to_reel.py photo.jpg --move push --seconds 6 --text "A deck in 2 minutes" -o reel.mp4
  python3 still_to_reel.py bg.png --fg fg.png --move parallax -o reel.mp4
  python3 still_to_reel.py long.png --move pan --safe-guide -o reel.mp4

Moves: push (slow zoom in), pull (zoom out), pan (top to bottom for tall images, left to right
for wide), parallax (needs --fg, a cut-out PNG with alpha). Text sits below the top 14% and
above the bottom 35% of the frame. --safe-guide also writes <out>-guide.png with those lines.
"""
import argparse, os, shutil, subprocess, sys

W, H, FPS = 1080, 1920, 30
TOP, BOTTOM = 0.14, 0.35

def esc(t): return t.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\u2019").replace("%", "\\%")

def main():
    a = argparse.ArgumentParser()
    a.add_argument("image"); a.add_argument("--fg"); a.add_argument("--move", default="push", choices=["push", "pull", "pan", "parallax"])
    a.add_argument("--seconds", type=float, default=6); a.add_argument("--text"); a.add_argument("--font", default="")
    a.add_argument("--safe-guide", action="store_true"); a.add_argument("-o", default="reel.mp4")
    x = a.parse_args()
    if not shutil.which("ffmpeg"): sys.exit("needs ffmpeg")
    n = int(x.seconds * FPS)
    big = f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2}"
    if x.move == "push":
        bg = f"[0:v]{big},zoompan=z='1+0.18*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={W}x{H}:fps={FPS}[v]"
    elif x.move == "pull":
        bg = f"[0:v]{big},zoompan=z='1.18-0.18*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={W}x{H}:fps={FPS}[v]"
    elif x.move == "pan":
        bg = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,fps={FPS},"
              f"crop={W}:{H}:'(iw-{W})*t/{x.seconds}':'(ih-{H})*t/{x.seconds}'[v]")
    else:
        if not x.fg: sys.exit("parallax needs --fg cut-out.png (alpha)")
        bg = (f"[0:v]{big},zoompan=z='1.04+0.06*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={W}x{H}:fps={FPS}[b];"
              f"[1:v]format=rgba,scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
              f"zoompan=z='1.0+0.16*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={n}:s={W}x{H}:fps={FPS},format=rgba[f];"
              f"[b][f]overlay=0:0[v]")
    chain = bg
    if x.text:
        font = f"fontfile='{x.font}':" if x.font else ""
        ty = int(H * TOP) + 60
        chain += (f";[v]drawtext={font}text='{esc(x.text)}':fontsize=76:fontcolor=white:borderw=6:bordercolor=black@0.7:"
                  f"x=(w-text_w)/2:y={ty}:alpha='min(1,t/0.4)'[v]")
    inputs = ["-loop", "1", "-t", str(x.seconds), "-i", x.image]
    if x.move == "parallax": inputs += ["-loop", "1", "-t", str(x.seconds), "-i", x.fg]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", chain, "-map", "[v]",
           "-frames:v", str(n), "-r", str(FPS), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", x.o]
    subprocess.run(cmd, check=True)
    if x.safe_guide:
        g = os.path.splitext(x.o)[0] + "-guide.png"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(x.seconds / 2), "-i", x.o, "-frames:v", "1", "-vf",
            f"drawbox=y={int(H*TOP)}:w=iw:h=4:color=red:t=fill,drawbox=y={int(H*(1-BOTTOM))}:w=iw:h=4:color=red:t=fill", g], check=True)
        print("guide:", g)
    print(f"wrote {x.o} · {W}x{H} {FPS} fps {x.seconds:g} s · move {x.move}")

if __name__ == "__main__": main()
