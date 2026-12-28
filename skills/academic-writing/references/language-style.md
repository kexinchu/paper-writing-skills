# Language style

Use natural technical English: direct, unembellished, precise. Prefer 'use' over 'utilize' when equivalent, 'to' over 'in order to', and concrete verbs over empty verb–noun constructions. A technical noun such as graph traversal or memory allocation is not needless nominalization.

## Practical checks
- Delete empty introductions ('it is worth noting that') unless they perform a genuine contrast or qualification.
- Use precise entities and actions: the scheduler dispatches tasks; the cache evicts entries. Do not infer the actor if unknown.
- Prefer specificity supported by supplied facts. If 'substantial overhead' lacks a metric, flag it rather than inventing a number.
- Preserve comparators, units, quantifiers, hedges, negation, conditions and temporal ordering.
- Keep lists syntactically and conceptually parallel. Avoid editing contributions into stronger claims merely for parallelism.
- Make pronoun antecedents clear; repeat a technical term if needed.
- Use punctuation to clarify structure. Avoid stacked semicolons or dashes. Parentheses are reserved for section/figure/table pointers, citations, first acronym definitions, class member lists, and hardware specs; move explanations, examples, extra numbers, and alternative names into the main clause or a separate sentence ("raises P99 by 5.2%, from 25.19 to 26.50 ms").
- Use tense to reflect status: completed experiments, present system behavior, planned work. Match venue and author conventions.
- Prefer readable sentences, not a fixed word count. Split only when the relation stays clear.
- Avoid promotional and generic AI prose: sweeping opening claims, stacked adjectives, redundant conclusions, formulaic 'despite recent advances' openings. Such phrases are not automatically errors.

## Technical lexical semantics
Run [lexical precision](lexical-precision.md) for changed high-risk wording and material ambiguity. Select vocabulary based on the actual operation, metric, scope, causal implication and evidence. The following register examples are contextual alternatives, not unconditional replacements; do not mechanically formalize a precise or domain-standard word. Do not replace canonical terms merely to avoid repetition, or introduce stronger technical claims.

## Ambiguity and register
- **One reading only.** Reread each sentence for a second parse: a pronoun or "this/that/it" with two candidate antecedents, "this input" after a new noun has intervened, a modifier that can attach to two nouns, "only" in a position that changes scope, a negation whose scope is unclear, "A or B and C", "by resuming X rather than restarting it and connecting Y" (write "and by connecting Y"). Also flag an ordinary word that is a paper term with another meaning ("feedback from searches" when "feedback admission" is a mode), and a word used to criticize prior work that the text then applies to its own method ("rather than periodic ... periodically removes"). Rewrite until one reading remains; repeat the noun instead of a pronoun when needed. A determiner such as "such a hit" or "this attack" needs the noun itself earlier, not only a paraphrase ("a request that reuses cached text" does not introduce "hit").
- **No colloquial wording.** See "Academic register" below.
- **Field-standard terms and metrics only.** Use the name readers of the venue already know (time to first token, hit rate, resident memory, false-positive rate, attack success rate). Do not coin a synonym for an established term, do not borrow a word from another field that suggests a different meaning, and do not name a metric informally ("cache wins", "probe cost"); if the paper needs a new metric, define it once with its unit.
- **Internal labels stay internal.** Code names, variable names, experiment-script names, and lab shorthand ("helper", "store", "residual") need a plain-words definition at first use or a standard replacement.

## Conflict examples
Active voice loses to topic continuity. Synonym variation loses to technical identity. Concision loses to a necessary condition. Strong prose loses to evidence boundaries. A requested word limit that cannot be met without loss should be reported, with the best safe version provided.

## Academic register
Read every sentence of the requested scope, including abstract, appendix, captions, legends, and axis labels. The lists below are examples, not a complete list; a keyword or regex search supplements the read and never replaces it. Flag anything that reads like speech even if it is not listed.
- **Casual quantity and degree words**: a lot of, lots of, tons of, a bit, a few (without a count), pretty, really, super, way more, huge, big, tiny, nice, okay, basically -> substantially, considerably, several, slightly, markedly, or the number.
- **Broad verbs and phrasal verbs**: get, make sure, figure out, deal with, come up with, look at, end up, pay off, boil down to, keep up with, go up / go down -> obtain, ensure, determine, address, propose, examine, eventually, justify its cost, reduce to, match, increase / decrease.
- **Verb + particle**, the most often missed class; use one precise verb:

  | Phrasal verb | Replacement |
  |---|---|
  | stand in for | serve as a proxy for / represent |
  | leave behind | leave / retain / yield |
  | go through | pass through / undergo |
  | fall behind | lag behind |
  | carry over | transfer / generalize |
  | level off | plateau |
  | set up | configure |
  | turn out | prove |
  | show up | appear |
  | pick out | select |
  | try again | retry |
  | come with | be produced by |
  | be back at | recover to |
  | on top of | in addition to |

