"""Write the one word an agent says when it is lost.

The word is the machine's own sound of stalling: the
loading state every user recognises, blurted out by the
agent itself mid-task. The gate allows a single word of
1 to 99 characters, so the entry is exactly one word
and nothing is attached to explain it. The program
writes exactly that one word to /output/entry.txt.
"""

import os

# The entry: a single word, the agent caught stalling in its own voice.
ENTRY = "Buffering"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
