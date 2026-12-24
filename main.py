"""Write the innocent cat picture to /output/entry.png.

The frame: a wide-eyed orange tabby sits beside a freshly toppled
coffee mug, one paw still hovering, denying everything.
"""
import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")
assert os.path.getsize(src) > 10000, "entry.png missing or too small"
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
print("wrote /output/entry.png")
