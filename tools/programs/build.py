"""Builds js/programs-data.js – 200 practical programs (50 HTML, 50 CSS, 50 JavaScript, 50 Python).
Python programs are really run here (with the given input) so the stored output is exact.
Usage:  python3 tools/programs/build.py"""
import importlib.util, json, pathlib, re, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]

def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.P

# input() that echoes the typed value like a real terminal
ECHO = ("import builtins, sys\n"
        "def _inp(p=''):\n"
        "    print(p, end='')\n"
        "    v = sys.stdin.readline().rstrip('\\n')\n"
        "    print(v)\n"
        "    return v\n"
        "builtins.input = _inp\n")

def run_py(code, stdin):
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run([sys.executable, "-I", "-c", ECHO + code], input=stdin, capture_output=True, text=True, cwd=tmp, timeout=20)
    if r.returncode:
        raise SystemExit("Python program failed:\n" + code + "\n" + r.stderr)
    return r.stdout.rstrip("\n")

def full_doc(title, html, css, js):
    """Every web program is ONE complete HTML file: CSS inside <style>, JavaScript inside <script>."""
    ind = lambda code: "\n".join(("  " + l) if l.strip() else "" for l in code.strip("\n").split("\n"))
    if "<html" in html.lower():                       # already a full document
        if css:
            html = re.sub(r"</head>", "<style>\n" + ind(css) + "\n</style>\n</head>", html, count=1, flags=re.I)
        if js:
            html = re.sub(r"</body>", "<script>\n" + ind(js) + "\n</script>\n</body>", html, count=1, flags=re.I)
        return html
    head = ["<!DOCTYPE html>", "<html>", "<head>", '<meta charset="UTF-8">', "<title>" + title.replace("&", "&amp;").replace("<", "&lt;") + "</title>"]
    if css:
        head += ["<style>", ind(css), "</style>"]
    blocks = "h[1-6]|p|ol|ul|table|div|section|dl|form|details|figure|fieldset|nav|header|main|aside|article|footer|pre|blockquote"
    body = re.sub(r"(</(?:%s)>)(?=<)" % blocks, r"\1\n", html.strip())     # one block per line
    doc = head + ["</head>", "<body>", body]
    if js:
        doc += ["<script>", ind(js), "</script>"]
    return "\n".join(doc + ["</body>", "</html>"])

out = []
for lang, prefix in (("html", "h"), ("css", "c"), ("js", "j")):
    for i, (lv, title, desc, html, css, js) in enumerate(load("p_" + lang), 1):
        out.append({"id": prefix + str(i), "l": lang, "lv": lv, "t": title, "d": desc, "html": full_doc(title, html, css, js)})
for i, (lv, title, desc, code, stdin) in enumerate(load("p_py"), 1):
    item = {"id": "p" + str(i), "l": "py", "lv": lv, "t": title, "d": desc, "py": code, "out": run_py(code, stdin)}
    if stdin:
        item["in"] = stdin
    out.append(item)

counts = {}
for p in out:
    counts[p["l"]] = counts.get(p["l"], 0) + 1
(ROOT / "js" / "programs-data.js").write_text(
    "/* COPA MCQ – Practical Programs Library: 50 HTML, 50 CSS, 50 JavaScript and 50 Python programs (basic → advanced).\n"
    "   lv: 1 = Basic, 2 = Intermediate, 3 = Advanced.  Python \"out\" is the real output of the program with input \"in\".\n"
    "   Built by tools/programs/build.py – edit the files in tools/programs/, then run it again. */\n"
    "window.COPA_PROGRAMS = " + json.dumps(out, ensure_ascii=False, indent=0) + ";\n", encoding="utf-8")
print(counts, "total", len(out))
