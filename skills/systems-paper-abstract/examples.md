# Anonymized before/after

Fictional system ("Tidy") for an LSM-tree key-value store; the numbers are invented and exist only to show the patterns.

## Before (typical problems)

> Log-structured merge trees serve point lookups over continuously written data. Writes can fragment the levels lookups use, reducing efficiency. Compaction outputs are physical structures created in response to writes: they occupy space, consume CPU when created, and impose read debt through repeated probing. Their net value depends on read gain, execution cost, and read debt.
>
> We present Tidy, a workload-driven physical maintenance system for LSM stores. A cost decomposition relates read gain to execution cost and read debt and guides three online controls: an overlap-hotness priority, a compaction allowance with batched execution, and use-based retention. Across six-hour workloads, Tidy achieves P50 lookup latency of 41-58 us while consuming 0.2-0.3 core-s/s. Its throughput is at least 3% higher than baselines. Component studies examine how these decisions affect performance.

Problems:
- Paragraph 1 defines terms and ends on an abstract "net value" formula.
- Four new terms before the reader knows why they matter.
- Designs listed as noun phrases with no purpose; "overlap-hotness" is a compound modifier.
- Results: absolute values, a unit abbreviation, "at least 3%" leads with the weakest gain, and "Component studies examine" says nothing.

## Intermediate (readable, but still fails)

> ... Writes fragment the levels these lookups probe: after one hour of writes, lookups read 3.1x more files. ... While a compaction runs, P99 lookup latency rises 2.0-3.5x. After it ends, ... average latency stays 6-9% higher; we call this recurring cost *read debt* ...
>
> We present Tidy, which ... To direct compaction where later lookups benefit, Tidy ranks key ranges by a compaction priority that combines file overlap, lookup frequency, and recent write rate. To avoid latency spikes, it admits a bounded amount of compaction per interval and merges adjacent ranges in one pass. To bound read debt, it retains outputs according to observed lookups ...

Why it fails:
- Problem paragraph lists three measurements; each needs a setup the abstract cannot give.
- A coined term (*read debt*) and a component definition (priority = A + B + C) ask the reader to learn vocabulary.
- Three "To X, it Y" sentences with no shared idea read as three unrelated fixes.

## After

> LSM-tree key-value stores increasingly serve latency-sensitive point lookups on data that changes continuously. Writes fragment the levels these lookups probe, and lookup latency rises steadily. Existing stores restore locality by compacting levels on size triggers, on a fixed schedule, or by full rewrites. However, compaction slows lookups in two ways: while it runs, it competes with lookups for CPU and I/O, and afterward, the oversized files it leaves keep lookups probing extra blocks, a cost that grows as compactions accumulate. Keeping lookups fast is thus a tradeoff between the locality that compaction restores and the latency it adds.
>
> We present Tidy, which manages this tradeoff online by deciding which key ranges to compact, how much compaction to run, and which outputs to keep, guided by the lookups it already serves. Recent lookups show which ranges are both fragmented and frequently read, and Tidy compacts these first, where later lookups gain the most. To limit interference with lookups, it compacts continuously and cheaply: it admits a bounded amount of compaction per interval rather than in scheduled runs and merges adjacent ranges in one pass. Later lookups show which outputs they rarely touch, and Tidy splits those outputs to bound the extra probing as compactions accumulate. In our experiments, Tidy lowers average lookup latency by 18-27% over size-triggered compaction at equal CPU and by 22-40% over scheduled compaction, while full rewrites match it only by spending 15-30x as much compaction CPU. Its tail latency stays flat, whereas scheduled compaction spikes at every run.

What changed, mapped to the rules:
- Problem chain with no numbers: cause, existing classes (all three result baselines named), two costs split by time, the tradeoff.
- No coined term and no definition; the recurring cost is described in plain words.
- Core-idea sentence ("guided by the lookups it already serves") names the three decisions; "Recent lookups show ..." and "Later lookups show ..." return to it.
- One sentence per problem: selection (criteria: fragmented and frequently read), interference (bounded admission and merged passes together), accumulated cost (splitting); one "To X" only.
- Results cover both sides of the tradeoff, each number tied to its class, two-layer cost claim, ending on the system's own property.
