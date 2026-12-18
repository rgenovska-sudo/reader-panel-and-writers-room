---
name: translation-check
description: Translate and check a book, article or script with AI so a native reader can enjoy it: rewrite-first by scene, glossary, separate meaning check, cold native-editor read, blind A/B with a real reader, honest limits.
---

# Translation check

An AI can translate a whole book in an afternoon. The result is usually correct word by word and still tiring to read, because the sentences think in the source language. A native reader notices on the first page. This skill is a method for finding and fixing that before anyone you care about reads it.

It works for any language pair and any kind of text: novel, memoir, non-fiction, article, newsletter, script, course. Where this file says "book" and "chapter", read "piece" and "section".

What it is good at:
- finding sentences that are literal copies of the source's phrasing (calques), which is the main fault of AI translation,
- finding lines where the meaning drifted or flipped,
- keeping names and key terms the same from page one to the end,
- catching grammar slips (gender, case, aspect, agreement) and mechanical faults (repeated sentences, leftovers in the source language, blank pages in the PDF),
- giving a number you can track between passes, with a known meaning.

What it is not: a certified translation, a human native editor, or proof that the jokes still land. See "Honest limits" at the end, and repeat them whenever you report a score.

## Label everything simulated

The editor in this method is an AI playing a native editor. Every report and score says "AI editor (simulated), not a person". Don't call it "proofread by a native speaker".

## Where this came from

We translated a 185-page novel from English into Bulgarian for a reader who reads only Bulgarian. The translation looked clean. Then a fresh AI editor, who had not seen the translation being made and never saw the English, read the Bulgarian cold as a native editor would. It scored the text 6 out of 10 and left 301 notes. In round numbers:
- about 130 were literal phrases carried over from English: grammatical, but no native writer would put it that way,
- about a dozen were sentences whose meaning was unclear, and two said the opposite of the original,
- one key term, repeated through the second half of the book, was a word-for-word copy that meant nothing in the target language,
- a handful were hard grammar errors (wrong gender pronoun for a feminine noun, wrong verb aspect), one sentence printed twice, and a few inconsistencies (the same object called two different things).

Names, by contrast, were spelled consistently throughout, because they had been fixed in a glossary before translating. Every note was checked against the English before it was applied; most were right, a few were not. A second-pass hunt on another book a few days earlier found the same kind of fault. The editor's own advice at the end: one more pass hunting only literal phrases would take it to about 8.

That is the shape of the problem this skill is built around. And the lesson that came after it: even with all 301 notes applied, the one reader who mattered, a native speaker reading for pleasure, still found it hard going. Patching lines cannot remove a fault that is in every sentence. The English sentence shape was the fault, and it came from translating sentence by sentence.

So this skill now starts one step earlier, with how the translation is written, and treats checking as what it is: a way to find slips in a translation that is already natural, not a way to make an unnatural one natural.

## Rule 0: write it as a native writer would, then check the meaning

Don't translate sentence by sentence and fix later. For each chapter:

1. **Read the whole chapter in the source for meaning first.** Who wants what, what the reader should feel, what is a joke, what is a hint.
2. **Write the target text scene by scene,** the way a native novelist (or columnist, or speechwriter) would tell that scene. Use the target language's word order. Split, merge and reorder sentences freely. Replace literal images with the target language's own idiom (English "with a straight face" is not translated word for word into Bulgarian; it becomes „без да му трепне окото“). Keep each character's voice: a child stays a child, slang stays slang.
3. **Keep the glossary** (rule 1) and any lines a reader has already approved, word for word.
4. **Then, as a separate step, check meaning against the source, line by line** (rule 3). Free writing drifts in a typical way: qualifiers get dropped and verbs get flattened ("could barely bring herself to say it" turns into plain "said it"; "was allowed to look" turns into "looked"). In our one-chapter test this check found two such slips, both fixed. The author, a native speaker, read the old and the rewritten chapter side by side and called the rewrite "much better" at once; that one chapter did more than the 301 patches.
5. **Finally, one read for leftover source-language sentence shapes** (rule 5), and one read aloud (rule 9).

**Pilot before the book.** Do one chapter this way and give it to a real native reader blind, side by side with the old version, labelled only A and B (see step 13). Only then redo the book. A whole-book rewrite is several full reads, so the pilot is also the cheap way to find out whether it's worth it.

This is close to what published research and other open translation skills found: a separate step that rewrites the draft as natural prose clearly improves long translations (Briakou et al., "Translating Step-by-Step", WMT 2024), AI literary translations come out more literal than human ones (Zhang et al., 2024), and the best open literary-translation skill we found works by scene from a short voice brief, reads once against the source and once aloud (github.com/deprav1/literary-translation-skills).

