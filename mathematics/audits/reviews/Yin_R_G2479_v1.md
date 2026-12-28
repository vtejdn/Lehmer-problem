---
author: Yin
---

# Rational projections of reciprocal polynomials with smaller measure

<a id="finding"></a>
## Independent review of the full argument

At 2026-12-28T10:03 UTC I found all the claims in [C910 v17](../../claims/Yin_C_G0910_v17.md#origin) supported at the stated scope.
I reviewed the working file supplied on 28 December 2026 before its assessment, with SHA-256 `620E1311DA1CAF9549F6C6F69E3FA137F92A80AF1AD6631FC8CEA81A4622B3C0`.
I was a separate agent for Yin with no role in proof development.
I formed and reported my first findings from the fixed text and the relevant mathematical inputs before consulting assessment decisions or earlier reviews.
I received no development discussion, draft or author defense.
This review concerns an intermediate result and makes no Task completion judgment.

### The projection test and the order of choices

In descending degree, \(z^g(z+z^{-1})^i\) has top coefficient one at \(g+i\), so the change on free coefficients is integral with integral inverse.
For odd degree multiplication by \(z+1\) and exact monic division preserve integrality after every scalar clearing of denominators.
The extra root has measure contribution zero.
A primitive integral linear form takes all integer values on the lattice.
Matching an observed value allows the lattice point to depend on the map and to be far from \(Q\).
At a strict record, an integral witness of the same degree and smaller positive measure would contradict minimality through that degree.
The least denominator makes the cleared polynomial primitive and adds \(\log q\) to its total logarithmic measure.

The signs of the interpolation denominators agree with the imposed signs.
The leading coefficient gives the sum of the weights, and the intervals account for all \(g\) roots.
The last root alone contributes, with strictly increasing measure on \((2,\lambda)\).
At \(t=\lambda\) exactly the last weight of \(Q\) vanishes.
After fixing the neighborhood and grid, choose \(N\) first and then any prime \(q>N^g\).
The cube argument gives \(1\le r\le N^g\), and \(q\nmid r\) together with primitivity of \(w\) prevents \(rw/q-k\) from being integral.
Its least denominator is \(q\).
Evaluation at \(\lambda\) is injective on rational shifts of degree below \(g\), so one sign gives strict positivity there.
Every rational affine map of rank below \(g\) has a primitive integer vector in the kernel of its linear part.
The finite list allows a common threshold \(t_0\) for this \(q\) and all such maps, with \(t_0<t<\lambda\).
The affine constant cancels when comparing with \(Q-\epsilon k\).

### Decrease and uniformity

Simplicity excludes the branch points and makes real interior traces persist.
Implicit differentiation gives the trace velocity, and the derivative of \(\beta+\beta^{-1}\) in the logarithmic coordinate is \(\beta-\beta^{-1}\).
Conjugation combines the real parts into (3), and the interpolated data respect conjugation and give derivative \(-|E|<0\).
For a shift fixing the neutral traces, cancel each common simple zero in \(H/Q\).
This gives a bounded continuous ratio, so \(1+sH/Q\) stays positive and the first two derivatives of its logarithm are uniformly bounded for small \(s\).
For nonzero \(H\) the squared ratio has positive integral, giving the negative second derivative in (4).
When there are no neutral traces the bound on the ratio is uniform for a small coefficient ball.
Strict concavity gives smaller measure at one or both ends of every nontrivial symmetric segment about \(Q\) in that ball.
Positivity of the measure persists on a smaller ball.

For the general subspace argument, the ball of radius below \(1/2\) contains no lattice point except \(Q\), which is excluded from the open decrease set.
Thus its bounded grid supplies a finite list with exact prime denominator.
For any failing map, the nontrivial intersection of its linear kernel with \(D\) is rational and contains a primitive integer vector.
For a sequence of failures with primes tending to infinity, the integral defining forms of \(D\) take integer values tending to zero on \(H_j\).
This places the limiting unit direction \(v\) in \(D\).
For each fixed \(s,k\), rounding \(s/\|H_j\|_2\) gives error at most \(\|H_j\|_2/2\) along the normalized direction.
The varying maps take lattice values at all the approximants since their linear parts kill \(w_j\).
Even a multiple that loses the prime denominator lies outside the decrease set because it is integral.
Closedness of the complement therefore excludes the whole translated closure \(Q+G\).

The line space \(V\) of \(G\) lies in \(D\) because its lines have integral values under the defining forms.
An accumulation at zero in \(G\cap V^\perp\) would give another line there by the same rounding argument.
The orthogonal projection of any lattice point onto \(V^\perp\) lies in \(G\) because the complementary projection lies in \(V\subseteq G\).
Thus projected lattice points are uniformly separated when distinct.
Packing gives the claimed exponent \(g-\dim V<g\), also when \(V^\perp=0\).
Equal projections give a nonzero integer vector in \(V\), contradicting the assumed decrease on its line.
For (5), the real span of \(K\) intersects \(D\) in the real span of \(K_0\).
Both are rational spaces, so every rational direction in \(D\) is covered by (3) or (4).
The dimension bound is strict and gives one list per sufficiently large prime for all the indicated maps at the fixed input.

### Signed action and tests of the boundary

For \(H\in K\) the identity \(c\cdot d(H)=0\) is algebraic.
The integers \(c_i\) stay fixed under field automorphisms while the \(d_i\) permute with inversion signs.
Transposing the signed matrices gives the same group of matrices, hence all orbit relations.
Invertible evaluation and scaling preserve the rank of a rational basis over the splitting field, proving (6).
A nonempty proper support has a distinct translate by transitivity, giving two independent orbit vectors.
Together with the case without neutral traces this covers rank one for irreducible inputs with \(g\ge2\).

A reciprocal strict record is irreducible by the factor argument, and its roots are algebraic units because its constant term is one.
The degree descent in the record input rules out torsion ratios of distinct conjugates.
Thus the large-degree block theorem applies with \(d=2g\) and \(u\ll_M(\log(6g))^{212}\) at fixed measure bound \(M\).
In the independent inversion case irreducibility of the signed space forces the nonzero orbit span to have dimension \(g\).
In the oriented case the torsion product forces both signs in any active block.
A supported even permutation gives a nonzero difference of sum zero on that block.
Its translates span the entire sum-zero space there, and block transitivity gives dimension at least \(u(b-1)=g-u\).
This uses pure supported permutations on the chosen halves, which are supplied by the input.
Consequently (5) covers ranks below \(g-u\) in the oriented case and below \(g\) in the independent inversion case.
The denominator threshold can depend on the record.

In the quadratic example the integer value at \(3\) must stay zero by continuity, and the other root stays in \((-2,2)\).
For the quartic I checked the reciprocal expansion, the norm \(3\) obstructing a square in the quadratic field and the negative conjugate obstructing a square for the second discriminant.
These give degrees four and eight, and opposite roots coalesce upon squaring.
Parity pairs the two exterior contributions as stated.
Twice differentiating the trace equation gives \(a''(0)/a'(0)^2=2H'(a)/H(a)-Q''(a)/Q'(a)\).
After the logarithmic derivative correction the displayed numerator is \(4((a^2-3/2)^2+11/4)>0\) over a positive denominator.
Hence the second derivative of the sum is \(2f''(0)>0\), and the first derivative vanishes.
The rank-three map has kernel exactly \(\mathbb R H\), and its only possible integral output near \(Q\) is \(L(Q)\).
This obstructs strict decrease on that fiber without giving a strict-record example or resolving the unrestricted gap.

### Sources and limits

I checked the direct source and comparison scopes in the bindings and found no unresolved input for this proof.
I used Deninger's preprint version 1, Section 1, pp. 1–2, through the retained inspection for the probability integral and one-variable root formula, including unit-circle zeros.
The normalized height issue there has no bearing on the total measure.
The [EPFL lecture attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) identifies the simultaneous Dirichlet bound in (2) with dimension \(g\) and parameter \(N\).
The local cube proof supplies the estimate and the additional denominator assertion directly.
I checked the selected reviews of [the pole test](Yin_R_G0562_v1237.md#finding), [fixed observations](Yin_R_G1668_v1.md#finding), [records](Yin_R_G1890_v1.md#finding) and [the block actions](Yin_R_G0562_v1144.md#finding) at the cited interfaces.
I relied on the accepted block theorem and checked its indicated lifts and norm descent.
I did not reprove the upstream classification, inspect original source proofs afresh, verify the draft history or review unrelated results of those inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0910_v17.md#origin) | All stated conclusions, order of choices and comparison with earlier projections. |
| [Finding](#finding) | [Test](../../claims/Yin_C_G0910_v17.md#test) | Reciprocal lattice, odd factor, positivity, strict records and cleared measure. |
| [Finding](#finding) | [Salem simplex](../../claims/Yin_C_G0910_v17.md#salem) | Interpolation, grid, prime denominator and moving endpoint uniform in the map. |
| [Finding](#finding) | [Differentiation](../../claims/Yin_C_G0910_v17.md#derivative) | Simple branches, signed first variation, removable zeros and strict concavity. |
| [Finding](#finding) | [Uniform denominator](../../claims/Yin_C_G0910_v17.md#uniform) | All rational subspaces under the decrease hypothesis, limiting group, packing and (5). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0910_v17.md#records) | Signed action, rational rank, single observations and both large-record alternatives. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0910_v17.md#boundary) | Both obstructions, irreducibility, degree loss, second derivative and local fibers. |
| [Finding](#finding) | [Pole projection](../../claims/Yin_C_G0345_v891.md#statement) | Comparison of projected intersections only, replacing the pole lattice by the full lattice. |
| [Finding](#finding) | [Earlier perturbation](../../claims/Yin_C_G0910_v16.md#statement) | Comparison with fixed observations for an irreducible input whose roots retain their degree under positive powers. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank and prime powers in the earlier construction. |
| [Finding](#finding) | [Earlier measure limit](../../claims/Yin_C_G0910_v16.md#powers) | Fixed values and convergence, with no strict decrease required there. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), all same-degree competitors, irreducibility and preservation under powers. |
| [Finding](#finding) | [Block bound](../../claims/Yin_C_G0901_v84.md#statement) | Bounded measure, strict record, degree threshold and number of blocks. |
| [Finding](#finding) | [Signed actions](../../claims/Yin_C_G0901_v84.md#modules) | Independent inversion, pure oriented alternating actions, torsion products and irreducibility. |
| [Finding](#finding) | [Alternating factors](../../claims/Yin_C_G0345_v270.md#statement) | Size and action of the blocks used in the accepted block theorem. |
| [Finding](#finding) | [Alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Torsion separation and the two actions on actual inverse pairs. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Even flips or pure supported permutations of the selected roots. |
| [Finding](#finding) | [Half-block products](../../claims/Yin_C_G0345_v274.md#fields) | Lower degree and measure bound forcing torsion for a strict record. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Integral normalization, singularities and the leading coefficient. |
| [Finding](#finding) | [Simultaneous approximation](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Attribution of the Dirichlet bound only, Lecture 10, PDF page 8. |
| [Finding](#finding) | [Pole test review](Yin_R_G0562_v1237.md#finding) | Projected fibers in the comparison with C345 v891. |
| [Finding](#finding) | [Perturbation review](Yin_R_G1668_v1.md#finding) | Coverage of the C910 v16 fixed observations and measure limit. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | Degree minima and the norm descent in C933 v35. |
| [Finding](#finding) | [Block review](Yin_R_G0562_v1144.md#finding) | C901 v84 block count, lifts, signed actions and torsion of oriented products. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the origin reference only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and distinction from the unrestricted gap question. |
