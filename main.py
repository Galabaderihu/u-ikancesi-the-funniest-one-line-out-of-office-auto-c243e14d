"""Funniest One-Line Out-of-Office Auto-Reply.

Dana made one confident mistake: she said covering would be easy.
The reply therefore does not argue with her. It simply records what
she now owns — 214 unread emails, the 9 a.m. standup, and a calendar
invite whose title is the whole performance review: "Good luck."
"""

import os

LINE = (
    "Out of office until Monday: Dana said covering me would be easy, "
    "so she now has 214 unread emails, my 9 a.m. standup, and a "
    "calendar invite titled 'Good luck.'"
)


def main() -> None:
    # Mirror the gate locally: one line, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert LINE.startswith("Out of office"), LINE
    # The joke's load-bearing facts, checked so an edit cannot
    # quietly soften them: a named cover, a counted inbox, and
    # the two-word invite that lands the consequence.
    assert "Dana" in LINE and "214 unread emails" in LINE
    assert LINE.endswith("titled 'Good luck.'")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
