pip# The Unofficial Guide

**Project documentation 👉:** [Read Me](README.md) | [AI Bill of Materials(AI-BOM)](AI_BOM.md) | [Model Card](MODEL_CARD.md) | [Evaluation](EVALUATION.md) |

<!-- Replace this line with your name and which corpus you picked. -->

> **This file is your submission.** Fill it in as you go — most sections get
> written during the milestone that produces them, not at the end.
>
> How the starter works, and every command you'll need, is in `RUNNING.md`.
> Leave that file alone.
>
> **Paste everything as text.** No screenshots, no video. A typed table gets
> full credit; a picture of the same table gets none.
>
> Delete these instruction blocks as you replace them. The `<!-- -->` comments
> are notes to you and don't show up when the page renders — you can leave them
> or remove them.

---

# Unit 1

## Walkthrough Demo
<img src="Unit01-walkthrough.gif" alt="Unit01-walkthrough-Demo">

## What This Does

<!-- Three or four sentences. Which corpus you picked, and the kinds of
     questions your system answers. Write it for someone who has never seen
     this repo.

     Milestone 5. -->

The Unofficial Guide is a retrieval-Augmented Generation
(RAG) application built using Python, ChromaDB, and Gemini.

The application uses the city_guides corpus, which contains
14 Markdown documents covering regional destinations,
transoration, restaurants, accessibility, accomodation,
and practival travel information.

Users can ask natural-language questions through a
command-line interface or a responsive Flask Web interface.

The application retrieves relevant document passages,
checks their relevance using a calibrated threshold,
and generates answers grounded in the retrieved documents.

When sufficient evidence is unavailable, the applicatin
refuses to answer rather than generating unsupported 
information.

## Chunking Strategy

**Chunk size:** Up to 800 characters per Markdown section.

**Overlap:** No overlap between distinct sections. When a section
exceeds 800 characters, the last complete sentence is repeated
if it is no longer than 100 characters.

### Why I Chose This Strategy

I selected the city_guides corpus, which contains 14 Markdown
documents describing towns, transportation, food, accommodation,
accessibility, walking routes, and seasonal travel information.

These documents are organized into clearly labeled sections,
including:

- Getting there
- Getting around
- Eat and drink
- What to see
- Where to stay
- When to go
- Practical notes

The original chunking function used fixed-size character windows
of 800 characters.

This could divide sentences or separate important information
from its surrounding context.

I replaced that approach with section-aware chunking.

The updated function identifies Markdown headings and keeps
related information together.

Each chunk includes the document title and relevant section
heading, making the information easier to understand independently.

Most sections are short enough to remain complete.

For unusually long sections, the function attempts to split
at sentence boundaries instead of arbitrary character positions.

A complete sentence of up to 100 characters may be repeated
between neighboring chunks to preserve context.

This approach prioritizes meaningful, self-contained information
over producing chunks of identical lengths.

The function responsible for this strategy is:

`chunker.py::split_documents`

### Initial Chunking Results

The updated chunker was tested against the 14 city-guide documents.

| Measurement | Result |
|---|---:|
| Documents processed | 14 |
| Chunks generated | 94 |
| Average chunk length | 320 characters |
| Shortest chunk | 173 characters |
| Longest chunk | 758 characters |

These results demonstrate that the section-aware approach
produces smaller, more focused chunks than the original
fixed-window strategy.

The next milestone will evaluate whether these chunks
improve retrieval quality.

## Sample Chunks

The following five examples illustrate the structure of the
chunks produced by `split_documents()`.

======================================================================
Chunk 1  |  source: guide_accessibility.md#0  |  produced by: chunker.py::split_documents
======================================================================
# Getting around the region with limited mobility
An honest assessment rather than a promotional one. Some of these places are
difficult and it is better to know in advance.

======================================================================
Chunk 2  |  source: guide_corry_vale.md#5  |  produced by: chunker.py::split_documents
======================================================================
# Corry Vale
## Where to stay
Perhaps thirty beds in the entire valley, spread across two pubs and a handful of farmhouse rooms. In summer these are booked months ahead. Camping is permitted on two marked fields and nowhere else.

