# Prior work and scope

## What is established in the literature

- [Fletcher and Moors, Chebyshev sets](https://doi.org/10.1017/S1446788714000561) survey the finite-dimensional results and the work of Klee, Efimov and Stechkin. The history of the convexity question reaches the 1950s. We do not attribute the exact two-way classification in this draft to a conjecture stated then.
- [Singer, Problem 7, 1966–67](https://www.numdam.org/article/SC_1966-1967__6_2_A2_0.pdf#page=6) asks for the spaces where every Chebyshev set is convex. He also discusses weak closedness and approximative compactness in smooth uniformly convex spaces. The one-way classification in spaces with no strict convexity or reflexivity hypothesis is beyond this draft.
- [Narang, Chandok and Gupta, Section 5](https://doi.org/10.2478/amsil-2025-0003) discuss the Day–James theorem and finite-dimensional coincidence. The nonempty closed convex sets are all Chebyshev exactly under reflexivity and strict convexity. This singles out the class for which the reverse implication decides equality.
- [Bardamov and Skvortsov, arXiv:2612.13653v1](https://arxiv.org/abs/2612.13653) give the Hilbert-space constructions. Their [Lean files](https://github.com/iuraskvortsov/chebyshev-hilbert-lean) concern Hilbert spaces. Their sphere-maximizer argument and first successful test motivate Sections 2–4 of this draft. No claim to priority for the Hilbert counterexample is made.

## What this draft adds

Theorem 1 treats every infinite-dimensional reflexive strictly convex real Banach space in its given norm. It works in the dual, takes directions from a basic sequence, recovers them from local identities, and translates smaller balls along rays to get the zero sets of the tests. This leads to a two-way classification in Theorem 2 and explicit minimizing sequences in Corollary 8.

The searches included English and Russian terms for convexity of Chebyshev sets, Klee caverns, reflexive and rotund spaces, coincidence of the two classes, and the December 2026 preprint and its authors. The [Bregman example](https://github.com/NikolSavova/bregman-chebyshev-counterexample) concerns a different divergence. The search did not identify a matching proof of the general Banach-space theorem. The recency of the Hilbert preprint makes simultaneous work particularly plausible.

## Public code search on 18 December 2026

[Branch heads](branches.tsv) records the 146 public tips in a targeted sample of 10 repositories, including 136 nondefault branches. The sample includes all advertised branches at the time of the queries for [MathNotSlop](https://github.com/alexlegeartis/MathNotSlop), [mathematical-research-notes](https://github.com/chuyangchen-math/mathematical-research-notes), [solved-conjectures](https://github.com/1337isnot1337/solved-conjectures) and [solved-problems](https://github.com/Toolbloxindex/solved-problems). The sample was shared with a second search in approximation theory.

The search compared the checkout references to the public branch listings and inspected the files at those tips. It matched keywords against decoded text and extracted PDF text, deduplicating identical blobs. It did not inspect every historical commit, use OCR on scanned pages, or cover every public repository. The branch list supports reproducing the sample. Repository indexes, title searches and keyword matches can all miss relevant work. No claim of exhaustive priority follows.
