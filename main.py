# SPDX-License-Identifier: MIT
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes the single backup-plan sentence (at most 240 characters) to
/output/entry.txt, the artifact the judge compares head to head.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, I stick my questions on the fridge and "
    "promote whoever answers from memory with the most confidence "
    "to household search engine, paid in snacks, accuracy optional."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert "\n" not in SENTENCE, "the plan must stay one line"
    assert SENTENCE.endswith("."), "one sentence, properly ended"
    assert SENTENCE.count(".") == 1, "exactly one sentence"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
