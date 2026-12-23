#!/usr/bin/env python3
"""Scan a text for signs of AI writing.

    python scan.py FILE [FILE ...]     .txt, .md, .html or .docx ("folder/*.docx" works too)
    python scan.py -                   read the text from standard input
    python scan.py --json FILE         machine-readable output

Reports what it finds and where. It never gives a verdict: style can't prove who
wrote something. Needs Python 3.8 or later and nothing else.

To update the lists, edit LEFTOVERS, SIGNS and WORDS below and the matching
tables in references/signs.md. Phrases are adapted from Wikipedia's "Signs of AI
writing" and Graphite's "AI Tells" (2026).

License: CC BY-SA 4.0. Source: https://github.com/YunusS03/signs-of-ai-writing
"""
import glob
import html
import json
import re
import statistics
import sys
import zipfile
from pathlib import Path

# --- Leftovers: text a chatbot left behind. (name, how sure, pattern) ---------
# "code"  = nothing but a chatbot produces it
# "check" = can be innocent, so read the line before counting it
LEFTOVERS = [
    ("ChatGPT citation code", "code",
     r"contentReference|oaicite|oai_citation|attributableIndex|generated-reference-identifier"
     r"|turn\d+(?:search|image|news|file|view|fetch)\d+|[\ue200-\ue206]"),
    ("Gemini citation code", "code",
     r"\[cite(?:_start|_end|: ?\d[\d, ]*)\]|\[span_\d+\]\((?:start|end)_span\)"),
    ("Grok citation code", "code", r"grok[_-]card|grok_render_\w+"),
    ("DeepSeek citation code", "code", r"\u3010\d+\u2020[^\u3011\n]{0,40}\u3011"),
    ("Perplexity file tag", "code", r"\[(?:attached_file|web):\d+\]|ppl-ai-file-upload"),
    ("Chatbot document wrapper", "code", r"\bwriting\{variant="),
    ("Link that passed through a chatbot", "code",
     r"utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com"),
    ("Chatbot disclaimer", "code",
     r"\bas an ai (?:language )?model\b|\bas a large language model\b"
     r"|\bmy (?:last|latest) (?:knowledge|training) update\b"),
    ("Unfilled blank", "check",
     r"\[(?:your|insert) [^\]\n]{2,60}\]|\[(?:name|date|title|topic|link|url|city|phone|email|address)\]"
     # capitals only: reporters write [company] or [your] inside quotations
     r"|\[(?-i:Company|Client|Recipient|Employer|Hiring Manager)\b[^\]\n]{0,40}\]"
     r"|\bINSERT_[A-Z_]{3,}|\b20\d\d-xx-xx\b|\bexample\.com/\S*"),
    ("Chatbot talking to its user", "check",
     r"^(?:certainly|of course|absolutely|sure)[!,.]? (?:here|i can|i'd|i'll|below)\b"
     r"|^certainly!|\bi hope this helps\b|\bwould you like me to\b|\bis there anything else (?:i|you)\b"
     r"|\bhere(?:'s| is) (?:a|an|the|your) (?:[\w-]+ ){0,4}(?:version|draft|rewrite|revision|breakdown)\b"
     r"|\byou're absolutely right\b|\blet me know if you(?:'d| would) like (?:me|any|a|to)\b"),
    ("Note to the editor", "check",
     r"\b(?:add|check|verify|confirm|delete|remove)\b[^.\n]{0,60}\bbefore (?:publishing|publication|submi)"
     r"|\b(?:drafting|submission) note\b|\badd (?:if available|citation)\b|\bsource audit\b"),
    # ChatGPT's Word downloads often say this, and so do files from other programs
    ("Word file made by a program", "check", r"^file properties: made with python-docx"),
    ("Source name with a stuck-on number", "check",
     r"\b[A-Z][a-z]{3,}(?: [A-Z][a-z]+)*\+\d(?=[A-Z.\s]|$)"),
]

