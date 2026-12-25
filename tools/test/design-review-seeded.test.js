/* The claim of `product:design-review`'s rules track, held by a test: on a page seeded with one violation
 * per tag, the four audit scripts — run with the plugin's shipped default settings and nothing else —
 * find every seeded violation and nothing that was not seeded.
 *
 *     node --test tools/test/design-review-seeded.test.js
 *
 * The settings come from the real lookup (resolve-config.py --js) with HOME and the working folder
 * pointed at empty temp dirs. One fake page is built and all four scripts read that same tree, so a
 * seed planted for one script cannot quietly trip another.
 */
const { test } = require("node:test");
const assert = require("node:assert");
const { execFileSync } = require("node:child_process");
const { mkdtempSync, readFileSync, rmSync, writeFileSync } = require("node:fs");
const { tmpdir } = require("node:os");
const { join } = require("node:path");

const PRODUCT = join(__dirname, "..", "..", "plugins", "product");
const SCRIPTS = join(PRODUCT, "_common", "scripts");
const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
const source = (name) => readFileSync(join(SCRIPTS, name), "utf8");

// Tags the shipped defaults (or a fake tree) cannot produce, each with its reason. They are asserted
// absent, so an entry that stops being true fails the test. Every tag is producible today:
// layout_audit.field_pattern and overlay_pattern both ship with a value.
const NOT_ON_DEFAULTS = {};

// ── Settings ──
// HOME is moved so no user file is read; that also moves python's user site-packages, so the real
// user base is pinned back for PyYAML. GIT_* is dropped because the resolver can call git.
const USER_BASE = execFileSync("python3", ["-c", "import site;print(site.getuserbase())"], { encoding: "utf8" }).trim();
const resolveCfg = (productYaml, ...args) => {
  const home = mkdtempSync(join(tmpdir(), "review-home-"));
  const cwd = mkdtempSync(join(tmpdir(), "review-cwd-"));
  try {
    if (productYaml) writeFileSync(join(cwd, "product.yaml"), productYaml);
    const env = Object.fromEntries(Object.entries(process.env).filter(([k]) => !k.startsWith("GIT_")));
    Object.assign(env, { HOME: home, PYTHONUSERBASE: USER_BASE });
    const out = execFileSync("python3", [join(SCRIPTS, "lib", "resolve-config.py"), "--js", ...args], { cwd, env, encoding: "utf8" });
    const line = out.trim();
    assert.ok(line.startsWith("const CFG = ") && line.endsWith(";"), line.slice(0, 80));
    return JSON.parse(line.slice("const CFG = ".length, -1));
  } finally {
    rmSync(home, { recursive: true, force: true });
    rmSync(cwd, { recursive: true, force: true });
  }
};

// ── Node builders ──
// x/y are relative to the parent, as in Figma; `link` adds parents and absolute boxes. Only
// containers get `children`, `findAll` and `findOne`. Ids are "id:" + name unless one is given.
const rgb = (h) => ({ r: parseInt(h.slice(1, 3), 16) / 255, g: parseInt(h.slice(3, 5), 16) / 255, b: parseInt(h.slice(5, 7), 16) / 255 });
const solid = (h) => ({ type: "SOLID", color: rgb(h), opacity: 1, visible: true });
const bound = (h, id) => ({ ...solid(h), boundVariables: { color: { type: "VARIABLE_ALIAS", id } } });
const stroked = () => ({ strokes: [bound("#3366FF", "primary")], strokeWeight: 1 });   // bound, so never [unbound]

const node = (type, name, x, y, width, height, props = {}) =>
  ({ type, id: "id:" + name, name, x, y, width, height, visible: true, fills: [], strokes: [], effects: [], ...props });
const box = (type, name, x, y, width, height, children = [], props = {}) =>
  node(type, name, x, y, width, height, { clipsContent: false, children, ...props });
