/* Fixtures for repair-ops.js — the repairs for findings that no other script fixes.
 *
 *     node --test tools/test/
 *
 * The script is a preamble of function declarations: the test appends a return of them and runs the text
 * against fake `CFG` and `figma` globals, as use_figma would. Every function plans when `dryRun` is not
 * false, and writes nothing when any job is refused.
 */
const { test } = require("node:test");
const assert = require("node:assert");
const { readFileSync, readdirSync } = require("node:fs");
const { join } = require("node:path");

const PRODUCT = join(__dirname, "..", "..", "plugins", "product");
const SRC = readFileSync(join(PRODUCT, "_common", "scripts", "repair-ops.js"), "utf8");
const CFG = { naming: { arrow_delimiter: " --> ", state_chain_delimiter: " ~ ", label_prefix: "[label] ", state_chain_prefix: "[state] " } };

const all = (n) => [n, ...(n.children || []).flatMap(all)];
const load = (nodes, { collections = [], variables = [], page = { type: "PAGE", children: [] } } = {}) => {
  const figma = {
    currentPage: page, mixed: Symbol("mixed"),
    getNodeByIdAsync: async (id) => nodes.find((n) => n.id === id) || null,
    variables: {
      getVariableByIdAsync: async (id) => variables.find((v) => v.id === id) || null,
      getVariableCollectionByIdAsync: async (id) => collections.find((c) => c.id === id) || null,
    },
  };
  return new Function("CFG", "figma", SRC + "\nreturn { propertiesOf, setProperty, setMode, spread, rename };")(CFG, figma);
};

// ── Component properties ──
const instance = (id, props, defs = {}) => ({
  type: "INSTANCE", id, name: id, componentProperties: props, wrote: [],
  setProperties(p) { this.wrote.push(p); },
  async getMainComponentAsync() { return { type: "COMPONENT", parent: { type: "COMPONENT_SET", componentPropertyDefinitions: defs } }; },
});
const field = (id = "1:2") => instance(id,
  { "Show icon#12:3": { type: "BOOLEAN", value: true }, "Label#4:5": { type: "TEXT", value: "Name" }, Size: { type: "VARIANT", value: "Large" } },
  { "Show icon#12:3": { type: "BOOLEAN", defaultValue: true }, "Label#4:5": { type: "TEXT", defaultValue: "Label" },
    Size: { type: "VARIANT", defaultValue: "Large", variantOptions: ["Large", "Small"] } });

test("propertiesOf lists each property with its full key, value and default", async () => {
  const n = field();
  assert.deepStrictEqual((await load([n]).propertiesOf("1:2"))[0],
    { key: "Show icon#12:3", name: "Show icon", type: "BOOLEAN", value: true, default: true });
});

test("setProperty finds the full key from the name review prints", async () => {
  const n = field();
  const out = await load([n]).setProperty([{ node: "1:2", name: "Show icon", value: false }], false);
  assert.deepStrictEqual(n.wrote, [{ "Show icon#12:3": false }]);
  assert.deepStrictEqual(out.refused, []);
  assert.deepStrictEqual(out.set, [{ node: "1:2", key: "Show icon#12:3", from: true, to: false }]);
});

