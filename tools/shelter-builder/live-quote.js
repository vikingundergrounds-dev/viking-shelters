/* Live ballpark estimate and saved-design links. */
(function () {
  var math = window.VSQuoteMath;
  if (!math) return;

  var savedSnap = "";
  var savedLink = "";
  var card = null;

  function cfg() {
    return window.VS_SAVE || { supabaseUrl: "", supabaseAnonKey: "", quoteRequestUrl: "" };
  }

  function supabaseReady() {
    var c = cfg();
    var url = (c.supabaseUrl || "").trim().replace(/\/$/, "");
    var key = (c.supabaseAnonKey || "").trim();
    if (!math.isHttpsUrl(url) || !key) return null;
    if (math.jwtRole(key) === "service_role") return { refused: "service_role" };
    return { url: url, key: key };
  }

  function quoteUrl() {
    var url = (cfg().quoteRequestUrl || "").trim();
    return math.isHttpsUrl(url) ? url : "";
  }

  function readModel() {
    var V = window.VSB;
    if (!V || typeof V.calc !== "function" || typeof V.sx !== "function") return null;
    var c = V.calc();
    var fiber = V.sx(c);
    var pcs = { shellN: 0 };
    try { pcs = V.pieces(c) || pcs; } catch (e) {}
    var st = V.state ? V.state() : {};
    var ent = c.ent || null;
    return {
      kind: V.kind === "quonset" ? "quonset" : "viking",
      name: st.n || "",
      arches: c.arches,
      lengthFt: c.L,
      widthFt: st.w,
      spacingFt: c.S,
      roofSqFt: c.panel,
      roofPieces: pcs.shellN || 0,
      shotcreteYd: fiber.sy,
      foundationYd: c.F,
      boxes: fiber.boxes,
      entry: ent ? { arches: ent.n, lengthFt: ent.l, roofSqFt: ent.roof, pieces: ent.pcs } : null,
      exitOn: !!st.xt,
      entranceStyle: st.e ? st.e.s : 0,
      entranceDoor: st.e ? st.e.dr : 0
    };
  }

  function currentQuote() {
    var model = readModel();
    if (!model) return null;
    return math.priceDesign(model);
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function cardHtml(quote) {
    var rows = quote.lines.map(function (row) {
      if (row.placeholder) {
        return '<div class="vsq-row ph"><div><div class="vsq-l">' + esc(row.label) + '</div><div class="vsq-d">' + esc(row.detail) + '</div><div class="vsq-ask">' + esc(row.text) + "</div></div></div>";
      }
      return '<div class="vsq-row"><div><div class="vsq-l">' + esc(row.label) + '</div><div class="vsq-d">' + esc(row.detail) + '</div></div><div class="vsq-a"><b>' + esc(row.text) + "</b></div></div>";
    }).join("");
    var dirty = savedSnap && savedSnap !== snapKey();
    var linkBlock = savedLink
      ? '<label class="vsq-linklab">Private link<input id="vsq-link" readonly value="' + esc(savedLink) + '"></label><p class="vsq-note" id="vsq-save-note"></p>' + (dirty ? '<p class="vsq-note warn">This design changed after the link was saved. Save again to capture it.</p>' : "")
      : '<p class="vsq-note" id="vsq-save-note"></p>';
    return (
      '<p class="vsq-k">Ballpark estimate</p>' +
      '<p class="vsq-total" id="vsq-total">' + esc(quote.totalText) + "</p>" +
      '<p class="vsq-sub">Arches and SteelX only. Contact us for exact pricing on the other items. Shipping, tax, and site work are extra. This is not an engineered quote.</p>' +
      '<div class="vsq-rows">' + rows + "</div>" +
      '<div class="vsq-foot">' +
      '<div class="vsq-acts">' +
        '<button type="button" class="vsq-save" id="vsq-save">Save design</button>' +
        '<button type="button" class="vsq-req" id="vsq-req">Request a real quote</button>' +
      "</div>" +
      '<p class="vsq-stub">Opens your email with this design and the estimate. Add your name, phone, and where the land is.</p>' +
      linkBlock +
      "</div>"
    );
  }

  function snapKey() {
    try { return JSON.stringify(window.VSB.getState()); } catch (e) { return ""; }
  }

  function ensureStyle() {
    if (document.getElementById("vsq-style")) return;
    var s = document.createElement("style");
    s.id = "vsq-style";
    s.textContent = [
      "#vsb .vsq{position:absolute;z-index:6;top:78px;left:16px;width:min(332px,calc(100% - 32px));max-height:calc(100% - 150px);overflow:hidden;display:flex;flex-direction:column;padding:16px 16px 14px;border-radius:18px;background:rgba(14,16,19,.94);border:1px solid rgba(167,196,214,.35);box-shadow:0 18px 50px rgba(0,0,0,.45);color:#eceef0;text-align:left;-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px)}",
      "#vsb:not(.picked) .vsq{display:none}",
      "#vsb .vsq-k{margin:0;font-size:11px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#A7C4D6}",
      "#vsb .vsq-total{margin:4px 0 0;font-size:32px;font-weight:800;letter-spacing:-.03em;line-height:1.05}",
      "#vsb .vsq-sub{margin:8px 0 12px;font-size:12.5px;line-height:1.45;color:#c3c9cf}",
      "#vsb .vsq-rows{display:flex;flex-direction:column;gap:8px;overflow:auto;min-height:0;flex:1 1 auto;padding-right:2px}",
      "#vsb .vsq-row{display:flex;justify-content:space-between;gap:10px;padding-bottom:8px;border-bottom:1px solid rgba(255,255,255,.08)}",
      "#vsb .vsq-row.ph{display:block}",
      "#vsb .vsq-l{font-size:13px;font-weight:800}",
      "#vsb .vsq-d{font-size:12px;line-height:1.35;color:#b7c0c8;margin-top:2px}",
      "#vsb .vsq-a{flex:0 0 auto;text-align:right;font-size:13px;font-weight:700}",
      "#vsb .vsq-a b{font-weight:800;color:#fff}",
      "#vsb .vsq-ask{margin-top:3px;color:#D6C3AE;font-size:13px;font-weight:700;line-height:1.35}",
      "#vsb .vsq-foot{flex:0 0 auto}",
      "#vsb .vsq-acts{display:flex;flex-direction:column;gap:8px;margin-top:12px}",
      "#vsb .vsq-save,#vsb .vsq-req{display:flex;align-items:center;justify-content:center;width:100%;min-height:44px;border-radius:12px;font:inherit;font-size:15px;font-weight:800;cursor:pointer}",
      "#vsb .vsq-save{border:0;background:#4A5ECA;color:#fff}",
      "#vsb .vsq-save:hover{filter:brightness(1.08)}",
      "#vsb .vsq-req{border:1px solid rgba(255,255,255,.22);background:transparent;color:#eceef0}",
      "#vsb .vsq-req:disabled{opacity:.55;cursor:not-allowed}",
      "#vsb .vsq-stub,#vsb .vsq-note{margin:8px 0 0;font-size:12.5px;line-height:1.45;color:#c3c9cf}",
      "#vsb .vsq-note.warn{color:#D6C3AE}",
      "#vsb .vsq-linklab{display:block;margin-top:10px;font-size:11px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:#A7C4D6}",
      "#vsb .vsq-linklab input{display:block;width:100%;margin-top:6px;height:40px;padding:0 10px;border-radius:10px;border:1px solid rgba(255,255,255,.2);background:#0b0c0d;color:#fff;font:13px/1.3 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;text-transform:none;letter-spacing:0}",
      "@media(max-width:820px){#vsb .vsq{top:64px;left:10px;width:calc(100% - 20px);max-height:46%}}"
    ].join("");
    document.head.appendChild(s);
  }

  function openedLink() {
    try {
      if (location.hash.indexOf("#d=") === 0) return location.href;
      var id = new URLSearchParams(location.search).get("d") || "";
      if (isUuid(id)) return location.origin + location.pathname + "?d=" + id;
    } catch (e) {}
    return "";
  }

  function paint() {
    var quote = currentQuote();
    var viewer = document.querySelector("#vsb .viewer");
    if (!quote || !viewer) return;
    if (!savedLink) {
      var opened = openedLink();
      if (opened) {
        savedLink = opened;
        if (!savedSnap) savedSnap = snapKey();
      }
    }
    ensureStyle();
    if (!card || !card.isConnected) {
      card = document.createElement("aside");
      card.className = "vsq";
      card.id = "vsq";
      card.setAttribute("aria-live", "polite");
      viewer.appendChild(card);
    }
    var focusLink = document.activeElement && document.activeElement.id === "vsq-link";
    card.innerHTML = cardHtml(quote);
    var saveBtn = document.getElementById("vsq-save");
    var reqBtn = document.getElementById("vsq-req");
    if (saveBtn) saveBtn.onclick = function () { saveDesign(); };
    if (reqBtn) reqBtn.onclick = function () { requestQuote(); };
    var note = document.getElementById("vsq-save-note");
    if (note && savedLink && !note.textContent) note.textContent = saveBlurb();
    if (focusLink) {
      var input = document.getElementById("vsq-link");
      if (input) input.focus();
    }
  }

  function saveBlurb() {
    var db = supabaseReady();
    if (db && !db.refused && savedLink.indexOf("?d=") >= 0) {
      return "Saved. Anyone with this link can reopen the design. It is not listed anywhere else.";
    }
    return "Saved in this link. Copy it to come back later, show someone, or send it to Viking Shelters.";
  }

  function pageBase() {
    var path = location.pathname || "";
    return location.origin + path;
  }

  function fallbackLink() {
    if (window.VSB && typeof window.VSB.shareURL === "function") return window.VSB.shareURL();
    try { return location.href; } catch (e) { return ""; }
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).then(function () { return true; }, function () { return false; });
    }
    return Promise.resolve(false);
  }

  function payload() {
    var quote = currentQuote();
    var state = window.VSB && window.VSB.getState ? window.VSB.getState() : null;
    return {
      designLink: savedLink || fallbackLink(),
      label: quote ? quote.label : "Ballpark estimate",
      total: quote ? quote.total : null,
      totalText: quote ? quote.totalText : "",
      partList: quote ? math.partListText(quote) : "",
      lines: quote ? quote.lines : [],
      design: state
    };
  }

  /**
   * Sends only when quoteRequestUrl is an https URL.
   * An empty destination returns without calling fetch.
   */
  function sendQuote(fetchImpl) {
    var url = quoteUrl();
    var body = payload();
    if (!url) return Promise.resolve({ sent: false, reason: "not-configured", body: body });
    var doFetch = fetchImpl || fetch;
    return doFetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify(body)
    }).then(function (res) {
      if (!res.ok) throw new Error("quote request failed");
      return { sent: true, reason: "sent", body: body };
    });
  }

  function mailHref(model, quote, link) {
    var m = model || {};
    var kind = m.kind === "quonset" ? "Quonset" : "Viking tunnel";
    var w = m.widthFt || "", len = m.lengthFt || "";
    var subject = "Quote request: " + w + " x " + len + " " + kind;
    var lines = ["Quote request", w + " x " + len + " " + kind, "", "Design:", link || "", ""];
    (quote && quote.lines || []).forEach(function (row) {
      lines.push(row.label + ": " + (row.placeholder ? "contact us for exact pricing" : row.text));
    });
    lines.push("", "Ballpark estimate: " + (quote ? quote.totalText : ""), "Shipping and site work are extra.", "", "Name:", "Phone:", "Land location:");
    return "mailto:info@vikingshelters.com?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(lines.join("\n"));
  }

  function requestQuote() {
    var quote = currentQuote();
    var model = readModel();
    if (!quote || !model) return;
    var link = savedLink || fallbackLink();
    if (!link || link.indexOf("#d=") < 0) {
      try { link = window.VSB.shareURL(); } catch (e) {}
    }
    var href = mailHref(model, quote, link);
    window.location.href = href;
  }

  function remember(link) {
    savedLink = link;
    savedSnap = snapKey();
    try { history.replaceState(null, "", link); } catch (e) {}
    paint();
    var input = document.getElementById("vsq-link");
    if (input) {
      input.focus();
      input.select();
    }
    copyText(link);
  }

  function saveDesign() {
    var V = window.VSB;
    if (!V || typeof V.getState !== "function") return Promise.resolve();
    var db = supabaseReady();
    var record = { v: 1, kind: V.kind === "quonset" ? "quonset" : "viking", state: V.getState() };
    if (!db || db.refused) {
      remember(fallbackLink());
      if (db && db.refused) {
        var note = document.getElementById("vsq-save-note");
        if (note) note.textContent = "The database key was ignored because it is a service role key. This link still reopens the design.";
      }
      return Promise.resolve({ mode: "link", link: savedLink });
    }
    var id = (crypto.randomUUID ? crypto.randomUUID() : null);
    if (!id) {
      remember(fallbackLink());
      return Promise.resolve({ mode: "link", link: savedLink });
    }
    return fetch(db.url + "/rest/v1/rpc/save_design", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "apikey": db.key,
        "Authorization": "Bearer " + db.key
      },
      body: JSON.stringify({ did: id, payload: record })
    }).then(function (res) {
      if (!res.ok) throw new Error("save failed");
      remember(pageBase() + "?d=" + id);
      return { mode: "database", link: savedLink };
    }, function () {
      remember(fallbackLink());
      var note = document.getElementById("vsq-save-note");
      if (note) note.textContent = "Could not reach design storage. This link still reopens the design.";
      return { mode: "link", link: savedLink };
    });
  }

  function isUuid(s) {
    return /^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i.test(s || "");
  }

  function loadQuery() {
    var id = "";
    try { id = new URLSearchParams(location.search).get("d") || ""; } catch (e) {}
    if (!isUuid(id)) return Promise.resolve();
    var db = supabaseReady();
    if (!db || db.refused) {
      window.VS_SAVE_ERROR = "This link needs saved-design storage, which is not connected on this copy of the builder.";
      return Promise.resolve();
    }
    return fetch(db.url + "/rest/v1/rpc/get_design", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "apikey": db.key,
        "Authorization": "Bearer " + db.key
      },
      body: JSON.stringify({ did: id })
    }).then(function (res) {
      if (!res.ok) throw new Error("load failed");
      return res.json();
    }).then(function (body) {
      if (!body || !body.state) throw new Error("empty");
      window.VS_SAVED_STATE = body;
      savedLink = pageBase() + "?d=" + id;
      return body;
    }).catch(function () {
      window.VS_SAVE_ERROR = "This saved link could not be opened.";
    });
  }

  function sync() {
    try { paint(); } catch (e) { if (window.console) console.warn("estimate", e); }
  }

  window.VSLiveQuote = {
    sync: sync,
    loadQuery: loadQuery,
    saveDesign: saveDesign,
    sendQuote: sendQuote,
    mailHref: mailHref,
    currentQuote: currentQuote,
    readModel: readModel,
    supabaseReady: supabaseReady,
    quoteUrl: quoteUrl
  };
})();
