"""Social-preview (Open Graph) image settings for every page → tools/og/pages.json.
Then run:  node tools/og/build.js   (renders assets/img/og/<slug>.jpg, 1200x630)
and        python3 tools/seo/apply-seo.py   (puts each page's image into og:image / twitter:image)."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[2]
src = (ROOT / "data/questions.js").read_text(encoding="utf-8")
Q = json.loads(src[src.index("["): src.rindex("]") + 1])
MODS = ["Introduction to Computer System", "Windows OS", "Booting Process", "DOS Interface & Linux OS", "Word Processing Software",
        "Spreadsheet Application", "PowerPoint Presentation", "Database Concepts (SQL & DBMS)", "Network Communication & Concepts",
        "Web Design Concepts (HTML & CSS)", "JavaScript Introduction & Web Hosting", "Advance Excel & Power BI", "E-Commerce",
        "Cloud Computing & Software Development", "Introduction to Python"]
MOD_ICON = ["fa-desktop", "fa-brands fa-windows", "fa-power-off", "fa-brands fa-linux", "fa-file-word", "fa-table", "fa-person-chalkboard",
            "fa-database", "fa-network-wired", "fa-brands fa-html5", "fa-brands fa-js", "fa-chart-column", "fa-cart-shopping", "fa-cloud", "fa-brands fa-python"]
MOD_AC = ["#1554e0", "#0078d4", "#e5383b", "#475569", "#2b579a", "#16a34a", "#d24726", "#0ea5e9", "#7c3aed", "#ef6c3a", "#d4a017", "#10b981", "#f97316", "#3b82f6", "#ff6b1a"]
TOTAL = len(Q)
LANG = ["fa-solid fa-language", "English • हिंदी • मराठी"]
FREE = ["fa-solid fa-gift", "100% Free"]

P = []
def add(path, slug, **c):
    c.update(path=path, slug=slug); P.append(c)

add("index.html", "home", kick="ITI COPA • 2026", h="ITI COPA <em>Online Test</em>, CBT Mock Test &amp; Question Bank", hsize="long",
    sub="Practise, test yourself and learn – all in one place.", ac="#7c5cff",
    chips=[["fa-solid fa-circle-question", f"{TOTAL} MCQs"], ["fa-solid fa-layer-group", "15 Modules"], LANG], vis={"t": "home"})
add("modules.html", "modules", kick="Module-wise practice", h="All <em>15 COPA Modules</em> – MCQ Practice", sub="From computer basics to Python, with answers & explanations.",
    ac="#1554e0", chips=[["fa-solid fa-circle-question", f"{TOTAL} MCQs"], ["fa-solid fa-check-double", "Instant feedback"], LANG],
    vis={"t": "mcq", "tag": "Module 1", "n": "Q 1 / 10", "q": Q[0]["en"]["q"], "o": Q[0]["en"]["o"], "a": Q[0]["a"], "icon": "fa-layer-group"})
for n in range(1, 16):
    qs = [q for q in Q if q["m"] == n]
    q = min(qs[:8], key=lambda x: len(x["en"]["q"]) + sum(len(o) for o in x["en"]["o"]) + (200 if x.get("code") or x.get("img") else 0))
    add(f"modules/module-{n:02d}.html", f"module-{n:02d}", kick=f"COPA Module {n} • {len(qs)} MCQs", kicon="fa-solid fa-layer-group",
        h=f"<em>{MODS[n-1]}</em> – MCQ Online Test", hsize="long" if len(MODS[n-1]) > 24 else "", sub="Questions with answers & one-line explanations.",
        ac=MOD_AC[n-1], chips=[["fa-solid fa-circle-question", f"{len(qs)} questions"], ["fa-solid fa-check-double", "Answers"], LANG],
        vis={"t": "mcq", "tag": f"Module {n}", "n": f"Q {qs.index(q)+1} / {len(qs)}", "q": q["en"]["q"], "o": q["en"]["o"], "a": q["a"], "icon": MOD_ICON[n-1] if MOD_ICON[n-1].startswith("fa-brands") else MOD_ICON[n-1]})
add("exam.html", "exam", kick="Real exam practice", kicon="fa-solid fa-stopwatch", h="COPA <em>CBT Mock Test</em> 2026", hsize="xl",
    sub="Timer, question palette, mark for review & instant result.", ac="#ff6b1a",
    chips=[["fa-solid fa-clock", "Timed test"], ["fa-solid fa-chart-pie", "Pass / Fail result"], FREE], vis={"t": "exam"})
add("question-bank.html", "question-bank", kick="Complete question bank", kicon="fa-solid fa-book", h=f"<em>{TOTAL} COPA MCQs</em> with Answers",
    sub="Module-wise, searchable and printable.", ac="#16a34a", chips=[["fa-solid fa-magnifying-glass", "Search"], ["fa-solid fa-print", "Print / PDF"], LANG],
    vis={"t": "mcq", "tag": "Question Bank", "n": "Answer shown", "q": Q[30]["en"]["q"], "o": Q[30]["en"]["o"], "a": Q[30]["a"], "icon": "fa-book"})
add("study.html", "study", kick="Study material", kicon="fa-solid fa-book-open", h="ITI COPA <em>Study Material</em>", hsize="xl",
    sub="Notes, PDFs, videos, practicals, syllabus and previous papers.", ac="#0ea5e9",
    chips=[["fa-solid fa-file-pdf", "PDF notes"], ["fa-brands fa-youtube", "Videos"], ["fa-solid fa-laptop-code", "Practicals"]],
    vis={"t": "docs", "doc": "COPA Notes", "icon": "fa-book-open"})
add("trade-syllabus.html", "trade-syllabus", kick="DGT • CTS 3.0 • NSQF 3.5", kicon="fa-solid fa-scroll", h="ITI COPA <em>Trade Syllabus</em> 2025",
    sub="Learning outcomes, trade practical & trade theory.", ac="#7c3aed",
    chips=[["fa-solid fa-calendar", "1 Year"], ["fa-solid fa-list-check", "14 Learning outcomes"], ["fa-solid fa-file-pdf", "PDF"]],
    vis={"t": "docs", "doc": "COPA Syllabus", "icon": "fa-scroll", "badge": "PDF"})
add("web-design.html", "web-design", kick="70 HTML practicals", kicon="fa-brands fa-html5", h="<em>Web Design</em> – HTML Basic to Advanced",
    sub="Aim, full source code, live output and result.", ac="#ef6c3a", chips=[["fa-solid fa-code", "Full code"], ["fa-solid fa-eye", "Live output"], ["fa-solid fa-signal", "3 levels"]],
    vis={"t": "code", "file": "index.html", "fc": "#e34f26", "icon": "fa-brands fa-html5", "out": "Welcome to COPA",
         "code": '<span class="t">&lt;!DOCTYPE html&gt;</span>\n<span class="t">&lt;html&gt;</span>\n<span class="t">&lt;head&gt;</span>\n  <span class="t">&lt;title&gt;</span>My Page<span class="t">&lt;/title&gt;</span>\n<span class="t">&lt;/head&gt;</span>\n<span class="t">&lt;body&gt;</span>\n  <span class="t">&lt;h1</span> <span class="a">style</span>=<span class="s">"color:blue"</span><span class="t">&gt;</span>\n    Welcome to COPA\n  <span class="t">&lt;/h1&gt;</span>\n<span class="t">&lt;/body&gt;</span>'})
add("programs.html", "programs", kick="200 practical programs", kicon="fa-solid fa-code", h="<em>HTML, CSS, JS &amp; Python</em> Programs with Output", hsize="long",
    sub="50 programs of each – open and run any program live.", ac="#3b82f6",
    chips=[["fa-brands fa-html5", "HTML"], ["fa-brands fa-css3-alt", "CSS"], ["fa-brands fa-js", "JavaScript"], ["fa-brands fa-python", "Python"]],
    vis={"t": "code", "file": "main.py", "fc": "#3776ab", "icon": "fa-brands fa-python", "out": "Total = 15",
         "code": '<span class="c"># Sum of a list</span>\n<span class="k">def</span> <span class="a">total</span>(nums):\n    s = <span class="s">0</span>\n    <span class="k">for</span> n <span class="k">in</span> nums:\n        s += n\n    <span class="k">return</span> s\n\nprint(<span class="s">"Total ="</span>, total([<span class="s">1</span>,<span class="s">2</span>,<span class="s">3</span>,<span class="s">4</span>,<span class="s">5</span>]))'})
add("excel-lab.html", "excel-lab", kick="Live Excel formula lab", kicon="fa-solid fa-table", h="<em>MS Excel Formulas</em> with Live Examples", sub="49 formulas • meaning in your language • exercises.",
    ac="#16a34a", chips=[["fa-solid fa-calculator", "49 formulas"], ["fa-solid fa-pen", "Exercises"], LANG], vis={"t": "excel"})
add("theory-notes.html", "theory-notes", kick="Chapter-wise notes", kicon="fa-solid fa-book-open", h="COPA <em>Theory Notes</em>", hsize="xl", sub="Easy notes for every COPA module.",
    ac="#2b579a", chips=[["fa-solid fa-layer-group", "15 Modules"], LANG], vis={"t": "docs", "doc": "Theory Notes", "icon": "fa-book-open"})
add("practicals.html", "practicals", kick="Practicals & assignments", kicon="fa-solid fa-flask", h="COPA <em>Practical List</em> &amp; Assignments",
    sub="Ready programs you can run and edit online.", ac="#0ea5e9", chips=[["fa-brands fa-html5", "HTML"], ["fa-brands fa-js", "JavaScript"], ["fa-brands fa-python", "Python"]],
    vis={"t": "code", "file": "script.js", "fc": "#d4a017", "icon": "fa-brands fa-js", "out": "Grade: A",
         "code": '<span class="k">let</span> marks = <span class="s">82</span>;\n<span class="k">let</span> grade;\n<span class="k">if</span> (marks >= <span class="s">75</span>) {\n  grade = <span class="s">"A"</span>;\n} <span class="k">else</span> {\n  grade = <span class="s">"B"</span>;\n}\nconsole.<span class="a">log</span>(<span class="s">"Grade: "</span> + grade);'})
add("pdf-materials.html", "pdf-materials", kick="Free download", kicon="fa-solid fa-file-pdf", h="COPA <em>Notes PDF</em> Download", hsize="xl", sub="Module-wise study material for all COPA trainees.",
    ac="#ef4444", chips=[["fa-solid fa-download", "Download"], FREE], vis={"t": "docs", "doc": "COPA Notes", "icon": "fa-file-pdf", "badge": "PDF"})
add("video-tutorials.html", "video-tutorials", kick="Video lessons", kicon="fa-brands fa-youtube", h="COPA <em>Video Tutorials</em>", hsize="xl", sub="Watch and learn module-wise.",
    ac="#ef4444", chips=[["fa-solid fa-play", "Easy videos"], ["fa-solid fa-layer-group", "Module-wise"], FREE],
    vis={"t": "video", "vt": "MS Excel – VLOOKUP explained", "vs": "COPA Module 12 • Video lesson"})
add("quick-reference.html", "quick-reference", kick="Quick reference", kicon="fa-solid fa-keyboard", h="Computer <em>Shortcut Keys</em>, DOS &amp; Linux Commands", hsize="long",
    sub="Windows, Word, Excel, PowerPoint & more.", ac="#475569", chips=[["fa-brands fa-windows", "Windows"], ["fa-brands fa-linux", "Linux"], ["fa-solid fa-terminal", "DOS"]],
    vis={"t": "code", "file": "terminal", "fc": "#475569", "icon": "fa-solid fa-terminal", "out": "Ctrl + C  →  Copy",
         "code": '<span class="c"># DOS</span>\n<span class="k">C:\\&gt;</span> dir\n<span class="k">C:\\&gt;</span> md COPA\n<span class="c"># Linux</span>\n<span class="k">$</span> ls -l\n<span class="k">$</span> mkdir copa\n<span class="k">$</span> pwd'})
add("previous-papers.html", "previous-papers", kick="Exam papers", kicon="fa-solid fa-file-lines", h="COPA <em>Previous Year</em> Question Papers", sub="Practise real old papers before your CBT exam.",
    ac="#f97316", chips=[["fa-solid fa-download", "Download"], ["fa-solid fa-trophy", "Exam ready"]], vis={"t": "docs", "doc": "Question Paper", "icon": "fa-file-lines", "badge": "2025"})
add("es.html", "es", kick="Employability Skills • All trades", kicon="fa-solid fa-user-tie", h="<em>Employability Skills</em> – Notes, MCQ &amp; CBT", hsize="long",
    sub="12 topics with notes, videos, practice and mock test.", ac="#0d9488", chips=[["fa-solid fa-list", "12 topics"], ["fa-solid fa-laptop", "CBT test"], LANG],
    vis={"t": "mcq", "tag": "ES • Communication", "n": "Practice", "q": "Which of these is an example of non-verbal communication?",
         "o": ["Writing an e-mail", "Body language", "Phone call", "Reading a letter"], "a": 1, "icon": "fa-user-tie"})
add("typing-lab.html", "typing-lab", kick="Typing lab", kicon="fa-solid fa-keyboard", h="<em>Typing Test</em> – English &amp; Marathi", sub="Key trainer, speed test, race & balloon game.",
    ac="#7c5cff", chips=[["fa-solid fa-gauge-high", "WPM & accuracy"], ["fa-solid fa-signal", "Easy • Medium • Hard"]], vis={"t": "typing"})
add("live-practice.html", "live-practice", kick="Online code editor", kicon="fa-solid fa-laptop-code", h="<em>Live Practice</em> – HTML, CSS, JS &amp; Python", hsize="long",
    sub="Write code, see the output instantly and save it.", ac="#22c55e", chips=[["fa-solid fa-bolt", "Live output"], ["fa-solid fa-lightbulb", "Code hints"], FREE],
    vis={"t": "code", "file": "index.html  •  live", "fc": "#22c55e", "icon": "fa-solid fa-play", "out": "Hello COPA  [Click]",
         "code": '<span class="t">&lt;h1&gt;</span>Hello COPA<span class="t">&lt;/h1&gt;</span>\n<span class="t">&lt;button</span> <span class="a">onclick</span>=<span class="s">"hi()"</span><span class="t">&gt;</span>\n  Click\n<span class="t">&lt;/button&gt;</span>\n<span class="t">&lt;script&gt;</span>\n<span class="k">function</span> hi() {\n  alert(<span class="s">"PASS"</span>);\n}\n<span class="t">&lt;/script&gt;</span>'})
add("app.html", "app", kick="Mobile app", kicon="fa-solid fa-mobile-screen-button", h="Get the <em>COPA MCQ App</em>", hsize="xl", sub="Android APK and iPhone – practise anywhere.",
    ac="#3ddc84", ac2="#3ddc84", chips=[["fa-solid fa-feather", "Only 130 KB"], FREE, LANG], vis={"t": "phone"})
add("reviews.html", "reviews", kick="Student reviews", kicon="fa-solid fa-star", h="What <em>COPA Trainees</em> Say", hsize="xl", sub="Honest ratings and reviews from ITI students.",
    ac="#f59e0b", chips=[["fa-solid fa-star", "Star ratings"], ["fa-brands fa-google", "Google sign-in"]], vis={"t": "stars"})
add("about.html", "about", kick="About us", kicon="fa-solid fa-circle-info", h="Free Learning for <em>ITI COPA</em> Trainees", sub="By Sanjay Rathod (Craft Instructor – COPA).",
    ac="#7c5cff", chips=[["fa-solid fa-circle-question", f"{TOTAL} MCQs"], ["fa-solid fa-laptop", "CBT tests"], LANG], vis={"t": "icon", "icon": "fa-solid fa-graduation-cap"})
add("privacy.html", "privacy", kick="Privacy policy", kicon="fa-solid fa-shield-halved", h="Your <em>Privacy</em> at COPA MCQ", sub="What we store and how we use it.",
    ac="#0ea5e9", chips=[["fa-solid fa-lock", "Safe & simple"]], vis={"t": "icon", "icon": "fa-solid fa-shield-halved"})
add("terms.html", "terms", kick="Terms & conditions", kicon="fa-solid fa-file-contract", h="<em>Terms</em> &amp; Conditions", hsize="xl", sub="Rules for using the COPA MCQ website.",
    ac="#475569", chips=[["fa-solid fa-scale-balanced", "Fair use"]], vis={"t": "icon", "icon": "fa-solid fa-file-contract"})

(pathlib.Path(__file__).parent / "pages.json").write_text(json.dumps(P, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(P), "pages")
