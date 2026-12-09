"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best upgrade sentence to /output/entry.txt.
Python 3 standard library only.
"""

import os

ENTRY = (
    "Drop one cold knob of butter into the steaming broth and let it melt "
    "into a silky, golden richness that turns a 50-cent pack into "
    "Hokkaido ramen-shop luxury."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
