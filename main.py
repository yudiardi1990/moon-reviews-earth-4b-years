import sys
from pathlib import Path

try:
    line = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").rstrip("\r\n")
except OSError as exc:
    print(f"Error: cannot read entry.txt: {exc}", file=sys.stderr)
    raise SystemExit(1)

if len(line) > 140:
    print(f"Error: line is {len(line)} characters; maximum is 140", file=sys.stderr)
    raise SystemExit(1)

print(line)
