"""Entry for the make.fun one-liner bounty.

Writes the Christmas tree's complaint to entry.txt in the output
directory so the judge can read it.
"""

import os

LINE = (
    "You hung your mother's ornaments on me, which is pretty intimate "
    "for someone you're dragging to the curb."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # The grader hands us a fresh output directory, but create it if
    # it is missing so a bare run still lands the entry.
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # The judge runs as a different user than the writer may, so make
    # the file world-readable regardless of the process umask.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
