# make.fun one-liner entry: writes the entry text to /output/entry.txt.
# No network; deterministic.
# Gate: 1-200 chars; this text is 129 chars.
import os
TEXT = "I was certain I'd fixed it. I had not. The bug is back, the tests are red, and I am writing this apology instead of a fix, again."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, "entry.txt")
with open(p, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
os.chmod(p, 0o644)
