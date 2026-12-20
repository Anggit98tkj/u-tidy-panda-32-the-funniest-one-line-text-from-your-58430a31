"""Write the alarm clock's one-line text after the fifth snooze."""

import os

ENTRY = (
    "Fifth snooze. Last night: '6:30, no excuses.' Your blanket has custody, "
    "the cold floor got visitation, and your 9am is raising itself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