- **Progressive and light verbs**: keep + -ing (keeps growing -> continues to grow); go / come / get / let as main verbs (repair goes where ... -> repair is directed to ...; lets X accumulate -> allows X to accumulate); casual verbs such as hand out, kick in, for free, judge.
- **Vague nouns**: thing(s), stuff, way (for a method), kind of, sort of -> mechanism, component, approach, technique.
- **Other speech forms**: contractions (don't, it's); second person "you"; sentence-initial So / And / But; exclamations or exaggeration; anthropomorphism (the index wants / likes).
- **Words a systems reviewer reads as non-technical or vague** (replace by default in every paper):

  | Word | Replace with |
  |---|---|
  | budget (repair budget, latency budget) | allowance, limit, cap, or the parameter itself (efSearch, repairs per epoch). Keep only a fixed field term the venue uses as a name, such as "privacy budget" |
  | interference | the concrete cost: added latency, lock contention, CPU taken from searches |
  | gap (when not a defined quantity) | the measured difference: "recall stays 2 points lower", "the difference between A and B" |
  | minority / majority (for a share of queries) | a small fraction / most, or the percentage |
  | heavy-tailed (without a distribution) | "a few searches wait much longer", with the percentile |

- **Fixed terms stay whole.** A field term (lazy deletion, tombstone, admission control, beam search) is never split into a predicate or paraphrase ("Deletion is lazy", "the deletion is done lazily"); write "X uses lazy deletion: ...". The same holds when shortening a sentence.
- **Generic AI words**: delve into, tapestry, pivotal, underscore, showcase, realm, testament, intricate -> investigate, demonstrate, address, mitigate, or a concrete verb.
- **AI-flavored structures** (flag even when every word is fine): colon reveals ("The answer is simple: ..."); staged openers ("At one end ...", "The first condition ... The second ..."); either/or rhetoric; semicolon chains and parallel "X ...; Y ..." pairs; summary beats that restate the next sentence ("The measurements confirm this."); slogans repeated verbatim across sections; three or more identical clause frames in a row; repeated "even when / even if / even with" in one paragraph. A deliberate two-way contrast with distinct content is not a defect.
- **Defensive frames**: "this paper does not ...", "it should be noted that", "we emphasize that", "we do not claim", "this does not mean", "admittedly", "to be clear". Delete the frame and state the fact. If only a denial is left, delete the sentence, unless a claim would then be false; in that case put the condition into the claim.
- **Repeated frames across paragraphs.** After a multi-paragraph edit, list the first four words of each paragraph and the opener of each sentence. When one frame ("To X, it Y", "However,", "Thus we", "This shows that") opens more than two paragraphs or a third of the sentences in a section, recast some of them. Keep every contrast, cause, and purpose: replace "However" with another contrast ("but", "yet", "whereas") rather than "and", and if a contrast has no visible counterpart, keep the word and ask. Examples and templates in these skills fix the order of ideas, never the wording.
- **Chinglish and overload**: word-for-word translation, needless passive voice, sentences over about 35 words with nested clauses.
- **Grammar and parallelism**: subject-verb agreement ("Figure 2 demonstrate" -> "demonstrates"); compared items in the same form ("selecting by A is superior to selection by B" -> "selecting by A ... selecting by B"); vague frames such as "in terms of" and "is superior to" -> name the metric and the direction ("yields more gain per second than").
- **Keep**: fixed technical terms (lookup, fallback, warm-up, back off, scale out, tradeoff, roll back), and spend / pay for resource use ("spends 0.15 core-s/s"), but not repeatedly in one paragraph.
- **Replacement rule**: the new word must be more precise, not just more formal; never a generic AI word or a needlessly rare word; prefer the number or the technical term.
- **Direction trap**: "substitute A for B" means A replaces B and is often reversed; for "approximately represents", use "serve as a proxy for" or "represent".
- **Self-check**: rerun this list on every rewrite and replacement before returning it.
