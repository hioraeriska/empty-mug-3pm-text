import os

TEXT = (
    "3pm. Empty mug. You just nodded off in the budget meeting and "
    "woke up agreeing to Fridays. I can fix this. Refill me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
