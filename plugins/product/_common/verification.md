# Verifying a build in the browser

How a check on a running build is run, judged and evidenced. `/product:qa` follows all of it, in both its passes; `/product:prototype` and `/product:code` follow the window, the logins, the browser and the captures when it tries out what it made, and *Data handling* wherever the page talks to a server that is not on this computer. **What** is checked is theirs to say.

## Access

- Confirm the address and the data scope. Do not touch scope the request said to leave alone.
- **Never enter login or authentication details on the user's behalf** — not a test password, not a temporary one. Ask for the screen to be brought up, then take over.
- Before verification starts, record the current state — total counts, the values of the items about to be touched. It is the reference for before-and-after comparison and for restoring.

## The window

- The browser window the checks run in is the one the user can see: bring it to the front and name its tab after what is being verified, so whoever is watching knows which window to look at. A browser without a window has nobody watching: say so in the report.
- Recordings are 16:9 — the window's inner size measured before recording starts (1440×810 is a sensible default), not assumed from the outer size.
- A width the window cannot reach (wider than the screen, or narrower than the browser allows) is checked in a same-origin frame of that exact size inside the page, scaled down to fit when wider. Say in the report which widths were checked that way.

## No browser connected

`connections.md`, beside this file, has the order: a browser installed here, then the person step by step, then *not verified*. A line the person looked at is evidence as well: their words, or the picture they pasted, stand on its evidence line, marked *seen by the person*.

## A browser on another computer

A page served on this computer opens only in a browser on this computer. The connected one may be on another: `curl` here answers and the page there says the connection is refused. Then never open the server to the network for it. In order: ask the person to connect the browser that is on this computer; or drive a browser that is installed here, with an empty profile of its own, and say in the report that nobody could watch; or say that it was not verified.

## Data handling

- **Do not create or delete.** Go as far as the modal appearing, the required-field guard, and cancel.
- A check that has to press save runs with writes refused in the page. Run this first, press save, and read the result on screen:

```js
// block-writes: refuses whatever would change something on the server, and counts it
((w) => {
  if (w.__refusedWrites) return;
  const refused = w.__refusedWrites = [], reads = ['GET', 'HEAD', 'OPTIONS'];
  const read = (m) => reads.includes(String(m || 'GET').toUpperCase());
  const note = (how, m, u, body) => { refused.push(`${how} ${m} ${u}${typeof body === 'string' ? ' ' + body.slice(0, 500) : ''}`); };
  const fetch0 = w.fetch;
  w.fetch = function (u, o) {
    const m = (o && o.method) || (u && u.method);
    if (read(m)) return fetch0.apply(this, arguments);
    note('fetch', m, (u && u.url) || u, o && o.body); return Promise.reject(new TypeError('refused for a check'));
  };
  const X = w.XMLHttpRequest.prototype, open0 = X.open, send0 = X.send;
  X.open = function (m, u) { this.__m = m; this.__u = u; return open0.apply(this, arguments); };
  X.send = function (body) {
    if (read(this.__m)) return send0.apply(this, arguments);
    note('xhr', this.__m, this.__u, body); throw new Error('refused for a check');
  };
  w.navigator.sendBeacon = (u) => { note('beacon', 'POST', u); return true; };
  const F = w.HTMLFormElement.prototype, submit0 = F.submit;
  const posts = (f, b) => String((b && b.getAttribute('formmethod')) || f.getAttribute('method') || 'get').toLowerCase() === 'post';
  F.submit = function () { if (!posts(this)) return submit0.call(this); note('form', 'POST', this.action); };
  // the page's own handler goes first; the browser's own sending is stopped after it
  const stop = (e) => { if (!e.defaultPrevented && posts(e.target, e.submitter)) { note('form', 'POST', e.target.action); e.preventDefault(); } };
  w.addEventListener('submit', (e) => {
    for (const k of ['stopPropagation', 'stopImmediatePropagation']) { const own = e[k]; e[k] = function () { stop(e); return own.call(e); }; }
  }, true);
  w.addEventListener('submit', stop);
})(window);
```

  **It holds for one window, and until the next page load.** Run it again after every load, and check `window.__refusedWrites` is there before pressing. A page inside a frame, one made to test a width included, is a window of its own: run it there as well, with `frame.contentWindow` in place of `window`, after each load of the frame, and check and count there.

  **What it cannot stop**: a web socket, a frame of another address, the page's own worker, a form inside a shadow root (a web component), a link with `ping`, and a page that kept its own copy of `fetch` from before. So **after every press of save, look at the network list**, and count a line as checked only when no write is in it. A write that is there is reported at once, and pressing stops.

  **A message caused by the refusal is no evidence.** "Could not save" after a refused write is the page meeting the block, not the product giving its reason. For a line that says something must not be saved: there are two questions. *Did the page stop it, with its reason?* It sent it, so no, and where the baseline wants the reason on the screen that is a defect of the page. *Would the server refuse it?* That is *not verified*, and the line says both. What the page would show for a refusal can be seen with a stand-in answer: a `fetch` in the page, for that one press, that returns the refusal instead of sending. Say that it was one; it goes into the count of refused writes, and is no evidence of what the server does.

  A service that also *reads* by POST shows errors under it: such a line needs a go of its own, or is *not verified*. Put the count of refused writes in the report: zero sent is a claim, so it is counted.
