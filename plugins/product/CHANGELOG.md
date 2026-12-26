# product

## 1.2.1 — 2026-12-26

Gaps found by writing for real, to a design file and a tracker, with 1.2.0.

- `/product:task` says how groups are headed in a ticket, what priority a parent takes, and what stands in the links when the spec is a file on your computer. On a personal GitHub account it no longer asks for an issue type, which only organizations have
- `/product:design` says what to do when the spec and the screens are in different languages, and that a layer moved from a row into a column needs its size set again

## 1.2.0 — 2026-12-26

- **`prd`, `wireframe`, `design`, `prototype`, `review` and `task` are shorter, by about a fifth together.** Tried blind on one brief, Claude without any skill wrote, drew and cut the work as well as with them. So the parts that explained how to do good work are gone. What stays is what it cannot know: this author's rules, the settings, the scripts, and the order of writing to Figma, Notion and a tracker. No command and no setting changed
- A page made by `/product:prototype` no longer loses a press while something on it changes by itself
- **Done conditions and QA steps are few enough to be walked.** Every row of the spec is still read, but only what would stop the work from being accepted becomes a line; the rest is joined or stays with the linked entry. On finished work the lists came out about five times as long as what its team had signed off. `/product:review` no longer calls a detail a missing line
- **Every skill holds its files against each other before it hands over.** One document often promised what the next had never heard of. A name or a number is the same in all of them, the later decision holds over the older document and that is said, and a change is followed to the screens, pages and tasks that still know the old rule. A short request gets what nobody mentioned as a list to strike from. `/product:qa` tries for presses that are lost

## 1.1.0 — 2026-12-26

- **`/product:research` takes a user research study from its decision to its report.** Nothing here covered what a spec rests on: who the users are and what goes wrong for them. It begins with the decision, and chooses from a pool of methods, `methods/`, where each file says what the method cannot answer. A survey asked for reasons is told so before it is written. The pool goes from interviews and visits to a trial of a device that somebody steers by hand, and has methods for when there is no time to meet anybody
- It writes the guide, the sheet, the questionnaire and the consent text, and turns notes into a report. The report's script takes quotes and counts from the records themselves, so one person who said a thing four times is one person, and it refuses a finding with nothing seen behind it, a share from a handful of people, an empty *What this cannot say*, and a name
- `/product:prd` and `/product:task` take a finding of the report as their source, with its counts, and mark a reading that nobody has settled. `/product:prototype` makes what a usability test needs
- `research.dir`, `research.categories`, `research.priority`, `research.methods.off` and `research.methods.extra_dirs` are new. No setting that was there has changed

## 1.0.1 — 2026-12-26

The repository is now byjunyoung/product-skills, and its title and descriptions no longer carry the name of one tool. The old address still redirects. No skill, command or setting changed.

## 1.0.0 — 2026-12-25

The first version you can install. It takes the place of `fig` and `pm`, which are gone from this repository.

