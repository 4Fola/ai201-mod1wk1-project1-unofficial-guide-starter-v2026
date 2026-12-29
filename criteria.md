# Acceptance criteria — The Unofficial Guide

Five criteria that say what "working" means for this system, written in unit 1
**before** any results existed.

An acceptance criterion names a target: a number, a count, a rate, or something
a person could plainly observe. *"Retrieval works"* is an opinion. *"For at
least 4 of my 5 test questions, the top results include a chunk containing the
answer"* is a criterion.

Under each one, write a sentence or two on **why that target** and not a
stricter or looser one. A reason that says something about your corpus or your
pipeline earns credit; *"80% seemed reasonable"* does not.

> Missing your own targets next unit costs you nothing. Setting a target so
> easy you can't miss it does.

---

## 1. Retrieved chunks contain the answer

For at least 4 of my 5 test questions, the retrieved chunks include one that
contains the answer.

**Why this target:**
<!-- e.g. "One of my questions is about a topic only two documents mention, so
     I expect that one to be hard." -->

---

## 2. Every answer names a source

Every answer the system produces names at least one source document.

**Why this target:**
<!-- Why all five and not four? What about your setup makes that achievable —
     or what would have to go wrong for it not to be? -->

---

## 3. The relevance gate stops out-of-corpus questions

When I ask a question my documents clearly don't cover, the relevance gate
stops it and the system returns "I don't have enough information about that" —
in at least 4 of 5 tries.

<!-- The five questions are the ones in `OUT_OF_SCOPE` at the bottom of
     `questions.py`, and `run_eval.py` puts them through the gate and writes
     what happened into your run log. Swap them for your own if you'd rather —
     just keep five of them, or the "4 of 5" above has nothing to be 4 of. -->

**Why this target:**
<!-- What did your distances look like when you set the cutoff in Milestone 4?
     Was there a clean gap, or did the two groups overlap? -->

---

## 4. Something about your chunks: Measure whether the chunks preserve meaningful, complete information from the city guides.

When I ask a question, the returned response/answer provide a logical and complete sentence
that are relevant to the questions that I asked, although it may not always be a correct 
specific answer.

<!-- YOU WRITE THIS ONE.

     How would you know if your chunks were the right size? Name something
     countable or observable.

     Examples of the right shape — don't copy these, they should come from
     what you actually saw in Milestone 3:
       - "At least 4 of 5 sampled chunks read as a complete thought, with no
          sentence cut in half at either end."
       - "No chunk is shorter than 200 characters, since anything below that
          in my corpus turned out to be a heading with no content under it." -->



**Why this target:**
<!-- A complete sentence that's logical and relevant to the questions that I asked, lets
     me know that it isn't making up responses or providing responses based on keyword alone.
 -->


---

## 4X. Chunk completeness (proposed measurable wording)

At least 4 of 5 sampled chunks from `city_guides` must contain a complete,
understandable thought, with no sentence cut off at either boundary. Inspect
five chunks printed after indexing in Milestone 3.

<!-- Original student wording retained for review:
## 4. Something about your chunks: Measure whether the chunks preserve meaningful, complete information from the city guides.

When I ask a question, the returned response/answer provide a logical and complete sentence
that are relevant to the questions that I asked, although it may not always be a correct 
specific answer.
-->

<!-- YOU WRITE THIS ONE.

     How would you know if your chunks were the right size? Name something
     countable or observable.

     Examples of the right shape — don't copy these, they should come from
     what you actually saw in Milestone 3:
       - "At least 4 of 5 sampled chunks read as a complete thought, with no
          sentence cut in half at either end."
       - "No chunk is shorter than 200 characters, since anything below that
          in my corpus turned out to be a heading with no content under it." -->



**Why this target:** The city guides have labeled sections; four of five complete chunks is a demanding but achievable target for section-aware chunking.
<!-- A complete sentence that's logical and relevant to the questions that I asked, lets
     me know that it isn't making up responses or providing responses based on keyword alone.
 -->


---

## 5. Your choice: Measure whether answers accurately reflect retrieved documents without introducing unsupported claims.

When I ask a complex question that cuts across multiple domains, how long does it take 
to get a response, is the response relevant and does it answer all the questions that I asked.
How about the question that it cannot answer, does it address it specifically and let me know?
or does it gloss over it by not making any referencing to it at all by just answering the one
it knows the response to?

<!-- YOU WRITE THIS ONE TOO.

     Pick something you actually care about getting right. It could be about
     speed, about refusals, about a particular kind of question your corpus
     handles badly, about source attribution being correct rather than merely
     present — anything, as long as it names a number or an observable
     outcome. -->



**Why this target:**

<!-- I choose this because I want to know it's capability and thought process as well as
     how it justifies its own answer and take responsbility or honesty.
     -->


---

## 5X. Answer accuracy and completeness (proposed measurable wording)

For at least 4 of the 5 in-corpus questions in `questions.py`, the answer must
correctly state the documented fact, cite its supporting source, and contain no
unsupported factual claim. If a question has multiple parts, the answer must
address each part or explicitly state which part the documents cannot answer.

<!-- Original student wording retained for review:
## 5. Your choice: Measure whether answers accurately reflect retrieved documents without introducing unsupported claims.

When I ask a complex question that cuts across multiple domains, how long does it take 
to get a response, is the response relevant and does it answer all the questions that I asked.
How about the question that it cannot answer, does it address it specifically and let me know?
or does it gloss over it by not making any referencing to it at all by just answering the one
it knows the response to?
-->

<!-- YOU WRITE THIS ONE TOO.

     Pick something you actually care about getting right. It could be about
     speed, about refusals, about a particular kind of question your corpus
     handles badly, about source attribution being correct rather than merely
     present — anything, as long as it names a number or an observable
     outcome. -->



**Why this target:** Four of five demands factual correctness rather than keyword overlap; unsupported parts of multi-part questions must be acknowledged.

<!-- I choose this because I want to know it's capability and thought process as well as
     how it justifies its own answer and take responsbility or honesty.
     -->


---

<!-- ─────────────────────────────────────────────────────────────────────────
     UNIT 2 — read this before you change anything above.

     If a criterion turns out to be BROKEN rather than merely unmet, you can
     revise it, and that earns credit. But never delete or edit the original
     line. Add the revision underneath it, like this:

         ## 1. Retrieved chunks contain the answer

         For at least 4 of my 5 test questions, the retrieved chunks include
         one that contains the answer.

         **Why this target:** ...

         > **Revised in unit 2:** For at least 4 of 5 questions, the top three
         > results contain the answer.
         >
         > **Why revised:** I couldn't judge "the chunks include one that
         > contains the answer" the same way twice — I scored two questions
         > differently on Monday than on Wednesday. The new version is
         > something I can actually check.

     That's a revision because the criterion couldn't be MEASURED.

     Lowering a target because you missed it is not a revision, and it costs
     you the point:

         ✗ "I said 4 of 5 but got 2 of 5, so 2 of 5 is more realistic."

     A number you missed stays where it is, gets diagnosed, and gets a fix
     attempted. That's where the points are.

     The whole reason the originals stay visible is so someone can see what you
     said before you knew the answer.
     ───────────────────────────────────────────────────────────────────────── -->
