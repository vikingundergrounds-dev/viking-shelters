/**
 * Unit prices for the shelter builder's ballpark estimate.
 *
 * One place for every rate. Each priced line names the public page it was
 * read from. A null price is a placeholder: the public store does not publish
 * that number, so the estimate must not invent one. Placeholders are listed
 * on screen and left out of the total.
 *
 * Checked against https://www.vikingshelters.com/store and
 * https://www.vikingshelters.com/sitemap.xml on 2026-12-07.
 * Store products that day: Viking tunnel arches, two videos, a video-plus-call,
 * a property call, and the 10-hour consult. No roofing, no SteelX box,
 * and no Quonset kit.
 */
(function (root, factory) {
  var api = factory();
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.VS_PRICES = api.PRICES;
  root.VSQuoteMath = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  var PRICES = {
    currency: "USD",

    // Viking tunnel arch. $360.00 each, plus shipping (shipping is not priced here).
    // Count matches the builder: arches = floor(lengthFt / spacingFt) + 1.
    // At 2 ft on center a 40 ft run is 21 arches, the count the product page states.
    // Source: https://www.vikingshelters.com/store/p/hobbit-home-prefab-pipe-kit
    // Also stated at https://www.vikingshelters.com/faqs
    // and https://www.vikingshelters.com/underground-hobbit-tunnel-shelter
    vikingArchEach: 360,

    // SteelX twisted steel micro-rebar. List rate $3.00 per pound,
    // which is $67.50 per 22.5 lb box. Shipping is not included.
    // Boxes are counted the way the public SteelX calculator prices an order:
    //   shotcrete boxes = ceil(shotcrete cubic yards)     // 1 box per cubic yard
    //   foundation boxes = ceil(foundation cubic yards / 2) // 1 box per 2 cubic yards
    //   pounds billed = boxes × 22.5
    //   price = pounds × $3.00
    // Cubic yards come from the 3D builder (shell, entry, exit shaft, foundation).
    // Source: https://www.vikingshelters.com/steelx-calculator
    // ("Price: Viking list price $3.00 / lb = $67.50 per 22.5 lb box.")
    steelxPerLb: 3,
    steelxBoxLb: 22.5,

    // 24 ga high-rib roof panel (Nu-Ray NRM-7000 or the same pattern).
    // The store does not sell it. The arch product page says roof steel is not
    // included and is bought locally. Square feet are still counted
    // (builder shell area = arch perimeter × length).
    // Source of "not included": https://www.vikingshelters.com/store/p/hobbit-home-prefab-pipe-kit
    roofingPerSqFt: null,

    // Quonset hut kit. No kit price is published on the store (sitemap check above).
    // The corrugated arch rows are counted. The kit dollar amount stays empty.
    quonsetKit: null,

    // Entrance doors and the emergency-exit / vent assembly are not store products.
    // The builder says to ask for those prices. Leave them empty.
    entranceEach: null,
    exitVentEach: null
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
    var shotcreteBoxes = sy > 0 ? ceilEps(sy) : 0;
    var foundationBoxes = fy > 0 ? ceilEps(fy / 2) : 0;
    var boxes = shotcreteBoxes + foundationBoxes;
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

  function line(id, label, detail, amount, placeholder) {
    return {
      id: id,
      label: label,
      detail: detail,
      amount: placeholder ? null : amount,
      placeholder: !!placeholder,
      text: placeholder ? "Placeholder" : money(amount)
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
        "about " + qty(Math.round(d.roofSqFt || 0)) + " sq ft" + (d.roofPieces ? " · " + d.roofPieces + " pieces" : "") + " · not sold on the store",
        null,
        true
      ));
    } else {
      lines.push(line(
        "quonset-kit",
        "Quonset kit",
        (d.widthFt || "") + " × " + (d.lengthFt || "") + " ft · about " + (d.arches | 0) + " arch rows · kit price is not on the store",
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
          "about " + qty(Math.round(d.entry.roofSqFt || 0)) + " sq ft · not sold on the store",
          null,
          true
        ));
      }
    }

    var sx = steelxBill(d.shotcreteYd, d.foundationYd);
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
      style + " · " + door + " · no store price",
      null,
      true
    ));
    lines.push(line(
      "exit",
      "Emergency exit and vent",
      d.exitOn ? "Shaft, hatch, and vent pipe · shotcrete is included in SteelX · no separate store price" : "Not in this design",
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
      return row.label + ": " + row.detail + " — " + (row.placeholder ? "placeholder, not in the total" : row.text);
    });
    rows.push(quote.label + " (priced items only): " + quote.totalText);
    rows.push("Placeholders are not included. Shipping, tax, and site work are not included.");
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
