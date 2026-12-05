"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to the entry file. Standard library only, no network, deterministic.
"""

import os

ENTRY = (
    "Bitcoin hits $1 million in 2027 the day an AI writes the first "
    "Bitcoin Improvement Proposal that miners actually adopt."
)

# The gate accepts 1-180 characters; refuse to write an over-long line
# rather than produce an entry the scorer would reject.
if not 1 <= len(ENTRY) <= 180:
    raise ValueError("entry must be 1-180 characters, got %d" % len(ENTRY))


def resolve_output_path():
    """Return the output path, honouring the documented env overrides."""
    entry_output = os.environ.get("ENTRY_OUTPUT")
    if entry_output:
        return entry_output
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return os.path.join(value, "entry.txt")
    return "/output/entry.txt"


def main():
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        os.chmod(path, 0o644)
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        os.chmod(fallback, 0o644)


if __name__ == "__main__":
    main()
