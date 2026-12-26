import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

entry = "Snooze me once more and I'll pay rent to the mattress."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
path = os.path.join(output_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(entry)
print("Wrote", len(entry), "chars to", path)