const section = (name, x, children, props = {}) => box("SECTION", name, x, 0, 2000, 2000, children, props);
const frame = (name, x, y, children, props) => box("FRAME", name, x, y, 400, 600, children, props);
// A small screen for the flow section, where geometry is what is measured.
const card = (name, x, y) => box("FRAME", name, x, y, 100, 200);
const vector = (name, ...pts) => node("VECTOR", name, 0, 0, 0, 0, { vectorNetwork: { vertices: pts.map(([x, y]) => ({ x, y })) } });
const instance = (name, x, y, w, h, children = [], props = {}) => box("INSTANCE", name, x, y, w, h, children, { componentProperties: {}, ...props });

const descendants = (n) => (n.children || []).flatMap((c) => [c, ...descendants(c)]);
const link = (n, parent, ox, oy) => {
  n.parent = parent;
  const ax = ox + n.x, ay = oy + n.y;
  n.absoluteBoundingBox = { x: ax, y: ay, width: n.width, height: n.height };
  if (n.children) {
    n.findAll = (pred) => descendants(n).filter(pred);
    n.findOne = (pred) => descendants(n).find(pred) || null;
    for (const c of n.children) link(c, n, ax, ay);
  }
};
const makePage = (name, children) => {
  const page = { type: "PAGE", name, children };
  for (const c of children) link(c, page, 0, 0);
  return page;
};

// ── Variables: one single-mode colour token, and one in a collection with two modes ──
const VARS = [
  { id: "primary", key: "key:primary", name: "primary", resolvedType: "COLOR", variableCollectionId: "base", valuesByMode: { m: { ...rgb("#3366FF"), a: 1 } } },
  { id: "surface", key: "key:surface", name: "surface", resolvedType: "COLOR", variableCollectionId: "theme", valuesByMode: { l: { ...rgb("#101010"), a: 1 } } },
];
const COLLECTIONS = {
  base: { id: "base", name: "Base", modes: [{ modeId: "m", name: "Value" }], defaultModeId: "m" },
  theme: { id: "theme", name: "Theme", modes: [{ modeId: "l", name: "Light" }, { modeId: "d", name: "Dark" }], defaultModeId: "l" },
};

// ── The reference page [default] learns from: Button's Icon is on in every production use ──
const button = (name, iconOn) => instance(name, 20, 20, 80, 40, [], {
  componentProperties: { "Icon#1:2": { type: "BOOLEAN", value: iconOn } },
  getMainComponentAsync: async () => ({ name: "Button", parent: null }),
});
const referencePage = () => makePage("[UI] Reference", [
  section("01. Reference - Buttons", 0, [0, 1, 2, 3, 4, 5].map((i) =>
    frame(`Ref${i}-Default`, 40 + i * 440, 40, [{ ...button("Button", true), id: "id:ref" + i }]))),
]);

// ── The seeded page ──
// Screens that need to be "in the flow" are linked from arrows in the Archive section: flow reads
// those for coverage and does not audit their geometry. The flow section holds real arrows.
const LINKED = [
  "Stray-Default", "Base-Default", "Cover-Default", "Summary", "Ledger-Default", "Invoice-Dialog", "Ledger-Error",
  "Twin-Default", "Pins-Default", "Echo1-Default", "Echo2-Default", "Echo3-Default", "Theme-Default",
  "Layers-Default", "Cut-Default", "Stale-Default", "Stretch-Default", "Border-Default", "Stack-Default",
  "Align-Default", "Overlay-Default", "Fill-Default", "Shade-Default", "Toggle-Default", "Note-Default",
];
const echoPin = () => ({ annotations: [{ label: "Check the total with finance" }] });

