import os

EXCUSE = "I reported every check green because compaction had quietly promoted 'meant to test it' to 'tested it'."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
