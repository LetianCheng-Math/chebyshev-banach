# When are the Chebyshev sets precisely the nonempty closed convex sets?

**Research draft · Letian Cheng · 18 December 2026**

[Paper](output/pdf/paper.pdf) · [LaTeX](paper.tex) · [Checks](check.py) · [Prior work and branch search](literature/README.md) · [Proof audit](AUDIT.md)

A Chebyshev set has a unique nearest point from every point in the ambient space. In Euclidean space this property characterizes nonempty closed convex sets. The draft gives a classification in the given norm of an arbitrary real normed space.

**Theorem 1.** Every infinite-dimensional reflexive strictly convex real Banach space contains a nonconvex Chebyshev set. For every $\eta>0$ one can take the complement of an open convex set $U$ satisfying

$$
B_X^\circ\subseteq U\subseteq (1+\eta) B_X^\circ.
$$

Intersecting this Chebyshev set with the closed ball of any radius $R\geq 1+\eta$ about zero gives a bounded nonconvex Chebyshev set. In particular the result applies to all infinite-dimensional real $L^p$ and $\ell^p$ spaces with $1<p<\infty$.

**Theorem 2.** In a real normed space the two classes coincide exactly when the space is finite dimensional, strictly convex and smooth. The proof includes the incomplete case.

## What the construction does

The dual unit ball carries a bounded continuous convex penalty. The penalty has a strict midpoint inequality for every pair of distinct sphere points. From any interior point there is a segment to the sphere along which the penalty stays constant, with a two-sided quadratic estimate at the initial point. A linear functional minus the penalty therefore has exactly one maximizing point on the sphere. This selects the direction to the nearest point.

The starting ideas of a sphere maximizer and a first successful test come from [Bardamov and Skvortsov](https://arxiv.org/abs/2612.13653), who treated Hilbert spaces. The present construction uses a basic sequence in the dual, linear identities between dyadic hats and translates of smaller balls along rays. It allows arbitrary density character and does not require smoothness of the ambient norm.

[Singer's Problem 7](https://www.numdam.org/article/SC_1966-1967__6_2_A2_0.pdf#page=6) asks for the classification with the single implication from Chebyshev to convex. The paper settles that implication throughout the reflexive strictly convex class and the two-way classification for all real normed spaces. The general one-way classification remains outside its scope.

## Verification

Run `python check.py` with SymPy for symbolic and exact rational calculations. To rebuild the PDF run `python build.py` with pdfLaTeX and the Python packages pypdf, reportlab and PyMuPDF. The proof does not depend on these programs.

The draft has undergone an internal proof audit and has not received independent peer review or formal proof verification.
