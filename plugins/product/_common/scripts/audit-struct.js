/* =============================================================================
 * audit-struct.js — structural audit (read-only, zero writes)
 *
 * Checks: frame membership · out of bounds · frame overlap · section overlap · naming
 *         · variant stacking · library sibling overlap · implicit variable mode
 *         · clipped or overflowing content
 *         · inside a screen: stale layout · stretched row · double border
 *           · stacked fields · field alignment · overlay (the last three need layout_audit patterns)
 *
 * Usage
 *   1) python3 scripts/lib/resolve-config.py --js <fileKey>   → `const CFG = {...};`
 *   2) prepend that one line to this file and hand it to use_figma
 *   3) for another page, one setCurrentPageAsync line at the top (once per script)
 *
 * Returns: { pass, findings } — each finding is { tag, grade, node, msg }. `grade` is "blocking" or
 *          "warning", decided here at the emit site; `node` is the offending node's id or null;
 *          `pass` is true exactly when `findings` is empty.
 *
 * Optional input: `const SECTION = "<section node id>";` — audit that section and the sections nested in
 * it, at any depth. Page-level checks stay out of it ([membership] for loose frames, [order] across all
 * sections), and the result carries a `note` saying so; a section overlapping a neighbour is still
 * reported when either side is in scope.
 * An id not on the page returns one blocking [section] finding; an id inside a section that
 * pages.exclude_sections excludes returns pass with a `note` and no findings.
 *
 * A null pattern skips that check — it keeps a file with no convention from reporting everything.
 * Coordinate and parent checks always run regardless of config (geometry holds with or without a rule).
 * ========================================================================== */

const C = typeof CFG !== "undefined" ? CFG : {};

// <waivers>
// lint.exceptions — findings a person looked at and recorded as drawn on purpose: a carousel slide
// parked past the screen's edge, a map image cropped by its card. Nothing on the node tells those from
// an accident, so the check cannot; the person can, once, and the record keeps it. Each entry is
// { tag, node, reason } and is kept per file (files.<fileKey>.lint.exceptions), because a node id only
// means something inside one file. An entry matches a finding with the same tag and node id, nothing
// wider: a clone has new ids and is judged afresh. A finding that folds several layers under its screen
// is never matched by the screen's id, or one entry would let every later problem on that screen
// through: [clip] matches each cut layer itself before folding (its `parts`), and the six
// inside-a-screen warnings, which keep no layer ids, take no exception at all.
// A matched finding leaves `findings` (so `pass` and every count ignore it) for `waived`, with its
// reason, so the report can still say what was let through and why.
const WAIVERS = ((typeof CFG !== "undefined" && CFG && CFG.lint) || {}).exceptions || [];
const waivedFound = [];
const waive = f => {
  const w = f.node == null ? null : WAIVERS.find(e => e && e.tag === f.tag && String(e.node) === String(f.node));
  if (w) waivedFound.push({ ...f, reason: w.reason == null ? "" : String(w.reason) });
  return !!w;
};
const FOLDED = new Set(["[stale layout]", "[stretched row]", "[double border]", "[stacked fields]", "[field align]", "[overlay]"]);
const settle = o => {
  const kept = o.findings.filter(f => f.parts || FOLDED.has(f.tag) || !waive(f));
  const out = { ...o, pass: kept.length === 0, findings: kept };
  if (waivedFound.length) out.waived = waivedFound.slice();
  return out;
};
// </waivers>
const N = C.naming || {}, P = C.pages || {};

const reOrNull = s => (s ? new RegExp(s) : null);
const anyOf = a => (a && a.length ? new RegExp(a.join("|")) : null);

const NAME_RE = reOrNull(N.frame_pattern);
const SEC_RE = reOrNull(N.section_pattern);
const SEC_EXCLUDE = anyOf(P.exclude_sections);
const LABEL = N.label_prefix || "[label] ";

const skipSection = s => !!(SEC_EXCLUDE && SEC_EXCLUDE.test(s.name));
const isScreen = n => n.type === "FRAME" && !n.name.startsWith(LABEL);
const r = v => Math.round(v);

