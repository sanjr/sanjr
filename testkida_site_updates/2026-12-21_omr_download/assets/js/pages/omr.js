// OMR-mode test engine: the question booklet and an MPSC-style answer sheet (OMR).
// Uses the same API as attempt.js (attempt_payload, save_answers, submit_attempt), so scoring,
// rank and result.html stay exactly as they are.
(function () {
  var attemptId = Number(TK.param("id"));
  var DEV = "०१२३४५६७८९";
  function dn(n) { return String(n).replace(/[0-9]/g, function (c) { return DEV[c]; }); }
  function esc(s) { return TK.esc(s == null ? "" : String(s)); }
  function $(id) { return document.getElementById(id); }
  function fmt(ms) {
    var s = Math.max(0, Math.floor(ms / 1000)), h = Math.floor(s / 3600), m = Math.floor((s % 3600) / 60), sec = s % 60;
    return (h ? h + ":" : "") + String(m).padStart(2, "0") + ":" + String(sec).padStart(2, "0");
  }

  // A practice roll number and booklet series for this attempt (the candidate must copy them onto the OMR)
  var SERIES = ["A", "B", "C", "D"];
  var ROLL = String(10000000 + ((attemptId * 7919 + 1234567) % 90000000)).slice(0, 8);
  var MY_SERIES = attemptId % 4;
  var ME = null;   // the signed-in student (name printed on the downloaded sheet)

  function sheetHtml(n) {
    var roll = "";
    for (var c = 0; c < 8; c++) {
      var col = '<div class="omr-rcol"><div class="omr-wbox" data-col="' + c + '"></div>';
      for (var d = 0; d < 10; d++) col += '<button type="button" class="omr-b sm" data-k="r' + c + '" data-v="' + d + '">' + d + "</button>";
      roll += col + "</div>";
    }
    var ser = "";
    SERIES.forEach(function (s, i) { ser += '<label class="omr-ser"><span>' + s + '</span><button type="button" class="omr-b sm" data-k="s" data-v="' + i + '">' + s + "</button></label>"; });
    var blocks = "";
    for (var b = 0; b < n; b += 5) {
      var rows = "";
      for (var i = b; i < Math.min(n, b + 5); i++) {
        rows += '<div class="omr-row" id="omr-row-' + i + '"><span class="omr-no">' + (i + 1) + "</span>";
        for (var o = 0; o < 4; o++) rows += '<button type="button" class="omr-b" data-k="q' + i + '" data-v="' + o + '" aria-label="प्रश्न ' + (i + 1) + " पर्याय " + (o + 1) + '">' + (o + 1) + "</button>";
        rows += "</div>";
      }
      blocks += '<div class="omr-block">' + rows + "</div>";
    }
    return '<div class="omr-sheet" id="omr-sheet">' +
      '<div class="omr-title">सराव उत्तरपत्रिका (OMR)<small>MPSC पद्धत · काळ्या शाईच्या पेनने भरल्याप्रमाणे</small></div>' +
      '<div class="omr-headgrid"><div class="omr-box"><div class="omr-lbl">परीक्षा क्रमांक (Roll No.)</div><div class="omr-roll">' + roll + "</div></div>" +
      '<div class="omr-box"><div class="omr-lbl">प्रश्नपुस्तिका संच</div><div class="omr-sers">' + ser + "</div>" +
      '<div class="omr-lbl" style="margin-top:10px">सोडवलेले प्रश्न</div><div class="omr-count" id="omr-count">0 / ' + n + "</div></div></div>" +
      '<div class="omr-colhead"><span></span><span>1</span><span>2</span><span>3</span><span>4</span></div>' +
      '<div class="omr-answers">' + blocks + "</div></div>";
  }

  function bookletHtml(qs, watermark) {
    var body = qs.map(function (q, i) {
      var opts = q.image ? "" : '<ol class="omr-opts">' + q.options.map(function (o, j) {
        return "<li><b>(" + (j + 1) + ")</b> " + esc(o) + "</li>";
      }).join("") + "</ol>";
      var text = q.image ? '<img class="omr-qimg" src="' + esc(TK.url(q.image)) + '" alt="' + esc(q.text) + '" loading="lazy" draggable="false">'
        : '<div class="omr-qtext">' + esc(q.text) + "</div>";
      return '<div class="omr-q" id="omr-q-' + i + '"><div class="omr-qhead"><span class="omr-qn">' + (i + 1) + '.</span>' +
        '<button type="button" class="omr-goto" data-i="' + i + '">OMR वर भरा →</button></div>' + text + opts + "</div>";
    }).join("");
    return '<div class="omr-booklet" id="omr-booklet">' + (TK.watermark ? TK.watermark(watermark, 40) : "") +
      '<div class="omr-bhead"><div class="omr-series">संच<b>' + SERIES[MY_SERIES] + "</b></div>" +
      '<div><div class="omr-btitle">प्रश्नपुस्तिका</div><div class="omr-bsub">एकूण प्रश्न : ' + dn(qs.length) + "</div></div>" +
      '<div class="omr-admit"><small>तुमचा परीक्षा क्रमांक</small><b>' + ROLL + "</b></div></div>" +
      '<div class="omr-note">हा परीक्षा क्रमांक आणि संच उत्तरपत्रिकेवर (OMR) अचूक भरा. उत्तरे फक्त OMR वर नोंदवली जातात.</div>' +
      body + "</div>";
  }

  function shell(title, n, qs, watermark) {
    return '<div class="omr-app no-select protected">' +
      '<div class="omr-bar"><div class="omr-bar-in"><div class="omr-bar-title">' + esc(title) + '<span class="omr-tag">OMR मोड</span></div>' +
      '<div class="omr-bar-r"><span id="omr-mode-tag" class="omr-mode"></span><div id="omr-timer" class="omr-timer">⏱ --:--</div>' +
      '<button type="button" class="omr-btn omr-btn-acc open-submit">सबमिट</button></div></div></div>' +
      '<div class="omr-tabs"><button type="button" class="on" data-pane="booklet">📄 प्रश्नपुस्तिका</button>' +
      '<button type="button" data-pane="sheet">🔘 उत्तरपत्रिका (OMR) <b class="n-filled">0</b>/' + n + "</button></div>" +
      '<div class="omr-grid" data-show="booklet"><section class="omr-pane omr-pane-b">' + bookletHtml(qs, watermark) + "</section>" +
      '<section class="omr-pane omr-pane-s">' + sheetHtml(n) + "</section></div>" +

      // start screen
      '<div id="omr-start" class="omr-modal open"><div class="omr-dlg">' +
      '<h2>📝 OMR पद्धतीने परीक्षा</h2><p class="omr-muted">प्रत्यक्ष MPSC परीक्षेप्रमाणे : प्रश्न प्रश्नपुस्तिकेत वाचा आणि उत्तर उत्तरपत्रिकेवर (OMR) योग्य गोल भरून नोंदवा.</p>' +
      '<ul class="omr-rules"><li>आधी OMR वर <b>परीक्षा क्रमांक ' + ROLL + "</b> आणि <b>संच " + SERIES[MY_SERIES] + "</b> भरा.</li>" +
      "<li>प्रत्येक प्रश्नासाठी फक्त <b>एकच</b> गोल भरा. एकापेक्षा जास्त गोल भरल्यास उत्तर <b>चुकीचे</b> धरले जाते.</li>" +
      "<li>प्रश्नपुस्तिकेतील पर्यायावर टॅप केल्याने उत्तर नोंदवले जात नाही; उत्तर फक्त OMR वर नोंदवा.</li></ul>" +
      '<div class="omr-modes"><label class="omr-modeopt"><input type="radio" name="omr-mode" value="strict" checked><span><b>🔒 कडक MPSC नियम</b><small>भरलेला गोल खोडता येत नाही (पेनप्रमाणे)</small></span></label>' +
      '<label class="omr-modeopt"><input type="radio" name="omr-mode" value="practice"><span><b>✏️ सराव मोड</b><small>भरलेल्या गोलावर पुन्हा टॅप करून खोडता येतो</small></span></label></div>' +
      '<button type="button" id="omr-begin" class="omr-btn omr-btn-pri omr-btn-block">परीक्षा सुरू करा</button></div></div>' +

      // submit confirmation
      '<div id="omr-submit" class="omr-modal"><div class="omr-dlg"><h2>उत्तरपत्रिका जमा करायची?</h2><div class="omr-stats" id="omr-sstats"></div>' +
      '<div id="omr-swarn" class="omr-warn"></div><p class="omr-muted">🔒 जमा केल्यानंतर उत्तरे बदलता येणार नाहीत.</p>' +
      '<div class="omr-actions"><button type="button" id="omr-cancel" class="omr-btn">मागे जा</button>' +
      '<button type="button" class="omr-btn omr-btn-pri do-submit">जमा करा</button></div></div></div>' +

      // OMR report after submit
      '<div id="omr-report" class="omr-modal"><div class="omr-dlg"><h2>📋 OMR अहवाल</h2><div id="omr-rbody"></div>' +
      '<div class="omr-dl"><button type="button" id="omr-dl-pdf" class="omr-btn omr-btn-ghost">📥 OMR PDF डाउनलोड</button>' +
      '<button type="button" id="omr-dl-png" class="omr-btn omr-btn-ghost">🖼️ OMR इमेज (PNG)</button></div>' +
      '<button type="button" id="omr-result" class="omr-btn omr-btn-pri omr-btn-block">गुण व निकाल पहा →</button></div></div>' +
      '<div id="omr-toast" class="omr-toast"></div></div>';
  }

  function run(data) {
    var qs = data.questions, n = qs.length;
    var LKEY = "tk_omr_" + attemptId;
    var st = { mode: null, fill: {}, t: {}, started: Date.now() };   // fill: key -> [values]
    try { var saved = JSON.parse(localStorage.getItem(LKEY) || "null"); if (saved && saved.fill) st = saved; } catch (e) {}
    // answers already on the server (e.g. after a reload on another device)
    var srv = data.answers || {};
    qs.forEach(function (q, i) { if (srv[q.id] !== undefined && !st.fill["q" + i]) st.fill["q" + i] = [Number(srv[q.id])]; });

    var untimed = data.remaining_ms == null, deadline = untimed ? Infinity : Date.now() + data.remaining_ms;
    var dirty = false, submitted = false, saveTimer = null, toastTimer = null;

    function keep() { try { localStorage.setItem(LKEY, JSON.stringify(st)); } catch (e) {} }
    function answers() {   // only single, clear marks go to the server; a row with 2+ marks is invalid
      var a = {};
      qs.forEach(function (q, i) { var f = st.fill["q" + i]; if (f && f.length === 1) a[q.id] = f[0]; });
      return a;
    }
    function changed() { dirty = true; keep(); clearTimeout(saveTimer); saveTimer = setTimeout(save, 800); }
    function save(leaving) {
      if (!dirty || submitted) return;
      dirty = false;
      TK.rpc("save_answers", { p_attempt: attemptId, p_answers: answers() }, { keepalive: leaving === true }).catch(function () { dirty = true; });
    }
    function toast(msg) {
      var el = $("omr-toast"); el.textContent = msg; el.classList.add("on");
      clearTimeout(toastTimer); toastTimer = setTimeout(function () { el.classList.remove("on"); }, 2600);
    }

    function paint() {
      document.querySelectorAll(".omr-b").forEach(function (b) {
        var f = st.fill[b.dataset.k] || [];
        b.classList.toggle("on", f.indexOf(Number(b.dataset.v)) >= 0);
      });
      for (var c = 0; c < 8; c++) {
        var f = st.fill["r" + c] || [];
        document.querySelector('.omr-wbox[data-col="' + c + '"]').textContent = f.length === 1 ? f[0] : f.length > 1 ? "?" : "";
      }
      var filled = 0;
      qs.forEach(function (q, i) {
        var f = st.fill["q" + i] || [];
        if (f.length) filled++;
        var row = $("omr-row-" + i); row.classList.toggle("multi", f.length > 1);
        var g = document.querySelector('.omr-goto[data-i="' + i + '"]');
        if (g) { g.classList.toggle("done", f.length > 0); g.textContent = f.length > 1 ? "⚠ एकापेक्षा जास्त गोल" : f.length ? "✓ OMR वर भरले" : "OMR वर भरा →"; }
      });
      document.querySelectorAll(".n-filled").forEach(function (e) { e.textContent = filled; });
      $("omr-count").textContent = filled + " / " + n;
    }

    function tap(b) {
      if (submitted || !st.mode) return;
      var k = b.dataset.k, v = Number(b.dataset.v), f = st.fill[k] || [];
      var has = f.indexOf(v) >= 0;
      if (has) {
        if (st.mode === "strict") return toast("🔒 कडक नियम : भरलेला गोल खोडता येत नाही");
        f.splice(f.indexOf(v), 1);
      } else {
        if (f.length && st.mode === "practice" && k.charAt(0) !== "q") f = [];          // practice: header columns switch value
        f.push(v);
        if (f.length === 2 && k.charAt(0) === "q") toast("⚠ प्रश्न " + (Number(k.slice(1)) + 1) + " : एकापेक्षा जास्त गोल - उत्तर चुकीचे धरले जाईल");
        if (k.charAt(0) === "q") st.t[k] = Date.now() - st.started;
      }
      if (f.length) st.fill[k] = f; else delete st.fill[k];
      b.classList.add("ink"); setTimeout(function () { b.classList.remove("ink"); }, 350);
      paint();
      if (k.charAt(0) === "q") changed(); else keep();
    }

    var scrollPos = {};
    function show(pane) {
      var grid = document.querySelector(".omr-grid"), cur = grid.dataset.show;
      if (cur === pane) return;
      scrollPos[cur] = window.scrollY;
      grid.dataset.show = pane;
      window.scrollTo(0, scrollPos[pane] || 0);
      document.querySelectorAll(".omr-tabs button").forEach(function (t) { t.classList.toggle("on", t.dataset.pane === pane); });
    }
    function gotoRow(i) {
      show("sheet");
      var row = $("omr-row-" + i);
      row.scrollIntoView({ behavior: "smooth", block: "center" });
      row.classList.remove("flash"); void row.offsetWidth; row.classList.add("flash");
    }

    function stats() {
      var filled = 0, multi = [];
      qs.forEach(function (q, i) { var f = st.fill["q" + i] || []; if (f.length) filled++; if (f.length > 1) multi.push(i + 1); });
      var roll = "", rollOk = true;
      for (var c = 0; c < 8; c++) { var f = st.fill["r" + c] || []; roll += f.length === 1 ? f[0] : "_"; }
      rollOk = roll === ROLL;
      var sf = st.fill.s || [], serOk = sf.length === 1 && sf[0] === MY_SERIES;
      return { filled: filled, empty: n - filled, multi: multi, roll: roll, rollOk: rollOk, serOk: serOk, serGiven: sf.length === 1 ? SERIES[sf[0]] : sf.length ? "एकापेक्षा जास्त" : "भरला नाही" };
    }

    function openSubmit() {
      save();
      var s = stats();
      $("omr-sstats").innerHTML = '<div><b>' + s.filled + "</b><span>गोल भरलेले</span></div><div><b>" + s.empty + "</b><span>न भरलेले</span></div>" +
        '<div class="' + (s.multi.length ? "bad" : "") + '"><b>' + s.multi.length + "</b><span>एकापेक्षा जास्त गोल</span></div>";
      var w = [];
      if (!s.rollOk) w.push("परीक्षा क्रमांक OMR वर अचूक भरलेला नाही.");
      if (!s.serOk) w.push("प्रश्नपुस्तिका संच OMR वर अचूक भरलेला नाही.");
      if (s.multi.length) w.push("प्रश्न " + s.multi.join(", ") + " : एकापेक्षा जास्त गोल.");
      var box = $("omr-swarn"); box.innerHTML = w.map(function (x) { return "⚠️ " + esc(x); }).join("<br>"); box.style.display = w.length ? "" : "none";
      $("omr-submit").classList.add("open");
    }

    function report() {
      var s = stats(), endAt = Math.min(Date.now(), deadline) - st.started, last10 = 0, firstHalf = 0;
      Object.keys(st.t).forEach(function (k) { if (endAt - st.t[k] <= 10 * 60 * 1000) last10++; if (st.t[k] <= endAt / 2) firstHalf++; });
      function line(ok, txt, tip) { return '<div class="omr-rl ' + (ok ? "ok" : "bad") + '"><span>' + (ok ? "✅" : "❌") + "</span><div>" + txt + (tip ? "<small>" + tip + "</small>" : "") + "</div></div>"; }
      var h = line(s.rollOk, "परीक्षा क्रमांक : " + (s.rollOk ? "अचूक भरला" : "चुकीचा भरला (" + s.roll + " ऐवजी " + ROLL + ")"),
          s.rollOk ? "" : "प्रत्यक्ष परीक्षेत चुकीच्या क्रमांकामुळे उत्तरपत्रिका तपासली जाणार नाही.") +
        line(s.serOk, "प्रश्नपुस्तिका संच : " + (s.serOk ? "अचूक (" + SERIES[MY_SERIES] + ")" : s.serGiven + " - बरोबर संच " + SERIES[MY_SERIES]),
          s.serOk ? "" : "संच चुकल्यास उत्तरे दुसऱ्या संचाच्या उत्तरतालिकेने तपासली जाऊ शकतात.") +
        line(!s.multi.length, s.multi.length ? "एकापेक्षा जास्त गोल : प्रश्न " + s.multi.join(", ") : "प्रत्येक प्रश्नासाठी एकच गोल",
          s.multi.length ? "MPSC मध्ये असे उत्तर चूक धरून गुण वजा होतात. येथे ते 'न सोडवलेले' म्हणून मोजले आहे." : "") +
        line(s.empty === 0, "न भरलेले प्रश्न : " + s.empty) +
        '<div class="omr-rl info"><span>⏱</span><div>वेळेचे नियोजन : शेवटच्या १० मिनिटांत ' + last10 + " गोल भरले; पहिल्या अर्ध्या वेळेत " + firstHalf + " गोल." +
        "<small>" + (last10 > n / 3 ? "बरेच गोल शेवटी भरले. प्रत्यक्ष परीक्षेत प्रत्येक पानानंतर OMR भरण्याची सवय लावा." : "छान! OMR नियमितपणे भरले.") + "</small></div></div>";
      $("omr-rbody").innerHTML = h;
      try { localStorage.setItem("tk_omr_report_" + attemptId, JSON.stringify({ at: Date.now(), stats: s, last10: last10 })); } catch (e) {}
      $("omr-submit").classList.remove("open");
      $("omr-report").classList.add("open");
    }

    // ---- Download the filled answer sheet as a picture (PNG) or a PDF that holds only that picture: nothing in it can be edited ----
    function sheetCanvas() {
      var W = 1240, H = 1754, S = 2;                      // A4 at 150 dpi, drawn at 2x for sharp print
      var cv = document.createElement("canvas"); cv.width = W * S; cv.height = H * S;
      var g = cv.getContext("2d"); g.scale(S, S);
      var PINK = "#c2185b", SOFT = "#fde4ef", INK = "#000000", FONT = '"Noto Sans Devanagari","Mukta","Poppins",sans-serif';
      function txt(s, x, y, size, color, align, weight) { g.font = (weight || 600) + " " + size + "px " + FONT; g.fillStyle = color || INK; g.textAlign = align || "left"; g.textBaseline = "middle"; g.fillText(s, x, y); }
      function bub(x, y, r, label, on) {
        g.beginPath(); g.arc(x, y, r, 0, Math.PI * 2);
        if (on) { g.fillStyle = INK; g.fill(); } else { g.fillStyle = "#fff"; g.fill(); g.lineWidth = 1.6; g.strokeStyle = PINK; g.stroke(); txt(label, x, y + 1, r * 1.05, PINK, "center", 600); }
      }
      function fillOf(k) { return st.fill[k] || []; }
      g.fillStyle = "#fff"; g.fillRect(0, 0, W, H);
      // header
      g.fillStyle = PINK; g.fillRect(0, 0, W, 92);
      txt("TestKida – सराव OMR उत्तरपत्रिका", 40, 34, 30, "#fff", "left", 700);
      txt("testkida.com", W - 40, 34, 24, "#fff", "right", 700);
      txt(String(data.title || "").slice(0, 90), 40, 70, 19, "#fff", "left", 500);
      var who = ME && ME.name ? ME.name : "", when = new Date();
      var dt = when.toLocaleDateString("en-IN", { day: "2-digit", month: "2-digit", year: "numeric" }) + " " + when.toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit" });
      txt("विद्यार्थी : " + who, 40, 122, 20, INK, "left", 600);
      txt("दिनांक : " + dt + "   |   चाचणी क्र. : " + attemptId, W - 40, 122, 18, "#333", "right", 500);
      // roll number + series boxes
      var y0 = 150;
      g.fillStyle = SOFT; g.strokeStyle = PINK; g.lineWidth = 2;
      g.fillRect(40, y0, 560, 400); g.strokeRect(40, y0, 560, 400);
      g.fillRect(620, y0, 580, 400); g.strokeRect(620, y0, 580, 400);
      txt("परीक्षा क्रमांक (Roll No.)", 60, y0 + 26, 20, PINK, "left", 700);
      for (var c = 0; c < 8; c++) {
        var x = 90 + c * 62, f = fillOf("r" + c);
        g.fillStyle = "#fff"; g.fillRect(x - 22, y0 + 46, 44, 34); g.strokeRect(x - 22, y0 + 46, 44, 34);
        if (f.length === 1) txt(String(f[0]), x, y0 + 64, 22, INK, "center", 700);
        for (var d = 0; d < 10; d++) bub(x, y0 + 100 + d * 29, 11, String(d), f.indexOf(d) >= 0);
      }
      txt("प्रश्नपुस्तिका संच", 640, y0 + 26, 20, PINK, "left", 700);
      var sf = fillOf("s");
      SERIES.forEach(function (s, i) { txt(s, 680 + i * 80, y0 + 66, 20, PINK, "center", 700); bub(680 + i * 80, y0 + 104, 18, s, sf.indexOf(i) >= 0); });
      var s2 = stats();
      txt("भरलेले गोल : " + s2.filled + " / " + n, 640, y0 + 180, 21, INK, "left", 700);
      txt("न भरलेले : " + s2.empty, 640, y0 + 218, 19, "#333", "left", 600);
      txt("एकापेक्षा जास्त गोल : " + (s2.multi.length ? s2.multi.length + " (प्र. " + s2.multi.slice(0, 8).join(", ") + (s2.multi.length > 8 ? "…" : "") + ")" : "0"), 640, y0 + 254, 19, s2.multi.length ? "#b91c1c" : "#333", "left", 600);
      txt("परीक्षा क्रमांक : " + (s2.rollOk ? "अचूक" : "चुकीचा"), 640, y0 + 292, 19, s2.rollOk ? "#15803d" : "#b91c1c", "left", 600);
      txt("संच : " + (s2.serOk ? "अचूक" : "चुकीचा / न भरलेला"), 640, y0 + 328, 19, s2.serOk ? "#15803d" : "#b91c1c", "left", 600);
      txt("गुण व उत्तरे : testkida.com वरील निकाल पानावर", 640, y0 + 370, 16, "#555", "left", 500);
      // answers grid
      var top = y0 + 430, bottom = H - 80, cols = Math.max(4, Math.ceil(n / 25)), rows = Math.ceil(n / cols);
      var colW = (W - 80) / cols, rowH = Math.min(46, (bottom - top - 30) / rows), r = Math.min(15, rowH * 0.34), step = Math.min(56, (colW - 70) / 4);
      for (var q = 0; q < n; q++) {
        var cc = Math.floor(q / rows), rr = q % rows, cx = 40 + cc * colW, cy = top + 30 + rr * rowH;
        if (rr % 5 === 0) { g.strokeStyle = SOFT; g.lineWidth = 1; g.beginPath(); g.moveTo(cx + 6, cy - rowH / 2); g.lineTo(cx + colW - 10, cy - rowH / 2); g.stroke(); }
        txt(String(q + 1), cx + 44, cy, Math.max(12, r * 1.2), INK, "right", 700);
        var fq = fillOf("q" + q);
        for (var o = 0; o < 4; o++) bub(cx + 70 + o * step, cy, r, String(o + 1), fq.indexOf(o) >= 0);
        if (fq.length > 1) txt("✕", cx + 70 + 4 * step - 8, cy, r * 1.2, "#b91c1c", "left", 700);
      }
      for (var k = 1; k < cols; k++) { g.strokeStyle = PINK; g.lineWidth = 1; g.beginPath(); g.moveTo(40 + k * colW - 6, top); g.lineTo(40 + k * colW - 6, bottom); g.stroke(); }
      // footer
      g.fillStyle = PINK; g.fillRect(0, H - 50, W, 50);
      txt("सराव उत्तरपत्रिका – फक्त अभ्यासासाठी  |  testkida.com", W / 2, H - 25, 20, "#fff", "center", 700);
      // watermark over everything
      g.save(); g.globalAlpha = 0.09; g.fillStyle = "#1e3a8a"; g.font = "800 54px " + FONT; g.textAlign = "center"; g.textBaseline = "middle";
      g.translate(W / 2, H / 2); g.rotate(-Math.PI / 6);
      for (var wy = -1400; wy <= 1400; wy += 190) for (var wx = -1400; wx <= 1400; wx += 470) g.fillText("testkida.com", wx + ((wy / 190) % 2 ? 235 : 0), wy);
      g.restore();
      return cv;
    }
    function saveBlob(blob, name) {
      var a = document.createElement("a"), url = URL.createObjectURL(blob);
      a.href = url; a.download = name; document.body.appendChild(a); a.click();
      setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 4000);
    }
    function pdfFromJpeg(jpeg, pw, ph) {          // one A4 page holding one JPEG picture
      var enc = new TextEncoder(), parts = [], off = 0, xref = [];
      function add(x) { var b = typeof x === "string" ? enc.encode(x) : x; parts.push(b); off += b.length; }
      function obj(i, body, stream) {
        xref[i] = off; add(i + " 0 obj\n" + body);
        if (stream) { add("\nstream\n"); add(stream); add("\nendstream"); }
        add("\nendobj\n");
      }
      var draw = enc.encode("q 595.28 0 0 841.89 0 0 cm /Im0 Do Q");
      add("%PDF-1.4\n%\xE2\xE3\xCF\xD3\n");
      obj(1, "<< /Type /Catalog /Pages 2 0 R >>");
      obj(2, "<< /Type /Pages /Kids [3 0 R] /Count 1 >>");
      obj(3, "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595.28 841.89] /Resources << /XObject << /Im0 4 0 R >> >> /Contents 5 0 R >>");
      obj(4, "<< /Type /XObject /Subtype /Image /Width " + pw + " /Height " + ph + " /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length " + jpeg.length + " >>", jpeg);
      obj(5, "<< /Length " + draw.length + " >>", draw);
      var x = off, t = "xref\n0 6\n0000000000 65535 f \n";
      for (var i = 1; i <= 5; i++) t += String(xref[i]).padStart(10, "0") + " 00000 n \n";
      add(t + "trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n" + x + "\n%%EOF");
      return new Blob(parts, { type: "application/pdf" });
    }
    function download(kind) {
      var cv = sheetCanvas(), name = "TestKida_OMR_" + attemptId;
      if (kind === "png") return cv.toBlob(function (b) { saveBlob(b, name + ".png"); }, "image/png");
      cv.toBlob(function (b) {
        b.arrayBuffer().then(function (buf) { saveBlob(pdfFromJpeg(new Uint8Array(buf), cv.width, cv.height), name + ".pdf"); });
      }, "image/jpeg", 0.92);
    }

    function submit() {
      if (submitted) return;
      submitted = true;
      document.querySelectorAll(".do-submit").forEach(function (b) { b.disabled = true; b.textContent = "जमा होत आहे…"; });
      var tries = 0;
      (function attempt() {
        TK.rpc("submit_attempt", { p_attempt: attemptId, p_answers: answers() }).then(function () {
          try { localStorage.removeItem(LKEY); } catch (e) {}
          report();
        }).catch(function () {
          if (++tries < 4) return setTimeout(attempt, 1500);
          submitted = false;
          document.querySelectorAll(".do-submit").forEach(function (b) { b.disabled = false; b.textContent = "जमा करा"; });
          alert("उत्तरपत्रिका जमा झाली नाही. इंटरनेट तपासून पुन्हा प्रयत्न करा.");
        });
      })();
    }

    function tick() {
      var el = $("omr-timer");
      if (untimed || !el || submitted) return;
      var left = deadline - Date.now();
      el.textContent = "⏱ " + fmt(left);
      el.classList.toggle("low", left < 5 * 60 * 1000);
      if (left <= 0) { $("omr-start").classList.remove("open"); submit(); }
    }

    function begin(mode) {
      st.mode = mode; keep();
      $("omr-start").classList.remove("open");
      $("omr-mode-tag").textContent = mode === "strict" ? "🔒 कडक" : "✏️ सराव";
    }

    document.querySelectorAll(".omr-b").forEach(function (b) { b.addEventListener("click", function () { tap(b); }); });
    document.querySelectorAll(".omr-goto").forEach(function (b) { b.addEventListener("click", function () { gotoRow(Number(b.dataset.i)); }); });
    document.querySelectorAll(".omr-tabs button").forEach(function (b) { b.addEventListener("click", function () { show(b.dataset.pane); }); });
    $("omr-begin").addEventListener("click", function () { begin(document.querySelector('input[name="omr-mode"]:checked').value); });
    document.querySelectorAll(".open-submit").forEach(function (b) { b.addEventListener("click", openSubmit); });
    $("omr-cancel").addEventListener("click", function () { $("omr-submit").classList.remove("open"); });
    document.querySelectorAll(".do-submit").forEach(function (b) { b.addEventListener("click", submit); });
    $("omr-result").addEventListener("click", function () { TK.go("result.html?id=" + attemptId); });
    $("omr-dl-pdf").addEventListener("click", function () { download("pdf"); });
    $("omr-dl-png").addEventListener("click", function () { download("png"); });
    window.addEventListener("beforeunload", function (e) { if (!submitted) { save(true); e.preventDefault(); e.returnValue = ""; } });
    window.addEventListener("pagehide", function () { save(true); });
    document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") save(true); });

    if (st.mode) begin(st.mode);
    paint();
    if (untimed) $("omr-timer").textContent = "∞ वेळेची मर्यादा नाही";
    tick();
    if (!untimed) setInterval(tick, 1000);
    setInterval(save, 10000);
  }

  TK.ready.then(function (u) {
    return TK.rpc("attempt_payload", { p_attempt: attemptId }).catch(function (e) {
      if (!u) { location.href = TK.url("login.html?next=" + encodeURIComponent(TK.currentPath())); return new Promise(function () {}); }
      throw e;
    }).then(function (data) {
      if (data.submitted) return TK.go("result.html?id=" + attemptId);
      TK.setTitle(data.title + " (OMR)");
      var f = $("site-footer"); if (f) f.style.display = "none";
      document.body.classList.add("in-test", "in-omr");
      ME = u || null;
      TK.app(shell(data.title, data.questions.length, data.questions, u ? u.name + " · " + u.email : ""));
      if (TK.protect) TK.protect();
      run(data);
    });
  }).catch(TK.fail);
})();
