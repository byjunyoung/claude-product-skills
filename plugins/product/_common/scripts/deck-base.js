/* =====================================================================
 * DECK BASE — the helpers a Figma Slides deck is built with
 *
 * A build script is this file, then the template.js that /product:slides measured from the
 * template (setup.md), then the slides. The functions here are declarations, and read C, T
 * and FAMS only when they are called, so those may be defined below.
 *
 * There are no values in this file. Colours, sizes, fonts and positions are template.js's:
 * one pinned here would show up in every other team's deck.
 *
 *   FAMS  ['<family>', '<second choice>']           in order of preference
 *   C     { bg, text, cardSurface, ... }            colours, 0–1
 *   T     { h1: {size, style, ls, lh}, ... }        ls and lh in percent
 *
 * Every helper puts a node in its parent before it places it. The other way round it moves.
 * ===================================================================== */

function hx(h) {
  const n = parseInt(h.slice(1), 16);
  return { r: ((n >> 16) & 255) / 255, g: ((n >> 8) & 255) / 255, b: (n & 255) / 255 };
}

/* ---- Fonts ------------------------------------------------------------
 * Call once, first. Returns what was used and what did not load, by name: a deck in a
 * substitute font has other widths, so the person has to hear of it. One family writes a
 * weight 'SemiBold' and the next 'Semi Bold'; f() finds the one this family has. */
let FAM = null, _styles = {};
const _plain = (s) => s.toLowerCase().replace(/[\s-]/g, '');
async function loadFonts() {
  const avail = (await figma.listAvailableFontsAsync()).map(a => a.fontName);
  FAM = FAMS.find(x => avail.some(a => a.family === x)) || null;
  if (!FAM) throw new Error(`none of the template's fonts are here: ${FAMS.join(', ')}`);
  _styles = {};
  for (const a of avail) if (a.family === FAM) _styles[_plain(a.style)] = a.style;
  const failed = [];
  for (const s of new Set(Object.values(T).map(t => t.style))) {
    try {
      if (!_styles[_plain(s)]) throw new Error('not in this family');
      await figma.loadFontAsync(f(s));
    } catch (e) { failed.push(`${FAM} ${s}`); }
  }
  return { family: FAM, wanted: FAMS[0], failed };
}
function f(style) { return { family: FAM, style: _styles[_plain(style)] || style }; }

/* ---- Named text styles -------------------------------------------------
 * After the build, bind each text to the file's own style of the same family, weight and
 * size. What is left has mixed formatting, a size outside the scale, or a font that does not
 * load here, which is named in `failed`: one such text does not stop the others.
 * A file keeps the styles it started with beside the template's, and some have the same family,
 * weight and size. Then line height and letter spacing decide, and where they do not, nothing is
 * bound: the wrong style changes how the text looks. */
let _styleIdx = null;
const _same = (a, b) => !!a && !!b && a.unit === b.unit && (a.unit === 'AUTO' || Math.abs(a.value - b.value) < 0.01);
async function applyTextStyles(root) {
  if (!_styleIdx) {
    _styleIdx = {};
    for (const s of await figma.getLocalTextStylesAsync()) (_styleIdx[`${s.fontName.family}|${s.fontName.style}|${s.fontSize}`] ||= []).push(s);
  }
  let bound = 0, left = 0; const failed = [];
  for (const t of root.type === 'TEXT' ? [root] : root.findAllWithCriteria({ types: ['TEXT'] })) {
    const mixed = typeof t.fontName === 'symbol' || typeof t.fontSize === 'symbol';
    let found = (!mixed && _styleIdx[`${t.fontName.family}|${t.fontName.style}|${t.fontSize}`]) || [];
    if (found.length > 1) {
      found = found.filter(s => _same(s.lineHeight, t.lineHeight) && _same(s.letterSpacing, t.letterSpacing));
      if (found.length !== 1) { left++; failed.push(`${t.characters.slice(0, 40)}: more than one named style of this size, none of them clearly its own`); continue; }
    }
    if (!found.length) { left++; continue; }
    const id = found[0].id;
    try {
      if (t.textStyleId !== id) { await figma.loadFontAsync(t.fontName); await t.setTextStyleIdAsync(id); }
      bound++;
    } catch (e) { left++; failed.push(`${t.characters.slice(0, 40)}: ${e.message}`); }
  }
  return { bound, left, failed };
}

/* ---- Slides ------------------------------------------------------------
 * A slide made from nothing has no theme. So name a sample the template brought in, once,
 * `await useSample(id)`, and newSlide() copies that and empties it. The copy is put in the
 * sample's own row: left alone it can land outside the deck. It is emptied first, since Figma will
 * not move a node holding text in a font that is not loaded, and the sample's speaker notes and
 * its being skipped are the sample's, not the new slide's. */
