# Checking the construction

These notes identify points at which the proof could fail if one weakened a hypothesis or silently changed a topology.

## Coordinates and tests

1. **No basis of the ambient dual is required.** The coordinate functionals are total only on the closed span $Y$ of the basic sequence. Use equality for the strictly convex quotient penalty before deducing equality of dual vectors from their coordinates. The annihilator of the dense test space is zero because the preannihilator of $Y$ cuts out $Y$ in the reflexive dual.
2. **Local identities must determine a single direction.** At a nondyadic point a rational-linear functional on the affine germs could assign an extra slope. The relation for the adjacent hat forces that slope to be evaluation, with error bounded by $4\|d\|2^{-n/2}$. At a dyadic point each one-sided slope is killed separately. At 1 only the left germ occurs. At 0 every individual hat vanishes on a neighborhood.
3. **The zero set is exact.** The sum of the smaller ball and the ray is norm closed because a converging sequence in it has bounded ray parameters. Strict separation of a point from this sum produces a functional nonpositive on the ray. If the value is zero, perturb before using density, preserving the positive separation margin. Relative intervals allow the endpoint 1.
4. **A supremum need not be attained.** When translating in the direction with parameter $s$, all terms capable of exceeding $s/2$ are unchanged. The previous positive supremum is at least $s$. Thus it is unchanged in either direction, even if it was approached only in the limit.

## Convexity and maximizers

- Each summand used in a joint convexity estimate has a fixed affine functional of the dual variable. The positive part is squared so its first derivative agrees at a switch. The uniform semiconvexity and parameter Lipschitz estimates survive suprema.
- The estimate on the two signed gaps uses $x=|x|-2\max(0,-x)$. The losses 10 and 20 yield 60. The factor 12 in the series gives $12(60+10)=840$ and $12-10=2$. The geometric series is absolutely convergent, including after shifting indices.
- If equality holds for a midpoint, the gaps of every parameter and of its square vanish. This first fixes all the parameters. Only then are the remaining gaps sums of nonnegative quadratic gaps.
- For an interior point, every earlier parameter stays fixed for both signs of a small displacement. At and after the first zero the parameters are bounded by $h^2\|e\|^2$. The bound is uniform in the stage index, so it controls the infinite tail. For positive displacements in the ball these parameters vanish identically.
- A maximum exists by weak compactness and weak upper semicontinuity. A norm continuous convex function on the closed ball has weakly closed sublevel sets by separation. A maximizer in the interior need not be unique. Its two-sided estimate forces the linear part to vanish on the chosen direction, giving a maximizer on the sphere. The strict midpoint inequality then prevents two sphere maximizers.

## Metric conclusions

Norm attainment of a dual unit functional follows from reflexivity. Strict convexity of the original space gives a unique norming unit vector. For a competing nearest point the sphere maximizer there must also maximize at the starting point, forcing the same unit vector. For the truncated example, all points at level one lie within the truncating radius. Points outside the truncating ball have a unique radial projection already belonging to the set.

The proof uses the auxiliary renorming theorem solely on a quotient. The metric, the support functions and the ball where the tests operate all retain the original norm. The classification also uses James's theorem after establishing completeness and the finite-dimensional Brouwer fixed point theorem.

## Local calculations

[check.py](check.py) checks the second derivative identity symbolically, recomputes the rational coefficients and verifies the dyadic identities on 6,078 samples and 2,026 knots. These tests supplement the arguments for all parameters in the paper.