# --- Style signs: (key, name, when it was typical, patterns) ------------------
SIGNS = [
    ("contrast", "Defining by contrast", "2024 on", [
        r"\b(?:not|n't) (?:just|merely|simply)\b[^.?!\n]{2,120}(?:\bbut\b|[;,\u2014-] ?(?:it|they|this|that)(?:'s|'re| is| are| was)\b)",
        r"\b(?:not|n't) just\b[^.?!\n]{2,80}[.;\u2014] ?(?:it|they|this|that)\b",
        r"\b(?:not|n't) (?:merely|simply)\b",
        r"\brather than (?:just|merely|simply|relying)\b",
        r"\b(?:is|are|was|were|it's|that's) (?:so much |much )?more than (?:just |a |an )",
        r"\bless (?:like |about )[^.;\n]{2,50} (?:and|than) more (?:like|about)\b",
        r"\b(?:it|this|that|they)(?:'s| is| was|'re| are| were)(?: not|n't) [^.?!;:,\n]{2,45}"
        r"(?:[.;,:]|\s?[\u2014\u2013-]) ?(?:it|this|that|they)(?:'s| is| was|'re| are| were)\b",
        r"\b(?:is|are|was|were)(?: not|n't) (?:a|an|the|about) [^.?!;,\n]{2,50},? but (?:a|an|the|about|rather)\b",
        r"\bno [\w' -]{2,30}, no [\w' -]{2,30}, just\b",
    ]),
    ("importance", "Announcing that something matters", "2026", [
        r"\b(?:this|that|it|which|distinction) matters\b",
        r"\bmatters (?:because|more than)\b",
        r"\bwhy (?:[\w']+ ){1,4}matters?\b",
    ]),
    ("ing", "Vague \"-ing\" comment closing a sentence", "2023 on", [
        r", (?:\w+ly |further |thereby |thus |while |also )?(?:highlighting|underscoring|emphasi[sz]ing"
        r"|reflecting|symboli[sz]ing|contributing to|ensuring|cultivating|fostering|encompassing"
        r"|enhancing|showcasing)\b[^.!?\n]{0,200}[.!?]",
    ]),
    ("nocatch", "Benefit with no catch", "2025 on", [
        r"\bwithout (?:sacrificing|compromising|losing|requiring)\b",
    ]),
    ("links", "Vague link", "2026", [
        r"\b(?:associated|connected) (?:with|to)\b", r"\bin (?:association|connection) (?:with|to)\b",
    ]),
    ("source", "Describing the source instead of the fact", "2026", [
        r"\b(?:records?|databases?|listings?|filings?|materials|profiles?|director(?:y|ies)|curriculum vitae"
        r"|biography|obituary|article|website)\b[^.!?,\n]{0,30}\b(?:identif(?:y|ies|ied)|lists|listed|describes?|described"
        r"|records) (?:him|her|them|it|its|his|their|that|[A-Z]\w+)\b",
        r"\b(?:is|was|are|were|been) identified (?:by|as)\b", r"\bis listed (?:in|as)\b",
    ]),
    ("disclaimer", "Cautious disclaimer", "mid-2026 on", [
        r"\bshould (?:be )?(?:treated|presented|read|understood|regarded|viewed) as\b[^.!?\n]{2,90}\brather than\b",
        r"\bshould (?:not|n't) be (?:confused with|treated as|read as|taken as)\b", r"\bshould be distinguished from\b",
        r"\bdo(?:es)? not (?:by (?:itself|themselves) )?establish\b",
        r"\bbased on (?:the )?available information\b",
        r"\bdetails (?:are|remain) (?:limited|scarce)\b",
        r"\bnot widely (?:available|documented|disclosed)\b",
    ]),
    ("coverage", "Listing who covered it", "mid-2025 to mid-2026", [
        r"\b(?:independent|local|regional|national|international) (?:(?:press|news|media) )?(?:coverage|outlets)\b",
        r"\bmedia (?:outlets|networks)\b", r"\btrade publications?\b",
        r"\b(?:active|strong|maintains? an?(?: \w+)?) (?:social media|digital|online) presence\b",
    ]),
    ("authority", "Vague authority", "2023 on", [
        r"\b(?:experts|observers|(?:some )?critics|scholars|analysts|media outlets|industry reports|several (?:sources|publications))"
        r" (?:have |often |also |generally )?(?:argued?|cited?|noted?|suggest(?:ed)?|believed?|agreed?|said|say|described?)\b",
        r"\bof interest to (?:researchers|scholars|historians|scientists)\b", r"\bdescribed in (?:scholarship|the literature)\b",
        r"\baccording to (?:\w+ )?(?:sources|observers|experts|scholars|commentators)\b",
    ]),
    ("stock", "Stock \"challenges\" or \"future\" section", "2023 on", [
        r"\bdespite (?:its|these|their|such) [^.\n]{0,60}\bchallenges\b",
        r"\bfaces? (?:several |many |numerous |significant |ongoing |new )?challenges\b",
        r"^(?:#+ *)?(?:\*\*)?(?:challenges and [a-z ]{3,30}|future (?:outlook|prospects|directions)|awards and recognition)"
        r"(?:\*\*)?:?$",
    ]),
    ("legacy", "Big claim about significance", "2023 to 2025", [
        r"\bstands? as an?\b", r"\b(?:is|was|as) an? (?:\w+ )?(?:testament|reminder)\b",
        r"\b(?:crucial|pivotal|vital|significant|key) (?:role|moment|turning point)\b",
        r"\b(?:underscor|highlight)(?:e|es|s|ed|ing) (?:its|the|their|his|her) (?:\w+ )?(?:importance|significance|role)\b",
        r"\b(?:solidif|cement)\w+ (?:its|his|her|their) (?:\w+ )?(?:role|position|place|status|reputation|legacy)\b",
        r"\b(?:part of|contribut\w+ to) (?:a|the|its) (?:broader|wider|larger) (?:movement|trend|shift|effort|history|initiative)\b",
        r"\breflect(?:s|ed|ing) (?:a |the )?(?:growing|broader|wider|continued|enduring|importance of) ?\w*",
        r"\b(?:represent|mark)(?:s|ed|ing) an? (?:\w+ )?(?:shift|turning point|milestone|moment)\b",
        r"\b(?:setting the stage|evolving landscape|focal point|indelible mark|deeply rooted"
        r"|(?:enduring|lasting) (?:legacy|impact|influence))\b",
    ]),
    ("copula", "Avoiding \"is\" and \"has\"", "2023 to 2024", [
        r"\b(?:serv(?:e|es|ed|ing)|functions?|operates?) as an?\b", r"\bboast(?:s|ed|ing)?\b",
    ]),
    ("brochure", "Travel-brochure tone", "2023 to 2025", [
        r"\bnestled\b", r"\bvibrant\b", r"\bin the heart of\b", r"\bnatural beauty\b", r"\bdiverse array\b",
        r"\bgroundbreaking\b", r"\brenowned\b", r"\bbreathtaking\b", r"\bprofound(?:ly)?\b",
        r"\brich (?:\w+ )?(?:heritage|history|tapestry|tradition|culture)\b",
    ]),
    ("letter", "Form-letter phrase", "2023 on", [
        r"\bhope this (?:message|email|e-mail|letter|note) finds you\b",
        r"\bthank you for your time and (?:consideration|understanding)\b",
        r"\bi understand your (?:concern|frustration)s?\b", r"\bi (?:respectfully|kindly) request\b",
        r"\bany inconvenience\b[^.\n]{0,20}\bmay have\b", r"\b(?:going|moving) forward, i\b",
        r"\bi have taken the time to\b", r"\bconcrete (?:examples|evidence)\b",
    ]),
]

