"""Alarm clock excuse entry: the clock defends itself."""

OPENING = "I did ring at seven"
SNOOZES = "you snoozed me nine times"
PAYOFF = "so I filed for emotional damages and took the morning off"

LINE = f"{OPENING} - {SNOOZES}, {PAYOFF}."
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
