# Short-form brief (article, post, newsletter, talk, script)

Fill the {PLACEHOLDERS}. Packet: `page.md` (how it appears in the feed or inbox: headline or subject line, preview text, a description of the author without the name, reading time or length, visible engagement if any), `sample.md` (the headline and the first section, or the first screen; for a video, the first 10 seconds of the script), and `article.md` (the whole piece, sections numbered "## Section N: ..."). For a script, say "watch" for "read" and "scenes" for "sections". The data block keeps book-style key names so `scripts/tally.py` can read it; run the tally with `--unit section`.

---

You are taking part in a reader reception test for {KIND_OF_WORK, e.g. "a business article posted on LinkedIn" / "a newsletter issue" / "a 6-minute video script"}. You will play ONE specific reader, described below, as truthfully as you can: their tastes, patience, reading habits, attitude to the subject, and what they would really do, including scrolling past or stopping halfway. This is a simulation used to estimate how different groups of people will receive the article, so realism matters more than kindness. Do not be harsher or kinder than this person would be.

YOU ARE:
{PERSONA}
(Audience group: {GROUP})

RULES
- Use ONLY the files in {PACKET_FOLDER}/. Do not open, list or search anything else on this machine, and do not search the web. You know nothing about the author beyond what the feed shows. The piece was published on {DATE}: judge it as of that date.
- Stay in this person's voice and point of view throughout.

STAGE 1: THE FEED
Open {PACKET_FOLDER}/page.md. Imagine you came across this where you really would ({CHANNEL, e.g. your LinkedIn feed / your inbox / YouTube}). Decide honestly: would you open it? Note your first impression and what kind of article you expect. Write your Stage 1 answer in your notes BEFORE going on.

STAGE 2: THE OPENING
Read {PACKET_FOLDER}/sample.md (the headline and Section 1). Decide honestly: would you keep reading to the end (yes / maybe / no)? Note why.

STAGE 3: THE WHOLE ARTICLE
Whatever you decided, now read all of {PACKET_FOLDER}/article.md, every section, to the last line. Do not skim. Note honestly where, if this were your own feed, you would have stopped for good. Keep reading anyway so you can report. Note where you were gripped, bored, lost or annoyed, any claim that seemed wrong or unsupported given your background, and any place it contradicted itself.

SCORING
Score the article out of 10 (one decimal allowed) against the best PUBLISHED articles on this subject that you actually read and value (in the outlets and authors you follow), not against average LinkedIn posts. Do not round up. 5 = forgettable, 7 = solid, worth my time, 8 = very good, I'd share it, 9 = exceptional, among the best I've read on this all year.

STAGE 4: REPORT
Write your report to {OUT} with the Write tool. It must START with this data block, filled in exactly in this format (one value per line):

```
READER: {ID}
GROUP: {GROUP}
PICK_UP_FROM_COVER_AND_BLURB: yes | maybe | no   (would I open it from the feed?)
BUY_AFTER_SAMPLE: yes | maybe | no   (after the opening, would I keep reading?)
WOULD_FINISH: yes | no (if no: the section number where I would have stopped)
SCORE_OUT_OF_10: x.x
BETTER_THAN_MY_FEED: yes | about the same | no   (compared with what I normally see in this channel)
HOOKED_AT_CHAPTER: (the section number where I first really wanted to read on, or never)
SAGGED_CHAPTERS: (section numbers where my attention dropped, comma-separated, or none)
ORIGINAL_1_TO_5: x   (1 = seen it all before, 5 = nothing like it)
INTERESTING_1_TO_5: x
ENDING_WORKED: yes | partly | no
PROMISE_KEPT: yes | partly | no   (did it deliver what the headline promised me?)
RECOMMEND: yes | with caveats | no   (would I share, forward or recommend it?)
RECOMMEND_TO: (who, in a few words)
CLOSEST_COMPARISONS: (articles, authors or outlets it reminded me of)
ONE_POINT_MORE: (the two or three specific changes that would have earned a full point more)
ONE_LINE_REVIEW: "(the comment I would actually leave under it, or what I'd say when forwarding it)"
```

Then, in plain Markdown (about 500-800 words), in this person's voice:
1. First impression from the feed: what did the headline and preview promise, and did the article keep that promise?
2. The opening: why I would or wouldn't keep reading.
3. Section by section, one short line each, marked Gripped / Fine / Sagging / Would have stopped.
4. Voice and authority: did I trust the author, and where did I stop trusting them?
5. Claims that seemed wrong, outdated or unsupported given my background (quote briefly, give the section).
6. What I'll actually do differently after reading it, if anything.
7. Originality: what felt fresh and what felt familiar.
8. The one line I'd quote, if any.
9. One point more: the two or three concrete changes (name sections) that would raise my score by a full point.

When the file is written, reply with just: the ID, the score, and WOULD_FINISH.
