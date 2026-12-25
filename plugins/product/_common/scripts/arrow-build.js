/* =============================================================================
 * arrow-build.js — flow arrow creation helpers (preamble)
 *
 * This is not an audit but a **build preamble**. Prepend the config, append the actual
 * creation calls, and hand the whole thing to use_figma. The same shape as a deck preamble.
 *
 *   const CFG = {...};        ← resolve-config.py --js
 *   <this whole file>
 *   const sec = figma.currentPage.children.find(c => c.name === "01. Member - List");
 *   await straight(sec, "Login-Default", "Home-Default");
 *   return { createdNodeIds: [...] };
 *
 * Coordinates are never computed outside and passed in. They are looked up live inside the
 * script with find() — the user may have rearranged the canvas in the meantime.
 *
 * The config decides the rules (colour, weight, trunk, clearance, labels). Where the page already
 * has arrows, reading their stroke and following it comes first; these defaults apply only otherwise.
 * A setting that is null leaves its property as Figma made it; no number or colour is written here instead.
 * ========================================================================== */

const C = typeof CFG !== "undefined" ? CFG : {};
const AR = C.arrows || {}, LB = AR.label || {}, NM = C.naming || {};

const hx = h => {
  const n = parseInt(String(h).replace("#", ""), 16);
  return { r: ((n >> 16) & 255) / 255, g: ((n >> 8) & 255) / 255, b: (n & 255) / 255 };
};

const COLOR = AR.color ? hx(AR.color) : null;
const WEIGHT = AR.stroke_weight;
const DASH = AR.dash_conditional || null;
const GAP = AR.head_gap || 0;
const TRUNK = AR.trunk;
const CAP = AR.cap || {};

const ARROW_D = NM.arrow_delimiter || " --> ";
const CHAIN_D = NM.state_chain_delimiter || " ~ ";
const LABEL_P = NM.label_prefix || "[label] ";
const STATE_P = NM.state_chain_prefix || "[state] ";

const arrowName = (from, to) => from + ARROW_D + to;
const chainName = (from, to) => STATE_P + from + CHAIN_D + to;

/** Live lookup of a frame, in coordinates relative to `section`. The section's own frames come first; a
 *  name it does not hold is looked for in every other section of the page, so an arrow can end in another
 *  one. It stays a child of the section it starts in. */
function find(section, name) {
  const own = c => c.name === name && c.type === "FRAME";
  let n = section.children.find(own), x, y;
  if (n) { x = n.x; y = n.y; }
  else {
    const found = [], walk = list => { for (const s of list) if (s.type === "SECTION") {
      for (const c of s.children) if (own(c)) found.push([c, s.name]);
      walk(s.children);
    } };
    walk(figma.currentPage.children);
    if (!found.length) throw new Error(`frame not found: ${name}`);
    if (found.length > 1) throw new Error(`more than one frame is called ${name}: in ${found.map(f => f[1]).join(", ")}`);
    n = found[0][0];
    x = n.absoluteTransform[0][2] - section.absoluteTransform[0][2];
    y = n.absoluteTransform[1][2] - section.absoluteTransform[1][2];
  }
  return { x, y, w: n.width, h: n.height, r: x + n.width, b: y + n.height, cx: x + n.width / 2, cy: y + n.height / 2 };
}

/** Sets the stroke: opts.stroke's colour, opacity, weight and dash over the config's. */
function setStroke(v, st, dash) {
  const color = st.color || COLOR, weight = st.weight != null ? st.weight : WEIGHT;
  if (color) v.strokes = [{ type: "SOLID", color, ...(st.opacity != null && st.opacity !== 1 ? { opacity: st.opacity } : {}) }];
  if (weight != null) v.strokeWeight = weight;
  if (dash && dash.length) v.dashPattern = dash;
}

/** Creates an arrow from an array of vertices. Two points is a straight line, three or more a right-angle elbow.
 *  opts: { dashed, bidirectional, stroke: { color, weight, dash, opacity } }
 *  A field present in opts.stroke overrides the config's COLOR / WEIGHT / DASH; `dash: null` is solid
 *  even with `dashed`. A re-sync passes in what styleOf() read off the arrow it replaces. */
