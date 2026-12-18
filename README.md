# Reader panel and writers' room: Claude skills for authors

Three skills for authors and content creators who use Claude to get honest feedback on their work before it goes public.

- **reader-panel**: runs a panel of fresh AI readers on a book, article, newsletter, talk or script. Each reader plays a specific person, reads the whole piece cold and fills in the same report. You learn where attention drops, who the piece is for, which title works, and whether version B really beats version A. Includes reader briefs, a writers' room (about a dozen AI writers of different crafts who propose peaks, not complaints, when scores plateau), an example panel, a results page layout and a small script that counts the reports.
- **translation-check**: how to translate a book, article or script with AI so a native reader enjoys it, and how to check it. It starts with writing the translation the way a native writer would, scene by scene, then checks the meaning against the source as a separate step. It also covers a glossary, a voice brief per character, a decisions log, a list of unclear passages in the original, a read-aloud pass, a checkpoint after the first chapters, a language sheet (with English to Bulgarian as the worked example), a cold read by a fresh AI editor who never sees the source, a hunt for literal phrases, a blind A/B test with a real reader, and a small script that finds repeated sentences, leftover source-language words and blank PDF pages.
- **draft-review**: how to review a draft and give calibrated feedback: fresh eyes, a scale anchored to published work, the promise check, the one thread, stories before messages, characters who change through action, human readers outranking AI readers, and when a full panel is worth its cost.

All three came out of one author's real work: rewriting a novel through many rounds of AI reader panels, testing articles before posting them, and translating the novel into Bulgarian for a reader who reads only Bulgarian.

## Install

**Claude.ai or the Claude desktop app:** download the zip for the skill you want from the `dist/` folder (`reader-panel.zip`, `draft-review.zip` or `translation-check.zip`), then upload it under Customize > Skills. If the Skills section is missing, turn on code execution in Settings first.

**Claude Code:** copy the skill folder into `~/.claude/skills/`, so you have `~/.claude/skills/reader-panel/SKILL.md` `~/.claude/skills/draft-review/SKILL.md` and `~/.claude/skills/translation-check/SKILL.md`.

Then just ask, for example: "Run a reader panel on my manuscript", "Review this draft" or "Translate this chapter into Bulgarian and check it".

## Honest limits

- **These are simulated readers, not people.** They are useful for finding sags, continuity slips and promises the title makes but the text doesn't keep. They cannot predict sales, reviews or what will catch on.
- **Panels find what's wrong more than what's missing.** In the work behind these skills, AI panels found many problems, but a single human reader was the first to name the deeper one. Before you publish, give the piece to a handful of real readers.
- **Scores depend on how you ask.** A reader who has seen earlier drafts scores higher than a fresh one: in our runs, one such reader gave 8.6 where fresh readers gave the same text 6.6. The skills are built around avoiding that, but a number is only meaningful on its own calibrated scale.
- **Panels cost money.** Every AI reader reads every word. A full panel on a novel, or an A/B comparison, can use a large share of a monthly plan. Start with one careful read or a small panel.
- The reader-panel skill needs a setup that can start independent subagents (for example Claude Code). Without that, one model playing several readers is not a real panel, and the skill says so.

### Translation check: honest limits

- **Tested on one book, one language pair, and one chapter for the key step.** A whole novel was translated English to Bulgarian sentence by sentence; a fresh AI editor scored it 6/10 with 301 notes, and all were fixed, yet the native reader still found it hard to read. One chapter rewritten scene by scene was judged "much better" by a native speaker at first read. That is one chapter and one reader, not a study.
- **The editor is simulated.** An AI playing a native editor is good at literal phrases and grammar, and less reliable on what sounds current, regional or funny.
- **A book for sale still needs a human.** For a published translation, use a human literary translator or at least a human native editor. This method gets a reading copy to "good enough to enjoy"; it does not replace that person.
- **Not for legal, medical or official documents.** Those need a certified translator.

Learned from, with thanks (ideas only, no wording copied): [literary-translation-skills](https://github.com/deprav1/literary-translation-skills) (translate by scene from a voice brief, read once against the source and once aloud); Briakou et al., [Translating Step-by-Step](https://arxiv.org/abs/2409.06790) (WMT 2024: a separate rewriting step improves long translations); Zhang et al., [How Good Are LLMs for Literary Translation, Really?](https://arxiv.org/abs/2410.18697) (AI literary translation runs more literal than human).

## Licence

MIT. See [LICENSE](LICENSE). Use it, change it, share it.

Made by Rositsa Genovska, with Claude.
