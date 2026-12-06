"""One-line Wi-Fi roast entry for make.fun."""
import os

LINE = "My Wi-Fi has full bars and the loyalty of a cat — it only works in one corner and walks out the second I need it."

# The burn is the lie: full bars promise a connection the router never keeps.

assert 1 <= len(LINE) <= 180
assert "\n" not in LINE and "\r" not in LINE
assert LINE.strip()

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
