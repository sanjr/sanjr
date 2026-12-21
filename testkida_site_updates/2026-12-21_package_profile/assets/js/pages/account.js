TK.requireLogin().then(function (u) {
  var t = TK.t;
  var E = TK.esc, ini = (u.name || "?").trim().charAt(0).toUpperCase();
  function line(label, value) { return '<div class="acc-row"><span>' + label + "</span><b>" + value + "</b></div>"; }
  TK.app('<div class="acc-wrap"><h1 class="h1">' + t("acc.title") + "</h1>" +
    '<div class="card pad acc-card acc-profile"><div class="acc-head"><span class="acc-ava" aria-hidden="true">' + E(ini) + '</span><div><div class="acc-name">' + E(u.name) +
    '</div><div class="small muted">' + E(u.email) + "</div></div></div>" +
    line(t("acc.name").replace(/:$/, ""), E(u.name)) + line(t("acc.email").replace(/:$/, ""), E(u.email)) + (u.phone ? line(t("acc.mobile").replace(/:$/, ""), E(u.phone)) : "") +
    (u.device ? line(t("acc.device").replace(/:$/, ""), "📱 " + E(u.device)) + '<p class="small muted" style="margin:6px 0 0">' + t("acc.deviceNote") + "</p>" : "") + "</div>" +
    '<div id="acc-packs"></div>' +
    '<form id="pw" class="card pad acc-card"><h2 class="acc-h2">🔒 ' + t("acc.change") + "</h2>" +
    '<div class="field"><label class="label">' + t("acc.current") + '</label><input name="current" type="password" required class="input" autocomplete="current-password"></div>' +
    '<div class="field"><label class="label">' + t("auth.newPassword") + '</label><input name="password" type="password" required minlength="8" class="input" autocomplete="new-password"></div>' +
    '<div id="msg"></div><button class="btn btn-primary">' + t("acc.update") + "</button></form>" +
    '<div class="card acc-card acc-actions">' +
    '<a class="acc-act" href="contact.html"><span class="acc-ico">💬</span><span><b>' + t("acc.help") + "</b><small>" + t("acc.helpSub") + '</small></span><span class="acc-arr" aria-hidden="true">›</span></a>' +
    '<button id="acc-logout" class="acc-act acc-out" type="button"><span class="acc-ico">' + TK.icon("logout") + "</span><span><b>" + t("acc.logout") + "</b><small>" + t("acc.logoutSub") +
    '</small></span><span class="acc-arr" aria-hidden="true">›</span></button></div></div>');
  document.getElementById("acc-logout").addEventListener("click", TK.logout);

  // My courses: when each was bought and until when it is valid
  var L = {
    mr: { h: "माझे पॅकेजेस", bought: "खरेदी दिनांक", till: "वैधता संपते", life: "आजीवन", left: "{n} दिवस बाकी", today: "आज शेवटचा दिवस", exp: "वैधता संपली", open: "उघडा" },
    en: { h: "My packages", bought: "Purchased on", till: "Valid till", life: "Lifetime", left: "{n} days left", today: "Last day today", exp: "Expired", open: "Open" },
    hi: { h: "मेरे पैकेज", bought: "खरीद तिथि", till: "वैधता समाप्त", life: "आजीवन", left: "{n} दिन बाकी", today: "आज आखिरी दिन", exp: "वैधता समाप्त", open: "खोलें" }
  }[TK.lang] || null;
  if (!L) L = { h: "माझे पॅकेजेस", bought: "खरेदी दिनांक", till: "वैधता संपते", life: "आजीवन", left: "{n} दिवस बाकी", today: "आज शेवटचा दिवस", exp: "वैधता संपली", open: "उघडा" };
  TK.rpc("my_dashboard").then(function (d) {
    var cs = (d && d.courses) || [];
    if (!cs.length) return;
    var DAY = 86400000;
    var rows = cs.map(function (c) {
      var exp = c.expires_at ? new Date(c.expires_at) : null;
      var bought = c.purchased_at || c.bought_at || c.paid_at || c.granted_at || null;
      if (!bought && exp && Number(c.validity_days) > 0) bought = new Date(exp.getTime() - Number(c.validity_days) * DAY).toISOString();
      var left = exp ? Math.ceil((exp.getTime() - Date.now()) / DAY) : null;
      var bad = c.expired || (left !== null && left < 0);
      var pill = !exp ? "♾️ " + L.life : bad ? "⚠️ " + L.exp : left === 0 ? "⏳ " + L.today : "✅ " + L.left.replace("{n}", left);
      var col = bad ? "#dc2626" : left !== null && left <= 15 ? "#d97706" : "#16a34a";
      var href = "package.html?slug=" + encodeURIComponent(c.slug);
      return '<div class="acc-pk" style="padding:12px 0;border-bottom:1px dashed var(--line)">' +
        '<div style="display:flex;justify-content:space-between;align-items:center;gap:10px"><a href="' + href + '" style="font-weight:700;color:var(--ink)">' + E(c.title) + "</a>" +
        '<span style="flex:none;font-size:12.5px;font-weight:700;color:' + col + ";background:color-mix(in srgb," + col + ' 12%,transparent);padding:3px 10px;border-radius:999px">' + pill + "</span></div>" +
        (bought ? line("🛒 " + L.bought, TK.date(bought)) : "") +
        line("🗓 " + L.till, exp ? TK.date(exp.toISOString()) : L.life) + "</div>";
    }).join("");
    var box = document.getElementById("acc-packs");
    if (box) box.innerHTML = '<div class="card pad acc-card"><h2 class="acc-h2">📦 ' + L.h + "</h2>" + rows + "</div>";
  }).catch(function () {});
  document.getElementById("pw").addEventListener("submit", function (e) {
    e.preventDefault();
    var f = e.target;
    TK.rpc("change_password", { current: f.current.value, password: f.password.value }).then(function () {
      f.reset();
      TK.alert("#msg", t("auth.passwordChanged"), "ok");
    }).catch(function (err) { TK.alert("#msg", err.message); });
  });
});
