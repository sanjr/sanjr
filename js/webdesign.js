/* =========================================================
   COPA MCQ – Web Design: HTML Basic to Advanced (70 practicals)
   Study Material → web-design.html.  Data: js/webdesign-data.js
   Each practical: 1 Title · 2 Aim · 3 Complete source code · 4 Expected output (live) · 5 Result
   Called by js/study-hub.js:  window.COPA_WEBD(root, heroHtml)
   ========================================================= */
(function () {
  "use strict";
  const C = window.COPA, esc = C.esc, LG = C.lang, P = window.COPA_WEBDESIGN || [];
  const TX = {
    en: { lv: ["", "Level 1 – Basic", "Level 2 – Intermediate", "Level 3 – Advanced"], lvS: ["", "Programs 1–20", "Programs 21–45", "Programs 46–70"], all: "All 70", search: "Search practical… e.g. table, form, gallery",
      program: "Program", s1: "Practical Title", s2: "Aim", s3: "Complete HTML Source Code", s4: "Expected Output", s5: "Practical Result", note: "Note", ex: "Practical Exercise",
      copy: "Copy code", copied: "Code copied", dl: "Download", live: "Open in Live Practice", print: "Print practical", done: "Mark as completed", isDone: "Completed", prev: "Previous", next: "Next", open: "Open practical",
      howT: "How to do every practical", how: ["Open Notepad or VS Code.", "Type the code yourself (do not copy-paste) – it builds real practice.", "Save the file with the .html extension, e.g. program1.html.", "Open the file in Chrome browser and check the output.", "Write the Title, Aim, Code, Output and Result in your practical record book."],
      progress: "{a} of 70 practicals completed", none: "No practical found – try another word.", files: "files", imgPh: "Picture placeholder – put the image file in the same folder",
      result: (p) => "The HTML program “" + p.t + "” was typed, saved with the .html extension and opened in the web browser. The expected output was displayed correctly. Hence the aim – " + p.aim.charAt(0).toLowerCase() + p.aim.slice(1).replace(/\.$/, "") + " – has been achieved successfully.",
      outNote: "This is the real output of the code above. Click buttons, fill forms and hover to try it." },
    hi: { lv: ["", "लेवल 1 – बेसिक", "लेवल 2 – इंटरमीडिएट", "लेवल 3 – एडवांस"], lvS: ["", "प्रोग्राम 1–20", "प्रोग्राम 21–45", "प्रोग्राम 46–70"], all: "सभी 70", search: "प्रैक्टिकल खोजें… जैसे table, form, gallery",
      program: "प्रोग्राम", s1: "प्रैक्टिकल शीर्षक", s2: "उद्देश्य (Aim)", s3: "पूरा HTML सोर्स कोड", s4: "अपेक्षित आउटपुट", s5: "प्रैक्टिकल परिणाम", note: "टिप्पणी", ex: "प्रैक्टिकल अभ्यास",
      copy: "कोड कॉपी करें", copied: "कोड कॉपी हुआ", dl: "डाउनलोड", live: "लाइव प्रैक्टिस में खोलें", print: "प्रैक्टिकल प्रिंट करें", done: "पूरा हुआ मार्क करें", isDone: "पूरा हुआ", prev: "पिछला", next: "अगला", open: "प्रैक्टिकल खोलें",
      howT: "हर प्रैक्टिकल कैसे करें", how: ["Notepad या VS Code खोलें।", "कोड खुद टाइप करें (कॉपी-पेस्ट नहीं) – इससे असली अभ्यास होता है।", "फ़ाइल को .html एक्सटेंशन से सेव करें, जैसे program1.html।", "फ़ाइल को Chrome ब्राउज़र में खोलकर आउटपुट जाँचें।", "Title, Aim, Code, Output और Result अपनी प्रैक्टिकल रिकॉर्ड बुक में लिखें।"],
      progress: "70 में से {a} प्रैक्टिकल पूरे", none: "कोई प्रैक्टिकल नहीं मिला – दूसरा शब्द आज़माएँ।", files: "फ़ाइलें", imgPh: "चित्र – इमेज फ़ाइल उसी फ़ोल्डर में रखें",
      result: (p) => "“" + p.t + "” HTML प्रोग्राम टाइप करके .html एक्सटेंशन से सेव किया गया और वेब ब्राउज़र में खोला गया। अपेक्षित आउटपुट सही रूप से दिखाई दिया। इसलिए प्रैक्टिकल का उद्देश्य सफलतापूर्वक पूरा हुआ।",
      outNote: "यह ऊपर दिए गए कोड का असली आउटपुट है। बटन दबाकर, फ़ॉर्म भरकर और माउस ले जाकर आज़माएँ।" },
    mr: { lv: ["", "लेव्हल 1 – बेसिक", "लेव्हल 2 – इंटरमिजिएट", "लेव्हल 3 – ॲडव्हान्स"], lvS: ["", "प्रोग्राम 1–20", "प्रोग्राम 21–45", "प्रोग्राम 46–70"], all: "सर्व 70", search: "प्रॅक्टिकल शोधा… उदा. table, form, gallery",
      program: "प्रोग्राम", s1: "प्रॅक्टिकल शीर्षक", s2: "उद्देश (Aim)", s3: "पूर्ण HTML सोर्स कोड", s4: "अपेक्षित आउटपुट", s5: "प्रॅक्टिकल निकाल", note: "टीप", ex: "प्रॅक्टिकल सराव",
      copy: "कोड कॉपी करा", copied: "कोड कॉपी झाला", dl: "डाउनलोड", live: "लाइव्ह प्रॅक्टिसमध्ये उघडा", print: "प्रॅक्टिकल प्रिंट करा", done: "पूर्ण झाले म्हणून मार्क करा", isDone: "पूर्ण झाले", prev: "मागील", next: "पुढील", open: "प्रॅक्टिकल उघडा",
      howT: "प्रत्येक प्रॅक्टिकल कसे करावे", how: ["Notepad किंवा VS Code उघडा.", "Code स्वतः Type करा (Copy-Paste नको) – त्याने खरा सराव होतो.", "File .html Extension ने Save करा, उदा. program1.html.", "File Chrome Browser मध्ये उघडून Output तपासा.", "Title, Aim, Code, Output आणि Result तुमच्या प्रॅक्टिकल रेकॉर्ड बुकमध्ये लिहा."],
      progress: "70 पैकी {a} प्रॅक्टिकल पूर्ण", none: "प्रॅक्टिकल सापडले नाही – दुसरा शब्द वापरा.", files: "फाईल्स", imgPh: "चित्र – Image फाईल त्याच Folder मध्ये ठेवा",
      result: (p) => "“" + p.t + "” हा HTML प्रोग्राम Type करून .html Extension ने Save केला आणि Web Browser मध्ये उघडला. अपेक्षित Output बरोबर दिसला. म्हणून प्रॅक्टिकलचा उद्देश यशस्वीरित्या पूर्ण झाला.",
      outNote: "हा वरील Code चा खरा Output आहे. Buttons दाबून, Forms भरून आणि Mouse नेऊन करून पहा." }
  };
  const X = TX[LG] || TX.en;
  const LVC = { 1: "#16a34a", 2: "#d97706", 3: "#dc2626" };
  const pad2 = (n) => String(n).padStart(2, "0");
  const store = { get() { try { return JSON.parse(localStorage.getItem("copa_wd_done") || "{}"); } catch (e) { return {}; } }, set(v) { try { localStorage.setItem("copa_wd_done", JSON.stringify(v)); } catch (e) { /* */ } } };
  let done = store.get();
  const tagsOf = (p) => {
    const all = p.f.map((f) => f[1]).join("\n").toLowerCase(), t = [];
    if (/<table/.test(all)) t.push("Table"); if (/<form|<input/.test(all)) t.push("Form"); if (/<style|style\.css|style="/.test(all)) t.push("CSS");
    if (/<script/.test(all)) t.push("JavaScript"); if (/<img|<audio|<video|<iframe/.test(all)) t.push("Media"); if (p.f.length > 1) t.push(p.f.length + " " + X.files);
    return t;
  };
  const lines = (code) => "<code>" + String(code).split("\n").map((l) => "<span>" + (esc(l) || " ") + "</span>").join("") + "</code>";

  /* ---------- output frame ---------- */
  let token = 0;
  const PH = (name) => "data:image/svg+xml;charset=utf-8," + encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="250" viewBox="0 0 400 250"><rect width="400" height="250" fill="#e8eef9"/><rect x="8" y="8" width="384" height="234" fill="none" stroke="#9db4e0" stroke-width="3" stroke-dasharray="10 8"/><text x="200" y="118" text-anchor="middle" font-family="Arial" font-size="26" fill="#1554e0">🖼 ' + name.replace(/[<&]/g, "") + '</text><text x="200" y="152" text-anchor="middle" font-family="Arial" font-size="15" fill="#5b6b8c">' + X.imgPh.replace(/[<&]/g, "") + "</text></svg>");
  function docFor(p, name, tk) {
    const file = p.f.find((f) => f[0] === name) || p.f[0];
    let html = file[1];
    const css = p.f.find((f) => f[0] === "style.css");
    if (css) html = html.replace(/<link[^>]+href=["']style\.css["'][^>]*>/i, "<style>\n" + css[1] + "\n</style>");
    const helper = "<script>(function(){var T=" + JSON.stringify(String(tk)) + ",PH=" + JSON.stringify(PH("@@")) + ";" +
      "document.addEventListener('error',function(e){var t=e.target;if(t&&t.tagName==='IMG'&&!t.dataset.ph){t.dataset.ph=1;var n=(t.getAttribute('src')||'image').split('/').pop();t.src=PH.replace(encodeURIComponent('@@'),encodeURIComponent(n));}},true);" +
      "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'';if(h.charAt(0)==='#')return;" +
      "if(/^[\\w.-]+\\.html$/i.test(h)){e.preventDefault();parent.postMessage({__wd:T,go:h},'*');return;}if(/^(https?:|mailto:|tel:)/i.test(h)){e.preventDefault();window.open(h,'_blank','noopener');}},true);" +
      "document.addEventListener('submit',function(e){if(!e.defaultPrevented)e.preventDefault();});})();<\/script>";
    return /<head[^>]*>/i.test(html) ? html.replace(/<head[^>]*>/i, (m) => m + helper) : helper + html;
  }
  let onGo = null;
  window.addEventListener("message", (e) => { const d = e.data; if (d && d.__wd === String(token) && onGo) onGo(d.go); });

  window.COPA_WEBD = function (root, hero) {
    let lv = 0, q = "";
    root.innerHTML = hero +
      '<section class="wd-how"><div class="t"><span class="ic"><i class="fa-solid fa-list-ol"></i></span><b>' + esc(X.howT) + '</b></div><ol>' + X.how.map((h) => "<li>" + esc(h) + "</li>").join("") + "</ol></section>" +
      '<div class="wd-levels">' + [1, 2, 3].map((k) => '<button type="button" class="wd-lv" data-lv="' + k + '" style="--c:' + LVC[k] + '"><span class="n">' + P.filter((p) => p.lv === k).length + "</span><span><b>" + esc(X.lv[k]) + "</b><small>" + esc(X.lvS[k]) + '</small></span><span class="pg"><i id="wdP' + k + '"></i></span></button>').join("") + "</div>" +
      '<div class="wd-bar"><div class="wd-chips"><button type="button" data-v="0">' + esc(X.all) + "</button>" + [1, 2, 3].map((k) => '<button type="button" data-v="' + k + '" style="--c:' + LVC[k] + '">' + esc(X.lv[k].split(" – ")[0]) + "</button>").join("") + "</div>" +
        '<div class="sh-search grow"><i class="fa-solid fa-magnifying-glass"></i><input class="input" id="wdS" placeholder="' + esc(X.search) + '"></div><span class="wd-prog" id="wdPr"></span></div>' +
      '<div class="wd-grid" id="wdG"></div>';
    const list = () => P.filter((p) => (!lv || p.lv === lv) && (!q || (p.n + " " + p.t + " " + p.aim + " " + p.f.map((f) => f[1]).join(" ")).toLowerCase().indexOf(q) > -1));
    function draw() {
      root.querySelectorAll(".wd-chips [data-v]").forEach((b) => b.classList.toggle("on", +b.dataset.v === lv));
      root.querySelectorAll(".wd-lv").forEach((b) => b.classList.toggle("on", +b.dataset.lv === lv));
      const n = P.filter((p) => done[p.n]).length;
      document.getElementById("wdPr").innerHTML = '<i class="fa-solid fa-circle-check"></i> ' + esc(X.progress.replace("{a}", n));
      [1, 2, 3].forEach((k) => { const L = P.filter((p) => p.lv === k); document.getElementById("wdP" + k).style.width = (L.filter((p) => done[p.n]).length / L.length * 100) + "%"; });
      const L = list();
      document.getElementById("wdG").innerHTML = L.length ? L.map((p, i) => '<button type="button" class="wd-card' + (done[p.n] ? " done" : "") + '" data-n="' + p.n + '" style="--c:' + LVC[p.lv] + ";--d:" + Math.min(i, 24) * 20 + 'ms">' +
        '<span class="no"><small>' + esc(X.program) + "</small>" + pad2(p.n) + "</span><span class=\"tx\"><b>" + esc(p.t) + "</b><small>" + esc(p.aim) + '</small><span class="tags">' + tagsOf(p).map((t) => "<i>" + esc(t) + "</i>").join("") + "</span></span>" +
        (done[p.n] ? '<span class="ok" title="' + esc(X.isDone) + '"><i class="fa-solid fa-circle-check"></i></span>' : "") + '<span class="go"><i class="fa-solid fa-arrow-right"></i></span></button>').join("")
        : '<p class="wd-none">' + esc(X.none) + "</p>";
    }
    root.addEventListener("click", (e) => {
      const b = e.target.closest(".wd-lv"); if (b) { lv = lv === +b.dataset.lv ? 0 : +b.dataset.lv; draw(); document.getElementById("wdG").scrollIntoView({ behavior: "smooth", block: "start" }); return; }
      const c = e.target.closest(".wd-chips [data-v]"); if (c) { lv = +c.dataset.v; draw(); return; }
      const card = e.target.closest(".wd-card"); if (card) open(+card.dataset.n);
    });
    document.getElementById("wdS").addEventListener("input", (e) => { q = e.target.value.trim().toLowerCase(); draw(); });
    draw();

    function open(n) {
      const p = P.find((x) => x.n === n); if (!p) return;
      const L = list(), i = L.findIndex((x) => x.n === n), prev = L[i - 1] || P[n - 2], next = L[i + 1] || P[n];
      const main = p.f[0][0];
      const m = C.modal('<button class="close" data-close aria-label="Close"><i class="fa-solid fa-xmark"></i></button>' +
        '<article class="wd-view" style="--c:' + LVC[p.lv] + '">' +
          '<header><span class="big"><small>' + esc(X.program) + "</small>" + pad2(p.n) + '</span><div><span class="lvb">' + esc(X.lv[p.lv]) + "</span><h2>" + esc(p.t) + "</h2></div></header>" +
          '<section class="wd-s"><h3><span>1</span>' + esc(X.s1) + "</h3><p class=\"tt\">" + esc(X.program) + " " + p.n + " – " + esc(p.t) + "</p></section>" +
          '<section class="wd-s"><h3><span>2</span>' + esc(X.s2) + "</h3><p>" + esc(p.aim) + "</p></section>" +
          '<div class="wd-two"><section class="wd-s code"><h3><span>3</span>' + esc(X.s3) + '</h3><div class="wd-code"><div class="bar">' + p.f.map((f, k) => '<button type="button" data-f="' + esc(f[0]) + '" class="' + (k ? "" : "on") + '"><i class="fa-' + (/\.css$/.test(f[0]) ? "brands fa-css3-alt" : "brands fa-html5") + '"></i> ' + esc(f[0]) + "</button>").join("") +
              '<span class="sp"></span><button type="button" class="act" data-copy><i class="fa-regular fa-copy"></i> <span>' + esc(X.copy) + '</span></button><button type="button" class="act" data-dl><i class="fa-solid fa-download"></i> <span>' + esc(X.dl) + "</span></button></div>" +
              p.f.map((f, k) => '<pre data-p="' + esc(f[0]) + '"' + (k ? " hidden" : "") + ">" + lines(f[1]) + "</pre>").join("") + "</div></section>" +
            '<section class="wd-s out"><h3><span>4</span>' + esc(X.s4) + '</h3><div class="wd-out"><div class="bar"><span class="dots"><i></i><i></i><i></i></span><span class="url"><i class="fa-solid fa-file-code"></i> <b id="wdU">' + esc(main) + '</b></span></div>' +
              '<iframe title="Output" sandbox="allow-scripts allow-modals allow-forms allow-popups allow-popups-to-escape-sandbox allow-same-origin"></iframe></div><p class="hint"><i class="fa-solid fa-hand-pointer"></i> ' + esc(X.outNote) + "</p></section></div>" +
          (p.note ? '<div class="wd-note"><i class="fa-solid fa-lightbulb"></i><div><b>' + esc(X.note) + ":</b> " + esc(p.note) + "</div></div>" : "") +
          '<section class="wd-s res"><h3><span>5</span>' + esc(X.s5) + "</h3><p>" + esc(X.result(p)) + "</p></section>" +
          (p.ex ? '<div class="wd-ex"><i class="fa-solid fa-pen-to-square"></i><div><b>' + esc(X.ex) + ":</b><ul>" + p.ex.split("\n").map((x) => "<li>" + esc(x) + "</li>").join("") + "</ul></div></div>" : "") +
          '<footer><a class="btn btn-primary" href="live-practice.html?wd=' + p.n + '"><i class="fa-solid fa-laptop-code"></i> ' + esc(X.live) + '</a><button type="button" class="btn btn-ghost" data-print><i class="fa-solid fa-print"></i> ' + esc(X.print) + '</button>' +
            '<button type="button" class="btn ' + (done[p.n] ? "btn-ok" : "btn-ghost") + '" data-done><i class="fa-solid fa-circle-check"></i> ' + esc(done[p.n] ? X.isDone : X.done) + '</button><span class="sp"></span>' +
            (prev ? '<button type="button" class="btn btn-ghost" data-go="' + prev.n + '"><i class="fa-solid fa-arrow-left"></i> ' + pad2(prev.n) + "</button>" : "") + (next ? '<button type="button" class="btn btn-ghost" data-go="' + next.n + '">' + pad2(next.n) + ' <i class="fa-solid fa-arrow-right"></i></button>' : "") + "</footer></article>", { wide: true });
      m.el.querySelector(".modal").classList.add("wd-modal");
      history.replaceState(null, "", "#p" + p.n);
      const frame = m.el.querySelector("iframe");
      const show = (name) => { token++; frame.srcdoc = docFor(p, name, token); m.el.querySelector("#wdU").textContent = name; };
      const tab = (name) => { m.el.querySelectorAll("[data-f]").forEach((x) => x.classList.toggle("on", x.dataset.f === name)); m.el.querySelectorAll("[data-p]").forEach((x) => (x.hidden = x.dataset.p !== name)); };
      onGo = (name) => { if (p.f.some((f) => f[0] === name)) { show(name); tab(name); } };
      show(main);
      m.el.querySelectorAll("[data-f]").forEach((b) => b.addEventListener("click", () => { tab(b.dataset.f); if (/\.html$/.test(b.dataset.f)) show(b.dataset.f); }));
      const cur = () => p.f.find((f) => f[0] === m.el.querySelector("[data-f].on").dataset.f);
      m.el.querySelector("[data-copy]").addEventListener("click", () => {
        const s = cur()[1];
        (navigator.clipboard && navigator.clipboard.writeText ? navigator.clipboard.writeText(s) : Promise.reject()).then(() => C.toast(X.copied)).catch(() => {});
      });
      m.el.querySelector("[data-dl]").addEventListener("click", () => {
        const f = cur(), a = document.createElement("a");
        a.href = URL.createObjectURL(new Blob([f[1]], { type: /\.css$/.test(f[0]) ? "text/css" : "text/html" }));
        a.download = f[0] === "index.html" && p.f.length === 1 ? "program" + p.n + ".html" : f[0];
        document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
      });
      m.el.querySelector("[data-done]").addEventListener("click", (ev) => {
        done[p.n] = done[p.n] ? 0 : 1; if (!done[p.n]) delete done[p.n]; store.set(done); draw();
        const b = ev.currentTarget; b.className = "btn " + (done[p.n] ? "btn-ok" : "btn-ghost"); b.innerHTML = '<i class="fa-solid fa-circle-check"></i> ' + esc(done[p.n] ? X.isDone : X.done);
      });
      m.el.querySelector("[data-print]").addEventListener("click", () => printPractical(p));
      m.el.querySelectorAll("[data-go]").forEach((b) => b.addEventListener("click", () => { m.close(); open(+b.dataset.go); }));
      const obs = new MutationObserver(() => { if (!document.body.contains(m.el)) { obs.disconnect(); if (location.hash === "#p" + p.n) history.replaceState(null, "", location.pathname + location.search); } });
      obs.observe(document.body, { childList: true, subtree: true });
    }
    const h = /^#p(\d+)$/.exec(location.hash || ""); if (h) open(+h[1]);
    window.addEventListener("hashchange", () => { const k = /^#p(\d+)$/.exec(location.hash || ""); if (k && !document.querySelector(".wd-modal")) open(+k[1]); });
  };

  /* practical record print-out */
  function printPractical(p) {
    const w = window.open("", "_blank"); if (!w) return;
    const sec = (n, t, body) => "<h3>" + n + ". " + esc(t) + "</h3>" + body;
    w.document.write("<!doctype html><html><head><meta charset='utf-8'><title>" + esc(X.program + " " + p.n + " – " + p.t) + "</title><style>body{font-family:Arial,sans-serif;margin:28px;color:#111}h1{font-size:22px;margin:0 0 4px}h3{margin:18px 0 6px;font-size:16px;border-bottom:1px solid #999;padding-bottom:3px}" +
      "pre{background:#f6f6f6;border:1px solid #ccc;padding:10px;font:12.5px/1.45 Consolas,monospace;white-space:pre-wrap}.box{height:160px;border:1px dashed #888;display:flex;align-items:center;justify-content:center;color:#888}</style></head><body>" +
      "<h1>" + esc(X.program + " " + p.n) + "</h1>" + sec(1, X.s1, "<p>" + esc(p.t) + "</p>") + sec(2, X.s2, "<p>" + esc(p.aim) + "</p>") +
      sec(3, X.s3, p.f.map((f) => "<p><b>" + esc(f[0]) + "</b></p><pre>" + esc(f[1]) + "</pre>").join("")) + sec(4, X.s4, '<div class="box">Output / Screenshot</div>') +
      sec(5, X.s5, "<p>" + esc(X.result(p)) + "</p>") + (p.note ? "<p><b>" + esc(X.note) + ":</b> " + esc(p.note) + "</p>" : "") +
      "<script>setTimeout(function(){print()},400)<\/script></body></html>");
    w.document.close();
  }
})();
