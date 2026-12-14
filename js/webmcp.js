/* COPA MCQ – WebMCP tools (navigator.modelContext). Lets AI agents in the browser search the COPA
   question bank, list modules / pages, make a quick quiz and open a page. Does nothing in browsers
   without WebMCP. Loaded by index.html directly and by js/app.js on the other pages. */
(function () {
  "use strict";
  var mc = navigator.modelContext;
  if (!mc || window.__copaWebMCP) return;
  window.__copaWebMCP = true;

  var ROOT = (document.body && document.body.getAttribute("data-root")) || "";
  var SITE = location.origin + location.pathname.replace(/[^/]*$/, "") + ROOT;
  var PAGES = {
    home: ["index.html", "Home page"],
    modules: ["modules.html", "All 15 COPA modules – module-wise MCQ practice"],
    exam: ["exam.html", "CBT mock test (timer, palette, result)"],
    question_bank: ["question-bank.html", "Question bank – all MCQs with answers"],
    study: ["study.html", "Study material hub"],
    syllabus: ["trade-syllabus.html", "ITI COPA trade syllabus (CTS 3.0)"],
    es: ["es.html", "Employability Skills – notes, videos, MCQ, CBT"],
    live_practice: ["live-practice.html", "Live HTML/CSS/JS/Python editor"],
    programs: ["programs.html", "200 practical programs (HTML, CSS, JS, Python)"],
    web_design: ["web-design.html", "70 HTML web design practicals"],
    excel_lab: ["excel-lab.html", "Excel formula lab"],
    typing_lab: ["typing-lab.html", "Typing lab (English & Marathi)"],
    reviews: ["reviews.html", "Student reviews"],
    about: ["about.html", "About & contact"],
    terms: ["terms.html", "Terms & Conditions"],
    privacy: ["privacy.html", "Privacy Policy"]
  };

  function text(o) { return { content: [{ type: "text", text: typeof o === "string" ? o : JSON.stringify(o, null, 2) }] }; }
  function C() { return window.COPA || {}; }
  function modules() {
    return (C().MODULES || []).map(function (m) { return { id: m.id, en: m.en, hi: m.hi, mr: m.mr, url: SITE + "modules/module-" + (m.id < 10 ? "0" : "") + m.id + ".html" }; });
  }
  var loading = null;
  function questions() {
    var q = (C().QUESTIONS && C().QUESTIONS.length ? C().QUESTIONS : window.COPA_QUESTIONS);
    if (q && q.length) return Promise.resolve(q);
    if (!loading) loading = new Promise(function (ok, bad) {
      var s = document.createElement("script");
      s.src = ROOT + "data/questions.js";
      s.onload = function () { ok(window.COPA_QUESTIONS || []); };
      s.onerror = function () { bad(new Error("Could not load the question bank")); };
      document.head.appendChild(s);
    });
    return loading;
  }
  function lang(l) { return l === "hi" || l === "mr" ? l : "en"; }
  function fmt(q, l, withAns) {
    var t = q[l] || q.en, o = { id: q.id, module: q.m, question: t.q, options: t.o };
    if (q.code) o.code = q.code;
    if (withAns !== false) { o.answer = "ABCD"[q.a] + ") " + t.o[q.a]; if (q.x && q.x[l]) o.explanation = q.x[l]; }
    return o;
  }

  var tools = [
    {
      name: "search_copa_questions",
      description: "Search the ITI COPA question bank (MCQs with answers and explanations) by keyword. Optional module filter (1-15) and language (en, hi, mr).",
      inputSchema: { type: "object", properties: {
        query: { type: "string", description: "Keyword(s) to find in questions, options and explanations" },
        module: { type: "integer", minimum: 1, maximum: 15, description: "COPA module number (optional)" },
        lang: { type: "string", enum: ["en", "hi", "mr"], description: "Language of the result (default en)" },
        limit: { type: "integer", minimum: 1, maximum: 50, description: "Maximum results (default 10)" } }, required: ["query"] },
      annotations: { readOnlyHint: true },
      execute: function (a) {
        a = a || {};
        var s = String(a.query || "").toLowerCase().trim(), l = lang(a.lang), lim = Math.min(Math.max(+a.limit || 10, 1), 50);
        return questions().then(function (Q) {
          var r = Q.filter(function (q) {
            if (a.module && q.m !== +a.module) return false;
            var x = [q.en.q].concat(q.en.o, (q[l] || q.en).q, (q[l] || q.en).o, q.code || "", q.x ? q.x.en || "" : "").join(" ").toLowerCase();
            return !s || s.split(/\s+/).every(function (w) { return x.indexOf(w) > -1; });
          });
          return text({ total: r.length, results: r.slice(0, lim).map(function (q) { return fmt(q, l); }),
            more: r.length > lim ? SITE + "question-bank.html?q=" + encodeURIComponent(a.query || "") : undefined });
        });
      }
    },
    {
      name: "list_copa_modules",
      description: "List the 15 ITI COPA trade modules (English, Hindi, Marathi names), with the number of MCQs and the practice page URL.",
      inputSchema: { type: "object", properties: {} },
      annotations: { readOnlyHint: true },
      execute: function () {
        return questions().then(function (Q) {
          return text(modules().map(function (m) { m.mcqs = Q.filter(function (q) { return q.m === m.id; }).length; return m; }));
        });
      }
    },
    {
      name: "get_copa_quiz",
      description: "Get random ITI COPA practice MCQs (with answers) for a quick quiz, optionally from one module.",
      inputSchema: { type: "object", properties: {
        module: { type: "integer", minimum: 1, maximum: 15, description: "COPA module number (optional)" },
        count: { type: "integer", minimum: 1, maximum: 20, description: "Number of questions (default 5)" },
        lang: { type: "string", enum: ["en", "hi", "mr"] } } },
      annotations: { readOnlyHint: true },
      execute: function (a) {
        a = a || {};
        var n = Math.min(Math.max(+a.count || 5, 1), 20), l = lang(a.lang);
        return questions().then(function (Q) {
          var pool = Q.filter(function (q) { return !a.module || q.m === +a.module; }).slice();
          for (var i = pool.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = pool[i]; pool[i] = pool[j]; pool[j] = t; }
          return text(pool.slice(0, n).map(function (q) { return fmt(q, l); }));
        });
      }
    },
    {
      name: "list_copa_pages",
      description: "List the main pages of the COPA MCQ website (practice, mock test, study material, labs, about, contact, legal) with URLs.",
      inputSchema: { type: "object", properties: {} },
      annotations: { readOnlyHint: true },
      execute: function () {
        return Promise.resolve(text(Object.keys(PAGES).map(function (k) { return { page: k, url: SITE + PAGES[k][0], about: PAGES[k][1] }; })));
      }
    },
    {
      name: "open_copa_page",
      description: "Open a page of the COPA MCQ website in this tab, e.g. the CBT mock test or a module's practice page.",
      inputSchema: { type: "object", properties: {
        page: { type: "string", enum: Object.keys(PAGES), description: "Page to open" },
        module: { type: "integer", minimum: 1, maximum: 15, description: "Open this module's practice page instead" } } },
      execute: function (a) {
        a = a || {};
        var url = a.module ? SITE + "modules/module-" + (a.module < 10 ? "0" : "") + (+a.module) + ".html" : PAGES[a.page] ? SITE + PAGES[a.page][0] : "";
        if (!url) return Promise.resolve(text("Unknown page. Use list_copa_pages to see the options."));
        setTimeout(function () { location.href = url; }, 50);
        return Promise.resolve(text("Opening " + url));
      }
    }
  ];

  try {
    if (typeof mc.registerTool === "function") tools.forEach(function (t) { mc.registerTool(t); });
    else if (typeof mc.provideContext === "function") mc.provideContext({ tools: tools });
  } catch (e) { if (window.console) console.warn("WebMCP:", e); }
})();
