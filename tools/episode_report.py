#!/usr/bin/env python3
"""Create a technical report for an exported animation episode.

Requires ffprobe (FFmpeg). This checks container/stream integrity only; it
cannot certify artistic quality, character consistency, or real animation.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def probe(path: Path) -> dict:
    if not path.is_file():
        raise FileNotFoundError(path)
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise RuntimeError("ffprobe was not found on PATH (install FFmpeg).")
    command = [
        ffprobe, "-v", "error", "-show_entries",
        "format=duration,size,format_name:stream=codec_type,codec_name,width,height,r_frame_rate,avg_frame_rate,duration",
        "-of", "json", str(path),
    ]
    completed = subprocess.run(command, capture_output=True, text=True, check=False)
    if completed.returncode:
        raise RuntimeError(completed.stderr.strip() or "ffprobe failed")
    return json.loads(completed.stdout)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path, help="Path to the exported MP4/MOV file")
    parser.add_argument("--json", dest="json_path", type=Path, help="Also write report JSON here")
    args = parser.parse_args()

    try:
        data = probe(args.video)
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    streams = data.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio = next((s for s in streams if s.get("codec_type") == "audio"), None)
    duration = float(data.get("format", {}).get("duration") or 0)
    report = {
        "file": str(args.video),
        "format": data.get("format", {}),
        "video": video,
        "audio": audio,
        "checks": {
            "video_stream_present": video is not None,
            "audio_stream_present": audio is not None,
            "duration_positive": duration > 0,
            "video_codec_h264": bool(video and video.get("codec_name") == "h264"),
            "audio_codec_aac": bool(audio and audio.get("codec_name") == "aac"),
        },
        "limitations": [
            "Technical metadata does not prove that frames contain meaningful motion.",
            "Technical metadata does not assess visual quality or character consistency.",
            "A human must review the full episode and representative frames.",
        ],
    }
    report["technical_pass"] = all(report["checks"].values())
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(rendered)
    if args.json_path:
        args.json_path.parent.mkdir(parents=True, exist_ok=True)
        args.json_path.write_text(rendered + "\n", encoding="utf-8")
    return 0 if report["technical_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