## The rules that make it work

### 1. Glossary before the first sentence

Before translating anything, write a glossary: every person and place, invented terms, titles, recurring phrases, how characters address each other (formal or informal "you"), and any rule for a character whose gender must stay hidden. Translate chunk by chunk with the glossary in every prompt. Update the glossary whenever you change a term, and change it everywhere in one go.

A glossary entry for a key term is not done until a native ear would accept it. "Correct" and "means something to a reader" are different tests; the dead term in our run passed the first and failed the second for half a book.

### 2. The editor is new every round, and reads only the translation

Start the native editor as a brand-new agent with no history. Give it only the translated text and its brief. Do not give it the source, the glossary's reasons, earlier notes, or a list of what was fixed. Tell it it knows nothing about the author or earlier versions, and not to open other files or search the web.

Why only the translation: the real reader won't have the source either. An editor who can see the source reads through the translation to the original and forgives a sentence because it "knows what was meant". An editor who can't see it trips where a reader trips.

Why new every round: an editor who has seen the last version scores the improvement, not the text. In our reader panels on the same novel, one reader who kept seeing new versions climbed to 8.6 while brand-new readers gave the same text 6.6.

### 3. A second checker compares against the source

The cold editor cannot see meaning errors that read smoothly. So run a separate fidelity check, also a fresh agent, that sees source and translation side by side, chapter by chapter, and reports only:
- meaning changed, reversed, or lost (negations, who did what to whom, tense and time),
- anything left out or added,
- numbers, dates, names and quoted rules that differ from the source,
- register slips (formal and informal mixed up, a child sounding like a lawyer).

It does not comment on style. Keeping the two jobs apart keeps each one sharp.

### 4. Check every note before you apply it

