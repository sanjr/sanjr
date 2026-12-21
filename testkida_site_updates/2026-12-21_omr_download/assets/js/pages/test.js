(function () {
  var t = TK.t, id = Number(TK.param("id"));
  TK.requireLogin().then(function () { return TK.rpc("test_intro", { p_test: id }); }).then(function (d) {
    if (d.locked) return TK.go("package.html?slug=" + encodeURIComponent(d.slug) + "&buy=1");
    var x = d.test, total = x.n_q * x.marks_per_q;
    TK.setTitle(x.title);
    var past = d.past.map(function (a) {
      return "<tr><td>" + TK.date(a.started_at) + "</td><td>" + TK.num(a.score) + " / " + TK.num(total) +
        '</td><td><a href="result.html?id=' + a.id + '">' + t("ti.viewResult") + "</a></td></tr>";
    }).join("");
    TK.app('<a href="package.html?slug=' + encodeURIComponent(d.package.slug) + '" class="small">← ' + TK.esc(d.package.title) + "</a>" +
      '<div class="card pad" style="margin-top:10px"><h1 class="h1">' + TK.esc(x.title) + "</h1>" +
      '<div class="grid grid-stats mt">' +
      '<div class="tile"><div class="k">' + t("ti.questions") + '</div><div class="v">' + x.n_q + "</div></div>" +
      '<div class="tile"><div class="k">' + t("ti.time") + '</div><div class="v">' + (Number(x.duration_min) > 0 ? t("ti.min", { n: x.duration_min }) : t("at.noLimit")) + "</div></div>" +
      '<div class="tile"><div class="k">' + t("ti.totalMarks") + '</div><div class="v">' + TK.num(total) + "</div></div>" +
      '<div class="tile"><div class="k">' + t("ti.negative") + '</div><div class="v">' + (Number(x.negative_marks) ? TK.num(x.negative_marks) : t("ti.none")) + "</div></div></div>" +
      '<h2 style="font-size:17px;margin-top:22px">' + t("ti.instructions") + '</h2><ul class="muted" style="font-size:15px">' +
      (x.instructions ? '<li style="white-space:pre-line">' + TK.esc(x.instructions) + "</li>" : "") +
      "<li>" + t("ti.i1", { n: TK.num(x.marks_per_q) }) + (Number(x.negative_marks) ? t("ti.i1neg", { n: TK.num(x.negative_marks) }) : "") + "</li>" +
      "<li>" + t("ti.i2") + "</li><li>" + t("ti.i3") + "</li><li>" + t("ti.i4") + "</li></ul>" +
      '<div id="msg"></div><button id="start" class="btn btn-primary btn-block btn-lg" style="margin-top:22px" ' + (x.n_q ? "" : "disabled") + ">" +
      (x.n_q ? t("ti.start") : t("ti.noQ")) + "</button>" +
      (x.n_q ? '<button id="start-omr" class="btn btn-outline btn-block btn-lg" style="margin-top:10px">📝 OMR पद्धतीने सोडवा (MPSC प्रमाणे)</button>' +
        '<p class="muted small" style="text-align:center;margin-top:6px">प्रश्नपुस्तिका वाचा आणि उत्तरे MPSC सारख्या उत्तरपत्रिकेवर गोल भरून नोंदवा.</p>' : "") + "</div>" +
      (past ? '<div class="card pad mt"><h2 style="font-size:17px">' + t("ti.past") + '</h2><table class="table mt"><thead><tr><th>' + t("col.date") +
        "</th><th>" + t("col.score") + "</th><th></th></tr></thead><tbody>" + past + "</tbody></table></div>" : ""));
    function startWith(page) {
      return function (e) {
        e.target.disabled = true;
        TK.rpc("start_attempt", { p_test: id }).then(function (aid) { TK.go(page + "?id=" + aid); })
          .catch(function (err) { TK.alert("#msg", err.message); e.target.disabled = false; });
      };
    }
    document.getElementById("start").addEventListener("click", startWith("attempt.html"));
    var omrBtn = document.getElementById("start-omr");
    if (omrBtn) omrBtn.addEventListener("click", startWith("omr.html"));
  }).catch(TK.fail);
})();
