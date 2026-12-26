# GitHub as the mirror

connector: GitHub
roles: mirror

The calls for filing, updating and reconciling tasks, for a mirror
whose `task.mirror.type` is `github`. Every placeholder in braces comes from the config —
`{repo}` is `task.mirror.ref`, and everything under `{extras.*}` is `task.mirror_extras`.

**These are recovered from a working setup, gotchas included.** Where a line carries a warning,
the warning is there because it was hit.

## The rule document

Where `task.policy.doc` is set, read it before the first write of the session. A private repo
serves nothing over the plain URL, so go through the API — the same credentials the writes use:

```bash
# from a github.com/{owner}/{repo}/blob/{ref}/{path} url
gh api "repos/{owner}/{repo}/contents/{path}?ref={ref}" --jq '.content' | base64 -d
```

**A 404 here is usually the token, not the path** — a doc in another repo needs a token scoped
to that repo. Say which document could not be read rather than proceeding as if none was named.

## Board ids

The writes below address the board by id. **An id the config carries is used as it is; one it leaves
out is read from the board by name**, once per session, before the first write that needs it — so a
column or a project added to the board needs no config change. The names live in
`task.mirror_extras` beside `project_number` and `project_owner`:

| Name key | Stands in for | Left out |
|---|---|---|
| `project_field` | `project_field_id`, `project_field_options` | the board's project field is not set |
| `status_field` | `status_field_id`, `status_field_options` | `Status`, the name every GitHub board starts with |
| `start_field`, `end_field` | `start_date_field`, `end_date_field` | that date is not set |
| — | `project_node_id` | read from the number and the owner |
| — | `epic_issue_type` | the issue type named like `task.hierarchy.parent_kind` |

```bash
# the node id, every field with its options, and the org's issue types, in one read
gh api graphql -f query='{ organization(login: "{extras.project_owner}") {
  projectV2(number: {extras.project_number}) { id fields(first: 100) { nodes {
    ... on ProjectV2Field { id name }
    ... on ProjectV2SingleSelectField { id name options { id name } } } } }
  issueTypes(first: 20) { nodes { id name } } } }' --jq '.data.organization
  | {node: .projectV2.id, types: (.issueTypes.nodes | map({(.name): .id}) | add),
     fields: (.projectV2.fields.nodes | map(select(.name)
       | {(.name): {id, options: ((.options // []) | map({(.name): .id}) | add)}}) | add)}'
```

**Match a name exactly, and stop where it is missing.** A field, a column or a label's option that is
not on the board means it was renamed or the config is wrong: say which name, list the ones that are
there, and write nothing. A near match is how a ticket lands in the wrong column. For a personal
account, swap `organization(login:)` for `user(login:)` and drop `issueTypes`.

## Reading

```bash
# every task and parent on the board, with title, status, milestone and url
gh project item-list {extras.project_number} --owner {extras.project_owner} \
  --format json --limit {above the board's item count}

# open / closed is a property of the issue, not the board column — read it separately
gh issue view {n} --repo {repo} --json state,body --jq '{state, body}'

# EVERY issue for a project — this is the exhaustive read, and --paginate is why
gh api -X GET "repos/{repo}/issues" -f labels="{project label}" -f state=all \
  -f per_page=100 --paginate --jq '.[] | select(.pull_request | not) | {number, title, state, url: .html_url}'

# open parents for a project: pick by title, in whatever form task.hierarchy.parent_title gives them,
# or by type. A list filtered on one form misses every parent written in another
# — every page: a parent beyond the first page is a parent that gets created twice
gh api -X GET "repos/{repo}/issues" -f labels="{project label}" -f state=open \
  -f per_page=100 --paginate \
  --jq '.[] | select(.pull_request | not) | {number, title, type: .type.name, url: .html_url}'
```

**`gh issue list --limit N` truncates the same way, and what it drops is the half you
need.** It returns newest-first, so a limit below the real count silently discards the
*oldest* issues — which are the closed ones. Every `resurrected` and `duplicate` verdict rests on closed issues, so a limited
listing does not merely under-report, it under-reports precisely where the diagnosis
lives. Use the `--paginate` call above for any read a verdict depends on, and keep
`gh issue list` for eyeballing.

**`item-list` truncates silently, and a big board cannot be listed at all.** The default
`--limit` is 30. Raising it does not solve the problem, it moves it: a higher limit still cuts a
bigger board, and a very high one may not return. A truncated read is worse than a failed
one, because a sync reads the missing rows as *unfiled* and offers to create
tickets that already exist.

