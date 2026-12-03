"""Assemble a frame-based offline cut or check the technical properties of a master."""

import argparse
from fractions import Fraction
import json
import math
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def run(program, *args):
    binary = os.environ.get(program.upper()) or program
    return subprocess.run([binary, *map(str, args)], check=True, stdout=subprocess.PIPE)


def encode(*args):
    return run("ffmpeg", "-nostdin", "-v", "error", "-xerror", *args)


def probe(path, count=False):
    flags = ["-count_frames"] if count else []
    result = run("ffprobe", "-v", "error", *flags, "-show_streams", "-of", "json", path)
    return json.loads(result.stdout)["streams"]


def positive_int(value, label):
    if type(value) is not int or value < 1:
        raise ValueError(f"{label} must be a positive integer")
    return value


def load_plan(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    for field in ("width", "height", "total_frames"):
        positive_int(data[field], field)
    if data["width"] % 2 or data["height"] % 2:
        raise ValueError("Use even pixel dimensions for 4:2:0 output")
    fps = Fraction(str(data["fps"]))
    if fps <= 0:
        raise ValueError("Frame rate must be positive")
    data["fps"] = str(fps)
    return data


def inspect_master(path, plan, audio_mode):
    streams = probe(path, count=True)
    video = next((s for s in streams if s["codec_type"] == "video"
                  and not s.get("disposition", {}).get("attached_pic")), None)
    if video is None:
        raise ValueError("No picture stream found")
    audio = [s for s in streams if s["codec_type"] == "audio"]
    actual = {"width": video["width"], "height": video["height"],
              "fps": str(Fraction(video["avg_frame_rate"])),
              "total_frames": int(video["nb_read_frames"]),
              "audio_streams": len(audio), "video_codec": video["codec_name"]}
    issues = [f"{key}: expected {plan[key]}, found {actual[key]}"
              for key in ("width", "height", "fps", "total_frames")
              if actual[key] != plan[key]]
    if audio_mode == "required" and not audio:
        issues.append("Expected a mixed audio track")
    if audio_mode == "silent" and audio:
        issues.append("Expected a picture-only export")
    encode("-i", path, "-map", f"0:{video['index']}", "-map", "0:a?", "-f", "null", "-")
    return {"file": str(path), "observed": actual, "issues": issues,
            "technical_pass": not issues, "creative_review": "requires picture and sound review"}


def shot_inputs(plan, root):
    seen = set()
    result = []
    for shot in plan["shots"]:
        name = shot["id"]
        if not isinstance(name, str) or not name.strip() or name in seen:
            raise ValueError(f"Shot ID missing or repeated: {name!r}")
        seen.add(name)
        start = shot["in_frame"]
        if type(start) is not int or start < 0:
            raise ValueError(f"{name}: in_frame must be a nonnegative integer")
        length = positive_int(shot["frames"], f"{name} frames")
        source = root / shot["source"]
        if not source.is_file():
            raise ValueError(f"{name}: source not found: {source}")
        result.append((name, source, start, length))
    if sum(row[3] for row in result) != plan["total_frames"]:
        raise ValueError("Shot lengths must add up to total_frames")
    return result


def verify_mix(mix, duration):
    # Count decoded PCM samples, including for compressed inputs without duration tags.
    stream = next((s for s in probe(mix) if s["codec_type"] == "audio"), None)
    if not stream:
        raise ValueError(f"No audio stream in {mix}")
    args = [os.environ.get("FFMPEG") or "ffmpeg", "-nostdin", "-v", "error", "-xerror",
            "-i", str(mix), "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "48000",
            "-t", str(float(duration + Fraction(1, 48000))), "-f", "s16le", "-"]
    with subprocess.Popen(args, stdout=subprocess.PIPE) as proc:
        byte_count = sum(len(block) for block in iter(lambda: proc.stdout.read(65536), b""))
        if proc.wait():
            raise ValueError(f"Could not decode {mix}")
    if byte_count // 2 < math.floor(duration * 48000):
        raise ValueError("The audio mix ends before the picture")


def assemble(plan_path, plan, output):
    if output.suffix.lower() != ".mp4" or output.exists():
        raise ValueError("Choose a new .mp4 output path")
    shots = shot_inputs(plan, plan_path.parent)
    fps, width, height = plan["fps"], plan["width"], plan["height"]
    duration = Fraction(plan["total_frames"]) / Fraction(fps)
    mix = plan_path.parent / plan["mix"] if plan.get("mix") else None
    if mix:
        verify_mix(mix, duration)
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as tmp:
        stage = Path(tmp)
        concat_lines = []
        for index, (name, source, start, length) in enumerate(shots):
            clip = stage / f"clip{index:05d}.mp4"
            filters = (f"fps={fps},trim=start_frame={start}:end_frame={start+length},"
                       f"setpts=PTS-STARTPTS,scale=w=trunc(iw*sar/2)*2:h=ih,setsar=1,"
                       f"scale={width}:{height}:force_original_aspect_ratio=decrease:"
                       f"force_divisible_by=2,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,"
                       "setsar=1,format=yuv420p")
            encode("-i", source, "-map", "0:V:0", "-vf", filters, "-an", "-c:v",
                   "libx264", "-preset", "veryfast", "-crf", "0",
                   "-video_track_timescale", Fraction(fps).numerator, clip)
            pictures = [s for s in probe(clip, count=True) if s["codec_type"] == "video"]
            if not pictures or int(pictures[0].get("nb_read_frames", 0)) != length:
                raise ValueError(f"{name}: source ends before requested out point")
            concat_lines.append(f"file '{clip.name}'")
        listing = stage / "clips.txt"
        listing.write_text("\n".join(concat_lines) + "\n", encoding="ascii")
        # The concat demuxer uses container durations rounded to milliseconds.
        # Regenerate CFR timestamps from frame number to avoid accumulated drift.
        rendered = stage / "cut.mp4"
        inputs = ["-f", "concat", "-safe", "1", "-i", listing]
        audio_opts = ["-an"]
        if mix:
            inputs.extend(["-i", mix])
            audio_opts = ["-map", "1:a:0", "-af", f"atrim=duration={float(duration):.9f}",
                          "-c:a", "aac", "-ar", "48000"]
        rate = Fraction(fps)
        clock = f"settb=expr=1/{rate.numerator},setpts=N*{rate.denominator}"
        encode(*inputs, "-map", "0:v:0", "-vf", clock,
               "-r", fps, "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
               *audio_opts, "-movflags", "+faststart", rendered)
        check = inspect_master(rendered, plan, "required" if mix else "silent")
        if check["issues"]:
            raise ValueError(" / ".join(check["issues"]))
        os.link(rendered, output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    cut = modes.add_parser("cut", help="Make a straight-cut offline reference")
    cut.add_argument("plan", type=Path)
    cut.add_argument("output", type=Path)
    qc = modes.add_parser("qc", help="Decode and compare a master with its delivery plan")
    qc.add_argument("plan", type=Path)
    qc.add_argument("master", type=Path)
    qc.add_argument("--audio", choices=("required", "silent", "any"), required=True)
    args = parser.parse_args()
    plan = load_plan(args.plan)
    if args.mode == "cut":
        assemble(args.plan, plan, args.output)
        print(args.output)
        return 0
    report = inspect_master(args.master, plan, args.audio)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(not report["technical_pass"])


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, TypeError, KeyError, ZeroDivisionError,
            subprocess.CalledProcessError) as error:
        sys.exit(f"edit-kit: {error}")
