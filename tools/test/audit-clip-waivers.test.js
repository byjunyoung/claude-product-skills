/* Regression fixtures for [clip] and for lint.exceptions (the <waivers> block).
 *
 *     node --test tools/test/
 *
 * [clip] had none. It exists for a floating button placed past the screen's bottom edge and a button
 * cut by the cell it sits in (fig 3.15); those two have to keep blocking while an exception lets a
 * deliberate cut through. The exception cases are the two that asked for it: a carousel slide parked
 * past the screen's right edge, and a map image cropped by its card.
 */
const { test } = require("node:test");
const assert = require("node:assert");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");

const SCRIPTS = join(__dirname, "..", "..", "plugins", "product", "_common", "scripts");
const SRC = readFileSync(join(SCRIPTS, "audit-struct.js"), "utf8");
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;

const PAINT = [{ type: "SOLID", visible: true, opacity: 1 }];
// Absolute boxes are what [clip] measures; x/y are only read for section membership.
const node = (type, name, [x, y, w, h], { clip = false, paint = true, kids = [] } = {}) => {
  const n = {
    type, id: "id:" + name, name, x, y, width: w, height: h, visible: true,
    fills: paint ? PAINT : [], strokes: [], clipsContent: clip,
    absoluteBoundingBox: { x, y, width: w, height: h }, children: kids, findAll: () => [],
  };
  for (const k of kids) k.parent = n;
  return n;
};
const rect = (name, box) => node("RECTANGLE", name, box);

// A 375x800 screen that clips its own content, in one section.
const page = (kids) => {
  const screen = node("FRAME", "Home-Default", [0, 0, 375, 800], { clip: true, paint: false, kids });
  const sec = { type: "SECTION", id: "id:Home", name: "Home", x: 0, y: 0, width: 2000, height: 2000, children: [screen] };
  screen.parent = sec;
  sec.parent = { type: "PAGE" };
  return [sec];
};
const fab = () => rect("FAB", [300, 840, 56, 56]);                       // 40px below the bottom edge
const cellCut = () => node("INSTANCE", "Cell", [16, 100, 120, 44], { clip: true, kids: [rect("Detail", [16, 100, 140, 28])] });
const slide = (trackClips) => node("FRAME", "Track", [16, 100, 343, 160], { clip: trackClips, paint: false,
  kids: [rect("Slide 1", [16, 100, 343, 160]), rect("Slide 2", [375, 100, 343, 160])] });
const mapCard = () => node("INSTANCE", "MapCard", [16, 300, 343, 200], { clip: true, kids: [rect("Map", [-100, 250, 600, 400])] });

const run = (kids, exceptions) =>
  new AsyncFunction("CFG", "SECTION", "figma", SRC)(
    { naming: { label_prefix: "[label] " }, pages: {}, ...(exceptions ? { lint: { exceptions } } : {}) },
    undefined,
    { currentPage: { name: "[UI] Fixture", children: page(kids), findAllWithCriteria: () => [] } },
  );
const clip = (out) => out.findings.filter((f) => f.tag === "[clip]");
const partIds = (out) => clip(out).flatMap((f) => (f.parts || []).map((p) => p.node));

test("a floating button below the bottom edge still blocks, though the screen clips it", async () => {
  const out = await run([fab()]);
  assert.deepStrictEqual(partIds(out), ["id:FAB"]);
  assert.strictEqual(clip(out)[0].grade, "blocking");
  assert.strictEqual(clip(out)[0].node, "id:Home-Default", "one finding per screen, as before");
  assert.match(clip(out)[0].msg, /FAB hangs off the screen/);
});

test("a button cut by the cell a component defines still blocks", async () => {
  assert.deepStrictEqual(partIds(await run([cellCut()])), ["id:Detail"]);
});

test("a carousel slide past the edge blocks, unless its track clips it", async () => {
  assert.deepStrictEqual(partIds(await run([slide(false)])), ["id:Slide 2"]);
  assert.deepStrictEqual(partIds(await run([slide(true)])), []);
});

