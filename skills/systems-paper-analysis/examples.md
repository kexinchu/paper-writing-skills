# Anonymized before/after

Fictional system ("Tidy") for an LSM-tree key-value store, continuing the examples in systems-paper-abstract and systems-paper-intro. All numbers are invented.

## Observation, before

> **2.1 Observation I: Compaction Benefit Varies by Ranges**
> We use signals to study which ranges to compact. We load 2B keys with 16 threads and compact 10K ranges chosen as most fragmented, least fragmented, hottest, or hottest-fragmented (oracle). The oracle gives 0.011, hot gives 0.008 in 0.9 s, fragmented gives 0.009 in 3.2 s, cold gives 0.004 ... Thus benefit varies by ranges, and the net value of compaction depends on the workload.

Problems: setup repeated inside the observation; number list; "signals", "net value", and "oracle" undefined; title states a topic, not a conclusion; no implication for the system.

## Observation, list-driven

> **2.1 Observation I: Compaction Benefit Depends on the Workload**
> The first stage decides which ranges to compact. Because compaction consumes I/O, we judge a selection rule by its *reads saved per MB written*. We compare four rules: two select by fragmentation alone (most and least fragmented ranges), and two by proximity to the lookup workload (the hottest ranges and the hottest among the most fragmented).
>
> Selecting by fragmentation wastes I/O, whereas selecting by the workload does not (Figure 2). The most fragmented ranges save about as many reads as the hottest ones but cost several times more I/O, so they save 2.7x fewer reads per MB. Fragmentation helps only within the workload: selecting the hottest among the most fragmented ranges saves the most reads per MB.
>
> Neither workload rule is available online: future lookups are unknown. Tidy therefore estimates hotness from recent lookups (Section 3.1).
>
> [box] **Observation I.** Compaction priority must reflect the lookup workload, not only fragmentation. Selecting hot ranges saves 2.7x more reads per MB than selecting the most fragmented ones.

Problems: the four rules appear as a menu, so the reader does not know why the workload rules exist; the reason they win is never given, only their score; the second paragraph explains results instead of testing a stated prediction.

## Question chain (write this first, confirm, then write prose)

A co-author's outline often arrives as questions ("why do we need proximity? because ...; why could it benefit more? explain overlap here"). Turn it into a chain:

```
Claim: Compaction priority must reflect the lookup workload, not only fragmentation.
Q1 What does this stage decide, how is it judged?  -> which ranges to compact; reads saved per MB, because compaction consumes I/O
Q2 What does current practice do, why plausible?   -> most fragmented ranges [cite]; fragmentation sets blocks probed per lookup
Q3 Why is that not enough?                         -> it helps only lookups that hit that range; few lookups, few reads saved
Q4 What is better, and why?                        -> ranges near the workload: savings grow with the lookups that hit the range
Q5 Which options, and why each?                    -> most fragmented (practice), least fragmented (cheapest),
                                                      hottest (proximity), hottest among fragmented (both views)
Q6 Does the data confirm it?                       -> Fig. a: 2.7x reads/MB; Fig. b: same quantity per rule on defined groups
Q7 What do the rules assume?                      -> the workload rules know the test lookups in advance; one clause where they enter
Q8 How does the system get that online?           -> left to Challenge 1 and the design
```

Reviewer questions this chain must answer in place: "why these four rules?" (Q5 reasons), "what are the groups in Fig. b?" (defined before the numbers), "1.5x of what?" (named quantity).

## Observation, argued

> **2.1 Observation I: Compaction Benefit Depends on the Workload**
> The first stage decides which ranges to compact. Because compaction consumes I/O, we evaluate a selection rule by its *reads saved per MB written*. We compare four rules in two groups.
>
> The first two rules select by fragmentation. Prior compaction policies select the most fragmented ranges~\cite{a,b}, since fragmentation sets how many blocks one lookup probes; we also select the least fragmented ranges, which cost the least to compact. Both rules look only at the range itself: compacting it can speed up the lookups that hit it greatly, but a range that few lookups touch saves few reads.
>
> This suggests selecting by proximity to the lookup workload instead. The reads saved by compacting a range grow with the lookups that hit it, so one compaction near the workload speeds up many lookups at once. The hottest ranges use proximity alone; the hottest among the most fragmented ranges combine proximity with fragmentation.
>
> Figure 2 shows that selecting by the workload saves more reads per MB than selecting by fragmentation. The most fragmented ranges save about as many reads as the hottest ones but cost several times more I/O, so they save 2.7x fewer reads per MB. To see which lookups each rule helps, we divide the test lookups by the blocks they probe before compaction: *deep* lookups, 6% of the test set, probe more than ten; *medium* lookups, 45%, probe three to ten; and *shallow* lookups, 49%, probe at most two. Both fragmentation rules save reads mostly on the deep lookups, whereas the two workload rules also cut the mean blocks probed by medium lookups, by 1.5x and 2.1x as much as the most fragmented ranges.
>
> [box] **Observation I.** Compaction priority must reflect the lookup workload, not only fragmentation. Ranking by fragmentation alone wastes compaction I/O.