**For a read a verdict depends on, page the board through GraphQL instead.** `--paginate`
follows `pageInfo` itself, so there is no limit to guess at and nothing is cut without
saying so. The same call also carries what `item-list` does not: each task's parent and
that parent's milestone — where a version is read when `milestone_on` is `parent` — so one
request replaces a listing plus a second pass over every issue.

```bash
gh api graphql --paginate --slurp -F query=@board.graphql > board.json
```

```graphql
query ($endCursor: String) {
  organization(login: "{owner}") {            # a personal account: user(login:)
    projectV2(number: {n}) {
      items(first: 100, after: $endCursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          content { ... on Issue {
            number title state stateReason url
            milestone { title }
            issueType { name }
            parent { number title state milestone { title } }
            assignees(first: 5) { nodes { login } }
            labels(first: 20) { nodes { name } }
          } }
          fieldValues(first: 25) { nodes {
            ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } }
            ... on ProjectV2ItemFieldDateValue        { date field { ... on ProjectV2Field { name } } }
          } }
        }
      }
    }
  }
}
```

**Give the query as a file — `-F query=@file`, not an inline `-f query='…'`.** A multi-line
query inline mis-parses on a brace the shell reflowed, and the error names a line and column
in a string nobody can see. `--slurp` returns one array whose elements are pages, so flatten
`nodes` across them, and an item whose `content` is null is a draft rather than an issue.

So: **compare the returned count against the limit you asked for. Equal means truncated —
say so in the coverage line rather than treating the read as exhaustive.** When you only need
to confirm one item you already have the id for, address it directly instead of listing:

```bash
# one board item, by the id `item-add` returned
gh api graphql -f query='{ node(id: "{item id}") { ... on ProjectV2Item {
  content { ... on Issue { number title } }
  fieldValues(first: 25) { nodes {
    ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } }
    ... on ProjectV2ItemFieldDateValue        { date field { ... on ProjectV2Field { name } } }
  } } } } }'
```

## Creating a task

The title and the body are written to files first, in a temporary folder. A text put inside a
command loses its line breaks, and the shell expands `$` in it and runs what stands between backticks.

**Before creating**, look for the title in *EVERY issue for a project*, above. The newest twenty are
not enough: a run that broke off last week left its ticket further down.

```bash
gh issue create --repo {repo} \
  --title "$(cat '{title file}')" \
  --body-file '{body file}' \
  --label "{default_labels},{priority label},{project label}" \
  --assignee "{mapped username}"
```

**A 5xx from `issue create` does not mean the issue was not created.** The error can come after
the write. Retrying on the error would have filed it twice. Before any retry,
list the newest issues and look for the **exact** title you sent:

```bash
gh issue list --repo {repo} --state all --limit 20 \
  --json number,title,createdAt
```

**Do not reach for `--search` here.** It lies in two directions. A partial title matches something else, which then gets
reported as the one just created. And the search index lags: an issue just made can come back as
zero results. **An empty search is not evidence of absence.** The listing above goes at the issues
endpoint directly and has neither problem.

Creating several in one pass, confirm each by number before starting the next, and do not
trust a loop's own bookkeeping about which title went where.

The same caution applies to every write below: on a network-level error, read the current
state before acting on the assumption that nothing happened.

**Never pass `--milestone` on a task** where `task.hierarchy.milestone_on` is `parent`.
The parent owns the milestone; a task carrying one is the policy violation a sync reports as
`Policy`.

## Creating a parent

```bash
gh issue create --repo {repo} \
  --title "$(cat '{title file}')" \
  --body-file '{body file}' \
  --label "{project label}{,labels the rule document requires of a parent}" \
  --assignee "{mapped usernames}"
```

The title is `task.hierarchy.parent_title`, filled in. The body is one line: what this parent covers.
**Seed it with that sentence, never with headings of your own.** The contract arrives later under
the names `contract.sections` gives, and the writer leaves every section it does not own byte
for byte — so a heading invented by this call outlives all of it, sitting beside the real ones.
Where the tracker has an issue template for parents, its headings are the ones to start from.

A repository under a personal account has no issue types: skip this call, and the preview says so.
In an organization the issue **type** is not a CLI flag — it is a GraphQL mutation, and it must be set or the
item shows up untyped on the board:

```bash
gh api graphql -f query='
  mutation { updateIssue(input: {
    id: "{parent node id}", issueTypeId: "{extras.epic_issue_type}"
  }) { issue { id } } }'
```

