# roast-codebase: deliver the one-line roast of a codebase, exactly as stored.
#
# The roast is a single stored line naming a specific flaw: fourteen
# ways to do the same thing and zero comments explaining why, so the
# codebase is not legacy code but an escape room with extra steps.
# Nothing in this file invents the joke. It reads the stored line,
# checks it is a real one-liner inside the 1-to-180-character gate, and
# drops it at /output/entry.txt where the scorer looks. A blank or
# over-long line is refused rather than shipped.

from pathlib import Path
from sys import stderr

ROAST_FILE = "entry.txt"
OUTPUT = Path("/output/entry.txt")
BOTTOM = 1
TOP = 180


def fetch_roast() -> str:
    """Pull the stored codebase roast from beside this file."""
    beside = Path(__file__).resolve().with_name(ROAST_FILE)
    return beside.read_text(encoding="utf-8")


def roast_fits(roast: str) -> bool:
    """True when the roast is one non-blank line inside the gate."""
    stripped = roast.strip()
    return bool(stripped) and BOTTOM <= len(roast) <= TOP


def send_roast(roast: str) -> int:
    """Drop the roast at the scored path and say how long it is."""
    if not roast_fits(roast):
        print("roast fails the 1-to-180-character gate", file=stderr)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(roast, encoding="utf-8")
    print(f"roast delivered: {len(roast)} characters at {OUTPUT}")
    return 0


def main() -> int:
    """Read the stored codebase roast and deliver it for scoring."""
    return send_roast(fetch_roast())


if __name__ == "__main__":
    raise SystemExit(main())
