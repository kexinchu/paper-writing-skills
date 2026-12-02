# Anonymized before/after

Fictional system ("Tidy") for an LSM-tree key-value store, continuing the example in systems-paper-abstract. All numbers are invented and only illustrate the patterns.

## Prior-work paragraph

Before:
> Existing systems address part of this problem. Leveled and tiered stores keep write amplification low, but only for the data rather than for lookups. Lookup-aware compaction schedules merges offline from a historical trace: between runs, read amplification grows, and compaction slows every later lookup whether or not it uses the output.

Problems: "only for the data" does not say what fails; "offline" does not cover size-triggered compaction; "every later lookup" over-claims; no turn toward the next paragraph.

After:
> Existing systems address only part of this problem (Table 1). Leveled and tiered stores bound write amplification as data arrives, but they still lay out files by key order, so hot keys stay scattered across levels. Lookup-aware compaction gathers them, either on size triggers or on a schedule. **Their common limitation is that they compact in separate rounds planned from past lookups**: between rounds, read amplification grows as writes accumulate, and each round adds I/O and latency cost. Compacting continuously would remove the gaps between rounds, but only if each merge saves more reads than it costs.

## Observations paragraph

Before:
> Each compaction incurs two kinds of cost. The immediate cost is I/O ... The persistent cost is read debt ... The net value of a compaction thus depends on read gain, I/O cost, and read debt.

After:
> Measuring the gain and cost of compaction yields three observations. First, **compacting the most fragmented ranges is not the best use of I/O.** It saves slightly more reads than compacting hot ranges (-0.9 vs -0.8 files per lookup) but takes 3x the I/O, so it saves 2.7x fewer reads per MB written. Second, **compaction need not re-read its inputs from disk.** Recent lookups have already cached most input blocks; merging from the cache cuts compaction I/O by 21%. Third, **compaction is costly while it runs and leaves a cost behind.** During a run, P99 lookup latency rises 2.0-3.5x; afterward, oversized outputs keep lookups probing extra blocks, so average latency stays 6-9% higher. We call this recurring cost *read debt*. Keeping lookups fast therefore requires continuously trading read savings against compaction cost.

## Design paragraph and contributions

Before (design details split across paragraph and bullets, repeated three times):
> ... Managing this tradeoff requires three decisions: which ranges, how much, which outputs. / For selection, workers score ... For admission ... For retention ... All compaction runs on the live tree with per-file locks. / Contributions: (2) We decompose net value and derive selection by A, B, C, admission by ..., retention by ...; (3) We design Tidy with selection, admission, and retention ...

After:
> Based on these observations, we present Tidy, which compacts continuously during serving and balances read savings against compaction cost through three decisions. To compact where later lookups benefit, it ranks key ranges by a **compaction priority** that combines overlap, lookup frequency, and write rate. To cut compaction cost, it merges adjacent ranges in one pass rather than pair by pair, since most of their inputs overlap; it also merges from cached blocks and caps merges per interval. To bound read debt, it splits outputs that later lookups rarely touch.
>
> - We characterize the gain and cost of compaction and identify *read debt*, the recurring latency cost that oversized outputs impose on later lookups.
> - We design Tidy with three mechanisms: a compaction priority that reflects the workload, *range-batched merging*, a new merge method that merges adjacent ranges from cached blocks in one pass, and use-based output retention.
> - We implement and evaluate Tidy on a live store under concurrent reads and writes. It lowers average lookup latency by 18-27% over size-triggered compaction at equal I/O and by 22-40% over scheduled compaction, while full rewrites match it only at 15-30x its compaction I/O.

What changed, mapped to the rules:
- Each paragraph has one job; the decision list appears once (design paragraph).
- Observations: highlighted conclusion + one evidence sentence with one number each.
- Umbrella term ("separate rounds") covers both trigger- and schedule-based methods; scope words fixed.
- Main novelty in the main clause with a "since" reason; secondary mechanisms trail.
- Contributions name and claim; results match the abstract's ranges and terms.


## Design paragraph, mechanism-first: fix inside the shape

Before (user's draft):
> With these observations, we first propose **compaction priority**, a metric that measures how much compacting a range helps later lookups by taking both overlap and lookup frequency into consideration. To cut compaction cost, we propose an approach of **range-batched merging**. It merges adjacent ranges in one pass and reads from cached blocks. We also find that oversized outputs leave read debt on later lookups, so we split them. Finally, we propose **Tidy**, which compacts continuously and caps merges per interval, following these mechanisms. Our extensive experiments show that Tidy adds only 4% to P99, while existing methods ... up to 3.5x latency during compaction runs ...

Wrong fix: switch to "Based on these observations, we present Tidy ... To ..., it ..." and delete the results sentence. This copies the abstract's shape and loses the citable names and the paragraph's ending.

Right fix (same shape, same order, same names):
> ... we first propose **compaction priority**, a metric that estimates how much compacting a range helps later lookups by combining overlap with lookup frequency. To cut compaction cost, we propose **range-batched merging**, an approach that merges adjacent ranges in one pass from cached blocks. To bound read debt, we propose **use-based splitting**, a policy that splits outputs later lookups rarely touch. Finally, we propose **Tidy**, which compacts continuously during serving and caps the merges admitted per interval to avoid latency spikes. Our experiments show that Tidy saves more reads while keeping average latency flat, whereas existing methods ... slow concurrent lookups by up to 3.5x during compaction runs, or need as much as 30x Tidy's compaction I/O.

What changed: filler removed ("taking ... into consideration", "an approach of", "extensive"); the third mechanism got a name, a category, and a purpose opener; the system sentence states the purpose of its cap; the 4% P99 figure, measured in a different setup and contradicted by the main table, was replaced by the metric the data supports.
