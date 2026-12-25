// Turns the pictures browser.py took into one GIF, inside the browser, so nothing has to be installed.
//   gif.add(<base64 png>, <milliseconds on screen>, [{x, y}] of presses in parts of the width and height)
//   gif.done(<width>) -> base64 of the file
// One table of 255 colours for the whole recording, the commonest ones; what did not change since the
// picture before is left transparent, which is most of a screen and keeps the file small.
globalThis.gif = (() => {
  const shots = [];
  const add = async (png, ms, presses) => {
    const bytes = Uint8Array.from(atob(png), (c) => c.charCodeAt(0));
    shots.push({ image: await createImageBitmap(new Blob([bytes], { type: 'image/png' })), ms, presses });
    return shots.length;
  };

  const lzw = (px, out) => {                       // GIF's own packing, 8 bits a pixel
    const CLEAR = 256, END = 257;
    let size = 9, next = 258, table = new Map(), acc = 0, bits = 0, block = [];
    const flush = () => { if (block.length) { out.push(block.length, ...block); block = []; } };
    const put = (code) => {
      acc |= code << bits; bits += size;
      while (bits >= 8) { block.push(acc & 255); acc >>>= 8; bits -= 8; if (block.length === 255) flush(); }
    };
    out.push(8); put(CLEAR);
    let cur = px[0];
    for (let i = 1; i < px.length; i++) {
      const key = cur * 256 + px[i], hit = table.get(key);
      if (hit !== undefined) { cur = hit; continue; }
      put(cur);
      if (next < 4096) { if (next === 1 << size) size++; table.set(key, next++); }
      else { put(CLEAR); table = new Map(); size = 9; next = 258; }
      cur = px[i];
    }
    put(cur);
    if (next === 1 << size && size < 12) size++;
    put(END);
    if (bits) block.push(acc & 255);
    flush(); out.push(0);
  };

  const done = (width) => {
    const w = Math.min(width, shots[0].image.width), h = Math.round(shots[0].image.height * w / shots[0].image.width);
    const ctx = new OffscreenCanvas(w, h).getContext('2d', { willReadFrequently: true });
    ctx.imageSmoothingQuality = 'high';
    const frames = shots.map((s) => {
      ctx.drawImage(s.image, 0, 0, w, h);
      for (const p of s.presses) {                 // where it was pressed, since a recording has no pointer
        ctx.beginPath(); ctx.arc(p.x * w, p.y * h, 14, 0, 7);
        ctx.fillStyle = 'rgba(255, 140, 0, .35)'; ctx.fill(); ctx.lineWidth = 2; ctx.strokeStyle = 'rgb(255, 140, 0)'; ctx.stroke();
      }
      return { ms: s.ms, px: new Uint32Array(ctx.getImageData(0, 0, w, h).data.buffer) };
    });
    const seen = new Map();                        // 5 bits a colour: count, and the commonest exact value in it
    const slot = (c) => ((c & 0xf8) << 7) | ((c >> 6) & 0x3e0) | ((c >> 19) & 0x1f);
    for (const f of frames) for (const c of f.px) {
      const k = slot(c); let e = seen.get(k);
      if (!e) seen.set(k, e = { n: 0, c, run: 0 });
      e.n++; if (e.c === c) e.run++; else if (--e.run < 0) { e.c = c; e.run = 1; }
    }
    const colours = [...seen.values()].sort((a, b) => b.n - a.n).slice(0, 255).map((e) => [e.c & 255, (e.c >> 8) & 255, (e.c >> 16) & 255]);
    const near = new Map();
    const index = (c) => {
      const k = slot(c); let i = near.get(k);
      if (i === undefined) {
        const r = c & 255, g = (c >> 8) & 255, b = (c >> 16) & 255; let best = Infinity;
        colours.forEach((q, j) => { const d = 2 * (q[0] - r) ** 2 + 4 * (q[1] - g) ** 2 + 3 * (q[2] - b) ** 2; if (d < best) { best = d; i = j; } });
        near.set(k, i);
      }
      return i;
    };
    const two = (n) => [n & 255, n >> 8], out = [...'GIF89a'].map((c) => c.charCodeAt(0));
    out.push(...two(w), ...two(h), 0xf7, 0, 0);
    for (let i = 0; i < 256; i++) out.push(...(colours[i] || [0, 0, 0]));
    out.push(0x21, 0xff, 11, ...[...'NETSCAPE2.0'].map((c) => c.charCodeAt(0)), 3, 1, 0, 0, 0);     // again and again
    let before = null;
    for (const f of frames) {
      const now = new Uint8Array(w * h), px = new Uint8Array(w * h);
      for (let i = 0; i < px.length; i++) { now[i] = index(f.px[i]); px[i] = before && before[i] === now[i] ? 255 : now[i]; }
      out.push(0x21, 0xf9, 4, 0x05, ...two(Math.max(2, Math.round(f.ms / 10))), 255, 0, 0x2c, 0, 0, 0, 0, ...two(w), ...two(h), 0);
      lzw(px, out); before = now;
    }
    out.push(0x3b);
    let s = ''; const all = Uint8Array.from(out);
    for (let i = 0; i < all.length; i += 0x8000) s += String.fromCharCode(...all.subarray(i, i + 0x8000));
    return btoa(s);
  };
  return { add, done };
})();
true;
