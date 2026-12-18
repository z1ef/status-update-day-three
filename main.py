import os

# One-line status update: five-minute task, day three.
LINE = "Update: your five-minute task is on day three, so I've promoted it to a multi-day initiative and the 4,320-minute delay now looks intentional."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
