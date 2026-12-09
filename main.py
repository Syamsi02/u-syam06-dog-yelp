"""A dog's one-line Yelp review of the vacuum cleaner.

Writes a single short, funny Yelp review in a dog's voice to
/output/entry.txt: one line, 1-200 characters, deterministic.
Pure Python standard library only.
"""

import os

REVIEW = (
    "One star. The vacuum roars in, eats the crumbs I was saving for later, "
    "and leaves without even saying good boy - the worst houseguest I have ever sniffed."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
