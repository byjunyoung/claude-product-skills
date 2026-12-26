# Methods

A research method is a way of finding something out: an interview, a visit, the records of use. Each one is a file in this folder, and `/product:research` designs a study by choosing from them. The question picks the method.

**What a file rests on.** The pages under `source` were opened on the date beside them, and a number carries the link it came from. Advice without a link is this plugin's own reading of them.

## What is in a file

The top, between two lines of `---`:

| Entry | Says | One of |
|---|---|---|
| `id` | Its short name, the same as the file's | |
| `group` | What it is mostly used for | `discover` `direction` `evaluate` `measure` `device` |
| `shows` | What people do, or what they say | `does` `says` `both` `neither` (nobody is met or recorded) |
| `tells` | The reason, or the amount | `why` `how-many` `both` |
| `phase` | When in the life of a product, as a list | `discover` `direction` `evaluate` `live` |
| `meets_users` | Whether somebody has to be met or asked | `true` `false` |
| `run_by` | Who can carry it out | `person` `claude`, or a skill such as `/product:review` |
| `source` | Where it comes from, with the date it was read, or whose decision it is | |

Then six sections of ordinary text: `Answers`, `Cannot answer`, `Needs`, `How it goes`, `Goes wrong when`, `Leaves behind`.

**`Cannot answer` does the work.** A study's question is held against it, and that is what keeps a survey from being asked for reasons and five talks from being asked for a share.

**A number keeps its condition and its source on its own line.** "Five users" is true of one kind of test, repeated after repairs, and is quoted everywhere else. The check refuses a number in `Needs` that has no link beside it. Where the sources give none, the file says that they give none.

## Change it for your team

In your `product.yaml`:

```yaml
research:
  methods:
    # never recommend this one
    off: [survey]
    # add your own: a folder of files like these, beside this product.yaml
    extra_dirs: [our-methods]
```

- To replace a shipped method, switch it off and give yours another id. Two files with one id are refused.
- An id that does not exist stops the run and is named.

After adding files, ask Claude to check them. The command is `python3 _common/scripts/lib/methods.py --check`, from the plugin's folder.