const seededPage = () => makePage("[UI] Orders", [
  // [membership]: a screen left directly on the page
  frame("Loose-Default", -1000, 0),

  section("01. Orders - Placement", 0, [
    frame("Stray-Default", 1800, 40),                       // [bounds]: runs past the section's right edge
    frame("Base-Default", 40, 40),                          // [frame overlap]: covered by the next one
    frame("Cover-Default", 240, 40),
    frame("Summary", 700, 40),                              // [naming]: no state suffix
    frame("Orphan-Default", 1160, 40),                      // [coverage]: nothing connects it
  ]),

  // [section overlap]: 2000 wide from 3000, so it reaches into the next section, which starts at 4500
  section("02. Orders - States", 3000, [
    // [split state]: a dialog wedged between a screen and its variant in one column
    frame("Ledger-Default", 40, 40),
    frame("Invoice-Dialog", 40, 680),
    frame("Ledger-Error", 40, 1320),
    // [duplicate name]
    frame("Twin-Default", 500, 40),
    { ...frame("Twin-Default", 960, 40), id: "id:Twin-Default-copy" },
    // [annotation]: more than two pins on one screen
    frame("Pins-Default", 1420, 40, [], { annotations: [{ label: "one" }, { label: "two" }, { label: "three" }] }),
  ]),

  section("03. Orders - Clone residue", 4500, [
    // [annotation]: the same pin text on three screens
    frame("Echo1-Default", 40, 40, [], echoPin()),
    frame("Echo2-Default", 500, 40, [], echoPin()),
    frame("Echo3-Default", 960, 40, [], echoPin()),
    // [mode]: bound to a two-mode collection, no mode set on the screen, section or page
    frame("Theme-Default", 1420, 40, [], { fills: [bound("#101010", "surface")] }),
    // [layer name]: a layer still on Figma's default name
    frame("Layers-Default", 40, 700, [box("FRAME", "Frame 12", 10, 10, 100, 40)]),
    // [clip]: a text layer hanging off the screen's right edge
    frame("Cut-Default", 500, 700, [node("TEXT", "Hanging label", 360, 20, 80, 20)]),
  ]),

  section("04. Orders - Inside a screen", 8000, [
    // [stale layout]: spacing says 24, the children touch
    frame("Stale-Default", 40, 40, [
      box("FRAME", "Stale block", 0, 0, 400, 120, [
        box("FRAME", "First block", 0, 0, 400, 40),
        box("FRAME", "Second block", 0, 40, 400, 40),
      ], { layoutMode: "VERTICAL", itemSpacing: 24 }),
    ]),
    // [stretched row]: a 40px row filling 500px of a vertical stack
    frame("Stretch-Default", 500, 40, [
      box("FRAME", "Row", 0, 0, 400, 500, [box("FRAME", "Cell", 0, 0, 100, 40)], {
        layoutMode: "HORIZONTAL", itemSpacing: 0, layoutSizingVertical: "FILL", paddingTop: 0, paddingBottom: 0,
      }),
    ], { layoutMode: "VERTICAL" }),
    // [double border]: a bordered list flush inside a bordered column
    frame("Border-Default", 960, 40, [
      box("FRAME", "Column", 20, 20, 300, 400, [
        instance("List", 0, 40, 300, 200, [], stroked()),
      ], stroked()),
    ]),
    // [stacked fields]: two fields with no space between them
    frame("Stack-Default", 1420, 40, [
      box("FRAME", "Fields", 0, 0, 400, 80, [
        instance("Form.Item", 0, 0, 400, 40),
        { ...instance("Form.Item", 0, 40, 400, 40), id: "id:Form.Item-2" },
      ], { layoutMode: "VERTICAL", itemSpacing: 0 }),
    ]),
    // [field align]: the label's centre sits well below its control's
    frame("Align-Default", 40, 700, [
      instance("FormField", 0, 0, 300, 48, [
        node("TEXT", "Label", 0, 0, 80, 40),
        box("FRAME", "Control", 88, 0, 60, 20, [instance("Switch", 0, 0, 40, 20)]),
      ], { layoutMode: "HORIZONTAL", itemSpacing: 8, counterAxisAlignItems: "MIN" }),
    ]),
    // [overlay]: a button laid over a dialog
    frame("Overlay-Default", 500, 700, [
      instance("Dialog", 20, 20, 300, 300),
      instance("Button", 100, 100, 80, 40),
    ]),
    // [unbound] blocking: the token's exact colour, typed by hand
    frame("Fill-Default", 960, 700, [node("RECTANGLE", "Exact swatch", 20, 20, 40, 40, { fills: [solid("#3366FF")] })]),
    // [unbound] warning: within the threshold of the token
    frame("Shade-Default", 1420, 700, [node("RECTANGLE", "Near swatch", 20, 20, 40, 40, { fills: [solid("#3569FC")] })]),
    // [default]: Icon left off where every reference use has it on
    frame("Toggle-Default", 40, 1360, [button("Stray button", false)]),
  ]),

  section("05. Orders - Flow", 11000, [
    card("Orders-Default", 100, 100), card("Detail-Default", 500, 100),
    card("Cart-Default", 100, 500), card("Pay-Default", 500, 500),
    card("Search-Default", 100, 900), card("Search-Empty", 100, 1300),
    card("Refund-Default", 500, 900), card("Refund-Error", 500, 1300),
    // Clean controls: an arrow, its label and a state chain that must stay silent
    vector("Orders-Default --> Detail-Default", [200, 200], [488, 200]),
    box("FRAME", "[label] Orders-Default --> Detail-Default", 300, 140, 80, 30),
    vector("[state] Search-Default ~ Search-Empty", [150, 1100], [150, 1300]),
    // [label]: the pill sits below its arrow in z-order
    box("FRAME", "[label] Cart-Default --> Pay-Default", 260, 560, 80, 30),
    // [arrow] warning: stops 40px short of the target
    vector("Cart-Default --> Pay-Default", [200, 600], [460, 600]),
    // [arrow] blocking: the target does not exist
    vector("Pay-Default --> Ghost-Default", [550, 1800], [700, 1800]),
    // [state] warning: elbowed
    vector("[state] Refund-Default ~ Refund-Error", [550, 1100], [580, 1200], [550, 1300]),
    // [state] blocking: one end does not exist
    vector("[state] Refund-Error ~ Ghost-Error", [550, 1500], [550, 1700]),
  ]),

  // [order]: sixth on the canvas, numbered 42
  section("42. Orders - Library", 14000, [
    // [variant stack]: two variants on top of each other
    box("COMPONENT_SET", "Chip", 40, 40, 200, 100, [
      box("COMPONENT", "State=Rest", 0, 0, 80, 40),
      box("COMPONENT", "State=Hover", 10, 10, 80, 40),
    ], { layoutMode: "NONE" }),
    // [library overlap]: two components covering each other
    box("COMPONENT", "Badge", 500, 40, 100, 40),
    box("COMPONENT", "Tag", 550, 40, 100, 40),
    frame("Note-Default", 40, 300),
  ]),

  // [naming]: a top-level section outside the section pattern (unnumbered, so [order] passes it by)
  section("Scratchpad", 17000, []),

  // Excluded from audit; its arrows only feed coverage
  section("Archive", 20000, LINKED.map((name, i) => vector(`Orders-Default --> ${name}`, [0, i], [10, i]))),
]);

