---
author: Yin
---

# Discriminant bounds for a selected set of rational poles

## Finding

At 2026-12-26T20:55 UTC, I independently reviewed the [proposition, corollary and individual prime assertions of C904 v294](../../claims/Yin_C_G0904_v294.md#statement) and their complete proofs for Sheng Yin.
The working file had SHA-256 `D04A8D411D44C7F1F009CCA49E1ECC726AA20D71C94596639E0C805560A7A4EE`.
I worked as an agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories separated out, without development dialogue, author defenses or prior verdicts.
I then compared the relevant selected decisions, findings and original source passages at the interfaces listed below.

**I found no gap in the stated intermediate results.**
The lower bound uses one place over each prime outside \(S\) and a single integral discriminant for all those primes.
The individual prime conclusions hold for the union of the actual reduced denominator supports in the entirely rational case.
This review makes no Task completion judgment.

### The lift and the upper bound

At a pole \(t\), the nonzero value \(-w_tQ'(t)\) precludes cancellation.
The positive derivative of \(P/Q\) and its one-sided limits give one simple zero in each gap and one above \(2\), exhausting the degree.
This count includes \(n=1\) and excludes both endpoints even when \(-2\) is a pole.
Of the \(2n\) roots of the monic lift only the larger root of \(z^2-Lz+1\) lies outside the unit circle.
Thus its value is \(e^\mu\) for the total measure and \(L=2\cosh\mu\).

At the two roots of the quadratic for \(x\), the quadratic for \(x'\) has values \((x-x')z\) with product \((x-x')^2\).
Squaring these resultants and multiplying by the individual discriminants gives \(\lvert P(2)P(-2)\rvert\Delta^2\) in absolute value.
The endpoint factor is a positive integer since \(P\) is integral and has no root at either endpoint.
Squaring the product of the Vandermonde row bounds gives \((2n)^{2n}e^{2(2n-1)\mu}\), so division of the logarithmic bound by two gives exactly (2) on the right.
This uses separability and monicity and allows a reducible lift.

### Local integrality for a subset

Fix one \(p\notin S\) and one place where all coefficients of \(E\) are integral.
The evaluation identity \(P(y)=-w_yD'(y)E(y)\) holds in the coefficient field because both sides belong to it and agree in its given real embedding.
It therefore survives extension of the chosen place to a field splitting \(P\).
Individual unselected weights do not enter this identity.
The selected rational data give \(D,U\in\mathcal O[T]\) and \(U(y)=w_yD'(y)\).
Dividing \(P+EU\) by the monic \(D\) gives an integral quotient and a remainder of degree below \(r\).
The \(r\) distinct zeros of this remainder are taken in characteristic zero, before reduction.
Thus the quotient in (6) is integral even when differences between selected poles are nonunits.

Since the selected poles are rational and \(p\)-integral, each has a class in \(\mathbb F_p\) and membership in the class of \(c\) gives \(v(c-y)\ge1\) with \(v(p)=1\).
Consequently \(D(c+pX)\) supplies \(s_c\) factors of \(p\), while each term of \(U(c+pX)\) loses at most one.
Both \(H(c+pX)\) and \(E(c+pX)\) are integral at this same place.
This proves (7), with exponent zero for \(s_c=0,1\).
Since \(P(c+pX)\) has rational integer coefficients, membership in \(p^j\mathcal O[X]\) here implies divisibility in \(\mathbb Z[X]\) by \(p^j\).
No place over an exceptional prime is needed.
For \(p\in S\) the poles and weights may be nonintegral, and the sum uses only \(v_p(\Delta)\ge0\).
For a smaller subset this argument uses integrality of the full remaining product, including the factors omitted from the selection.

### Fractional depths and the discriminant

Monicity and integral coefficients give \(v(x_i)\ge0\).
The least coefficient valuation of \(c-x_i+pX\) is \(t_{ic}\), including value one if \(x_i=c\).
Dividing by a coefficient of least valuation in each factor gives a product of nonzero reductions over a field.
Thus (7) gives \(M_c=\sum_i t_{ic}\ge(s_c-1)_+\) via the exact coefficient minimum of the product, even at a ramified place.
A positive depth for the same root in two different classes would give positive valuation to a nonzero difference of representatives of absolute value below \(p\).

For each class, integrating \(N_c(N_c-1)\) over the unit interval counts \(\min(t_{ic},t_{jc})\) for every ordered pair \(i\ne j\).
Each pair contributes positively in at most one class and there contributes at most \(v(x_i-x_j)\) by the ultrametric inequality.
The sum of \(v(x_i-x_j)\) over ordered distinct pairs equals \(v_p(\Delta)\) because the discriminant squares each unordered difference and the valuation restricts to \(v_p\).
There is no residue degree or ramification multiplier.
Since \(\int_0^1N_c(u)\,du=M_c\), the integral of \(N_c(N_c-1)\) is nonnegative and at least \(M_c^2-M_c\) by Cauchy–Schwarz.
For \(s_c\ge2\) the function \(u^2-u\) is increasing on \(u\ge s_c-1\ge1\).
This gives \((s_c-1)(s_c-2)\) in those classes and we keep zero for the others.
Each resulting bound is at least \(s_c^2-3s_c\), so \(\sum_c s_c^2\ge r^2/p\) gives the second inequality in (5).

### Constants and moving exceptional sets

Factoring the same positive integer \(\Delta\) gives (8) even when the chosen places vary with \(p\).
The dyadic intervals \((2^i,2^{i+1}]\) count each prime once through \(2^j\).
Their binomial bounds sum to \((2^j-1)\log4\), giving \(\vartheta(x)\le4x\log2\) on rounding up, including \(x=1\).
The first-power floor error in \(\log(N!)\) is between \(-\vartheta(N)\) and zero relative to \(NA(N)\).
For the higher powers, expanding \(\log m\) into successive increments allows interchange of the nonnegative sums and gives the tail \(\sum_{m>j}1/(m(m-1))=1/j\).
Thus the contribution is at most \(N\sum_{j\ge1}\log(1+1/j)/j\le N\sum_{j\ge1}j^{-2}\le2N\) by integral comparison.
The factorial bounds therefore give \(\log N-3+1/N\le A(N)\le\log N+4\log2\), including \(N=1\).
The loss from \(3r\vartheta(r)\) is at most \(12r^2\log2\), proving the left side of (2) also for \(r=1\), where the prime sum is empty.

For \(k=0\) we have \(H_S(r)=0\).
In general \(X=(k+3)\log(k+3)>e\), so the small-prime part is bounded by \(A(\lfloor X\rfloor)\) even if \(X>r\).
Since \((\log t)/t\) decreases above \(X\) and \(\log X\le2\log(k+3)\), the tail is at most \(k\log X/X\le2k/(k+3)\).
As \(r\to\infty\), \(k\le r\) gives \(\log\log(k+3)=o(\log r)\), and replacing \(k+1\) by \(k+3\) costs at most \(\log3\) in the logarithm.
Hence \(H_S(r)\le(a+o(1))\log r\) under the limsup hypothesis, including \(a=0\), regardless of the primes above \(r\).
Bounded \(\mu\) makes the upper bound in (2) asymptotic to \(n\log n\).
For \(r\ge\sqrt n\), division by \(\log r\ge(\log n)/2\) gives the constant \(\sqrt{2/(1-a)}\) in (4).
The other indices satisfy (4) directly.

### Individual primes and scope

With \(Y=\mathcal T\) and \(E=1\), I checked (10) separately from the estimate on \(k\).
For \(s\ge1\), subtracting \(4s-10\) and \(2s-4\) from the class contribution gives respectively \((s-3)(s-4)\) and \((s-2)(s-3)\), both nonnegative for integer \(s\).
For \(s=0\) both lines are negative.
Summation gives both linear bounds even with empty classes.

Let \(n\to\infty\), \(\mu=O(1)\) and fix \(0<\epsilon<3/10\).
If there are infinitely many instances with a missing prime \(p\le(3/10-\epsilon)n\), choose one per instance and pass to a subsequence with \(p/n\to\lambda\).
For \(\lambda=0\), the ratio \(v_p(\Delta)\log p/(n\log n)\) is at least \((n/p-3)\log p/\log n\).
This tends to infinity using \(\log p\ge\log2\) for \(p\le\sqrt n\) and \(\log p>(\log n)/2\) otherwise.
For \(\lambda>0\), we have \(\log p/\log n\to1\), so the ratio has lower limit at least \(4-10\lambda\ge1+10\epsilon\).
Both alternatives contradict the upper bound \(1+o(1)\) from (2).
Taking \(\epsilon=1/20\) first puts every missing prime above \(n/4\) eventually.
Each missing prime through \((1/2-\epsilon)n\) then contributes at least \(4\epsilon n\log(n/4)\) to \(\log\Delta\).
Summing gives the asserted limsup bound \(1/(4\epsilon)\) on their count.
Neither conclusion asserts inclusion at the limiting endpoint or in a particular denominator.

Bounded \(n\) and bounded \(\mu\) bound the roots and hence all integral coefficients of \(P\), so no subsequence of bounded degree can have positive \(\mu\to0\).
For the full rational family, \(r=n\) then contradicts (4) under the given size restrictions on \(S\), yielding the stated gap for each fixed cardinality bound.
In C904 v291, taking all \(r\ge1\) complementary poles gives \(D=B/b\) and \(E=K\).
Inverting the squared bound (4) and using \(n=\deg K+r\) gives \(\deg K\ge((1-a)/2-o(1))r^2\).
The earlier additive order and primitive single-prime result are comparisons only.
Rational separation alone gives no estimate here for the denominator support of \(-P(y)/Q'(y)\).
The argument leaves unrestricted Lehmer open.

### Source check

The local proofs supply all quantitative bounds.
I checked the statement of Mah64, Theorem 1, with degree \(2n\ge2\) and multiplicative measure \(e^\mu\), and that of Dus10, Theorem 6.11, for the same weighted prime sum as (9).
Dusart gives a remainder \(O(1/\log x)\) after subtraction of \(\log x\) and a constant, with the printed lower estimate for \(x>1\) and upper estimate for \(x\ge2974\).
This is an asymptotic comparison only.
I checked the cited statements and normalizations in the local originals without auditing their source proofs or Dusart's finite verification.
Neither source directory contains a numbered U file, so the bindings identify the original pages and the cited source note.
I consulted the earlier findings only for the indicated interfaces and drew my own conclusion on v294.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v294, origin](../../claims/Yin_C_G0904_v294.md#origin) | Earlier order statements and motivation for the local test. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v294.md#statement) | Real poles in \([-2,2]\) including \(2\), positive weights, alternative conditions on \(E\), (2)–(4) and individual prime quantifiers. |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0904_v294.md#lift) | Simple roots, complete measure, endpoint values, quadratic resultants and Vandermonde constant. |
| [Finding](#finding) | [Local divisibility](../../claims/Yin_C_G0904_v294.md#local) | One common place over each allowed prime, subset interpolation, (6) and (7). |
| [Finding](#finding) | [Depths](../../claims/Yin_C_G0904_v294.md#depth) | Gauss minimum, fractional depths, ordered pairs across classes and (5). |
| [Finding](#finding) | [Prime sum](../../claims/Yin_C_G0904_v294.md#primes) | Common integer, (8), dyadic rounding, factorial error and (9). |
| [Finding](#finding) | [Moving sets](../../claims/Yin_C_G0904_v294.md#moving) | Cutoff and uniform constants in (3), limsup and both ranges in (4). |
| [Finding](#finding) | [Missing primes](../../claims/Yin_C_G0904_v294.md#missing) | Integer affine bounds in (10), both subsequence limits and the count through the second threshold. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v294.md#scope) | Bounded degree, rational gap, complementary degree and limits of rational separation. |
| [Finding](#finding) | [T2 v1, contract](../../tasks/Yin_T_G0002_v1.md#contract) | Definition of total logarithmic measure with multiplicity and leading coefficient. |
| [Finding](#finding) | [C904 v291, data](../../claims/Yin_C_G0904_v291.md#statement) | Factorization in (1), additive order comparison in (3) and complementary degree. |
| [Finding](#finding) | [C904 v291, spectrum](../../claims/Yin_C_G0904_v291.md#spectrum) | Interlacing and full lift using only positivity, distinct real poles and the top endpoint. |
| [Finding](#finding) | [C904 v291, one prime](../../claims/Yin_C_G0904_v291.md#prime) | Primitive normalization in the comparison with the earlier order calculation. |
| [Finding](#finding) | [C220 v1, identity](../../claims/Yin_C_G0220_v1.md#discriminant-divergence) | Equation (2) for squarefree monic trace polynomials without endpoint roots. |
| [Finding](#finding) | [C345 v919, scale](../../claims/Yin_C_G0345_v919.md#scale) | Squared Vandermonde estimate and Mah64 attribution. |
| [Finding](#finding) | [C345 v919, content](../../claims/Yin_C_G0345_v919.md#content) | Multiplicativity by nonzero reductions and valuation normalization. |
| [Finding](#finding) | [C904 v290, finite places](../../claims/Yin_C_G0904_v290.md#finite) | Integration of ordered overlaps, adapted here on the unit interval. |
| [Finding](#finding) | [C901 v262, summation](../../claims/Yin_C_G0901_v262.md#sum) | One fixed discriminant for all local choices. |
| [Finding](#finding) | [C901 v296, binomial bound](../../claims/Yin_C_G0901_v296.md#orders) | Prime product on a dyadic interval only. |
| [Finding](#finding) | [C899 v1, factorial bound](../../claims/Yin_C_G0899_v1.md#orders) | First powers, floor errors and the convergent higher-power contribution. |
| [Finding](#finding) | [C345 v891, grid](../../claims/Yin_C_G0345_v891.md#statement) | Grid endpoints and the conditional setting of the comparison. |
| [Finding](#finding) | [C345 v891, return](../../claims/Yin_C_G0345_v891.md#return) | Rational separating nodes between distinct negative roots. |
| [Finding](#finding) | [Mah64, p. 257](../../literature/pdf/Mah64--reprint.pdf#page=2) | Multiplicative measure and Hadamard row estimate in the 2019 facsimile. |
| [Finding](#finding) | [Mah64, p. 260](../../literature/pdf/Mah64--reprint.pdf#page=5) | Discriminant normalization in §4. |
| [Finding](#finding) | [Mah64, p. 261](../../literature/pdf/Mah64--reprint.pdf#page=6) | Theorem 1 with the lift degree and multiplicative measure. |
| [Finding](#finding) | [Dus10, source note](../literature/Dus10/readme.md#weighted) | Weighted sum, additive constant, error terms and ranges. |
| [Finding](#finding) | [Dus10, arXiv v1, p. 10](../../literature/pdf/Dus10--arxiv-v1.pdf#page=10) | Theorem 6.11 for attribution only. |
| [Finding](#finding) | [R2230 v1](Yin_R_G2230_v1.md#finding) | Earlier check of C904 v291 interlacing, implication (3) and primitive order. |
| [Finding](#finding) | [R509 v1](Yin_R_G0509_v1.md#current-reciprocal-family-finding) | Earlier C220 self-review of the quadratic discriminant identity. |
| [Finding](#finding) | [R1610 v1](Yin_R_G1610_v1.md#finding) | C345 v919 coefficient minima, ramification, ordered pairs and Mah64 estimate. |
| [Finding](#finding) | [R2229 v1](Yin_R_G2229_v1.md#finding) | C904 v290 Gauss product and integrated overlap. |
| [Finding](#finding) | [R562 v1375](Yin_R_G0562_v1375.md#finding) | C901 v262 summation over independently chosen places. |
| [Finding](#finding) | [R562 v1410](Yin_R_G0562_v1410.md#finding) | C901 v296 use of the elementary prime count, without the constants of (9). |
| [Finding](#finding) | [R1114 v66](Yin_R_G1114_v66.md#large-prime-return-review) | C899 v1 factorial derivation of the weighted prime sum with bounded error. |
| [Finding](#finding) | [R562 v1237](Yin_R_G0562_v1237.md#finding) | C345 v891 rational separation argument only. |