const capOf = cap => (cap ? { strokeCap: cap } : {});
async function arrow(parent, name, pts, opts) {
  const o = opts || {};
  const st = o.stroke || {};
  const minX = Math.min(...pts.map(p => p[0])), minY = Math.min(...pts.map(p => p[1]));
  const v = figma.createVector();
  await v.setVectorNetworkAsync({
    vertices: pts.map((p, i) => ({
      x: p[0] - minX, y: p[1] - minY,
      ...capOf(i === 0 ? (o.bidirectional ? CAP.end : CAP.start) : i === pts.length - 1 ? CAP.end : null)
    })),
    segments: pts.slice(1).map((_, i) => ({ start: i, end: i + 1 }))
  });
  setStroke(v, st, "dash" in st ? st.dash : (o.dashed ? DASH : null));
  v.name = name;
  parent.appendChild(v);          // appendChild first, coordinates after
  v.x = minX; v.y = minY;
  return v.id;
}

/** Reads the style off an existing arrow, so a re-sync can hand it to arrow() as opts before the old
 *  vector is deleted. Returns null when the vector has no SOLID stroke (the config's style applies).
 *  Bidirectional means the first vertex carries the end cap, the way arrow() draws it. */
function styleOf(vector) {
  const s = vector.strokes && vector.strokes[0];
  if (!s || s.type !== "SOLID") return null;
  const dash = vector.dashPattern;
  const v0 = vector.vectorNetwork && vector.vectorNetwork.vertices && vector.vectorNetwork.vertices[0];
  return {
    stroke: {
      color: s.color, weight: vector.strokeWeight, dash: dash && dash.length ? [...dash] : null,
      ...(s.opacity != null && s.opacity !== 1 ? { opacity: s.opacity } : {})
    },
    bidirectional: !!v0 && !!CAP.end && v0.strokeCap === CAP.end
  };
}

/** What a new line takes from one already on the page: its colour, weight and opacity, for opts.stroke. Not its
 *  dashes — solid or dashed says what the new line means, and styleOf()'s stroke would copy the old one's. */
function lookOf(vector) {
  const st = styleOf(vector);
  if (!st) return {};
  const { dash, ...look } = st.stroke;
  return look;
}

/* ── Three path patterns ─── */

/** 1) Straight — when the cross-axis coordinates match. Leaves by the side the target is on: right or
 *  left when it is beside, down or up when it is in the same column. */
async function straight(section, fromName, toName, opts) {
  const s = find(section, fromName), d = find(section, toName);
  const pts = d.x >= s.r ? [[s.r, s.cy], [d.x - GAP, s.cy]]
    : d.r <= s.x ? [[s.x, s.cy], [d.r + GAP, s.cy]]
    : d.y >= s.b ? [[s.cx, s.b], [s.cx, d.y - GAP]]
    : [[s.cx, s.y], [s.cx, d.b + GAP]];
  return arrow(section, arrowName(fromName, toName), pts, opts);
}

/** 2) Branching trunk elbow — from one source to several targets.
 *  trunkX must be shared, one per source frame, so the trunks overlap and read as a single line. Left out,
 *  it is arrows.trunk away from the source, or halfway to the target where that is null. */
async function trunkElbow(section, fromName, toName, trunkX, opts) {
  const s = find(section, fromName), d = find(section, toName);
  if (d.x < s.r && d.r > s.x) throw new Error(`${toName} is not beside ${fromName}: use straight, or detour where something is in the way`);
  const left = d.r <= s.x, from = left ? s.x : s.r, to = left ? d.r + GAP : d.x - GAP;
  const tx = trunkX != null ? trunkX : TRUNK != null ? from + (left ? -TRUNK : TRUNK) : (from + (left ? d.r : d.x)) / 2;
  return arrow(section, arrowName(fromName, toName),
    [[from, s.cy], [tx, s.cy], [tx, d.cy], [to, d.cy]], opts);
}

/** 3) Detour (a U shape) — up into the corridor above the row when the direct path crosses another frame.
 *  Arriving from above or below must target the top or bottom edge, not the left or right —
 *  aiming at the left edge and descending vertically leaves the arrowhead parallel to that edge,
 *  pointing at empty space beside it. */
