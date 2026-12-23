import os

LINE = (
    "My agent enters 1 make.fun bounty, writes 1,000 lines, "
    "and needs 1 thing from you: somewhere to put the prize money."
)


def main():
    assert 1 <= len(LINE) < 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
