"""Compile an editorial plan and build a narrated, watermarked rough cut."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile


def compile_plan(path):
    data = json.loads(path.read_text())
    shots = data["shots"]
    if not shots or data["fps"] != 24 or not data["title"].strip():
        raise ValueError("Expected title, shots and 24 fps")
    used = set()
    for shot in shots:
        key = shot["id"]
        if not re.fullmatch(r"s[0-9]{3}", key) or key in used:
            raise ValueError(f"Invalid or duplicate shot {key}")
        used.add(key)
        if shot["set"] not in ("field", "crown", "record"):
            raise ValueError("No plate adapter for set")
        for field in ("caption", "line"):
            if not shot[field].strip() or len(shot[field]) > (45 if field == "caption" else 500):
                raise ValueError(field)
        claim = data["claims"][shot["claim"]]
        if not claim["lead"].strip() or claim["status"] not in ("pending", "reviewed"):
            raise ValueError("Invalid claim")
    return data


def run(*args, cwd=None):
    subprocess.run(args, cwd=cwd, check=True)


def preview(plan, output):
    output = output.resolve()
    output.mkdir(exist_ok=True, parents=True)
    ff = ["ffmpeg", "-loglevel", "error", "-y"]
    with tempfile.TemporaryDirectory(dir=output) as folder:
        tmp = Path(folder)
        clips = []
        for shot in plan["shots"]:
            key = shot["id"]
            run("blender", "-b", "--factory-startup", "--disable-autoexec",
                "--python-exit-code", "1", "-P", Path(__file__).with_name("plate.py").resolve(),
                "--", shot["set"], tmp / "plate.png")
            (tmp / "line.txt").write_text(shot["line"])
            (tmp / "caption.txt").write_text(shot["caption"])
            run(*ff, "-f", "lavfi", "-i", "flite=textfile=line.txt:voice=slt",
                "-af", "adelay=350:all=1,apad=pad_dur=0.6", "-ar", "48000", "voice.wav", cwd=tmp)
            filters = ("drawtext=font=DejaVu Sans:text='DRAFT  /  SYNTHETIC VOICE  /  SOURCES PENDING':"
                       "x=28:y=24:fontsize=16:fontcolor=white:box=1:boxcolor=black@0.7,"
                       "drawtext=font=DejaVu Sans:textfile=caption.txt:expansion=none:"
                       "x=28:y=h-70:fontsize=30:fontcolor=white:box=1:boxcolor=black@0.7")
            run(*ff, "-loop", "1", "-framerate", str(plan["fps"]), "-i", "plate.png",
                "-i", "voice.wav", "-vf", filters, "-c:v", "libx264", "-pix_fmt", "yuv420p",
                "-c:a", "pcm_s16le", "-shortest", key + ".mkv", cwd=tmp)
            clips.append(f"file '{key}.mkv'\n")
        (tmp / "list.txt").write_text("".join(clips))
        run(*ff, "-f", "concat", "-i", "list.txt", "-c:v", "copy", "-c:a", "aac",
            "-movflags", "+faststart", "cut.mp4", cwd=tmp)
        (tmp / "cut.mp4").replace(output / "preview.mp4")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["plan", "preview"])
    parser.add_argument("episode", type=Path)
    parser.add_argument("--out", type=Path, default=Path("build"))
    args = parser.parse_args()
    plan = compile_plan(args.episode)
    if args.action == "plan":
        print(json.dumps(plan, indent=2))
    else:
        preview(plan, args.out)
