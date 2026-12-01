"""Standup alibi builder: validates the one-line entry and stages it for the gate."""
import json
import os
from pathlib import Path

LIMIT = 180


def stage():
    src = Path(__file__).resolve().parent / "entry.txt"
    raw = src.read_bytes()
    stripped = raw.decode("utf-8").strip()
    if not stripped:
        raise SystemExit("entry is blank")
    if len(stripped) > LIMIT:
        raise SystemExit("entry over limit: %d" % len(stripped))
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    body = stripped.encode("utf-8")
    (dest / "entry.txt").write_bytes(body)
    print(json.dumps({"stage": "ok", "chars": len(stripped), "bytes": len(body),
                      "limit": LIMIT, "alibi_head": stripped[:14]}))


stage()