## Attaching a task to its parent

```bash
gh api graphql -f query='
  mutation { addSubIssue(input: {
    issueId: "{parent node id}", subIssueId: "{task node id}"
  }) { issue { id } } }'
```

## Putting it on the board

```bash
# add — takes the project NUMBER
gh project item-add {extras.project_number} --owner {extras.project_owner} \
  --url {issue url} --format json --jq '.id'
```

**Capture that id.** Every field write below addresses the *item*, not the issue, and there is
no second way to look it up cheaply.

```bash
# the single-select project field
gh api graphql -f query='
  mutation { updateProjectV2ItemFieldValue(input: {
    projectId: "{extras.project_node_id}",
    itemId:    "{item id}",
    fieldId:   "{extras.project_field_id}",
    value: { singleSelectOptionId: "{extras.project_field_options[label]}" }
  }) { projectV2Item { id } } }'

# the status column — only where task.status_map has an entry for the record's status
gh api graphql -f query='
  mutation { updateProjectV2ItemFieldValue(input: {
    projectId: "{extras.project_node_id}",
    itemId:    "{item id}",
    fieldId:   "{extras.status_field_id}",
    value: { singleSelectOptionId: "{extras.status_field_options[status_map[record status]]}" }
  }) { projectV2Item { id } } }'

# the date fields — task only. A parent's schedule is managed elsewhere
gh project item-edit --project-id {extras.project_node_id} --id {item id} \
  --field-id {extras.start_date_field} --date {YYYY-MM-DD}
gh project item-edit --project-id {extras.project_node_id} --id {item id} \
  --field-id {extras.end_date_field}   --date {YYYY-MM-DD}
```

**`item-add` takes the project number; `item-edit` takes the project node id.** They are not
interchangeable and the error message does not say which one it wanted.

## Milestones

Only where the project appears in `task.hierarchy.milestone_projects`.

```bash
# what already exists, open only, so the interview offers real options
gh api repos/{repo}/milestones --paginate \
  -q '.[] | select(.title | startswith("{prefix}")) | select(.state=="open") | .title'

# create one, after a preview — ONLY where milestone_format has an entry for this project
# a map keyed by project name takes this project's entry; one string serves every project
gh api -X POST repos/{repo}/milestones -f title="{task.hierarchy.milestone_format, filled in}"

# set it on the parent
gh issue edit {parent number} --repo {repo} --milestone "{title}"
```

**A project in `milestone_projects` with no `milestone_format` entry still uses milestones** —
it is another team's naming, not an omission. Offer the open ones the listing returned and
create nothing. A milestone invented in that project's name sits beside theirs looking official,
and label derivation reads the title's prefix, so a wrong one mislabels every issue under it.

**`{prefix}` is the project's own name as the tracker spells it**, which is not always the
project label's — a listing filtered on the wrong spelling comes back empty and reads as "this
project has no milestones", which is how the invented one gets created.

## Updating an existing ticket

```bash
gh issue view {n} --repo {repo} --json body --jq .body     # read before you overwrite
gh issue edit {n} --repo {repo} --body-file '{body file}'
```

Keep the row that links back to the record. It is what a person clicks to find the detail —
it is never what matching reads.

## Leaving a comment or a label

```bash
gh issue comment {n} --repo {repo} --body-file {file}       # the text written to a file first
gh api repos/{repo}/issues/{n}/comments --jq '.[-1] | {url: .html_url, body}'   # read it back

gh issue edit {n} --repo {repo} --add-label "{label}"      # a label on a ticket that exists
gh issue view {n} --repo {repo} --json labels --jq '[.labels[].name]'          # read it back
```

A column is not set here: it is the status-column write under *Putting it on the board*, on the
item id *One ticket in full* returns.

A body passed inline loses its line breaks and anything the shell reads as an expansion, so it
goes through a file. A comment can start the repository's automation — a workflow that closes the
ticket or moves its column on a phrase — so the skill that writes one says in its preview what the
comment sets off, where `task.policy.doc` says.

## Where the tracker is the only place a task lives

For a config with `task.record.type: none` beside this mirror — the ticket is the task, and the
questions a record would have answered are asked here instead.