- **One plugin instead of two**, its skills named for the stages of the work. The repository README has a table from each old command to its new one
- **The skills carry the names designers and PMs already use.** Up to 0.18.1 they were `plan`, `sketch`, `draw`, `build`, `verify`, `deck` and `log`; they are now `prd`, `wireframe`, `design`, `prototype` and `code`, `qa`, `slides` and `worklog`. The settings `deck` and `log` are `slides` and `worklog` too
- **It runs with no settings.** The author's way of working is the default. The files the old plugins read are no longer read, and a run says so while they are there
- **Figma is no longer a condition.** Without it `/product:design` draws in an HTML file, `/product:review` measures that file, `/product:prototype`, `/product:code` and `/product:qa` read it or pictures, and `/product:slides` makes an HTML deck that prints to PDF. What a picture cannot show is said and not estimated in silence. `design.type`, `design.dir` and `slides.type` are new, and `qa.baseline.design` is `given` or `none`
- **`/product:whats-new` has a GIF of the real screen for every change**, and a script that refuses notes with one missing. It is the old `/pm:release-notes`, lighter, and named for what it is: not the record of a release but what somebody will notice. It keeps what that skill was for, what changes, whom it reaches and what they have to do, and drops what belonged to one team: the channel, the mentions, the deadline, the table. `browser.py` records the GIF with nothing installed
- **No connection is needed**, and `_common/connections.md` says what each one adds and what stands in for it. Without the browser extension a browser on the computer is driven by a script that ships here (`browser.py`, nothing to install), or the person presses and says what they saw; without `gh` the branch and the text of the pull request are still made; a tool the settings name that does not answer is said before the work starts
- **`/product:review` reviews the spec and the design together**, and holds one against the other. A design that passed alone could still lack what the spec asks for. It then lists the tasks that have to change, and `/product:task` changes them
- **Usability is judged as well as rules**, by criteria that are written down
- Gone without a successor: handing sections over pinned to a version, bringing a canonical page current, listing a file's pages
- `/product:qa` has a place in its plan for what cannot be judged without really saving, and no longer takes a message that its own blocking caused as evidence
- `/product:qa` says how a colour and a weight are compared, how a capture is made and named, what happens to a condition met in part, and what to do when the design and the task disagree
- `/product:slides` applies the slide template itself, through the browser. It used to stop and ask you to. A recorded run is in `skills/slides/proof/`
- A slide's text is no longer bound to a style the file started with when the template has one of the same size
- `/product:prototype` reads the notes and placeholders a design still carries and asks about them, and says what it does with a dialog that nothing opens
- Two recorded runs of `/product:prototype` and `/product:qa` are in `skills/qa/proof/`, with what went wrong in them

## 0.18.1 — 2026-12-25

What a review of 0.18.0 and the first runs found.

- **`/product:verify` no longer lets a save through where it said none could be**: in a page inside a frame, and from a button that sends a form in its own way. What it cannot stop is listed, and the network is looked at after every save. Closing a dialog is no longer refused, nor counted as a write
- A verdict that changed after you read the report is read again before anything is ticked
- Titles and version ids from a ticket can no longer end up as part of a command, and file names made from titles hold only letters, digits and hyphens
- `/product:build` refuses writes too when a repository's page talks to a shared server. Drawn icons are fetched as well as photos. Rules the design leaves open are kept few and named as made up
- Both say what to do when the connected browser is on another computer
- The report warns about usability findings as it does about lines, and shows a blocking one in red
- `/product:task` refuses to replace a value spread over several lines in more forms of it

## 0.18.0 — 2026-12-25

- **`/product:build` makes a design run**: as one page you can press and type into, or as a pull request in your product's code. Both read the design the same way, and neither is called done before it was operated in a browser
- **`/product:verify` checks a running build in one round, with one report**: against its design, and against the done conditions of its task. These were two skills in two plugins, and each sent you to the other
- Done conditions kept in a task's own file are enough. Checking against them used to need a tracker
- Something that is uncomfortable to use, and that no design or condition covers, is judged by the written criteria and reported beside the defects. It used to end as *needs confirmation*
- Against an older version of a design, a number says whether it was measured in the live file, since an old version can only be read as a picture
- The code that keeps a check from saving anything is written out and tested, with what it cannot stop
- A session for the defects is opened only when you agreed to one

## 0.17.2 — 2026-12-25

The smaller things left over from the review of 0.17.0.

- `/product:log`: running twice in a day no longer turns `in progress → done` into `done`, and a calendar that was not read is written as not read, not as no meetings
- `/product:task`: a value written over several lines is not half replaced; done conditions kept in a task's file move to the ticket with their ticks when a tracker is connected; the backlog column is said in words; a new task is listed under its spec entry
- `/product:deck`: one text in a font that is missing here no longer stops the rest from being styled; lines are counted right in fonts with tall lines; measurements of another template are not written over
- `/product:plan`: a spec of one feature needs one domain

## 0.17.1 — 2026-12-25

From a trial run in an empty folder and a review of the four new skills.

