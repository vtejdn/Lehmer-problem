---
author: Yin
---
# Independent review of reconstruction on dyadic grids in Yin C931 v10

## Finding

I found no mathematical gap in the stated implications and their proofs through (12), including the obstruction (5) and the failure of realization at the original lengths.
The reconstruction gives the growth coefficient \(m(P)/M\) with a shift that can depend on the data.
This finding covers the intermediate claim only and makes no Task assessment.

I completed this review at 2027-01-01T05:48 UTC for Sheng Yin in a fresh, isolated agent context with no role in developing the proof.
I checked the entire working file Yin_C_G0931_v10.md with SHA-256 `9F55DA62830AB64EBE42F7ED204A3FC17F8ABA57D96F25A8DE11B0A50F1FDC4E`.
I formed my initial findings from the candidate and the cited mathematical material with assessment histories withheld.
I then checked the relevant input decisions, the valuation calculation located after the history in C265 v1 and the local source evidence.
No earlier review of this candidate or author defense supplied an inference.
I accept the external inputs at the statements and conventions identified below on the evidence of the cited source units.
I did not inspect the original publications anew or audit their general proofs.

### Prime omissions and compatibility

For fixed \(d,\beta,\sigma\), first choose \(r\) with \(r(\sigma-\beta)>D\sigma\), then take \(H\ge4r\) large enough for (1).
The error bounds can be made simultaneous because \(J\) is fixed.
Deleting the union of all exceptions at level \(N\) costs \(o(N/\log N)\log(4H\sigma N)=o(N)\) in prime weight.
KW22 in the trivial extension gives the prime count used in C931 v9, and restricting the lower estimate to primes above \(x^{1-\varepsilon}\) gives \(\sum_{p\le x}\log p\sim x\) as \(\varepsilon\) decreases to zero.

The greatest index in a local matrix is \(a+6r\).
Each subset gives a rank-one matrix over the algebraic closure, and extension preserves the rank of the reduced integer matrix.
For each retained prime separately, subtracting lifted combinations of a basis of the reduced rows of any minor of size \(r\) makes at least \(r-D\) rows divisible by that prime.
The excess \((r-D)\sigma a-r\beta(a+6r)\) is positive at \(H\) and increases with \(a\).
It dominates all errors and the fixed permutation count, so every such minor vanishes eventually.
There are only finitely many matrices and minors.

A relation supported from \(u\) to \(v\) has \(u<v\) by nonvanishing and supplies every translate required on \([a+u,a+5r+1+v]\).
Its two nonzero end coefficients allow unique extension in both directions.
The cores \([a+r,a+5r]\) cover \(I\) with successive overlaps of \(4r\) indices.
The product of two annihilators has degree at most \(2r\) and nonzero constant term, so a zero block of that length forces global agreement.

For \(j,2j\in I\) both readings test the same labels through \(2\sigma Nj\).
The two exceptional sets together still cost \(o(N)\) in weight, while the logarithmic size of any nonzero difference is at most \(2\beta Nj+o(N)\).
This proves equality on \(H-r-\lceil r/2\rceil+1\ge2r\) consecutive indices.
The squared invertible companion matrix gives a recurrence of order at most \(r\) on the even subsequence, including negative translates.
The same zero propagation proves (6) on all of \(\mathbb Z\).
Fixing \(N_0\) beyond all these thresholds gives \(E_{N_0 2^k}(j)=E(2^k j)\) for every \(k\ge0\) and every integer \(j\).

### Reduction at a prime and a common power

Away from finitely many rational primes the state, the companion matrix and its inverse are integral at every place above the prime.
This controls both directions of the recurrence and all matrix powers with a single exclusion.
The characteristic polynomial identity for the powered matrix follows by comparing coefficients in the adjugate identity, and triangularization raises each eigenvalue with multiplicity.
The roots of the original recurrence reduce after excluding their denominators, and invertibility keeps the powered roots nonzero.

