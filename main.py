import os

LINE = (
    "Error 408: 'Text me when you get home' has no timeout; "
    "Mom will check at 3 a.m. whether her forty-year-old arrived."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
