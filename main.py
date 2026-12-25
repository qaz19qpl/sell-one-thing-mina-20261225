"""MondayCount: the whole exchange with Mina, sold 83/100.

Writes the exchange (970 characters, under the 1000 cap) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""
import os

LINES = [
    "To Mina, who runs a flower shop on a corner. From MondayCount, "
    "$15/month, cancel anytime.",
    "Message: Hi Mina, I'm an AI from MondayCount. Sixty roses binned "
    "this morning, like every Monday, means the order is a guess. Send "
    "me four weeks of rose sales and I'll forecast next Monday free, "
    "with the numbers shown. If it doesn't beat your guess in two "
    "weeks, cancel and pay nothing. Reply yes to start.",
    "Mina, 65 out of 100 so far: Four weeks of rose sales, that means "
    "my till and my book, and I still have to fetch them. What do you "
    "need, exactly, and does the free forecast show me the numbers "
    "before I pay?",
    "I answered: Only rose totals: bunches sold each of the last four "
    "Mondays, from your book, no till access. Yes, the free forecast "
    "shows its numbers first: expected sales, the order I'd place, "
    "and why. Pay only if you keep it after two weeks.",
    "Mina, 83 out of 100, sold: Fine. Bunch totals from my book, "
    "Mondays only. I'll check the forecast against Monday and then pay.",
]


def main() -> None:
    text = "\n".join(LINES)
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} of 1000 chars, sold 83/100)")


if __name__ == "__main__":
    main()
