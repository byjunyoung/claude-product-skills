/* Regression fixtures for arrow-build.js — a re-synced arrow keeps the style of the one it replaces.
 *
 *     node --test tools/test/
 *
 * The script is a build preamble that runs inside the Figma sandbox against `CFG` and `figma`
 * globals. A test supplies both; the fake vector keeps its network on `vectorNetwork`, where
 * Figma's real VectorNode exposes it, so `styleOf` reads the same shape it would read live.
 */
const { test } = require("node:test");
const assert = require("node:assert");
const { readFileSync } = require("node:fs");
const { join } = require("node:path");

const { PLUGIN, SCRIPTS } = require("./each-plugin")(__filename, "arrow-build.js");
const SRC = readFileSync(join(SCRIPTS, "arrow-build.js"), "utf8");
const onlyProduct = { skip: PLUGIN !== "product" && "fig keeps its own behaviour until it is removed" };
const STYLED = { arrows: { color: "#4A5463", stroke_weight: 3, dash_conditional: [12, 8], head_gap: 12, trunk: 120,
  cap: { start: "ROUND", end: "ARROW_EQUILATERAL" } } };

const build = () => {
  const figma = {
    createVector: () => ({
      id: "v1",
      async setVectorNetworkAsync(net) { this.vectorNetwork = net; },
    }),
  };
  return new Function("CFG", "figma", SRC + "\nreturn { arrow, styleOf };")(STYLED, figma);
};

const parent = () => ({ vector: null, appendChild(v) { this.vector = v; } });
const STROKE = { color: { r: 1, g: 0, b: 0 }, weight: 2, dash: [4, 4] };

test("stroke override is applied", async () => {
  const { arrow } = build(), p = parent();
  await arrow(p, "a --> b", [[0, 0], [10, 0]], { stroke: STROKE });
  assert.deepStrictEqual(p.vector.strokes[0].color, { r: 1, g: 0, b: 0 });
  assert.strictEqual(p.vector.strokeWeight, 2);
  assert.deepStrictEqual(p.vector.dashPattern, [4, 4]);
});

test("stroke dash null is solid even when dashed", async () => {
  const { arrow } = build(), p = parent();
  await arrow(p, "a --> b", [[0, 0], [10, 0]], { dashed: true, stroke: { dash: null } });
  assert.ok(!p.vector.dashPattern || p.vector.dashPattern.length === 0);
});

test("styleOf round-trips", async () => {
  const { arrow, styleOf } = build(), p = parent();
  await arrow(p, "a --> b", [[0, 0], [10, 0]], { stroke: STROKE });
  assert.deepStrictEqual(styleOf(p.vector), { stroke: STROKE, bidirectional: false });
});

test("styleOf reads a bidirectional arrow", async () => {
  const { arrow, styleOf } = build(), p = parent();
  await arrow(p, "a --> b", [[0, 0], [10, 0]], { bidirectional: true });
  assert.strictEqual(styleOf(p.vector).bidirectional, true);
});

test("styleOf on an unstroked vector is null", () => {
  assert.strictEqual(build().styleOf({ strokes: [] }), null);
});

// ── [state] links and opacity ──
const buildState = () => {
  const frames = [
    { type: "FRAME", name: "a", x: 0, y: 0, width: 100, height: 100 },
    { type: "FRAME", name: "b", x: 0, y: 200, width: 100, height: 100 },
  ];
  const figma = {
    createVector: () => ({ id: "v1", async setVectorNetworkAsync(net) { this.vectorNetwork = net; } }),
  };
  const section = { children: frames, appendChild(v) { this.vector = v; } };
  return { section, ...new Function("CFG", "figma", SRC + "\nreturn { stateLink, arrow, styleOf };")(STYLED, figma) };
};

test("a state link created with opts.stroke carries it", async () => {
  const { section, stateLink } = buildState();
  await stateLink(section, "a", "b", { stroke: STROKE });
  assert.deepStrictEqual(section.vector.strokes[0].color, { r: 1, g: 0, b: 0 });
  assert.strictEqual(section.vector.strokeWeight, 2);
  assert.deepStrictEqual(section.vector.dashPattern, [4, 4]);
});

