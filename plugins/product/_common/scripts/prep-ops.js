/* =============================================================================
 * prep-ops.js — page tidying helpers (preamble)
 *
 * Section creation · absorption · renumbering · placeholders.
 * Used the same way as arrow-build.js — config + this file + the actual calls.
 *
 * This writes, so keep each call small and confirm with an audit at every stage. A style or layout
 * setting that is null leaves its property as Figma made it; no number or colour is written here instead.
 * ========================================================================== */

const C = typeof CFG !== "undefined" ? CFG : {};
const SS = C.section_style || {}, PS = C.placeholder_style || {};
const LO = C.layout || {}, PG = C.pages || {};

const hx = h => {
  const n = parseInt(String(h).replace("#", ""), 16);
  return { r: ((n >> 16) & 255) / 255, g: ((n >> 8) & 255) / 255, b: (n & 255) / 255 };
};

/** Where a node sits on the canvas, whatever it is inside. x and y are relative to the parent. */
const canvasXY = n => [n.absoluteTransform[0][2], n.absoluteTransform[1][2]];

/** Section creation. Dropping it to the bottom of the z-order is mandatory —
 *  without it the new section covers existing frames with a white background. */
function createSection(name, x, y, w, h) {
  const s = figma.createSection();
  s.name = name;
  s.x = x; s.y = y;
  s.resizeWithoutConstraints(w, h);
  // the d.ts has fills only, but the runtime SectionNode supports strokes and cornerRadius
  if (SS.fill) s.fills = [{ type: "SOLID", color: hx(SS.fill), ...(SS.fill_opacity != null ? { opacity: SS.fill_opacity } : {}) }];
  if (SS.stroke) s.strokes = [{ type: "SOLID", color: hx(SS.stroke) }];
  if (SS.stroke_weight != null) s.strokeWeight = SS.stroke_weight;
  if (SS.stroke_align) s.strokeAlign = SS.stroke_align;
  if (SS.dash) s.dashPattern = SS.dash;
  if (SS.corner_radius != null) s.cornerRadius = SS.corner_radius;
  figma.currentPage.insertChild(0, s);
  return s;
}

/** Absorption — makes a frame a direct child of a section.
 *  appendChild is refused with a font-load failure where the text uses a local font (not cloud-synced),
 *  but group→ungroup does not go through font validation. No manual dragging needed.
 *  jobs: [[frameId, sectionId], ...] */
async function absorb(jobs) {
  const mutatedNodeIds = [];
  for (const [frameId, sectionId] of jobs) {
    const f = await figma.getNodeByIdAsync(frameId);
    const s = await figma.getNodeByIdAsync(sectionId);
    // Both positions are read off the canvas **before** the group call, so the frame stays where the
    // person sees it wherever it came from: loose on the page, another section, a nested one, or this one.
    const [fx, fy] = canvasXY(f), [sx, sy] = canvasXY(s);
    const g = figma.group([f], s);
    figma.ungroup(g);
    f.x = fx - sx; f.y = fy - sy;
    mutatedNodeIds.push(frameId);
  }
  return { mutatedNodeIds };
}

/** Section resize + neighbour-invasion check.
 *  Sections do not auto-resize. The most common accident when growing one to fit a placeholder is
 *  invading the row below or beside. All four edges have to be checked — vertical alone misses it.
 *  The neighbours are the sections in the same parent, whether that is the page or another section:
 *  their x/y share one coordinate space, so a nested section is checked against its own siblings. */
function resizeSection(section, contentW, contentH) {
  const [side, end] = LO.section_resize_margin || [0, 0];       // left and right · above and below
  section.resizeWithoutConstraints(contentW + side * 2, contentH + end * 2);
  const T = { x: section.x, y: section.y, r: section.x + section.width, b: section.y + section.height };
  return section.parent.children
    .filter(c => c.type === "SECTION" && c.id !== section.id)
    .filter(s => s.x < T.r && s.x + s.width > T.x && s.y < T.b && s.y + s.height > T.y)
    .map(s => s.name);          // safe only when empty
}

/** Renumbering — reassigns NN. in canvas order (row-major).
 *  Protected ranges (numbers slated for deprecation, say) are left alone.
 *  Top-level sections only, on purpose: the NN. number is a page-level convention, one sequence
 *  down the canvas, and a section nested inside one is part of that feature, not a new number. */
function renumber() {
  const BUCKET = LO.row_bucket || 1;
  const PROT = PG.protected_numbers || [];
  const sections = figma.currentPage.children
    .filter(c => c.type === "SECTION" && /^\d+\./.test(c.name) && !PROT.some(p => c.name.startsWith(p)))
    .sort((a, b) => (Math.round(a.y / BUCKET) - Math.round(b.y / BUCKET)) || (a.x - b.x));
  const mutatedNodeIds = [];
  sections.forEach((s, i) => {
    const next = s.name.replace(/^\d+\./, String(i + 1).padStart(2, "0") + ".");
    if (next !== s.name) { s.name = next; mutatedNodeIds.push(s.id); }
  });
  return { mutatedNodeIds, renamed: mutatedNodeIds.length };
}

/** A placeholder frame. Make it a child of the right section at creation time —
 *  that is the principle, rather than absorbing it later. Where the policy is undecided, note TBD in desc. */
async function placeholder(section, name, desc, w, h, relX, relY) {
  const f = figma.createFrame();
  f.name = name;                                   // follows the naming rule — it becomes an arrow target later
  f.resize(w, h);
  if (PS.fill) f.fills = [{ type: "SOLID", color: hx(PS.fill) }];
  if (PS.stroke) f.strokes = [{ type: "SOLID", color: hx(PS.stroke) }];
  if (PS.stroke_weight != null) f.strokeWeight = PS.stroke_weight;
  if (PS.dash) f.dashPattern = PS.dash;             // a dashed border identifies a placeholder
  const t = figma.createText(), font = PS.font;
  await figma.loadFontAsync(font ? { family: font.family, style: font.style } : t.fontName);
  if (font) { t.fontName = { family: font.family, style: font.style }; t.fontSize = font.size; }
  t.characters = (PS.text_prefix || "") + desc;
  if (PS.text_color) t.fills = [{ type: "SOLID", color: hx(PS.text_color) }];
  f.appendChild(t); t.x = 40; t.y = 40;
  section.appendChild(f);
  f.x = relX; f.y = relY;
  return f.id;
}