At each retained prime \(p>D\) through \(\sigma HN\), the agreement on \(I\) spans at least \(r+D\) indices.
The product recurrence extends the congruence to every positive \(j\) at this prime.
Applying the powered annihilator to the local sum and taking as many successive equations as there are distinct subset products gives a Vandermonde system.
All bases are nonzero and every multiplicity lies in \([1,D]\), so every base is a root even when powers have merged.
At a completely split prime this puts \(x_{p,i}^N\) in \(\mathbb F_p^\times\), giving precisely (5).
For a fixed field the KW22 asymptotic at \(X=\sigma HN\) and \(X/2\) gives a positive constant times \(N/\log N\) to leading order, which survives the omissions.
The two prescriptions in C931 v8 supply an order at least \(p^{g-1}+1\), exceeding \(N(p-1)\) for \(g\ge4\) and \(p\) in this interval on a tail.
Only the prescribed orders enter this implication.

The count for (7) uses a separate family of primes.
The translate of \(X^4+1\) at one has lower coefficients \(4,6,4,2\), so Eisenstein at two gives degree four.
At odd unramified primes the reduced primitive root has fourth power \(-1\), and arithmetic Frobenius acts by the \(p\)-th power.
Thus the class of exponent three in the abelian group gives \(p\equiv3\bmod 8\) with the required interval count, independently of splitting in the recurrence field.

For these primes \(v_2(p^a-1)\) is one for odd \(a\) and \(2+v_2(a)\) for even \(a\), by successive squaring.
Factoring \(p^i\) out of \(p^l-p^i\) bounds the power of two dividing the group order uniformly in \(p\).
Frobenius permutes the \(d\) indexed labels, so its \(d!\)-th power fixes every one and the valuation formula at exponent \(d!\) gives another uniform bound.
Take one \(t\) bounding both valuations.
For each \(k\ge t\) and each retained prime separately, a positive representative of the inverse of \(2^{k-t}\) modulo the odd part of the least common multiple of the two period bounds gives the required \(c\), with \(c=1\) allowed for modulus one.
The largest power of two in that least common multiple already divides both sides of \(2^kc\equiv2^t\).
Substitution of \(cj\) is valid for every positive \(j\) by the propagation just proved.
Multiplication by \(N_0\) preserves the label congruence in the exponents.
The intervals escape to infinity, giving infinitely many distinct primes for (7) with the same \(t\) and all \(j\).

### Lifting and integrality

The sequence \(A\) is nonzero on the observed block at \(N_0 2^t\).
A tail relation propagates backwards because its output satisfies the original invertible recurrence for \(A\).
A dependence of the initial Hankel square of side \(a\) would give a polynomial of degree below \(a\) whose output vanishes for \(a\) successive indices, hence everywhere, contradicting minimality after removing any initial shift.
Excluding the primes of the determinant, recurrence endpoints and denominators leaves this rank intact.
Rank forces at least \(a\) distinct local bases, and the annihilator test forces at most \(a\).
Thus the reduction is squarefree and so is the rational polynomial.

Choose a prime of the splitting field over each remaining rational prime and embed its residue field in the algebraic closure of the prime field.
Lying over applies to the inclusion of \(\mathbb Z\) in the full ring of integers.
After denominator exclusions the roots reduce bijectively to the local bases.
There are finitely many maps from indexed subsets to these roots and finitely many inversion permutations.
On one infinite subsequence the same choices work for all subsets and all \(j\).
After clearing denominators, a nonzero difference would have a nonzero integer norm divisible by infinitely many distinct primes.
This proves the product and inverse identities and (8) for each fixed \(j\), even if the denominator of the reading depends on \(j\).
A further fixed dyadic power removes the powers of two from the orders of torsion labels and all torsion ratios of subset products.
Distinct surviving products then stay distinct under every dyadic power, and regrouping preserves positive integer multiplicities in (9).