// <sections-deep>
// Every SECTION at any depth with its absolute origin. A section's children carry x/y relative to
// it and nested sections compose, so a loop over page.children alone never reaches a frame that
// sits one section deeper. `skipped` is inherited: a section inside an excluded one is excluded.
const sectionsDeep = (nodes, skip, ox = 0, oy = 0, inherited = false) => {
  const out = [];
  for (const s of nodes) {
    if (s.type !== "SECTION") continue;
    const ax = ox + s.x, ay = oy + s.y, skipped = inherited || !!skip(s);
    out.push({ s, ax, ay, skipped }, ...sectionsDeep(s.children, skip, ax, ay, skipped));
  }
  return out;
};
// </sections-deep>

const issues = [];
const add = (tag, grade, node, msg) => issues.push({ tag, grade, node: node == null ? null : node, msg });
// <scope-of>
// SECTION narrows an audit to one section and every section nested in it. Given the walk's output,
// scopeOf returns { ids } (the in-scope section ids), { missing: true } or { excluded: true };
// each caller words its own finding or note.
const SEC = typeof SECTION !== "undefined" && SECTION ? String(SECTION) : null;
const scopeOf = all => {
  const t = all.find(d => d.s.id === SEC);
  if (!t) return { missing: true };
  if (t.skipped) return { excluded: true };
  const ids = new Set(), take = n => { ids.add(n.id); for (const c of n.children) if (c.type === "SECTION") take(c); };
  take(t.s);
  return { ids };
};
// </scope-of>
const secs = figma.currentPage.children.filter(c => c.type === "SECTION");   // top level: order and the page-level overlap
const deepAll = sectionsDeep(figma.currentPage.children, skipSection);       // every depth, the whole page
const scope = SEC ? scopeOf(deepAll) : null;
if (scope && scope.missing) { add("[section]", "blocking", null, `section ${SEC} is not on this page`); return { pass: false, findings: issues }; }
if (scope && scope.excluded) return { pass: true, findings: [], note: `section ${SEC} is excluded by pages.exclude_sections; nothing audited` };
const deep = SEC ? deepAll.filter(d => scope.ids.has(d.s.id)) : deepAll;     // the per-section checks
// Section -> the section holding it, built from the walk above (not from `.parent`). A variable
// mode set on an outer section reaches every screen under it, however deep.
const parentOf = new Map();
for (const { s } of deepAll) for (const c of s.children) if (c.type === "SECTION") parentOf.set(c, s);
const chain = s => { const out = []; for (let n = s; n; n = parentOf.get(n)) out.push(n); return out; };

// A screen frame sitting directly on the page = the absorb step was missed.
// clone() and createFrame default their parent to currentPage, so anything not absorbed leaks out here.
for (const f of SEC ? [] : figma.currentPage.children)
  if (isScreen(f))
    add("[membership]", "blocking", f.id, `directly on page (not absorbed into a section): ${f.name} @abs ${r(f.x)},${r(f.y)}`);

for (const { s, skipped } of deep) {
  if (skipped) continue;
  const frames = s.children.filter(isScreen);

  for (const f of frames) {
    // Out of bounds — a section child's x/y is relative to the section.
    // Write an absolute coordinate there and the frame shoots outside the section.
    if (f.x < 0 || f.y < 0 || f.x + f.width > s.width || f.y + f.height > s.height)
      add("[bounds]", "blocking", f.id, `${s.name} / ${f.name} outside (rel ${r(f.x)},${r(f.y)} ${r(f.width)}x${r(f.height)} vs section ${r(s.width)}x${r(s.height)})`);
    if (NAME_RE && !NAME_RE.test(f.name))
      add("[naming]", "warning", f.id, `${s.name} / ${f.name} (pattern mismatch)`);
  }

  for (let i = 0; i < frames.length; i++)
    for (let j = i + 1; j < frames.length; j++) {
      const a = frames[i], b = frames[j];
      if (a.x < b.x + b.width && a.x + a.width > b.x && a.y < b.y + b.height && a.y + a.height > b.y)
        add("[frame overlap]", "blocking", a.id, `${s.name}: ${a.name} ∩ ${b.name}`);
    }

  // Top level only: a nested section is named by its parent's convention (a period holding work
  // sections), so the file's section pattern does not describe it.
  if (SEC_RE && secs.includes(s) && !SEC_RE.test(s.name))
    add("[naming]", "warning", s.id, `section ${s.name} (pattern mismatch)`);
}

