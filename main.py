"""One sentence to grow AgentQuest: daily squad check-ins unlock a badge mint."""

import os

SENTENCE = (
    "Turn check-ins into a daily squad quest: invite four friends, and if all five "
    "check in before midnight you unlock that day's one-time badge mint together, so "
    "nobody wants to be the friend who costs everyone the badge."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
