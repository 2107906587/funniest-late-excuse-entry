#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest Late Excuse: One Sentence, Judged".

Running this program writes exactly the entry line below to /output/entry.txt
(UTF-8) and prints it.
"""

from pathlib import Path

ENTRY = "I overslept because my alarm clock quit — it said it was tired of waking up before me every day."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