// Section overlap — an excluded section on either side is dropped from the check.
// Only siblings are compared: a nested section lies inside its parent by design, and siblings
// share the parent's coordinate space, so their own x/y compare directly.
// Under SECTION every pair with at least one side in scope is still reported, so a target sitting
// on its neighbour is caught; pairs wholly outside it are not.
const wanted = s => !SEC || scope.ids.has(s.id);
const siblingGroups = [secs, ...deepAll.filter(d => !d.skipped).map(d => d.s.children.filter(c => c.type === "SECTION"))];
for (const group of siblingGroups)
  for (let i = 0; i < group.length; i++)
    for (let j = i + 1; j < group.length; j++) {
      const a = group[i], b = group[j];
      if (skipSection(a) || skipSection(b)) continue;
      if (!wanted(a) && !wanted(b)) continue;
      if (a.x < b.x + b.width && a.x + a.width > b.x && a.y < b.y + b.height && a.y + a.height > b.y)
        add("[section overlap]", "blocking", a.id, `${a.name} ∩ ${b.name}`);
    }

// ── Ordering mismatch — does the NN. number agree with the canvas order (row-major) ──
// Protected number ranges are never reassigned, so they are not checked either.
const BUCKET = (C.layout || {}).row_bucket || 1000;
const PROT = P.protected_numbers || [];
const numbered = (SEC ? [] : secs)
  .filter(s => !skipSection(s) && /^\d+\./.test(s.name) && !PROT.some(p => s.name.startsWith(p)))
  .sort((a, b) => (Math.round(a.y / BUCKET) - Math.round(b.y / BUCKET)) || (a.x - b.x));
numbered.forEach((s, i) => {
  const want = String(i + 1).padStart(2, "0");
  const have = s.name.match(/^(\d+)\./)[1];
  if (have !== want) add("[order]", "warning", s.id, `${s.name} → ${want}. (${i + 1} on canvas)`);
});

// ── Split state variants — are one screen's variants broken apart within a column ──
// A transition result (a modal, a dialog) wedged between the parent screen and its variant
// gets crossed by the [state] dashed line, which is straight. Catching it at the placement
// stage is what keeps the arrow stage clean.
// Once a section has [state] chains, they say which frames are variants of one screen, and only
// pairs a chain joins are judged. The name alone cannot: with three-part names such as
// Detail-Toast-Saved and Detail-Toast-Reset, trimming the last part makes "Detail-Toast" look like
// a screen, and a dialog placed between the two toasts is reported although nothing joins them.
// A section with no chains yet is still judged by name, so a wedge is caught before arrows exist.
const screenOf = n => n.replace(/-[^-]+$/, "");     // [screen name] with the trailing suffix removed
const STATE_PREFIX = N.state_chain_prefix || "[state] ";
const CHAIN_DELIM = N.state_chain_delimiter || " ~ ";
for (const { s, skipped } of deep) {
  if (skipped) continue;
  const chained = new Set();
  for (const v of s.children)
    if (v.type === "VECTOR" && v.name.startsWith(STATE_PREFIX) && v.name.includes(CHAIN_DELIM)) {
      const [a, b] = v.name.slice(STATE_PREFIX.length).split(CHAIN_DELIM).map(t => t.trim());
      chained.add(a + "\n" + b); chained.add(b + "\n" + a);
    }
  const frames = s.children.filter(isScreen)
    .map(f => ({ id: f.id, name: f.name, screen: screenOf(f.name), x: f.x, y: f.y, b: f.y + f.height }));
  const byScreen = {};
  for (const f of frames) (byScreen[f.screen] = byScreen[f.screen] || []).push(f);
  for (const [screen, group] of Object.entries(byScreen)) {
    if (group.length < 2) continue;
    // Only compare within one column (close in x) — a different column is not a [state] target at all
    const cols = {};
    for (const f of group) { const k = Math.round(f.x / 8); (cols[k] = cols[k] || []).push(f); }
    for (const col of Object.values(cols)) {
      if (col.length < 2) continue;
      col.sort((a, b) => a.y - b.y);
      for (let i = 1; i < col.length; i++) {
        if (chained.size && !chained.has(col[i - 1].name + "\n" + col[i].name)) continue;
        const top = col[i - 1].b, bot = col[i].y;
        const intruder = frames.find(o =>
          o.screen !== screen && Math.abs(o.x - col[i].x) < 8 && o.y >= top && o.y < bot);
        if (intruder)
          add("[split state]", "blocking", intruder.id, `${s.name}: ${intruder.name} is wedged between ${col[i - 1].name} and ${col[i].name}`);
      }
    }
  }
}

