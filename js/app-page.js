/* COPA MCQ – app download page (Android APK + iPhone "Add to Home Screen") */
(function () {
  "use strict";
  var C = window.COPA, esc = C.esc, l = C.lang;
  C.renderShell("app");
  var VER = "1.0.0", SIZE = "130 KB";
  var ua = navigator.userAgent, isIOS = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1),
    isAnd = /Android/i.test(ua), isSafari = isIOS && /Safari/.test(ua) && !/CriOS|FxiOS|EdgiOS|OPiOS/.test(ua);
  var T = {
    en: {
      h: "COPA MCQ App", s: "All COPA MCQs, CBT mock tests, notes, ES and practical labs on your phone – free, in English, Hindi and Marathi.",
      meta: ["Version " + VER, "Android 6.0+", "iPhone & iPad (Safari)", "Free"], rec: "Recommended for your phone",
      fT: [["fa-bolt", "Very light", "Only about " + SIZE + " – installs in seconds."], ["fa-rotate", "Always up to date", "New questions and notes appear without updating the app."],
        ["fa-language", "3 languages", "English, हिंदी and मराठी."], ["fa-shield-halved", "Safe", "Signed app, no extra permissions – only internet."]],
      aH: "Android", aP: "Download the APK file and install it (about 1 minute).", aB: "Download APK",
      aS: [["Tap “Download APK”", "The file COPA-MCQ.apk is saved in Downloads."], ["Open the downloaded file", "From the notification or the Files / Downloads app."],
        ["Allow “Install unknown apps”", "If asked: Settings → allow for Chrome / Files, then go back."], ["Tap Install, then Open", "The COPA MCQ icon is now on your home screen."]],
      aN: "The app is not on Google Play yet, so Android may show “Unknown app” or a Play Protect message – tap “Install anyway”. The app only opens copamcq.com.",
      iH: "iPhone / iPad", iP: "Apple allows apps only through the App Store, so on iPhone the app is installed from Safari (Add to Home Screen). It opens full-screen like a normal app.",
      iS: [["Open copamcq.com in Safari", "Safari is the blue compass app."], ["Tap the Share button", "The square with an arrow <span class=\"ki\"><i class=\"fa-solid fa-arrow-up-from-bracket\"></i></span> at the bottom (iPad: top)."],
        ["Tap “Add to Home Screen”", "Scroll down the list if you don’t see it <span class=\"ki\"><i class=\"fa-regular fa-square-plus\"></i></span>."], ["Tap “Add”", "The COPA MCQ icon is now on your home screen."]],
      iB: "Copy website link", iC: "Link copied – open it in Safari", iN: "You are not in Safari. Copy the link, open Safari, paste it and follow the steps.",
      q: [["Is the app free?", "Yes. All learning content is free."], ["Do I need to update the app?", "Not often – questions, notes and tests come from the website, so they are always the latest."],
        ["Can I log in inside the app?", "Yes, with your roll number and PIN. Your results are saved the same way as on the website."]], qH: "Questions"
    },
    hi: {
      h: "COPA MCQ ऐप", s: "सभी COPA MCQ, CBT मॉक टेस्ट, नोट्स, ES और प्रैक्टिकल लैब अब आपके फ़ोन पर – मुफ़्त, अंग्रेज़ी, हिंदी और मराठी में।",
      meta: ["वर्ज़न " + VER, "Android 6.0+", "iPhone और iPad (Safari)", "मुफ़्त"], rec: "आपके फ़ोन के लिए",
      fT: [["fa-bolt", "बहुत हल्का", "सिर्फ़ लगभग " + SIZE + " – कुछ ही सेकंड में इंस्टॉल।"], ["fa-rotate", "हमेशा अपडेटेड", "नए प्रश्न और नोट्स ऐप अपडेट किए बिना मिलते हैं।"],
        ["fa-language", "3 भाषाएँ", "English, हिंदी और मराठी।"], ["fa-shield-halved", "सुरक्षित", "साइन किया हुआ ऐप, केवल इंटरनेट की अनुमति।"]],
      aH: "Android", aP: "APK फ़ाइल डाउनलोड करके इंस्टॉल करें (लगभग 1 मिनट)।", aB: "APK डाउनलोड करें",
      aS: [["“APK डाउनलोड करें” पर टैप करें", "COPA-MCQ.apk फ़ाइल Downloads में सेव होगी।"], ["डाउनलोड हुई फ़ाइल खोलें", "नोटिफ़िकेशन या Files / Downloads ऐप से।"],
        ["“Install unknown apps” की अनुमति दें", "पूछे तो: Settings → Chrome / Files के लिए Allow करें, फिर वापस आएँ।"], ["Install पर, फिर Open पर टैप करें", "COPA MCQ का आइकन होम स्क्रीन पर आ जाएगा।"]],
      aN: "ऐप अभी Google Play पर नहीं है, इसलिए Android “Unknown app” या Play Protect संदेश दिखा सकता है – “Install anyway” दबाएँ। ऐप केवल copamcq.com खोलता है।",
      iH: "iPhone / iPad", iP: "Apple केवल App Store से ऐप की अनुमति देता है, इसलिए iPhone पर ऐप Safari से इंस्टॉल होता है (Add to Home Screen)। यह सामान्य ऐप की तरह फ़ुल-स्क्रीन खुलता है।",
      iS: [["copamcq.com Safari में खोलें", "Safari नीले कंपास वाला ऐप है।"], ["Share बटन दबाएँ", "नीचे तीर वाला चौकोर <span class=\"ki\"><i class=\"fa-solid fa-arrow-up-from-bracket\"></i></span> (iPad: ऊपर)।"],
        ["“Add to Home Screen” दबाएँ", "न दिखे तो सूची नीचे स्क्रॉल करें <span class=\"ki\"><i class=\"fa-regular fa-square-plus\"></i></span>।"], ["“Add” दबाएँ", "COPA MCQ का आइकन होम स्क्रीन पर आ जाएगा।"]],
      iB: "वेबसाइट लिंक कॉपी करें", iC: "लिंक कॉपी हुआ – Safari में खोलें", iN: "आप Safari में नहीं हैं। लिंक कॉपी करें, Safari खोलें, पेस्ट करें और चरण अपनाएँ।",
      q: [["क्या ऐप मुफ़्त है?", "हाँ। सारी पढ़ाई की सामग्री मुफ़्त है।"], ["क्या ऐप अपडेट करना पड़ेगा?", "बहुत कम – प्रश्न, नोट्स और टेस्ट वेबसाइट से आते हैं, इसलिए हमेशा नए रहते हैं।"],
        ["क्या ऐप में लॉगिन कर सकते हैं?", "हाँ, रोल नंबर और PIN से। आपके परिणाम वेबसाइट की तरह ही सेव होते हैं।"]], qH: "प्रश्न"
    },
    mr: {
      h: "COPA MCQ ॲप", s: "सर्व COPA MCQ, CBT मॉक टेस्ट, नोट्स, ES आणि प्रॅक्टिकल लॅब आता तुमच्या फोनवर – मोफत, इंग्रजी, हिंदी आणि मराठीत.",
      meta: ["व्हर्जन " + VER, "Android 6.0+", "iPhone आणि iPad (Safari)", "मोफत"], rec: "तुमच्या फोनसाठी",
      fT: [["fa-bolt", "खूप हलके", "फक्त सुमारे " + SIZE + " – काही सेकंदात इंस्टॉल."], ["fa-rotate", "नेहमी अपडेटेड", "नवीन प्रश्न आणि नोट्स ॲप अपडेट न करता मिळतात."],
        ["fa-language", "3 भाषा", "English, हिंदी आणि मराठी."], ["fa-shield-halved", "सुरक्षित", "साइन केलेले ॲप, फक्त इंटरनेटची परवानगी."]],
      aH: "Android", aP: "APK फाईल डाउनलोड करून इंस्टॉल करा (सुमारे 1 मिनिट).", aB: "APK डाउनलोड करा",
      aS: [["“APK डाउनलोड करा” वर टॅप करा", "COPA-MCQ.apk फाईल Downloads मध्ये सेव्ह होईल."], ["डाउनलोड झालेली फाईल उघडा", "नोटिफिकेशन किंवा Files / Downloads ॲपमधून."],
        ["“Install unknown apps” ला परवानगी द्या", "विचारले तर: Settings → Chrome / Files साठी Allow करा, मग परत या."], ["Install आणि नंतर Open वर टॅप करा", "COPA MCQ चा आयकॉन होम स्क्रीनवर येईल."]],
      aN: "ॲप अजून Google Play वर नाही, म्हणून Android “Unknown app” किंवा Play Protect मेसेज दाखवू शकतो – “Install anyway” दाबा. ॲप फक्त copamcq.com उघडते.",
      iH: "iPhone / iPad", iP: "Apple फक्त App Store मधूनच ॲपला परवानगी देते, म्हणून iPhone वर ॲप Safari मधून इंस्टॉल होते (Add to Home Screen). ते साध्या ॲपसारखे फुल-स्क्रीन उघडते.",
      iS: [["copamcq.com Safari मध्ये उघडा", "Safari म्हणजे निळ्या कंपासचे ॲप."], ["Share बटण दाबा", "खाली बाण असलेला चौकोन <span class=\"ki\"><i class=\"fa-solid fa-arrow-up-from-bracket\"></i></span> (iPad: वर)."],
        ["“Add to Home Screen” दाबा", "दिसत नसेल तर यादी खाली स्क्रोल करा <span class=\"ki\"><i class=\"fa-regular fa-square-plus\"></i></span>."], ["“Add” दाबा", "COPA MCQ चा आयकॉन होम स्क्रीनवर येईल."]],
      iB: "वेबसाइट लिंक कॉपी करा", iC: "लिंक कॉपी झाली – Safari मध्ये उघडा", iN: "तुम्ही Safari मध्ये नाही. लिंक कॉपी करा, Safari उघडा, पेस्ट करा आणि स्टेप्स करा.",
      q: [["ॲप मोफत आहे का?", "हो. सर्व अभ्यास साहित्य मोफत आहे."], ["ॲप अपडेट करावे लागेल का?", "क्वचितच – प्रश्न, नोट्स आणि टेस्ट वेबसाइटवरून येतात, त्यामुळे नेहमी नवीन असतात."],
        ["ॲपमध्ये लॉगिन करता येते का?", "हो, रोल नंबर आणि PIN ने. तुमचे निकाल वेबसाइटप्रमाणेच सेव्ह होतात."]], qH: "प्रश्न"
    }
  };
  var X = T[l] || T.en, L = C.STORE_LOGO;
  var steps = function (a) { return '<ol class="ap-steps">' + a.map(function (s) { return "<li><div><b>" + s[0] + "</b><span>" + s[1] + "</span></div></li>"; }).join("") + "</ol>"; };
  var badges = C.appBadges(true).replace('class="app-badge and"', 'class="app-badge and' + (isAnd ? " rec" : "") + '"').replace('class="app-badge ios"', 'class="app-badge ios' + (isIOS ? " rec" : "") + '"');
  document.getElementById("appPage").innerHTML =
    '<section class="ap-hero"><div><img class="ap-ic" src="assets/img/icon-192.png" width="84" height="84" alt="COPA MCQ app icon"><h1>' + X.h + "</h1><p>" + X.s + "</p>" + badges +
    ((isAnd || isIOS) ? '<span class="ap-rec"><i class="fa-solid fa-circle-check"></i> ' + X.rec + ": " + (isAnd ? "Android" : "iPhone") + "</span>" : "") +
    '<div class="ap-meta">' + X.meta.map(function (m) { return "<span>" + m + "</span>"; }).join("") + "</div></div>" +
    '<div class="ap-phone" aria-hidden="true"><div class="ap-screen"><div class="ap-sb"><img src="assets/img/icon-192.png" alt="">COPA MCQ</div><div class="ap-sc"><i></i><i></i><i></i><i></i><i></i></div></div></div></section>' +
    '<div class="ap-feat">' + X.fT.map(function (f) { return '<div class="card"><i class="fa-solid ' + f[0] + '"></i><b>' + f[1] + "</b><span>" + f[2] + "</span></div>"; }).join("") + "</div>" +
    '<div class="ap-grid">' +
    '<section class="card ap-card and' + (isAnd ? " hl" : "") + '" id="android"><h2><span class="lg">' + L.android + "</span>" + X.aH + "</h2><p>" + X.aP + "</p>" + steps(X.aS) +
    '<a class="btn btn-primary ap-btn" href="api/index.php?a=dl&amp;app=android" rel="nofollow"><i class="fa-solid fa-download"></i> ' + X.aB + " (" + SIZE + ")</a>" +
    '<div class="ap-note"><i class="fa-solid fa-circle-info"></i> ' + X.aN + "</div></section>" +
    '<section class="card ap-card ios' + (isIOS ? " hl" : "") + '" id="ios"><h2><span class="lg">' + L.apple + "</span>" + X.iH + "</h2><p>" + X.iP + "</p>" + steps(X.iS) +
    '<button class="btn btn-ghost ap-btn" id="apCopy" type="button"><i class="fa-regular fa-copy"></i> ' + X.iB + "</button>" +
    (isIOS && !isSafari ? '<div class="ap-note"><i class="fa-solid fa-circle-info"></i> ' + X.iN + "</div>" : "") + "</section></div>" +
    '<section class="card" style="padding:20px;margin-bottom:24px"><h2 style="margin-top:0">' + X.qH + "</h2>" +
    X.q.map(function (q) { return '<details class="faq-item"><summary><b>' + q[0] + "</b></summary><p>" + q[1] + "</p></details>"; }).join("") + "</section>" +
    '<div class="ad-slot" data-slot="bottom"></div>';
  document.getElementById("apCopy").addEventListener("click", function () {
    var u = "https://copamcq.com/";
    (navigator.clipboard ? navigator.clipboard.writeText(u) : Promise.reject()).then(function () { C.toast(X.iC); }, function () { prompt("Copy:", u); });
  });
  // came here from the "Install on iPhone" button (or #android / #ios link): highlight that card
  var target = /ios=1/.test(location.search) ? "ios" : (location.hash || "").slice(1);
  if (target === "ios" || target === "android") setTimeout(function () {
    var el = document.getElementById(target); if (!el) return;
    el.classList.add("hl"); el.scrollIntoView({ behavior: "smooth", block: "start" });
  }, 80);
})();
