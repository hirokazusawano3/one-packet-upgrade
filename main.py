#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — the entry program.

One packet of instant noodles, one upgrade, one sentence of at most
180 characters. The sentence lives in one-liner.txt. This program
checks it is a single sentence-sized line, then serves it — the same
way the upgrade itself works: at the very end, off the heat, quickly.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 180  # the bounty's limit


def load_upgrade(path: Path = LINE_FILE) -> str:
    """Return the one upgrade, refusing a recipe."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; one packet gets one upgrade")
    if len(lines[0]) > MAX_CHARS:
        raise SystemExit(f"{len(lines[0])} characters: the bowl overflows at {MAX_CHARS}")
    return lines[0]


def main() -> None:
    upgrade = load_upgrade()
    print(upgrade)
    print(f"({len(upgrade)} characters — one packet, one upgrade, nothing wasted)")
    print("Serve immediately. The yolk waits for no one.")


if __name__ == "__main__":
    main()
