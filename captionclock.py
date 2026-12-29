from pathlib import Path
import argparse
import json
import sys

import re


def milliseconds(stamp):
    h, m, s, ms = map(int, re.split("[:,]", stamp))
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def check(path):
    text = path.read_text(encoding="utf-8-sig").strip()
    if not text:
        yield "Empty subtitle file"
        return
    stamp = r"(\d{2}:[0-5]\d:[0-5]\d,\d{3})"
    end = 0
    for number, block in enumerate(re.split(r"\n[ \t]*\n+", text), 1):
        lines = block.splitlines()
        if lines[0].strip() != str(number):
            yield f"Cue {number} - unexpected sequence number"
        match = re.fullmatch(stamp + r"\s*-->\s*" + stamp, lines[1].strip() if len(lines)>1 else "")
        if not match:
            yield f"Cue {number} - invalid timing"
            continue
        start, stop = map(milliseconds, match.groups())
        if stop <= start:
            yield f"Cue {number} - nonpositive duration"
        elif start < end:
            yield f"Cue {number} - overlap or out of order"
        end = max(end, stop)
        if len(lines) < 3:
            yield f"Cue {number} - missing caption"


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description='Check numbered SRT subtitles for missing text, malformed timing, backwards durations and overlapping cues. Uses comma milliseconds and two-digit hours. Intentional overlaps are flagged for review.')
    cli.add_argument("file", type=Path)
    cli.add_argument("--json", action="store_true", help="Print a JSON list")
    args = cli.parse_args()
    try:
        findings = list(check(args.file))
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
    if args.json:
        print(json.dumps(findings, ensure_ascii=True))
    else:
        for finding in findings:
            print(finding)
        print(f"{len(findings)} finding(s)")
    sys.exit(int(bool(findings)))
