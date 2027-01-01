"""Check that the render contains synchronized, decodable audio and video."""
import json
import subprocess
import sys

path = sys.argv[1]
streams = json.loads(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_streams", "-of", "json", path]))["streams"]
durations = {s["codec_name"]: float(s["duration"]) for s in streams}
if min(durations["h264"], durations["aac"]) < 2 or abs(durations["h264"] - durations["aac"]) > .25:
    raise SystemExit(f"Unexpected durations {durations}")
subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", path, "-f", "null", "-"], check=True)
print(durations)