- **`/product:log` keeps what you add to a line it wrote.** A line with a link was written anew on the second run of a day, and a remark typed after it was lost. Now only its status, priority, progress and date change, and the file is compared with a copy afterwards
- **The words of a request no longer pass through a command.** Quotation marks and amounts of money were dropped from them, and a command written between backticks in somebody else's message would have run on your computer
- `/product:task` works for a team that keeps its tasks only in the tracker. It used to stop at the first step and ask for a setting such a team does not have
- An existing ticket is looked for among all the tickets, not the newest twenty, and an existing parent whatever form its title has. Either could be made a second time
- The calendar is read with the settings as they ship. Its file had another name than the settings use
- `/product:deck`: a new slide no longer carries the sample's speaker notes or its being skipped, and is emptied before it is moved, which Figma requires when a font is not loaded
- The only spec in a folder is not used for another product's screen, and a review's header says which spec was read
- What a spec leaves undecided is not settled by a done condition, and a spec entry leads to its tasks

## 0.17.0 — 2026-12-25

- **`/product:deck` builds a presentation in Figma Slides**, after the outline is agreed, with every colour and size measured from a template. Without a template of your own you pick one of Figma's
- **Building a slide works again.** The script asked Figma for a slide in a way Figma now refuses, and a copied slide could end up outside the deck
- A font that will not load is named. The old script went on in silence, and the lines broke in other places
- Lines that broke by themselves are found whatever the line height is given in, and with two sizes in one text
- The permission to edit is checked before the outline, not after it
- What is deleted at the end is in the preview
- The list of things that go wrong is a third as long, and sorted by when they do

## 0.16.0 — 2026-12-25

- **`/product:task` turns a request into a task and says when it is finished.** With no settings file it writes a file per task in the project's folder
- **Done conditions no longer need a tracker.** `publish --contract` writes them, with the steps that check them, into the task's own file. Before, a team without a tracker had nowhere to keep them
- **A review finding can become a task.** The report now carries the page's address, the date and a layer id on every line, so the same finding is recognised the next time instead of being filed twice
- Connecting a tracker asks for five settings, listed in one table. It stops only for the ones it cannot do without
- A new task gets the group and the person that the check for missing fields asks for; it used to leave both out and then report them
- A task with no group no longer has empty brackets in its ticket's title
- `task.record.scope` starts at `all`. It was `members`, which cannot tell anybody apart until people are mapped
- The rules about a design's saved version are one sentence: the person says which version. Nothing here saves one any more

## 0.15.0 — 2026-12-25

- **`/product:plan` writes the spec.** It is the old spec skill in five short documents. The names of its sections, rows and columns are now the ones in the settings; six of them used to say one thing in the skill and another in the settings
- **There is one way to find a spec, and it is written once.** The review, the sketch and the drawing all follow it. With two specs in the folder they ask which, instead of judging a screen against the wrong one, and a spec split by domain is read as a whole
- A spec kept in Notion can be found afterwards: the skill offers to write its address into the settings
- Every entry has a number that is never reused, so a finding or a task that cites one stays right
- A sketch agreed in the same conversation goes in as decided and is not asked about again
- A word on the banned list may stay where the spec defines it, for a product that really sells tokens
- A spec put on a branch goes on with a branch that is there, and only the spec's own files are committed

## 0.14.0 — 2026-12-25

- **`/product:log` writes the day and sums up a period.** Two skills became one with two modes. The old daily skill listed phrases to say and was also switched off for speaking, so none of them ever worked; now they do
- **With no settings file it writes a day's file from the tasks in the project's folder.** Calendar and chat wait until you name them, and with no channel named the workspace is not searched at all
- **Section headings can be renamed.** Each heading sits under a fixed key in `log.sections` and `log.review.sections`; before, a renamed heading was one the review could no longer find
- Other people's tasks and work for the company are sections a team turns on, no longer in everyone's log
- A first run no longer writes three nearly empty files for the days before it
- `task.done_statuses` says which statuses mean finished. It was decided in prose, differently in two places
- The scripts and documents that read a tracker, chat and a calendar came over. A mistake in the settings file now stops the lookup instead of quietly passing over your own adapter, and the list of parent tickets on GitHub is read to the end

## 0.13.1 — 2026-12-25

