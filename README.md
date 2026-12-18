# Reader panel and writers' room: Claude skills for authors

Two skills for authors and content creators who use Claude to get honest feedback on their work before it goes public.

- **reader-panel**: runs a panel of fresh AI readers on a book, article, newsletter, talk or script. Each reader plays a specific person, reads the whole piece cold and fills in the same report. You learn where attention drops, who the piece is for, which title works, and whether version B really beats version A. Includes reader briefs, a writers' room (about a dozen AI writers of different crafts who propose peaks, not complaints, when scores plateau), an example panel, a results page layout and a small script that counts the reports.
- **draft-review**: how to review a draft and give calibrated feedback: fresh eyes, a scale anchored to published work, the promise check, the one thread, stories before messages, characters who change through action, human readers outranking AI readers, and when a full panel is worth its cost.

Both came out of one author's real work: rewriting a novel through many rounds of AI reader panels, and testing articles before posting them.

## Install

**Claude.ai or the Claude desktop app:** download the zip for the skill you want from the `dist/` folder (`reader-panel.zip` or `draft-review.zip`), then upload it under Customize > Skills. If the Skills section is missing, turn on code execution in Settings first.

**Claude Code:** copy the skill folder into `~/.claude/skills/`, so you have `~/.claude/skills/reader-panel/SKILL.md` and `~/.claude/skills/draft-review/SKILL.md`.

Then just ask, for example: "Run a reader panel on my manuscript" or "Review this draft".

## Honest limits

- **These are simulated readers, not people.** They are useful for finding sags, continuity slips and promises the title makes but the text doesn't keep. They cannot predict sales, reviews or what will catch on.
- **Panels find what's wrong more than what's missing.** In the work behind these skills, AI panels found many problems, but a single human reader was the first to name the deeper one. Before you publish, give the piece to a handful of real readers.
- **Scores depend on how you ask.** A reader who has seen earlier drafts scores higher than a fresh one: in our runs, one such reader gave 8.6 where fresh readers gave the same text 6.6. The skills are built around avoiding that, but a number is only meaningful on its own calibrated scale.
- **Panels cost money.** Every AI reader reads every word. A full panel on a novel, or an A/B comparison, can use a large share of a monthly plan. Start with one careful read or a small panel.
- The reader-panel skill needs a setup that can start independent subagents (for example Claude Code). Without that, one model playing several readers is not a real panel, and the skill says so.

## Licence

MIT. See [LICENSE](LICENSE). Use it, change it, share it.

Made by Rositsa Genovska, with Claude.
