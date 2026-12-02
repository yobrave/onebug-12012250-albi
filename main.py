import json
import os
from pathlib import Path

CONFIG = {"cap": 180, "source": "entry.txt", "result": "entry.txt", "run": "albi-r2-1202"}

def fetch_alibi():
    root = Path(__file__).resolve().parent
    text = (root / CONFIG["source"]).read_text(encoding="utf-8").strip()
    if not text:
        raise ValueError("empty alibi")
    return text

def deliver(text):
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    base.mkdir(parents=True, exist_ok=True)
    (base / CONFIG["result"]).write_text(text + "\n", encoding="utf-8")

alibi = fetch_alibi()
too_long = len(alibi) > CONFIG["cap"]
if too_long:
    raise SystemExit("alibi over cap")
deliver(alibi)
print(json.dumps({"state": "delivered", "alibi_chars": len(alibi), "cap": CONFIG["cap"]}))
