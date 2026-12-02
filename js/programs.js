/* =========================================================
   COPA MCQ – Practical Programs Library (programs.html)
   200 programs: 50 HTML · 50 CSS · 50 JavaScript · 50 Python, basic → advanced.
   Data: js/programs-data.js.  Called by js/study-hub.js:  window.COPA_PROGS(root, heroHtml)
   ========================================================= */
(function () {
  "use strict";
  const C = window.COPA, esc = C.esc, LG = C.lang, P = window.COPA_PROGRAMS || [];
  const LANGS = [
    ["html", "HTML", "fa-brands fa-html5", "#e44d26", "#f97316"],
    ["css", "CSS", "fa-brands fa-css3-alt", "#264de4", "#38bdf8"],
    ["js", "JavaScript", "fa-brands fa-js", "#d4a106", "#facc15"],
    ["py", "Python", "fa-brands fa-python", "#3572a5", "#ffd43b"]
  ];
  const TX = {
    en: { all: "All", lv: ["", "Basic", "Intermediate", "Advanced"], search: "Search programs… e.g. table, calculator, loop", programs: "programs", view: "View programs", open: "Open",
      code: "Code", output: "Output", console: "Console", copy: "Copy code", copied: "Code copied", live: "Open in Live Practice", prev: "Previous", next: "Next", input: "Input given",
      none: "No program found – try another word.", sub: { html: "Structure of web pages", css: "Design, layout & animation", js: "Logic, events & apps", py: "Programming from zero to projects" },
      tip: "Click any card to see the full code and its output. Open it in Live Practice to edit and run it yourself.", consoleEmpty: "(no console output)", showing: "Showing" },
    hi: { all: "सभी", lv: ["", "बेसिक", "इंटरमीडिएट", "एडवांस"], search: "प्रोग्राम खोजें… जैसे table, calculator, loop", programs: "प्रोग्राम", view: "प्रोग्राम देखें", open: "खोलें",
      code: "कोड", output: "आउटपुट", console: "कंसोल", copy: "कोड कॉपी करें", copied: "कोड कॉपी हुआ", live: "लाइव प्रैक्टिस में खोलें", prev: "पिछला", next: "अगला", input: "दिया गया इनपुट",
      none: "कोई प्रोग्राम नहीं मिला – दूसरा शब्द आज़माएँ।", sub: { html: "वेब पेज की संरचना", css: "डिज़ाइन, लेआउट और एनिमेशन", js: "लॉजिक, इवेंट और ऐप", py: "शून्य से प्रोजेक्ट तक प्रोग्रामिंग" },
      tip: "पूरा कोड और आउटपुट देखने के लिए किसी भी कार्ड पर क्लिक करें। खुद बदलकर चलाने के लिए लाइव प्रैक्टिस में खोलें।", consoleEmpty: "(कंसोल आउटपुट नहीं)", showing: "दिखा रहे हैं" },
    mr: { all: "सर्व", lv: ["", "बेसिक", "इंटरमिजिएट", "ॲडव्हान्स"], search: "प्रोग्राम शोधा… उदा. table, calculator, loop", programs: "प्रोग्राम", view: "प्रोग्राम पहा", open: "उघडा",
      code: "कोड", output: "आउटपुट", console: "कन्सोल", copy: "कोड कॉपी करा", copied: "कोड कॉपी झाला", live: "लाइव्ह प्रॅक्टिसमध्ये उघडा", prev: "मागील", next: "पुढील", input: "दिलेले इनपुट",
      none: "प्रोग्राम सापडला नाही – दुसरा शब्द वापरा.", sub: { html: "वेब पेजची रचना", css: "डिझाइन, लेआउट आणि ॲनिमेशन", js: "लॉजिक, इव्हेंट आणि ॲप्स", py: "शून्यापासून प्रोजेक्टपर्यंत प्रोग्रामिंग" },
      tip: "पूर्ण कोड आणि आउटपुट पाहण्यासाठी कोणत्याही कार्डवर क्लिक करा. स्वतः बदलून चालवण्यासाठी लाइव्ह प्रॅक्टिसमध्ये उघडा.", consoleEmpty: "(कन्सोल आउटपुट नाही)", showing: "दाखवत आहे" }
  };
  const X = TX[LG] || TX.en;
  const LV = { 1: "#16a34a", 2: "#d97706", 3: "#dc2626" };
  const langOf = (k) => LANGS.find((l) => l[0] === k);
  const numOf = (p) => +p.id.slice(1);
  const lines = (code) => '<code>' + String(code).split("\n").map((l) => "<span>" + (esc(l) || " ") + "</span>").join("") + "</code>";

  /* web page for the output frame (same rules as Live Practice) + console relay */
  let token = 0;
  function buildDoc(p, tk) {
    const hook = "<script>(function(){var T=" + JSON.stringify(String(tk)) + ";function s(k,a){try{parent.postMessage({__copaProg:T,k:k,m:Array.prototype.map.call(a,function(x){try{return (x&&typeof x==='object')?JSON.stringify(x):String(x)}catch(e){return String(x)}}).join(' ')},'*')}catch(e){}}" +
      "['log','info','warn','error'].forEach(function(k){var o=console[k];console[k]=function(){s(k,arguments);if(o)o.apply(console,arguments)}});window.onerror=function(m,u,l){s('error',[(l?'Line '+l+': ':'')+m]);};})();<\/script>";
    const head = '<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">' + hook + "<style>body{font-family:Arial,sans-serif;margin:12px}" + (p.css || "") + "</style>";
    const js = p.js ? "<script>" + p.js.replace(/<\/script/gi, "<\\/script") + "\n<\/script>" : "";
    let html = (p.html || "").replace(/<link[^>]+href=["']style\.css["'][^>]*>/gi, "").replace(/<script[^>]+src=["']script\.js["'][^>]*>\s*<\/script>/gi, "");
    if (/<html[\s>]/i.test(html)) {
      html = /<head[^>]*>/i.test(html) ? html.replace(/<head[^>]*>/i, (m) => m + head) : html.replace(/<html[^>]*>/i, (m) => m + "<head>" + head + "</head>");
      return /<\/body>/i.test(html) ? html.replace(/<\/body>/i, js + "</body>") : html + js;
    }
    return "<!doctype html><html><head>" + head + "</head><body>" + html + js + "</body></html>";
  }
  let conBox = null;
  window.addEventListener("message", (e) => {
    const d = e.data; if (!d || d.__copaProg !== String(token) || !conBox) return;
    const empty = conBox.querySelector(".em"); if (empty) empty.remove();
    const row = document.createElement("div"); row.className = "l " + d.k; row.textContent = d.m; conBox.appendChild(row);
  });

  window.COPA_PROGS = function (root, hero) {
    let lang = "all", lv = 0, q = "";
    const h0 = (location.hash || "").slice(1);
    if (LANGS.some((l) => l[0] === h0)) lang = h0;
    root.innerHTML = hero +
      '<div class="pg-langs">' + LANGS.map((l) => { const n = P.filter((p) => p.l === l[0]);
        return '<button type="button" class="pg-lang" data-lang="' + l[0] + '" style="--c:' + l[3] + ";--c2:" + l[4] + '"><span class="ic"><i class="' + l[2] + '"></i></span><span class="tx"><b>' + l[1] + "</b><small>" + esc(X.sub[l[0]]) + '</small></span><span class="n"><b>' + n.length + "</b> " + esc(X.programs) + '</span><span class="lvs">' + [1, 2, 3].map((k) => '<i style="--w:' + (n.filter((p) => p.lv === k).length / n.length * 100) + "%;--k:" + LV[k] + '"></i>').join("") + '</span><span class="go">' + esc(X.view) + ' <i class="fa-solid fa-arrow-right"></i></span><i class="' + l[2] + ' bg"></i></button>'; }).join("") + "</div>" +
      '<div class="pg-bar"><div class="pg-chips" id="pgL"><button type="button" data-l="all">' + esc(X.all) + " <small>" + P.length + "</small></button>" + LANGS.map((l) => '<button type="button" data-l="' + l[0] + '" style="--c:' + l[3] + '"><i class="' + l[2] + '"></i> ' + l[1] + "</button>").join("") + "</div>" +
        '<div class="pg-chips lv" id="pgV">' + [0, 1, 2, 3].map((k) => '<button type="button" data-v="' + k + '"' + (k ? ' style="--c:' + LV[k] + '"' : "") + ">" + esc(k ? X.lv[k] : X.all) + "</button>").join("") + "</div>" +
        '<div class="sh-search grow"><i class="fa-solid fa-magnifying-glass"></i><input class="input" id="pgS" placeholder="' + esc(X.search) + '"></div></div>' +
      '<p class="pg-tip"><i class="fa-solid fa-hand-pointer"></i> ' + esc(X.tip) + ' <span id="pgC"></span></p><div class="pg-grid" id="pgG"></div>';
    const list = () => P.filter((p) => (lang === "all" || p.l === lang) && (!lv || p.lv === lv) && (!q || (p.t + " " + p.d + " " + (p.html || "") + (p.js || "") + (p.py || "")).toLowerCase().indexOf(q) > -1));
    function draw() {
      root.querySelectorAll("#pgL [data-l]").forEach((b) => b.classList.toggle("on", b.dataset.l === lang));
      root.querySelectorAll("#pgV [data-v]").forEach((b) => b.classList.toggle("on", +b.dataset.v === lv));
      root.querySelectorAll(".pg-lang").forEach((b) => b.classList.toggle("on", b.dataset.lang === lang));
      const L = list();
      document.getElementById("pgC").textContent = "· " + X.showing + " " + L.length;
      document.getElementById("pgG").innerHTML = L.length ? L.map((p, i) => { const l = langOf(p.l);
        return '<button type="button" class="pg-card" data-id="' + p.id + '" style="--c:' + l[3] + ";--d:" + Math.min(i, 20) * 25 + 'ms"><span class="top"><span class="lg"><i class="' + l[2] + '"></i> ' + l[1] + '</span><span class="no">#' + numOf(p) + "</span></span>" +
          "<b>" + esc(p.t) + "</b><small>" + esc(p.d) + '</small><span class="ft"><span class="lvb" style="--k:' + LV[p.lv] + '">' + esc(X.lv[p.lv]) + '</span><span class="op">' + esc(X.open) + ' <i class="fa-solid fa-arrow-right"></i></span></span></button>'; }).join("")
        : '<p class="pg-none">' + esc(X.none) + "</p>";
    }
    root.addEventListener("click", (e) => {
      const lb = e.target.closest(".pg-lang"); if (lb) { lang = lang === lb.dataset.lang ? "all" : lb.dataset.lang; draw(); document.getElementById("pgG").scrollIntoView({ behavior: "smooth", block: "start" }); return; }
      const c = e.target.closest("#pgL [data-l]"); if (c) { lang = c.dataset.l; draw(); return; }
      const v = e.target.closest("#pgV [data-v]"); if (v) { lv = +v.dataset.v; draw(); return; }
      const card = e.target.closest(".pg-card"); if (card) openProg(card.dataset.id, list());
    });
    document.getElementById("pgS").addEventListener("input", (e) => { q = e.target.value.trim().toLowerCase(); draw(); });
    draw();
    const dl = P.find((p) => p.id === h0); if (dl) openProg(dl.id, list());
    window.addEventListener("hashchange", () => {
      const k = (location.hash || "").slice(1);
      if (LANGS.some((l) => l[0] === k)) { lang = k; draw(); return; }
      if (P.some((p) => p.id === k) && !document.querySelector(".pg-modal")) openProg(k, list());
    });
  };

  /* ---------- program popup: code + output ---------- */
  function openProg(id, L) {
    const p = P.find((x) => x.id === id); if (!p) return;
    const l = langOf(p.l), i = L.findIndex((x) => x.id === id), prev = L[i - 1], next = L[i + 1];
    const files = p.l === "py" ? [["py", "main.py"]] : [["html", "index.html"], ["css", "style.css"], ["js", "script.js"]].filter((f) => p[f[0]])
      .sort((x, y) => (y[0] === p.l) - (x[0] === p.l));
    const conOnly = p.l === "js" && /Open the Console/.test(p.html || "");
    const m = C.modal('<button class="close" data-close aria-label="Close"><i class="fa-solid fa-xmark"></i></button>' +
      '<div class="pg-view" style="--c:' + l[3] + '"><header><span class="ic"><i class="' + l[2] + '"></i></span><div><span class="meta">' + l[1] + " · #" + numOf(p) + ' · <b style="color:' + LV[p.lv] + '">' + esc(X.lv[p.lv]) + "</b></span><h2>" + esc(p.t) + "</h2><p>" + esc(p.d) + "</p></div></header>" +
      '<div class="pg-split"><section class="pg-code"><div class="bar">' + files.map((f, k) => '<button type="button" data-f="' + f[0] + '" class="' + (k ? "" : "on") + '">' + f[1] + "</button>").join("") + '<span class="sp"></span><button type="button" class="cp" data-copy><i class="fa-regular fa-copy"></i> ' + esc(X.copy) + "</button></div>" +
        files.map((f, k) => '<pre data-p="' + f[0] + '"' + (k ? " hidden" : "") + ">" + lines(p[f[0]]) + "</pre>").join("") + "</section>" +
      '<section class="pg-out' + (conOnly ? " con-only" : "") + '"><div class="bar"><i class="fa-solid fa-display"></i> ' + esc(X.output) + "</div>" +
        (p.l === "py" ? '<pre class="term">' + esc(p.out) + "</pre>" + (p.in ? '<p class="inp"><i class="fa-solid fa-keyboard"></i> ' + esc(X.input) + ": <code>" + esc(p.in.trim().split("\n").join(" ⏎ ")) + "</code></p>" : "")
          : '<iframe title="Output" sandbox="allow-scripts allow-modals allow-forms"></iframe><div class="con"><div class="ch"><i class="fa-solid fa-terminal"></i> ' + esc(X.console) + '</div><div class="cb"><span class="em">' + esc(X.consoleEmpty) + "</span></div></div>") + "</section></div>" +
      '<footer><a class="btn btn-primary" href="live-practice.html?prog=' + p.id + '"><i class="fa-solid fa-laptop-code"></i> ' + esc(X.live) + "</a><span class=\"sp\"></span>" +
        (prev ? '<button type="button" class="btn btn-ghost" data-go="' + prev.id + '"><i class="fa-solid fa-arrow-left"></i> ' + esc(X.prev) + "</button>" : "") + (next ? '<button type="button" class="btn btn-ghost" data-go="' + next.id + '">' + esc(X.next) + ' <i class="fa-solid fa-arrow-right"></i></button>' : "") + "</footer></div>", { wide: true });
    m.el.querySelector(".modal").classList.add("pg-modal");
    history.replaceState(null, "", "#" + p.id);
    if (p.l !== "py") { token++; conBox = m.el.querySelector(".cb"); m.el.querySelector("iframe").srcdoc = buildDoc(p, token); }
    m.el.querySelectorAll("[data-f]").forEach((b) => b.addEventListener("click", () => {
      m.el.querySelectorAll("[data-f]").forEach((x) => x.classList.toggle("on", x === b));
      m.el.querySelectorAll("[data-p]").forEach((x) => (x.hidden = x.dataset.p !== b.dataset.f));
    }));
    m.el.querySelector("[data-copy]").addEventListener("click", () => {
      const f = m.el.querySelector("[data-f].on").dataset.f, s = p[f];
      (navigator.clipboard && navigator.clipboard.writeText ? navigator.clipboard.writeText(s) : Promise.reject()).then(() => C.toast(X.copied)).catch(() => {});
    });
    m.el.querySelectorAll("[data-go]").forEach((b) => b.addEventListener("click", () => { m.close(); openProg(b.dataset.go, L); }));
    const obs = new MutationObserver(() => { if (!document.body.contains(m.el)) { obs.disconnect(); if (location.hash === "#" + p.id) history.replaceState(null, "", location.pathname + location.search); } });
    obs.observe(document.body, { childList: true, subtree: true });
  }
})();
