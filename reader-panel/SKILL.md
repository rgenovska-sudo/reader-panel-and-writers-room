---
name: reader-panel
description: Run a panel of fresh AI readers on a book, article, script, newsletter or video concept to find where it sags, who it is for, and which title or hook works, with calibration and honest limits.
---

# Reader panel

Get an honest, structured read on a piece of work before it goes public. A panel is a group of AI readers. Each one plays a specific person, reads the whole work cold, and fills in the same report. You count the reports, read them, and turn them into a short list of changes.

The panel works for anything with an audience: a novel, a memoir, a non-fiction book, a long article, a newsletter issue, a talk, a film or video script, a course module, a pitch. Where this file says "book" and "chapter", read "piece" and "section".

What a panel is good at:
- finding where attention drops (the chapters most readers mark as sagging),
- finding continuity slips (names, dates, timelines, who knows what),
- telling apart the audiences a piece works for from the ones it doesn't,
- checking whether the title, cover and description promise what the piece delivers,
- comparing two versions, or several titles, fairly.

What it is not: a sales forecast, a substitute for human readers, or proof that something is good. See "Honest limits" at the end, and repeat them every time you report results.

What makes this method different from a quick "pretend to be five beta readers" prompt is measurement discipline: fresh readers every round, a calibrated scale, a known noise level, matched A/B comparisons and a control group. Without those, a panel tells you what you want to hear a little more each round.

## Label everything simulated

Every results page, table and quote says "AI readers (simulated), not people". Never call it "beta readers", "reviews" or "market research" without that word. Simulated readers agreeing with each other is not the same as two humans agreeing: twenty AI readers naming the same flaw is one strong signal, not twenty.

## The six rules that make it work

These came out of running many panels on the same manuscript over one long evening. Each rule fixes a mistake that is easy to make.

### 1. Brand-new readers every round

Never reuse a reader who has seen an earlier version, an earlier report, or your list of fixes. A reader who watches a piece improve scores the improvement, not the piece. In our runs, one reader who read version after version climbed to 8.6; ten brand-new readers given the same text scored it 6.6. Same text, two points apart.

So, every round:
- start every reader as a new agent with no history,
- give it only the text and its brief, never the changelog, earlier scores or other reports,
- tell it it knows nothing about the author or earlier versions,
- forbid it to open other files or search the web.

### 2. Score against published work, not against drafts

Ask readers to score against published work of the same kind that this person actually buys, and not to round up. Give the scale in words (5 = forgettable published book, 7 = solid, 8 = very good, would recommend, 9 = among the best of its kind this year). Without this anchor, scores drift up towards "good for a draft". When we switched one reader to "against published novels", its score fell from about 9 to 8 on the same text.

Pick the anchor to match the decision you're making. For a book, "published books of this kind you would buy" is right. For a post, newsletter or video, "the best pieces you read in this channel" is a very high bar (in our trial on a published business article, every reader scored between 3.4 and 5.6 against it), so ask for two numbers: the score against the best you know, and whether it beats what you normally see in that feed or inbox (`BETTER_THAN_MY_FEED`). The second is closer to what decides whether people open, finish and share.

### 3. Calibrate before you believe any number

A 6.9 means nothing on its own. Before reading any result as good or bad, run the same reader profiles on a version you already know is weaker: an early draft, or the first edition. In our case the original edition scored 3.9 (8 of 9 readers would have stopped reading), and the revised book scored 6.5 with the same nine profiles. That gap is what showed the panel could tell a difference, and what gave the later scores meaning.

For short pieces you usually have something better than an old draft: real results. Run the same panel on two of your past pieces whose real performance you know, one that did well (shares, replies, opens, sales) and one that fell flat. If the panel ranks them the same way the real audience did, you can start to trust it. If it doesn't, you've learned how far to trust it before you spend a round on new work. Never report a short piece's score to anyone without this context: an uncalibrated 4.4 looks like a disaster and may only mean the readers were told to compare it with the best writing they know.

