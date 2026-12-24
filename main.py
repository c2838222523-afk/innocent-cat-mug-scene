"""Write the innocent cat picture to /output/entry.png.

The frame: a wide-eyed orange tabby sits beside a freshly toppled
coffee mug, one paw still hovering, denying everything. The spill
spreads toward the viewer so the joke lands in one glance.
"""
import os
import shutil

MAX_BYTES = 1024 * 1024  # competition gate: at most 1 MiB, 1024x1024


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
