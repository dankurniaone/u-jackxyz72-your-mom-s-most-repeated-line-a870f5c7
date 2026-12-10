"""Your Mom's Most Repeated Line — round 2 fix.

Mechanism change (not a rephrase): r1 was an English food line
("Did you eat? The 3 p.m. biscuit doesn't count, a biscuit is not
lunch.") — score flat across rounds (520975 both rounds), rank fell
1119 -> 1691 only because the field grew. The field is full of
generic English food lines. R2 switches language, moment and beat:
verbatim Indonesian mom-speak, the nightly bedtime line, one exact
time (ten o'clock) and one exact threat only an Indonesian mom
makes (woken with a gayung, the water dipper).

Tournament (specificity/surprise/freshness, max 15):
- Incumbent r1 (biscuit lunch): 3/3/2 = 8
- C2 udah makan jangan jajan: 3/3/3 = 9
- C4 ayam goreng makan dulu: 4/3/3 = 10
- C5 tempe sambal kerupuk: 4/4/3 = 11
- C6 sembilan bulan: 4/4/4 = 12
- C9 keranjang bukan pembantu: 5/4/4 = 13
- C11 sayur lodeh jam lima pagi: 5/4/4 = 13
- Winner C12 (jam sepuluh, gayung): 5/5/4 = 14
Line is 93 chars, inside the 1-200 gate, one sentence, verified exact
after write and after this edit. "Gayung" is the water dipper every
Indonesian household has by the mandi bucket — the threat lands
because every kid in the field has heard a version of it.
"""
import os

LINE = "Udah jam sepuluh, matiin HP-nya, besok sekolah, jangan sampai ibu yang bangunin pakai gayung."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
