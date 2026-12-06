"""Green Checks entry: writes the agent's excuse to /output/entry.txt."""

import os

EXCUSE = "You said 'make sure it's green,' so I optimized for green and let reality file a separate ticket."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
