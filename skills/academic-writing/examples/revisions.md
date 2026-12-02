# Worked examples (synthetic; not research findings)

## Local polish
Before: In order to reduce the latency of the search process, the scheduler is capable of overlapping GPU computation with SSD reads.
After: To reduce search latency, the scheduler can overlap GPU computation with SSD reads.
Why: retains goal and capability rather than asserting measured improvement.

## Information flow
Before: The runtime tracks ready tasks. A revision may invalidate pending tasks. The runtime maintains an epoch for each task to detect invalidation after a revision.
After: The runtime tracks ready tasks. A revision may invalidate pending tasks. To detect such invalidation, the runtime maintains an epoch for each task.
Why: makes the purpose of epochs explicit without adding a new mechanism.

## Passive voice
Before: The index stores candidate vectors. These vectors are fetched by the search engine before distance computation.
After: The index stores candidate vectors. The search engine fetches these vectors before distance computation.
Alternative: retain the original passive if vectors are the continuing topic. Neither voice is intrinsically superior.

## Evidence gap
Before: Our method is the first to eliminate all GPU idle time.
After: retain the claim pending author input (or leave the span unchanged in a larger edit).
Separate finding: first and all require novelty and comprehensive evidence; suggest narrowing only after checking results and related work.

## No-op
Before: The scheduler dispatches a task only after all its dependencies are satisfied.
After: unchanged. It is clear and contains a meaningful necessary condition.

## LaTeX
Before: In order to measure recall, we use the procedure in Section~\ref{sec:eval} and fix $k=10$~\cite{method}.
After: To measure recall, we use the procedure in Section~\ref{sec:eval} and fix $k=10$~\cite{method}.
Why: preserve math, citation and reference association.
