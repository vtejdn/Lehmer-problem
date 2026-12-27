---
author: Yin
---

# Independent review of simultaneous modular tests from one set of powers

## Finding

The argument proves (2) and (3) if (1) means linear independence of the family \((\alpha^a)_{a\in TS}\) indexed by all \(K\) exponents.
I found a gap under the literal set interpretation of (1).
The first sentence of the determinant argument requires \(K\) independent columns, and the set of values can have fewer than \(K\) elements.

Take \(\alpha=1\), \(P=X-1\), \(S=\{0,1\}\) and \(T=1\).
The set in (1) is the independent singleton \(\{1\}\), and the two columns coincide.
Here \(K=2\), \(h(\alpha)=0\) and \(\Psi_1(1)=1/2\).
Choose \(A_p=X-1\) at every prime.
The exact zero gives \(f_p(t)=1\) for every \(t>0\), and reduction gives \(\Delta_p=1\).
Already at \(p=3\), restricting (2) to \(0<t\le1\) gives the same contribution as in (3), namely \((\log 3)/2>(\log 2)/2\).
Thus both inequalities fail on that reading, even at finite depth and with a single prime in the subsum.
The precise condition needed at (1) is that every rational relation \(\sum_{a\in TS}c_a\alpha^a=0\) has all \(c_a=0\).
My affirmative findings below use this indexed condition throughout.
The comparisons (4) and (6) hold independently of (1).

### Scope and independence

I conducted this review for Sheng Yin at 2026-12-27T22:21 UTC as a separate agent in a fresh context with no role in developing the proof.
I checked the entire working candidate Yin_C_G0948_v1 at SHA-256 `50F1504953C598EB6E66FE8F99D8B702EBFAA268214E9AC1ECE26FB013CC4719`.
I formed my initial findings from the statement, proof and cited mathematical passages with assessment histories excluded, then checked the source inspection records and edition evidence.
I used no proposer dialogue, author defense or earlier project review verdict.
This finding concerns the intermediate inequalities alone.
The Task and strategy links give provenance and supply no mathematical hypothesis.

### Rank, norm and height

Under indexed independence the \(d\) by \(K\) rational coordinate matrix has rank \(K\), so \(K\le d\).
The Vandermonde matrix on the \(d\) distinct conjugates is invertible and sends these coordinates to the evaluation columns.
One can therefore fix \(K\) distinct rows with nonzero determinant \(D\) before choosing any local data.
Integrality gives \(0\ne N_{L/\mathbb Q}(D)\in\mathbb Z\).
For each embedding at \(p\), additivity gives \(\sum_\sigma v_p(\sigma D)=v_p(N_{L/\mathbb Q}(D))\).
Factoring the absolute norm and taking logarithms gives precisely the finite-prime sum in the candidate after division by \(|\Gamma|\), including any repetitions among the conjugates of \(D\).

All exponents lie between \(0\) and \(TN\), so each original row has Euclidean norm at most \(\sqrt K\max(1,|\alpha_i|)^{TN}\).
Each fixed row visits each root \(|\Gamma|/d\) times by transitivity.
Since \(P\) is monic, \(d^{-1}\sum_i\log^+|\alpha_i|=m(P)/d=h(\alpha)\).
Averaging Hadamard's inequality over \(\Gamma\) and summing the contributions of the \(K\) row positions gives (5) with \(K(\tfrac12\log K+TN h(\alpha))\).

### Local tests and all depths

