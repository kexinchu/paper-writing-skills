# Building the argument

Two worksheets to fill before writing results. They stay out of the paper. Adapted from the question chains in `systems-paper-analysis` and the provenance table in `systems-paper-evaluation`. Examples are invented.

## Question chain

One per result subsection: the questions a reviewer asks, in the order they arise, each with a one-sentence answer and its basis.

```
Claim  Models cite a document because of its position, not its content.
Q1 What would a careful reader expect?      Citations follow the supporting document.            [argued]
Q2 What happens?                            The first document is cited in 58% of answers.       [measured, Table 2]
Q3 Could the first document simply be better?  Yes, if order and quality are linked in the data.  [argued]
Q4 How do we separate the two?              Exchange documents, keeping the set fixed.           [design]
Q5 What does each explanation predict?      Content: citations move. Position: they stay.        [argued]
Q6 What happens?                            They stay in 49 of 58 cases.                         [measured, Fig. 3]
Q7 Where does this stop holding?            On single-document questions, which cannot test it.  [scope]
```

Rules:
- Tag each answer *argued*, *measured*, *design*, or *scope*. A measured answer names its table or figure. An answer without a basis is a gap: report it, do not write around it.
- Give the simplest rival explanation its own question. A reviewer will think of it before the paper mentions it.
- State what each explanation predicts before the result.
- What a compared option knows or needs (future tokens, the reference output) is stated where the option first appears.
- Each paragraph answers one question, or two that belong together. A question answered later than it arises moves up. A paragraph that answers none is cut.
- The last answer of one chain should raise the first question of the next.

## Evidence table

One row per experiment. Ask the author to fill any cell the text does not state.

| Experiment | Question answered | Model and data | Size and selection | Decoding and length | How the result was produced | Repeats | Fixed in advance? |
|---|---|---|---|---|---|---|---|

"How the result was produced" is one of: outputs generated under the condition; replay or scoring of stored outputs; analysis of logs; simulation; human annotation.

Rules:
- Never compare numbers from two rows as if they came from one setting. If the text must mention both, say what differs.
- Replay does not show what generation would do when earlier choices change later ones.
- State the setting in the text where the number appears if a reader would otherwise assume another one.
- Results chosen after seeing the data are described as exploratory; those planned in advance may say so once.
- A single run and a mean over repeats do not share a column without a label.

## Turning a chain into text

1. The answer to the main question becomes the subsection's first sentence.
2. Rival explanation, test, and prediction come next, in that order.
3. The result follows with the one or two numbers that decide between the explanations.
4. The closing sentence says what the reader should now believe, in plain words.
