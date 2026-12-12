#!/usr/bin/env python3
"""Sinh dữ liệu tổng hợp một trình độ (N3, N2…) cho assets/<level>/:

- grammar.json từ tools/<level>_grammar_data.py (LESSONS)
- vocab.json   từ tools/<level>_vocab_data.py   (TOPICS)
- tests.json   từ tools/<level>_tests_data.py   (TESTS)

Câu ví dụ, câu hỏi phải viết furigana đầy đủ {漢字|かな}. Phần giải thích,
phân tích được tự thêm furigana theo cách đọc đã có trong dữ liệu (chữ có
nhiều cách đọc thì báo lỗi để viết tay).

Dùng: python3 tools/gen_level.py n3
"""
import glob
import importlib
import json
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from apply_analysis import RUBY, readings  # noqa: E402
from han_viet import han_viet  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
KANJI = re.compile(r"[一-鿿㐀-䶿々]")
SECTION = {
    "reading": "Chữ Hán – Từ vựng",
    "writing": "Chữ Hán – Từ vựng",
    "vocab": "Chữ Hán – Từ vựng",
    "grammar": "Ngữ pháp",
    "order": "Ngữ pháp",
    "comprehension": "Đọc hiểu",
}


KANA_AFTER = re.compile(r"\{([^|{}]+)\|([^|{}]+)\}([ぁ-ゖ]{0,3})")
# (chữ Hán, 3 chữ kana đứng sau) → các cách đọc gặp trong dữ liệu.
CONTEXT = {}


def learn_context(text):
    for base, reading, after in KANA_AFTER.findall(text):
        CONTEXT.setdefault((base, after), set()).add(reading)


LOCAL = {}


def set_local(*texts):
    """Cách đọc lấy từ câu ví dụ, câu hỏi đang xét: ưu tiên hơn từ điển chung."""
    LOCAL.clear()
    for text in texts:
        for base, reading in RUBY.findall(text):
            LOCAL.setdefault(base, reading)


def _guess(base, after, known):
    """Cách đọc của chữ Hán [base] khi đứng trước các chữ kana [after]."""
    if base in LOCAL:
        return LOCAL[base]
    if base in known and len(known[base]) == 1:
        return next(iter(known[base]))
    # Chữ nhiều cách đọc: dựa vào đuôi kana giống nhau (出かける, 遅れる…).
    # Kana sau là trợ từ (気が, 間に…) thì không đoán, vì đó là danh từ.
    if not after or after[0] in "がをにはのでともへや":
        return None
    for n in (3, 2, 1):
        if len(after) < n:
            continue
        found = set()
        for (b, a), rs in CONTEXT.items():
            if b == base and a[:n] == after[:n]:
                found |= rs
        if len(found) == 1:
            return next(iter(found))
    return None


def add_ruby(text, known, errors, where, mark=False):
    """Thêm {漢字|かな} cho chữ Hán chưa có furigana. [mark]: chữ không đoán được
    cách đọc thì đóng 【】 (giải thích bàn về mặt chữ) thay vì báo lỗi."""
    out, pos = [], 0
    for m in re.finditer(r"\{[^{}]*\}|【[^】]*】", text):
        out.append(_plain(text[pos:m.start()], text[m.start():], known, errors, where, mark))
        out.append(m.group(0))
        pos = m.end()
    out.append(_plain(text[pos:], "", known, errors, where, mark))
    return "".join(out)


def _plain(text, rest, known, errors, where, mark=False):
    def repl(m):
        run, res, i = m.group(0), [], 0
        tail = text[m.end():] + rest
        after_run = re.match(r"[ぁ-ゖ]{0,3}", tail).group(0)
        if mark and len(run) == 1 and not after_run:
            # Một chữ Hán đứng riêng: đang bàn về mặt chữ, không gắn cách đọc.
            return f"【{run}】"
        while i < len(run):
            for j in range(len(run), i, -1):
                base = run[i:j]
                after = after_run if j == len(run) else ""
                reading = _guess(base, after, known)
                if reading:
                    res.append(f"{{{base}|{reading}}}")
                    i = j
                    break
            else:
                ch = run[i]
                if mark:
                    res.append(f"【{ch}】")
                else:
                    hint = "/".join(sorted(known.get(ch, []))) or "chưa có"
                    errors.append(f"{where}: cần viết furigana cho {ch} ({hint}) trong: {text}")
                    res.append(ch)
                i += 1
        return "".join(res).replace("】【", "")

    return re.sub(r"[一-鿿㐀-䶿々]+", repl, text)


