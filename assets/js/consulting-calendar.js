(function () {
  var node = document.querySelector("[data-cal-link]");
  var calLink = node && node.getAttribute("data-cal-link");
  if (!calLink) { return; }

  var ns = "cal-" + calLink.replace(/[^a-zA-Z0-9]+/g, "-").toLowerCase();
  node.id = "my-cal-inline-" + ns;

  (function (C, A, L) {
    var p = function (a, ar) { a.q.push(ar); };
    var d = C.document;
    C.Cal = C.Cal || function () {
      var cal = C.Cal;
      var ar = arguments;
      if (!cal.loaded) {
        cal.ns = {};
        cal.q = cal.q || [];
        d.head.appendChild(d.createElement("script")).src = A;
        cal.loaded = true;
      }
      if (ar[0] === L) {
        var api = function () { p(api, arguments); };
        var namespace = ar[1];
        api.q = api.q || [];
        if (typeof namespace === "string") {
          cal.ns[namespace] = cal.ns[namespace] || api;
          p(cal.ns[namespace], ar);
          p(cal, ["initNamespace", namespace]);
        } else {
          p(cal, ar);
        }
        return;
      }
      p(cal, ar);
    };
  })(window, "https://app.cal.com/embed/embed.js", "init");

  Cal.config = Cal.config || {};
  Cal.config.forwardQueryParams = true;

  Cal("init", ns, { origin: "https://app.cal.com" });
  Cal.ns[ns]("inline", {
    elementOrSelector: "#" + node.id,
    config: { layout: "month_view", useSlotsViewOnSmallScreen: "true" },
    calLink: calLink
  });
  Cal.ns[ns]("ui", {
    theme: "light",
    cssVarsPerTheme: {
      light: { "cal-brand": "#f7931a" },
      dark: { "cal-brand": "#f7931a" }
    },
    hideEventTypeDetails: false,
    layout: "month_view"
  });
})();
