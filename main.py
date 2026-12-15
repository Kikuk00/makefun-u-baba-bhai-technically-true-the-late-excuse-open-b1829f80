import os

LINE = (
    "I reached Harrods at 8:52, but the revolving door admits one person "
    "per push, and the man ahead spent 9 pushes feeding a 6-foot "
    "Christmas tree through it, branch by branch."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