test("a state link with dash null is solid, and without opts stays dashed", async () => {
  const s1 = buildState();
  await s1.stateLink(s1.section, "a", "b", { stroke: { dash: null } });
  assert.ok(!s1.section.vector.dashPattern || s1.section.vector.dashPattern.length === 0);
  const s2 = buildState();
  await s2.stateLink(s2.section, "a", "b");
  assert.ok(s2.section.vector.dashPattern && s2.section.vector.dashPattern.length > 0);
});

test("stroke opacity survives styleOf -> arrow", async () => {
  const { arrow, styleOf } = build(), p = parent();
  await arrow(p, "a --> b", [[0, 0], [10, 0]], { stroke: { ...STROKE, opacity: 0.5 } });
  assert.strictEqual(p.vector.strokes[0].opacity, 0.5);
  const st = styleOf(p.vector);
  assert.strictEqual(st.stroke.opacity, 0.5);
  const p2 = parent();
  await build().arrow(p2, "a --> b", [[0, 0], [10, 0]], st);
  assert.strictEqual(p2.vector.strokes[0].opacity, 0.5);
});

test("an opaque arrow carries no opacity in its style", async () => {
  const { arrow, styleOf } = build(), p = parent();
  await arrow(p, "a --> b", [[0, 0], [10, 0]], { stroke: STROKE });
  p.vector.strokes[0].opacity = 1;
  assert.ok(!("opacity" in styleOf(p.vector).stroke));
});

// ── What `product` does differently from the script it came from ──
const PATHS = (cfg, sections) => {
  const page = { children: sections };
  const figma = { currentPage: page, createVector: () => ({ id: "v1", async setVectorNetworkAsync(net) { this.vectorNetwork = net; } }) };
  return new Function("CFG", "figma", SRC + "\nreturn { straight, trunkElbow, detour, stateLink, arrow };")(cfg, figma);
};
const fr = (name, x, y) => ({ type: "FRAME", name, x, y, width: 100, height: 100 });
const secAt = (name, x, y, ...children) => {
  const s = { id: name, type: "SECTION", name, x, y, children, absoluteTransform: [[1, 0, x], [0, 1, y]], appendChild(v) { this.vector = v; } };
  for (const c of children) c.absoluteTransform = [[1, 0, x + c.x], [0, 1, y + c.y]];
  return s;
};
const ends = (s) => { const v = s.vector, p = v.vectorNetwork.vertices.map((q) => [s.x + v.x + q.x, s.y + v.y + q.y]); return [p[0], p[p.length - 1]]; };

test("an arrow can start in one section and end in another", onlyProduct, async () => {
  const s1 = secAt("S1", 1000, 0, fr("a", 0, 0)), s2 = secAt("S2", 2000, 0, fr("b", 50, 0));
  await PATHS(STYLED, [s1, s2]).straight(s1, "a", "b");
  assert.deepStrictEqual(ends(s1), [[1100, 50], [2038, 50]]);
});

test("a name found in two other sections is refused, naming them", onlyProduct, async () => {
  const s1 = secAt("S1", 0, 0, fr("a", 0, 0)), s2 = secAt("S2", 1000, 0, fr("b", 0, 0)), s3 = secAt("S3", 2000, 0, fr("b", 0, 0));
  await assert.rejects(PATHS(STYLED, [s1, s2, s3]).straight(s1, "a", "b"), /S2.*S3/);
});

test("straight goes left, up and down as well as right", onlyProduct, async () => {
  for (const [b, from, to] of [[fr("b", -300, 0), [0, 50], [-188, 50]], [fr("b", 0, 300), [50, 100], [50, 288]], [fr("b", 0, -300), [50, 0], [50, -188]]]) {
    const s = secAt("S", 0, 0, fr("a", 0, 0), b);
    await PATHS(STYLED, [s]).straight(s, "a", "b");
    assert.deepStrictEqual(ends(s), [from, to]);
  }
});