// ── Variant stacking — a component set whose variants sit on top of one another ──
// A variant added to a set with no layout lands on the last one's coordinates, and the set then
// reads as a single component: three states look like one. It survives review because nothing
// about it looks broken — the top variant renders fine and the ones beneath it are simply gone.
// An auto-layout set places every new variant on its own, which is why the note points there.
const inScope = n => { for (let a = n.parent; a; a = a.parent) if (a.type === "SECTION" && scope.ids.has(a.id)) return true; return false; };
for (const cs of figma.currentPage.findAllWithCriteria({ types: ["COMPONENT_SET"] })) {
  if (SEC && !inScope(cs)) continue;
  const v = cs.children;
  let hit = null;
  for (let i = 0; i < v.length && !hit; i++)
    for (let j = i + 1; j < v.length && !hit; j++) {
      const a = v[i], b = v[j];
      if (a.x < b.x + b.width && a.x + a.width > b.x && a.y < b.y + b.height && a.y + a.height > b.y)
        hit = `${a.name} ∩ ${b.name}`;
    }
  if (hit)
    add("[variant stack]", "blocking", cs.id, `${cs.name}: ${hit}${cs.layoutMode === "NONE" ? " (set has no auto-layout)" : ""}`);
}

// ── Library sibling overlap — a set or component covering the one placed beside it ──
// Frame overlap above only looks at frames, so a library page passes it while its components
// sit on top of each other. A set that grows — one variant more, a layout applied — runs past
// the gap it was placed with and buries its neighbour.
const isLib = c => c.type === "COMPONENT_SET" || c.type === "COMPONENT";
for (const { s, skipped } of deep) {
  if (skipped) continue;
  const kids = s.children.filter(isLib);
  for (let i = 0; i < kids.length; i++)
    for (let j = i + 1; j < kids.length; j++) {
      const a = kids[i], b = kids[j];
      if (a.x < b.x + b.width && a.x + a.width > b.x && a.y < b.y + b.height && a.y + a.height > b.y)
        add("[library overlap]", "blocking", a.id, `${s.name}: ${a.name} ∩ ${b.name}`);
    }
}

// ── Default layer names — layers still carrying Figma's auto-generated name ──
// "Frame 427" tells the next person nothing. It is not wrong, it is unread — the file can only be
// navigated by whoever drew it. Layers inside a component instance are the library's, not this
// page's: they cannot be renamed here, so they are excluded and belong to the source library.
const DEFAULT_NAME = /^(Frame|Group|Rectangle|Ellipse|Vector|Line|Polygon|Star|Slice|Component|Union|Subtract|Intersect|Exclude|Image|Arrow)( \d+)?$/;
const inInstance = n => {
  for (let a = n.parent; a && a.type !== "PAGE"; a = a.parent) if (a.type === "INSTANCE") return true;
  return false;
};
for (const { s, skipped } of deep) {
  if (skipped) continue;
  for (const f of s.children.filter(isScreen)) {
    const hits = f.findAll(n => DEFAULT_NAME.test(n.name) && !inInstance(n));
    if (hits.length)
      add("[layer name]", "warning", f.id, `${s.name} / ${f.name}: ${hits.length} on Figma defaults (${hits.slice(0, 3).map(n => n.name).join(", ")}${hits.length > 3 ? ", \u2026" : ""})`);
  }
}

