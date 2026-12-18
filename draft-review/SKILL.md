---
name: draft-review
description: Review a draft (novel, non-fiction book, article, post, script) and give honest, calibrated feedback, a score, and the few changes that would lift it most.
---

# Draft review

How to review a draft and give feedback that helps the author, not feedback that flatters them. It works for a novel, a non-fiction book, a long article, a newsletter, a post or a script. Where this file says "book" and "chapter", read "piece" and "section".

These rules came out of rewriting one novel many times with AI help: about ten AI reader panels, an AI writers' room, and one human reader who found the problem none of them had named.

## Core rules

1. **Fresh eyes only.** The reviewer must not have seen earlier drafts, earlier reviews or the editing conversation. A reader who knows the history scores the progress, not the book. In our runs, a reader who had followed the drafts scored the book 8.6; fresh readers given the same text scored it 6.6. If you can start subagents, hand the review to a new one briefed only with the text, the intended reader and these instructions. Never score a draft you helped write in the same conversation; if you have to, say so next to the score.
2. **Read all of it.** No skimming, no sampling. If you have not read the whole draft, say the score is a judgment from what you read, not a measurement.
3. **A calibrated scale.** Score out of 10 against published work of the same kind that the intended reader actually buys or reads, not against other drafts. Say what the numbers mean: 5 = forgettable published work, 7 = solid, 8 = very good, would recommend, 9 = among the best of its kind this year. Use one decimal.
4. **Know the noise.** Two honest reads of the same text will differ by a few tenths. Treat a change under about 0.3 as flat, and say so instead of celebrating it.
5. **No inflation.** A new draft is not automatically better. If the score did not move, say it did not move, and why.
6. **Find what is missing, not only what is wrong.** Polish (a slow chapter tightened, a better line, a slip fixed) improves the reading experience but rarely moves the overall verdict. Step changes come from structure: who the book is about, the one thread, a real dilemma, a turn the reader did not see coming. Always say which kind of change you are proposing.

## What to check, in order

1. **The promise.** Do the title, subtitle, cover, description and first page promise what the book actually is, to the reader it is for? A mismatch (a thriller title on a quiet moral drama, a how-to headline on an opinion piece) lowers every reader's verdict for reasons that have nothing to do with the text. Fix the packaging before the chapters.
2. **The opening.** Does it start with people the reader can care about, before the premise, the rules or the machinery? By page ten (or the first screen of an article), is it clear what the author is trying to say and what is at stake?
3. **The one thread.** Can a reader name the main thread in one sentence? Is it on the page through the middle, with a turn every two or three chapters, or does it vanish for long stretches?
4. **Stories first, then messages.** List every place where a character, the narrator or the author states the lesson outright. Usually the fix is to cut the statement and let the scene end on what happens. Readers like to draw their own conclusions. For non-fiction, the same test applies: does an example, case or scene come before the principle?
5. **Characters change through action.** For each main character (or, in non-fiction, the author's own argument): what do they believe at the start, what at the end, and where is the turn shown in a scene rather than told in summary?
6. **Inner conflict and surprise.** Does each main character want two things they cannot both have? Is there at least one real reversal in the middle?
7. **The middle.** Where would a reader lose the thread? Flag runs of chapters away from the main characters, and runs of speeches, debates, lists or lectures in place of scenes.
8. **Voice.** Do the characters sound like different people, or all like the narrator? List repeated phrases and verbal tics worth cutting.
9. **Slips.** Contradictions, continuity breaks (names, ages, dates, who knows what), confusing time jumps, unclear references. Quote the line and give the chapter or page.

## Report format

1. The score, one decimal, and whether it is a full read or a judgment.
2. Three to five sentences: what earns the score and what holds it back.
3. One-line verdicts: promise, opening, the one thread, character change, middle, ending, prose.
4. The two or three changes that would lift it most, concrete, with chapters named. Mark each as a step change or polish.
5. Slips, each with a short quote and its location.

Keep it under about 600 words. Lead with the outcome in plain sentences. Use only numbers you actually measured.

## Human readers outrank AI readers

- When the author passes on notes from a human reader, treat them as the strongest signal you have. Check each note against the text and say plainly where the reader is right.
- Do not defend the draft against a human reader's confusion. If it read wrong to them, it reads wrong.
- In our case, ten AI panels found sags, slips and broken promises, but one human reader was the first to say what was really missing: it was not clear what the author wanted to say, and the reader wanted to feel more for the characters. That note drove the biggest rewrite.
- After a big rewrite, the best test is a human reading the changed pages.

## AI reader panels and their cost

- A full panel of AI readers (see the `reader-panel` skill in this repository) is expensive: every reader reads every word, and one A/B comparison of a novel can mean sixty or more whole-book reads. Do not start one without the author's agreement and a rough idea of the cost. One careful fresh read is often enough.
- Panels are good at telling you who the book is for, why one group is disappointed, where readers get bored, and whether they would buy after the sample. They are weak at telling you what is missing.
- Report the reading-experience measures (would buy, would finish, where they got bored) beside the score, and explain when they disagree.

## Feedback from other AI tools

Authors often paste reviews from other AI tools. Check every claim against the current file before acting on it: such reviews often work from an older copy, report errors that are not in the text, and grade on a softer scale. Give a verdict per point (right, partly right, wrong), and take ideas more readily than replacement prose.

## Applying fixes

- Small slips and stated morals: fix them, they are cheap.
- Anything that changes the page count: flag it. A paperback cover's spine, the ebook file and any translation must be rebuilt to match.
- Bigger structural changes: propose them with the reason, and let the author choose.
- After the last edit, read the whole draft once more before calling it final.
