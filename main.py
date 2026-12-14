from os import getenv
from pathlib import Path

entry = "Tiny Parade Day — March two fingers across the table while your other hand does the wave."
destination = Path(getenv("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_bytes(entry.encode("utf-8"))
