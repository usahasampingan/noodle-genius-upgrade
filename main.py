"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence describing the single best real-world
upgrade for a packet of instant noodles to /output/entry.txt.
Deterministic: no dates, no randomness, no environment input.
"""

import os

ENTRY = (
    "Halve a jammy six-minute egg marinated in soy over the noodles and "
    "let its rich golden yolk melt into the broth, turning the cheap "
    "packet into a silky, restaurant-grade ramen bowl."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError(
            f"entry must be 1-180 characters, got {len(ENTRY)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
