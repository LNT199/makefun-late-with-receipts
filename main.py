import os

ENTRY = """Late, With Receipts turns “where are you?” into a boss-ready excuse and a true ETA in three seconds. Pick what happened — snoozed alarm, stalled train, cat on your badge — choose sheepish or shameless, and copy one line that never repeats to the same manager.
• Believability slider: plausible to preposterous
• Send-time nudge from calendar and commute
• Try: “My GPS sent me through a farmers market; I bought you sourdough as evidence.”
Download it and arrive late like you planned it."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