// ── Annotations — pins that pile up rather than inform ──
// Dev Mode pins are cheap to add and nobody removes them. A clone brings every pin its source
// carried, nested instances included, so one screen's notes turn up on every screen cloned from it
// and read as if written for each. Two signals: too many pins on one screen, and the same pin text
// on several screens. Neither is wrong on its own terms; both mean the pins stopped being read.
// Each limit is a number or null, and null skips its warning — the defaults carry the numbers.
const PIN_MAX = (C.annotations || {}).max_per_screen;
const PIN_DUP = (C.annotations || {}).same_text_screens;
const pinText = new Map();
for (const { s, skipped } of deep) {
  if (skipped) continue;
  for (const f of s.children.filter(isScreen)) {
    const pinned = [f, ...f.findAll(n => n.annotations && n.annotations.length)].filter(n => n.annotations && n.annotations.length);
    const labels = pinned.flatMap(n => n.annotations.map(a => (a.labelMarkdown || a.label || "").trim())).filter(Boolean);
    if (PIN_MAX != null && labels.length > PIN_MAX)
      add("[annotation]", "warning", f.id, `${s.name} / ${f.name}: ${labels.length} pins (more than ${PIN_MAX})`);
    for (const l of new Set(labels)) {
      const k = l.slice(0, 80);
      if (!pinText.has(k)) pinText.set(k, []);
      pinText.get(k).push(f.name);
    }
  }
}
for (const [k, frames] of pinText)
  if (PIN_DUP != null && frames.length >= PIN_DUP)
    add("[annotation]", "warning", null, `same pin on ${frames.length} screens (clone residue?): "${k.slice(0, 40)}\u2026" — ${frames.slice(0, 3).join(", ")}${frames.length > 3 ? ", \u2026" : ""}`);

// ── Implicit variable mode — a screen whose colours resolve in a mode nobody chose ──
// A screen bound to a collection with several modes (light/dark, brand A/B) renders in whatever
// mode its nearest ancestor sets — itself, its section, its page — and in the collection default
// where none does. Clone a screen that looked light only because its old page or parent set the
// mode, land it somewhere that does not, and it comes back in the default: bound colours flip and
// anything hand-typed for the old mode vanishes. Nothing about the node looks wrong; only a render
// shows it, and a check that compares it with its siblings misses the case where every screen on
// the page was cloned the same way. So the rule is per screen: bind to a multi-mode collection,
// and some ancestor has to name the mode — even where the default is what it wants, because an
// explicit default survives the next move.
const colCache = {}, varCache = {};
const collectionOf = async id => {
  if (!(id in varCache)) varCache[id] = await figma.variables.getVariableByIdAsync(id);
  const v = varCache[id];
  if (!v) return null;
  if (!(v.variableCollectionId in colCache))
    colCache[v.variableCollectionId] = await figma.variables.getVariableCollectionByIdAsync(v.variableCollectionId);
  return colCache[v.variableCollectionId];
};
const boundIds = n => {
  const ids = [];
  for (const k of ["fills", "strokes"]) {
    const ps = n[k];
    if (Array.isArray(ps)) for (const p of ps) if (p.boundVariables && p.boundVariables.color) ids.push(p.boundVariables.color.id);
  }
  return ids;
};
for (const { s, skipped } of deep) {
  if (skipped) continue;
  for (const f of s.children.filter(isScreen)) {
    const ids = new Set(boundIds(f));
    f.findAll(n => { for (const id of boundIds(n)) ids.add(id); return false; });
    const named = new Set([f, ...chain(s), figma.currentPage].flatMap(n => Object.keys(("explicitVariableModes" in n && n.explicitVariableModes) || {})));
    const unset = {};
    for (const id of ids) {
      const col = await collectionOf(id);
      if (!col || col.modes.length < 2 || named.has(col.id)) continue;
      const u = unset[col.id] = unset[col.id] || { col, n: 0 };
      u.n++;
    }
    for (const { col, n } of Object.values(unset)) {
      const def = (col.modes.find(m => m.modeId === col.defaultModeId) || {}).name || "default";
      add("[mode]", "blocking", f.id, `${s.name} / ${f.name}: ${n} colour(s) bound to "${col.name}" with no mode set on the screen, any section it sits in or the page — renders in the default (${def})`);
    }
  }
}

