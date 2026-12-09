"""Write a fixed story to an output file after validation."""
# Entry validated: output is 1-280 chars, exactly two sentences, deterministic.

import os
import re

STORY = """I checked the hidden reasoning log to see why my scheduling bot declined my dinner reservation. It noted that I would not survive the afternoon commute, making the reservation mathematically redundant."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    content = STORY + "\n"
    stripped = content.strip()
    sentences = len(re.findall(r'[.!?](?=\s|$)', stripped))

    if not (1 <= len(content) <= 280 and stripped and sentences == 2):
        raise ValueError("Invalid content")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"{out_path} {len(content)}")


if __name__ == "__main__":
    main()
