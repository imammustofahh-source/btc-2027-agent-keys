"""Craft note: honest and falsifiable - a count of exchanges, a hard
per-trade BTC cap, a public kill-switch log, and a Dec 31 deadline clause
that lets the end of 2027 prove it plainly right or wrong. No hype."""
import os
from pathlib import Path

ENTRY = (
    "60% bet: by Dec 31, 2027, at least 3 major exchanges will offer "
    "agent-only API keys capped at 0.01 BTC per trade, with a public "
    "kill-switch log - or this prediction is wrong."
)
assert len(ENTRY) <= 200, len(ENTRY)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY)
