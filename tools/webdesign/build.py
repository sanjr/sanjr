"""Builds js/webdesign-data.js – COPA Trade: HTML Basic to Advanced, 70 practicals with full source code.
Each practical: n (number), lv (1 Basic 1–20, 2 Intermediate 21–45, 3 Advanced 46–70), t (title), aim,
f = [[file name, code], …], note (टीप), ex (exercise).  Usage:  python3 tools/webdesign/build.py"""
import importlib.util, json, pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]

def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.P

ALL = []
for part in ("data1", "data2", "data3", "data4", "data5"):
    ALL += load(part)
assert len(ALL) == 70, len(ALL)

out = []
for i, (title, aim, files, note, ex) in enumerate(ALL, 1):
    for name, code in files:
        if name.endswith(".html"):
            low = code.lower()
            assert low.startswith("<!doctype html>") and "</html>" in low and "<head>" in low and "<body" in low, (i, name)
    item = {"n": i, "lv": 1 if i <= 20 else 2 if i <= 45 else 3, "t": title, "aim": aim, "f": [[n, c.strip("\n")] for n, c in files]}
    if note:
        item["note"] = note
    if ex:
        item["ex"] = ex
    out.append(item)

(ROOT / "js" / "webdesign-data.js").write_text(
    "/* COPA MCQ – Web Design: HTML Basic to Advanced, 70 practicals with full source code.\n"
    "   Built by tools/webdesign/build.py – edit tools/webdesign/data*.py, then run it again. */\n"
    "window.COPA_WEBDESIGN = " + json.dumps(out, ensure_ascii=False) + ";\n", encoding="utf-8")
print(len(out), "practicals", [sum(1 for x in out if x["lv"] == k) for k in (1, 2, 3)])
