/* =============================================================================
 * repair-ops.js — repairs for findings no other script fixes (preamble, WRITES)
 *
 * Used the same way as prep-ops.js: the CFG line, this file, then the calls. What each finding needs is in
 * the drawing skill's repair.md.
 *
 *   propertiesOf(instanceId)                        what an instance's properties are called and set to
 *   setProperty([{ node, name, value }], dryRun)    [default]
 *   setMode([{ node, collection, mode }], dryRun)   [mode]
 *   spread(parentId, gap, dryRun)                   [variant stack], [library overlap]
 *   rename([{ node, name }], dryRun)                [naming], [layer name], [duplicate name]
 *
 * Every write takes `dryRun`, and leaving it out is a dry run: it returns what it would do. A job that
 * cannot be done is returned in `refused` with the reason, and then none of the batch is written — the
 * preview a person said go to is done whole or not at all.
 * ========================================================================== */

const C = typeof CFG !== "undefined" ? CFG : {};
const NM = C.naming || {};
const ARROW_D = NM.arrow_delimiter || " --> ", CHAIN_D = NM.state_chain_delimiter || " ~ ";
const LABEL_P = NM.label_prefix || "[label] ", STATE_P = NM.state_chain_prefix || "[state] ";

/** Plans every job, then writes all of them or, with a refusal or a dry run, none. `plan` returns
 *  { why } or { say, write }; `say` is what the caller reads, one entry or a list. */
async function batch(jobs, plan, dryRun, key) {
  const plans = [];
  for (const j of jobs) plans.push([j, await plan(j)]);
  const refused = plans.filter(([, p]) => p.why).map(([j, p]) => ({ ...j, why: p.why }));
  if (refused.length) return { [key]: [], refused };
  if (dryRun === false) for (const [, p] of plans) await p.write();
  return { [key]: plans.flatMap(([, p]) => p.say), refused };
}
const nodeOf = id => figma.getNodeByIdAsync(id);
const GONE = "not in this file any more — run the review again";
/** Why a node cannot be worked on, or nothing. Every call starts on the file's first page, and a node on
 *  another page is still found by its id, while the arrows and names around it are not. */
function unfit(n) {
  if (!n) return GONE;
  let p = n;
  while (p && p.type !== "PAGE") p = p.parent;
  if (p && p.id !== figma.currentPage.id) return `it is on the page ${p.name}: set that page as the current one first`;
}

/** An instance's properties: { key, name, type, value, default }. The key carries an #id the review leaves
 *  out, because the id differs per file. */
async function propertiesOf(id) {
  const n = await nodeOf(id);
  if (!n || n.type !== "INSTANCE") return [];
  const main = await n.getMainComponentAsync();
  const owner = main && main.parent && main.parent.type === "COMPONENT_SET" ? main.parent : main;
  const defs = (owner && owner.componentPropertyDefinitions) || {};
  return Object.entries(n.componentProperties).map(([key, p]) => ({
    key, name: key.split("#")[0], type: p.type, value: p.value, default: (defs[key] || {}).defaultValue,
    ...((defs[key] || {}).variantOptions ? { options: defs[key].variantOptions } : {}),
  }));
}

function setProperty(jobs, dryRun) {
  return batch(jobs, async ({ node, name, value }) => {
    const n = await nodeOf(node);
    if (unfit(n)) return { why: unfit(n) };
    if (n.type !== "INSTANCE") return { why: "not a component instance" };
    const props = await propertiesOf(node);
    const hit = props.filter(p => p.key === name).concat(props.filter(p => p.key !== name && p.name === name));
    if (!hit.length) return { why: `no property called ${name}; it has ${props.map(p => p.key).join(", ")}` };
    if (hit.length > 1 && hit[0].key !== name) return { why: `${name} is more than one property: ${hit.map(p => p.key).join(", ")} — use the full name` };
    const p = hit[0];
    if (p.type === "TEXT") return { why: "this is copy, which is changed as text with its font loaded" };
    if (p.type === "BOOLEAN" && typeof value !== "boolean") return { why: "takes true or false" };
    if (p.options && !p.options.includes(value)) return { why: `takes one of ${p.options.join(", ")}` };
    return { say: { node, key: p.key, from: p.value, to: value }, write: () => n.setProperties({ [p.key]: value }) };
  }, dryRun, "set");
}

/** The collections the colours under a node are bound to — the ones a mode can matter for. */
async function collectionsUnder(n) {
  const ids = new Set(), take = x => {
    for (const k of ["fills", "strokes"]) if (Array.isArray(x[k]))
      for (const p of x[k]) if (p.boundVariables && p.boundVariables.color) ids.add(p.boundVariables.color.id);
    return false;
  };
  take(n);
  if ("findAll" in n) n.findAll(take);
  const out = new Map();
  for (const id of ids) {
    const v = await figma.variables.getVariableByIdAsync(id);
    const c = v && await figma.variables.getVariableCollectionByIdAsync(v.variableCollectionId);
    if (c) out.set(c.id, c);
  }
  return [...out.values()];
}

function setMode(jobs, dryRun) {
  return batch(jobs, async ({ node, collection, mode }) => {
    const n = await nodeOf(node);
    if (unfit(n)) return { why: unfit(n) };
    const cols = await collectionsUnder(n), hit = cols.filter(c => c.id === collection || c.name === collection);
    if (hit.length !== 1) return { why: `${hit.length ? "more than one collection is" : "no colour here is bound to a collection"} called ${collection}; bound here: ${cols.map(c => `${c.name} (${c.id})`).join(", ") || "none"}` };
    const m = hit[0].modes.find(x => x.name === mode);
    if (!m) return { why: `${collection} has no mode ${mode}; it has ${hit[0].modes.map(x => x.name).join(", ")}` };
    return { say: { node, collection, mode }, write: () => n.setExplicitVariableModeForCollection(hit[0], m.modeId) };
  }, dryRun, "set");
}

