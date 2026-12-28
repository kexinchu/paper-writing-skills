# Before/after patterns

All studies and numbers here are invented.

## Heading outline

Before: "5.1 Main results", "5.2 Swapping documents", "5.3 Additional analysis".

After: "5.1 Models cite the first document more often", "5.2 The preference follows position, not content", "5.3 Reordering prompts moves the error instead of removing it".

The second outline can be judged true or false, and gives the argument without the body.

## Abstract

Before:
> We evaluate six models on 1,200 questions with 5, 10, and 20 documents. Accuracy falls from 71.2% to 58.4%, 69.0% to 55.1%, and 74.3% to 66.0%. With shuffling it is 63.5%. Results on a second dataset are mixed.

Problems: no question, no meaning, protocol numbers, ends on a caveat.

After:
> Do language models cite a document because it supports the answer or because of where it appears? We exchange documents between positions while keeping the question and the document set fixed. Models follow the position: accuracy falls from 71% to 58% when the supporting document moves from first to last. More importantly, prompts that discourage this preference shift it to other positions. Citation evaluations should therefore vary document order.

The caveat about the second dataset moves to the main text. It is not dropped.

## Findings in the introduction

Before: three paragraphs that each describe a protocol and end with a number.

After:
> 1) **Position decides which document is cited.** Moving the same document changes the citation, although the question and the evidence stay the same.
> 2) **Prompting moves the preference.** Instructions to read every document reduce citations of the first one and raise citations of the last.
> 3) **Larger models show the same pattern.** The gap narrows with size but remains in every model we test.

## Critical comparison

Before: "We also run a condition with exchanged documents."

After: "The exchange condition is the critical test. If models respond to content, citations should follow the document to its new position. If they respond to position, citations should stay where they were."

## Linking experiments

Before: "We next study prompting."

After: "The preference could reflect a missing instruction and not a stable bias. Section 5.3 tests this by telling the model to read every document."

## Limitation

Before: "Our work only uses English and more languages are left for future work."

After: "All questions are in English, where answers tend to open a paragraph. Part of the preference may reflect this writing habit, so its size may differ in other languages. The exchange test applies there unchanged."