let _sample = null;
async function useSample(id) {
  _sample = await figma.getNodeByIdAsync(id);
  if (!_sample) throw new Error(`no sample slide ${id} in this file`);
}
function newSlide(bg) {
  let s;
  if (_sample) {
    s = _sample.clone();
    for (const c of [...s.children]) c.remove();
    _sample.parent.appendChild(s);
    s.speakerNotes = '';
    s.isSkippedSlide = false;
  } else {
    s = figma.createSlide();
  }
  s.fills = [{ type: 'SOLID', color: bg || C.bg }];
  return s;
}

function addText(parent, o) {
  const p = o.preset ? T[o.preset] : {};
  const size = o.size || (p && p.size), style = o.style || (p && p.style);
  if (!size || !style) throw new Error(`addText needs a preset of T, or a size and a style: ${o.preset || o.chars}`);
  const t = figma.createText(); parent.appendChild(t);
  t.fontName = f(style);
  t.characters = o.chars || '';
  t.fontSize = size;
  t.textAlignHorizontal = o.align || 'LEFT';
  t.fills = [{ type: 'SOLID', color: o.color || C.text, opacity: (o.fillOpacity != null ? o.fillOpacity : 1) }];
  const ls = (o.ls != null ? o.ls : p.ls); if (ls != null) t.letterSpacing = { unit: 'PERCENT', value: ls };
  const lh = (o.lh != null ? o.lh : p.lh); if (lh != null) t.lineHeight = { unit: 'PERCENT', value: lh };
  if (o.w) { t.textAutoResize = 'HEIGHT'; t.resize(o.w, t.height); }
  if (o.x != null) t.x = o.x; if (o.y != null) t.y = o.y;
  return t;
}

function addRect(parent, o) {
  const r = figma.createRectangle(); parent.appendChild(r);
  r.resize(o.w, o.h);
  r.fills = [{ type: 'SOLID', color: o.fill || C.cardSurface }];
  if (o.radius) r.cornerRadius = o.radius;
  if (o.x != null) r.x = o.x; if (o.y != null) r.y = o.y;
  return r;
}

// 'FIT', the default, crops nothing. 'FILL' crops: photographs and backgrounds only.
function addImageRect(parent, o) {
  const r = addRect(parent, o);
  if (o.imageHash) r.fills = [{ type: 'IMAGE', imageHash: o.imageHash, scaleMode: o.scaleMode || 'FIT' }];
  return r;
}

function addLine(parent, o) {                            // rot is in degrees
  const l = figma.createLine(); parent.appendChild(l);
  l.resize(o.len, 0);
  if (o.rot) l.rotation = o.rot;
  l.strokes = [{ type: 'SOLID', color: o.color || C.text }];
  l.strokeWeight = o.weight || 1;
  if (o.x != null) l.x = o.x; if (o.y != null) l.y = o.y;
  return l;
}

// Text inside an auto-layout frame. Directly under a slide, layoutSizing throws.
function alText(parent, o) {
  const t = addText(parent, o);
  if (o.fill) t.layoutSizingHorizontal = 'FILL';
  return t;
}

/* ---- Lines that broke by themselves -------------------------------------
 * The height the text would have if only its own line breaks counted, against the height it
 * has. Each line is as tall as its tallest run. AUTO has no number to read and differs by font,
 * so one line of the same text is measured on a copy, which is removed. Where that cannot be
 * done, 1.2 of the size stands for it. */
function _autoLine(t, size) {
  let c;
  try {
    c = t.clone();
    c.textAutoResize = 'WIDTH_AND_HEIGHT';
    c.characters = 'A';
    c.fontSize = size;
    c.lineHeight = { unit: 'AUTO' };
    return c.height;
  } catch (e) { return size * 1.2; } finally { if (c) c.remove(); }
}
function _lineHeights(t) {
  const out = [0]; let last = 0;
  for (const s of t.getStyledTextSegments(['fontSize', 'lineHeight'])) {
    const lh = s.lineHeight, h = lh.unit === 'PIXELS' ? lh.value : lh.unit === 'PERCENT' ? s.fontSize * lh.value / 100 : _autoLine(t, s.fontSize);
    s.characters.split('\n').forEach((part, i, all) => {
      if (i) out.push(0);
      if (part || i < all.length - 1) out[out.length - 1] = Math.max(out[out.length - 1], h);
    });
    last = h;
  }
  if (!out[out.length - 1]) out[out.length - 1] = last;   // the text ends in a line break
  return out;
}
function manualLines(t) { return _lineHeights(t).length; }
function renderedLines(t) {
  const hs = _lineHeights(t), own = hs.reduce((a, b) => a + b, 0) + (t.paragraphSpacing || 0) * (hs.length - 1);
  const shortest = Math.min(...hs.filter(h => h > 0));
  return hs.length + Math.max(0, Math.round((t.height - own) / shortest)) || hs.length;
}
function isWrapped(t) { return renderedLines(t) > manualLines(t); }

/* ---- Where a node is on its slide ---------------------------------------
 * x and y of a node are relative to its parent. absoluteBoundingBox is not. */
function relTo(slide, node) {
  const a = node.absoluteBoundingBox, s = slide.absoluteBoundingBox;
  return { x: a.x - s.x, y: a.y - s.y, w: a.width, h: a.height };
}
