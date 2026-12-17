#!/usr/bin/env python3
"""Inspect a local short film with ffprobe, ffmpeg and Pillow."""

import argparse
import json
import math
import re
import subprocess
from bisect import bisect_left
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont

THRESHOLD = 0.30
MAX_TILES = 48


def run(*args, cwd=None):
    return subprocess.run(args, cwd=cwd, check=True, stdout=subprocess.PIPE, text=True).stdout


def probe(source):
    data = json.loads(run("ffprobe", "-v", "error", "-protocol_whitelist", "file",
                          "-show_streams", "-show_format", "-of", "json", source))
    streams = data["streams"]
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if not video:
        raise ValueError("No video stream found")
    rate = video.get("avg_frame_rate", "0/0")
    if rate == "0/0":
        rate = video.get("r_frame_rate", "0/0")
    duration = video.get("duration", data["format"].get("duration"))
    return video["index"], {
        "duration_seconds": float(duration) if duration else None,
        "width": video["width"], "height": video["height"],
        "fps": float(Fraction(rate)) if rate != "0/0" else None,
        "audio": any(s["codec_type"] == "audio" for s in streams),
    }


def scan(command):
    # Use decoded timestamps and adjacent frame indices, including on variable-rate video.
    filters = "setpts=PTS-STARTPTS,select='gte(scene,0)',metadata=print:key=lavfi.scene_score:file=-"
    log = run(*command, "-vf", filters, "-f", "null", "-")
    frames = re.findall(r"pts_time:(\S+)\s+lavfi.scene_score=(\S+)", log)
    if not frames:
        raise ValueError("No frames with scene scores found")
    times = [float(t) for t, _ in frames]
    scores = [float(s) for _, s in frames]
    step = max(1, times[-1] / (MAX_TILES - 1))
    overview = {bisect_left(times, i * step) for i in range(MAX_TILES - 1)
                if i * step < times[-1]}
    overview.update([0, len(times) - 1])
    candidates = [i for i in range(1, len(times)) if scores[i] >= THRESHOLD]
    shown = sorted(sorted(candidates, key=scores.__getitem__, reverse=True)[:MAX_TILES // 2])
    cuts = [{"frame": i, "before_seconds": times[i - 1], "after_seconds": times[i],
             "score": scores[i], "on_sheet": i in shown} for i in candidates]
    return times, sorted(overview), shown, cuts


def sheet(path, tiles, heading, columns):
    try:
        font = ImageFont.truetype("DejaVuSans.ttf", 15)
    except OSError:
        font = ImageFont.load_default()
    cols = min(columns, len(tiles)) or 1
    width = max((image.width for image, _ in tiles), default=0) + 10
    height = max((image.height for image, _ in tiles), default=0) + 30
    canvas = Image.new("RGB", (max(440, cols * width), 40 + math.ceil(len(tiles) / cols) * height),
                       "#15191f")
    draw = ImageDraw.Draw(canvas)
    draw.text((8, 9), heading, fill="#98decb", font=font)
    for i, (image, label) in enumerate(tiles):
        x, y = i % cols * width + 5, i // cols * height + 40
        canvas.paste(image, (x, y))
        draw.text((x, y + image.height + 3), label, fill="white", font=font)
    with path.open("xb") as output:
        canvas.save(output, "JPEG", quality=92)


def inspect(source, out):
    if not source.is_file():
        raise ValueError("Expected a local video file")
    out.mkdir(parents=True, exist_ok=True)
    for name in ("overview.jpg", "cuts.jpg", "report.json"):
        if (out / name).exists() or (out / name).is_symlink():
            raise FileExistsError(f"Refusing to overwrite {out / name}")
    index, report = probe(source)
    command = ["ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file",
               "-i", source.resolve(), "-map", f"0:{index}"]
    times, overview, shown, cuts = scan(command)
    wanted = sorted(set(overview) | {n for i in shown for n in (i - 1, i)})
    select = "+".join(f"eq(n,{n})" for n in wanted)
    scale = "scale='round(320*min(1,dar))':'round(320*min(1,1/dar))',setsar=1"
    with TemporaryDirectory(dir=out) as tmp:
        run(*command, "-vf", f"select='{select}',{scale}", "-vsync", "0",
            "-start_number", "0", "%03d.png", cwd=tmp)
        images = {}
        for j, n in enumerate(wanted):
            with Image.open(Path(tmp) / f"{j:03d}.png") as image:
                images[n] = image.convert("RGB")
    portrait = images[0].height > images[0].width
    sheet(out / "overview.jpg", [(images[i], f"{times[i]:.3f}s") for i in overview],
          "Overview  /  elapsed video time", 8 if portrait else 5)
    pairs = [(images[n], f"{k:02}  {side}  {times[n]:.3f}s")
             for k, i in enumerate(shown, 1) for n, side in ((i - 1, "PRE"), (i, "POST"))]
    sheet(out / "cuts.jpg", pairs,
          f"Cut candidates  /  {len(shown)} of {len(cuts)} shown  /  score >= {THRESHOLD:.2f}",
          8 if portrait else 4)
    report.update(overview_seconds=[times[i] for i in overview], scene_threshold=THRESHOLD,
                  candidate_cuts=cuts)
    with (out / "report.json").open("x", encoding="utf-8") as output:
        json.dump(report, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    try:
        inspect(args.input, args.output_dir)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")