/** Moves children that cover one another apart, and nothing else. They are taken in reading order; one that
 *  covers an earlier one goes past it, `gap` away, along the line the children already run on — a row where
 *  they are spread sideways, a column otherwise. The holder grows if they no longer fit. */
async function spread(parentId, gap, dryRun) {
  const p = await nodeOf(parentId);
  const no = why => ({ moved: [], refused: [{ node: parentId, why }] });
  if (unfit(p)) return no(unfit(p));
  if (gap == null) return no("no gap given: use layout.frame_gap, the gap its other children have, or ask");
  if ("layoutMode" in p && p.layoutMode !== "NONE") return no("it has auto-layout, which decides where its children go: change its spacing instead");
  const kids = p.children.filter(c => p.type !== "SECTION" || ["COMPONENT", "COMPONENT_SET", "FRAME"].includes(c.type))
    .map(n => ({ n, x: n.x, y: n.y, w: n.width, h: n.height })).sort((a, b) => a.y - b.y || a.x - b.x);
  const reach = k => Math.max(...kids.map(c => c[k])) - Math.min(...kids.map(c => c[k]));
  const [pos, size] = kids.length && reach("x") > reach("y") && sameLine(kids) ? ["x", "w"] : ["y", "h"];
  if (pos === "x") kids.sort((a, b) => a.x - b.x || a.y - b.y);
  const cover = (a, b) => a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
  const done = [];
  for (const k of kids) {
    for (let hit; (hit = done.find(d => cover(d, k)));) k[pos] = hit[pos] + hit[size] + gap;
    done.push(k);
  }
  const moved = kids.filter(k => k.x !== k.n.x || k.y !== k.n.y);
  const w = Math.max(p.width, ...kids.map(k => k.x + k.w)), h = Math.max(p.height, ...kids.map(k => k.y + k.h));
  if (dryRun === false && moved.length) {
    for (const k of moved) { k.n.x = k.x; k.n.y = k.y; }
    if (w > p.width || h > p.height) p.resizeWithoutConstraints(w, h);
  }
  return { moved: moved.map(k => ({ node: k.n.id, name: k.n.name, x: k.x, y: k.y })), size: [w, h], refused: [] };
}
/** Whether the children that cover something share a row rather than a column. */
const sameLine = kids => {
  let across = 0, down = 0;
  for (let i = 0; i < kids.length; i++) for (let j = i + 1; j < kids.length; j++) {
    const a = kids[i], b = kids[j];
    if (!(a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y)) continue;
    Math.abs(a.x - b.x) > Math.abs(a.y - b.y) ? across++ : down++;
  }
  return across > down;
};

/** Renames layers. A screen's name is what arrows, their labels and state lines hold on to, so those that
 *  name it are renamed with it, in the same call, and listed with it. Where two screens share the old name, no
 *  line says which of them it means: those are left as they are and returned in `lines`, to be asked about. */
async function rename(jobs, dryRun) {
  const sections = [], walk = l => { for (const s of l) if (s.type === "SECTION") { sections.push(s); walk(s.children); } };
  walk(figma.currentPage.children);
  const placed = sections.flatMap(s => s.children);
  const isScreen = n => n.type === "FRAME" && placed.some(c => c.id === n.id);
  const shared = name => placed.filter(c => c.type === "FRAME" && c.name === name).length > 1;
  // Every new name is known before any line is read, so two screens can trade names.
  const screens = jobs.map(j => [placed.find(n => n.id === j.node), j.name]).filter(([n]) => n && isScreen(n)).map(([n, to]) => [n.name, to]);
  const names = new Map(screens.filter(([from]) => !shared(from))), unclear = new Set(screens.map(([from]) => from).filter(shared));
  const all = placed.filter(n => n.name.includes(ARROW_D) || n.name.startsWith(STATE_P)).map(n => {
    const pre = [LABEL_P, STATE_P].find(x => n.name.startsWith(x)) || "", d = pre === STATE_P ? CHAIN_D : ARROW_D;
    const ends = n.name.slice(pre.length).split(d).map(x => x.trim());
    return { n, ends, to: pre + ends.map(x => (names.has(x) ? names.get(x) : x)).join(d) };
  });
  const ask = all.filter(l => l.ends.some(x => unclear.has(x))).map(l => l.n);
  const lines = all.filter(l => l.to !== l.n.name && l.ends.some(x => names.has(x)));
  const out = await batch(jobs, async ({ node, name }) => {
    const n = await nodeOf(node);
    if (unfit(n)) return { why: unfit(n) };
    if (!name || !name.trim()) return { why: "the new name is empty" };
    if (node.includes(";")) return { why: "it belongs to a component: rename it where the component is made" };
    const wanted = c => (jobs.find(j => j.node === c.id) || c).name;
    const twin = isScreen(n) && placed.find(c => c.id !== n.id && c.type === "FRAME" && wanted(c) === name);
    if (twin) return { why: `${twin.id} is called ${name} too, and arrows find a screen by its name` };
    const mine = lines.splice(0).map(l => ({ ...l, from: l.n.name }));          // written once, with the first job
    return { say: [{ node, from: n.name, to: name }, ...mine.map(l => ({ node: l.n.id, from: l.from, to: l.to }))],
             write: () => { n.name = name; for (const l of mine) l.n.name = l.to; } };
  }, dryRun, "renamed");
  return { ...out, lines: ask.map(n => ({ node: n.id, name: n.name })) };
}