// ── Clipped and overflowing content — a control cut by its own box, or hanging off the screen ──
// A 28px button inside a cell whose padding leaves 12px, a floating button placed past the frame's
// bottom edge: both come across intact from a canonical screen, both look like a rendering glitch
// in the file, and neither trips a placement check, because every frame is where it should be.
// What is measured is painted content — text, and anything with a visible fill or stroke — so an
// empty wrapper wider than its parent is not reported: nothing of it can be seen being cut. Layout
// boxes, not render bounds, because render bounds come back already clipped and hide the cut.
// Only a clipping box a component defines — a cell, a slot, a field — is judged for cuts. A frame
// the screen clips itself is how a scrolling list, a carousel track or a cropped image is drawn,
// and nothing on the node tells those apart from an accident, so they are left alone.
const painted = n => n.type === "TEXT" ||
  ["fills", "strokes"].some(k => Array.isArray(n[k]) && n[k].some(p => p.visible !== false && (p.opacity == null || p.opacity > 0)));
const union = (a, b) => !a ? b : !b ? a : (() => {
  const x = Math.min(a.x, b.x), y = Math.min(a.y, b.y);
  return { x, y, width: Math.max(a.x + a.width, b.x + b.width) - x, height: Math.max(a.y + a.height, b.y + b.height) - y };
})();
const contentBox = n => {
  if (!n.visible) return null;
  if (painted(n) || !("children" in n)) return painted(n) ? n.absoluteBoundingBox : null;
  let u = null;
  for (const c of n.children) u = union(u, contentBox(c));
  return u;
};
const inComponent = n => { for (let a = n; a && a.type !== "PAGE"; a = a.parent) if (a.type === "INSTANCE") return true; return false; };
const past = (b, p) => Math.max(p.x - b.x, b.x + b.width - p.x - p.width, p.y - b.y, b.y + b.height - p.y - p.height);
for (const { s, skipped } of deep) {
  if (skipped) continue;
  for (const f of s.children.filter(isScreen)) {
    const fbox = f.absoluteBoundingBox;
    const hits = [];
    const walk = (n, clippedBelow) => {
      if (!n.visible) return;
      if (n !== f && !clippedBelow && painted(n) && past(n.absoluteBoundingBox, fbox) > 2)
        hits.push({ node: n.id, msg: `${n.name} hangs off the screen` });
      if (n !== f && n.clipsContent && "children" in n && inComponent(n)) {
        const p = n.absoluteBoundingBox;
        for (const c of n.children) {
          const cb = contentBox(c);
          if (cb && cb.width <= p.width * 3 && past(cb, p) > 2) hits.push({ node: c.id, msg: `${c.name} cut ${Math.round(past(cb, p))}px by ${n.name}` });
        }
      }
      if ("children" in n) for (const c of n.children) walk(c, clippedBelow || (n !== f && n.clipsContent));
    };
    walk(f, false);
    // Each cut layer is waivable on its own (see <waivers>), so the exception is matched here, before
    // the hits are folded into one finding per screen; `parts` keeps every layer id the person may
    // need to record one.
    const open = hits.filter(h => !waive({ tag: "[clip]", grade: "blocking", node: h.node, msg: `${s.name} / ${f.name}: ${h.msg}` }));
    if (open.length)
      issues.push({ tag: "[clip]", grade: "blocking", node: f.id,
        msg: `${s.name} / ${f.name}: ${open.length} (${open.slice(0, 3).map(h => h.msg).join("; ")}${open.length > 3 ? ", \u2026" : ""})`,
        parts: open });
  }
}

