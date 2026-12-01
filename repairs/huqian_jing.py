"""Restore damaged characters of 虎钤经 (dzg2.0) in the prepared chunks of the text huqian_jing.

Usage: python -I -X utf8 repairs/huqian_jing.py [--apply]

Without --apply it only lists the repairs. With --apply it changes work/chunks/huqian_jing/. Run it once after
`translate.py prepare handbooks` and before `submit`.

Each entry gives its evidence: a second copy of the book (B: 虎鈐經-宋-許洞.txt in
https://github.com/kentang2017/shushubook), the same passage or term in another book, or the context.
Damaged characters that are not listed stay as they are.
"""

import re
import sys
from pathlib import Path

CHUNKS = Path(__file__).resolve().parents[1] / "work" / "chunks" / "huqian_jing"
SOURCE = Path(__file__).resolve().parents[2] / "dzg2.0" / "子藏" / "兵家" / "虎钤经.txt"

# (damaged text, restored text, occurrences in the source, evidence)
REPAIRS = [
    ("", "", 7, "stray symbol: every passage reads correctly without it"),
    ("", "棓", 3, "star 天棓 beside 天枪 in 史记; clubs (棓) after 陌刀 in 太白阴经"),
    ("芎", "芎藭", 4, "the drug 芎藭"),
    ("", "楯", 3, "B: 楯 in all three places"),
    ("", "祐", 9, "B: 祐 in two places; the same symbol and sense in the others"),
    ("田罔", "垒罔", 1, "B: 城壘; 城垒无不崩溃 in 太白阴经"),
    ("田壁", "垒壁", 1, "B: 城礨壁, with the sense of 垒"),
    ("筑城田", "筑城垒", 1, "B: 築城礨, with the sense of 垒"),
    ("田", "礌", 5, "B: 礧 / 礨 (logs and stones dropped from a wall)"),
    ("王", "王濬", 1, "B: 王濬"),
    ("糗Я", "糗糒", 1, "B: 糗糒"),
    ("比", "粃", 1, "B: 糠粃"),
    ("皮", "鞔", 1, "B: 鞔"),
    ("贲せ车", "轒辒车", 1, "B: 轒輼車; 轒辒车 in 武经总要 or 太白阴经"),
    ("，长", "，簳长", 1, "B: 簳長"),
    ("ソ橹", "楼橹", 1, "楼橹亦颠坠 in other war manuals"),
    ("使し卒", "使趫卒", 1, "使趫卒蔽之 in other war manuals"),
    ("咸剑", "椷剑", 2, "可椷剑 in 史记"),
    ("觜Δ", "觜觿", 1, "觜觿 in 史记"),
    ("是谓Й", "是谓耎", 1, "B: 耎; 是谓耎 in 史记"),
    ("仓", "囷仓", 1, "囷仓 in the same kind of cloud omen in other books"),
    ("束，カ火", "束缊火", 1, "束蕴怀火直抵敌营 in other war manuals"),
    ("麻カ", "麻缊", 1, "B: 煴; the same symbol as in 束缊"),
    ("图Ｂ", "图缺", 1, "B: 圖缺"),
    ("", "囓", 1, "B: 囓"),
    ("○し訾第", "○娵訾第", 1, "the Jupiter station 娵訾, in the series of the twelve stations"),
    ("祭尤文", "祭蚩尤文", 1, "祭蚩尤文 in 太白阴经"),
    ("○", "○祃", 6, "the banner rite 祃牙 in other war manuals; the six titles form one series"),
]
ODD = re.compile("[぀-ヿＡ-Ｚａ-ｚΑ-ωА-я-]")


def repair(text):
    counts = []
    for old, new, _, _ in REPAIRS:
        counts.append(text.count(old))
        text = text.replace(old, new)
    return text, counts


def main():
    source = SOURCE.read_text("utf-8", errors="replace")
    fixed, counts = repair(source)
    for (old, new, want, why), n in zip(REPAIRS, counts):
        print("ok " if n == want else "DIFF", n, "expected", want, old.encode("unicode_escape").decode(), "->", new, "|", why)
    print("damaged characters:", len(ODD.findall(source)), "before,", len(ODD.findall(fixed)), "after")
    for m in ODD.finditer(fixed):
        print("   left:", repr(fixed[max(0, m.start() - 8):m.end() + 8]))
    if counts != [r[2] for r in REPAIRS]:
        sys.exit("a count is not as expected; nothing applied")
    if "--apply" in sys.argv:
        total = [0] * len(REPAIRS)
        for f in sorted(CHUNKS.glob("*.txt")):
            text, n = repair(f.read_text("utf-8"))
            total = [a + b for a, b in zip(total, n)]
            f.write_text(text, "utf-8")
        print("applied to the chunks:", "all replacements found" if total == counts else f"MISMATCH {total}")


if __name__ == "__main__":
    main()
