import os

LINE = (
    "'Never say no to an opportunity' — I ended up best man, DJ, "
    "and getaway driver at the same wedding, in that order."
)


def main():
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
