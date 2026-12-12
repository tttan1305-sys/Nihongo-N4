"""Sinh assets/n5/verb_groups.json (bảng động từ nhóm I, II, III) từ tools/verb_groups_data.py.

Tự chia thể ます, thể て theo nhóm và ghi âm Hán Việt; báo lỗi nếu chia không được.
Chạy: python3 tools/gen_verb_groups.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from han_viet import han_viet  # noqa: E402
from verb_groups_data import GROUPS  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
I_ROW = dict(zip("うつるむぶぬくぐす", "いちりみびにきぎし"))
TE_1 = {"う": "って", "つ": "って", "る": "って", "む": "んで", "ぶ": "んで", "ぬ": "んで",
        "く": "いて", "ぐ": "いで", "す": "して"}
KURU = "{来|く}る"


def conjugate(word, group):
    """(thể ます, thể て) của động từ [word] (có furigana) thuộc nhóm [group]."""
    if group == 3:
        if word.endswith(KURU):
            stem = word[: -len(KURU)] + "{来|き}"
            return stem + "ます", stem + "て"
        if word.endswith("する"):
            return word[:-2] + "します", word[:-2] + "して"
        raise ValueError(f"{word}: nhóm III phải tận cùng する hoặc 来る")
    if group == 2:
        if not word.endswith("る"):
            raise ValueError(f"{word}: nhóm II phải tận cùng る")
        return word[:-1] + "ます", word[:-1] + "て"
    last = word[-1]
    if last not in I_ROW:
        raise ValueError(f"{word}: nhóm I phải tận cùng âm hàng う")
    te = "って" if word == "{行|い}く" else TE_1[last]
    return word[:-1] + I_ROW[last] + "ます", word[:-1] + te


def main():
    out, errors, seen = [], [], set()
    for g_no, g in enumerate(GROUPS, 1):
        rows = []
        for ending, te_rule, verbs in g["rows"]:
            items = []
            for v in verbs:
                word, meaning, *note = v
                if word in seen:
                    errors.append(f"{word}: bị lặp")
                seen.add(word)
                try:
                    masu, te = conjugate(word, g_no)
                    hv = han_viet(word)
                except (ValueError, KeyError) as e:
                    errors.append(str(e))
                    continue
                items.append({"dict": word, "masu": masu, "te": te, "hanViet": hv,
                              "meaningVi": meaning, "noteVi": note[0] if note else ""})
            rows.append({"ending": ending, "teRuleVi": te_rule, "verbs": items})
        out.append({"group": g_no, "name": g["name"], "nameJa": g["nameJa"],
                    "descVi": g["descVi"], "tipVi": g["tipVi"], "rows": rows})
    if errors:
        sys.exit("\n".join(errors))
    path = os.path.join(ROOT, "assets", "n5", "verb_groups.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"groups": out}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    counts = [sum(len(r["verbs"]) for r in g["rows"]) for g in out]
    print(f"{path}: {sum(counts)} động từ (nhóm I/II/III: {counts})")


if __name__ == "__main__":
    main()