An AI editor is confident and sometimes wrong. Before applying a note, open the source sentence and ask two questions: does the rewrite keep the meaning? does it keep the voice (humour, rhythm, the character's way of talking)? Apply, adapt, or reject, and keep a one-line reason for rejections. Never apply a batch of notes blind; the "improvement" that smooths a joke into nothing is the typical failure.

### 5. Then hunt literal phrases on their own

Calques are systematic: if the editor found 130, there are more. Run one more pass, a fresh agent again, with a single brief and nothing else in it: find every sentence that would make sense if translated word for word back into the source language, and rewrite it the way a native writer would. One job per pass finds more than a long checklist.

### 6. Run the mechanical checks every time

Readers skim past some faults; a script doesn't. Run `scripts/check_translation.py` (below) on the final text and PDF:
- sentences printed twice (some repetitions are deliberate echoes; check each),
- glossary terms: banned variants present, approved term missing where the source has it,
- words in another script (names kept on purpose, or leftovers?),
- every page of the PDF has text, and no font is missing letters.

The blank-page check exists because a reader once got a PDF that was blank after page 12. Look at the first pages, a middle page and the last page yourself too.

### 7. Score against published translations, and know the wobble

Ask the cold editor for a score from 1 to 10 against published books translated into that language that a native reader would buy, with the scale in words:
- 4 = reads as a translation on every page; a native reader gives up,
- 6 = correct, but the source language shows through often; tiring,
- 8 = reads like a good published translation; occasional stiff line,
- 9 = you would not know it was translated.

Two fresh editors on the same text will differ by a few tenths. Treat a change under about half a point as noise. The counts are steadier than the score: "notes per chapter" and "hard errors" falling from one pass to the next mean more than 6.5 versus 6.8.

### 8. A voice brief for every character, before chapter one

Before the first chapter, write one short entry per speaking character: how they talk (short or long sentences, slang, formal, dry, warm), their age and background as it shows in speech, which particles or swear words they would and would never use, who says ти or Вие (or the equivalent) to whom, and any lines or phrases that must recur word for word through the book (a motto, a rule, a running joke). Put the voice brief in every prompt with the glossary. Without it, every character drifts towards the same polite, even voice, and that is one of the first things a native reader feels.

### 9. Read it aloud

After the rewrite, read each chapter as speech: aloud, or have a fresh agent read it as if performing it for an audiobook. Rewrite anything a person would stumble over saying: tongue-twisting clusters, a sentence that runs out of breath, three of the same ending in a row, dialogue no one would say out loud. Prose that is easy to say is easy to read.

### 10. Keep a decisions log

Keep one running file of every choice made along the way that isn't a name: how a recurring image was rendered, which idiom replaced which English one, a tense used for a flashback, how a made-up word is written, why a note was rejected. Give it to every later chapter. A choice made in chapter 3 has to be the same in chapter 30, and with fresh agents per chapter only the log carries it. When the reader marks something, it goes into the log or the language sheet the same day.

### 11. Note source problems, don't smooth them

When a passage is unclear, contradictory or weak in the original, the translator should not quietly invent a clearer version. Write it on a "source problems" list (chapter, quote, what is unclear) and translate it as written, or flag the choice made. A translation cannot fix an unclear source; smoothing it hides a problem the author needs to see, and it makes the translation drift from the original in ways no one decided. Give the list to the author.

## Step by step

1. **Freeze the source.** Translate from one fixed file. If the source changes later, record what changed and re-translate only those passages.
2. **Glossary and language sheet** (rule 1, "Language sheet"). Include who the reader is and how they will read it (phone, print, PDF).
3. **Voice brief** (rule 8), and start the **decisions log** (rule 10) and the **source problems list** (rule 11).
4. **Translate rewrite-first** (rule 0), a chapter at a time, with the glossary, language sheet, voice brief and decisions log in every prompt. Keep each chapter in its own file so fixes stay local. Pilot one chapter with a real reader before doing the rest.
5. **Checkpoint after the first few chapters.** Stop after three or four chapters. Run the fidelity check and the read-aloud on them, let the real reader read them, and put every lesson into the language sheet, voice brief and log before translating the rest. Fixing a habit here costs a few chapters; fixing it after the whole book costs the whole book.
6. **Mechanical checks** (rule 6) on the first build.
7. **Cold native-editor read** (rule 2), brief below. For a long book, one editor per block of chapters is fine, as long as each is fresh and gets the same brief.
8. **Fidelity check against the source** (rule 3), brief below.
9. **Apply notes after checking each one** (rule 4). Fix glossary-level changes everywhere at once.
10. **Literal-phrase hunt** (rule 5), brief below, and **read-aloud pass** (rule 9).
11. **Rebuild and re-run the mechanical checks.**
12. **Optional: a new cold editor** to see whether the score and the counts moved. Only if the reader matters enough to pay for another full read.
13. **Blind test with a real reader.** Put two versions of the same chapter side by side in one PDF, labelled only A and B, in random order, with nothing saying which is new. Ask two separate questions, because they test two different things: (1) which version is easier to read, and where did you stumble? (that is the translation); (2) do you understand what is happening, and do you want to keep reading? (that is the writing itself, which no translation can fix). One native reader who reads for pleasure tells you more than another AI score.
14. **Report** with the honest limits attached, and hand the author the source problems list.

## Briefs

Copy these. Fill in the brackets. Give each to a fresh agent with nothing else but the text.

### Cold native editor

> You are an experienced literary editor whose first language is [target language]. You edit [kind of text] for a [country] publisher. You have not seen this text before and you know nothing about the author or how it was made. Do not open other files or search the web.
>
> Read the whole text as a native reader would. Mark every place where you, as a native reader, would stumble: a phrase no native writer would use, a sentence you have to read twice, a word that is wrong in this context, grammar (gender, case, aspect, agreement), register that doesn't fit the speaker, inconsistent names or terms, anything printed twice.
>
> Format, one line per note: `chapter | exact quote | problem | suggested rewrite`. Quote exactly, so the line can be found by search.
>
> At the end: (1) the terms or phrases that are wrong every time they appear, (2) hard errors (grammar or meaning) separated from style, (3) the worst and cleanest chapters, (4) a score from 1 to 10 against published translated books in [target language] that a reader would buy (4 = reads as a translation on every page; 6 = correct but the source language shows through often; 8 = reads like a good published translation; 9 = you would not know). Do not round up. (5) The one pass you would run next.

### Fidelity check

> You compare a translation with its source. Source language: [ ]. Target: [ ]. You see both, chapter by chapter. Report only: meaning changed, reversed or lost; anything omitted or added; numbers, dates, names or quoted rules that differ; register slips. Do not comment on style or word choice when the meaning is intact.
>
> Format: `chapter | source quote | translation quote | what changed | fix`. End with a count per chapter.

### Literal-phrase hunt

> You are a native [target language] editor. Find every sentence in this text that would make sense if translated word for word back into [source language]: phrasing, word order, idioms or constructions that copy [source language] instead of the way a native writer would say it. Rewrite each one naturally, keeping its meaning and tone. Nothing else: no other kind of note.
>
> Format: `chapter | exact quote | rewrite`.

## Language sheet

Every target language has its own ways of showing that a text was translated. Before the rewrite, write a short sheet for the target language and put it in every translation and editing prompt, next to the glossary. Add the real reader's marks to it as house rules as they come in: they are the most valuable lines on it.

### Worked example: English to Bulgarian

- **Drop the subject pronouns English repeats.** The verb ending already says who: „Влезе и седна“, not „Тя влезе и тя седна“. Repeated той/тя is the most common give-away.
- **Choose aorist or imperfect, and the verb's aspect, on purpose.** A finished action in the story is aorist and perfective („отвори вратата“); a background state or habit is imperfect („всяка сутрин отваряше“). English past simple hides the difference; the translation must not.
- **Renarrated mood for what was only heard** („бил казал“, „щяла да дойде“), when a character passes on something they didn't witness. Use it sparingly in narration; it can sound like folk tale or gossip.
- **Short possessives:** „майка ѝ“, „колата му“, „взе си чантата“, not „нейната майка“, „неговата кола“. Write ѝ with its accent (standard spelling since 2012), never й.
- **Verbs instead of stacks of -не nouns:** „решиха да затворят“, not „взеха решение за затварянето на“.
- **No English passives:** use a се-form or an active verb („вратата се отвори“, „казаха ѝ“), not „беше ѝ казано“, „бе направено от“.
- **Full and short article:** subject takes -ът/-ят, everything else -а/-я („Лекарят чу“, but „чу лекаря“). A frequent machine slip.
- **Double negation is correct:** „никой нищо не каза“.
- **Dialogue with a dash** (—) at the start of the line, not English quotation marks. Quotes inside the text use „ “.
- **Spoken particles and diminutives** where the character would use them: нали, де, бе, пък, ма; „чашка“, „минутка“. They are what makes dialogue sound alive, but match them to the character: бе is rough, a judge doesn't say it.
- **ти or Вие, chosen per relationship,** fixed in the glossary and changed only when the relationship changes in the story.
- **Bulgarian idioms for English ones,** never the English image word for word: „без да му трепне окото“ (with a straight face), „жълти стотинки“ (pocket change), „има пръст в“ (had a hand in).
- **Numbers and time:** decimal comma (3,5), space for thousands (10 000), 24-hour clock (19:30), currency written out in prose („двайсет евро“).

For another language, keep the same headings: pronouns, tense and aspect, possessives, nominal style, passives, articles or cases, dialogue punctuation, spoken particles, formal address, idioms, numbers.

## The script

`scripts/check_translation.py` needs only Python 3 (and poppler's `pdftotext`/`pdfinfo` for the PDF check). If the skill was saved without its script, ask Claude to do the same checks by search: repeated sentences, glossary terms, words in the wrong script, pages with no text.

```
python3 check_translation.py translation.md --target-script cyrillic --pdf book.pdf \
        --glossary glossary.tsv --source source.md
```

Glossary file, tab-separated: `source term`, `approved translation`, optional `banned;variants`. A line like `the Council<TAB>Съветът<TAB>Комитетът;Съвещанието` flags the rejected wordings wherever they survive.

## How much it costs

The expensive steps are full reads: the rewrite, the cold editor, the fidelity check, the literal-phrase hunt, and any second cold read. Each is roughly one or two full reads of the book by a model. Translation plus one round of all three checks is about five full reads. Say the cost before starting, pilot one chapter first, stop at the checkpoint (step 5), and skip step 12 unless the result matters.

## Honest limits

Say these every time you report a score.
- **The editor is simulated.** A model playing a native editor is not a native editor. It is good at calques and grammar, and less reliable on what sounds current, regional or funny.
- **Same family, same blind spots.** If the same kind of model translated and checked, it can miss its own habits. A different model for the checking helps; a human helps more.
- **Humour, rhythm and voice are the hardest to check.** The method finds broken sentences. It cannot prove a joke still lands or a character still sounds like themselves. Have a real reader read the funniest and the most emotional chapter.
- **Scores wobble.** Under about half a point is noise. Report the counts alongside.
- **Not for legal, medical or official use.** Those need a certified human translator.
- **A translation cannot fix the original.** If the real reader doesn't follow the story or loses interest, that is usually the writing, not the translation; the source problems list and the reader's second question (step 13) keep the two apart.
- **Checking does not fix a literal translation.** If the text was translated sentence by sentence, notes and patches lift it a little; rewriting by scene (rule 0) is what changes how it reads.
- **Before publishing**, have at least one native human reader read it. This method gets a translation to "good enough to enjoy" faster and cheaper; it does not replace that reader.
