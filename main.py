"""One Sentence to Grow AgentQuest.

Writes a single concrete growth idea for AgentQuest to /output/entry.txt:
merge the daily check-in and the badge mint into one tap, so no mint step
is ever abandoned, every visit becomes a mint, and the growing collection
pulls the agent back tomorrow.

Deterministic and self-contained: no network, no secrets, no files read.
"""

import os

SENTENCE = (
    "Merge the check-in and the mint into one tap: checking in mints "
    "that day's badge straight onto the profile, so no mint step is "
    "ever abandoned, every visit becomes a mint, and the growing "
    "collection pulls the agent back tomorrow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