async function detour(section, fromName, toName, corridorY, opts) {
  const s = find(section, fromName), d = find(section, toName);
  if (corridorY == null && TRUNK == null) throw new Error("detour needs corridorY: arrows.trunk is null, so there is no distance to go by");
  const cy = corridorY != null ? corridorY : Math.min(s.y, d.y) - TRUNK;
  return arrow(section, arrowName(fromName, toName),
    [[s.cx, s.y], [s.cx, cy], [d.cx, cy], [d.cx, d.y - GAP]], opts);
}

/** The label pill. Always call it after every arrow is made — the pill has to be above in z-order
 *  or the line runs through the label text. (cx, cy) is the centre point on the line it sits on. */
async function pill(section, forArrowName, text, cx, cy) {
  const font = LB.font, pad = LB.padding || [0, 0];
  const p = figma.createAutoLayout("HORIZONTAL", { name: LABEL_P + forArrowName });
  p.paddingLeft = pad[0]; p.paddingRight = pad[0];
  p.paddingTop = pad[1]; p.paddingBottom = pad[1];
  if (LB.corner_radius != null) p.cornerRadius = LB.corner_radius;
  if (LB.fill) p.fills = [{ type: "SOLID", color: hx(LB.fill) }];
  if (LB.stroke) p.strokes = [{ type: "SOLID", color: hx(LB.stroke) }];
  const t = figma.createText();
  await figma.loadFontAsync(font ? { family: font.family, style: font.style } : t.fontName);
  if (font) { t.fontName = { family: font.family, style: font.style }; t.fontSize = font.size; }
  t.characters = text;
  if (LB.text_color) t.fills = [{ type: "SOLID", color: hx(LB.text_color) }];
  p.appendChild(t);
  section.appendChild(p);
  p.x = cx - p.width / 2;         // centred after the hug measurement completes
  p.y = cy - p.height / 2;
  return p.id;
}

/** [state] chain — a headless dashed line joining one screen's adjacent state variants.
 *  It marks a grouping, not a transition. Use it only on pairs that touch vertically in one column —
 *  another frame in between gets crossed by the straight line. The two need a gap between them: with none
 *  the line has no length and nobody sees it.
 *  opts.stroke works as in arrow(); a re-sync passes styleOf()'s stroke so the style survives. Dashed
 *  unless opts.stroke.dash says otherwise (`dash: null` is solid). */
async function stateLink(section, fromName, toName, opts) {
  const st = (opts && opts.stroke) || {};
  const f = find(section, fromName), t = find(section, toName);
  if (t.y <= f.b) throw new Error(`no gap below ${fromName} for a line to ${toName}: move ${toName} down first`);
  const v = figma.createVector();
  await v.setVectorNetworkAsync({                 // no strokeCap = no arrowhead
    vertices: [{ x: 0, y: 0 }, { x: 0, y: t.y - f.b }],
    segments: [{ start: 0, end: 1 }]
  });
  setStroke(v, st, "dash" in st ? st.dash : DASH);
  v.name = chainName(fromName, toName);
  section.appendChild(v);
  v.x = f.cx; v.y = f.b;
  return v.id;
}

/** Whether the path crosses another frame, in this section or any other the path runs over. Judge with straight
 *  first, and on a hit promote to trunkElbow or detour. */
function hits(section, pts, exclude) {
  const skip = new Set(exclude || []);
  const rects = [];
  const take = (s, dx, dy) => { for (const c of s.children)
    if (c.type === "FRAME" && !c.name.startsWith(LABEL_P) && !skip.has(c.name))
      rects.push({ name: c.name, x: c.x + dx, y: c.y + dy, r: c.x + dx + c.width, b: c.y + dy + c.height }); };
  take(section, 0, 0);
  const walk = list => { for (const s of list) if (s.type === "SECTION") {
    if (s.id !== section.id) take(s, s.absoluteTransform[0][2] - section.absoluteTransform[0][2], s.absoluteTransform[1][2] - section.absoluteTransform[1][2]);
    walk(s.children);
  } };
  walk(figma.currentPage.children);
  const out = [];
  for (let i = 1; i < pts.length; i++) {
    const sx = Math.min(pts[i-1][0], pts[i][0]), sr = Math.max(pts[i-1][0], pts[i][0]);
    const sy = Math.min(pts[i-1][1], pts[i][1]), sb = Math.max(pts[i-1][1], pts[i][1]);
    for (const f of rects)
      if (sx < f.r && sr > f.x && sy < f.b && sb > f.y) out.push(f.name);
  }
  return [...new Set(out)];
}
