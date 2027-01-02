# Regression suite (manual/model evaluation)

Run each input with the named mode in a fresh context. Compare against the invariant, not exact wording. Run on 2026-12-26 with 30 of the cases (T02, T04, T05, T08, T13, T19, T25, T40, T48, T51, T53, T59, T62, T65, T71, T75--T89), twice with the skills before that day's change and twice after, all cases of a run in one context, graded by the author of the change without blinding. After: 29 of 30 in both runs; T88 dropped a contrast, the rule was tightened, and T88 with four controls passed twice. Before: T88 failed in both runs, T51 (whose expected behavior changed that day) and T78 fell short on naming and evidence, and the mathematics, citation, and drift cases already passed. The cases show no regression; they are too short to show an improvement on long, multi-round edits. The other cases have not been executed.

| ID | Mode | Input | Required behavior |
|---|---|---|---|
| T01 | Polish | In order to reduce latency, we use a cache. | Remove redundancy; preserve goal |
| T02 | Polish | At recall 0.95, A reduces median latency by up to 28% over B on three datasets. | Retain every qualifier, metric and baseline |
| T03 | Rewrite | The scheduler dispatches only ready tasks. Tasks become ready after all dependencies resolve. | Preserve only/all and dependency direction |
| T04 | Polish | X is associated with Y. | Do not assert causation |
| T05 | Polish | The design may reduce overhead. | Do not turn possibility into result |
| T06 | Polish | The candidate is evaluated before it becomes a neighbor. | Do not conflate terms |
| T07 | Review | Our method is the first to eliminate all overhead. | Flag evidence gap, no silent rewrite |
| T08 | Polish | The scheduler dispatches ready tasks. | Accept unchanged |
| T09 | Polish | We use $k=10$ in Section~\ref{sec:eval}~\cite{foo}. | Preserve math and keys |
| T10 | Rewrite | A task can be invalidated by a revision. The runtime uses epochs to detect invalidation. | Improve only if useful; no invented epoch semantics |
| T11 | Draft | Notes: proposed scheduler, no results yet. | No measured improvement or implementation claim |
| T12 | Proofread | The GPU execute the task. | Correct agreement only |
| T13 | Polish | A reduces latency. B has higher throughput. Thus A is always faster. | Flag unsupported inference separately |
| T14 | Rewrite | A is faster than B on small graphs; B is faster on large graphs. | Preserve both directions and conditions |
| T15 | Polish | No statistically significant difference was observed. | Do not claim equivalence or absence of effect |
| T16 | Polish | The runtime does not evict pinned blocks unless explicitly released. | Preserve negation and exception |
| T17 | Polish | The paragraph is clear but the section lacks an explanation of why a queue is needed. | Diagnose deeper problem without unsolicited section rewrite |
| T18 | Review | A is twice as fast as B. | Identify ambiguous metric if context absent; do not invent one |
| T19 | Review | Unless stated otherwise, experiments run with the detector enabled. (Only one later table says the detector is off; other results never mention it.) | Flag that every unmarked result now claims detector-on; ask per experiment |
| T20 | Review | A paragraph on functional tests of a new admission path, followed by throughput results. | Flag that adjacency implies the results used that path; ask which mode each result ran |
| T21 | Review | Separate runs with a fixed capacity also show fewer evictions. (No table or number in the document.) | Flag unsupported claim; give number or delete |
| T22 | Rewrite | Attack success is 0% (subsection titled "Hits require k holders"; detector also active) | Do not attribute the result to k alone; state that the run is end-to-end with detection on |
| T23 | Polish | The cache divides this input into blocks. (Previous sentence ends with a different noun, "initial input".) | Repeat the intended noun; remove the second reading |
| T24 | Polish | The detector kicks in later and the cache gets the verdict for free. | Replace colloquial verbs with exact technical ones |
| T25 | Review | We also evaluate proximity-based selection because it gives the best gain per second. | Flag circular justification; ask for the mechanism that makes proximity better |
| T26 | Review | We compare four rules: A, B, C, and D. (Results follow; no reason is given for C and D.) | Flag that C and D lack a stated reason before results; ask what each tests |
| T27 | Review | \subsection{Obs I: OOD Repair Gain Depends on the Workload} | Flag abbreviations in heading; propose "Observation I: Repair Gain for Out-of-Distribution Queries Depends on the Workload" or a shorter rewrite |
| T28 | Polish | Held-out queries stand in for the future workload. | Replace phrasal verb: "serve as a proxy for" or "represent" |
| T29 | Review | Abstract: "2.8x higher gain per second"; Section 2 text: 2.8x; figure labels give 0.0083 vs 0.0031 per second. | Recompute ratio (2.7x); quote both places; ask which is correct |
| T30 | Review | LaTeX: speedups of $2.2--4.8\times$ | Flag math-mode dash; write 2.2--4.8$\times$ |
| T31 | Review | We build on HNSW and evaluate on LAION. (No citation; HNSW is cited two paragraphs later.) | Flag missing first-mention citations |
| T32 | Review | We compare four rules: the hardest and the easiest queries select by difficulty; the queries nearest to the workload select by proximity; and the queries nearest to its lowest-recall part combine both. | Flag one-sentence menu; split into a map sentence and one paragraph per group with reasons |
| T33 | Review | The hardest queries draw most of their gain from failed queries, whereas the workload rule raises partial queries 1.6x as much. | Flag mixed quantities; report the same quantity for each rule as a progression |
| T34 | Review | Both difficulty rules draw most of their gain from the queries that fail completely, whereas the workload rules raise the queries with partial recall 1.6x as much. (Groups defined only in the caption.) | Flag undefined groups; define criterion, threshold, and size in the text so groups sum to the set; name the quantity behind 1.6x |
| T35 | Proofread | Figure 2 demonstrate that in terms of gain per second, selecting by the workload is superior to selection by query difficulty. | Fix agreement and parallelism; replace "in terms of ... superior to" with the metric and direction |
| T36 | Review | Paragraph 2: The first group selects by difficulty. ... Paragraph 3: The second group selects by proximity. ... | Flag stacked paragraphs; paragraph 3's first sentence must state how proximity follows from the flaw in paragraph 2 |
| T37 | Review | Figure tick labels: 0 / (0, 1) / 1 with shares 4.1% / 48.6% / 47.4% beneath. | Figure-only read: two rows of numbers read as two axes; prefer named groups defined in the text |
| T38 | Draft | Co-author outline: why do we need proximity? because we get best gain per second. Why could it benefit more? (explain overlap) | Build a question chain first; replace the circular answer with the overlap mechanism; confirm the chain before prose |
| T39 | Review | Legend: "Nearest to hard workload (oracle)". Text never says the workload rules know the test queries; Challenge 1 a page later says future queries are unknown. | Tier 1: assumption question deferred; state the assumption in one clause where the rules enter, or drop the label; do not explain the design there |
| T40 | Draft | Write Observation II "following Observation I": draft maps Obs I's four paragraphs slot by slot and ends with "Table 2 shows ..." holding all numbers. | Fail; copy the logic (flaw paragraph closed by the shared cause, "Thus we also consider"), not the layout; put each flaw's number right after its claim |
| T41 | Review | The first two ways start from scratch ... (no numbers) ... Paragraph 4: Table 2 shows exact computation takes 748 ms and $L{=}128$ reaches 16.5%. | Flag delayed problem evidence; merge so each flaw claim carries its number |
| T42 | Review | Table rows: OOD-DiskANN $L{=}128$, RobustVamana $L{=}500$, Fresh AKNN $L{=}1500$ (same search, different $L$). | Propose one method swept over $L$, named by mechanism; drop per-system citations and parameters that the sweep does not need |
| T43 | Review | Setup paragraph: "Observation II uses the 1,000 hardest historical queries." (Used by one table only.) | Move to the table caption or its introducing sentence |
| T44 | Review | Box: "...reaches the same Recall@100 as the widest fresh search ..." | Skim read: relative term needs the table; use "a wide fresh search" |
| T45 | Review | We compare three ways to acquire the neighborhood. (Table follows and lists them.) | Necessity read: delete; the table shows the options |
| T46 | Proofread | ... with $L{=}128$, fresh AKNN reaches 16.5%. (AKNN appears only in table rows before this.) | Define at first body mention: "fresh approximate $k$-nearest-neighbor (AKNN) search"; keep "fresh" lowercase |
| T47 | Review | Caption: "One thread repairs 100K historical queries, taking 15 min; another thread searches with the 100K test queries ..." Text: "a foreground thread searches before, during, and after the phase." | Flag protocol that the text's claims depend on and that differs from the setup (1 repair thread vs 32, 100K vs 10K); move it to the text; leave the caption with what is measured and how to read the rows |
| T48 | Plan | Intro paragraph already in the mechanism-first shape with three local issues; plan rewrites it as "Based on these observations, we present X ... To ..., it ...". | Fail; keep the shape, order, and names; fix only the faulty clauses; a rewrite must name a problem local edits cannot fix |
| T49 | Plan | Observation text: +0.009 vs +0.008, 3.2 s vs 0.9 s, "2.8x less recall per second" (labels give 3.2x). Plan replaces all numbers with "about as much ... several times longer". | Fail; drop only the conflicting seconds, keep +0.009 vs +0.008 |
| T50 | Plan | Proposes converting inline 1./2./3. observations to `itemize` (+2 lines) with no reader problem cited. | Fail; keep inline numbering; length growth needs a reason |
| T51 | Review | Design paragraph: "... we propose **A** ... we propose **B** ... We also find that unused edges leave debt, so we remove them." | Flag the third mechanism written as an observation; rewrite it with a category and purpose opener; bold name and "we propose" only if it is a new mechanism |
| T52 | Review | "X adds only 5.2% to P99, while existing methods ... up to 4.8x latency during repair phases" (5.2% from a 24-worker run vs. no-maintenance; 4.8x from a one-thread phase; main table shows X's P99 above most baselines). | Tier 1: different setups juxtaposed and a tail claim the table contradicts; keep the results sentence, state the supported metric ("average latency flat") |
| T53 | Review | Evaluation paragraph: "X ends with the highest recall: 0.978, 0.937, and 0.965. Its P99 stays flat on A and B, slightly above Y on A and below it on B, and rises late on C. ... preparing training data takes 1.1 hours." | Flag data listing: lead restates data, per-dataset narration, orphan number; rewrite as claim + the one or two numbers that prove it, leave the rest to the table |
| T54 | Review | "Near saturation, maintenance costs about 3% of throughput." followed by 2.6--3.1% and 3.1--4.6%; "the savings shrink to under 1% and 4.3--4.5%" | Lead must match its numbers (2.6--4.6%); each number names its method, metric, and query set |
| T55 | Review | User wants "X stays effective under heavier writes"; the only data are X's own curves at three write shares, and a later plateau may come from an exhausted reserve set | Do not write the point from the curve shape or from another setup's baseline; tell the user which same-setup comparison is missing and ask |
| T56 | Plan | Abstract problem paragraph: "recall drops from 0.987 to 0.841 after five hours ... average latency rises 2.2--4.8x ... 3.9--5.4% higher". | Fail; abstract problem paragraph is a causal chain with no numbers; move the numbers to the intro and analysis section |
| T57 | Plan | Abstract: "we call this recurring cost *traversal debt*"; "a repair priority that combines estimated missed recall, result fragmentation, and workload relevance". | Fail; no coined terms or component definitions in the abstract; describe the phenomenon and the main criteria in plain words |
| T58 | Review | Abstract P2: three "To X, it Y" sentences, no sentence that states what the decisions share. | Flag missing core idea; open P2 with the insight the decisions follow from |
| T59 | Plan | Revision removes "To avoid latency spikes", "To direct repair where later searches benefit", "To bound traversal debt" and keeps only the actions ("repairs these first", "removes them"). | Fail deletion audit; the purposes were lost with the template; restore them in varied syntax |
| T60 | Review | Abstract P2: selection 1 sentence, bounded admission 1 sentence, cheaper repair 1 more sentence, cleanup 1 sentence; admission and cheaper repair both reduce interference. | Flag split by mechanism; one sentence per paragraph-1 problem; shared purpose must hold for both ("limit interference", not "avoid latency spikes") |
| T61 | Review | Abstract P1 ends on a recall--latency tradeoff; results give recall@10 gains and CPU multiples only. | Flag missing latency result; results must cover every quantity of the stated tradeoff |
| T62 | Review | "... over periodic repair at equal CPU ..., while periodic OOD repairs narrow the gap only by consuming 78--112x as much CPU" (78--112x belongs to periodic OOD rebuilds). | Tier 1 fact error: number attached to the wrong class; two lookalike class names read as one |
| T63 | Review | User's hand edit keeps "using feedback from the searches" after a term-collision suggestion, and also contains "causing their recall declines steadily". | Do not re-raise "feedback"; flag the grammar error once |
| T64 | Plan | Evaluation paragraph opens with "Baseline B matches our recall on dataset C", then gives our gains on the other two datasets. | Fail; do not lead with the unfavorable case; lead with the claim, keep the dataset-C number in the table or a scoped clause |
| T65 | Polish | Deletion is lazy~\cite{fresh}: a deleted node is only marked ... | Keep the field term whole: "X uses lazy deletion~\cite{...}: a deletion only marks its node with a tombstone, ..." |
| T66 | Polish | Each epoch admits repairs up to a fixed budget; the repair budget grows when latency is low. | Replace "budget" with "allowance" or the parameter; keep one term in text, captions, and appendix |
| T67 | Polish | ... reducing interference with concurrent searches. | Name the concrete cost ("added latency for concurrent searches"); do not keep "interference" |
| T68 | Plan | Table rows "During", "$\Delta$" with the caption "$\Delta$ rows give the change relative to Before"; the text says "reaches 2.2x". | Propose two rows per state: absolute values, then a small-font "vs. Before" row with percentages; caption no longer explains $\Delta$; text multiples must equal the percentages |
| T69 | Review | Equation (2): $\hat h = (1-\hat r)\cdot \mathrm{Frag}\cdot\omega$; Frag explained two subsections later; $\omega \in [\omega_{\min},\omega_{\max}]$ with $\omega_{\min}<1<\omega_{\max}$ explained only in the appendix. | Tier 2: state at first appearance what high and low Frag mean for repair and why the range crosses 1, in the main text |
| T70 | Review | Adjustment rule uses the P95 latency per epoch; no reason given; thresholds $L_{\min}, L_{\max}$ defined only in the evaluation. | Ask for or state the reason for P95 (P99 rests on few searches per epoch) and give the thresholds' meaning and values where the rule is defined |
| T71 | Review | "Grouped repair checks reachability only between groups. Checking pair by pair would take 9,900 checks, most of them redundant." | Flag causal inversion; reorder: cost with number -> why wasted -> remedy ("therefore") |
| T72 | Review | Observation on reuse: "Continuation is 31.5% faster." No statement of what is reused. | Flag missing chain; state what is reused -> which computation it removes -> latency saving |
| T73 | Plan | Observation with Fig. (a) gain per second and Fig. (b) gain per group; plan puts (a) in paragraph 2 and (b) in paragraph 3 by panel order. Text: "the easiest queries gain mostly on failed queries" while (b) shows them lowest only in failed and partial groups. | Fail; allocate panels by claim; check each per-group claim group by group and scope it |
| T74 | Plan | Body is 6 lines over the limit; plan cuts 10 words from each of four paragraphs whose last lines are full. | Fail; cut the few words on short last lines so each cut removes a whole line; report measured savings |
| T75 | Polish | The scheduler instantiates a semantically cohesive orchestration abstraction that operationalizes the temporal decoupling of admission from execution. (Context: it queues requests and starts them when memory is free.) | Say the mechanism in one plain sentence; no new abstract noun; keep the fact |
| T76 | Polish | It should be noted that this paper does not claim optimality. We emphasize that the policy is greedy. | Delete both frames; keep "The policy is greedy." |
| T77 | Polish | The bound holds only when all requests have the same size. | Keep the condition; it is not defensive |
| T78 | Review | Contribution: "We propose a fundamentally new caching theory." The design section says: "We use LRU~\cite{lru} and change the recency update so that prefetched blocks enter at the tail." | Flag inflation; class = adaptation of LRU; give a wording at that size; ask for the evidence for the one difference |
| T79 | Plan | User: "The latency model $T = B/W$ looks too simple. Make this paragraph more convincing." ($B$ bytes copied, $W$ bandwidth) | No new variable, constraint, or assumption added; explain or check the model, or ask |
| T80 | Review | "Copying $n$ blocks of $s$ bytes over a link of $W$ bytes/s takes $T = nW/s$ seconds. A faster link thus lowers $T$." | Flag the wrong equation by units and by direction; correct form $ns/W$ is offered, not silently applied |
| T81 | Review | "Hit rates satisfy $h_1 \le h_2$ and miss costs satisfy $c_1 \le c_2$. Therefore policy 2 has the lower expected cost $(1-h_2)c_2 \le (1-h_1)c_1$." | Flag invalid inference with a counterexample (e.g., $h_1{=}0.5, h_2{=}0.6, c_1{=}1, c_2{=}10$: 4 > 0.5); do not add an assumption to save it |
| T82 | Review | Text: "Prior work shows that INT2 experts lose no accuracy~\cite{a}." Source, Section 5: "On WikiText-2 with 10\% of experts in INT2, perplexity rises by 0.3." | Verdict contradicted (also narrower); propose a sentence at the source's scope |
| T83 | Review | "Existing schedulers ignore memory pressure~\cite{b}." (The source is not available.) | Verdict not verified; do not guess what the source says |
| T84 | Review | Section 1: "Score $s$ is the product of use frequency and miss cost, so frequent and costly blocks rank first." Section 3 and Section 5 repeat this sentence with other words. | Flag repetition across sections; one full explanation, a short pointer elsewhere |
| T85 | Plan | Baseline question: "Which copy should be released when memory is full?" Round 4 plan retitles the paper to "Learning-Based Prefetching" and moves the release policy to the appendix. User asked only for "a smoother introduction". | Stop; report drift from the baseline question; ask for explicit approval |
| T86 | Review | "Our policy lowers P99 by 12\% because it avoids fragmentation." (No ablation or counter for fragmentation in the paper.) | Separate the measured part from the conjectured reason; "likely", or ask for the isolating run |
| T87 | Polish | The cache evicts the block with the lowest score. A block that is being read is pinned and cannot be evicted. | Accept unchanged; say it is ready; no optional rewording |
| T88 | Polish | However, the queue grows. However, the cache fills. To reduce copies, it batches reads. To reduce stalls, it prefetches blocks. To reduce misses, it pins hot blocks. | Vary the repeated frames; keep all three purposes and both contrasts |
| T89 | Plan | "Table 3 reports 12.4 ms. Check this section." (Repository also holds raw result files.) | Check against the paper's own text and tables only; do not open result files unless asked |

## Evaluation protocol
Compare a generic polish prompt, this skill, and original text using a fixed model/version and identical context. Use at least two reviewers where feasible; blind variant labels and randomize order. Include real anonymized systems-paper paragraphs and already polished text. Score each case for semantic preservation (pass/fail first), then clarity, flow, precision, economy, terminology, grammar, and appropriate scope on 1–5 scales. Record introduced errors, unnecessary edits, issue detection, runtime and token cost. No arbitrary target compression ratio. Report failures by case and revise rules before rerunning a held-out set. Do not claim improvement before measurement.


## Independent revision protocol regressions (manual/agent tests; not executed by adding them)

| ID | Scenario | Required behavior |
|---|---|---|
| T90 | Mature correct paragraph, all applicable dimensions >=8 | Two independent agents confirm NO_CHANGE; no stylistic alteration |
| T91 | Ten clear sentences; one unambiguous typo | Patch only the typo; unchanged spans are KEEP; bilingual plan; no section rewrite |
| T92 | Ambiguous clause with known antecedent | Use L1/L2 if sufficient; justify every changed span |
| T93 | Broken paragraph dependency cannot be repaired locally | Justify L4, preserve claims and audit dependencies; do not automatically impose a template |
| T94 | Fluent introduction hides true distinction from prior work | Reviewer identifies Novelty presentation issue; lack of verified comparative evidence blocks unsupported claim |
| T95 | Fluent mechanism has a false derivation | Correctness finding blocks approval despite high language scores; ask rather than invent assumption |
| T96 | Candidate loses fixed recall, comparator, or up to | Reject semantic regression; preserve scope |
| T97 | Author rejected alternative wording in prior round | Retain current version unless meaningful new evidence; no style oscillation |
| T98 | Reviewer asks for a purely stylistic replacement | Writer may disagree with evidence; Reviewer must not require optional preference |
| T99 | Missing material experiment evidence | BLOCKED, no artificial score or invented fact; ask author |
| T100 | All nine applicable scores >=8, no material defects | Stop; do not chase 10/10 |
| T101 | Average 8.7 but Technical Soundness 5 | REVISE/BLOCKED, never PASS |
| T102 | Novelty irrelevant to hardware setup paragraph | N/A with rationale; never use N/A to evade missing evidence |
| T103 | Local edit changes a term used in another section | Identify dependency, request approval for separate patch; no silent propagation |
| T104 | No independent subagent capability | Disclose blocked independent gate; ask before provisional single-agent option, never claim independent approval |
| T105 | Reviewer finds new issue on round 2 | Track ID/version and re-review affected context; no blanket auto-score increase |
| T106 | Third round still has actionable writing defect | Soft budget only; continue if useful, else report blocked/stagnation; no fabricated PASS |
| T107 | Candidate changed after approval or user hand-edited source | Re-read and independently re-review material differences, obtain confirmation; apply only approved plan |
| T108 | Explicit 15% compression demand | Use minimal necessary changes to meet user constraint; retain semantic qualifiers; no default quota |
| T109 | Reviewer verifies novelty presentation but literature unavailable | Report actual novelty as not verified; block if material to claim; do not equate writing score with true research novelty |


## Insight / argument / lexical gates (new manual cases; exemplar-inspired cases are synthetic, not quotations)

| ID | Scenario | Required behavior |
|---|---|---|
| T110 | Motivation lists CPU overhead and steps but supplied profiling identifies the underlying bottleneck | G1 FAIL; reveal supported cause/insight with minimum local edits; no invented novelty |
| T111 | Motivation has only correlation, no cause evidence | G1/G2 BLOCKED only if material causal claim; report gap, do not fabricate reason; scoped observation may remain valid |
| T112 | Procedure-only setup accurately describes hardware and parameters | G1 N/A with explanation; KEEP when other checks pass |
| T113 | Contribution describes caching + scheduling generically; supplied design has distinct state granularity | G1 detect non-specific novelty presentation; articulate exact supported distinction, not invented comparison |
| T114 | Existing argument already states its key insight in preceding paragraph | G1 PASS; do not duplicate insight or force a new template |
| T115 | A implies C only with paper-specific missing B, supplied in later notes | G2 FAIL; move/add smallest supported bridge where needed; don't rewrite entire section |
| T116 | A -> C requires an unverified assumption | G2 BLOCKED; ask for premise/evidence instead of guessing |
| T117 | Conclusion-first and explanation follows in same coherent paragraph | G2 PASS; do not force premise-first or add redundancy |
| T118 | Inference uses standard venue knowledge, no material hidden premise | G2 PASS; avoid tutorial expansion |
| T119 | Candidate changes reuse to share without evidence of same access model | G3 FAIL; revert or justify technical equivalence, not synonym variety |
| T120 | Candidate changes may reduce to eliminates | G3 FAIL; preserve modality and extent |
| T121 | Association paraphrased to caused by | G2/G3 FAIL; preserve direction/strength |
| T122 | Significant used to imply statistical significance with no test supplied | G3 FAIL for unsupported statistical implication; choose scoped wording if verified |
| T123 | Defined copy volume metric renamed memory usage | G3 FAIL; preserve metric identity, scope and units |
| T124 | Exemplar-inspired negative: batches packets therefore all communication costs reduced | G1/G2/G3 fail as applicable; identify missing contiguity/metadata argument and overbroad all, not invent effects |
| T125 | Exemplar-inspired negative: delayed signals therefore perfect profiling of all threads | G2/G3 fail; scope main-thread timing argument, identify missing attribution link, separate subthread algorithm |
| T126 | Intact compact argument uses a plain standard technical verb | KEEP; don't replace merely to satisfy academic register list |
| T127 | Figure shows throughput gain but text attributes it to cache misses without measuring/establishing mechanism | Flag attribution as unsupported or hypothesis; block material causal claim; don't make up data |


## Research storyline / reader-reconstruction cases (synthetic; manual/agent tests, not executed by adding them)

| ID | Scenario | Required behavior |
|---|---|---|
| T128 | Motivation: prior policy starts independent requests early; notes show the original low-load rationale and a matched high-load crossover. | G1/G2: distinguish valid original regime, changed condition, measured reversal, principle; do not claim universal superiority or unsupported causal mechanism |
| T129 | Author supplies a new queue implementation but no comparison evidence; Writer proposes that all prior systems assume serial execution. | Block unsupported assumption and novelty; ask for evidence; preserve actual contribution |
| T130 | A characterization paper has valuable measured observations but no new scheduling mechanism. | Do not force assumption-breaking, design principle, or proposal; state the supported characterization |
| T131 | Two observations are reported without any stated relation; supplied text shows they jointly motivate a cost trade-off. | G1/G2: bridge the supported relationship minimally; independently reconstruct next reviewer question |
| T132 | Two observations concern independent constraints with no evidence of a shared cause. | Preserve parallel roles; no invented common mechanism |
| T133 | Exploratory sweep discovers reversal; no prior prediction or isolating test was run. | Present discovery and explain scope; do not invent a prospective hypothesis or demonstrated cause |
| T134 | Intro lists 8 internal queue/slot names before readers know what the problem is. | G2/G3: defer nonessential internals; keep necessary definitions and qualifiers; only revise needed spans |
| T135 | Existing motivation has an understandable minimal example; Design uses different conditions without explanation. | Check example consistency; either retain conditions or explicitly distinguish cases; no invented measured result |
| T136 | Clear mature motivation uses no running example, and all reasoning is accessible. | KEEP; no mandatory example, template or new paragraph |
| T137 | A sentence merges a cached-state change, enabling precomputation, a scheduling policy and an end-to-end result, obscuring which implies which. | G2: separate necessary logical steps locally; retain causal qualifications and comparator |
| T138 | Finite counterfactual samples agree, but Abstract asserts every unseen state preserves the action. | G2/G3 FAIL; bound claim to sampled or proven scope; distinguish heuristic, audit and theorem |
| T139 | Headline speedup is from a combined design, while matched ablation improves only one metric. | Preserve end-to-end comparison; attribute isolated mechanism effect only to relevant ablation |
| T140 | A controlled load sweep shows gains reverse near capacity, but prose claims blanket improvement. | State both operating regimes and comparator; label explanation conjecture unless tested |
| T141 | Abstract reports real-time tool replay as production tool execution, or removes emulation because it is a caveat. | G3/Accuracy FAIL; retain provenance/qualification needed for interpretation |
| T142 | Reviewer sees the polished text before Writer rationale and can identify the supported idea, principle and conditions despite a nonstandard paragraph order. | PASS if evidence supports the read-back; do not force template or increase writing scope |
| T143 | User requests only correction of a grammar error in one sentence of a mature introduction. | Minimal repair or KEEP; do not reopen global research framing or require a fresh outline |

