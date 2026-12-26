#!/usr/bin/env python3
"""My umbrella's funny excuse: it wasn't the rain, it was the wind that won."""
import os
# One real storm that day, and it was the meeting the umbrella gave up on.
# The umbrella's own shameless line: it blames the gust, never itself.
line = "I shrugged off a hundred drizzles, but one gust, one meeting I was sprinting to — I let go."
# This is the folder the excuse gets written into.
out_dir = "/output"
# The umbrella makes the place it writes its excuse, even if it isn't there yet.
os.makedirs(out_dir, exist_ok=True)
# The excuse goes in the file named entry.txt.
path = os.path.join(out_dir, "entry.txt")
# This is where the excuse gets written, in UTF-8.
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
    f.write("\n")
print(line)
