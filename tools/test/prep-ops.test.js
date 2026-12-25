/* Fixtures for prep-ops.js — resizeSection's neighbour check and renumber's scope.
 *
 *     node --test tools/test/
 *
 * prep-ops.js is a preamble of function declarations, so the test appends a return of the ones it
 * calls and runs the text against fake `CFG` and `figma` globals, as use_figma would.
 */
const { test } = require("node:test");
const assert = require("node:assert");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");

const { PLUGIN, SCRIPTS } = require("./each-plugin")(__filename, "prep-ops.js");
const SRC = readFileSync(join(SCRIPTS, "prep-ops.js"), "utf8");
const onlyProduct = { skip: PLUGIN !== "product" && "fig keeps its own behaviour until it is removed" };
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
const load = (page) =>
  new AsyncFunction("CFG", "figma", SRC + "\nreturn { resizeSection, renumber };")(
    { layout: { section_resize_margin: [10, 20] }, pages: {} }, { currentPage: page });

const sec = (name, x, y, w, h, children = []) => {
  const s = { type: "SECTION", id: "id:" + name, name, x, y, width: w, height: h, children,
    resizeWithoutConstraints(nw, nh) { this.width = nw; this.height = nh; } };
  for (const c of children) c.parent = s;
  return s;
};

test("resizeSection checks the sections beside it in the same parent, at any depth", async () => {
  const mine = sec("Mine", 0, 0, 100, 100);
  const beside = sec("Beside", 150, 0, 100, 100);        // reached once Mine grows to 200 wide
  const far = sec("Far", 5000, 0, 100, 100);
  const outer = sec("Outer", 0, 0, 9000, 9000, [mine, beside, far]);
  // Overlaps Beside in its own coordinates, but lives in another parent: not a neighbour of Mine.
  const stranger = sec("Stranger", 150, 0, 100, 100);
  const page = { children: [outer, stranger] };
  for (const c of page.children) c.parent = page;
  const { resizeSection } = await load(page);
  assert.deepStrictEqual(resizeSection(mine, 180, 80), ["Beside"]);
  // A top-level section still compares against its top-level siblings.
  const top = sec("Top", 0, 0, 10, 10);
  top.parent = page;
  page.children.push(top);
  assert.deepStrictEqual(resizeSection(top, 140, 80), ["Outer", "Stranger"]);
});

test("renumber stays on top-level sections", async () => {
  const inner = sec("02. Inner", 0, 0, 10, 10);
  const outer = sec("05. Outer", 0, 0, 100, 100, [inner]);
  const page = { children: [outer] };
  const { renumber } = await load(page);
  renumber();
  assert.strictEqual(outer.name, "01. Outer");
  assert.strictEqual(inner.name, "02. Inner");
});

// ── What `product` does differently from the script it came from ──

/** Every position a real node reports follows from its parents, so the fake derives it too. */
const at = (n) => (n.parent ? at(n.parent) : [0, 0]).map((v, i) => v + ((i ? n.y : n.x) || 0));
const place = (n) => Object.defineProperty(n, "absoluteTransform", { get() { const [x, y] = at(this); return [[1, 0, x], [0, 1, y]]; } });
const tree = (parent, ...children) => { parent.children = children; for (const c of children) { c.parent = parent; place(c); } return parent; };
const PREP = (cfg, figma) => new AsyncFunction("CFG", "figma",
  SRC + "\nreturn { absorb, resizeSection, createSection, placeholder, renumber };")(cfg, figma);

const absorbInto = async (frame, target, nodes) => {
  const byId = Object.fromEntries(nodes.map((n) => [n.id, n]));
  const figma = {
    getNodeByIdAsync: async (id) => byId[id] || null,
    // Grouping into a section and ungrouping leaves the frame there with the x and y it had written on it.
    group: ([f], s) => { f.parent = s; return f; }, ungroup() {}, currentPage: { children: [] },
  };
  const { absorb } = await PREP({}, figma);
  await absorb([[frame.id, target.id]]);
  return [frame.x, frame.y];
};
const box = (id, x, y, more = {}) => ({ type: "FRAME", id, name: id, x, y, width: 50, height: 50, ...more });

