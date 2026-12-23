# Mental models I use when building AI systems

Short notes on how I think about problems before I reach for a framework.
Each note starts from a real project in this account and states what I
expected, what actually happened, and the model I kept.

## 1. A model is only as honest as its split

In the ELE 261 casting-defect work (7,348 images), a custom CNN reached
76.36% while MobileNetV2 scored 715/715 on that test split. The perfect
number is the one to distrust first: it describes that split, not the
factory floor. My rule now: report the split next to every metric, and
treat a suspiciously clean score as a prompt to check for leakage and
near-duplicate images before celebrating.

## 2. Retrieval is a memory problem, not a chat problem

CogitoLearn answers from retrieved material, so the hard part is not
generating fluent text — it is deciding what the system is allowed to
remember and cite. I model a RAG pipeline as three separate contracts:
what gets indexed, what gets retrieved for a given question, and what the
answer may claim from those passages. When an answer is wrong, I check
which contract broke instead of tuning the prompt blindly.

## 3. Scale is a data-integrity problem

Rijal al-Isnad covers 8,484 narrators across 16,968 pages. At that size,
the failure mode is never rendering — it is a silently duplicated or
misnumbered record. The model I kept: every record carries its source
reference, coverage is checked against the source list, and a number is
never reused after a correction. Boring invariants beat clever generation.

## 4. Tests are the specification you can run

The Arabic AI platform work (16 modules, 718 tests) taught me to read a
test suite as the real spec: it says what the system promises, in a form
that fails loudly. When I add a module, I write the failing test for the
promise first, then the smallest implementation that keeps it.

## 5. Explain the problem before the tool

Before choosing a library, I write one paragraph: what is hard here, what
would a naive solution get wrong, and what measurement would prove the
chosen approach better. If I cannot write that paragraph, I do not
understand the problem yet — and no framework will fix that.
