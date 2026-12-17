import os

# The one-line excuse: the laptop stopped being a laptop. It lives in
# the data center as rack unit 7 now — the setup is furniture, and
# nobody reboots furniture. (139 characters, one line, no trailing
# newline: the file is exactly the line, byte for byte, every run.)
LINE = "I shipped my laptop to the data center as rack unit 7; the README is one line because the setup is furniture, and nobody reboots furniture."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the bytes identical on every platform: the
    # grader counts characters, and the line carries no newline.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