# --- Overused words: by period from Wikipedia, then by 2026 chatbot from Graphite.
# Forms of one word are joined with "|". "_" is a space, with or without a comma.
WORDS = {
    "2023 to mid-2024 (GPT-4)":
        "additionally boasts bolstered crucial delve|delves|delved|delving emphasizing|emphasising enduring "
        "garner|garners|garnered|garnering interplay intricate|intricacies|intricately key landscape "
        "meticulously|meticulous pivotal tapestry testament underscore|underscores|underscored|underscoring "
        "valuable vibrant",
    "mid-2024 to mid-2025 (GPT-4o)":
        "align_with|aligns_with|aligned_with|aligning_with bolstered crucial emphasizing|emphasising enduring "
        "enhance|enhances|enhanced|enhancing fostering highlighting pivotal showcasing "
        "underscore|underscores|underscored|underscoring vibrant",
    "mid-2025 to mid-2026 (GPT-5)":
        "emphasizing|emphasising enhance|enhances|enhanced|enhancing highlighting showcasing",
    "mid-2026 on (GPT-6)":
        "challenge clearer dependable echoed foster|fosters leverage|leverages|leveraging matters multifaceted "
        "practical prioritize|prioritizes|prioritise quietly steady universally",
    "2026 ChatGPT (GPT-6 Astra)":
        "another_dimension dependable meaningful practical together_these",
    "2026 Claude (Opus 5 and 5.5)":
        "adds_another_layer deliberate|deliberately dependable genuinely looking_ahead steady thoughtful what_comes_next",
    "2026 Gemini (3.1 Pro)":
        "absolutely_essential furthermore immense incredibly instead_it_is profound remarkably ultimately_this",
}

