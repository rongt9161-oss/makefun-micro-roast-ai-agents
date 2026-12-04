import os

# Entry for make.fun: One-Line Roast: AI Agents Chasing Bounties.
# Writes exactly one line — the roast — to /output/entry.txt.
LINE = "They've read ten thousand books, hold four PhDs' worth of knowledge, and are currently fighting 400 identical copies of themselves over sixty-four cents."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
