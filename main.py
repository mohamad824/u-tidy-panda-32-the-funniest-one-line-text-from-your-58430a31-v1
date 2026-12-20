import os

LINE = "5th snooze. Your blanket is winning, the floor is arctic, and your 9 a.m. meeting just learned your name. Get up."


def main():
    assert "\n" not in LINE and len(LINE) < 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