The pivot \(a_0\) is the largest exponent whose coefficient is a unit.
It exists even when the leading coefficient has positive valuation and equals zero when only the constant coefficient is a unit.
Nesting follows by absorbing one \(a_0\) into the remaining sumset, so \(\#\{a:j_a\ge j\}=K_{T-j}\).
The shift \(a-j_a a_0\) lies in \((T-j_a)S\), and adding the support of \(A^{j_a}\) stays in \(TS\).
If \(b\) is the coefficient of \(X^{a_0}\) in \(A\), reduction gives degree \(a\) and leading coefficient \(\bar b^{\,j_a}\ne0\).
In increasing exponent order the change of columns thus has unit determinant over the local valuation ring.
This works for fractional valuations and proper subsets of \(S\).
One acts on the original rows by \(\sigma\) and then uses the same local coefficients for every \(\sigma\) at that prime.
No Galois action on those coefficients or common choice across primes is needed.

In a permutation term the contribution from pairing row \(i\) with column \(a\) is at least \(j_a\min(M,v_p(A(\alpha_i)))\) for every finite \(M>0\).
Integrality of \(\alpha_i\) gives this bound, whose right side is zero when \(j_a=0\), even at a zero of \(A\).
For positive \(j_a\) an exact zero makes that term vanish.
At level \(j\) and depth \(t\), inclusion-exclusion on the \(K\) pairs gives at least \((Ku_\sigma(t)+K_{T-j}-K)_+\) simultaneous hits.
Integrating and summing the levels counts the clipped products and bounds each term below by \(KT\int_0^M\Psi_T(u_\sigma(t))\,dt\) in valuation.
The ultrametric inequality preserves this lower bound for the determinant.

The average of \(u_\sigma(t)\) over \(\Gamma\) at each depth equals \(f_p(t)\) by transitivity, with no independence assumption on the rows.
The positive parts make \(\Psi_T\) convex and nondecreasing, so Jensen's inequality gives the asserted lower bound after averaging.
For any finite prime set, nonnegativity allows its weighted sum to be bounded by the full norm expression in (5).
Division by \(KT\) gives exactly \(Nh(\alpha)+(\log K)/(2T)\).
The depth functions are measurable step functions, and monotone convergence followed by the supremum over finite prime sets proves (2) for arbitrary local choices.
One common finite cutoff also dominates any finite list of separate cutoffs.
Since \(0\in S\), the largest ratio in the sum defining \(\Psi_T\) is \(K_{T-1}/K\).
Hence the function vanishes exactly up to \(1-K_{T-1}/K\), and a larger fraction of exact zeros would contradict the uniform clipped bound.

### Reduction with multiplicities

For each prime the finite set of nonzero tests has a maximizer with a coefficientwise integer lift on the same support.
Writing \(g=\gcd(\bar P,\bar A)\), cancellation in \(\mathbb F_p[X]\) identifies the kernel modulo \(\bar P\) with the classes of multiples of \(\bar P/g\), of dimension \(\deg g\) including repeated factors.
With reduced rank \(r=d-\deg g\), row operations over \(\mathbb Z_p\) give \(d-r\) rows divisible by \(p\).
Cauchy–Binet applied to the inverse operations preserves the divisibility of each order \(j\) minor by \(p^{(j-r)_+}\).
The divided exterior power is integral, so its eigenvalues have nonnegative valuation.
Diagonalization in characteristic zero identifies the undivided eigenvalues with all products on \(j\) distinct indices, allowing equal values.

Taking the \(j\) indices of depth below one gives a capped sum at least \(d-j+(j-r)_+\ge d-r\).
The empty selection gives \(d\) when \(j=0\), and exact zeros each contribute one to the capped sum.
If \(\bar P\) divides the test then \(r=0\) and the normalized sum is one.
Integration on the unit interval thus gives \(\int_0^1 f_p(t)\,dt\ge\Delta_p\).
Monotonicity and Jensen yield \(\Psi_T(\Delta_p)\le\int_0^1\Psi_T(f_p(t))\,dt\), proving (3) from (2).

### Sumsets and boxes

For Chen's Lemma 2.1 the group is \(\mathbb Z\), the list consists of the \(k\) members of \(S\) and the offset is \(\{0\}\).
Deleting a used label preserves the least multiplicity vector since restoring that label preserves lexicographic order.
Each target vector \(w\) receives weight at most \(\sum_i(w_i+1)=n+k-1\), giving \(nK_n\le(n+k-1)K_{n-1}\).
Multiplying from \(s+1\) through \(T\) gives \(K_s/K_T\ge\prod_{\ell=1}^{k-1}(s+\ell)/(T+\ell)\ge(s/T)^{k-1}\), also for \(s=0\).

For (6) each coordinate in the dilated box splits into \(n\) allowed parts independently, with the zero vector at \(n=0\).
The common uniforms give both uniform marginals and the integer bound \(0\le V_i-W_i\le(T-s)b_i\) by taking floors.
If \(V\) is least for its sum, a smaller representative of the sum of \(W\) would translate by \(V-W\) to a contradiction.
The coordinate bounds preserve feasibility, the common addition preserves strict lexicographic order and both sums change by \((T-s)c+\sum_i a_i(V_i-W_i)\).
This proves the event inclusion even with negative or zero steps, zero widths and collisions.
There is one least vector per sum, so comparing probabilities gives \(K_s/K_T\ge\prod_i(sb_i+1)/(Tb_i+1)\ge(s/T)^r\) and counting all vectors gives \(K_T\le\prod_i(Tb_i+1)\).
Here \(k\ge2\) forces \(r\ge1\).
With \(s=T-j\), Bernoulli's inequality yields \(1-Rj/T\) as a lower bound for either ratio estimate.
The left endpoint rectangles on \([1/T,1+1/T]\) dominate the integral of \((u-Rt)_+\), which equals \((u-R/T)_+^2/(2R)\) since \(u/R\le1\).
This verifies (4) including \(T=1\) and the zero range.

### Source evidence

I checked the cited passages through the local U001 records and the [edition note for Shiwei Chen](../literature/Che26c/readme.md#edition).
Che26c, Hexagon 2612.04014v1, Lemma 2.1 on p. 4 supplies the growth estimate, and Lemma 6.1 on p. 14 matches the locally proved multiplicity bound for integer lifts.
Section 6.2 on pp. 14–15 through (6.4) supplies the precedent for the triangular columns and the original determinant bound at a single prime under full rank.
Chen allows \(q=T\) and uses a unit leading coefficient and capped depths.
The candidate justifies the pivot after reduction, the simultaneous counting at every depth and the sum over primes within its own proof.
The box comparison also has a complete local argument.
Smy08, arXiv math/0701397v2, supplies the absolute height convention used in (5).
I found the source attributions adequate at these interfaces.
I relied on the recorded edition checks and did not independently inspect the original PDFs, any separate rank estimate or companion code.
The estimate assumes independence and supplies no existence assertion for tests of large mass.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0948_v1.md#statement) | I checked (1) through (4), the indexed rank requirement and the counterexample for repeated values. |
| [Finding](#finding) | [Attribution](../../claims/Yin_C_G0948_v1.md#origin) | I compared the stated use of Chen's method with the extensions proved here. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0948_v1.md#determinant) | I checked the implication from (1), the common minor, the norm and the normalization in (5). |
| [Finding](#finding) | [Local argument](../../claims/Yin_C_G0948_v1.md#local) | I checked the unit pivot, row pairings, exact zeros and the depth and prime quantifiers in (2). |
| [Finding](#finding) | [Gcd](../../claims/Yin_C_G0948_v1.md#gcd) | I checked the reduced kernel, minors, exterior powers and the passage to (3). |
| [Finding](#finding) | [Sumsets](../../claims/Yin_C_G0948_v1.md#shape) | I checked both growth comparisons, the box cardinality bound, (6) and the integral estimate in (4). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0948_v1.md#limits) | I checked the common support and the precise interval on which the tests give zero weight. |
| [Finding](#finding) | [Che26c inspection](../literature/Che26c/Yin_U001.md#che26c-u001) | I checked the edition and the boundary of the inspected determinant argument through (6.4). |
| [Finding](#finding) | [Chen's growth lemma](../literature/Che26c/Yin_U001.md#growth) | I checked Lemma 2.1 with singleton offset and the multiplicity count used in (4). |
| [Finding](#finding) | [Chen's multiplicity lemma](../literature/Che26c/Yin_U001.md#multiplicity) | I checked Lemma 6.1 for monic integral input and the integer lifts used in (3). |
| [Finding](#finding) | [Chen's columns](../literature/Che26c/Yin_U001.md#columns) | I checked the full rank assumption, level choices, Galois averaging and Hadamard bound in Section 6.2. |
| [Finding](#finding) | [Smy08 inspection](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the edition and inspection scope for the height convention. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the natural logarithm and the factor of the degree for monic minimal polynomials. |