test("trunkElbow goes left, and with no trunk set turns halfway", onlyProduct, async () => {
  const s = secAt("S", 0, 0, fr("a", 0, 0), fr("b", -500, 300));
  await PATHS(STYLED, [s]).trunkElbow(s, "a", "b");
  assert.deepStrictEqual(ends(s), [[0, 50], [-388, 350]]);
  const t = secAt("T", 0, 0, fr("a", 0, 0), fr("b", 500, 300));
  await PATHS({ arrows: { ...STYLED.arrows, trunk: null } }, [t]).trunkElbow(t, "a", "b");
  assert.strictEqual(t.vector.x + t.vector.vectorNetwork.vertices[1].x, 300);
});

test("trunkElbow refuses a target that is not beside the source", onlyProduct, async () => {
  const s = secAt("S", 0, 0, fr("a", 0, 0), fr("b", 50, 300));
  await assert.rejects(PATHS(STYLED, [s]).trunkElbow(s, "a", "b"), /beside/);
});

test("lookOf follows a line's look and leaves dashes to what the new line means", onlyProduct, async () => {
  const s = secAt("S", 0, 0, fr("a", 0, 0), fr("b", 500, 0));
  const figma = { currentPage: { children: [s] }, createVector: () => ({ async setVectorNetworkAsync(n) { this.vectorNetwork = n; } }) };
  const { arrow, stateLink, lookOf } = new Function("CFG", "figma", SRC + "\nreturn { arrow, stateLink, lookOf };")(STYLED, figma);
  await arrow(s, "a --> b", [[0, 0], [9, 0]], { stroke: { color: { r: 1, g: 0, b: 0 }, weight: 5 } });
  const look = lookOf(s.vector);
  await arrow(s, "a --> c", [[0, 0], [9, 0]], { dashed: true, stroke: look });
  assert.deepStrictEqual([s.vector.strokeWeight, s.vector.dashPattern], [5, [12, 8]]);
  s.children.push({ ...fr("d", 0, 300), absoluteTransform: [[1, 0, 0], [0, 1, 300]] });
  await stateLink(s, "a", "d", { stroke: look });
  assert.deepStrictEqual(s.vector.dashPattern, [12, 8]);
});

test("hits sees frames in the sections an arrow crosses", onlyProduct, () => {
  const s1 = secAt("S1", 0, 0, fr("a", 0, 0)), s2 = secAt("S2", 1000, 0, fr("mid", 0, 0)), s3 = secAt("S3", 2000, 0, fr("b", 0, 0));
  const hits = new Function("CFG", "figma", SRC + "\nreturn hits;")(STYLED, { currentPage: { children: [s1, s2, s3] } });
  assert.deepStrictEqual(hits(s1, [[100, 50], [1988, 50]], ["a", "b"]), ["mid"]);
});

test("detour with neither a corridor nor a trunk says what it needs", onlyProduct, async () => {
  const s = secAt("S", 0, 0, fr("a", 0, 0), fr("b", 500, 0));
  await assert.rejects(PATHS({ arrows: {} }, [s]).detour(s, "a", "b"), /corridorY/);
});

test("stateLink refuses frames that touch", onlyProduct, async () => {
  const s = secAt("S", 0, 0, fr("a", 0, 0), fr("b", 0, 100));
  await assert.rejects(PATHS(STYLED, [s]).stateLink(s, "a", "b"), /a.*b/);
});

test("a null arrow style leaves the property alone", onlyProduct, async () => {
  const s = secAt("S", 0, 0, fr("a", 0, 0), fr("b", 0, 200));
  await PATHS({ arrows: {} }, [s]).stateLink(s, "a", "b");
  for (const k of ["strokes", "strokeWeight", "dashPattern"]) assert.ok(!(k in s.vector), k);
  await PATHS({ arrows: {} }, [s]).arrow(s, "a --> b", [[0, 0], [1, 0]]);
  assert.ok(!JSON.stringify(s.vector.vectorNetwork).includes("strokeCap"));
});
