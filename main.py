import os
from pathlib import Path

opening = "I knocked his glass off the table, he filmed it, got a million views, "
closing = "and I still eat the cheap kibble."

target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(opening + closing, encoding="utf-8")
