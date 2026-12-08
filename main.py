"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line (155 characters) to /output/entry.txt.
Stdlib only, no network, no input files, deterministic.
"""

import os

SENTENCE = (
    "Before calling any function you did not see in this repo, "
    "open the installed library and quote its exact signature; "
    "if you cannot find it, say so and stop."
)


def main() -> None:
    if not (1 <= len(SENTENCE) <= 200) or not SENTENCE.strip():
        raise SystemExit("error: SENTENCE must be 1-200 characters and not all whitespace")
    path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
