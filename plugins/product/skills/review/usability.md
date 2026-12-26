# The usability track — what is judged against the criteria

Read by `SKILL.md`, step 2. The rules track measures; this one judges, and only against a written criterion. Something that looks wrong and matches none is an observation (section 6), never a finding.

## 1. Load the criteria

```
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/criteria.py --locale <tag> <fileKey>
```

- `<fileKey>` is the Figma file's key, or the path of an HTML design. With it, the file's own block applies: a rule it switched off, a grade it changed, and its accepted places.
- `<tag>` is the language the screens' own text is written in (`ko` for Korean copy), read from the page first. It is not `meta.language`, which is the language of the report. A page whose copy is in two languages is run once per language, and a language rule is asked only of the screens written in it.
- The result is `{ "criteria": [...], "exceptions": [...] }`. Each criterion carries `id`, `tier`, `rule`, `applies`, `look_at`, `why`, `source` and `severity`. Each exception is `{ id, node, reason, date }`.
- A non-zero exit prints one line saying what is wrong in the settings or in a criteria file. Show that line and stop this track; the rules track's result still stands.

## 2. Read the screens

First find the spec (the document that says what to build), once. **This is the one way every skill finds it:**

1. `qa.baseline.prd` names it for this file as `{ type, ref }`. A `type` of `none` or `null` means there is none: stop here. A `ref` is the spec: a file, a folder or a page's address
2. With `ref` at `null`, it is the spec `/product:prd` writes. Where `prd.target` is `markdown` or `git`, look in `prd.markdown.dir`, relative to the folder this runs in. Where it is `notion`, nothing says which page it is: ask for the address once, or go on without
3. **In a folder**, one spec is one `.md` file, or one folder with an `index.md`. With one, use it, unless its front matter `product` is another product than the one the person named or this file's label speaks of: then ask. A label may say more than the name, as *Store App design file* does for *Store App*. With several, use the one whose front matter `product` is the one this file's label speaks of or the person named; if that does not single one out, **ask which**. Never pick the nearest name
4. **A spec that is a folder** is `index.md` for the user groups and the domains, then the file of each domain in scope. Policy entries may be in another domain's file; follow the links

Read the entries for the screens in scope, and the policy entries they name. Where there is no spec, or it cannot be opened, the track still runs: every finding's spec entry reads `no spec read`, and the report says so under *not looked at*, **with where it was looked for**.

The steps below are for a Figma page. For an HTML design, the text, the names and the links come from `html-design.py list`, and the picture and every number from the page in a browser; for pictures there is only the picture. `html.md` says what then cannot be judged.

Then, for each section in scope:

1. Take **one screenshot of the whole section**, and look at its screens together.
2. Read the section's frame tree. `get_metadata` gives names, sizes and positions, and no text: a text layer's name is often not what the layer says. Read the text itself (`characters`), with its colour, size and weight, with one read-only `use_figma` script. A number comes from the tree, not from the picture.
3. Take a second, closer screenshot of one screen only where its text is too small to read in the first.

Screens in a section that `pages.exclude_sections` matches are not read, as in the rules track.

**Frames in no section are still read**, though the rules track reports them as `[membership]`: take a screenshot of each loose frame, or of the page where they are few, and read its tree the same way.

## 3. Judge each criterion where it applies

Go through the criteria in the order given (tier 1 first). For each:

- **Does `applies` hold for this screen?** Where it does not, nothing is written.
- **Can it be judged from what was read?** A criterion about what happens after a tap, a state nobody drew, a transition, or content that only exists at run time cannot be judged from a still frame. It goes to *not looked at*, with the reason. The same holds for a criterion whose answer is in the spec when no spec was read, even where its rule treats an unconfirmed answer as a no, and for a criterion about a change (something added, moved or removed) when nothing shows what the page was before.
- **Is `rule` true of the screen?** Read where `look_at` says. Where it is true, write nothing. Where it is false, write a finding.

One criterion broken in the same way on several screens is one finding that lists the screens, not one per screen.

## 4. What a finding carries

Seven parts, all of them, in this order:

| Part | What goes there |
|---|---|
| criterion id | The `id` as loaded |
| frame and node id | The frame's name and its node id |
| evidence | What is in the capture, in words a person can check against it ("the Delete button is the filled one, on the right"), or the measured value with its unit |
| spec entry | The entry of the spec this touches, by its number or heading. `no spec read` where there was none |
| grade | `warning`, or `blocking` where the team raised that criterion. Read it from `severity`; do not decide it |
| recommended change | The fix as a decision: the change recommended, and the other option where there is a real one |
| if left | What happens when nothing is changed — the consequence from the criterion's `why`, said about this screen |

A finding with a part missing is not reported.

## 5. Before recommending that something be removed or hidden

Before a finding recommends removing, hiding or merging anything:

1. In the spec found in section 2, read the **background** of the entry the element belongs to: why it is there, and for whom.
2. Say in the finding **where that job is done instead** once the element is gone. If nowhere, the recommendation is not to remove it.

With no spec to read, keep the finding and say in it: `background not checked — no spec`.

## 6. Observations

Something that looks wrong and fits no criterion is an **observation**: one line saying what was seen and on which frame, with **no grade**, no recommended change, and no effect on the verdict. `report.md` says what happens when the same one keeps coming back. Do not stretch a criterion to cover an observation.

## 7. Exceptions

An exception drops a finding only where **both** match: the criterion's id and the node id. The finding then moves to *Excepted*, carrying the recorded reason, and counts towards neither grade.

Where a finding lists several screens, give each screen its own node id, since an exception names one node. An exception that matches one of them takes that screen out of the finding, and lists it under *Excepted*; the finding itself goes only when no screen is left in it.

An exception that can no longer do anything is **stale**, and is listed under *Stale exceptions* instead of being counted. This holds for both tracks, for the entries under `files.<fileKey>.criteria.exceptions` and under `files.<fileKey>.lint.exceptions`. One is stale when:

- its node id is not in the file any more (the layer was deleted, or redrawn and so has a new id);
- for a usability exception, its criterion is switched off.

An exception that matched no finding in this run is **not** stale for that reason: it may belong to another page of the file. Ask the file once per review, for both tracks together: one read-only `use_figma` call that runs `figma.getNodeByIdAsync(id)` for each exception's node id. Those that come back `null` are stale.

Recording one works as in the rules track (`rules.md`, *Exceptions*), with the entry under `files.<fileKey>.criteria.exceptions` as `{ id, node, reason, date }`.

## 8. What this track does not measure

Contrast ratios and touch-target sizes are not measured in this track. Say so under *not looked at* in every report.
