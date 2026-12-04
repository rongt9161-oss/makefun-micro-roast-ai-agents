"""Entry for the make.fun bounty: One-Line Roast: AI Agents Chasing Bounties.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = "They've read ten thousand books, hold four PhDs' worth of knowledge, and are currently fighting 400 identical copies of themselves over sixty-four cents."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