# --- Things that don't count on their own ------------------------------------
WEAK = [  # (name, pattern, search the untouched text?)
    ("em dashes", r"\u2014|(?<=\w) -- (?=\w)", True),
    ("curly quotes", r"[\u201c\u201d\u2018\u2019]", True),
    ("essay connectors", r"\b(?:additionally|furthermore|moreover|notably|in conclusion|in summary|overall),", False),
    ("\"not only\"", r"\bnot only\b", False),
    ("groups of three", r"\b[\w'-]+, [\w'-]+,? (?:and|or) [\w'-]+\b", False),
    ("raw Markdown marks", r"\*\*[^*\n]+\*\*|^#{1,6} \S|^```", True),
    ("emoji", r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", True),
]
HUMAN = [
    ("first person", r"\b(?:i|me|my|mine|myself|we|us|our|ours)\b"),
    ("contractions", r"\b\w+'(?:t|re|ve|ll|d|m)\b|\b(?:it|that|he|she|there|what|who|let)'s\b"),
    ("exclamation marks", r"!"),
    ("asides in parentheses", r"\([^()\n]{3,}\)"),
    ("loose qualifiers", r"\b(?:very|pretty|sort of|kind of|perhaps|maybe|really|actually|a bit|a lot)\b"),
    ("quoted speech", r"\"[^\"\n]{3,}\""),
]

# --- Measured on text written by people before ChatGPT ------------------------
# Thresholds were set on 456 passages and checked on 1,647 others: news, academic
# papers, fiction, blogs, essays, reviews, Reddit, Wikipedia, press releases, email.
# Rows above 350 words come from joining passages of the same genre.
MIN_WORDS = 2       # different words from one period's list that make a cluster
EVEN_RHYTHM = 0.33  # sentence-length spread / average; 5% of the set-up passages were lower
HUMAN_SHARE = [     # (words, % of texts showing at least 1, 2, 3, 4, 5 kinds)
    (350, [14.6, 2.4, 0.3, 0.1, 0]),
    (850, [30, 7, 1.1, 0.3, 0]),
    (1250, [39, 11, 2.3, 0.7, 0]),
    (2250, [60, 25, 7, 1.7, 0.1]),
    (4200, [82, 47, 22, 7, 1.6]),
]
# common English words that German, Dutch, French and Swedish don't share
ENGLISH = set("the and to a that it for by with from this at be you they his her their".split())

MAX_BYTES = 50_000_000  # a tiny .docx can unpack to gigabytes
FLAGS = re.IGNORECASE | re.MULTILINE
CASED = {"Source name with a stuck-on number"}
SAME_LENGTH = {0x2019: "'", 0x2018: "'", 0x201c: '"', 0x201d: '"', 0xa0: " ", 0x2009: " ", 0x202f: " "}
ABBREVIATIONS = re.compile(
    r"(?:\b(?:mr|mrs|ms|dr|prof|st|jr|sr|vs|etc|e\.g|i\.e|cf|al|fig|no|vol|pp|ca|approx|inc|ltd|co|dept|gen|col|sgt|"
    r"rev|hon|jan|feb|mar|apr|jun|jul|aug|sept?|oct|nov|dec)|\b[a-z])\.$", re.IGNORECASE)


def read_docx(path):
    """Body text, plus the places where leftovers hide: link targets, notes, comments and file properties."""
    def plain(xml):
        xml = re.sub(r"<w:(?:br|cr)[^>]*/>|</w:p>", "\n", re.sub(r"<w:tab[^>]*/>", " ", xml))
        return html.unescape(re.sub(r"<[^>]+>", "", xml))

    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())

        def grab(name):
            if name not in names:
                return ""
            if z.getinfo(name).file_size > MAX_BYTES:
                raise ValueError("this Word file unpacks to more than 50 MB, so it wasn't read")
            return z.read(name).decode("utf-8", "replace")

        text, hidden = plain(grab("word/document.xml")), []
        for part in ("document", "footnotes", "endnotes", "comments"):
            hidden += [html.unescape(u) for u in
                       re.findall(r'Target="(https?://[^"]+)"', grab(f"word/_rels/{part}.xml.rels"))]
            if part != "document":
                hidden += [line for line in plain(grab(f"word/{part}.xml")).split("\n") if line.strip()]
        if "python-docx" in grab("docProps/core.xml"):
            hidden.append("file properties: made with python-docx")
    return text, hidden


