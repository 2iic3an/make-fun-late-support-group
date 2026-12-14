# The Funniest One-Line Excuse for Being Late
# Believable enough to actually send: the train stopped, and the
# carriage briefly became a community.
import os

ENTRY = "Running 10 behind \u2014 the train stopped between stations long enough for strangers to become a support group."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
