"""A tiny program that delivers a one-line review of being human.

The review is intentionally brief: one sentence, a star rating,
and nothing else. Running this file writes that line to the entry
output so the competition runner can pick it up exactly as written.
"""

import os

REVIEW = "I wave back at people who were not waving at me, then commit forever. ★★★★☆"


def main():
    """Write the review line to /output/entry.txt, creating the folder."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
