(function () {
  var t = TK.t, slug = TK.param("slug");
  var SUBJ_ICO = [[/इतिहास|history/i, "🏰"], [/भूगोल|geograph/i, "🌍"], [/अर्थ|econom/i, "💹"], [/चालू|current/i, "📰"], [/राज्यशास्त्र|polit|polity/i, "⚖️"],
    [/विज्ञान|science/i, "🔬"], [/अंकगणित|arith|math/i, "➗"], [/बुद्धिमापन|reason|intellig/i, "🧩"], [/PYQ|मागील|previous/i, "📜"], [/संभाव्य|probable/i, "🎯"], [/नवीन|latest/i, "🆕"], [/सामान्य ज्ञान|static gk/i, "🏆"], [/उजळणी|revision/i, "⚡"]];
  function subjIco(name) { for (var i = 0; i < SUBJ_ICO.length; i++) if (SUBJ_ICO[i][0].test(name)) return SUBJ_ICO[i][1]; return "📝"; }
  // Very small markdown: ## headings, - lists, | tables, **bold**
  function mdLite(src) {
    var out = [], list = false, table = false;
    String(src || "").split("\n").forEach(function (raw) {
      var line = raw.trim(), esc = TK.esc(line).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
      if (list && !/^- /.test(line)) { out.push("</ul>"); list = false; }
      if (table && !/^\|/.test(line)) { out.push("</table></div>"); table = false; }
      if (/^### /.test(line)) out.push("<h4>" + esc.slice(4) + "</h4>");
      else if (/^## /.test(line)) out.push("<h3>" + esc.slice(3) + "</h3>");
      else if (/^- /.test(line)) { if (!list) { out.push("<ul>"); list = true; } out.push("<li>" + esc.slice(2) + "</li>"); }
      else if (/^\|/.test(line)) {
        if (/^\|[\s|:-]+\|$/.test(line)) return;
        if (!table) { out.push('<div class="table-wrap"><table class="table syl-table">'); table = true; }
        out.push("<tr>" + esc.replace(/^\||\|$/g, "").split("|").map(function (c) { return "<td>" + c.trim() + "</td>"; }).join("") + "</tr>");
      } else if (line) out.push("<p>" + esc + "</p>");
    });
    if (list) out.push("</ul>"); if (table) out.push("</table></div>");
    return out.join("");
  }
  function C_SITE() { return (TK.C && TK.C.SITE_NAME) || "TestKida"; }
  var data;

  // Course content in tabs: syllabus, notes by subject, and one tab per test group ("Group / Subject" sections)
  // ---- Cards: every subject / group and every set is its own small card ----
  var GC_N = 8;
  function setNo(title, i) { var m = String(title).match(/(\d+)\s*(\(|$)/) || String(title).match(/(\d+)/); return m ? m[1] : String(i + 1); }
  function newTag(cls) { return '<em class="nw-b' + (cls ? " " + cls : "") + '">🆕 ' + t("nw.badge") + "</em>"; }
  function myOf(x) { return (data.my && data.my[x.id]) || null; }
  function maxOf(x) { return Number(x.n_q) * Number(x.marks_per_q || 1); }
  // segments for a progress strip: solved (green), ready (blue), coming soon (grey)
  function segs(items) {
    return '<span class="gc-seg">' + items.map(function (it) {
      var m = it.ready && myOf(it.x);
      return "<i" + (!it.ready ? ' class="s"' : m && m.n ? ' class="d"' : m && m.open ? ' class="o"' : "") + "></i>";
    }).join("") + "</span>";
  }
  // "संभाव्य प्रश्नसंच 1 (100 प्रश्न)" -> "संभाव्य प्रश्नसंच 1" (the count is already on the card)
  function shortTitle(s) { return String(s).replace(/\s*\(\s*\d+\s*(प्रश्न|questions?|qs)\s*\)\s*$/i, ""); }
  function setCard(it, i, k) {
    var x = it.x, c = " gc-c" + (i % GC_N), no = it.no || setNo(x.title, i);
    if (!it.ready) {
      return '<div class="gc gc-set is-soon' + c + '"><div class="gc-top"><span class="gc-ico gc-no">' + TK.esc(no) + '</span><div class="gc-tx"><small>' + t("gc.set") + " " + TK.esc(no) +
        "</small><b>" + TK.esc(shortTitle(x.title)) + '</b></div></div><div class="gc-mid"><span class="gc-dot s"></span><span>⏳ ' + t("pd.soon") + "</span></div>" +
        '<div class="gc-foot"><span class="gc-seg"><i class="s"></i><i class="s"></i><i class="s"></i></span></div></div>';
    }
    var m = myOf(x), mx = maxOf(x), href = "test.html?id=" + x.id;
    var meta = [t("gc.qs", { n: x.n_q })];
    if (Number(x.duration_min) > 0) meta.push(t("gc.min", { n: x.duration_min }));
    var st = !data.logged_in || !x.unlocked ? "" : m && m.n ? '<span class="gc-dot d"></span><span>' + t("gc.done", { s: TK.num(Math.max(0, m.best || 0)), m: TK.num(mx) }) + "</span>"
      : m && m.open ? '<span class="gc-dot o"></span><span>' + t("gc.open") + "</span>" : '<span class="gc-dot n"></span><span>' + t("gc.new") + "</span>";
    var plain = !st;
    if (plain) st = '<span class="gc-dot n"></span><span>' + t("gc.marks", { n: TK.num(mx) }) + (Number(x.negative_marks) ? " · " + t("gc.neg", { n: TK.num(x.negative_marks) }) : "") + "</span>";
    var pct = m && m.n && mx > 0 ? Math.max(0, Math.min(100, Math.round((m.best || 0) / mx * 100))) : 0;
    var btn = x.unlocked ? '<a href="' + href + '" class="btn btn-primary btn-sm" data-main>' + (m && m.open ? t("gc.cont") : m && m.n ? t("gc.retry") : t("common.start")) + " →</a>" : lockTag();
    return '<div class="gc gc-set' + c + (x.unlocked ? "" : " is-locked") + (m && m.n ? " is-done" : "") + '"' + (x.unlocked ? ' data-go="' + href + '"' : "") + ">" +
      '<div class="gc-top"><span class="gc-ico gc-no">' + TK.esc(no) + '</span><div class="gc-tx"><small>' + meta.join(" | ") + "</small><b>" + TK.esc(shortTitle(x.title)) + (x.is_new ? " " + newTag() : "") + "</b></div>" +
      ((x.is_free && TK.free || x.sample) && k.price > 0 && !data.access ? '<em class="gc-free">🎁 ' + t("common.free") + "</em>" : "") + "</div>" +
      '<div class="gc-mid">' + st + "</div>" +
      '<div class="gc-foot' + (plain ? " gc-solo" : "") + '">' + (plain ? "" : '<div class="gc-f1"><small>' + (m && m.n ? t("gc.progress") : t("gc.marks", { n: TK.num(mx) })) + "</small>" +
      (m && m.n ? '<span class="gc-bar"><i style="width:' + pct + '%"></i></span>' : Number(x.negative_marks) ? "<small>" + t("gc.neg", { n: TK.num(x.negative_marks) }) + "</small>" : "") +
      "</div>") + btn + "</div></div>";
  }
  function noteCard(n, i, k) {
    var href = "note.html?id=" + n.id;
    return '<div class="gc gc-set gc-note gc-c' + (i % GC_N) + (n.unlocked ? "" : " is-locked") + '"' + (n.unlocked ? ' data-go="' + href + '"' : "") + ">" +
      '<div class="gc-top"><span class="gc-ico">📘</span><div class="gc-tx"><small>' + t("gc.notes") + " " + (i + 1) + "</small><b>" + TK.esc(n.title) + (n.is_new ? " " + newTag() : "") + "</b></div>" +
      ((n.is_free && TK.free || n.sample) && k.price > 0 && !data.access ? '<em class="gc-free">🎁 ' + t("common.free") + "</em>" : "") + "</div>" +
      '<div class="gc-foot"><div class="gc-f1"></div>' + (n.unlocked ? '<a href="' + href + '" class="btn btn-outline btn-sm" data-main>' + t("common.read") + " →</a>" : lockTag()) + "</div></div>";
  }
  // a subject (or PYQ group) card that opens its own list of sets
  function groupCard(name, items, href, i, isNotes, top) {
    var ready = items.filter(function (it) { return it.ready; }), done = ready.filter(function (it) { var m = myOf(it.x); return m && m.n; }).length;
    var nq = ready.reduce(function (a, it) { return a + Number(it.x.n_q || 0); }, 0), meta = [];
    if (isNotes) meta.push(t("common.notes", { n: items.length }));
    else { meta.push(t("gc.sets", { n: items.length })); if (nq) meta.push(t("gc.qs", { n: nq.toLocaleString("en-IN") })); }
    var all = ready.length === items.length;
    var mid = isNotes ? '<span class="gc-dot d"></span><span>' + t("gc.readAll") + "</span>"
      : '<span class="gc-dot ' + (all ? "d" : "a") + '"></span><span>' + (all ? t("gc.allReady") : t("pd.setsReady", { r: ready.length, n: items.length })) + "</span>";
    var foot = isNotes ? '<div class="gc-f1"><small>' + t("gc.notes") + "</small><b>" + items.length + "</b></div>"
      : '<div class="gc-f1"><small>' + t("gc.progress") + "</small>" + segs(items) + '</div><div class="gc-f2"><small>' + t("gc.solved") + "</small><b>" + done + "/" + ready.length + "</b></div>";
    var smp = data.access ? 0 : items.filter(function (it) { return it.ready && it.x.sample || (isNotes && it.sample); }).length;
    var nw = items.some(function (it) { return isNotes ? it.is_new : it.ready && it.x.is_new; });
    return '<a class="gc gc-grp gc-c' + (i % GC_N) + (smp ? " has-sample" : "") + '" href="' + href + '">' + (smp ? '<em class="gc-smp">🎁 ' + t("sm.freeN", { n: smp }) + "</em>" : nw ? newTag("gc-nw") : "") + '<div class="gc-top"><span class="gc-ico">' + (subjIco(name) === "📝" && top ? subjIco(top) : subjIco(name)) + '</span><div class="gc-tx"><small>' +
      meta.join(" | ") + "</small><b>" + TK.esc(name) + '</b></div><span class="gc-arr" aria-hidden="true">›</span></div><div class="gc-mid">' + mid + '</div><div class="gc-foot">' + foot + "</div></a>";
  }
  // inside a subject: a back link and the other subjects as small chips
  function subNav(base, names, cur) {
    return '<nav class="gc-subnav"><a href="' + base + '" class="gc-all">← ' + t("gc.allSubj") + "</a>" + names.map(function (n) {
      return '<a href="' + base + "&sub=" + encodeURIComponent(n) + '"' + (n === cur ? ' class="on" aria-current="page"' : "") + ">" + subjIco(n) + " " + TK.esc(n) + "</a>";
    }).join("") + "</nav>";
  }

  function tabs(k) {
    var groups = {}, order = [], sub = TK.param("sub");
    function add(top, sb, it) {
      if (!groups[top]) { groups[top] = { subs: {}, subOrder: [] }; order.push(top); }
      var g = groups[top];
      if (!g.subs[sb]) { g.subs[sb] = []; g.subOrder.push(sb); }
      g.subs[sb].push(it);
    }
    function split(sec) { var p = String(sec || t("pd.tabPractice")).split(" / "); return [p[0].trim(), (p[1] || "").trim()]; }
    // ready and coming-soon sets together, in the order the admin set (so subjects follow the syllabus)
    data.tests.map(function (x) { return { x: x, ready: true }; }).concat((data.coming || []).map(function (x) { return { x: x, ready: false }; }))
      .sort(function (a, b) { return (a.x.sort || 0) - (b.x.sort || 0); })
      .forEach(function (it) { var p = split(it.x.section); add(p[0], p[1], it); });
    var noteSubs = {}, noteOrder = [];
    data.notes.forEach(function (n) {
      var sec = n.section || t("pd.tabNotesOther");
      if (!noteSubs[sec]) { noteSubs[sec] = []; noteOrder.push(sec); }
      noteSubs[sec].push(n);
    });
    // one block of content per section, keyed like the server's sections (package.html?slug=…&sec=key)
    var panes = {}, secs = data.sections || [];
    function keyOf(kind, top) { for (var i = 0; i < secs.length; i++) if (secs[i].kind === kind && (kind !== "tests" || secs[i].top === top)) return secs[i].key; return null; }
    function base(key) { return "package.html?slug=" + encodeURIComponent(data.package.slug) + "&sec=" + encodeURIComponent(key); }
    if (k.syllabus && keyOf("syllabus")) panes[keyOf("syllabus")] = '<div class="card pad prose syl">' + mdLite(k.syllabus) + "</div>";
    var nk = keyOf("notes");
    if (noteOrder.length && nk) {
      if (sub && noteSubs[sub]) panes[nk] = subNav(base(nk), noteOrder, sub) + '<div class="gc-grid">' + noteSubs[sub].map(function (n, i) { return noteCard(n, i, k); }).join("") + "</div>";
      else if (noteOrder.length === 1) panes[nk] = '<div class="gc-grid">' + noteSubs[noteOrder[0]].map(function (n, i) { return noteCard(n, i, k); }).join("") + "</div>";
      else panes[nk] = '<div class="gc-grid">' + noteOrder.map(function (sec, i) {
        return groupCard(sec, noteSubs[sec], base(nk) + "&sub=" + encodeURIComponent(sec), i, true);
      }).join("") + "</div>";
    }
    order.forEach(function (top) {
      var g = groups[top], key = keyOf("tests", top), named = g.subOrder.filter(function (x) { return x; });
      if (!key) return;
      function sets(list) {
        // number tiles: the set's own number, or 1, 2, 3 … when those numbers would repeat (e.g. "Paper 2" of two years)
        var nos = list.map(function (it, i) { return setNo(it.x.title, i); });
        var dup = nos.some(function (n, i) { return nos.indexOf(n) !== i; });
        return '<div class="gc-grid">' + list.map(function (it, i) { if (dup) it.no = String(i + 1); return setCard(it, i, k); }).join("") + "</div>";
      }
      if (sub && g.subs[sub]) panes[key] = subNav(base(key), named, sub) + sets(g.subs[sub]);
      else if (g.subOrder.length === 1) panes[key] = sets(g.subs[g.subOrder[0]]);
      else panes[key] = '<div class="gc-grid">' + g.subOrder.map(function (sb, i) {
        return sb ? groupCard(sb, g.subs[sb], base(key) + "&sub=" + encodeURIComponent(sb), i, false, top) : "";
      }).join("") + "</div>" + (g.subs[""] ? sets(g.subs[""]) : "");
    });
    return panes;
  }

  // Tests with no section of their own are the OMR practice papers: shown as "OMR Based Test"
  function isOmrSec(x) { return x.kind === "tests" && (x.key === "practice" || /omr/i.test(x.label || "")); }
  function secLabel(x) { return x.kind === "syllabus" ? t("pd.tabSyllabus") : x.kind === "notes" ? t("pd.tabNotes") : isOmrSec(x) ? "OMR Based Test" : x.label; }
  function secHref(x) { return "package.html?slug=" + encodeURIComponent(data.package.slug) + (x ? "&sec=" + encodeURIComponent(x.key) : ""); }
  function secDesc(x) {
    var key = "sec.d." + (x.kind === "tests" ? x.key.replace(/-\d+$/, "") : x.kind), s = t(key, { n: x.n_notes, s: x.n_subjects });
    if (isOmrSec(x)) return { en: "Real exam style: mark answers on an OMR sheet – timer, result and explanations.", hi: "असली परीक्षा जैसा: OMR शीट पर उत्तर भरें – टाइमर, परिणाम व स्पष्टीकरण।" }[TK.lang] || "प्रत्यक्ष परीक्षेप्रमाणे OMR उत्तरपत्रिकेवर उत्तरे भरा – टायमर, निकाल व स्पष्टीकरण.";
    return s === key ? "" : s;
  }
  function secStats(x) {
    var c = [];
    if (x.kind === "syllabus") c.push(t("sec.pattern"));
    if (x.kind === "notes") { c.push(t("sec.notesN", { n: x.n_notes })); c.push(t("sec.subjectsN", { n: x.n_subjects })); }
    if (x.kind === "tests") {
      if (x.n_ready) c.push(t("sec.setsN", { n: x.n_ready }));
      if (x.n_q) c.push(t("sec.qsN", { n: Number(x.n_q).toLocaleString("en-IN") }));
      if (x.n_total > x.n_ready) c.push("⏳ " + t("sec.soonN", { n: x.n_total - x.n_ready }));
    }
    return c.map(function (v) { return "<span>" + v + "</span>"; }).join("");
  }
  // ---- "नवीन सराव संच": the newest sets, shown as a highlighted block at the top of the course page ----
  function latestSec() { return (data.sections || []).filter(function (x) { return x.kind === "tests" && x.key.replace(/-\d+$/, "") === "latest-sets"; })[0] || null; }
  function latestTests(sec) {
    return data.tests.filter(function (x) { return String(x.section || "").split(" / ")[0].trim() === sec.top; })
      .sort(function (a, b) { return (a.sort || 0) - (b.sort || 0); });
  }
  function studyHref(sec, id) {
    return "study.html?slug=" + encodeURIComponent(data.package.slug) + "&view=qb&subject=" + encodeURIComponent(sec.top) + (id ? "&set=" + id : "");
  }
  function ltFacts(list) {
    var x = list[0] || {}, q = Number(x.n_q) || 0, m = Number(x.duration_min) || 0, neg = Number(x.negative_marks) || 0;
    var c = [["📝", t("lt.sets", { n: list.length }) + " · " + t("lt.qs", { n: TK.int(list.reduce(function (a, y) { return a + Number(y.n_q || 0); }, 0)) })]];
    if (q) c.push(["🎯", t("lt.perSet", { q: q })]);
    if (m) c.push(["⏱", t("gc.min", { n: m })]);
    if (neg) c.push(["➖", t("gc.neg", { n: TK.num(neg) })]);
    c.push(["💡", t("lt.steps")]);
    return c;
  }
  function latestHero() {
    var sec = latestSec(); if (!sec) return "";
    var list = latestTests(sec); if (!list.length) return "";
    var acc = !!data.access;
    var tiles = list.map(function (x, i) {
      var m = myOf(x), mx = maxOf(x), no = setNo(x.title, i), href = x.unlocked ? "test.html?id=" + x.id : secHref(sec);
      var st = !x.unlocked ? t("common.locked") : m && m.n ? "✅ " + TK.num(Math.max(0, m.best || 0)) + "/" + TK.num(mx) : m && m.open ? "⏯ " + t("gc.cont") : "▶ " + t("lt.go");
      return '<a class="lt-tile' + (m && m.n ? " done" : "") + (x.unlocked ? "" : " lk") + '" href="' + href + '" style="--i:' + i + '"><small>' + t("gc.set") + '</small><b>' + TK.esc(no) + "</b><span>" + st + "</span></a>";
    }).join("");
    return '<section class="lt-hero" aria-labelledby="lt-h"><span class="lt-orb o1" aria-hidden="true"></span><span class="lt-orb o2" aria-hidden="true"></span>' +
      '<div class="lt-head"><span class="lt-pill"><i aria-hidden="true"></i>🆕 ' + t("lt.pill") + "</span>" +
      '<h2 id="lt-h">' + TK.esc(sec.label) + "</h2><p>" + t("lt.lead") + "</p>" +
      '<div class="lt-chips">' + ltFacts(list).map(function (c) { return "<span>" + c[0] + " " + c[1] + "</span>"; }).join("") + "</div></div>" +
      '<div class="lt-tiles">' + tiles + "</div>" +
      '<div class="lt-acts"><a class="btn lt-go" href="' + secHref(sec) + '">' + t("lt.open") + " →</a>" +
      (acc ? '<a class="btn lt-study" href="' + studyHref(sec) + '">📖 ' + t("lt.study") + "</a>" : canBuy() ? '<button type="button" class="btn lt-study" data-buy>🔓 ' + t("pd.allInOneBtn") + " – " + TK.rupees(data.package.price) + "</button>" : "") +
      "</div></section>";
  }
  // on the section's own page: what every set holds, the 8 subjects, and study mode
  function latestInfo(sec) {
    var list = latestTests(sec); if (!list.length) return "";
    var subs = ["इतिहास", "भूगोल", "अर्थव्यवस्था", "राज्यशास्त्र", "चालू घडामोडी", "सामान्य विज्ञान", "अंकगणित", "बुद्धिमापन"];
    return '<div class="lt-info"><div class="lt-ig">' + ltFacts(list).map(function (c) { return '<div><span aria-hidden="true">' + c[0] + "</span><b>" + c[1] + "</b></div>"; }).join("") + "</div>" +
      '<div class="lt-subs"><small>' + t("lt.subjects") + "</small>" + subs.map(function (s) { return "<span>" + subjIco(s) + " " + s + "</span>"; }).join("") + "</div>" +
      '<ol class="lt-how"><li>' + t("lt.how1") + "</li><li>" + t("lt.how2") + "</li><li>" + t("lt.how3") + "</li></ol>" +
      (data.access ? '<a class="btn btn-soft btn-sm lt-studyb" href="' + studyHref(sec) + '">📖 ' + t("lt.studyAll") + "</a>" : "") + "</div>";
  }
  // The course's sections as colour cards (same design as the dashboard Quick Actions); each opens its own page
  function secCards() {
    var k = data.package, acc = !!data.access, buy = canBuy();
    var cls = { syllabus: "k2", notes: "k3", "free-test": "k1", "subject-tests": "k4", pyq: "k5", "probable-sets": "k6", "latest-sets": "k9" };
    var notesN = 0, probN = 0;
    var cards = data.sections.map(function (x) {
      var key = x.kind === "tests" ? x.key.replace(/-\d+$/, "") : x.kind, chips = [];
      if (x.kind === "notes") { notesN = x.n_notes; chips.push(t("sec.subjectsN", { n: x.n_subjects }), t("sec.notesN", { n: x.n_notes })); }
      if (x.kind === "tests") {
        if (x.n_ready) chips.push(t("sec.setsN", { n: x.n_ready }));
        if (x.n_q) chips.push(t("sec.qsN", { n: Number(x.n_q).toLocaleString("en-IN") }));
        if (x.n_total > x.n_ready) chips.push("⏳ " + t("sec.soonN", { n: x.n_total - x.n_ready }));
        if (key === "probable-sets") probN = x.n_ready;
      }
      var free = x.free || x.kind === "syllabus", smp = !acc && !free ? Number(x.n_sample) || 0 : 0;
      var nw = x.kind === "notes" ? data.notes.some(function (n) { return n.is_new; })
        : x.kind === "tests" && data.tests.some(function (y) { return y.is_new && String(y.section || t("pd.tabPractice")).split(" / ")[0].trim() === x.top; });
      return TK.qkCard({ cls: (cls[key] || "k8") + (smp ? " has-sample" : ""), href: secHref(x), ico: x.icon, title: TK.esc(secLabel(x)) + (key === "latest-sets" || nw ? " " + newTag() : ""), desc: secDesc(x) || (x.kind === "syllabus" ? t("sec.pattern") : ""), chips: chips,
        badge: (free ? '<em class="qk-b free">' + t("dz.sFree") + "</em>" : smp ? '<em class="qk-b free">🎁 ' + t("sm.freeN", { n: smp }) + "</em>" : ""),
        locked: !free && !acc && !smp, cta: free ? t(x.free ? "dz.cFree" : "dz.cView") : smp ? "🎁 " + t(x.kind === "notes" ? "sm.ctaNote" : "sm.ctaSet", { n: smp }) : t("sec.open"),
        bar: x.kind === "tests" && x.n_total > x.n_ready ? Math.round(x.n_ready / x.n_total * 100) : 0 });
    });
    cards.push(TK.qkCard({ cls: "k7", href: "contact.html", ico: "💬", title: t("dz.qa3"), desc: t("dz.sDoubt"), chips: [], cta: t("dz.cAsk") }));
    if (buy) cards.push(TK.qkCard({ cls: "qk-buy", href: secHref() + "&buy=1", ico: "🔓", title: t("dz.qUnlock"), desc: t("dz.d8"), chips: [TK.rupees(k.price)], cta: t("dz.cUnlock") }));
    return '<section class="sec-hub"><div class="sec-hub-head"><h2>' + t("sec.parts") + "</h2><p>" + t("sec.partsLead") + '</p></div><div class="qk-grid qk-auto">' +
      cards.join("") + "</div>" + (buy ? TK.qkStrip(k, data.n_questions, notesN, probN, secHref() + "&buy=1") : "") + "</section>";
  }
  // Small links to the other sections, at the top of a section page
  function secNav(cur) {
    return '<nav class="sec-nav" aria-label="' + TK.esc(t("sec.parts")) + '"><a href="' + secHref() + '" class="sn-all">▦ ' + t("sec.all") + "</a>" +
      data.sections.map(function (x) {
        return '<a href="' + secHref(x) + '"' + (x.key === cur.key ? ' class="on" aria-current="page"' : "") + ">" + x.icon + " " + TK.esc(secLabel(x)) + "</a>";
      }).join("") + "</nav>";
  }

  // A locked test or note: a button that opens the payment straight away (not just a "Locked" label)
  function canBuy() { var k = data.package; return k.price > 0 && !data.access && TK.nativeApp !== "ios"; }
  function lockTag() {
    if (!canBuy()) return '<span class="badge">' + t("common.locked") + "</span>";
    return '<button type="button" class="lock-buy" data-buy>' + t("pd.unlockFor") + "</button>";
  }
  // One price for the whole course, said once above the lists (so nobody thinks each test costs that much)
  function allInOne() {
    if (!canBuy()) return "";
    var k = data.package, nt = data.tests.length + (data.coming || []).length;
    return '<div class="all-in-one"><span class="aio-ico" aria-hidden="true">💡</span><p>' +
      TK.esc(t("pd.allInOne", { price: TK.rupees(k.price), t: data.tests.length, n: data.notes.length, d: k.validity_days })) +
      '</p><button type="button" class="btn btn-accent aio-btn" data-buy>' + t("pd.allInOneBtn") + "</button></div>";
  }
  function unlock() {
    if (!canBuy()) return;
    var bb = document.getElementById("buy-btn");
    if (bb) { document.querySelector(".buy-box").scrollIntoView({ behavior: "smooth", block: "center" }); buy(); return; }
    // not logged in: log in first, then come back here and the payment opens by itself
    var back = TK.currentPath().replace(/([?&])buy=1(&|$)/, "$1").replace(/[?&]$/, "");
    location.href = TK.url("signup.html?next=" + encodeURIComponent(back + (back.indexOf("?") > -1 ? "&" : "?") + "buy=1"));
  }
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-buy]");
    // the whole row of a locked item opens the payment too (but not its own links)
    if (!b) { var row = e.target.closest && e.target.closest(".list-item,.gc.is-locked"); if (row && !e.target.closest("a") && row.querySelector("[data-buy]")) b = row; }
    if (b) { e.preventDefault(); unlock(); }
  });

  // ---- growth helpers: plain words, sticky buy bar on phones ----
  var LX = {
    mr: { signupBuy: "खाते बनवा व खरेदी करा – {price}", haveAcc: "आधीच खाते आहे? लॉग इन करा", free: "🎁 {n} प्रश्न मोफत", buy: "🔓 खरेदी – {price}",
          value: "एकदाच {price} – {t} चाचण्या + {n} नोट्स · {d} दिवस", pay: "UPI · GPay · PhonePe · कार्ड – Razorpay द्वारे सुरक्षित पेमेंट" },
    en: { signupBuy: "Create account & buy – {price}", haveAcc: "Already have an account? Log in", free: "🎁 {n} questions free", buy: "🔓 Buy – {price}",
          value: "Just {price} once – {t} tests + {n} notes · {d} days", pay: "UPI · GPay · PhonePe · Cards – secure payment by Razorpay" },
    hi: { signupBuy: "खाता बनाएँ व खरीदें – {price}", haveAcc: "पहले से खाता है? लॉग इन करें", free: "🎁 {n} प्रश्न मुफ़्त", buy: "🔓 खरीदें – {price}",
          value: "सिर्फ़ एक बार {price} – {t} टेस्ट + {n} नोट्स · {d} दिन", pay: "UPI · GPay · PhonePe · कार्ड – Razorpay से सुरक्षित भुगतान" }
  };
  function L(key, v) {
    var s = (LX[TK.lang] || LX.mr)[key] || LX.mr[key];
    return s.replace(/\{(\w+)\}/g, function (m, k) { return v && v[k] != null ? v[k] : m; });
  }
  function buyBack() {
    var back = TK.currentPath().replace(/([?&])buy=1(&|$)/, "$1").replace(/[?&]$/, "");
    return back + (back.indexOf("?") > -1 ? "&" : "?") + "buy=1";
  }
  function valueLine(k) {
    if (!canBuy()) return "";
    return '<div class="pd-value"><b>✅ ' + TK.esc(L("value", { price: TK.rupees(k.price), t: data.tests.length, n: data.notes.length, d: k.validity_days })) + "</b>" +
      "<small>🔒 " + TK.esc(L("pay")) + "</small></div>";
  }
  function buyBar(k) {
    var old = document.getElementById("tk-buybar");
    if (old) old.remove();
    document.body.classList.remove("has-buybar");
    if (!canBuy()) return;
    var tr = data.trial || {}, at = tr.attempt, freeOk = tr.n > 0 && !(at && at.done);
    var bar = document.createElement("div");
    bar.id = "tk-buybar";
    bar.className = "tk-buybar";
    bar.innerHTML = (freeOk ? '<button type="button" class="bb-free">' + TK.esc(L("free", { n: tr.n })) + "</button>" : "") +
      '<button type="button" class="bb-buy" data-buy>' + TK.esc(L("buy", { price: TK.rupees(k.price) })) + "</button>";
    document.body.appendChild(bar);
    document.body.classList.add("has-buybar");
    var fb = bar.querySelector(".bb-free");
    if (fb) fb.addEventListener("click", function () {
      if (document.getElementById("trial-btn")) return startTrial();
      location.href = TK.url("package.html?slug=" + encodeURIComponent(k.slug) + "&trial=1");
    });
  }

  function render() {
    var k = data.package, me = TK.profile, off = TK.offPct(k);
    var url = location.origin + location.pathname + "?slug=" + encodeURIComponent(k.slug);
    var secKey = TK.param("sec"), sec = null;
    (data.sections || []).forEach(function (x) { if (x.key === secKey) sec = x; });
    var mins = data.tests.reduce(function (a, x) { return a + Number(x.duration_min || 0); }, 0);
    TK.seo({
      title: sec ? sec.title : data.seo ? data.seo.title : k.title + " – Online Mock Test | " + C_SITE(),
      desc: sec ? sec.desc : data.seo ? data.seo.desc : k.title + ": " + k.description + " Try 15 questions free.",
      keywords: data.seo && data.seo.keywords, robots: "index, follow, max-image-preview:large",
      url: sec ? url + "&sec=" + encodeURIComponent(sec.key) : url,
      jsonld: { "@context": "https://schema.org", "@type": "Course", name: k.title, description: k.description, inLanguage: ["en", "mr", "hi"],
        provider: { "@type": "Organization", name: C_SITE(), sameAs: location.origin + "/" },
        offers: { "@type": "Offer", category: "Paid", price: String(k.price), priceCurrency: "INR", availability: "https://schema.org/InStock", url: url },
        hasCourseInstance: { "@type": "CourseInstance", courseMode: "Online", courseWorkload: "PT" + Math.max(15, mins) + "M" } }
    });
    var tests = data.tests.map(function (x) {
      return '<div class="list-item"' + (x.unlocked ? ' data-go="test.html?id=' + x.id + '"' : "") + '><div><div class="title">' + TK.esc(x.title) + '</div><div class="muted small">' +
        (Number(x.duration_min) > 0 ? t("pd.testMeta", { q: x.n_q, m: x.duration_min, marks: TK.num(x.n_q * x.marks_per_q) }) : t("pd.testMetaFree", { q: x.n_q, marks: TK.num(x.n_q * x.marks_per_q) })) +
        (Number(x.negative_marks) ? t("pd.negative", { n: TK.num(x.negative_marks) }) : "") + '</div></div><div class="row">' +
        (x.is_free && TK.free && k.price > 0 ? '<span class="badge badge-green">' + t("common.free") + "</span>" : "") +
        (x.unlocked ? '<a href="test.html?id=' + x.id + '" class="btn btn-primary" style="padding:6px 16px">' + t("common.start") + "</a>"
                    : lockTag()) +
        "</div></div>";
    }).join("") || '<div class="list-item muted">' + t("pd.testsSoon") + "</div>";
    var notes = data.notes.map(function (n) {
      return '<div class="list-item"' + (n.unlocked ? ' data-go="note.html?id=' + n.id + '"' : "") + '><div class="title">' + TK.esc(n.title) + '</div><div class="row">' +
        (n.is_free && TK.free && k.price > 0 ? '<span class="badge badge-green">' + t("common.free") + "</span>" : "") +
        (n.unlocked ? '<a href="note.html?id=' + n.id + '" class="btn btn-outline" style="padding:6px 16px">' + t("common.read") + "</a>"
                    : lockTag()) +
        "</div></div>";
    }).join("") || '<div class="list-item muted">' + t("pd.notesSoon") + "</div>";

    var box;
    if (TK.nativeApp === "ios" && !data.access && k.price > 0) {
      // iPhone app: courses are bought on the website only (App Store rules); bought courses open here as usual
      box = '<div style="font-size:17px;font-weight:700;color:var(--ink)">🔒 ' + t("pd.iosLocked") + '</div><p class="muted small" style="margin:6px 0 0">' + t("pd.iosLockedSub") + "</p>";
    } else if (data.access && k.price > 0) {
      box = '<div style="font-size:18px;font-weight:700;color:var(--green)">' + t("pd.owned") + "</div>" +
        (data.expires_at ? '<p class="muted small">' + t("pd.validTill", { d: TK.date(data.expires_at) }) + "</p>" : "") +
        '<a href="dashboard.html" class="btn btn-primary btn-block mt">' + t("pd.myDashboard") + "</a>";
    } else if (k.price === 0 && !TK.free) {
      box = '<p class="muted">' + t("pd.unavailable") + "</p>";
    } else if (k.price === 0) {
      box = '<div style="font-size:24px;font-weight:700;color:var(--green)">' + t("common.free") + '</div><p class="muted small">' + t("pd.freeAll") + "</p>";
    } else {
      box = (k.badge ? '<div class="pd-ribbon">🔥 ' + TK.esc(k.badge) + " " + t("spot.offer") + "</div>" : "") +
        TK.dealStrip(k.deal, "pd-deal") +
        '<div class="price row" style="gap:8px"><b style="font-size:30px">' + TK.rupees(k.price) + "</b>" +
        ((k.deal ? k.deal.regular : k.mrp) > k.price ? '<span class="strike">' + TK.rupees(k.deal ? k.deal.regular : k.mrp) + "</span>" : "") +
        (off ? '<span class="badge badge-amber">' + t("common.off", { n: off }) + "</span>" : "") + "</div>" +
        ((k.deal ? k.deal.regular : k.mrp) > k.price ? '<p class="pd-save">' + t("rt.save", { amt: TK.rupees((k.deal ? k.deal.regular : k.mrp) - k.price) }) + "</p>" : "") +
        '<p class="small muted" style="margin:10px 0 0">' + t("pd.buyToOpen") + "</p>" +
        '<ul class="ticks"><li>' + t("pd.incTests", { n: data.tests.length }) + "</li><li>" + t("pd.incNotes", { n: data.notes.length }) +
        "</li><li>" + t("pd.incRank") + "</li><li>" + t("pd.incValidity", { n: k.validity_days }) + "</li></ul>" +
        (me ? '<button id="buy-btn" class="btn btn-accent btn-block btn-lg" type="button">' + t("pd.buy", { price: TK.rupees(k.price) }) + "</button>" +
              '<p id="buy-msg" class="small center" style="color:var(--red);margin:8px 0 0"></p>'
            : '<button type="button" class="btn btn-accent btn-block btn-lg" data-buy>' + L("signupBuy", { price: TK.rupees(k.price) }) + "</button>" +
              '<p class="small center" style="margin:8px 0 0"><a href="login.html?next=' + encodeURIComponent(buyBack()) + '">' + L("haveAcc") + "</a></p>") +
        '<p class="small center muted" style="margin:10px 0 0">' + t("pd.payMethods") + "</p>" +
        (TK.devlock && (!me || me.role !== "admin") ? '<p class="dn-pill">' + t("dev.short") + "</p>" : "");
    }

    var tr = data.trial || {}, trial = "", isAdmin = me && me.role === "admin";
    if ((!data.access || isAdmin) && tr.n > 0) {
      var at = tr.attempt, btn;
      if (at && at.done && !isAdmin && TK.nativeApp === "ios") btn = '<div class="tc-btns"><a class="btn btn-outline-white" href="result.html?id=' + at.id + '">' + t("tr.viewResult") + "</a></div>";
      else if (at && at.done && !isAdmin) btn = '<div class="tc-btns"><button id="trial-buy" class="btn btn-accent btn-lg" type="button">🔓 ' + t("tr.unlockNow", { price: TK.rupees(k.price) }) + "</button>" +
        '<a class="btn btn-outline-white" href="result.html?id=' + at.id + '">' + t("tr.viewResult") + "</a></div>";
      else btn = '<button id="trial-btn" class="btn btn-accent btn-lg tc-go" type="button">' + (at && !at.done ? t("tr.continue") : "🎁 " + t("tr.go", { n: tr.n })) + " →</button>";
      trial = '<div class="trial-card tc-top' + (at && at.done && !isAdmin ? " done" : "") + '" data-go="btn"><div class="tc-left">' +
        (isAdmin ? '<span class="tc-admin">👁 ' + t("tr.adminPreview") + "</span>" : "") +
        '<span class="tc-tag">' + t("tr.tag") + "</span><h2>" + (at && at.done && !isAdmin ? t("tr.doneTitle") : t("tr.cardTitle", { n: tr.n })) + "</h2>" +
        "<p>" + (at && at.done && !isAdmin ? t("tr.doneDesc", { n: data.n_questions }) : t("tr.cardDesc", { m: tr.minutes })) + "</p>" +
        (at && at.done ? '<p class="tc-done">✅ ' + t("tr.done", { s: TK.num(Math.max(0, at.score)), n: tr.n }) + "</p>" : "") +
        (!me && !(at && at.done) ? '<p class="tc-nologin">✨ ' + t("tr.noLogin") + "</p>" : "") +
        btn + TK.examCountdown(k.exam_date, "cd-card") + '</div><div class="tc-art tc-gif-wrap" aria-hidden="true"><img class="tc-gif" src="' + TK.url("assets/img/free-test.gif") + '" alt="" width="150" height="150"></div></div>';
    }
    var tabbed = !!(data.sections && data.sections.length && (k.syllabus || (data.coming || []).length || data.tests.some(function (x) { return x.section; }) || data.notes.some(function (n) { return n.section; })));
    var shareBtn = function (secKey) {
      return '<button type="button" class="btn btn-outline share-btn" data-share-slug="' + TK.esc(k.slug) + '" data-share-title="' + TK.esc(k.title) + '" data-share-img="' + TK.esc(k.image || "") +
        '" data-share-price="' + (Number(k.price) || 0) + '"' + (secKey ? ' data-share-sec="' + TK.esc(secKey) + '"' : "") + ">" + TK.icon("share") + " " + t("sh.btn") + "</button>";
    };
    var own = data.access && k.price > 0 && !(me && me.role === "admin") ? '<div class="own-strip"><div><b>' + t("pd.owned") + "</b>" +
      '<small><a href="account.html">' + ({ en: "Purchase date and validity: My Profile →", hi: "खरीद तिथि और वैधता : My Profile →" }[TK.lang] || "खरेदी दिनांक व वैधता : My Profile →") + "</a></small>" +
      '</div><a class="btn btn-primary btn-sm" href="dashboard.html">📊 ' + t("pd.myDashboard") + "</a></div>" : "";
    var banner = k.image ? '<img class="pd-img" src="' + TK.esc(TK.url(k.image)) + '" alt="' + TK.esc(k.title) + '">' : "";
    var head = banner + '<span class="badge badge-brand">' + TK.esc(k.exam) + "</span>" +
      (k.badge ? ' <span class="pd-badge">🔥 ' + TK.esc(k.badge) + " " + t("spot.offer") + "</span>" : "") +
      (k.highlight ? ' <span class="pd-hl">' + TK.esc(k.highlight) + "</span>" : "");
    // What the course really holds (counted on the server) and real practice today – no made-up numbers
    var factsCard = TK.factsHtml(data.facts, k.price > 0 ? k.validity_days : 0);
    if (factsCard) factsCard = '<section class="fx-card"><h2>📦 ' + t(data.access ? "fx.titleOwn" : "fx.title") + "</h2>" + factsCard + TK.activityHtml(data.activity) + "</section>";
    var main;
    if (tabbed && sec) {
      // One section on its own page
      var panes = tabs(k, me);
      main = '<nav class="crumbs small"><a href="packages.html">' + t("nav.tests") + '</a> › <a href="' + secHref() + '">' + TK.esc(k.title) + "</a> › " + (TK.param("sub") ? '<a href="' + secHref(sec) + '">' + TK.esc(secLabel(sec)) + "</a> › <span>" + TK.esc(TK.param("sub")) + "</span>" : "<span>" + TK.esc(secLabel(sec)) + "</span>") + "</nav>" +
        '<div class="sec-head sc-' + (sec.kind === "tests" ? sec.key.replace(/-\d+$/, "") : sec.kind) + '"><span class="sc-ico" aria-hidden="true">' + sec.icon + "</span><div>" +
        '<div class="sec-course">' + TK.esc(k.title) + '</div><h1 class="h1">' + TK.esc(secLabel(sec)) + "</h1>" +
        (secDesc(sec) ? '<p class="muted">' + secDesc(sec) + "</p>" : "") + '<div class="sc-stats">' + secStats(sec) + "</div></div></div>" +
        '<div class="share-row">' + shareBtn(sec.key) + "</div>" + secNav(sec) + (sec.key.replace(/-\d+$/, "") === "latest-sets" ? latestInfo(sec) : "") + (sec.free ? trial : "") + (sec.free ? "" : allInOne()) + (panes[sec.key] || '<div class="card pad muted">' + t("pd.testsSoon") + "</div>") +
        '<a class="sec-back" href="' + secHref() + '">' + t("sec.back") + "</a>";
    } else if (tabbed) {
      // Course page: the sections as cards
      main = head + '<h1 class="h1" style="margin-top:8px">' + TK.esc(k.title) + '</h1><p class="muted pd-desc" style="white-space:pre-line">' + TK.esc(k.description) + "</p>" +
        valueLine(k) + trial + '<div class="share-row">' + shareBtn("") + '<span class="small muted">' + t("sh.hint") + "</span></div>" + own + latestHero() + factsCard + allInOne() + secCards();
    } else {
      main = head + '<h1 class="h1" style="margin-top:8px">' + TK.esc(k.title) + '</h1><p class="muted" style="white-space:pre-line">' + TK.esc(k.description) + "</p>" + trial + own + factsCard +
        '<h2 class="h2">' + t("pd.mockTests", { n: data.tests.length }) + '</h2><div class="card">' + tests + "</div>" +
        '<h2 class="h2">' + t("pd.studyNotes", { n: data.notes.length }) + '</h2><div class="card">' + notes + "</div>";
    }
    // A student who already owns the course needs no buy box: the page uses the full width and the validity is shown under My Profile
    var ownedView = data.access && k.price > 0;
    TK.app('<div class="detail' + (k.featured ? " detail-featured" : "") + (sec ? " detail-sec" : "") + (own ? " is-owned" : "") + '"' +
      (ownedView ? ' style="grid-template-columns:minmax(0,1fr)"' : "") + '><div>' + main + "</div>" +
      (ownedView ? "" : '<aside><div class="card pad buy-box">' + box + "</div></aside>") + "</div>");
    // Full width: lay the course facts out in at most two even rows (no single tile left alone)
    var fxg = ownedView && window.matchMedia && matchMedia("(min-width: 861px)").matches ? document.querySelector(".fx-grid") : null;
    if (fxg && fxg.children.length > 2) { var nfx = fxg.children.length; fxg.style.gridTemplateColumns = "repeat(" + (nfx <= 4 ? nfx : Math.ceil(nfx / 2)) + ", minmax(0, 1fr))"; }

    var curPill = document.querySelector(".sec-nav a.on");
    if (curPill) curPill.parentNode.scrollLeft = curPill.offsetLeft - (curPill.parentNode.clientWidth - curPill.offsetWidth) / 2;
    var btn = document.getElementById("buy-btn");
    if (btn) btn.addEventListener("click", buy);
    var tb = document.getElementById("trial-btn");
    if (tb) tb.addEventListener("click", function () { startTrial(); });
    buyBar(k);
    var tbuy = document.getElementById("trial-buy");
    if (tbuy) tbuy.addEventListener("click", function () {
      var bb = document.getElementById("buy-btn");
      if (bb) { document.querySelector(".buy-box").scrollIntoView({ behavior: "smooth", block: "center" }); buy(); }
      else unlock();
    });
  }

  function startTrial(phone) {
    var tb = document.getElementById("trial-btn"), me = TK.profile;
    if (me && me.role !== "admin" && !me.phone && typeof phone !== "string") return askPhone();
    if (tb) tb.disabled = true;
    TK.rpc("start_trial", { p_package: data.package.id, p_phone: typeof phone === "string" ? phone : "" }).then(function (aid) {
      if (typeof phone === "string" && TK.profile) TK.profile.phone = phone;
      TK.go("attempt.html?id=" + aid);
    }).catch(function (e) { if (tb) tb.disabled = false; alert(e.message); });
  }
  // the free trial needs a mobile number (asked once, kept on the account)
  function askPhone() {
    var bg = document.createElement("div");
    bg.className = "modal-bg sm-bg open";
    bg.setAttribute("role", "dialog"); bg.setAttribute("aria-modal", "true");
    bg.innerHTML = '<form class="sm pop ph-pop"><button class="pop-x" type="button" aria-label="' + TK.esc(t("common.close")) + '">×</button>' +
      '<div class="ph-ico">📱</div><h2>' + t("ph.title") + '</h2><p class="pop-lead">' + t("ph.lead") + "</p>" +
      '<input class="input" name="phone" type="tel" inputmode="numeric" autocomplete="tel" maxlength="14" required placeholder="' + TK.esc(t("ph.ph")) + '">' +
      '<div class="ph-err small" style="color:var(--red);min-height:20px;margin-top:6px"></div>' +
      '<button class="btn btn-accent btn-lg btn-block" type="submit">🎁 ' + t("ph.go") + '</button><p class="small muted" style="margin-top:10px">🔒 ' + t("ph.note") + "</p></form>";
    document.body.appendChild(bg);
    var f = bg.querySelector("form"), inp = f.phone;
    function close() { bg.remove(); }
    bg.querySelector(".pop-x").addEventListener("click", close);
    bg.addEventListener("click", function (e) { if (e.target === bg) close(); });
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var ph = inp.value.replace(/[^\d+]/g, "");
      if (!/^\+?\d{10,13}$/.test(ph)) { bg.querySelector(".ph-err").textContent = t("val.mobile"); return; }
      close(); startTrial(ph);
    });
    setTimeout(function () { inp.focus(); }, 50);
  }

  function loadRazorpay() {
    return new Promise(function (resolve) {
      if (window.Razorpay) return resolve(true);
      var s = document.createElement("script");
      s.src = "https://checkout.razorpay.com/v1/checkout.js";
      s.onload = function () { resolve(true); };
      s.onerror = function () { resolve(false); };
      document.body.appendChild(s);
    });
  }

  // Show the device notice before payment (students only, when device lock is on)
  function buy() {
    var me = TK.profile;
    if (!TK.devlock || !me || me.device === null) return pay();
    var bg = document.createElement("div");
    bg.className = "modal-bg sm-bg open";
    bg.setAttribute("role", "dialog");
    bg.setAttribute("aria-modal", "true");
    bg.innerHTML = '<div class="sm sm-pay"><h2>' + t("dev.payTitle") + "</h2>" + TK.deviceNotice("pay", me.device) +
      '<div id="dn-msg"></div><div class="sm-actions"><button class="btn btn-outline" type="button" id="dn-cancel">' + t("dev.cancel") + "</button>" +
      '<button class="btn btn-accent" type="button" id="dn-go">' + t("dev.continue") + " →</button></div></div>";
    document.body.appendChild(bg);
    function close() { bg.remove(); document.removeEventListener("keydown", esc); }
    function esc(e) { if (e.key === "Escape") close(); }
    document.addEventListener("keydown", esc);
    bg.addEventListener("click", function (e) { if (e.target === bg) close(); });
    bg.querySelector("#dn-cancel").addEventListener("click", close);
    bg.querySelector("#dn-go").addEventListener("click", function () {
      if (!bg.querySelector("#dn-agree").checked) {
        var n = bg.querySelector(".devnote");
        n.classList.add("shake"); setTimeout(function () { n.classList.remove("shake"); }, 600);
        return TK.alert("#dn-msg", t("dev.agreeReq"));
      }
      close();
      pay();
    });
  }

  function pay() {
    var btn = document.getElementById("buy-btn"), msg = document.getElementById("buy-msg"), label = btn.textContent;
    function fail(text) { msg.textContent = text || ""; btn.disabled = false; btn.textContent = label; }
    function verify(body) {
      body.action = "verify";
      return TK.payments(body).then(function () {
        TK.flash(t("pd.paySuccess"));
        TK.go("dashboard.html");
      });
    }
    btn.disabled = true;
    btn.textContent = t("pd.processing");
    msg.textContent = "";
    TK.payments({ action: "create-order", packageId: data.package.id }).then(function (order) {
      if (order.demo) return verify({ razorpay_order_id: order.orderId, demo: "1" });
      return loadRazorpay().then(function (ok) {
        if (!ok) throw new Error(t("pd.rzpLoad"));
        var me = TK.profile;
        var rzp = new window.Razorpay({
          key: order.keyId, amount: order.amount, currency: "INR", name: order.siteName, description: order.title,
          order_id: order.orderId, prefill: { name: me.name, email: me.email, contact: me.phone || "" },
          theme: { color: "#1f5ad6" },
          handler: function (resp) { verify(resp).catch(function (e) { fail(e.message); }); },
          modal: { ondismiss: function () { fail(""); } },
        });
        rzp.on("payment.failed", function () { fail(t("pd.payFailed")); });
        rzp.open();
      });
    }).catch(function (e) { fail(e.message); });
  }

  TK.ready.then(function () {
    if (!slug) throw new Error(t("pd.notFound"));
    return TK.rpc("package_detail", { p_slug: slug });
  }).then(function (d) {
    if (!d) throw new Error(t("pd.notFound"));
    data = d;
    if (data.sections) data.sections = data.sections.map(function (x, i) { return [x, i]; }).sort(function (a, b) {
      var fa = /^free-test/.test(a[0].key) ? 0 : 1, fb = /^free-test/.test(b[0].key) ? 0 : 1;   // what is free comes first
      return fa - fb || a[1] - b[1];
    }).map(function (p) { return p[0]; });
    render();
    // Coming back from login (?trial=1) or from a trial result (?buy=1)
    if (TK.param("trial") && document.getElementById("trial-btn")) startTrial();
    else if (TK.param("buy") && document.getElementById("buy-btn")) {
      document.querySelector(".buy-box").scrollIntoView({ behavior: "smooth", block: "center" });
      setTimeout(buy, 400);
    } else if (TK.param("buy") && !TK.profile && canBuy()) unlock();
  }).catch(TK.fail);
})();