What a review of the code and a first real repair of a page turned up.

- **Renaming one of two screens with the same name no longer takes the other one's arrows.** No arrow says which of the two it means, so they are left alone and listed for the person to decide
- **A repair aimed at a page that is not the current one is refused.** It used to rename the screen and miss its arrows, since every call to Figma starts on the file's first page
- **Resizing a section never cuts off what it holds.** It goes by where the content ends, not by a size that forgets where it starts
- **Renumbering passes over the sections a team set aside**, as the review does, and can list the new names before writing them
- **A new arrow takes the page's colour and weight but not its dashes**, because solid or dashed says what the arrow means
- The check for screens in an arrow's way looks in every section it crosses. A trunk to a screen that is not beside the source is refused. A colour mode can be set where two collections share a name
- The documents say what the run had to work out for itself: a stub does not clear a missing state, a page of no known kind is asked about, a screen from outside a section brings findings nobody has seen yet, and how far apart two columns must be for a labelled arrow

## 0.13.0 — 2026-12-25

- **`/product:sketch` agrees a screen's direction before it is drawn.** It is the old sketch with one change: it reads the criteria first, and each recommendation says whether it rests on one, on the spec, or on preference. Before, a matter of taste and a known problem were recommended in the same voice
- An option that breaks a criterion can still be chosen. It is offered with what it breaks said beside it, instead of turning up later in a review

## 0.12.0 — 2026-12-25

- **`/product:draw` makes every change to the design file.** Tidying a page, drawing a screen, arrows and binding colours used to be four skills, and a drawn screen needs all four before anyone can build from it. It also repairs what the review found
- **A run ends after the arrows are drawn, not before.** The old tidy skill had to pass a check that a page without arrows can never pass
- **One rule for notes on the canvas**: only an open question is pinned. The old skills said different things about it in three places
- Archived pages are refused for every kind of change. Two of the four old skills did not say so
- `/product:review` now names `/product:draw` as where repairs are made

## 0.11.0 — 2026-12-25

- **Everything the review can find now has a repair.** `skills/draw/repair.md` lists each finding, what fixes it and what a person has to decide. A component left on a default it should not have, a screen with no colour mode set, parts covering each other and unnamed layers had no fix at all before
- **A repair is planned before it is made, and made whole or not at all.** The new script says what it would do unless told to write, and one job it cannot do stops the rest, with the reason
- **Renaming a screen renames the arrows and labels that carry its name**, in the same step. Arrows find a screen by its name, so a tidy rename used to break them

## 0.10.0 — 2026-12-25

- **The three scripts that write to a Figma file are here**: tidying a page, drawing arrows, binding colours. No skill uses them yet; the next versions bring it
- **A frame moved from one section into another stays where it was on the canvas.** The old script was right only for a frame that sat loose on the page, and sent any other one off by the place of the section it came from
- **A setting left empty leaves the thing alone.** The old scripts filled in a colour, a weight or a distance of their own, so a file with no settings got someone else's look
- An arrow can start in one section and end in another, and go left, up or down as well as right. Two screens that touch are refused a state line, which would have had no length
- `layout.section_resize_margin` is now the room left and right, then above and below. Its second number was never used before
- `arrows.parallel_offset` is gone: it was read and never used

## 0.9.3 — 2026-12-25

- **An accepted rule finding needs its reason and date, as a usability one does.** One written without them, or as a bare name, used to be taken in silence. It now stops the run and says what is missing
- `criteria.observations` under one Figma file is refused, as its comment always said it was read at the top only
- **How to run the component check is written out.** It takes three inputs the other checks do not, and the text said all four were run alike. With no page to compare against, the review now says the check was not run
- An exception on a finding that covers several screens takes out the one screen it names, not the whole finding

## 0.9.2 — 2026-12-25

