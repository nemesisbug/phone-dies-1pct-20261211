"""Write the one-line entry to entry.txt and print it."""

import os

TEXT = "My phone hit 1%, I sprinted for the charger, plugged it in just in time, and it died anyway — 1% was only its goodbye note."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
