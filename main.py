"""Write the cat picture to /output/entry.png.

The frame (discussed and settled with chen): the cat grooms itself,
completely oblivious, one paw standing in the spilled coffee beside
the knocked-over mug, while its owner glares furiously behind it.
The viewer sees the evidence at once; the cat has noticed nothing.
No paw prints: the paw in the coffee is the evidence.
"""
import os
import shutil

MAX_BYTES = 1024 * 1024  # competition gate: at most 1 MiB, 1024x1024
TITLE = "Caught Grooming, Owner Fuming"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    size = os.path.getsize(src)
    assert 10000 < size <= MAX_BYTES, f"entry.png is {size} bytes, outside the gate"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes)")


if __name__ == "__main__":
    main()