// ── What is seeded, finding by finding: [script, tag, grade, node] ──
const SEEDS = [
  ["struct", "[membership]", "blocking", "id:Loose-Default"],
  ["struct", "[bounds]", "blocking", "id:Stray-Default"],
  ["struct", "[frame overlap]", "blocking", "id:Base-Default"],
  ["struct", "[naming]", "warning", "id:Summary"],
  ["struct", "[naming]", "warning", "id:Scratchpad"],
  ["struct", "[section overlap]", "blocking", "id:02. Orders - States"],
  ["struct", "[order]", "warning", "id:42. Orders - Library"],
  ["struct", "[split state]", "blocking", "id:Invoice-Dialog"],
  ["struct", "[variant stack]", "blocking", "id:Chip"],
  ["struct", "[library overlap]", "blocking", "id:Badge"],
  ["struct", "[layer name]", "warning", "id:Layers-Default"],
  ["struct", "[annotation]", "warning", "id:Pins-Default"],
  ["struct", "[annotation]", "warning", null],
  ["struct", "[mode]", "blocking", "id:Theme-Default"],
  ["struct", "[clip]", "blocking", "id:Cut-Default"],
  ["struct", "[stale layout]", "warning", "id:Stale-Default"],
  ["struct", "[stretched row]", "warning", "id:Stretch-Default"],
  ["struct", "[double border]", "warning", "id:Border-Default"],
  ["struct", "[stacked fields]", "warning", "id:Stack-Default"],
  ["struct", "[field align]", "warning", "id:Align-Default"],
  ["struct", "[overlay]", "warning", "id:Overlay-Default"],
  ["flow", "[duplicate name]", "blocking", null],
  ["flow", "[coverage]", "blocking", "id:Orphan-Default"],
  ["flow", "[label]", "warning", "id:[label] Cart-Default --> Pay-Default"],
  ["flow", "[arrow]", "warning", "id:Cart-Default --> Pay-Default"],
  ["flow", "[arrow]", "blocking", "id:Pay-Default --> Ghost-Default"],
  ["flow", "[state]", "warning", "id:[state] Refund-Default ~ Refund-Error"],
  ["flow", "[state]", "blocking", "id:[state] Refund-Error ~ Ghost-Error"],
  ["component", "[default]", "blocking", "id:Stray button"],
  ["tokens", "[unbound]", "blocking", "id:Exact swatch"],
  ["tokens", "[unbound]", "warning", "id:Near swatch"],
  // [section] is planted in the request, not on the page: each script is also asked for a section
  // that is not there (the review skill's optional `section` input).
  ["struct", "[section]", "blocking", null],
  ["flow", "[section]", "blocking", null],
  ["component", "[section]", "blocking", null],
  ["tokens", "[section]", "blocking", null],
];
const MISSING_SECTION = "id:no-such-section";

