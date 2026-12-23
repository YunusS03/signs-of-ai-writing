# Signs of AI writing

[![Tests](https://github.com/YunusS03/signs-of-ai-writing/actions/workflows/test.yml/badge.svg)](https://github.com/YunusS03/signs-of-ai-writing/actions/workflows/test.yml)
[![License: CC BY-SA 4.0](https://img.shields.io/badge/license-CC%20BY--SA%204.0-blue)](LICENSE)

A skill for Claude that checks a text for signs of AI writing and explains how strong the evidence is. It also helps you write and edit without those signs. It's for anyone who gets a suspicious text, is accused of using AI, or wants a draft to sound less like a chatbot.

It is based on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and about 20 other sources, as they stood in December 2026. [evidence.md](skills/signs-of-ai-writing/references/evidence.md) says which were read in full and which only as an abstract or summary. A small scanner finds what chatbots leave behind, such as citation codes and tagged links, and counts style habits by the period they come from.

## Example

Asked "did AI write article.docx? short answer pls", Claude ran the scanner on [this Word file](tests/files/hidden-link.docx) and replied:

> **ChatGPT was involved, but I can't tell whether it wrote the article.** The IRS estimated-taxes link ends in `utm_source=chatgpt.com`, a tag ChatGPT adds to its links. That only proves the link came through ChatGPT, perhaps just for research.
>
> The writing itself doesn't settle it: it's generic, with no names, figures or first-hand detail, but that's common in marketing posts. The file was also made with a script (python-docx) rather than typed in Word, which can be innocent.
>
> To find out, ask the author how they wrote it and where that link came from. This isn't enough on its own to accuse anyone.

Other things you can ask:

- "Turnitin says my essay is 64% AI, but I wrote it myself. What do I tell my professor?"
- "Is an em dash a sign of AI?"
- "Write the about page for our bakery, and don't let it sound like AI."

## Install

**Claude Code**, in a terminal:

```
claude plugin marketplace add YunusS03/signs-of-ai-writing
claude plugin install signs-of-ai-writing@yunuss03
```

**Or with the `skills` tool**, which needs Node.js:

```
npx skills add YunusS03/signs-of-ai-writing
```

**Claude apps:** download `signs-of-ai-writing.zip` from the [latest release](https://github.com/YunusS03/signs-of-ai-writing/releases/latest). In Claude, open Plugins, click Add, then Upload plugin. Code execution has to be on in your settings. ([Claude's instructions](https://support.claude.com/en/articles/12512180-using-skills-in-claude))

After that, just ask. Claude opens the skill when your question calls for it.

## Use the scanner on its own

It needs Python 3.8 or later and nothing else. It reads .txt, .md, .html and .docx files, runs on your computer and sends nothing anywhere. When you use the full skill, Claude reads your text like any other file you give it, and it may search the web for a sentence or two.

```
python skills/signs-of-ai-writing/scripts/scan.py essay.docx
```

It lists each hit with its line, says when that sign was typical, and shows how many human texts score as high. It never gives a verdict.

## How accurate is it?

Three or more different kinds of sign in a page or two is the level where the skill lets Claude say "probably AI", if there's no innocent explanation. This is how often the scanner found that many:

| Written by | Passages | 3 or more kinds of sign |
|---|---|---|
| People, before ChatGPT | 1,647 | 0.3% |
| GPT-4o (2024) | 444 | 43% |
| Llama 3 (2024) | 444 | 12% |
| Claude Opus 5.6, Sonnet 5.6 and Haiku 5.5 (December 2026) | 12 | none |

- **These numbers are for the scanner alone.** Claude also reads the text and looks for older copies and invented references. How often its final answer is wrong hasn't been measured.
- **A clean result proves nothing.** None of the 12 texts by newer models reached the level. The newest ChatGPT and Gemini weren't tested.
- **Only English is covered.** Leftover codes are found in any language.
- **Long texts collect signs by chance.** Check them section by section.

You can repeat the GPT-4o and Llama rows, with a human control group from the same collection:

```
pip install pyarrow
python tests/benchmark.py
```

The skill was also compared with Claude Opus 5.6 working without it. Claude Sonnet judged the replies without knowing which was which. For quick questions about AI signs, it preferred the skill's answer in 11 of 12 comparisons. Four longer tasks, with one run each, ended about even: both passed 21 of 23 checks, and the judge preferred the skill 5 times out of 8. These are small tests.

[evidence.md](skills/signs-of-ai-writing/references/evidence.md) has the details, along with what is known about commercial detectors and about how well people judge.

## Use it fairly

Style can't show who wrote something. People used every one of these patterns first, and detectors have wrongly flagged many writers who learned English later. Don't let a grade, a job or a payment depend on a scan. Talk to the person first.

## What's inside

| File | What it holds |
|---|---|
| [SKILL.md](skills/signs-of-ai-writing/SKILL.md) | The steps Claude follows to check, write and edit |
| [signs.md](skills/signs-of-ai-writing/references/signs.md) | Every sign, with its period, how common it is and who else writes that way |
| [evidence.md](skills/signs-of-ai-writing/references/evidence.md) | Error rates, detectors, open disagreements and sources |
| [scan.py](skills/signs-of-ai-writing/scripts/scan.py) | The scanner |

## Help keep it current

Chatbot habits change with each release. If a sign is out of date or missing, [open an issue](https://github.com/YunusS03/signs-of-ai-writing/issues) with a source or an example. For a pull request, change `signs.md` and the lists in `scan.py` together, then run:

```
python -m unittest discover -s tests
```

## License

[CC BY-SA 4.0](LICENSE). The word lists and chatbot codes are adapted from Wikipedia's "Signs of AI writing" ([version used](https://en.wikipedia.org/w/index.php?oldid=1392949432)) by its contributors, under the same license. They were shortened, regrouped and combined with measured rates and other sources. This project isn't affiliated with Wikipedia or Anthropic.