test("a map cropped by its card is reported as cut, not as hanging off the screen", async () => {
  const out = await run([mapCard()]);
  assert.deepStrictEqual(partIds(out), ["id:Map"]);
  assert.match(clip(out)[0].msg, /Map cut \d+px by MapCard/);
});

test("an exception lets one layer through and keeps the rest of the screen blocking", async () => {
  const out = await run([fab(), slide(false), mapCard()], [
    { tag: "[clip]", node: "id:Slide 2", reason: "carousel, second slide parked off screen" },
    { tag: "[clip]", node: "id:Map", reason: "map image cropped by its card" },
  ]);
  assert.deepStrictEqual(partIds(out), ["id:FAB"]);
  assert.match(clip(out)[0].msg, /^Home \/ Home-Default: 1 \(FAB hangs off the screen\)$/);
  assert.deepStrictEqual(out.waived.map((w) => [w.tag, w.grade, w.node, w.reason]), [
    ["[clip]", "blocking", "id:Slide 2", "carousel, second slide parked off screen"],
    ["[clip]", "blocking", "id:Map", "map image cropped by its card"],
  ]);
  assert.strictEqual(out.pass, false);
});

test("with every cut excepted the screen has no [clip] finding and the result can pass", async () => {
  const out = await run([slide(false), mapCard()], [
    { tag: "[clip]", node: "id:Slide 2", reason: "carousel" },
    { tag: "[clip]", node: "id:Map", reason: "map crop" },
  ]);
  assert.deepStrictEqual(clip(out), []);
  assert.strictEqual(out.waived.length, 2);
  assert.strictEqual(out.pass, out.findings.length === 0);
});

test("an entry on the screen's id lets no cut through — only the cut layer's own does", async () => {
  const out = await run([fab(), mapCard()], [{ tag: "[clip]", node: "id:Home-Default", reason: "whole screen" }]);
  assert.deepStrictEqual(partIds(out), ["id:FAB", "id:Map"]);
  assert.strictEqual(out.waived, undefined);
});

test("an exception matches its tag and node only", async () => {
  const out = await run([mapCard()], [
    { tag: "[bounds]", node: "id:Map", reason: "wrong tag" },
    { tag: "[clip]", node: "id:Map 2", reason: "wrong node" },
    { tag: "[clip]", reason: "no node" },
  ]);
  assert.deepStrictEqual(partIds(out), ["id:Map"]);
  assert.strictEqual(out.waived, undefined, "no `waived` field when nothing was let through");
});

test("an exception applies to a whole-node finding too, and leaves `pass` to what is left", async () => {
  const far = { type: "FRAME", id: "id:Far-Default", name: "Far-Default", x: 5000, y: 5000, width: 100, height: 100,
    children: [], visible: true, fills: [], strokes: [], clipsContent: false,
    absoluteBoundingBox: { x: 5000, y: 5000, width: 100, height: 100 }, findAll: () => [] };
  const sec = { type: "SECTION", id: "id:S", name: "S", x: 0, y: 0, width: 500, height: 300, children: [far] };
  const go = (exceptions) => new AsyncFunction("CFG", "SECTION", "figma", SRC)(
    { naming: { label_prefix: "[label] " }, pages: {}, lint: { exceptions } }, undefined,
    { currentPage: { name: "[UI] Fixture", children: [sec], findAllWithCriteria: () => [] } });
  const before = await go([]);
  assert.ok(before.findings.some((f) => f.tag === "[bounds]"));
  const after = await go([{ tag: "[bounds]", node: "id:Far-Default", reason: "parked on purpose" }]);
  assert.ok(!after.findings.some((f) => f.tag === "[bounds]"));
  assert.deepStrictEqual(after.waived.map((w) => w.tag), ["[bounds]"]);
  assert.strictEqual(after.pass, after.findings.length === 0);
});

test("every audit script settles its result through the same <waivers> block", () => {
  for (const name of ["audit-struct.js", "audit-flow.js", "audit-component.js", "audit-tokens.js"]) {
    const src = readFileSync(join(SCRIPTS, name), "utf8");
    assert.match(src, /\/\/ <waivers>[\s\S]*\/\/ <\/waivers>/, name);
    assert.match(src, /settle\(\{ pass: issues\.length === 0, findings: issues/, name);
  }
});
