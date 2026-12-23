# How sure can anyone be?

As of December 2026.

1. [What this skill's scanner is worth](#1-what-this-skills-scanner-is-worth)
2. [Why the odds matter more than the signs](#2-why-the-odds-matter-more-than-the-signs)
3. [AI detectors](#3-ai-detectors)
4. [People](#4-people)
5. [Where the sources disagree](#5-where-the-sources-disagree)
6. [Why AI writes this way](#6-why-ai-writes-this-way)
7. [Sources](#7-sources)

## 1. What this skill's scanner is worth

Tested in December 2026 on public text collections. Thresholds were set on 456 human passages and checked on others it had never seen.

| Text | Passages | Showed 3 or more kinds of sign |
|---|---|---|
| Written by people before ChatGPT, about 350 words | 1,647 | 0.3% (5 passages) |
| GPT-4o, 2024 | 444 | 43% |
| Llama 3, 2024 | 444 | 12% |
| Claude Opus 5.6, Sonnet 5.6 and Haiku 5.5, December 2026 | 12 | none |

- One collection holds human and AI versions of the same texts, about 500 words each. There, 1 of 444 human passages reached three kinds, against 191 of 444 by GPT-4o. The script `tests/benchmark.py` at https://github.com/YunusS03/signs-of-ai-writing repeats this test.
- Longer texts collect signs by chance. Of human texts around 1,250 words, 2.3% reached three kinds, and around 4,200 words 22% did. Judge long texts section by section.
- The human passages cover news, academic papers, fiction, blogs, essays, reviews, Reddit, Wikipedia, old press releases and emails. The highest rate for three or more kinds was 1.4%, in college essays.
- Today's rate for people is probably higher. The passages predate chatbots, and people have picked up AI's words since. The set has no advertising copy and only short essays by English learners.
- Only Claude was tested among current models, with 12 texts.
- Among 2,201 human texts, none held a chatbot code. One TV script set off the check for a chatbot talking to its user ("What would you like me to bring you from the market?"), which is why the report marks such hits as possibly innocent.

## 2. Why the odds matter more than the signs

The chance that a flagged text was written by a person depends on how many people in that group use AI, and on how much of the AI text shows the signs.

`share of flagged texts written by people = (1 - AI) x human rate / ((1 - AI) x human rate + AI x hit rate)`

With the scanner's 0.3% human rate for three or more kinds:

| How much of the group's text is AI | AI text like GPT-4o's (43% flagged) | Newest models (5% flagged, a guess) |
|---|---|---|
| 2% | 25% of flagged texts are human | 75% |
| 10% | 6% | 35% |
| 30% | 2% | 12% |

So where few people use AI, even a cluster of signs often points at an innocent person. Signs also travel together: someone who writes press releases may show several, which makes the real risk higher.

Wikipedia's cleanup guide gets this wrong. It multiplies the human rates of three signs (20%, 15% and 25%), gets 0.75%, and calls that the chance that the text is human. It is only the share of human texts that would show all three.

## 3. AI detectors

They look far better in recent tests than in 2023. Always ask which tool and which version gave the score.

| Test | Result |
|---|---|
| OpenAI's own detector, 2023 | Caught 26% of AI text and wrongly flagged 9% of human text. Withdrawn that July. |
| Stanford, 2023 | Seven detectors wrongly flagged an average of 61% of essays by non-native English writers. |
| RAID benchmark, 2024 | Twelve detectors were easily fooled by deliberate tricks and by models they hadn't seen. |
| University of Chicago, 2025 | Pangram made almost no errors on medium and long passages. The free tool RoBERTa wrongly flagged roughly 30% to 78% of human text. |
| Brussels, 2026 | All four tools cleared the fully human texts. Three of them underestimated AI text. |

Epoch AI, July 2026, passages of about 500 words:

| | Pangram | GPTZero | Originality.ai |
|---|---|---|---|
| Human text wrongly flagged | 0 of 495 | 0 of 495 | 19 of 495 |
| AI text missed, simple prompt | 0 of 297 | 2 of 297 | 1 of 297 |
| AI text missed, copying a person's style | 30 of 297 (10%) | 32 of 297 (11%) | 53 of 297 (18%) |

How to read a score:

- "AI" from a top current tool on 50 words or more is fairly strong evidence. From an unnamed, free or old tool it's worth little.
- "Human" is weaker, because style-copying gets past every tool. Epoch didn't test text that someone had reworded by hand.
- Bias against non-native writers may depend on the language. A 2026 study of Czech essays found none, but nobody seems to have repeated the 2023 English test with current tools. Take extra care with people who learned English later.
- Wikipedia's editors almost never block anyone on detector results alone, and warn that false accusations drive newcomers away.

## 4. People

| Study | Who took part | Result |
|---|---|---|
| Jakesch et al., 2023 | 4,600 people judging personal profiles | Could not tell AI from human |
| Fiedler and Döpke, 2025 | Readers of German thesis excerpts | Recognized 57% of AI texts and 64% of human texts |
| Cheng et al., 2025 | Raters of healthcare-simulation articles | Low accuracy throughout |
| Russell et al., 2025 | Five people who often use AI to write | Majority vote wrong on 1 of 300 articles |

Experience with AI writing makes the difference. A 2026 study of Wikipedia editors and students (Morgenstern et al.) found that people often call a text AI because it doesn't fit its setting, and that their reasons contradict each other.

## 5. Where the sources disagree

| Question | Findings | Best reading |
|---|---|---|
| Does Claude overuse em dashes? | The Economist, July 2026: yes. Graphite, autumn 2026: Opus 5 is near the human rate and 5.5 uses almost none. | Don't rely on it |
| Are AI sentences long or short? | The Economist: long. Wikipedia: 8 to 20 words in GPT-6, from a doubtful source. | Length is a poor guide |
| Is even rhythm a sign? | Graphite: AI varies much less. This skill's test: true of GPT-4o, but human news and academic writing is just as even, and today's Claude is close to human. | Weak, and useless in those genres |
| More punctuation or less? | The Economist: fewer commas, semicolons and parentheses. Wikipedia: more commas and periods, marked "citation needed". | Trust the measured result |
| Narrow or wide vocabulary? | A 2025 survey of studies: narrower. Graphite: wider within each article. | Depends on the model and the measure |

## 6. Why AI writes this way

Chatbots pick the wording most likely to come next, so rare, specific facts give way to common, general phrases. Training on human ratings adds to it: in one study, people preferred versions of a text that contained the overused words (Juzek and Ward, 2025).

Known habits fade once they're famous. Graphite found that 11 well-known signs had weakened by 21% to 50%, while the three newest chatbots still had about 7,000 habits between them. People pick up the words too: "delve" rose in unscripted podcast speech after ChatGPT's release (Yakura et al.).

The same lists help people hide AI writing, so a text with no signs may still be AI.

## 7. Sources

Read on 23 December 2026. Wikipedia text is licensed CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/), and so is this skill. "Full" means read in full. The others were read as an abstract, a summary or search results.

Wikipedia:
- Signs of AI writing (full): https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing, version https://en.wikipedia.org/w/index.php?oldid=1392949432
- Its subpages on markup and style: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup and https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style
- Signs of AI use in comments: https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_use_in_comments
- AI Cleanup guide: https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup/Guide_and_resources

Comparisons of AI and human text:
- Graphite, AI Tells, September 2026 (full; a marketing company, not peer reviewed): https://graphite.io/research/ai-tells and the Opus 5.5 update https://graphite.io/research/ai-tells-opus-5-5-update
- Pew Research Center, August 2026 (full): https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/
- The Economist, July 2026 (full, from a republished copy): https://www.economist.com/culture/2026/07/30/how-to-spot-ai-writing
- Carnegie Mellon, 2025: https://doi.org/10.1073/pnas.2422455122
- A user on OpenAI's forum about Word files, May 2026 (full): https://community.openai.com/t/feature-request-please-enable-meta-data-control-for-document-generation/1381300
- Watanabe, December 2026, on ChatGPT's link tags (part; one person's test on one website): https://arxiv.org/abs/2612.28568
- Press Gazette, 2025 (full): https://pressgazette.co.uk/publishers/digital-journalism/how-to-spot-ai-written-copy/

Detectors:
- Epoch AI, July 2026 (full): https://epoch.ai/data-insights/ai-detectors-false-negatives
- University of Chicago, 2025 (full brief): https://bfi.uchicago.edu/insights/artificial-writing-and-automated-detection/
- Stanford, 2023 (full): https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers
- RAID, 2024: https://arxiv.org/abs/2405.07940
- Brussels, 2026: https://link.springer.com/article/10.1007/s40979-026-00226-w
- Czech essays, 2026: https://aclanthology.org/2026.eacl-srw.20
- OpenAI, 2023: https://openai.com/blog/new-ai-classifier-for-indicating-ai-written-text/

People and training:
- Jakesch et al., 2023: https://arxiv.org/abs/2206.07271
- Fiedler and Döpke, 2025: https://doi.org/10.1016/j.iree.2025.100321
- Cheng et al., 2025: https://doi.org/10.1186/s41077-025-00396-6
- Russell et al., 2025: https://aclanthology.org/2025.acl-long.267/
- Morgenstern et al., 2026: https://arxiv.org/abs/2611.08704
- Yakura et al., updated 2026: https://arxiv.org/abs/2409.01754
- Juzek and Ward, 2025: https://arxiv.org/abs/2508.01930

Text used to test the scanner:
- Carnegie Mellon's human and AI corpus, the 1,800-text part with GPT-4o and Llama 3 (MIT): https://huggingface.co/datasets/browndw/human-ai-parallel-corpus-mini
- RAID, IMDB reviews, Reddit posts, a Wikipedia snapshot of 1 October 2022, Stanford's essays, Congress press releases and Enron emails, all public