- **The usability track has its first recorded run.** An agent that was not told about the planted problems reviewed the proof page, found all eight, invented none, and reported the oddity as an observation. The report is kept as it was written in `skills/review/proof/run-2026-12-25.md`. Eight of the twenty criteria are covered so far
- **The review reads the words on a screen from the layers that hold them.** The text said a tool returned them that returns layer names only, which are often cut short
- **A review of one track says its verdict rests on one track**, so half a review is not read as ready to build
- **A rule about a change is not judged on a page with nothing to compare it with**, and one whose answer is in the spec is not judged when no spec was read. Both go under what was not looked at

## 0.9.1 — 2026-12-25

- **The review reads a page that has no sections.** The usability track went section by section, so screens left loose on the page were never judged. They are read now, and the flow and component checks, which read sections only, are listed as not looked at instead of passing in silence
- **The Korean rules follow the copy on the screen, not the language of the report.** With the report set to English, Korean screens lost their language rule
- **The spec is looked up before anything is judged.** It used to be looked up only before a removal, so other findings could say no spec was read when there was one
- **An accepted finding is called stale only when its layer is gone or its rule is switched off.** Exceptions are kept per file and a review reads one page, so "matched nothing" would have listed every exception on the other pages. Recording one now reads every settings file in use first, so a new entry cannot hide earlier ones
- **The proof page breaks only the rules it lists.** Three of its details broke other rules as well, which would have marked a correct review as wrong

## 0.9.0 — 2026-12-25

- **The rules track is proved by a test.** A page is seeded with one violation for every tag the four scripts can report, and run on the shipped defaults with no settings file. The test fails unless every seeded one is found and nothing else is, and a tag added to the scripts later fails it until it is seeded too. It also checks a page with no sections, and that an accepted finding moves out of the count
- **The usability track has its proof laid out, not yet made.** `skills/review/proof/` describes a small page with eight known problems and one oddity that breaks no rule, and lists what a correct review reports. The run itself needs a Figma file somebody can edit
- The review's own text said loose frames are reported "on strict pages". They are reported on every page, as the script always did

## 0.8.0 — 2026-12-25

- **`/product:review` — the first skill.** It reads one Figma design page without changing it and reports in two tracks that are never added together. The rules track is what the design plugin's audit did: placement, flow arrows, component defaults and colours left off their tokens, each finding graded by the script that found it. The usability track is new: each screen is judged against the written criteria, and a finding gives the rule's id, the layer, what was seen, the spec entry it touches, its grade, the change recommended and what happens if it is left. The report ends in one verdict — `PASS`, `GATE PASS` or `BLOCKED` — with one count line per track, and always says what it did not look at and why
- **A scan of hand-typed colours is answered by the review.** Asking which colours are typed by hand used to be sent from the audit to the binding skill and back. The review lists them with the tokens that fit and binds nothing; binding is a write and comes with the drawing skill
- **Something that looks wrong and fits no rule is an observation, with no grade.** If you say to keep them they go to `review-observations.md` (the new `criteria.observations` setting; `null` keeps none), and the third line about the same thing is the cue to draft a rule. A rule is never added to the plugin on its own
- **Before a finding recommends removing something**, the review reads the background of that entry in the spec and says where the job is done instead. With no spec it says the background was not checked
- Accessibility numbers (contrast, touch-target size) are not measured yet, and every report says so

## 0.7.0 — 2026-12-25

- **The four checks that read a design page are here.** Structure, flow arrows, components and colour tokens are the scripts the design plugin ran, with the same tests now run against both copies. Nothing calls them yet; the review skill that does comes next
- **Turning the pin warning off turns it off.** The settings said `null` for `annotations.max_per_screen` or `annotations.same_text_screens` skips that warning, and the check put its own 2 and 3 back. Each `null` now skips its warning

## 0.6.0 — 2026-12-25

- **An accepted usability finding is written under the Figma file it belongs to.** `criteria.exceptions` now goes under `files.<fileKey>`, the way accepted rule findings already do, because a layer's id means something in one file only. Written at the top of `product.yaml` it is refused, with a sentence saying where it goes. Each one gives the rule's id, the layer's id, the reason and the date, and one that leaves any out is named. A rule can be switched off or regraded for one file in the same place
- **A layer's id written without quotes is caught.** YAML reads `node: 12:34` as the number 754, so the exception used to match nothing and nobody was told. It now stops the run and says to put it in quotes, for accepted rule findings and usability findings alike
- **A screen type of your own can ask for states.** `naming.required_states` listed three types and refused a fourth as a misspelling. `modal: [Default]` is now accepted
- **`--locale ko-KR` loads the Korean rules**, as `ko` does
- **The advice for a list written without brackets can be pasted.** A value with a space or a symbol in it is shown in quotes, since `[^x ]` is not something YAML reads