test("setProperty refuses a name that matches two properties, or none", async () => {
  const n = instance("1:2", { "Icon#1:1": { type: "BOOLEAN", value: true }, "Icon#2:2": { type: "BOOLEAN", value: true } });
  const { setProperty } = load([n]);
  const two = await setProperty([{ node: "1:2", name: "Icon", value: false }], false);
  assert.match(two.refused[0].why, /Icon#1:1.*Icon#2:2/);
  const none = await setProperty([{ node: "1:2", name: "Gone", value: false }], false);
  assert.match(none.refused[0].why, /Icon#1:1/);
  assert.deepStrictEqual(n.wrote, []);
  // The full key settles it.
  await setProperty([{ node: "1:2", name: "Icon#2:2", value: false }], false);
  assert.deepStrictEqual(n.wrote, [{ "Icon#2:2": false }]);
});

test("setProperty refuses a value the property cannot take, and copy", async () => {
  const n = field(), { setProperty } = load([n]);
  for (const [name, value, why] of [["Show icon", "false", /true or false/], ["Size", "Tiny", /Large, Small/], ["Label", "Other", /copy/]])
    assert.match((await setProperty([{ node: "1:2", name, value }], false)).refused[0].why, why);
  assert.deepStrictEqual(n.wrote, []);
});

// ── Colour modes ──
const COLS = [{ id: "c1", name: "Theme", modes: [{ modeId: "m1", name: "Light" }, { modeId: "m2", name: "Dark" }] }];
const VARS = [{ id: "v1", variableCollectionId: "c1" }];
const screen = (id) => {
  const label = { type: "TEXT", id: id + ":t", name: "t", strokes: [], fills: [{ type: "SOLID", boundVariables: { color: { id: "v1" } } }] };
  return { type: "FRAME", id, name: id, fills: [], strokes: [], children: [label], explicitVariableModes: {}, wrote: [],
    findAll(f) { return all(this).slice(1).filter(f); }, setExplicitVariableModeForCollection(c, m) { this.wrote.push([c.id, m]); } };
};

test("setMode sets the mode by its name", async () => {
  const s = screen("1:2");
  const out = await load([s], { collections: COLS, variables: VARS }).setMode([{ node: "1:2", collection: "Theme", mode: "Dark" }], false);
  assert.deepStrictEqual(s.wrote, [["c1", "m2"]]);
  assert.deepStrictEqual(out.set, [{ node: "1:2", collection: "Theme", mode: "Dark" }]);
});

test("setMode refuses a mode or a collection that is not there, and says what is", async () => {
  const s = screen("1:2"), { setMode } = load([s], { collections: COLS, variables: VARS });
  assert.match((await setMode([{ node: "1:2", collection: "Theme", mode: "Night" }], false)).refused[0].why, /Light, Dark/);
  assert.match((await setMode([{ node: "1:2", collection: "Colour", mode: "Dark" }], false)).refused[0].why, /Theme/);
  assert.deepStrictEqual(s.wrote, []);
});

// ── Things that cover each other ──
const part = (id, x, y, w = 100, h = 40, type = "COMPONENT") => ({ type, id, name: id, x, y, width: w, height: h });
const holder = (type, children, more = {}) => ({ type, id: "p", name: "p", ...(type === "SECTION" ? {} : { layoutMode: "NONE" }), width: 120, height: 60, children,
  resizeWithoutConstraints(w, h) { this.width = w; this.height = h; }, ...more });
const covers = (a, b) => a.x < b.x + b.width && a.x + a.width > b.x && a.y < b.y + b.height && a.y + a.height > b.y;

test("spread leaves no two children covering each other, and keeps their order", async () => {
  const kids = [part("a", 10, 10), part("b", 10, 10), part("c", 10, 30), part("d", 400, 10)];
  const p = holder("COMPONENT_SET", kids);
  const out = await load([p]).spread("p", 16, false);
  for (let i = 0; i < kids.length; i++) for (let j = i + 1; j < kids.length; j++) assert.ok(!covers(kids[i], kids[j]), kids[i].id + kids[j].id);
  assert.ok(kids[0].y < kids[1].y && kids[1].y < kids[2].y);
  assert.deepStrictEqual([kids[0].x, kids[0].y, kids[3].x, kids[3].y], [10, 10, 400, 10], "what covers nothing stays put");
  assert.deepStrictEqual(out.moved.map((m) => m.node), ["b", "c"]);
  assert.ok(p.height >= kids[2].y + kids[2].height && p.width >= 500, "the holder grew around them");
});

test("spread moves along a row where the children run in a row", async () => {
  const kids = [part("a", 0, 0), part("b", 90, 0), part("c", 180, 0)];
  await load([holder("SECTION", kids)]).spread("p", 20, false);
  assert.deepStrictEqual(kids.map((k) => [k.x, k.y]), [[0, 0], [120, 0], [240, 0]]);
});

test("spread refuses a parent with auto-layout, and a missing gap", async () => {
  const kids = [part("a", 0, 0), part("b", 0, 0)];
  assert.match((await load([holder("COMPONENT_SET", kids, { layoutMode: "VERTICAL" })]).spread("p", 16, false)).refused[0].why, /auto-layout/);
  assert.match((await load([holder("COMPONENT_SET", kids)]).spread("p", null, false)).refused[0].why, /gap/);
  assert.deepStrictEqual([kids[1].x, kids[1].y], [0, 0]);
});

// ── Names ──
const flowPage = () => {
  const a = part("1:1", 0, 0, 100, 100, "FRAME"), b = part("1:2", 200, 0, 100, 100, "FRAME");
  a.name = "Home"; b.name = "Login-Default";
  const line = { type: "VECTOR", id: "1:3", name: "Login-Default --> Home" }, pill = { type: "FRAME", id: "1:4", name: "[label] Login-Default --> Home" };
  const chain = { type: "VECTOR", id: "1:5", name: "[state] Home ~ Home-Empty" };
  const s = { type: "SECTION", id: "s", name: "01. S", children: [a, b, line, pill, chain] };
  for (const c of s.children) c.parent = s;
  const page = { type: "PAGE", id: "0:1", children: [s] }; s.parent = page;
  return { a, b, line, pill, chain, page, nodes: [s, ...s.children] };
};

test("renaming a screen renames the arrows, labels and state lines that name it", async () => {
  const p = flowPage();
  const out = await load(p.nodes, { page: p.page }).rename([{ node: "1:1", name: "Home-Default" }], false);
  assert.deepStrictEqual([p.a.name, p.line.name, p.pill.name, p.chain.name],
    ["Home-Default", "Login-Default --> Home-Default", "[label] Login-Default --> Home-Default", "[state] Home-Default ~ Home-Empty"]);
  assert.deepStrictEqual(out.renamed.map((r) => r.node), ["1:1", "1:3", "1:4", "1:5"]);
});

test("rename refuses a name another screen has, an empty one, and a layer inside an instance", async () => {
  const p = flowPage(), inner = { type: "FRAME", id: "I9:1;2:2", name: "Frame 1", parent: null };
  const { rename } = load([...p.nodes, inner], { page: p.page });
  for (const [node, name, why] of [["1:1", "Login-Default", /1:2/], ["1:1", " ", /empty/], ["I9:1;2:2", "Row", /component/], ["7:7", "X", /not in this file/]])
    assert.match((await rename([{ node, name }], false)).refused[0].why, why);
  assert.strictEqual(p.a.name, "Home");
});

test("two screens can trade names, and two cannot take the same one", async () => {
  const p = flowPage(), { rename } = load(p.nodes, { page: p.page });
  await rename([{ node: "1:1", name: "Login-Default" }, { node: "1:2", name: "Home" }], false);
  assert.deepStrictEqual([p.a.name, p.b.name, p.line.name], ["Login-Default", "Home", "Home --> Login-Default"]);
  const out = await rename([{ node: "1:1", name: "Same" }, { node: "1:2", name: "Same" }], false);
  assert.match(out.refused[0].why, /1:[12]/);
});

test("renaming one of two screens with the same name leaves the lines, and says which they are", async () => {
  const p = flowPage(), other = part("2:1", 900, 0, 100, 100, "FRAME");
  other.name = "Login-Default"; other.parent = p.page.children[0]; p.page.children[0].children.push(other);
  const out = await load([...p.nodes, other], { page: p.page }).rename([{ node: "2:1", name: "Signup-Default" }], false);
  assert.deepStrictEqual([other.name, p.b.name, p.line.name], ["Signup-Default", "Login-Default", "Login-Default --> Home"]);
  assert.deepStrictEqual(out.lines, [{ node: "1:3", name: "Login-Default --> Home" }, { node: "1:4", name: "[label] Login-Default --> Home" }]);
});

test("a node on another page is refused, not half done", async () => {
  const p = flowPage(), elsewhere = { type: "PAGE", id: "0:2", name: "Cover", children: [] };
  const out = await load(p.nodes, { page: elsewhere }).rename([{ node: "1:1", name: "Home-Default" }], false);
  assert.match(out.refused[0].why, /page/);
  assert.strictEqual(p.a.name, "Home");
});

test("setMode takes a collection's id where two share a name", async () => {
  const s = screen("1:2");
  s.children.push({ type: "TEXT", id: "x", name: "x", strokes: [], fills: [{ type: "SOLID", boundVariables: { color: { id: "v2" } } }] });
  const two = [...COLS, { id: "c2", name: "Theme", modes: [{ modeId: "m9", name: "Dark" }] }], vars = [...VARS, { id: "v2", variableCollectionId: "c2" }];
  const { setMode } = load([s], { collections: two, variables: vars });
  assert.match((await setMode([{ node: "1:2", collection: "Theme", mode: "Dark" }], false)).refused[0].why, /c1.*c2/);
  await setMode([{ node: "1:2", collection: "c2", mode: "Dark" }], false);
  assert.deepStrictEqual(s.wrote, [["c2", "m9"]]);
});

// ── What holds for all of them ──
test("one refused job stops the whole batch", async () => {
  const n = field();
  const out = await load([n]).setProperty([{ node: "1:2", name: "Show icon", value: false }, { node: "1:2", name: "Gone", value: true }], false);
  assert.deepStrictEqual([n.wrote, out.set, out.refused.length], [[], [], 1]);
});

test("a dry run says what it would do and writes nothing", async () => {
  const n = field(), s = screen("3:3"), p = flowPage(), kids = [part("a", 0, 0), part("b", 0, 0)];
  const ops = load([n, s, holder("COMPONENT_SET", kids), ...p.nodes], { collections: COLS, variables: VARS, page: p.page });
  assert.strictEqual((await ops.setProperty([{ node: "1:2", name: "Label", value: "x" }])).refused.length, 1);
  const before = JSON.stringify([kids, p.a.name]);
  // left out, dryRun is a dry run
  assert.strictEqual((await ops.setMode([{ node: "3:3", collection: "Theme", mode: "Dark" }])).set.length, 1);
  assert.strictEqual((await ops.spread("p", 8)).moved.length, 1);
  assert.strictEqual((await ops.rename([{ node: "1:1", name: "Home-Default" }])).renamed.length, 4);
  assert.deepStrictEqual([n.wrote, s.wrote, JSON.stringify([kids, p.a.name])], [[], [], before]);
});

test("repair.md has a row for every tag the scripts can report", () => {
  const scripts = join(PRODUCT, "_common", "scripts");
  const tags = new Set(readdirSync(scripts).filter((f) => f.startsWith("audit-"))
    .flatMap((f) => [...readFileSync(join(scripts, f), "utf8").matchAll(/"(\[[a-z ]+\])"/g)].map((m) => m[1])));
  assert.ok(tags.size > 20, String(tags.size));
  const rows = readFileSync(join(PRODUCT, "skills", "design", "repair.md"), "utf8").split("\n").filter((l) => l.startsWith("|")).map((l) => l.split("|")[1]).join(" ");
  assert.deepStrictEqual([...tags].filter((t) => !rows.includes("`" + t + "`")), []);
});
