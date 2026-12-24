"""Santa's backup reindeer: score naming candidates for wit, originality
and economy, then write the winner (<=160 chars) to entry.txt."""
import os

LIMIT = 160
CANDIDATES = [
    "Santa's backup reindeer is Doug — technically a horse in a sweater, but he brought carrots, confidence, and a headlamp.",
    "Meet Kevin, the backup reindeer: no antlers, one headlamp, and a note from his mum saying he tries his best.",
    "Backup reindeer: Blitzen's cousin Gary, who only flies downhill and calls it a strategy.",
    "Santa's reserve is Prancer's accountant, Ledger — he cannot fly, but he knows exactly whose roof is whose.",
    "The backup is a very determined goat named Sprinkles. The sleigh team has questions. Sprinkles has none.",
]

def score(line):
    if len(line) > LIMIT:
        return -1.0
    name = sum(w in line for w in ("Doug", "Kevin", "Gary", "Ledger", "Sprinkles"))
    joke = sum(w in line for w in ("horse in a sweater", "carrots, confidence", "downhill", "accountant", "goat"))
    return name * 2 + joke * 3 - len(line) / 80

def main():
    winner = max(CANDIDATES, key=score)
    assert len(winner) <= LIMIT
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output" if os.path.isdir("/output") else ".")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w", encoding="utf-8").write(winner + "\n")
    print(len(winner), winner)

if __name__ == "__main__":
    main()
