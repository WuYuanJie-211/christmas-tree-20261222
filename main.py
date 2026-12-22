"""One sentence from the tree, delivered to the judge.

The household cat treated the branches as a climbing frame from
dusk until dawn. Every shake loosened another glass icicle, and
the tree has decided that bare feet can discover the rest.
"""

import os
from pathlib import Path

# Split across two literals; joined, it is the whole complaint.
COMPLAINT = (
    "Your cat climbed me all night, so enjoy finding "
    "the glass icicles barefoot."
)
ENTRY_NAME = "entry.txt"
FALLBACK_DIR = "/output"


def destination():
    """Resolve where the entry file belongs for this run."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or FALLBACK_DIR
    folder = Path(chosen)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / ENTRY_NAME


def deliver():
    target = destination()
    payload = COMPLAINT + "\n"
    target.write_text(payload, encoding="utf-8", newline="\n")
    # A strict umask must not hide the entry from the judge.
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    deliver()