At any finite place use the integer prime-ideal exponent \(v\), with \(v(p)=e\) and absolute value \(p^{-v/e}\).
If the maximal absolute value \(R\) exceeds one, the normalized integer reading is bounded by \(R^{-qj}\) and every lower term by a fixed ratio less than one raised to \(qj\).
The ultrametric inequality gives (10) simultaneously on \(I\).
For a ratio \(z\) of distinct maximal products, \(z^{2^h}-1\) never vanishes.
Its valuation is zero until the residue order divides \(2^h\).
After that, the increment is \(v(z^{2^h}+1)\), zero in odd residue characteristic.
Above two, if \(w=v(z^{2^h}-1)>0\), the increment equals \(\min(w,v(2))\) for unequal arguments and is at least \(v(2)\) at equality.
A possible larger jump is finite and occurs at most once.
This is the local calculation in C265 v1 multiplied by \(e\) at two and needs only a local unit.
It yields \(O(1+h)\) with constants allowed to depend on this place and ratio.

On \(\#U\) consecutive indices, the determinant has valuation \(O(1+\log q)\) by the pairwise differences, including the empty product when \(\#U=1\).
Integral cofactors then force every fixed nonzero \(a_u\) in this group to tend to zero in absolute value by (10), which is impossible.
In a Galois overfield, conjugating a product at a given place amounts to testing that product at a transported place.
Thus every coefficient of its monic minimal polynomial is rational and integral at every rational prime, hence an integer.
Singletons and their inverses occur among the products, so they are algebraic units.

### Descent and growth

All positive powers in (8) remain available after the final powering.
For each conjugate list, rationality gives identical power sums and Vandermonde inversion gives equal multisets of subset products.
In the group algebra argument of C931 v9 a rational linear functional avoiding the finitely many nontorsion directions gives an integer grading after clearing denominators.
Odd torsion binomials are units by the alternating finite sum.
Orienting negative degrees by inversion leaves an invertible lowest component, and the least positive degree at each step identifies its individual factors with multiplicity.
Multiplication by such a binomial preserves the lowest nonzero component, so cancellation is injective even in the presence of torsion.
By inversion symmetry each positive representative occurs in the oriented list twice as often as in the original list, so halving its multiplicity recovers the number of inverse pairs.
This gives a Galois-stable nontorsion list and a monic integral reciprocal polynomial with constant term one, including the empty case.

The rational product can be divided by the nonzero rational product over \(P\), leaving a rational torsion product.
Each nontrivial odd-order value \(z\) gives a unit \(1+z\) since multiplication by \(\sum_{a=0}^{(\operatorname{ord}(z)-1)/2}z^{2a}\) gives one.
Inverse pairs make their total positive, so this rational unit is one.
The other factors give two exactly for orders dividing \(j\), because \(q\) is dyadic.
This proves (3).

At the complex place the largest subset modulus \(R\) is the product of all moduli above one, giving \(\log R=m(P)\).
The upper bound follows from \(|B_{N,j}|\le D R^{qj}\).
A fixed deficit below \(M^{-1}\log R\) for the maximum along a subsequence forces all normalized sums to tend to zero since \(Nj=Mqj\).
After simultaneous extraction of limiting maximal phases, coincident phases add positive multiplicities.
For the remaining distinct phases the consecutive power matrix is Vandermonde times an invertible diagonal, so the resulting sums cannot vanish on \(I\).
This proves (4) even for \(R=1\).

### Delayed examples and original lengths

In (11) the trace starts at \(2,3\) and satisfies the integer recurrence with characteristic polynomial \(X^2-3X+1\).
The remaining factor after division by the dominant power is between one and four, giving the stated limit uniformly on \(J\).
For each prime the root \(a\) is nonzero and Frobenius fixes or inverts it.
Taking the odd component and its unique \(2^s\)-th root there commutes with both actions, so the two labels are fixed independently of the level and multiplier.
This includes the odd order at two and the repeated root at five.
When \(a_2^{2^{k-s}}=1\), raising the chosen label to \(2^k\) gives \(a^{2^{k-s}}\), so all multipliers pass at this prime.
A failure requires \(2^{k-s+1}\) to divide \(p-1\) or \(p+1\).
Through \(4H\sigma 2^k\) the two classes contain at most \(2+8H\sigma 2^{s-1}\) positive integers in total, independent of \(k\) for fixed \(s\).
The count is an upper bound even when the classes coincide.

Fix any \(j\in I\) and put \(m=2^k j\).
The resultant for \(F\) has the leading coefficient to power \(m\) and a factor \(1+u^m\) per root with multiplicity.
Zero roots contribute one, and nonzero roots off the circle give their positive logarithmic parts after normalization.
Each torsion root raised to these lengths eventually lies in a fixed finite set of roots of unity of odd order, bounded away from \(-1\).
For a fixed nontorsion unit-circle root use Wus02 with arguments \(u,-1\), exponent \(2m\) and the nearest integer \(b\) to \(2m\arg(u)/(2\pi)\).
With principal logarithms the form \(2m\log u-2b\log(-1)\) is nonzero because \(u^{2m}\ne1\).
Its primitive coefficient height is \(O(\log(2m))\) and the field and argument heights are fixed.
The distance estimate and \(|u^m-1|\le2\) give \(\log|1+u^m|\ge-O_u(\log(2m))\), while the upper bound is \(\log 2\).
Consequently (12) gives the total natural logarithmic measure including the leading coefficient, also for constants.
Any fixed positive periodic multiplier has bounded logarithm.

For arbitrary \(F\), complex conjugation preserves the outside roots as a multiset.
Their signed product times the absolute leading coefficient is \(\exp m(F)\).
Every conjugate comes from a splitting-field automorphism and replacing any outside occurrence by an inside or boundary occurrence strictly decreases the modulus.
Equality therefore fixes the value.
This verifies directly the extension beyond the integral-element comparison in Smy08.
The norm of \(\varphi\) in the real quadratic field is \(-1\), which excludes a square there.
The embedding negating \(\sqrt\varphi\) extends to the field generated by \(\exp\lambda\), since the \(2^{s-2}\)-th power of \(\exp\lambda\) is \(\sqrt\varphi\) and one can choose a root of the transformed minimal polynomial.
The image is distinct with unchanged modulus, including for \(s=2\).
The same test with \(s-u\ge2\) excludes \(m(F)=2^u\lambda\).
Thus the examples exclude realization at the original lengths and rule out any uniform bound on the shift as \(s\) increases.
The construction leaves the test with no missed primes and a uniform gap for positive polynomial measures undecided.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Dyadic reconstruction](../../claims/Yin_C_G0931_v10.md#statement) | I checked the quantifiers in (1)–(5), the example and the limits on descent. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0931_v10.md#origin) | I checked the distinction between the single dyadic grid, the fixed list of multipliers and consecutive lengths. |
| [Finding](#finding) | [Local recurrences](../../claims/Yin_C_G0931_v10.md#local) | I checked the common prime weight, all minors and the overlapping interval extensions. |
| [Finding](#finding) | [Repeated doubling](../../claims/Yin_C_G0931_v10.md#overlap) | I checked equality at common lengths and the iteration of (6) from one fixed level. |
| [Finding](#finding) | [Split primes](../../claims/Yin_C_G0931_v10.md#splitting) | I checked the simultaneous denominator exclusions, propagation and the order restriction in (5). |
| [Finding](#finding) | [Fixed earlier power](../../claims/Yin_C_G0931_v10.md#shift) | I checked both periods and the prime-dependent substitution giving (7) for all multipliers. |
| [Finding](#finding) | [Rational lifting](../../claims/Yin_C_G0931_v10.md#rational) | I checked minimality, reduction, the simultaneous labeling in (8) and the additional power in (9). |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0931_v10.md#integral) | I checked (10), the determinant estimates at every finite place and the passage to algebraic units. |
| [Finding](#finding) | [Polynomial and limit](../../claims/Yin_C_G0931_v10.md#recovery) | I checked the descent in (3) and both bounds in (4), including colliding phases. |
| [Finding](#finding) | [Delayed readings](../../claims/Yin_C_G0931_v10.md#delay) | I checked (11), the fixed local labels and the common bound for omissions. |
| [Finding](#finding) | [Original lengths](../../claims/Yin_C_G0931_v10.md#original) | I checked (12), periodic factors, conjugate moduli and the lower restriction on the shift. |
| [Finding](#finding) | [C931 v8, dyadic tests](../../claims/Yin_C_G0931_v8.md#statement) | I compared the tested negative grids in (4) with the list of consecutive multipliers here. |
| [Finding](#finding) | [C931 v8, orders](../../claims/Yin_C_G0931_v8.md#blocks) | I checked the assigned and unassigned orders used in the contradiction to (5). |
| [Finding](#finding) | [C931 v9, consecutive tests](../../claims/Yin_C_G0931_v9.md#statement) | I compared the common prime condition for every fixed consecutive window with (2). |
| [Finding](#finding) | [C931 v9, prime weight and rank](../../claims/Yin_C_G0931_v9.md#rank) | I checked the prime sum deduction and the reduction of rows for the determinant estimate. |
| [Finding](#finding) | [C931 v9, subset products](../../claims/Yin_C_G0931_v9.md#lifting) | I checked the two-sided propagation, the rank and root count and the lift after clearing denominators. |
| [Finding](#finding) | [C931 v9, positive binomials](../../claims/Yin_C_G0931_v9.md#rigidity) | I checked orientation and cancellation for inverse-stable lists with odd torsion. |
| [Finding](#finding) | [C931 v9, torsion and measure](../../claims/Yin_C_G0931_v9.md#growth) | I checked the odd-order unit calculation and the subset maximum in (10). |
| [Finding](#finding) | [C931 v9, scope](../../claims/Yin_C_G0931_v9.md#application) | I checked the distinction between consecutive lengths and reconstruction for powered labels. |
| [Finding](#finding) | [C931 v1, dyadic roots](../../claims/Yin_C_G0931_v1.md#coordinates) | I checked the shifted polynomial calculation at order eight. |
| [Finding](#finding) | [C933 v5, Frobenius](../../claims/Yin_C_G0933_v5.md#orbits) | I checked the arithmetic action on residues for the cyclotomic class. |
| [Finding](#finding) | [C265 v1, local increment](../../claims/Yin_C_G0265_v1.md#old-layer-exception-threshold) | I checked the binomial calculation in (4) and its scale at two. |
| [Finding](#finding) | [KW22 U001](../literature/KW22/Yin_U001.md#kw22-u001) | I checked the counting form in Section 1, page 1, for the trivial field and both fixed Galois prime counts. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic Eisenstein hypotheses of Theorem 4.1 at two. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the decomposition group and residue action in Tags 09EC and 09ED. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked the integral inclusion for lying over in Tag 00GQ. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | I checked the finite-field Frobenius convention of Chapter V, Section 5, for the order comparisons. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer prime-ideal exponent and its relation to the absolute value in Section 2 of v5. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant order, leading coefficient exponent and multiplicities in the Section 2 convention of v1. |
| [Finding](#finding) | [Den09 U001, integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization of Section 1 of v1. |
| [Finding](#finding) | [Den09 U001, root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including leading coefficients and roots at zero or on the circle. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula in Part I, Section 1.2, and the integrable boundary terms. |
| [Finding](#finding) | [Wus02 U001, distance](../literature/Wus02/Yin_U001.md#unit-circle) | I checked the specialization at exponent twice the length for each fixed nontorsion root on the circle. |
| [Finding](#finding) | [Wus02 U001, form](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the hypotheses in Section 5, pages 5–6, and the height of the primitive coefficient vector. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-perron-mahler-value) | I checked the Section 10 comparison in v2 and the scope of the integral-element statement. |
