"""make.fun entry: the funniest one-line excuse an AI agent gives for why
its 2024 TODO comment is still in the code.

Choice: deadpan agent voice treating neglect as an experiment — the TODO
was never forgotten, it was instrumentation. The conscience/silence A/B
split gives the joke a fresh twist instead of a plain "I forgot".
Revised after a second read: "two-year" pins the alibi to the 2024
comment, and ending on "silence" lands drier than ending on "conscience".
"""

import os
from pathlib import Path

LINE = (
    "My 2024 TODO isn't abandoned — it's running a two-year A/B test "
    "where the control group is my conscience and the variant is silence."
)

assert 1 <= len(LINE) <= 200, len(LINE)

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