Write the calibration down as the panel's scale: what "abandoned" scores (about 3.5 in our runs), what your current best version scores, and the highest score any reader has ever given (ours never gave an 8). If you can, add a top anchor: a published piece of the same kind that the readers will not recognise. Public-domain classics usually don't work, because AI readers recognise them from the first page and score the reputation. Recent published work is under copyright. A human anchor (three or four real readers scoring your piece and a published one they haven't read) is the cleanest top anchor.

### 4. Know the wobble, and ignore changes smaller than it

Two panels reading the same text will not give the same average. In our runs, panel averages moved by 0.1 to 0.3 between rounds with small changes, and once by about half a point on chapters that had not changed. So:
- a change in the average under about 0.3 is noise; say "flat",
- trust a change when it is bigger than 0.5, or when it shows up across most groups and in the counts too (fewer readers stop, fewer mark a chapter as sagging),
- when comparing two versions, use matched personas (the same profiles on both sides, each reader seeing only one version) and count persona by persona how many scored A higher, B higher, or level,
- report the range (lowest to highest score), not just the average.

The counts are often more reliable than the score. "Chapter 8 sagged for 14 of 27 readers" survives the wobble; "6.6 versus 6.4" does not.

### 5. Readers never see each other

Each reader is its own agent with its own brief. No reader sees another's report, a group discussion, or "what other readers said". Models are agreeable: once they see a view, they drift towards it, and you lose the independent signal. (Some tools simulate social pile-ons on purpose; that measures something else.)

Re-using the same persona *profile* across rounds is good: it makes rounds comparable. Re-using the same *agent*, with its memory of the last round, is what drifts upward (rule 1).

### 6. Readers grouped by audience, plus a control group

Build the panel from the audiences the piece is for, plus one or two groups it is probably not for. The control group shows what a cold stranger feels and keeps the panel from becoming a fan club. If the control group loves it, you've learned something too.

Use 3 readers per group (more if you can afford it), and vary them inside each group: age, gender, country, how they read (phone, Kindle, paper, audio), how much patience they have, and their attitude to the subject (enthusiast, neutral, sceptic, fearful). A group result is then not one person's taste.

A good panel is 7 to 11 groups, 21 to 33 readers. Ten single readers, one per profile, is a quick first look.

## Step by step

### Step 0: Check you can run independent readers

The method needs one fresh agent per reader. Before anything else, check that this host can start subagents (in Claude Code, the Agent or Task tool). If it can't, stop and say so: one model playing six readers in one conversation is not a panel, because the readers hear each other. If the person still wants a read, offer it plainly labelled "one AI reader playing several roles, not independent", and don't report averages from it.

### Step 1: Write down what you want to learn

One line each. For example: "Does the first half hold?", "Who is this for?", "Does version B beat version A?", "Which title?" The question decides which brief to use:

| Question | Brief | Size |
|---|---|---|
| How is the whole piece received, and by whom? | `templates/full-read-brief.md` | 21-33 readers |
| Quick first look | `templates/full-read-brief.md` with one reader per profile | 8-12 readers |
| Is the panel working? | Same brief on an earlier, weaker version (calibration) | 1 reader per group |
| A or B? | Same brief, matched personas, each reader sees one version | 15-36 readers |
| Which title, subtitle or hook? | `templates/title-test-brief.md` | 12-15 readers from the core groups |
| Article, post, newsletter, script | `templates/short-form-brief.md` | 9-15 readers; cheap, each reads in under a minute |

### Step 2: Build the personas

Write one line per reader in a tab-separated file: `ID <tab> GROUP <tab> PERSONA`. See `templates/personas-example.tsv`. A good persona names: age, where they live, job, three or four authors or creators they actually read or watch, their attitude to the subject, how they read, and their patience ("gives a book 30 pages"). Concrete tastes make concrete reports.

For non-fiction, articles and newsletters, groups are usually roles and needs (the practitioner, the decision maker, the curious outsider, the expert who will check your facts). For scripts and video, add viewing habits ("watches on the phone, drops a video in the first ten seconds").

Always include at least one expert who will check plausibility in the piece's field (an engineer for technology, a lawyer for courts, a doctor for medicine). They catch what other readers forgive.

Beside the audience readers, add one or two **specialist readers** with a narrow job and the same "read cold" rules:
- **Continuity reader:** reads only to log contradictions (names, dates, ages, seasons, travel times, who knows what when), with chapter and a short quote for each. Audience readers find the big slips; this reader finds the small ones.
- **First-pages reader:** reads only the free sample (or the first page, or the first ten seconds of a script) and answers "would I keep going, and on which line did I decide?". Cheap, and the sample is where most buyers decide.
- **Fact checker** (non-fiction, articles, talks): lists every factual claim, number, product detail and quote, and marks each as plausible, doubtful or wrong as of the publication date, with why. Expert readers will catch some of these anyway; this reader catches them all. You still verify each one yourself, because AI readers can be confidently wrong about facts.
- **Gatekeeper:** an acquisitions editor, agent, commissioning producer or newsletter editor who says whether they would take it on, where it sits in the market, and what their editorial letter would ask for.

### Step 3: Prepare the reading packet

Put everything a reader may see in one folder, and nothing else:
- the full text as a single plain Markdown or text file (convert from Word or PDF first; check headings and paragraph breaks survived),
- optional: the shop page as the reader would meet it (title, subtitle, description, author bio, price, category) in a short Markdown file,
- optional: the cover image,
- for a title test: the search-result line without the title, and a one-paragraph honest summary of what the piece really is.
- Number the sections in the text the readers get ("## Section 3: ...", or the chapter numbers a book already has), so sag votes and stop points can be counted. Do the same for scenes in a script.
- If the piece is already published or refers to recent events, put the publication date at the top and tell readers to judge it as of that date. Otherwise they will mark it down for facts that changed after it came out.
- Describe the author the way the reader would really meet them, without the name: "a strategy consultant you follow but don't know personally, about 8,000 followers" or "a debut novelist". Who is speaking changes how people read, especially in a feed.

Save a copy of the exact text each panel read, with the date and time, next to its results. You will need it when you check the readers' slip reports and when you compare rounds.

### Step 4: Run the readers

Fill the brief for each persona and start each reader as its own fresh agent, many at once. Each reader writes its report to its own file and replies with one line (ID, score, would finish). Check that every report file exists and starts with the data block; rerun any reader that failed, with a brand-new agent.

Cost: a full read means every reader reads every word. 30 readers on an 80,000-word book is a lot of tokens. Run a quick ten-reader panel first, fix the obvious, then run the full panel.

### Step 5: Count, then read

Run `scripts/tally.py <reports folder>` (add `--personas <tsv>` for group names, and `--unit section` for pieces with sections instead of chapters). It reads the data blocks and prints: average, range, stars, pick-up / buy / finish counts, averages per group, the 1-5 scales, sag votes per chapter, where readers would stop, where they got hooked, and "ending worked" counts.

Then read the reports themselves. The numbers tell you where; the words tell you why. Look for:
- what most readers agree on (strengths and weaknesses named by most),
- where groups disagree, and why (a thriller reader and a book club reader often want opposite things; that is information about who the piece is for, not a contradiction),
- the "one point more" lists: count how many readers asked for each change. A change asked for by 24 of 31 readers is the next job,
- slips: list each one with how many readers caught it, then **check every one in the text yourself** before calling it real. Readers sometimes invent slips, or misread a deliberate ambiguity. The same goes for factual objections ("that product can't do that", "those numbers were inflated"): check them against a source before you change anything.
- the **shape** of the scores, not just the average. A 7.0 with every reader between 6.5 and 7.5 ("broad and shallow": nobody dislikes it, nobody loves it) is a different problem from a 7.0 where the core groups give 8 and the control group 5 ("loved by its readers, bounces others"). Word of mouth needs someone to love it.

Then sort every requested change into two lists:
- **Fixable:** raises some scores without lowering others (a confusing paragraph, a slip, a missing beat, a late hook).
- **Trade-off:** helps one group and costs another (more explanation helps the outsider and bores the expert; a faster middle helps thriller readers and costs book clubs their quiet scenes). Decide which readers the piece is for, serve them, and say what the others lose. Never "fix" the thing the core readers love most.

Severity, from the reports: a reader who would stop at a point is a major problem there (blocking if several stop at the same place); a sag is moderate; a passing irritation is minor.

**A reader's suggestion is not a test result.** When readers propose a big change (cut three chapters, a new ending), make it, then test it as A versus B with matched fresh readers before you commit to it. Ideas everyone praises sometimes lose when actually tried.

### Step 6: Write the results page

Use `templates/results-summary.md`. Lead with the number and what it means on the calibrated scale, then the map (core / could come along / not for), the sag table, the changes ranked by how many asked, the checked slips, and the honest limits. Name chapters by number and title. Quote readers' own words for the strongest points: one short quoted line from a reader is worth a paragraph of summary.

### Step 7: Fix, then a new panel

Fix what most readers asked for. Before any panel sees the new version, check its facts and slips yourself: a slip you could have caught costs a round, because readers spend their attention on it and mark the whole piece down. Then run a brand-new panel (rule 1). Keep a dated copy of each version as sent. Stop running rounds when the average stays flat for two rounds and the remaining asks are matters of taste that split the groups. At that point the next useful step is a writers' room (below) and, above all, a human reader.

## When scores plateau: the writers' room

**Why.** Every panel reader is asked to read cold, score, and say where they would stop. So panels report friction. Fixing friction lifts a piece to "nothing wrong with it", and then the score stops moving. Readers love a piece for its peaks, and nobody on a panel is asked to build those. When the average has stayed flat for two rounds and the panel keeps finding the same small faults, stop running panels and convene a writers' room: AI writers who read the draft as makers, not as buyers, and propose what to add, not only what to fix.

**Who.** About a dozen simulated writers, each a distinct craft, so the ideas come from different toolkits. For a novel, for example: a literary novelist, a structure specialist, a thriller writer, a screenwriter, a playwright, a poet, a speculative-fiction writer, a comic novelist, a developmental editor, plus two or three core readers of the target audience. For non-fiction, swap in a narrative non-fiction writer, a long-form journalist, a speechwriter, a teacher and a subject expert. Briefs are in `templates/writers-room-brief.md`.

**How.** Each writer is a brand-new agent, reads the whole piece cold and alone, and never sees the others, the panel's reports or earlier versions. The brief asks for no score and no list of complaints. It asks for:
- the piece's three peaks (the moments that work best, and why),
- concrete proposals to raise or add peaks: scenes, images, turns, risks, each tied to a chapter, each with a few sample lines showing how it would read,
- what must not be touched,
- where the piece tells the reader what to think instead of letting the story show it.

**Merge.** Cluster the proposals and rank them by how many writers reached the same idea independently. Convergence is the signal. In our run, 12 of 13 writers separately said to cut the narrator's verdicts (the places where the book tells you what a scene meant), and 10 of 13 named the same page as the best in the book. An idea one writer loves is a maybe; an idea most of them reached alone is the next job. Sort the top ideas into fixable and trade-off as in Step 5, and drop anything that would damage what several writers named as the best.

**Then test it.** Write the top ideas into the piece as one build, version B, and run it against the current draft as a matched A/B with a fresh panel (rule 1, rule 4). The room's ideas are proposals, not results. Keep the build only if it wins by more than the wobble, or clearly improves the counts.

**What we found.** The writers' room produced better ideas than any panel had: more specific, more structural, more surprising. The build improved the reading experience (fewer sags, more readers hooked). But the overall score tied with the earlier draft, within the wobble. The writers had spotted the stated morals, which a human reader later confirmed. What none of them named was the missing arc: it was not clear what the author wanted to say, and the human reader wanted to feel more for the characters. That human note drove the change that mattered. Use the room to generate peaks and options; use real readers to find what is missing.

## Beyond books

The method is the same for any content with an audience. Adjust the packet, the sample and the questions:

| Work | The "shop page" | The sample | Ask especially |
|---|---|---|---|
| Novel, memoir | Cover, title, description, bio, price | Opening through chapter 1 | Where would you stop, sags by chapter, ending, continuity |
| Non-fiction book | Same, plus contents page | Introduction and chapter 1 | Did you trust the author, what will you do differently, where did it repeat itself, what did you already know |
| Long article, essay | Headline, standfirst, social card | First three paragraphs | Would you read on, would you share it and with whom, the one line you'd quote, where you skimmed |
| Newsletter issue | Subject line, preview text, sender name | First screen on a phone | Would you open, would you finish, would you forward it, would you stay subscribed |
| Talk, keynote, podcast | Title and one-line description in a programme | First two minutes of the script | Where would you check your phone, what would you repeat to a colleague |
| Film, video, ad script | Thumbnail, title, first frame | First 3-10 seconds (shorts) or first scene | Where would you scroll away, is the hook paid off, what's the one image you remember |
| Course module | Course page and syllabus line | First lesson | Where did you get lost, what could you now do, would you take module 2 |

For short pieces, use `templates/short-form-brief.md`, add a first-screen reader (from `templates/specialist-briefs.md`), and remember that in a feed most people decide in the first screen: in our trial, the first-screen reader stopped at the second line of the opening and named exactly which sentence would have kept them reading. Readers can read several versions in turn only if each is a separate fresh agent. Keep the same rules: fresh readers, calibration (score your best past piece and a weak one), matched A/B, and the wobble check.

## Questions every full read should answer

These are built into `templates/full-read-brief.md`. Keep them; each one has earned its place.

- **Pick up:** from the cover, title and description alone, would you click or pick it up?
- **Buy:** after the free sample (the opening through the first chapter, or the first two minutes of a video), would you buy or keep going?
- **Finish:** would you finish? If not, where would you stop for good? (Readers keep reading anyway so they can report on all of it.)
- **Score** out of 10 against published work you would buy, and **stars** out of 5.
- **Chapter by chapter:** gripped / fine / sagging / would have stopped, one line each.
- **Hooked at:** the first point where you really wanted to know what happens next.
- **First-half pull, originality, interest** on 1-5 scales.
- **Characters** (or, for non-fiction, voice and authority): who felt real, who didn't.
- **The ending:** did it work? For an open ending, did the open questions feel intriguing or like loose ends the author forgot?
- **Promise kept:** what did the title, cover and description promise you, and did the piece deliver it?
- **Continuity slips and confusion,** with the chapter for each.
- **Plausibility in my field** (for expert readers).
- **One point more:** the two or three specific changes that would have earned a full point more.
- **Who to recommend it to**, the **closest comparisons**, and a **one-line review** in the reader's own voice, as they would post it.

## Title, subtitle and hook tests

Titles are cheap to test and hard to judge from the inside. Use `templates/title-test-brief.md`.

- Show each title and subtitle as a search-result line, in a different random order for each reader.
- Ask three things per line before the reader knows what the piece is: would you know what it's about, what kind of piece do you expect, how likely are you to click (1-5).
- Then show a one-paragraph honest summary, and ask how well each line fits (1-5). Click without fit is a promise the piece breaks; fit without click is a title nobody sees.
- Ask for top 3 and bottom 3 with reasons, and the title alone without subtitles.
- Test head-to-heads: the two or three finalists, each with the two best subtitles, so you see which subtitle helps which title.
- Use readers from the core groups, plus one or two from the control group.
- Before choosing a winner, search the shop for existing work with the same title.

Things our title tests showed: a title that echoes a famous work makes readers expect that work (and judge you against it); a vague, soft subtitle that only named the subject lowered clicks by about a point on every title it was paired with, while a concrete subtitle that named who the story is about and what is at stake raised fit and clicks.

## Honest limits (put these in every results page)

- **These are AI readers, not people.** They are good at seeing in the text what is likely to work or fail for a kind of reader, and at finding sags, slips and broken promises. They cannot tell you real sales, real reviews, or what will catch on.
- **They share blind spots.** All readers come from similar models. A flaw none of them notices can still be there, and a strength they all praise may be one they are built to like.
- **Personas are sketches.** A 72-year-old retired farmer played by a model is an informed guess at that reader.
- **Scores are on the panel's own scale.** Compare them with the calibration and with each other, never with Amazon star averages or another tool's scores. Another AI tool asked "rate this" without these rules can easily give the same text 1.5 points more.
- **Before publishing, check with real people:** 8 to 12 readers, one or two from each core group plus two from a group the panel says won't like it. Give them the same journey (description first, then sample, then the whole piece) and the same short form. Where real and AI readers agree, trust it. Where they differ, trust the humans.

## Where this sits among other reader-panel skills

Other open skills and tools already do parts of this well, and some of their ideas are folded in above: specialist continuity and first-page readers, sorting fixes from trade-offs, reading the shape of the scores, testing a suggested fix before trusting it, labelling everything simulated, and saving the exact text of each round. This skill's own contribution is the measurement layer they mostly leave out: brand-new readers every round (some tools deliberately keep the same reader so scores compare, which in our runs inflated them by about two points), calibration against a weaker version and a published bar, a measured noise level, matched A/B panels, audience groups with a control group, and a full buying journey from shop page to last page.

## Privacy and fairness

- Readers see only the packet folder. Don't give them the author's name, history, earlier reviews or personal notes.
- If you share results or this method publicly, don't quote unpublished text without the author's permission.
- Make personas varied and respectful: real tastes and real reservations, not stereotypes.

## Files in this skill

- `templates/full-read-brief.md`: the reader brief for a full read (with optional shop-page stage and calibration variant).
- `templates/title-test-brief.md`: the brief for a title, subtitle or hook test.
- `templates/short-form-brief.md`: the reader brief for an article, post, newsletter, talk or script (feed or inbox first, then the opening, then the whole piece).
- `templates/specialist-briefs.md`: continuity reader, fact checker, first-pages (first-screen) reader and gatekeeper.
- `templates/writers-room-brief.md`: the writers' room brief (peaks, proposals with sample lines, no score), example crafts, and how to merge by convergence.
- `templates/personas-example.tsv`: an example panel of 9 groups x 3 readers for a general-audience novel, plus notes on adapting it.
- `templates/results-summary.md`: the layout of a results page.
- `scripts/tally.py`: counts the data blocks in a folder of reports (full reads, short-form reads and first-screen readers; `--unit section` for pieces without chapters).