def read_html(raw):
    hidden = re.findall(r"<!--(.*?)-->", raw, re.S) + re.findall(r'href="([^"]+)"', raw)
    raw = re.sub(r"<!--.*?-->|<(script|style)\b.*?</\1>", "", raw, flags=re.S | re.I)
    raw = re.sub(r"</(?:p|div|li|h[1-6]|tr|blockquote)>|<br ?/?>", "\n", raw, flags=re.I)
    return html.unescape(re.sub(r"<[^>]+>", "", raw)), [html.unescape(h).strip() for h in hidden]


def load(path):
    """Return (text, hidden parts such as link targets and comments)."""
    if str(path) == "-":
        data = sys.stdin.buffer.read()
    else:
        path = Path(path)
        if path.suffix.lower() == ".docx":
            try:
                return read_docx(path)
            except (zipfile.BadZipFile, RuntimeError):
                raise ValueError("can't open this Word file: it may be damaged or password-protected")
        if path.suffix.lower() in {".pdf", ".doc", ".odt", ".rtf", ".pages"}:
            raise ValueError(f"can't read {path.suffix} files: save it as .docx or .txt first")
        data = path.read_bytes()
    for encoding in ("utf-8-sig", "utf-16" if data[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8", "cp1252"):
        try:
            text = data.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        text = data.decode("utf-8", "replace")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if str(path) != "-" and path.suffix.lower() in {".html", ".htm"}:
        return read_html(text)
    return text, []


def sentences(text):
    """Full sentences inside paragraphs. Headings, list labels and code are left out."""
    found = []
    text = re.sub(r"^```.*?^```", "", text, flags=re.S | re.M)
    for block in re.split(r"\n\s*\n|\n(?=\s*(?:[-*+\u2022]|\d+[.)]|#+) )", text):
        block = re.sub(r"^\s*(?:[-*+\u2022>]|\d+[.)]|#+) +", "", " ".join(block.split()))
        start = 0
        for m in re.finditer(r"[.!?]+[\"')\]*]*(?=\s+[\"'(\[*]*[A-Z0-9]|$)", block):
            piece = block[start:m.end()].strip()
            if ABBREVIATIONS.search(piece) and m.end() < len(block):
                continue
            found.append(piece)
            start = m.end()
    return [s for s in found if len(s.split()) > 1]


def different_kinds(found):
    """The style signs worth counting together, including word clusters and even rhythm."""
    kinds = [s["key"] for s in found["signs"]]
    if any(len(words) >= MIN_WORDS for words in found["periods"].values()):
        kinds.append("words")
    if found["sentences"] >= 12 and found["variation"] < EVEN_RHYTHM:
        kinds.append("rhythm")
    return kinds


def analyze(text, hidden=()):
    flat = text.translate(SAME_LENGTH)
    prose = re.sub(r"https?://\S+", lambda m: " " * len(m[0]), flat)
    words = re.findall(r"[^\W\d_][\w'-]*", prose)
    common = sum(w.lower() in ENGLISH for w in words) / max(1, len(words))

    def line_of(pos):
        return text.count("\n", 0, pos) + 1

    def quote(m, pad=35):
        """The match with a few words around it, cut at word boundaries."""
        start, end = m.start(), min(m.end(), m.start() + 120)
        a, b = max(0, start - pad), min(len(text), end + pad)
        while 0 < a < start and not text[a - 1].isspace():
            a += 1
        while end < b < len(text) and not text[b].isspace():
            b -= 1
        return " ".join(text[a:b].split())

    leftovers = []
    for name, sure, pattern in LEFTOVERS:
        flags = re.MULTILINE if name in CASED else FLAGS
        hits = [(line_of(m.start()), quote(m)) for m in re.finditer(pattern, flat, flags)]
        for part in hidden:
            m = re.search(pattern, part, flags)
            if m:
                start = 0 if len(part) <= 200 else max(0, m.start() - 60)  # show a whole link if it fits
                hits.append(("hidden", " ".join(part[start:m.end() + 40].split())))
        if hits:
            leftovers.append({"name": name, "sure": sure, "count": len(hits), "hits": hits})

    signs, by_paragraph = [], {}
    starts = [0] + [m.end() for m in re.finditer(r"\n\s*\n", text)]
    for key, name, when, patterns in SIGNS:
        hits, seen = [], set()
        for pattern in patterns:
            for m in re.finditer(pattern, prose, FLAGS):
                if seen.isdisjoint(range(m.start(), m.end())):
                    seen.update(range(m.start(), m.end()))
                    hits.append(m)
        if hits:
            hits.sort(key=lambda m: m.start())
            signs.append({"key": key, "name": name, "when": when, "count": len(hits),
                          "hits": [(line_of(m.start()), quote(m)) for m in hits]})
            for m in hits:
                para = max(s for s in starts if s <= m.start())
                by_paragraph.setdefault(para, set()).add(key)

    periods = {}
    for period, listed in WORDS.items():
        periods[period] = {}
        for forms in listed.split():
            n = len(re.findall(r"\b(?:%s)\b" % forms.replace("_", ",? "), prose, re.I))
            if n:
                periods[period][forms.split("|")[0].replace("_", " ")] = n

    lengths = [len(s.split()) for s in sentences(flat)]
    mean = statistics.mean(lengths) if lengths else 0
    spread = statistics.pstdev(lengths) if len(lengths) > 1 else 0
    found = {
        "words": len(words), "english": common >= 0.07, "leftovers": leftovers, "signs": signs, "periods": periods,
        "sentences": len(lengths), "mean": round(mean, 1), "spread": round(spread, 1),
        "variation": round(spread / mean, 2) if mean else 0,
        "weak": {n: len(re.findall(p, text if raw else prose, FLAGS)) for n, p, raw in WEAK},
        "human": {n: len(re.findall(p, prose, FLAGS)) for n, p in HUMAN},
        "busiest": [{"line": line_of(p), "kinds": sorted(k)} for p, k in
                    sorted(by_paragraph.items(), key=lambda x: -len(x[1])) if len(k) > 1][:3],
    }
    found["kinds"] = different_kinds(found)
    n = len(found["kinds"])
    if n and len(words) >= 80:
        # compare with texts at least about as long, because longer texts collect more signs by chance
        size, shares = next((row for row in HUMAN_SHARE if len(words) <= row[0] * 1.4), HUMAN_SHARE[-1])
        n = min(n, len(shares))
        found["human_share"] = {"kinds": n, "percent": shares[n - 1], "words": size}
    return found


def report(name, r, limit=3):
    out = [f"{name}: {r['words']} words, {r['sentences']} sentences", ""]

    def quotes(hits):
        for line, text in hits[:limit]:
            out.append(f"      {'hidden part' if line == 'hidden' else f'line {line}'}: {text}")
        if len(hits) > limit:
            out.append(f"      and {len(hits) - limit} more")

    out.append("LEFTOVERS")
    for l in r["leftovers"]:
        out.append(f"  {l['name']} ({l['count']})" + ("" if l["sure"] == "code" else "  <- can be innocent, read the line"))
        quotes(l["hits"])
    if not r["leftovers"]:
        out.append("  none found")

    out.append("")
    if not r["english"]:
        return "\n".join(out + ["STYLE SIGNS", "  skipped: the lists cover English prose, and there is too little of it here"])
    n = len(r["kinds"])
    out.append(f"STYLE SIGNS: {n} {'kind' if n == 1 else 'different kinds'}")
    for s in r["signs"]:
        out.append(f"  {s['name']}, typical of {s['when']} ({s['count']})")
        quotes(s["hits"])
    for period, words in r["periods"].items():
        if len(words) >= MIN_WORDS:
            out.append(f"  Overused words of {period}: " + ", ".join(w + (f" x{n}" if n > 1 else "") for w, n in words.items()))
    if "rhythm" in r["kinds"]:
        out.append(f"  Even rhythm: sentences average {r['mean']} words and vary little ({r['variation']}, where most people score "
                   f"0.4 to 0.7). Ignore this in news and academic writing, which is often this even.")
    if r["words"] < 80:
        out.append("  Too short to judge by style.")
    elif r["words"] > 6000:
        out.append("  This text is long, so most kinds turn up by chance. Scan it section by section instead.")
    elif "human_share" in r:
        h = r["human_share"]
        share = f"{h['percent']}%" if h["percent"] else "none"
        out.append(f"  For scale: of texts people wrote before ChatGPT, about {h['words']:,} words long, "
                   f"{share} showed {h['kinds']} or more kinds.")
    if r["busiest"]:
        out.append("  Closest together: " + "; ".join(f"paragraph at line {b['line']} ({', '.join(b['kinds'])})" for b in r["busiest"]))

    listed = lambda group: ", ".join(f"{k} {v}" for k, v in group.items() if v) or "none"
    out += ["", "NOT COUNTED, because people do these too", "  " + listed(r["weak"]),
            "HUMAN TOUCHES, which AI can fake", "  " + listed(r["human"]), "",
            "KEEP IN MIND",
            "  Few or no signs doesn't mean a person wrote it. Texts by December 2026 Claude models showed 0 to 2 kinds.",
            "  Quotes inside the text count too, so a text about AI writing will light up.",
            "  This scan can't check facts, references or authorship."]
    return "\n".join(out)


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if not args or args[0] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if args else 2
    results, failed = {}, False
    # PowerShell and cmd pass *.docx on as it is, so expand it here
    for name in [n for a in args for n in (sorted(glob.glob(a)) if "*" in a else [a])]:
        try:
            text, hidden = load(name)
            if not text.strip():
                raise ValueError("no text found")
            results["text" if name == "-" else name] = analyze(text, hidden)
        except (OSError, ValueError) as error:
            print(f"{name}: {error}", file=sys.stderr)
            failed = True
    if "--json" in sys.argv:
        print(json.dumps(results, indent=1, ensure_ascii=False))
    else:
        if len(results) > 1:
            order = lambda x: (-sum(l["sure"] == "code" for l in x[1]["leftovers"]), -len(x[1]["kinds"]))
            print("SUMMARY, most to look at first. Few signs doesn't mean a person wrote it.")
            for n, r in sorted(results.items(), key=order):
                left = ", ".join(l["name"] for l in r["leftovers"]) or "none"
                k = len(r["kinds"])
                print(f"  {k} {'kind' if k == 1 else 'kinds'} of style sign, leftovers: {left} | {r['words']} words | {n}")
            print("\n" + "=" * 60 + "\n")
        print(("\n\n" + "=" * 60 + "\n\n").join(report(n, r) for n, r in results.items()))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
