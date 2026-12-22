/* TestKida growth: ad-visitor mode + Meta Pixel events (2026-12-22)
   Meta Pixel ID खाली दोन अवतरण चिन्हांमध्ये टाका (Events Manager मधील 15-16 अंकी क्रमांक). रिकामा असल्यास Pixel चालत नाही. */
(function () {
  var PIXEL_ID = "";

  // Visitors who came from an ad / Instagram: keep the page simple for this visit
  try {
    if (/[?&](utm_source|fbclid|igsh|igshid)=/i.test(location.search)) sessionStorage.setItem("tk_ad", "1");
    if (sessionStorage.getItem("tk_ad")) document.documentElement.classList.add("tk-ad");
  } catch (e) {}

  if (!PIXEL_ID || !window.TK) return;
  /* eslint-disable */
  !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments) };
    if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0;
    t.src = v; s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s) }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
  /* eslint-enable */
  fbq("init", PIXEL_ID);
  fbq("track", "PageView");
  function ev(name, params) { try { fbq("track", name, params || {}); } catch (e) {} }

  var rpc = TK.rpc;
  if (typeof rpc === "function") TK.rpc = function (fn) {
    var r = rpc.apply(this, arguments);
    if (r && r.then) r.then(function (d) {
      if (fn === "package_detail" && d && d.package) ev("ViewContent", { content_ids: [d.package.slug], content_name: d.package.title, content_type: "product", value: Number(d.package.price) || 0, currency: "INR" });
      else if (fn === "start_trial") ev("Lead", { content_name: "free_trial" });
      else if (fn === "signup") ev("CompleteRegistration", {});
    }, function () {});
    return r;
  };
  var pay = TK.payments;
  if (typeof pay === "function") TK.payments = function (body) {
    var r = pay.apply(this, arguments);
    if (r && r.then) r.then(function (o) {
      if (body && body.action === "create-order" && o) {
        var v = (Number(o.amount) || 0) / 100;
        try { sessionStorage.setItem("tk_pay_v", String(v)); } catch (e) {}
        ev("InitiateCheckout", { value: v, currency: "INR" });
      } else if (body && body.action === "verify") {
        var v2 = 0; try { v2 = Number(sessionStorage.getItem("tk_pay_v")) || 0; } catch (e) {}
        ev("Purchase", { value: v2, currency: "INR" });
      }
    }, function () {});
    return r;
  };
})();
