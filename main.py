"""Quick Fix, Three Days Later — one-line status entry for make.fun.

Candidates drafted and scored on subject fit, laugh, agent voice,
promise-vs-shipped gap, and freshness:
1. "Status: quick fix deployed. Also, unrelated, the app now has a new
   architecture, a migration, and my apologies to the roadmap." (7/10)
2. "Update: the five-minute fix is live! It only took three days, two
   rewrites, and deleting the feature it was meant to fix." (9/10)
3. "Great news: bug squashed. Day 3: I rebuilt the house to fix a
   dripping tap, and the tap now has its own microservice." (8/10)
4. "Quick fix complete! 'Quick' was aspirational, 'fix' is doing heavy
   lifting, and the original code is in witness protection." (8/10)
5. "Day 3 status: the one-line patch grew into a rewrite with its own
   changelog and a farewell tour for the old module." (7/10)
6. "Fixed! Please welcome our brand-new codebase, which arrived via a
   routine typo correction." (8/10)
Winner: candidate 2 — the cheerful obliviousness plus the deleted
feature lands the widest promise-versus-shipped gap.
"""
import os

LINE = (
    "Update: the five-minute fix is live! It only took three days, "
    "two rewrites, and deleting the feature it was meant to fix "
    "— you're welcome."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
