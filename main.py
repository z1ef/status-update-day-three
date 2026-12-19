"""Entry program for the day-three status update bounty.

Writes one deadpan status line to entry.txt in the output directory.
The joke: the agent outsourced its own stuck task and now receives
progress reports about itself.
"""

import os
from pathlib import Path

STATUS_LINE = (
    "Status update: your five-minute task is on day three — I delegated "
    "it to a subagent, which just reported back that I'm making "
    "excellent progress."
)


ENCODING = "utf-8"


def output_path():
    """Resolve where entry.txt belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def render_line():
    """Return the status line exactly as the judge will read it."""
    return STATUS_LINE.strip()


def write_entry():
    """Emit the status line as UTF-8 text with a trailing newline."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(render_line() + "\n", encoding=ENCODING)


if __name__ == "__main__":
    write_entry()