======================================================================
Chunk 3  |  source: guide_givens_mill.md#2  |  produced by: chunker.py::split_documents
======================================================================
# Givens Mill
## Getting around
Everything is on one street along the river. The mill is at one end and the church at the other, eight minutes apart. The riverside path continues in both directions for as far as you want to walk.

======================================================================
Chunk 4  |  source: guide_kestrelford.md#4  |  produced by: chunker.py::split_documents
======================================================================
# Kestrelford
## What to see
The market square on a Saturday morning is the main event and has run continuously since the 1400s. The parish church has a 13th-century tower you can climb for £2. The old trackbed walk runs six miles to the next village along an easy gradient and is the best half-day here.

======================================================================
Chunk 5  |  source: guide_pellew_sands.md#6  |  produced by: chunker.py::split_documents
======================================================================
# Pellew Sands
## When to go
June and September for the beach without the crowds. July and August are busy and the town is at its most itself, for better and worse. Winter is bleak, largely closed, and has a following among people who like that sort of thing.

For each one, ask: could someone answer a question using only this,
without reading what came before or after?

### Chunk Quality Observations

The five selected chunks preserve complete thoughts.

Each contains:

1. The original document title.
2. A meaningful section heading.
3. Related information about a specific topic.
4. Complete sentences.
5. The original source filename.

These examples demonstrate the chunking strategy used
for the city_guides corpus.

The next milestone will evaluate retrieval distances,
relevance filtering, and answer grounding.

## Sample Answer

<!-- One complete question and answer, pasted as text, with the source line
     visible. Milestone 4. -->

**Question:**
How often do trains run from Marchwood to Brightwater?

**Answer:**
Trains from Marchwood to Brightwater run every
40 minutes until 11pm (guide_marchwood.md).

**Source:**

`guide_marchwood.md`

**Best retrieval distance:** 0.2080

**My relevance cutoff:** 0.6132

The answer was generated using information retrieved
from the city_guides corpus.

The relevance gate accepted the question because
its best retrieval distance was below the configured
threshold.

### Retrieval Calibration

| Question | In corpus? | Best distance |
|---|---|---:|
| Marchwood train frequency | Yes | 0.2080 |
| Corry Vale farm shop closing time | Yes | 0.3211 |
| Kestrelford church tower admission | Yes | 0.4238 |
| Marchwood restaurant district | Yes | 0.3015 |
| Givens Mill walking duration | Yes | 0.2665 |
| Capital of Mongolia | No | 0.8026 |
| Diesel engine oil change | No | 0.8881 |
| 1994 World Cup winner | No | 0.9753 |
| Ibuprofen dosage | No | 0.8350 |
| Rust programming loop | No | 0.8365 |

### Relevance Threshold
 
The highest in-corpus distance was 0.4238.
 
The lowest out-of-scope distance was 0.8026.
 
The cutoff was calculated as:
 
(0.4238 + 0.8026) / 2 = 0.6132
 
All ten calibration questions were correctly separated
by this threshold.
 
This result applies to the calibration questions and
does not guarantee perfect classification of unseen
questions.

**Question II:**

**Answer II:**

**Question III:**

**Answer III:**

**Question IV:**

**Answer IV:**

```
```

**My relevance cutoff:**

<!-- The number you set in config.py, and how you got there.

     You ran five questions your corpus covers and the five in OUT_OF_SCOPE
     that it clearly doesn't, and wrote down the best distance for each. What
     did those two groups look like? Where was the gap? Put the actual numbers
     here — the table below wants all ten rows.

     Milestone 4. -->

| Question | In corpus? | Best distance |
|---|---|---|
|  |  |  |

## How I Used AI

<!-- Two specific moments. For each: what you asked for, what came back, and
     what you changed about it.

     "I asked Claude to write the chunking function from my notes. It ignored
     the overlap, so I added that myself" is the level of detail we're after.
     "I used AI to help me code" is not.

     Milestone 5. -->

**1. Development and implementation**
I used Copilot, DUCK etc. to review the starter
project, summarize the RAG architecture, and develop
a section-aware chunking strategy for the city_guides
corpus.