- If a value was changed, **restore it before saving**, or leave without saving. Any change that could not be restored is recorded on the spot and carried into the report.
- Content changed only on screen to produce a state (a long name injected to see it wrap) is said to be screen-only in the report; the server value is untouched.

## Ways of catching what gets missed

Run these whether or not the checklist names them.

| Check | How | What it catches |
|---|---|---|
| **First action after entry** | Refresh, then switch tab, filter or search immediately | The first click swallowed whole — manual QA keeps missing it because the second works |
| **Cross-path comparison** | The same data through another route (filter vs search vs detail) | A value or image blank on one retrieval path only |
| **Count comparison** | Totals before and after a save or a toggle | Items lost or duplicated |
| **Round-trip reflection** | Change it in the detail, come back to the list | The save works but the list never picks it up |
| **Failure evidence** | When an error appears, capture the request and the console with it | Which request failed with which code |
| **Cross-list consistency** | Two screens that handle the same items | Items present on one side only |
| **Input guards** | Type into a value that is supposed to be fixed | A no-edit rule the screen does not enforce |

## Verdicts

Each line ends in exactly one of these:

| Verdict | Means |
|---|---|
| **pass** | The sentence is true on screen, in the state it describes |
| **defect** | It is false, reproduced at least twice with the conditions varied |
| **intermittent** | False once, not reproduced — kept, with the conditions it was seen under |
| **needs confirmation** | The screen and the baseline disagree, and no baseline says which is right — or a decision may have overtaken the line |
| **not verified** | Could not be reached — no account, no data, out of scope — with the reason |
| **conditional** | Passes only in part because a state could not be produced yet; becomes pass or defect once it is |

- **One failure is not a defect.** Reproduce twice, varying the conditions; separate an implementation problem from a data problem by checking the same item through another path.
- **Before calling a defect, check that no later decision removed or changed what the line asks for** — the parent's notes, the change log of the spec entry, the tracker's recent comments. A line the team has since decided against is *needs confirmation*, not a defect, and the report says which decision overtook it.
- State-dependent checks are confirmed **only after producing that state** (an unsaved-changes warning is verified by leaving with a value changed). A state that cannot be produced yet makes the line *conditional*, never *pass*.
- **A state only someone else can produce is asked for before it is written off.** Where a check needs something the screen cannot produce — a record made on the server, a value changed there, a setting switched on — whoever can produce it is asked during the round, with the request shown to the user before it goes to anyone. *not verified* and *conditional* are what the line ends in when that request went unanswered, with the request as the reason; neither stands in for making it.

## Evidence — every line, whatever the verdict

Every line gets evidence **taken at the moment it is observed**, saved to disk. A pass needs it as much as a defect: a report whose passes carry no picture reads as "I looked at everything", and going back later means touching the data a second time.

| The line | Evidence |
|---|---|
| Something is done and the screen responds (a click, a save, a modal, a search) | A recording of the whole step, from the state before to the result, or one capture per step that shows something |
| Something is only looked at | One capture, cropped to the part that matters, plus one wider shot so the reader can tell where on the page it is |
| Something is measured (a width, a height, a gap) | The measured value drawn onto the screen next to the element — outlined, labelled — and captured; the number in the report is the one on the picture |
| A defect | Every reproduction step that shows something, and the request result or console line where there is one |

- Name the files `{line}-{step}-{what it shows}` so the report can point at them and they sort in reading order.
- Where the evidence is a request result rather than something visible, capture the screen it came from anyway and put the request on the evidence line.

### Taking a capture

With whatever drives the browser, saved as a PNG in the evidence folder at the moment of the observation. A tool that shows a capture and gives no file has not made evidence. Then take it again in a way that does: a browser installed here, with an empty profile of its own, brought to the same state.

```bash
'{browser}' --headless --user-data-dir='{empty folder}' --window-size=1440,810 --screenshot='{evidence}/{file}.png' '{address}'
```

That one command only loads a page. A state that has to be pressed for needs a browser that is driven, through its debugging port for instance. Look at every picture once it is saved: a blank one, or one of the state before, is no evidence.

## A defect, written down

Defects end up filed as issues, so they are written into the issue template's fields one-to-one from the start. What is common to the whole round — project and version, build, environment (server, account permissions, data scope), the baseline documents — goes at the head of the report once, not per defect.

    {number} · {summary — one line, a noun phrase}
    · Severity: one of the configured severity labels
    · Frequency: one of the configured frequency labels
    · Reproduce: 1) … 2) … 3) …
    · Expected: … (baseline: which document, which part)
    · Actual: …
    · Evidence: files in step order · request results · count changes

Severity is cut by the size of the consequence — data loss or work stopped; core behaviour impossible or a done condition false; information missing or lists disagreeing; copy, icons, legibility, a distance or a colour that is off. Do not drop frequency: an intermittent defect that reads as "always" burns engineering time on reproduction. Write the verdict in plan language, and keep engineering detail on the evidence line.

A defect raised and later withdrawn stays in the report as withdrawn, with what overtook it — the reader who saw it raised needs to see it go.
