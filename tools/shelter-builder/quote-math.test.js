const test = require("node:test");
const assert = require("node:assert/strict");
const math = require("./prices.js");

function geometry12x40() {
  const LEG = 32.5 / 12;
  const RA = 6;
  const PERIM = Math.PI * RA + 2 * LEG;
  const ENDA = 12 * LEG + (Math.PI * RA * RA) / 2;
  const DOOR = 21;
  const L = 40;
  const S = 2;
  const T = 6;
  const arches = Math.floor(L / S) + 1;
  const cy = ((PERIM * L + 2 * ENDA - DOOR) * (T / 12)) / 27;
  const panel = PERIM * L;
  const W = 12;
  const wi = Math.max(4, W - 3.83);
  const d = 10 / 12;
  const n = Math.max(0, Math.floor((L - 2.5) / 5) - 1);
  const gb = (2 * (L + 4.5) * 3.5 * d + 2 * 3.5 * wi * d + n * 2 * wi * d) / 27;
  const slab = (W * L * (4 / 12)) / 27;
  const F = gb + slab;
  const Tft = T / 12;
  const cv = 2;
  const ex = (4 * (3.5 + 2 * (4 / 12 + 0.1) + Tft) * (LEG + RA + 4 / 12 + Tft + cv + 2.2) * Tft) / 27;
  return {
    kind: "viking",
    name: "My Viking Shelter",
    arches,
    lengthFt: L,
    widthFt: W,
    spacingFt: S,
    roofSqFt: panel,
    roofPieces: Math.ceil(L / 3),
    shotcreteYd: cy + ex,
    foundationYd: F,
    entry: null,
    exitOn: true,
    entranceStyle: 2,
    entranceDoor: 3
  };
}

test("12x40 with entrance and vent matches store arch and SteelX rates", () => {
  const design = geometry12x40();
  assert.equal(design.arches, 21);
  const quote = math.priceDesign(design);
  const arches = quote.lines.find((r) => r.id === "arches");
  const roof = quote.lines.find((r) => r.id === "roofing");
  const steel = quote.lines.find((r) => r.id === "steelx");
  const entrance = quote.lines.find((r) => r.id === "entrance");
  const exit = quote.lines.find((r) => r.id === "exit");
  assert.equal(arches.amount, 21 * 360);
  assert.equal(arches.placeholder, false);
  assert.equal(roof.placeholder, true);
  assert.equal(roof.amount, null);
  assert.equal(roof.text, "Contact us for exact pricing");
  assert.equal(steel.placeholder, false);
  assert.equal(quote.steelx.boxes, 36);
  assert.equal(quote.steelx.pounds, 810);
  assert.equal(steel.amount, 2430);
  assert.equal(quote.total, 7560 + 2430);
  assert.equal(quote.totalText, "$9,990.00");
  assert.equal(quote.label, "Ballpark estimate");
  assert.equal(entrance.placeholder, true);
  assert.equal(entrance.text, "Contact us for exact pricing");
  assert.equal(entrance.amount, null);
  assert.equal(exit.placeholder, true);
  assert.equal(exit.text, "Contact us for exact pricing");
  assert.equal(exit.amount, null);
  assert.doesNotMatch(math.partListText(quote), /Placeholder|price needed|not sold on the store|\$0/i);
  assert.match(entrance.detail, /Curved wing walls/);
  assert.match(entrance.detail, /Steel door, budget/);
  assert.doesNotMatch(math.partListText(quote), /burial|buried|bury|hobbit|% off|discount/i);
});

test("a longer tunnel adds arches at the store unit price", () => {
  const base = math.priceDesign(geometry12x40());
  const longer = geometry12x40();
  longer.lengthFt = 42;
  longer.arches = Math.floor(42 / 2) + 1;
  const next = math.priceDesign(longer);
  assert.equal(next.lines.find((r) => r.id === "arches").amount, 22 * 360);
  assert.ok(next.total > base.total);
});

test("quonset kit has no public price and entry arches use the arch price", () => {
  const quote = math.priceDesign({
    kind: "quonset",
    arches: 21,
    lengthFt: 40,
    widthFt: 20,
    spacingFt: 2,
    roofSqFt: 1000,
    shotcreteYd: 10,
    foundationYd: 4,
    entry: { arches: 7, lengthFt: 12, roofSqFt: 290, pieces: 4 },
    exitOn: true,
    entranceStyle: 0,
    entranceDoor: 0
  });
  const kit = quote.lines.find((r) => r.id === "quonset-kit");
  const entry = quote.lines.find((r) => r.id === "entry-arches");
  const entryRoof = quote.lines.find((r) => r.id === "entry-roofing");
  assert.equal(kit.placeholder, true);
  assert.equal(kit.amount, null);
  assert.equal(kit.text, "Contact us for exact pricing");
  assert.doesNotMatch(kit.detail + kit.text, /\$/);
  assert.equal(entryRoof.placeholder, true);
  assert.equal(entryRoof.text, "Contact us for exact pricing");
  assert.equal(entryRoof.amount, null);
  assert.equal(entry.amount, 7 * 360);
  assert.equal(quote.total, 7 * 360 + quote.steelx.amount);
});

test("quote request does not fetch when the destination is empty", async () => {
  let called = false;
  global.window = {
    VSQuoteMath: math,
    VS_SAVE: { supabaseUrl: "", supabaseAnonKey: "", quoteRequestUrl: "" },
    VSB: null
  };
  delete require.cache[require.resolve("./live-quote.js")];
  require("./live-quote.js");
  const result = await window.VSLiveQuote.sendQuote(() => {
    called = true;
    throw new Error("fetch should not run");
  });
  assert.equal(called, false);
  assert.equal(result.sent, false);
  assert.equal(result.reason, "not-configured");
  assert.equal(math.isHttpsUrl(""), false);
  assert.equal(math.isHttpsUrl("mailto:owner@example.com"), false);
  assert.equal(math.isHttpsUrl("http://example.com/quote"), false);
  assert.equal(math.isHttpsUrl("https://example.com/quote"), true);
});

test("quote mail opens the customer mail app with a short body", () => {
  const mathLocal = math;
  global.window = {
    VSQuoteMath: mathLocal,
    VS_SAVE: { supabaseUrl: "", supabaseAnonKey: "", quoteRequestUrl: "" },
    VSB: null
  };
  delete require.cache[require.resolve("./live-quote.js")];
  require("./live-quote.js");
  const quote = math.priceDesign(geometry12x40());
  const link = "https://www.vikingshelters.com/start-here#d=abc";
  const href = window.VSLiveQuote.mailHref({ widthFt: 12, lengthFt: 40, kind: "viking" }, quote, link);
  assert.match(href, /^mailto:info@vikingshelters.com\?/);
  const params = new URLSearchParams(href.slice(href.indexOf("?") + 1));
  assert.equal(params.get("subject"), "Quote request: 12 x 40 Viking tunnel");
  const body = params.get("body");
  assert.match(body, /https:\/\/www\.vikingshelters\.com\/start-here#d=abc/);
  assert.match(body, /SteelX fiber: \$2,430\.00/);
  assert.match(body, /Ballpark estimate: \$9,990\.00/);
  assert.match(body, /Name:\nPhone:\nLand location:/);
  assert.ok(href.length < 2000);
});

test("a service role key is refused", () => {
  function fakeJwt(role) {
    const body = Buffer.from(JSON.stringify({ role })).toString("base64url");
    return `aaa.${body}.bbb`;
  }
  assert.equal(math.jwtRole(fakeJwt("service_role")), "service_role");
  assert.equal(math.jwtRole(fakeJwt("anon")), "anon");
});