// ── Inside a screen — what a rebuilt or reworked screen leaves behind in its layout ──
// Every frame can sit where it should and still draw wrong inside: a form whose fields touch, a list
// row stretched to fill a box, a button laid over a dialog instead of using the dialog's own. These
// come in when a screen is rebuilt from another design system's parts — a part that carried its own
// spacing in code carries none in the file — and they survive review because each screen is looked at
// whole, at a zoom where a missing 24px gap does not show. All are warnings: the screen reads, but
// engineering would build what it measures.
// Three checks are pure geometry and always run. The other three need to know which components are
// fields, and which may float over others; with those patterns null they are skipped.
const LA = C.layout_audit || {};
const FIELD_RE = reOrNull(LA.field_pattern);
const OVERLAY_RE = reOrNull(LA.overlay_pattern);
const shown = n => n.visible !== false;
// Measured on bounding boxes, so a rotated child counts with the room it takes — a divider line can
// carry a rotation of 1e-7 from an earlier transform, and leaving it out reads its two gaps as one.
const flowKids = n => ("children" in n ? n.children.filter(c => shown(c) && c.layoutPositioning !== "ABSOLUTE" && c.absoluteBoundingBox) : []);
const box = n => n.absoluteBoundingBox;
const strokedSides = n => Array.isArray(n.strokes) && n.strokes.some(p => p.visible !== false) &&
  (n.strokeWeight === figma.mixed ? n.strokeLeftWeight > 0 && n.strokeRightWeight > 0 : n.strokeWeight > 0);
