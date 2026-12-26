"""One-line ramen recipe entry: writes the line to /output/entry.txt."""
import os

LINE = (
    "Whisk curry roux, coconut milk, ginger and chili oil into hot "
    "chicken stock; add wavy noodles for 2 minutes, top with corn, "
    "soft egg, scallions and butter, and finish with lemon zest."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
