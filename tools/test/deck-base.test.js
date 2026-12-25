// The helpers a deck is built with, against a small stand-in for Figma Slides.
//   node --test tools/test/deck-base.test.js
const { test } = require("node:test");
const assert = require("node:assert");
const { readFileSync, existsSync } = require("node:fs");
const { join } = require("node:path");

const FILE = join(__dirname, "..", "..", "plugins", "product", "_common", "scripts", "deck-base.js");
const SRC = existsSync(FILE) ? readFileSync(FILE, "utf8") : "";
const NAMES = ["hx", "loadFonts", "f", "useSample", "newSlide", "addText", "addRect", "addImageRect", "addLine", "alText", "applyTextStyles", "renderedLines", "manualLines", "isWrapped", "relTo"];

function world({ fonts = [["Ganada Sans", "Bold"], ["Ganada Sans", "Semi Bold"], ["Ganada Sans", "Regular"]], broken = [], styles = [] } = {}) {
  const log = [], loaded = new Set();
  const make = (type, extra = {}) => {
    const n = { type, children: [], parent: null, id: `n${log.length}`, height: 10, width: 10,
      appendChild(c) {
        // Figma refuses this for a node that holds text in a font nobody loaded.
        if (c.children.some((x) => x.font && !loaded.has(x.font))) throw new Error(`Cannot write to node with unloaded font "${c.children[0].font}"`);
        if (c.parent) c.parent.children = c.parent.children.filter((x) => x !== c); this.children.push(c); c.parent = this; log.push(["append", c.type]); },
      remove() { this.parent.children = this.parent.children.filter((x) => x !== this); },
      resize(w, h) { this.width = w; this.height = h; }, ...extra };
    for (const axis of ["x", "y"]) { let v = 0; Object.defineProperty(n, axis, { get: () => v, set(k) { log.push(["place", type, !!this.parent]); v = k; } }); }
    return n;
  };
  const row = make("SLIDE_ROW"), loose = make("PAGE");
  const sample = make("SLIDE", { id: "s1", clone() { const c = make("SLIDE", { speakerNotes: this.speakerNotes, isSkippedSlide: this.isSkippedSlide });
    c.children.push(make("TEXT", { font: "Ganada Sans Light", parent: c })); loose.children.push(c); c.parent = loose; return c; },
    speakerNotes: "How to use this layout", isSkippedSlide: true });
  row.appendChild(sample);
  const figma = {
    listAvailableFontsAsync: async () => fonts.map(([family, style]) => ({ fontName: { family, style } })),
    loadFontAsync: async (x) => { if (broken.includes(x.style)) throw new Error("no"); },
    getNodeByIdAsync: async (id) => (id === "s1" ? sample : null),
    getLocalTextStylesAsync: async () => styles,
    createSlide: () => { const s = make("SLIDE"); row.appendChild(s); return s; },
    createText: () => make("TEXT"), createRectangle: () => make("RECTANGLE"), createLine: () => make("LINE"),
  };
  const template = `const FAMS=["Dara Sans","Ganada Sans"]; const C={bg:hx("#000000"),text:hx("#FFFFFF"),cardSurface:hx("#222222")}; const T={h1:{size:80,style:"Bold",ls:-2,lh:120},body:{size:32,style:"SemiBold",lh:150}};`;
  const api = new Function("figma", `${SRC}\n${template}\nreturn {${NAMES.join(",")}};`)(figma);
  return { api, row, loose, sample, log, make };
}
const text = (segs, height, paragraphSpacing = 0) => ({ height, paragraphSpacing, characters: segs.map((s) => s[0]).join(""),
  getStyledTextSegments: () => segs.map(([characters, fontSize, lineHeight]) => ({ characters, fontSize, lineHeight })) });
const pct = (value) => ({ unit: "PERCENT", value }), px = (value) => ({ unit: "PIXELS", value }), auto = { unit: "AUTO" };