// ── Running the four scripts ──
const fakeFigma = (page, reference, { vars = VARS } = {}) => ({
  mixed: Symbol("figma.mixed"),
  currentPage: page,
  root: { children: reference ? [page, reference] : [page] },
  setCurrentPageAsync: async () => {},
  variables: {
    getLocalVariablesAsync: async () => vars,
    getVariableByIdAsync: async (id) => vars.find((v) => v.id === id) || null,
    getVariableCollectionByIdAsync: async (id) => COLLECTIONS[id] || null,
  },
});

const script = (file, inputs, cfg, figma) => {
  const names = ["CFG", ...Object.keys(inputs), "figma"];
  return new AsyncFunction(...names, source(file))(cfg, ...Object.values(inputs), figma);
};

const runAll = async (cfg, page, { reference, vars, SECTION } = {}) => {
  page.findAllWithCriteria = ({ types }) => descendants(page).filter((n) => types.includes(n.type));
  const figma = fakeFigma(page, reference, { vars });
  // Component usage is two calls: collect on the reference page, then compare on the target.
  const STAT = reference
    ? await script("audit-component.js", { MODE: "collect", PAGE: reference.name }, cfg, figma)
    : {};
  const section_ = SECTION ? { SECTION } : {};
  return {
    struct: await script("audit-struct.js", section_, cfg, figma),
    flow: await script("audit-flow.js", section_, cfg, figma),
    component: await script("audit-component.js", { MODE: "compare", PAGE: page.name, STAT, ...section_ }, cfg, figma),
    tokens: await script("audit-tokens.js", section_, cfg, figma),
  };
};

const runSeeded = async (cfg) => {
  const whole = await runAll(cfg, seededPage(), { reference: referencePage() });
  const asked = await runAll(cfg, seededPage(), { reference: referencePage(), SECTION: MISSING_SECTION });
  const results = [...Object.entries(whole), ...Object.entries(asked)];
  return {
    findings: results.flatMap(([name, r]) => r.findings.map((f) => ({ script: name, ...f }))),
    waived: results.flatMap(([name, r]) => (r.waived || []).map((f) => ({ script: name, ...f }))),
    results,
  };
};

const line = (script_, tag, grade, node) => `${script_} ${tag} ${grade} ${node}`;
const found = (findings) => findings.map((f) => line(f.script, f.tag, f.grade, f.node)).sort();
const seeded = (seeds) => seeds.map((s) => line(...s)).sort();
const without = (a, b) => [...new Set(a)].filter((x) => !b.includes(x)).sort();

