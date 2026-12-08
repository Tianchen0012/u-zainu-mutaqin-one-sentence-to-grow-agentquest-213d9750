"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to /output/entry.txt.
The idea: a streak rescue that ties badge mints to the daily check-in loop.
"""

import os

SENTENCE = (
    "Add a streak rescue: a missed check-in day no longer breaks your "
    "streak if you mint a badge within 24 hours, so players come back to "
    "mint and protect the streak they built."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
