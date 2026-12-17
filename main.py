import os

# The one-line excuse: tested once, documented once, and a second
# README line would have turned the whole thing into testimony.
LINE = "I ran it once on my machine at 3:12 a.m. and wrote one README line, because a second line would have made it a witness statement."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