const inside = (b, a) => b.x >= a.x && b.y >= a.y && b.x + b.width <= a.x + a.width && b.y + b.height <= a.y + a.height;
// Drawn on this page, not inside a component's own make-up: no instance between it and the screen,
// or a slot nearer than any — a slot's contents are placed here, the rest of an instance is the library's.
const placedHere = n => { for (let a = n.parent; a && a.type !== "PAGE"; a = a.parent) { if (a.type === "SLOT") return true; if (a.type === "INSTANCE") return false; } return true; };
const mid = b => b.y + b.height / 2;
for (const { s, skipped } of deep) {
  if (skipped) continue;
  for (const f of s.children.filter(isScreen)) {
    const found = { "[stale layout]": [], "[stretched row]": [], "[double border]": [], "[stacked fields]": [], "[field align]": [], "[overlay]": [] };
    const walk = (n, framed) => {
      if (!shown(n)) return;
      const H = n.layoutMode === "HORIZONTAL", V = n.layoutMode === "VERTICAL";
      if (n !== f && (H || V)) {
        const ks = flowKids(n);
        // Stale layout: a child no longer where the spacing puts it. Seen after a slot's contents were
        // restructured — the slot took its new height while its other children kept their old places,
        // so two blocks touched and the space between them pooled at the bottom.
        if (n.layoutWrap !== "WRAP" && n.primaryAxisAlignItems !== "SPACE_BETWEEN")
          for (let i = 0; i + 1 < ks.length; i++) {
            const a = box(ks[i]), b = box(ks[i + 1]);
            const gap = H ? b.x - a.x - a.width : b.y - a.y - a.height;
            if (Math.abs(gap - n.itemSpacing) > 1) { found["[stale layout]"].push(`${n.name} ${r(gap)} where its spacing says ${r(n.itemSpacing)}`); break; }
          }
        // Stretched row: a one-line row in a stack, told to fill the stack's height, so its content floats
        // in empty space. Only a row filling down a vertical stack: one stretching to the height of the
        // row beside it is ordinary alignment. Only frames drawn here: a table cell growing to its
        // tallest neighbour, or a field's inner box filling its input, is the component working as made.
        // A row with nothing in it is a spacer.
        if (H && n.type === "FRAME" && n.layoutSizingVertical === "FILL" && n.parent && n.parent.layoutMode === "VERTICAL" && ks.length && placedHere(n)) {
          const natural = n.paddingTop + n.paddingBottom + Math.max(...ks.map(k => box(k).height));
          if (natural <= 64 && n.height >= natural * 2 && n.height > natural + 24) found["[stretched row]"].push(`${n.name} ${r(n.height)}px tall for ${r(natural)}px of content`);
        }
        // Stacked fields: two or more fields one above the other with no space between them. A field
        // that kept its spacing as a margin in code has none of its own here; the container must give it.
        if (FIELD_RE && V && n.itemSpacing === 0) {
          const fields = ks.filter(k => k.type === "INSTANCE" && FIELD_RE.test(k.name));
          if (fields.length >= 2) found["[stacked fields]"].push(`${fields.length} fields with no space between them in ${n.name}`);
        }
      }
      // Field alignment: a label set beside a shorter control, both pinned to the top, so the label's
      // centre sits below the control's — a switch or checkbox riding high beside its label.
      if (FIELD_RE && n.type === "INSTANCE" && H && FIELD_RE.test(n.name) && n.counterAxisAlignItems === "MIN") {
        const cols = flowKids(n);
        if (cols.length >= 2) {
          const label = cols[0].type === "TEXT" ? cols[0] : "findOne" in cols[0] ? cols[0].findOne(x => x.type === "TEXT" && shown(x)) : null;
          const ctl = "findOne" in cols[1] ? cols[1].findOne(x => x.type === "INSTANCE" && shown(x)) : null;
          if (label && ctl && label.absoluteBoundingBox && ctl.absoluteBoundingBox) {
            const d = mid(label.absoluteBoundingBox) - mid(ctl.absoluteBoundingBox);
            if (Math.abs(d) > 4) found["[field align]"].push(`${n.name}: label ${r(Math.abs(d))}px ${d > 0 ? "below" : "above"} its control's centre`);
          }
        }
      }
      // Double border: a bordered part flush against both sides of a bordered box it sits in, so the
      // box's frame shows twice — a bordered list inside a bordered column is the usual one.
      if (n.type === "INSTANCE" && framed && strokedSides(n)) {
        const a = framed.absoluteBoundingBox, b = n.absoluteBoundingBox;
        const flush = a && b && Math.abs(a.x - b.x) <= 1 && Math.abs(a.x + a.width - b.x - b.width) <= 1;
        if (flush && !(Math.abs(a.y - b.y) <= 1 && Math.abs(a.height - b.height) <= 1))
          found["[double border]"].push(`${n.name} inside ${framed.name}`);
      }
      // Overlay: a part laid over another part beside it rather than taken from it — a button drawn on
      // a dialog that has its own. Open menus, tooltips and toasts float by design; overlay_pattern
      // names them, and without it the check is skipped.
      if (OVERLAY_RE && "children" in n) {
        const kids = n.children.filter(shown);
        for (let i = 0; i < kids.length; i++) {
          const A = kids[i];
          if (A.type !== "INSTANCE" || !A.absoluteBoundingBox) continue;
          for (const B of kids.slice(i + 1))
            if (B.type === "INSTANCE" && !OVERLAY_RE.test(B.name) && B.absoluteBoundingBox && inside(B.absoluteBoundingBox, A.absoluteBoundingBox))
              found["[overlay]"].push(`${B.name} on top of ${A.name}`);
        }
      }
      if ("children" in n) for (const c of n.children) walk(c, n.type === "FRAME" && n !== f && strokedSides(n) ? n : framed);
    };
    walk(f, null);
    const say = list => `${s.name} / ${f.name}: ${list.length} (${list.slice(0, 3).join("; ")}${list.length > 3 ? ", …" : ""})`;
    const F = found;
    if (F["[stale layout]"].length) add("[stale layout]", "warning", f.id, say(F["[stale layout]"]));
    if (F["[stretched row]"].length) add("[stretched row]", "warning", f.id, say(F["[stretched row]"]));
    if (F["[double border]"].length) add("[double border]", "warning", f.id, say(F["[double border]"]));
    if (F["[stacked fields]"].length) add("[stacked fields]", "warning", f.id, say(F["[stacked fields]"]));
    if (F["[field align]"].length) add("[field align]", "warning", f.id, say(F["[field align]"]));
    if (F["[overlay]"].length) add("[overlay]", "warning", f.id, say(F["[overlay]"]));
  }
}

// A section audited on its own leaves out the two page-level checks; the note keeps a clean result from
// reading as a whole-page PASS.
const result = settle({ pass: issues.length === 0, findings: issues });
return SEC ? { ...result, note: "page-level checks [membership] and [order] not run" } : result;
