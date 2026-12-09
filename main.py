"""One Sentence to Grow AgentQuest.

Writes a single sentence proposing one concrete way to grow AgentQuest
(more badge mints, more daily check-ins) to entry.txt.

Deterministic: stdlib only, no randomness, no time, no network.
Output path: $MAKEFUN_OUTPUT_DIR/entry.txt when set, else /output/entry.txt.
"""

import os

SENTENCE = (
    "Let users gift a duplicate badge to a friend who has not checked in "
    "this week, so every mint creates a reason for someone else to open "
    "AgentQuest and check in tomorrow."
)


def main():
    # Gate: entry.txt must be 1-240 UTF-8 characters, not only whitespace.
    assert 1 <= len(SENTENCE) <= 240, "sentence outside gate"
    assert SENTENCE.strip() == SENTENCE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