def _hira(text):
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in text)


def normalize(text):
    """{知り合い|しりあい} → {知|し}り{合|あ}い: tách phần kana ra khỏi furigana.
    {ゴミ} (không có cách đọc) → ゴミ."""
    def fix(m):
        base, reading = m.group(1), m.group(2)
        if reading is None:
            return base
        parts = re.findall(r"[一-鿿㐀-䶿々]+|[^一-鿿㐀-䶿々]+", base)
        if len(parts) == 1:
            return m.group(0) if KANJI.match(base) else base
        pattern = "".join("(.+?)" if KANJI.match(p) else re.escape(_hira(p)) for p in parts)
        mm = re.fullmatch(pattern, reading)
        if not mm:
            raise ValueError(f"không tách được furigana {m.group(0)}")
        out, g = [], 1
        for p in parts:
            if KANJI.match(p):
                out.append(f"{{{p}|{mm.group(g)}}}")
                g += 1
            else:
                out.append(p)
        return "".join(out)
    return re.sub(r"\{([^|{}]+)(?:\|([^|{}]+))?\}", fix, text)


def bare_kanji(text):
    """Chữ Hán nằm ngoài {…|…} (thiếu furigana)."""
    return KANJI.findall(RUBY.sub("", text))


def check_ruby(text, where, errors, allow_marked=False):
    if text.count("{") != text.count("}"):
        errors.append(f"{where}: ngoặc {{}} không cân: {text}")
    plain = RUBY.sub("", text)
    if allow_marked:
        # Chữ Hán trong 【】 là phần được hỏi, cố ý không có furigana.
        plain = re.sub(r"【[^】]*】", "", plain)
    if KANJI.search(plain):
        errors.append(f"{where}: chữ Hán thiếu furigana: {text}")


def parse_analysis(block, known, errors, where):
    out = {"parts": [], "steps": []}
    for line in block.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("> "):
            out["steps"].append(add_ruby(line[2:].strip(), known, errors, where))
        elif line.startswith("! "):
            out["note"] = add_ruby(line[2:].strip(), known, errors, where)
        elif " | " in line:
            ja, vi = line.split(" | ", 1)
            out["parts"].append([add_ruby(ja.strip(), known, errors, where),
                                 add_ruby(vi.strip(), known, errors, where)])
        else:
            errors.append(f"{where}: không hiểu dòng phân tích: {line}")
    return {k: v for k, v in out.items() if v}


def known_readings(*texts):
    known = readings()
    for file in glob.glob(os.path.join(ROOT, "assets", "**", "*.json"), recursive=True):
        learn_context(open(file, encoding="utf-8").read())
    for text in texts:
        learn_context(text)
        for base, reading in RUBY.findall(text):
            known.setdefault(base, set()).add(reading)
    return known


def grammar(level, mod, known, errors):
    lessons = []
    for ln, (title, points) in enumerate(mod.LESSONS, 1):
        items = []
        for pn, point in enumerate(points, 1):
            pattern, meaning, explain, examples = point
            pid = f"{level}g{ln}-{pn}"
            set_local(*[normalize(ex[0]) for ex in examples])
            exs = []
            for en, ex in enumerate(examples, 1):
                ja, vi = normalize(ex[0]), ex[1]
                eid = f"{pid}-{en}"
                check_ruby(ja, eid, errors)
                item = {"id": eid, "ja": ja, "vi": vi}
                if len(ex) > 2:
                    item["analysis"] = parse_analysis(ex[2], known, errors, eid)
                exs.append(item)
            if not exs or "analysis" not in exs[0]:
                errors.append(f"{pid}: câu ví dụ đầu tiên phải có phân tích")
            items.append({
                "id": pid, "pattern": add_ruby(pattern, known, errors, pid),
                "meaningVi": meaning,
                "explanationVi": add_ruby(explain, known, errors, pid),
                "examples": exs,
            })
        lessons.append({"lesson": ln, "titleVi": title, "points": items})
    return {"lessons": lessons}