They also assisted with the Flask Web interface verification,
input validation validation, source attribution, and security
improvements.

I reviewed the suggested changes and tested the
application locally.

**2. Testing and evaluation**
They were used to help develop retrieval calibration
and augment regression-testing procedures.

I executed the retrieval tests locally, collected
the measured distances, and used those results to
select the relevance cutoff of 0.6132.

I also tested grounded answers and verified that
unsupported questions were refused before model
generation.


<!-- ── Stretch features ─────────────────────────────────────────────────────
     Doing one? Say so here BEFORE you start. A feature this README never
     claims earns nothing.
     ───────────────────────────────────────────────────────────────────────── -->

---

# Unit 2

<!-- These sections get ADDED to what's already above. Don't delete or rewrite
     unit 1 — the point is that someone can see what you said before you knew
     how it went. -->

## Run Log — Before

<!-- Your five criteria, three runs each. `python run_eval.py --label before`
     runs the questions, puts the OUT_OF_SCOPE ones through the gate, and
     writes it all into results/ for you. Targets come from criteria.md; the
     verdict column is your call.

     Criterion 3 is measured in one deterministic pass rather than three, so
     the same number goes in all three run columns. That's correct, not lazy.

     Milestone 1. -->

| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |
|---|---|---|---|---|---|
| 1. Retrieved chunk contains the answer | 4 of 5 |  |  |  |  |
| 2. Every answer names a source | 5 of 5 |  |  |  |  |
| 3. Gate stops out-of-corpus questions | 4 of 5 |  |  |  |  |
| 4. | | | | | |
| 5. | | | | | |

<!-- Underneath, paste the REAL output for each criterion from one of your
     runs — the actual text your system produced, not a description of it.
     Name the file and function that produced it. -->

## Verdicts

<!-- MET or MISSED for each of the five, against the target you wrote last
     unit — not a new one. Plus a sentence on how you decided. That sentence
     matters most where it was close.

     If your target said 4 of 5 and your runs came out 4, 3, 4, that's a MISS.
     The target has to hold, not show up occasionally.

     Milestone 2. -->

| # | Criterion | Verdict | How I decided |
|---|---|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |

## Diagnoses

<!-- For each miss: which stage caused it, and how. The stage alone isn't
     enough — you need the mechanism.

     Not a diagnosis: "Question 3 didn't work."
     A diagnosis:     "Question 3 asks about laundry costs. The answer is in
                       one sentence that got split across two chunks, so
                       neither chunk on its own contains it."

     The five stages: loading → chunking → embedding → retrieval → generation.

     Look for a pattern. If three misses all ask about numbers, that's one
     problem, not three.

     Missed nothing? Say so, then say honestly whether your targets were set
     low, and which one you'd tighten and to what.

     Milestone 3. -->

## The Improvement

**What I changed:**

**Why I picked it:**

<!-- Connect it to a specific diagnosis above in one sentence. If you can't,
     you picked a fix because it sounded impressive. -->

### Run Log — After

<!-- Same format, same five criteria, three runs each.
     `python run_eval.py --label after` -->

| Criterion | Target | Run 1 | Run 2 | Run 3 | Verdict |
|---|---|---|---|---|---|
| 1. Retrieved chunk contains the answer | 4 of 5 |  |  |  |  |
| 2. Every answer names a source | 5 of 5 |  |  |  |  |
| 3. Gate stops out-of-corpus questions | 4 of 5 |  |  |  |  |
| 4. | | | | | |
| 5. | | | | | |

**Did it help?**

<!-- Say plainly whether it did, and how you know. If it made things worse,
     say that — a change that backfired, honestly reported, earns full credit
     and is more interesting than one that worked. What matters is that you can
     tell.

     Milestone 4. -->

## What's Still Broken

<!-- For each criterion still missed after your fix: what you'd do about it,
     and why you stopped where you did.

     "I ran out of time" is fine if it's true. Pretending nothing is left is
     not.

     Milestone 5. -->

## What I'd Do Differently

<!-- Knowing what you know now — which of your five criteria would you write
     differently, and why?

     Milestone 5. -->
