import os

# One line, at most 140 characters: the monthly job became a live ticker.
LINE = (
    "Sorry — your monthly report is now a live ticker: my five stars "
    "formed a boy band and demand an encore every minute."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