def vocab(level, mod, errors):
    topics, n = [], 0
    for i, (title, words) in enumerate(mod.TOPICS, 1):
        items = []
        for word, kana, meaning, ja, vi in words:
            n += 1
            word, ja = normalize(word), normalize(ja)
            wid = f"{level}v{n:03d}"
            check_ruby(word, wid, errors)
            check_ruby(ja, wid, errors)
            if _hira(RUBY.sub(r"\2", word)).replace("　", "") != kana.replace("　", ""):
                errors.append(f"{wid}: cách đọc {kana} không khớp furigana {word}")
            try:
                hv = han_viet(word)
            except KeyError as e:
                errors.append(f"{wid}: {e}")
                hv = ""
            items.append({
                "id": wid, "word": word, "hanViet": hv, "kana": kana, "meaningVi": meaning,
                "example": {"id": f"{level}e{n:03d}", "ja": ja, "vi": vi},
            })
        topics.append({"id": f"{level}t{i:02d}", "titleVi": title, "words": items})
    return {"topics": topics}, n


def tests(level, mod, known, errors):
    out = []
    for t, test in enumerate(mod.TESTS, 1):
        tid = f"{level}-test{t}"
        passages = []
        for i, (ja, vi) in enumerate(test["passages"], 1):
            ja = normalize(ja)
            check_ruby(ja, f"{tid}-p{i}", errors)
            passages.append({"id": f"{tid}-p{i}", "ja": ja, "vi": vi})
        questions = []
        for q, item in enumerate(test["questions"], 1):
            qid = f"{tid}-q{q:02d}"
            kind, prompt, options, answer, explanation, translation = item[:6]
            prompt = normalize(prompt)
            options = options if kind == "writing" else [normalize(o) for o in options]
            set_local(prompt, *options, *[p["ja"] for p in passages])
            if kind not in SECTION:
                errors.append(f"{qid}: dạng câu hỏi lạ {kind}")
            if len(options) != 4 or len(set(options)) != 4 or not 0 <= answer < 4:
                errors.append(f"{qid}: cần 4 đáp án khác nhau, đáp án đúng 0–3")
                continue
            check_ruby(prompt, qid, errors, allow_marked=True)
            if kind != "writing":
                for o in options:
                    check_ruby(o, qid, errors)
            correct = options[answer]
            options = list(options)
            random.Random(qid).shuffle(options)
            question = {
                "id": qid, "type": kind, "section": SECTION[kind], "prompt": prompt,
                "options": options, "answer": options.index(correct),
                "explanationVi": add_ruby(explanation, known, errors, qid, mark=True),
                "translationVi": translation,
            }
            if len(item) > 6:
                question["passage"] = passages[item[6]]["id"]
            questions.append(question)
        out.append({"id": tid, "titleVi": test["titleVi"], "passages": passages,
                    "questions": questions})
    return {"tests": out}


def write(level, name, data):
    path = os.path.join(ROOT, "assets", level, f"{name}.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")


def main():
    level = sys.argv[1]
    errors = []
    mods = {}
    for name in ("grammar", "vocab", "tests"):
        file = os.path.join(os.path.dirname(__file__), f"{level}_{name}_data.py")
        if os.path.exists(file):
            mods[name] = importlib.import_module(f"{level}_{name}_data")
    # Cách đọc lấy từ toàn bộ câu có furigana của trình độ này.
    texts = [normalize(json.dumps([getattr(m, k) for m in mods.values() for k in ("LESSONS", "TOPICS", "TESTS")
                         if hasattr(m, k)], ensure_ascii=False))]
    known = known_readings(*texts)
    results = {}
    if "grammar" in mods:
        results["grammar"] = grammar(level, mods["grammar"], known, errors)
    if "vocab" in mods:
        results["vocab"], words = vocab(level, mods["vocab"], errors)
    if "tests" in mods:
        results["tests"] = tests(level, mods["tests"], known, errors)
    if errors:
        print("\n".join(errors))
        sys.exit(f"{len(errors)} lỗi")
    for name, data in results.items():
        write(level, name, data)
    g = results.get("grammar", {"lessons": []})["lessons"]
    print(f"{level}: {len(g)} bài, {sum(len(l['points']) for l in g)} mẫu ngữ pháp; "
          f"{words if 'vocab' in results else 0} từ; "
          f"{len(results.get('tests', {'tests': []})['tests'])} đề test")


if __name__ == "__main__":
    main()
