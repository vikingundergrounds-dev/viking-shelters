/* Ballpark rates for the shelter builder. */
(function (root, factory) {
  var api = factory();
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.VS_PRICES = api.PRICES;
  root.VSQuoteMath = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  var PRICES = {
    currency: "USD",
    vikingArchEach: 360,
    steelxPerLb: 3,
    steelxBoxLb: 22.5
  };

  var DOORS = [
    "Single door",
    "Double door with sidelights",
    "Round door",
    "Steel door, budget",
    "Steel door, mid",
    "Steel door, premium"
  ];
  var STYLES = [
    "Flat arched face",
    "Straight wing walls",
    "Curved wing walls",
    "No wing walls"
  ];

  function money(n) {
    return n.toLocaleString("en-US", { style: "currency", currency: "USD" });
  }

  function qty(n, digits) {
    var d = digits == null ? 0 : digits;
    return n.toLocaleString("en-US", { maximumFractionDigits: d, minimumFractionDigits: d });
  }

  function ceilEps(n) {
    return Math.ceil(n - 1e-9);
  }

  function steelxBill(shotcreteYd, foundationYd) {
    var sy = Math.max(0, +shotcreteYd || 0);
    var fy = Math.max(0, +foundationYd || 0);
    var sl = sy * PRICES.steelxBoxLb;
    var fl = fy * 11;
    var boxes = ceilEps((sl + fl) / PRICES.steelxBoxLb);
    var shotcreteBoxes = Math.min(boxes, ceilEps(sl / PRICES.steelxBoxLb));
    var foundationBoxes = boxes - shotcreteBoxes;
    var pounds = boxes * PRICES.steelxBoxLb;
    var amount = pounds * PRICES.steelxPerLb;
    return {
      shotcreteYd: sy,
      foundationYd: fy,
      shotcreteBoxes: shotcreteBoxes,
      foundationBoxes: foundationBoxes,
      boxes: boxes,
      pounds: pounds,
      amount: amount
    };
  }

  var ASK = "Contact us for exact pricing";

  function line(id, label, detail, amount, ask) {
    var contact = !!ask;
    return {
      id: id,
      label: label,
      detail: detail,
      amount: contact ? null : amount,
      placeholder: contact,
      text: contact ? ASK : money(amount)
    };
  }

  /**
   * @param {object} design quantities from the 3D builder
   * kind: "viking" | "quonset"
   * arches, roofSqFt, roofPieces, lengthFt, widthFt, spacingFt
   * shotcreteYd, foundationYd
   * entry: null | { arches, lengthFt, roofSqFt, pieces }
   * exitOn, entranceStyle, entranceDoor, name
   */
  function priceDesign(design) {
    var d = design || {};
    var lines = [];
    var kind = d.kind === "quonset" ? "quonset" : "viking";

    if (kind === "viking") {
      var arches = Math.max(0, d.arches | 0);
      var archAmount = arches * PRICES.vikingArchEach;
      lines.push(line(
        "arches",
        "Viking tunnel arches",
        arches + " × " + money(PRICES.vikingArchEach) + " · " + qty(d.spacingFt || 2, 0) + " ft on center · shipping extra",
        archAmount,
        false
      ));
      lines.push(line(
        "roofing",
        "Roofing, 24 ga rib panel",
        "about " + qty(Math.round(d.roofSqFt || 0)) + " sq ft" + (d.roofPieces ? " · " + d.roofPieces + " pieces" : ""),
        null,
        true
      ));
    } else {
      lines.push(line(
        "quonset-kit",
        "Quonset kit",
        (d.widthFt || "") + " × " + (d.lengthFt || "") + " ft · about " + (d.arches | 0) + " arch rows",
        null,
        true
      ));
      if (d.entry && d.entry.arches) {
        var ea = d.entry.arches | 0;
        lines.push(line(
          "entry-arches",
          "Entry tunnel arches",
          ea + " × " + money(PRICES.vikingArchEach) + " · " + d.entry.lengthFt + " ft entry · shipping extra",
          ea * PRICES.vikingArchEach,
          false
        ));
        lines.push(line(
          "entry-roofing",
          "Entry tunnel roofing",
          "about " + qty(Math.round(d.entry.roofSqFt || 0)) + " sq ft",
          null,
          true
        ));
      }
    }

    var sx = steelxBill(d.shotcreteYd, d.foundationYd);
    if (d.boxes != null && isFinite(+d.boxes)) {
      sx.boxes = Math.max(0, d.boxes | 0);
      sx.pounds = sx.boxes * PRICES.steelxBoxLb;
      sx.amount = sx.pounds * PRICES.steelxPerLb;
    }
    lines.push(line(
      "steelx",
      "SteelX fiber",
      qty(sx.pounds, 1) + " lb × " + money(PRICES.steelxPerLb) + " · " +
        sx.boxes + " boxes (" + sx.shotcreteBoxes + " shotcrete + " + sx.foundationBoxes + " foundation) · shipping extra",
      sx.amount,
      false
    ));

    var style = STYLES[d.entranceStyle] || "Entrance";
    var door = DOORS[d.entranceDoor] || "Door";
    lines.push(line(
      "entrance",
      "Entrance",
      style + " · " + door,
      null,
      true
    ));
    lines.push(line(
      "exit",
      "Emergency exit and vent",
      d.exitOn ? "Shaft, hatch, and vent pipe · shotcrete is included in SteelX" : "Not in this design",
      null,
      !!d.exitOn
    ));

    var total = 0;
    var priced = 0;
    lines.forEach(function (row) {
      if (!row.placeholder && row.amount != null) {
        total += row.amount;
        priced += 1;
      }
    });

    return {
      kind: kind,
      name: d.name || "",
      lengthFt: d.lengthFt,
      widthFt: d.widthFt,
      lines: lines,
      total: total,
      pricedCount: priced,
      placeholderCount: lines.length - priced,
      steelx: sx,
      totalText: money(total),
      label: "Ballpark estimate"
    };
  }

  function partListText(quote) {
    var rows = quote.lines.map(function (row) {
      return row.label + ": " + row.detail + " — " + row.text;
    });
    rows.push(quote.label + " (arches and SteelX): " + quote.totalText);
    rows.push("Contact Viking Shelters for exact pricing on roofing, the entrance, the emergency exit, and Quonset kits. Shipping, tax, and site work are not included.");
    return rows.join("\n");
  }

  function isHttpsUrl(url) {
    return typeof url === "string" && /^https:\/\/[^\s]+$/i.test(url.trim());
  }

  function jwtRole(key) {
    try {
      var part = String(key).split(".")[1];
      if (!part) return "";
      part = part.replace(/-/g, "+").replace(/_/g, "/");
      while (part.length % 4) part += "=";
      var json = JSON.parse(atob(part));
      return json && json.role ? String(json.role) : "";
    } catch (e) {
      return "";
    }
  }

  return {
    PRICES: PRICES,
    DOORS: DOORS,
    STYLES: STYLES,
    money: money,
    steelxBill: steelxBill,
    priceDesign: priceDesign,
    partListText: partListText,
    isHttpsUrl: isHttpsUrl,
    jwtRole: jwtRole
  };
});
