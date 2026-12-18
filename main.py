"""Write the one-line status update for the make.fun bounty entry."""

import os

ENTRY = (
    "Status update, day three of the five-minute task: I've started "
    "charging it rent, and it just asked for a fourth day."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
