# The signs, with dates and weight

As of December 2026. Adapted from Wikipedia's "Signs of AI writing" (CC BY-SA 4.0) and the studies listed in `evidence.md`.

1. [Leftovers](#1-leftovers)
2. [Style signs the scanner finds](#2-style-signs-the-scanner-finds)
3. [Style signs to read for](#3-style-signs-to-read-for)
4. [Overused words by period](#4-overused-words-by-period)
5. [Habits of each chatbot](#5-habits-of-each-chatbot)
6. [Emails and messages](#6-emails-and-messages)
7. [Weak and outdated signs](#7-weak-and-outdated-signs)
8. [Things that aren't signs](#8-things-that-arent-signs)
9. [What people do more](#9-what-people-do-more)

## 1. Leftovers

These get into a text when someone copies from a chatbot without checking.

| Leftover | What to look for |
|---|---|
| ChatGPT codes | `contentReference[oaicite:0]`, `oai_citation`, `turn0search0`, `attributableIndex`, source names with a number stuck on ("Wikipedia+1") |
| Gemini codes | `[cite: 1]`, `[span_1](start_span)` |
| Grok codes | `grok_card`, `grok_render_citation_card_json` |
| DeepSeek codes | `【85†L261-269】` |
| Perplexity codes | `[attached_file:1]`, `[web:1]`, `ppl-ai-file-upload` |
| Document wrapper, chatbot unknown | `:::writing{variant="document" id="68427"}` |
| Tracking tags in links | `utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com` |
| The chatbot talking to its user | "Certainly!", "I hope this helps", "Would you like me to…", "Here is a revised version" |
| Unfilled blanks | `[Your Name]`, `INSERT_SOURCE_URL`, `2025-XX-XX`, links to `example.com/source1` |
| Notes to the editor | "Delete this section before submission", "Add if available with citation", often in hidden comments |
| Invented references | Article links (DOIs) that open an unrelated paper, invalid book numbers (ISBNs), links that never existed or only reach a home page |
| Old disclaimers | "As of my last knowledge update", "As an AI language model" (mostly 2022 to 2024) |
| Raw Markdown | `**bold**`, `## Heading` on a page that doesn't use them |
| Word file made by a program | File > Info names "python-docx" as the author |

Limits:

- A citation code or pasted reply shows that the passage around it was copied out of a chatbot. The chatbot may have written it or only edited it.
- A tracking tag only shows that the link passed through a chatbot. In a small test in December 2026, ChatGPT also tagged links that the user had pasted in, 15 times out of 15. The writer may only have had the text checked or reformatted.
- Raw Markdown counts only where it doesn't belong. GitHub, Reddit and many note apps use it.
- "Let me know if you'd like…" and `[Name]` are normal in emails and templates that people write.
- ChatGPT's Word downloads often name "python-docx", according to a user on OpenAI's forum. So do files from other programs, so it is only a reason to ask how the file was made. The creation date such files show, 23 December 2013, is just the program's default.
- One bad reference can be a human slip. Several in one text are a strong sign.

## 2. Style signs the scanner finds

"People" is the share of 1,647 passages, all written before ChatGPT and about 350 words long, that showed the sign at least once. "GPT-4o" is the same for 444 passages from 2024. The last column is common sense rather than research.

| Sign | Example (invented) | Typical | People | GPT-4o | Who else writes like this |
|---|---|---|---|---|---|
| Defining by contrast | "It isn't a phone. It's a lifestyle." | 2024 on | 3%, but 17% of college essays and 14% of news | 36% | essayists, speakers |
| Announcing importance | "This matters because deadlines are tight." | 2026 | 0.2% | 0.5% | teachers, campaigners |
| Closing "-ing" comment | "The bridge opened in 1932, underscoring the city's growth." | 2023 on | 0.6%, but 7% of academic text | 21% | academics |
| Benefit with no catch | "Faster, without sacrificing quality." | 2025 on | 0.1% | 2% | advertisers |
| Vague link | "He was connected with the city's theater scene." | 2026 | 2%, but 7% of academic text | 7% | scientists, for whom "associated with" has an exact meaning |
| Describing the source instead of the fact | "A 2019 profile identified her as the club's treasurer." | 2026 on | 0.4% | 0% | archivists, court reporters |
| Cautious disclaimer | "The date should be treated as an estimate rather than a record." | mid-2026 on | 0% | 0.2% | lawyers, auditors |
| Listing who covered it | "His work has been featured in regional and trade publications." | mid-2025 to mid-2026 | 0.1% | 0.2% | publicists |
| Vague authority | "Experts agree the design was ahead of its time." | 2023 on | 0.9%, but 11% of short news stories | 2% | reporters |
| Stock section | "Despite these challenges, the festival continues to grow." | 2023 on | 0% | 1% | writers of annual reports |
| Big claim about significance | "a pivotal moment", "a testament to" | 2023 to 2025 | 0.7% | 20% | obituary and grant writers |
| Avoiding "is" and "has" | "The hall serves as a venue", "boasts" | 2023 to 2024 | 1% | 8% | estate agents |
| Brochure tone | "nestled", "vibrant", "in the heart of" | 2023 to 2025 | 1.5%, but 7% of college essays | 30% | travel and marketing writers |
| Two or more overused words of one period | see part 4 | varies | 1.7% | 56% | |
| Even rhythm | every sentence runs to about the same length | weak today | 5%, but 35% of short news stories and 15% of academic text | 36% | reporters, academics |

What the published studies add ("157 times" means 157 times as often as human writers):

- **Contrast:** "not simply" 157 times in GPT-6 Astra, "rather than merely" 160 times in Claude Opus 5 (Graphite, 2026). On web pages it rose from 0.87 to 2.36 uses per 10,000 words between 2023 and 2026 (Pew).
- **Importance:** "matters because" 357 times in GPT-6 Astra, "this matters" 116 times in Claude Opus 5.5 (Graphite).
- **"-ing" clauses:** 2 to 5 times in models from 2024 (Carnegie Mellon). Wikipedia has an example from July 2026.
- **No catch:** "without sacrificing" 4 to 8 times in all three big chatbots (Graphite).
- **Disclaimers:** almost unheard of in AI text before mid-2026, so in an older text they point away from AI (Wikipedia).
- **Describing the source:** strongest when the fact is trivial (Wikipedia).

Large multiples can mislead. "Is genuinely" appeared 1,021 times in 10,000 Claude articles against four times in 10,000 human ones, yet at least 89% of the Claude articles never used it.

## 3. Style signs to read for

| Sign | What to look for | Evidence |
|---|---|---|
| Generic content | The subject sounds grander and vaguer at once. Swap the name and the text still works. | Wikipedia's explanation of the whole list: chatbots pick likely wording, so rare facts give way to common phrases |
| Nobody in the text | No quotes, asides or first-hand detail | The Economist, 2026: chatbots don't quote experts and hardly use parentheses |
| Heavy nouns | "The implementation of the policy" where a person would say "started the policy" | Carnegie Mellon: 1.5 to 2 times. The Economist found it again in 2026, most of all in Gemini and Claude. |
| Equal paragraphs | Three or more in a row of the same length | A tip from one commentator (Press Gazette) |
| Groups of three | "Fast, simple and reliable" again and again | The Economist: more in ChatGPT and Claude. A single one means nothing: 32% of human passages have one. |
| Clumsy importance | "Its founding represented a significant step", "part of a wider conversation" | Wikipedia. The scanner knows only the commonest wordings. |
| Style jump | Tone, vocabulary or spelling changes partway | Wikipedia |

On Wikipedia itself, the most common signs in new AI text as of December 2026 are raw Markdown, AI-written edit summaries, cautious disclaimers, vague links, sentences about how a source identifies someone, and chatbot notes in hidden comments.

## 4. Overused words by period

Check a word against the date of the text. Take the lists literally: overuse of one word says nothing about its synonyms.

| Period | Words on Wikipedia's list |
|---|---|
| 2023 to mid-2024 (GPT-4) | additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, interplay, intricate, key, landscape, meticulously, pivotal, tapestry, testament, underscore, valuable, vibrant |
| Mid-2024 to mid-2025 (GPT-4o) | align with, bolstered, crucial, emphasizing, enduring, enhance, fostering, highlighting, pivotal, showcasing, underscore, vibrant |
| Mid-2025 to mid-2026 (GPT-5) | emphasizing, enhance, highlighting, showcasing |
| Mid-2026 on (GPT-6) | challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally |

The last row is the least certain, because Wikipedia marks its source as possibly unreliable. Graphite supports "dependable" (59 times) and "practical" (26 times) in GPT-6 Astra. "Leverage" is doubtful.

Graphite's counts from 2026 add these, by chatbot. The number says how many times as often as human writers it used them.

| Chatbot | Words and phrases |
|---|---|
| ChatGPT (GPT-6 Astra) | another dimension (117), together these (95), dependable (59), practical (26), meaningful (13) |
| Claude (Opus 5 and 5.5) | looking ahead (33 to 40), what comes next (24 to 28), adds another layer (27), deliberate (26), dependable (23), steady (6 to 11), thoughtful (9), genuinely |
| Gemini (3.1 Pro) | ultimately this (78), furthermore (43), absolutely essential (32), instead it is (29), profound (25), immense (22), remarkably (19), incredibly (18) |

The scanner counts two or more different words from one row as one kind of sign. "Delve" began to fall in early 2024, soon after people named it as a sign.

## 5. Habits of each chatbot

About 65% of the patterns Graphite found belonged to a single model family, and each new version changed some. Use this as a hint about which tool, never as proof.

| Chatbot | Overused in 2026 | Also typical |
|---|---|---|
| ChatGPT (GPT-6 Astra) | "not simply", "rather than", "matters because", "dependable" | Hedges more than Claude ("may provide", "not necessarily"). Uses em dashes at about one-eighth of the human rate. |
| Claude (Opus 5 and 5.5) | "this matters", "what comes next", "rather than simply", "steady" | Opus 5 wrote extremes such as "every single" far more often than ChatGPT. Em dashes fell 99% from Opus 5 to 5.5. |
| Gemini (3.1 Pro) | "furthermore", "incredibly", "is not just" | Few contractions, almost no em dashes |
| Grok | "causal", "empirical", "correlate", "underscore" | From Wikipedia, which gives no rates |

## 6. Emails and messages

From Wikipedia's list for its own discussion pages, so only a rough guide elsewhere:

- letter-style openings such as "I hope this message finds you well"
- "I understand your concern…", "I respectfully request…"
- an apology for any trouble the writer "may have" caused, without saying what happened
- demanding "concrete examples" instead of answering
- a message split into titled sections

People wrote formal letters this way long before chatbots. The same wording means more in a quick chat than in a formal complaint or a job application.

## 7. Weak and outdated signs

| Sign | Why it's weak now |
|---|---|
| Em dashes | Wikipedia dates the habit from 2022 to September 2026. Two 2026 studies found ChatGPT using fewer than people do. Plenty of human writers love them. |
| "Delve", "tapestry" | Both fading in 2026 (The Economist) |
| "Serves as", "boasts" | Strong in 2023. Wikipedia marks its examples as outdated. |
| "A pivotal moment", "a testament to" | Marked as outdated too, though older AI text is full of them |
| "Nestled", "vibrant" | Mostly 2023 to 2025 |
| "In conclusion" endings, swapping synonyms to avoid repetition | Mostly older models |
| Curly quotes | Word, macOS and iOS add them automatically |
| Title Case headings, bold phrases, emoji bullets | Common in AI text, and in slides, readme files and sales pages |
| "Additionally", "notably", "not only … but" | Normal in essays. Gemini 3.1 Pro still overuses "additionally" and "furthermore". |

## 8. Things that aren't signs

Wikipedia lists these as useless: perfect grammar, formal or academic style, bland prose, a mix of casual and formal language, missing sources, and correct formatting.

## 9. What people do more

- first person, and speaking directly to the reader
- loose qualifiers such as "pretty" and "sort of", or "very" and "perhaps"
- small stories and personal details, such as family or favorites
- exclamation marks and asides in parentheses
- plain verbs ("used" for "utilized"), simple "is" and "has", firm claims such as "was the first"

All of these can be faked, and people are easily fooled by them. In six experiments with 4,600 people, readers trusted first-person words, contractions and family topics, and could not pick out the AI-written profiles.

Facts outside the text are harder to fake: when it was published, earlier drafts, and whether the writer can explain the choices in it.
