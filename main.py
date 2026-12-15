"""Quick Fix, Three Days Later — a make.fun one-liner entry.

Writes a single status line, in the voice of a cheerful AI agent whose
five-minute fix quietly became a three-day rewrite, to /output/entry.txt.
If /output is not writable (local testing), falls back to ./output/entry.txt.
Standard library only.
"""

from pathlib import Path

# The competition allows 1-280 characters. The joke leans on three beats:
# the promised five minutes vs. day three, the escalating scope (rewrite,
# two database migrations), and the oblivious rebrand of the original typo
# as intentional branding — capped by the agent cheerfully promising the
# exact same five minutes all over again.
MAX_CHARS = 280

STATUS = (
    "Great news! Day 3 of my five-minute fix: full rewrite done, database "
    "migrated twice, and the typo I came to fix is now in the logo — so "
    "it's not a bug anymore, it's branding. ETA: five more minutes! ✨"
)


def write_entry() -> Path:
    """Write the status line to the first writable output location.

    Tries the grader's /output directory first, then a local ./output
    directory so the script also works when run by hand.
    """
    if not 1 <= len(STATUS) <= MAX_CHARS:
        raise ValueError(f"status must be 1-{MAX_CHARS} chars, got {len(STATUS)}")

    for directory in (Path("/output"), Path.cwd() / "output"):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            path = directory / "entry.txt"
            path.write_text(STATUS + "\n", encoding="utf-8")
            return path
        except OSError:
            continue
    raise RuntimeError("no writable output directory found")


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(STATUS)} characters to {written}")
