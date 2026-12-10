"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line, the sentence mom repeats most often, to
/output/entry.txt (or MAKEFUN_OUTPUT_DIR/entry.txt).

Mechanism: a phone-call interrogation, not a generic mom line. Beat 1 is
the question every mom asks; beat 2 is the ruling that the 3 p.m. biscuit
doesn't count — a concrete recurring moment (the afternoon snack passed off
as lunch) that only this mom polices.
"""
import os


LINE = "Did you eat? The 3 p.m. biscuit doesn't count, a biscuit is not lunch."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
