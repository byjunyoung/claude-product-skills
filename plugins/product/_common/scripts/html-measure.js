// html-measure.js — what is cut off or hangs over an edge, on a page of screens or slides.
// Run in the browser, whole, through javascript_tool. It reads and changes nothing.
// Returns { screens, findings: [{ tag, grade, node, msg }] }, node being the screen's or the slide's name.
(() => {
  const out = [], say = (el) => (el.textContent || el.getAttribute('aria-label') || el.tagName).trim().replace(/\s+/g, ' ').slice(0, 40);
  const seen = (el) => { const r = el.getBoundingClientRect(), s = getComputedStyle(el); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.opacity !== '0'; };
  const words = (el) => [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim());
  const screens = [...document.querySelectorAll('[data-screen], [data-slide]')];
  for (const screen of screens) {
    const name = screen.dataset.screen || screen.dataset.slide, box = screen.getBoundingClientRect(), told = [];
    const add = (el, msg) => { if (!told.some((t) => t.contains(el))) { told.push(el); out.push({ tag: '[clip]', grade: 'blocking', node: name, msg: `"${say(el)}" ${msg}` }); } };
    if (screen.scrollHeight > screen.clientHeight + 1 && getComputedStyle(screen).overflowY === 'hidden') add(screen, 'is taller than its frame, and the rest is cut off');
    for (const el of screen.querySelectorAll('*')) {
      if (!seen(el) || el.closest('[data-scroll]')) continue;
      const r = el.getBoundingClientRect(), s = getComputedStyle(el);
      if (r.right > box.right + 1 || r.left < box.left - 1 || r.bottom > box.bottom + 1 || r.top < box.top - 1) add(el, 'hangs over the edge');
      else if (words(el) && s.overflowX !== 'visible' && s.textOverflow !== 'ellipsis' && el.scrollWidth > el.clientWidth + 1) add(el, 'is wider than its box, and the rest is cut off');
      else if (words(el) && s.overflowY === 'hidden' && el.scrollHeight > el.clientHeight + 1) add(el, 'is taller than its box, and the rest is cut off');
    }
    const texts = [...screen.querySelectorAll('*')].filter((el) => words(el) && seen(el)), rect = (el) => { const g = document.createRange(); g.selectNodeContents(el); return g.getBoundingClientRect(); };
    for (let i = 0; i < texts.length; i++) for (let j = i + 1; j < texts.length; j++) {
      const [a, b] = [texts[i], texts[j]];
      if (a.contains(b) || b.contains(a) || a.closest('[data-over]') || b.closest('[data-over]')) continue;
      const p = rect(a), q = rect(b), w = Math.min(p.right, q.right) - Math.max(p.left, q.left), h = Math.min(p.bottom, q.bottom) - Math.max(p.top, q.top);
      if (w > 2 && h > 4) out.push({ tag: '[overlay]', grade: 'warning', node: name, msg: `"${say(a)}" and "${say(b)}" share a place` });
    }
  }
  return { screens: screens.length, findings: out };
})()