test("absorb keeps the canvas position from another section", onlyProduct, async () => {
  const f = box("f", 10, 20), from = box("from", 100, 100, { type: "SECTION" }), to = box("to", 500, 0, { type: "SECTION" });
  tree(from, f); tree({ type: "PAGE", x: 0, y: 0 }, from, to);
  assert.deepStrictEqual(await absorbInto(f, to, [f, from, to]), [-390, 120]);
});

test("absorb keeps the canvas position out of a nested section", onlyProduct, async () => {
  const f = box("f", 10, 20), inner = box("inner", 5, 5, { type: "SECTION" }), outer = box("outer", 100, 100, { type: "SECTION" });
  const to = box("to", 500, 0, { type: "SECTION" });
  tree(inner, f); tree(outer, inner); tree({ type: "PAGE", x: 0, y: 0 }, outer, to);
  assert.deepStrictEqual(await absorbInto(f, to, [f, inner, outer, to]), [-385, 125]);
});

test("absorb brings a loose frame in, and leaves one already in the section alone", async () => {
  const f = box("f", 510, 20), to = box("to", 500, 0, { type: "SECTION" });
  tree(to); tree({ type: "PAGE", id: "page", x: 0, y: 0 }, f, to);
  assert.deepStrictEqual(await absorbInto(f, to, [f, to]), [10, 20]);
  const g = box("g", 10, 20), home = box("home", 500, 0, { type: "SECTION" });
  tree(home, g); tree({ type: "PAGE", id: "page", x: 0, y: 0 }, home);
  assert.deepStrictEqual(await absorbInto(g, home, [g, home]), [10, 20]);
});

test("resizeSection reaches past the far edge of what the section holds, wherever that starts", onlyProduct, async () => {
  for (const [margin, w, h] of [[[10, 20], 1530, 1000], [null, 1520, 980]]) {
    const s = sec("S", 0, 0, 1, 1, [{ type: "FRAME", name: "A", x: 80, y: 80, width: 1440, height: 900 }]);
    s.parent = { children: [s] };
    (await PREP({ layout: { section_resize_margin: margin } }, { currentPage: s.parent })).resizeSection(s);
    assert.deepStrictEqual([s.width, s.height], [w, h]);
  }
});

test("renumber leaves excluded sections and their numbers alone", onlyProduct, async () => {
  const list = [sec("01. A", 0, 0, 9, 9), sec("90. Old", 0, 2000, 9, 9), sec("05. B", 0, 4000, 9, 9)];
  const { renumber } = await PREP({ pages: { exclude_sections: ["Old"] } }, { currentPage: { children: list } });
  const plan = renumber(true);
  assert.deepStrictEqual(list.map((s) => s.name), ["01. A", "90. Old", "05. B"]);
  assert.deepStrictEqual(plan.renamed, [{ node: "id:05. B", from: "05. B", to: "02. B" }]);
  renumber();
  assert.deepStrictEqual(list.map((s) => s.name), ["01. A", "90. Old", "02. B"]);
});

test("a null style leaves the property alone", onlyProduct, async () => {
  const made = [];
  const blank = (type) => { const n = { type, children: [], appendChild(c) { this.children.push(c); c.parent = this; },
    resize() {}, resizeWithoutConstraints() {} }; made.push(n); return n; };
  const figma = { createSection: () => blank("SECTION"), createFrame: () => blank("FRAME"),
    createText: () => Object.assign(blank("TEXT"), { fontName: { family: "Any", style: "Regular" } }),
    loadFontAsync: async () => {}, currentPage: { insertChild() {} } };
  const { createSection, placeholder } = await PREP({ section_style: {}, placeholder_style: {} }, figma);
  const s = createSection("S", 0, 0, 10, 10);
  await placeholder(s, "P-Default", "what is open", 10, 10, 0, 0);
  for (const n of made) for (const k of ["fills", "strokes", "strokeWeight", "strokeAlign", "dashPattern", "cornerRadius", "fontSize"])
    assert.ok(!(k in n), `${n.type}.${k} was set to ${JSON.stringify(n[k])}`);
  assert.strictEqual(made.find((n) => n.type === "TEXT").characters, "what is open");
});

test("there is no commonRef", onlyProduct, () => assert.ok(!/commonRef|annotations/.test(SRC)));