The box carries no number; the 2.7x stays in the paragraph. The setup paragraph, not the observation, states that each rule compacts 1% of the historical ranges; the online gap is left to Challenge 1.

Why it is better: each paragraph answers one question of the chain, in order; the first sentences link the paragraphs ("This suggests ... instead", "Figure 2 shows"); every rule enters with its reason; the groups of Figure 2b are defined in the text with criterion, share, and names that match the figure, before their numbers; the mechanism evidence is one quantity for every key rule, and each ratio names it.

Common misses, in the order they happened: (1) all four rules in one semicolon sentence; (2) groups introduced as parallel blocks ("The second group selects by proximity.") with no link to the flaw; (3) the mechanism tested with a different quantity per rule; (4) groups named in the figure but defined only in the caption; (5) setup facts repeated in the first paragraph; (6) a last paragraph that explains the design.

## Opportunity observation, slot-mapped (what went wrong)

A second observation written by mapping the first one's four paragraphs slot by slot:

> (1) The second stage gathers the *key set* of each compaction ... We compare three ways to gather it.
> (2) The first two ways start from scratch. Prior systems rescan the level~\cite{a}, which finds every key, or sample it with a sample rate $s$~\cite{b}, which costs far less. Both ignore the lookup that triggered the compaction ...
> (3) Thus we also consider continuing that lookup ... should find the same keys with fewer block reads ...
> (4) Table 2 shows that continuation gathers the key set more cheaply. Rescanning takes 410 ms ... sampling with $s{=}1\%$ finds only 18% of the keys ... continuation finds the same keys with 24% fewer block reads.

Problems: "We compare three ways" repeats the table; the flaws of rescanning and sampling are measured facts, yet their numbers wait until paragraph 4; paragraph 4 only delivers numbers for claims made earlier; two sampling rates were listed as separate prior systems, each needing a citation and a reason, although they are one method at two rates.

## Opportunity observation, argued

> **2.2 Observation II: Compaction Can Reuse the Read Path**
> The second stage gathers the *key set* of each compaction: the keys it rewrites. A compaction cannot merge a key it misses, so we evaluate a gathering method by the fraction of the true key set it finds and by the block reads it adds beyond the triggering lookup.
>
> Existing systems gather the key set by rescanning the level or by sampling it with rate $s$~\cite{a,b}. These methods are either too slow or too incomplete. Table 2 shows that rescanning takes 410 ms per compaction, two orders of magnitude longer than any lookup. Sampling is cheap only when $s$ is small, and a small rate misses many keys: with $s{=}1\%$, it finds only 18% of them. Both methods ignore work that is already done: the lookup that triggered the compaction has already located the relevant blocks.
>
> Thus we also consider continuing that lookup. Resuming it from the blocks it located should find the same keys with fewer new block reads. To compare at equal quality, continuation stops once it finds as many keys as sampling with the largest rate. It then needs 24% less average time, and the saving comes from the work the lookup already did: it performs one-third fewer block reads.
>
> [table caption] Key-set gathering for the 1,000 largest compactions. $s$ is the sample rate. Continuation stops at the coverage of sampling with $s{=}10\%$ and reports only the cost beyond the triggering lookup.

Why it is better: three paragraphs, one per question (metric; what exists and its shared flaw; the reuse option); each flaw claim carries its number at once; the shared root cause closes paragraph 2 and paragraph 3 opens with "Thus"; the sampling rates are one method swept over $s$; the fairness condition is stated where continuation enters; the table-specific set ("1,000 largest compactions") sits in the caption, not the setup; what reuse needs online is left to the challenges.

## Cost observation, structure

> **2.3 Observation III: Compaction Slows Lookups Twice**
> The third stage keeps the merged output in the serving tree, and both writing and keeping it can slow lookups. While compaction runs, it competes for I/O and holds level locks. Afterward, oversized outputs make lookups probe more blocks. To measure both effects, we run one compaction phase while a foreground thread issues lookups before, during, and after it (Table 3).
>
> *Immediate cost.* While compaction runs, average lookup latency rises 2.0-3.5x ... (one claim, one number).
>
> *Read debt.* Latency drops afterward but stays 6-9% higher ... We call it *read debt*.

## Problem statement, before -> after

Before: "Over a horizon H, the net value of a compaction is ... with execution cost C_exec ... Challenges: (1) ..., (2) ..., (3) ..." in one paragraph.

After: bridge sentence in the cost terms (read savings, immediate cost, read debt) -> setting, three decisions in the abstract's words, goal -> "We do not optimize this goal directly; instead, Equation 1 shows which decision controls which cost" with C_imm and a time window T -> why gain and debt cannot be measured online -> itemized Challenge 1-3, each tied to one decision and one observation.
