# Writes one Wi-Fi password joke to /output/entry.txt.
# The line is fixed: every run writes the same text, no network, no randomness.
# The output directory can be overridden with OUTPUT_DIR for local testing.

import os

JOKE = "Our Wi-Fi password needs a capital, a number and a symbol, so I read it to every guest like a ransom note."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