```bash
# who is running this — the default assignee where none is configured, and what `mine` means
gh api user --jq .login

# a username to a display name
gh api users/{login} --jq '{login, name}'

# one ticket in full: body, labels, assignees, parent, milestone
gh issue view {n} --repo {repo} --json number,title,state,body,labels,assignees,milestone,url
gh api repos/{repo}/issues/{n}/parent --jq '{number, title, milestone: .milestone.title}'
# ↑ a 404 "No parent issue found" is the answer for a ticket with no parent, not a failure

# its board item — the column and the dates — from the issue number alone
gh api graphql -f query='{ repository(owner: "{owner}", name: "{name}") { issue(number: {n}) {
  projectItems(first: 10) { nodes { id project { number }
    fieldValues(first: 25) { nodes {
      ... on ProjectV2ItemFieldSingleSelectValue { name field { ... on ProjectV2SingleSelectField { name } } }
      ... on ProjectV2ItemFieldDateValue        { date field { ... on ProjectV2Field { name } } }
    } } } } } } }' --jq '.data.repository.issue.projectItems.nodes[]
  | select(.project.number == {extras.project_number})
  | {item: .id, fields: [.fieldValues.nodes[] | select(.field) | {(.field.name): (.name // .date)}] | add}'
# ↑ `item` is the id every board write under *Putting it on the board* takes. No row back
#   means the ticket is not on that board

# its comments, oldest first — where a design link sits when the template has no section for it
gh api repos/{repo}/issues/{n}/comments --paginate --jq '.[] | {at: .created_at, who: .user.login, body}'

# a ticket that already carries a source link — list, then match the link in the body yourself
gh api -X GET "repos/{repo}/issues" -f labels="{project label}" -f state=all \
  -f per_page=100 --paginate --jq '.[] | select(.body // "" | contains("{link}")) | {number, title, state}'
```

### What moved on a day

Two calls, because the first one alone is wrong in both directions.

```bash
# the local day as a UTC window
python3 -c "
import datetime as d, sys
a = d.datetime.fromisoformat(sys.argv[1]).astimezone()
f = lambda t: t.astimezone(d.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
print(f(a), f(a + d.timedelta(days=1)))" {YYYY-MM-DD}

# 1. candidates — one person's tickets touched since the day began
gh api -X GET "repos/{repo}/issues" -f assignee={login} -f state=all -f since={start} \
  -f per_page=100 --paginate \
  --jq '.[] | select(.pull_request | not) | {number, title, state, url: .html_url}'

# 2. per candidate — what happened inside the window, and who did it
gh api "repos/{repo}/issues/{n}/timeline" --paginate --jq '.[]
  | {at: (.created_at // .submitted_at), who: (.actor.login // .user.login // ""), event}
  | select(.at != null and .at >= "{start}" and .at < "{end}")
  | select(.who | test("\\[bot\\]$") | not)'
```

**A ticket belongs to the day only where call 2 returns something.** `since` filters on the
ticket's last update, and automation updates tickets nobody worked on. For a past
day it fails the other way as well — `since` returns everything touched from then until now,
so the window in call 2 is the only thing that makes a backfilled day that day's.

**Mine, and the team's where a log collects them:** run call 1 once per username —
`worklog.me.tracker_user_id`, then each key of `worklog.people`. A ticket with several assignees comes back under each; list it once, under the
person the log is for where they are among them.

**The timeline says a board column changed, not which one.** A
`project_v2_item_status_changed` event carries no from or to. For today, read the column the
item is in now with the board-item call above; for a backfilled day, record that the
status changed and leave the columns out. `closed` and `reopened` are exact on any day.

**An event with no actor is kept, not dropped.** A deleted account or an integration leaves
`actor` null; without the `// ""` the filter errors on it and the whole ticket falls out of the
day, which reads as nothing having happened.

**A comment counts as the commenter's event**, so a ticket somebody else is assigned to shows
up under them, not under whoever commented. What a person said on tickets that are not theirs
is not in this read.

## Finding the ids for `mirror_extras`

Rarely needed: *Board ids* above reads them by name. These are here so a value can be checked by
hand, or pinned where two fields share a name.

```bash
# project node id
gh api graphql -f query='{ organization(login: "{owner}") {
  projectV2(number: {n}) { id } } }' --jq '.data.organization.projectV2.id'

# fields, and the option ids of every single-select
gh api graphql -f query='{ organization(login: "{owner}") { projectV2(number: {n}) {
  fields(first: 50) { nodes {
    ... on ProjectV2Field { id name }
    ... on ProjectV2SingleSelectField { id name options { id name } }
  } } } } }'

# issue types available to the org
gh api graphql -f query='{ organization(login: "{owner}") {
  issueTypes(first: 20) { nodes { id name } } } }'
```

For a personal account rather than an org, swap `organization(login:)` for `user(login:)`.
