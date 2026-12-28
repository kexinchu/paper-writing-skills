# Minimum necessary revision

Apply to every revision, including explicit requests to rewrite. A broad reading scope is not broad editing permission. The optimization objective is to resolve identified defects within the authorized scope with the least disruption, not to maximize stylistic change.

## Choose smallest sufficient edit
- L0 KEEP: no material defect; retain exactly.
- L1 phrase/token: fix a word, term, typo, or short phrase.
- L2 clause: fix one local syntactic, technical, or logical relation.
- L3 sentence: lower levels cannot resolve the defect.
- L4 paragraph: demonstrate why sentence-level edits cannot restore the argument or information flow.
- L5 section: demonstrate a structural problem that local paragraph repairs cannot solve; remain within user authorization. If not authorized, propose and ask.
For a draft with no prior text, these levels apply to subsequent revisions, not initial composition. Explicit compression, venue requirements, and author requests are valid defects/constraints; they do not license arbitrary rewriting.

## Change contract
For every changed span, record an ID, exact location and original text, operation (REPLACE/INSERT/DELETE/MOVE), exact proposed text or destination, level, defect, reader/research impact, affected quality dimensions, why a smaller edit cannot fix it (required for L3–L5; obvious for L1/L2), evidence and preservation checks. State why the edit is necessary: reverting it would leave the identified defect or violate an explicit requirement. A stylistic alternative, novelty of phrasing, or merely being shorter is insufficient. Retain unchanged text verbatim; group contiguous KEEP spans in the plan. A deletion audits all dependent definitions, qualifications, claims and citations; a move audits dependencies and attribution.

## Guardrails
- Preserve the current author-approved text and its strengths. Do not reapply rejected suggestions, unless new material evidence or a factual/grammatical issue justifies reopening it once.
- Keep sentence and paragraph order if it works. Do not force any section template onto a mature paragraph; use templates for diagnosis or authorized composition.
- Compare candidates to the current text and the original approved research baseline. Never trade semantic accuracy, technical scope or evidence for concision. Do not set a default percentage cut or word count target.
- Inspect related sections for consistency, but propose dependent cross-section edits with reasons; never silently propagate outside the approved plan.
- If all applicable quality dimensions meet the gate and no material defect or explicit requirement remains, return KEEP / NO_CHANGE. Do not pursue a 10/10 for its own sake.
- Reviewer challenges every unjustified or oversized change and can request rollback to original. Writer may disagree with a preference using specific evidence.

See `revision-ledger.md` for longitudinal stability and `multi-agent-workflow.md` for the approval protocol.