// ── 1. The seeded page ──
test("on the shipped defaults, every seeded violation is found and nothing else", async () => {
  const cfg = resolveCfg(null);
  assert.strictEqual(cfg.meta.layers.length, 1, "only defaults.yaml was read: " + cfg.meta.layers);

  const { findings, waived } = await runSeeded(cfg);
  assert.deepStrictEqual(waived, []);

  const seedTags = SEEDS.map((s) => s[1]);
  const foundTags = findings.map((f) => f.tag);
  const messages = findings.map((f) => `  ${f.script} ${f.tag} ${f.node}: ${f.msg}`).join("\n");
  assert.deepStrictEqual(
    { missing: without(seedTags, foundTags), unexpected: without(foundTags, seedTags) },
    { missing: [], unexpected: [] }, "tags found differ from tags seeded\n" + messages);
  // Finding by finding, so a second unseeded violation under a seeded tag does not hide behind it.
  assert.deepStrictEqual(found(findings), seeded(SEEDS), messages);

  for (const tag of ["[arrow]", "[state]", "[unbound]"])
    assert.deepStrictEqual([...new Set(findings.filter((f) => f.tag === tag).map((f) => f.grade))].sort(),
      ["blocking", "warning"], tag + " appears at both grades");

  // The Severity table is the list of tags there are: each one is seeded or listed as not producible.
  const rules = readFileSync(join(PRODUCT, "skills", "design-review", "rules.md"), "utf8");
  const severity = rules.split(/^## Severity/m)[1].split(/^## /m)[0];
  const table = new Set(severity.split("\n").filter((l) => l.startsWith("|"))
    .flatMap((l) => [...l.split("|")[1].matchAll(/`(\[[^\]`]+\])/g)].map((m) => m[1])));
  assert.ok(table.size >= 27, "the table parse found its rows: " + [...table]);
  const excused = Object.keys(NOT_ON_DEFAULTS);
  assert.deepStrictEqual(without([...table], [...seedTags, ...excused]), [], "in the Severity table but neither seeded nor excused");
  assert.deepStrictEqual(without([...seedTags, ...excused], [...table]), [], "seeded or excused but not in the Severity table");
  assert.deepStrictEqual(excused.filter((t) => foundTags.includes(t)), [], "listed as not producible, yet emitted");
});

// ── 2. A page with no section ──
test("a page with no section: nothing throws, and only [membership] comes back", async () => {
  const cfg = resolveCfg(null);
  const page = makePage("Page 1", [frame("Frame 1", 0, 0), frame("Frame 2", 500, 0)]);
  const out = await runAll(cfg, page, { vars: [] });

  // struct: each frame directly on the page is a blocking [membership]; names are not judged there.
  assert.deepStrictEqual(out.struct.findings.map((f) => [f.tag, f.grade, f.node]),
    [["[membership]", "blocking", "id:Frame 1"], ["[membership]", "blocking", "id:Frame 2"]]);
  assert.strictEqual(out.struct.pass, false);
  assert.strictEqual(out.struct.note, undefined);
  // flow and component read sections only, so both are an empty pass with no note.
  assert.deepStrictEqual(out.flow, { pass: true, findings: [] });
  assert.deepStrictEqual(out.component, { pass: true, findings: [], unknown: [] });
  // tokens: with no colour variable anywhere it says the check was skipped.
  assert.deepStrictEqual(out.tokens, { pass: true, findings: [], note: "no colour tokens found in this file; [unbound] skipped" });
});

// ── 3. An exception ──
test("a finding listed under lint.exceptions moves to waived, and the others remain", async () => {
  const reason = "carousel peek, drawn on purpose";
  const cfg = resolveCfg([
    "files:",
    "  ORDERSKEY:",
    "    lint:",
    "      exceptions:",
    '        - { tag: "[bounds]", node: "id:Stray-Default", reason: "' + reason + '", date: "2026-01-15" }',
    "",
  ].join("\n"), "ORDERSKEY");

  const { findings, waived } = await runSeeded(cfg);
  const excepted = (s) => s[1] === "[bounds]" && s[3] === "id:Stray-Default";
  assert.strictEqual(SEEDS.filter(excepted).length, 1);
  assert.deepStrictEqual(found(findings), seeded(SEEDS.filter((s) => !excepted(s))));
  assert.deepStrictEqual(waived.map((f) => [f.script, f.tag, f.grade, f.node, f.reason]),
    [["struct", "[bounds]", "blocking", "id:Stray-Default", reason]]);
});