test("no call Figma refuses", () => { assert.ok(SRC); assert.doesNotMatch(SRC, /getNodeById\(|getLocalTextStyles\(|getLocalPaintStyles\(/); });
test("no colour, font family or type size of anybody's in the script", () => {
  const code = SRC.replace(/\/\*[\s\S]*?\*\/|\/\/.*$/gm, "");
  assert.ok(code); assert.doesNotMatch(code, /#[0-9a-fA-F]{6}|Inter|\|\|\s*\d{2,}/);
});
test("a slide copied from a sample is empty and in the sample's row", async () => {
  const { api, row, loose, sample } = world();
  await api.useSample("s1");
  const s = api.newSlide();
  assert.strictEqual(s.parent, row); assert.strictEqual(loose.children.length, 0);
  assert.strictEqual(s.children.length, 0); assert.strictEqual(row.children.length, 2); assert.notStrictEqual(s, sample);
});
test("a copy does not keep the sample's notes, or its being skipped", async () => {
  const { api, sample } = world(); await api.useSample("s1"); const s = api.newSlide();
  assert.strictEqual(s.speakerNotes, ""); assert.strictEqual(s.isSkippedSlide, false);
  assert.strictEqual(sample.speakerNotes, "How to use this layout");
});
test("a sample that is not there is said, not worked around", async () => { await assert.rejects(world().api.useSample("zz"), /zz/); });
test("with no sample a slide is still made", () => { const { api, row } = world(); assert.strictEqual(api.newSlide().parent, row); });
test("everything is put in its parent before it is placed", async () => {
  const { api, make, log } = world(); await api.loadFonts(); const p = make("SLIDE"); log.length = 0;
  const at = { x: 5, y: 6, w: 10, h: 10, len: 10 };
  api.addText(p, { ...at, preset: "h1", chars: "a" }); api.addRect(p, at); api.addImageRect(p, at); api.addLine(p, at);
  const placed = log.filter((l) => l[0] === "place");
  assert.strictEqual(placed.length, 8); assert.ok(placed.every((l) => l[2]));
});
test("the first family that is there is used, whatever way it spells a weight", async () => {
  const { api } = world(); const r = await api.loadFonts();
  assert.strictEqual(r.family, "Ganada Sans"); assert.deepStrictEqual(r.failed, []); assert.strictEqual(r.wanted, "Dara Sans");
  assert.deepStrictEqual(api.f("SemiBold"), { family: "Ganada Sans", style: "Semi Bold" });
});
test("a font that does not load is named", async () => {
  assert.deepStrictEqual((await world({ broken: ["Bold"] }).api.loadFonts()).failed, ["Ganada Sans Bold"]);
  assert.deepStrictEqual((await world({ fonts: [["Ganada Sans", "Bold"]] }).api.loadFonts()).failed, ["Ganada Sans SemiBold"]);
  await assert.rejects(world({ fonts: [["Other", "Bold"]] }).api.loadFonts(), /Dara Sans, Ganada Sans/);
});
test("text with neither a preset nor a size is refused", async () => {
  const { api, make } = world(); await api.loadFonts(); assert.throws(() => api.addText(make("SLIDE"), { chars: "a" }), /preset/);
});
test("a line that broke by itself is found under every kind of line height", () => {
  const { api } = world();
  for (const [lh, one] of [[pct(150), 30], [px(28), 28], [auto, 24]]) {
    assert.strictEqual(api.isWrapped(text([["a\nb", 20, lh]], one * 2)), false);
    assert.strictEqual(api.isWrapped(text([["a\nb", 20, lh]], one * 3)), true);
    assert.strictEqual(api.renderedLines(text([["a\nb", 20, lh]], one * 3)), 3);
  }
});
test("mixed sizes and paragraph spacing are not taken for a broken line", () => {
  const { api } = world();
  assert.strictEqual(api.isWrapped(text([["Big\n", 60, pct(100)], ["small", 20, pct(100)]], 80)), false);
  assert.strictEqual(api.isWrapped(text([["Big\n", 60, pct(100)], ["small", 20, pct(100)]], 100)), true);
  assert.strictEqual(api.isWrapped(text([["a\nb\nc", 20, pct(100)]], 84, 12)), false);
});
test("with automatic line height one line of the same font is measured, and nothing is left behind", () => {
  const { api } = world(); let alive = 0;
  const t = (height) => ({ ...text([["a\nb\nc\nd", 20, auto]], height), clone() {
    alive++; return { set characters(v) {}, set fontSize(v) { this.s = v; }, get height() { return this.s * 1.448; }, remove() { alive--; } }; } });
  assert.strictEqual(api.isWrapped(t(4 * 28.96)), false); assert.strictEqual(api.isWrapped(t(5 * 28.96)), true); assert.strictEqual(alive, 0);
});
test("the measured copy has automatic line height even where the text starts with a fixed one", () => {
  const { api } = world(); let lh = { unit: "PIXELS", value: 100 };
  const t = { ...text([["a", 20, { unit: "PIXELS", value: 100 }], ["\nb", 20, auto]], 100 + 2 * 28.96), clone: () => ({ set characters(v) {}, set fontSize(v) {}, set lineHeight(v) { lh = v; }, get height() { return lh.unit === "AUTO" ? 28.96 : 100; }, remove() {} }) };
  assert.strictEqual(api.isWrapped(t), true);
});
test("one text whose style cannot be bound does not stop the rest", async () => {
  const { api } = world({ styles: [{ id: "S:1", fontName: { family: "Ganada Sans", style: "Bold" }, fontSize: 80 }] });
  const t = (fail) => ({ type: "TEXT", characters: "Title", fontName: { family: "Ganada Sans", style: "Bold" }, fontSize: 80, textStyleId: "", async setTextStyleIdAsync(id) { if (fail) throw new Error("no font"); this.textStyleId = id; } });
  const r = await api.applyTextStyles({ type: "SLIDE", findAllWithCriteria: () => [t(true), t(false)] });
  assert.strictEqual(r.bound, 1); assert.strictEqual(r.left, 1); assert.match(r.failed[0], /Title/);
});
test("named styles are bound, and what is left raw is counted", async () => {
  const { api } = world({ styles: [{ id: "S:1", fontName: { family: "Ganada Sans", style: "Bold" }, fontSize: 80 }] });
  const t = (style, fontSize, fontName = { family: "Ganada Sans", style }) => ({ type: "TEXT", fontName, fontSize, textStyleId: "", async setTextStyleIdAsync(id) { this.textStyleId = id; } });
  const all = [t("Bold", 80), t("Bold", 33), t("", 20, Symbol("mixed")), t("Bold", Symbol("mixed"))];
  const r = await api.applyTextStyles({ type: "SLIDE", findAllWithCriteria: () => all });
  assert.deepStrictEqual(r, { bound: 1, left: 3, failed: [] }); assert.strictEqual(all[0].textStyleId, "S:1");
});
test("two styles of one size: the one with the text's spacing, whichever comes first, and none by guess", async () => {
  const font = { family: "Ganada Sans", style: "Bold" }, style = (id, lh, ls) => ({ id, fontName: font, fontSize: 80, lineHeight: lh, letterSpacing: pct(ls) });
  const theirs = style("S:template", pct(120.00000476), -2), scaffold = style("S:start", auto, 0);
  const t = (lh, ls) => ({ type: "TEXT", characters: "Title", fontName: font, fontSize: 80, lineHeight: lh, letterSpacing: pct(ls), textStyleId: "", async setTextStyleIdAsync(id) { this.textStyleId = id; } });
  for (const styles of [[theirs, scaffold], [scaffold, theirs]]) {
    const a = t(pct(120), -2), b = t(pct(150), 0), r = await world({ styles }).api.applyTextStyles({ type: "SLIDE", findAllWithCriteria: () => [a, b] });
    assert.strictEqual(a.textStyleId, "S:template"); assert.strictEqual(b.textStyleId, "");
    assert.strictEqual(r.left, 1); assert.match(r.failed[0], /more than one/);
  }
});