## 0.5.0 — 2026-12-25

- **Where tasks live is written once.** The three `task_tracker` settings are gone. They came from the time the design skills and the task skills were separate plugins and each had to be told where the tracker was; in one plugin they repeated what `task.record` and `task.mirror` already say, and two places for one fact drift apart. A `product.yaml` that still writes them is stopped with the setting named.
- **The spec a design file is judged against keeps its own setting.** `qa.baseline.prd` stays, since nothing else can pair one design file with one spec, and `product.example.yaml` now shows it.

## 0.4.0 — 2026-12-25

- **A mistake in `product.yaml` is now told to the person who made it, in one line naming the file and the setting.** Several used to pass in silence or end in a programmer's error. A block written twice lost everything in the first one; it now stops the run and gives the line. A misspelled name under a file's own entry (`files.<fileKey>`) is caught like any other. A list or a single word where a group of settings goes, and a single word where a list goes, are refused with the form to write. So is a block with nothing under it, usually one whose lines are still commented out, which used to blank every default it held. A date written without quotes is kept as typed. A misspelling still passes in two places: under a setting the defaults leave `null`, and in a list of names you make up yourself, such as your tracker's statuses
- **Reading the criteria says more when something is off.** A rule file whose top part cannot be read is reported with the line and the reason, a file saved with an invisible byte-order mark (some Windows editors add one) is read normally, and the notice that the old settings files are no longer read is shown here too
- **Comments and one default no longer lean on the handoff step that was dropped.** A new design task's starting checklist says the screens are drawn, not handed over, and where a design version is needed the person names it

## 0.3.0 — 2026-12-25

- **The criteria a screen is judged against are written down, one file each, with the script that reads them.** Until now "is this good to use" lived in one person's head and was argued again on every screen. `criteria/` holds the author's own design decisions, told as general cases, a few well-known principles the author has no decision on yet, and a Korean pack that loads only for Korean copy. Every one ships as a warning. `product.yaml` can switch a rule off, change its grade, add a team's own folder of rules or accept one place, through the new `criteria` settings; an id no rule has stops the run and is named, so a misspelled switch cannot look like it worked. A rule file whose `applies`, `source` or `locale` is not text, such as a date without quotes, is refused and named. No skill reads them yet

## 0.2.0 — 2026-12-25

- **The defaults are filled in, so a fresh install has something to check with no settings file.** The two old plugins shipped a blank wherever teams might differ, and a blank is a skipped check. `_common/defaults.yaml` now declares the settings of every skill being carried over and ships the author's convention wherever it can be written without naming a product: page roles, shared-state and pattern pages, form fields and floating parts, the epic and contract shape of a ticket. What only one product, person or tracker can fill in stays `null`, and `_common/product.example.yaml` shows each of those with an invented value. Settings read only by the old handoff, whats-new, sync, setup and read skills are gone with them, as are `naming.separator` and `meta.version`, which stood in while the lookup was built. The lookup's messages no longer name a setup command; they point at the example file. `docs/design/2026-12-25-defaults-sorted.md` in the repository records the call made on every setting and why

## 0.1.0 — 2026-12-25

- **The scaffold: a manifest, the shared browser-check rules, and a settings lookup that runs on the shipped defaults alone.** Today's plugins need a settings file before they check much; this one starts from `_common/defaults.yaml`, and a single `product.yaml` holds only what differs. A key the defaults do not declare stops the run and is named, except under a key they leave `null` or in a map whose entries the user names. The old `figma-conventions.yaml` and `pm-conventions.yaml` are not read, and a run says so. No skill yet, and not listed in the marketplace
