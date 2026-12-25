# Writing it

Read once the preview is ready. Nothing here happens before the go to it.

## markdown

Files go to `prd.markdown.dir` (null: ask). File names come from the script, so every skill arrives at the same one:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/_common/scripts/lib/markdown-tracker.py slug "{product}"
```

`prd.markdown.split` says how it is divided:

```
product (or null)   {dir}/{product}.md
domain              {dir}/{product}/index.md      every section but the entries, with a link to each domain
                    {dir}/{product}/{domain}.md   that domain's entries
```

With `prd.markdown.front_matter` on, a file starts with `title`, `product`, `domain` (domain files only) and `updated`. There is no `status`: a file holds many entries, each with its own. **`product` is how the other skills tell two specs apart**, so write it even where only one exists.

A file that is there already is edited, not written over: only the parts in the preview change.

**Linked tasks**, where `task.record.type` is `markdown`: list the records with `markdown-tracker.py list --dir {task.record.ref}`, keep those whose `project` is this product, and write `- [{title}]({path from this file}) — {status}`, under the line `<!-- made from {task.record.ref}; edits below are replaced -->`. It is part of the preview, since it replaces what stands there. With any other record, leave the section as it is.

## git

The same files, then a branch and, with `prd.git.open_pr` on, a pull request.

- The branch is `prd.git.branch_prefix` and the product's file name, from the up-to-date default branch. **If it exists, go on with it** rather than making a second one
- Commit the spec's files and nothing else. What else has changed in the folder is not yours: leave it and say so
- The commit, the push and the pull request are in the preview, with the request's title and text. Never push to the default branch
- Until it is merged, other people's sessions do not have it. Say that in the report

## notion

Read `${CLAUDE_PLUGIN_ROOT}/_common/trackers/notion.md` first, *Things that bite* above all.

- **A new document** is a copy of `prd.notion.template`, with the template's own instructions, example rows and empty embeds taken out in the same write and named in the preview. No template: a page under `prd.notion.parent`. Neither: ask for a page, and offer to keep its id in the settings. Never at the top level of the workspace
- User groups are rows of `prd.notion.inline_db.users`, entries rows of `prd.notion.inline_db.features`, tasks linked from `prd.notion.task_db`. Null: write that part as headings and tables in the page
- `prd.notion.heading_style` is the attribute put on each heading
- **Read the template and the databases right before writing**, and use the properties and options they have now
- Column widths to start from: a user group's table 180 / 540; the behaviour table 200 / 180 / 140 / 200
- **Read it back**, since a success is reported even where nothing changed

**Then make it findable.** No other skill can guess which page a spec is on. Its place is `qa.baseline.prd`: show the lines and offer to add them to `./product.yaml`:

```yaml
qa:
  baseline:
    prd: { type: notion, ref: "<the page's address>" }
```

Where one design file belongs to one spec and there are several, the same lines go under that file's key in `files`.
