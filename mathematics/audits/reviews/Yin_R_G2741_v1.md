---
author: Yin
---

# Independent review of the two real roots and the two lifting thresholds

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T19:59 UTC I reviewed [C986 v23](../../claims/Yin_C_G0986_v23.md#statement) for Yin in a separate agent context.
I had no role in developing or repairing the proof.
The assigned file had SHA-256 `98DAEFBD687EFD36854914677636BC1BC3D6C59FD121180ECCF0D7EB6885AC60`.
I formed and reported my initial findings from the fixed argument and the mathematical portions of its necessary Claim inputs before consulting assessment decisions, source evidence or earlier reviews.
I then checked the cited interfaces and compared the signed binomial input with its adopted independent review.

I support the entire intermediate Claim, including the obstruction within the class in the last section.
The separation holds for one copy, for each fixed \(C>1\), uniformly over \(l\ge s^5\) and \(1\le j\le d^A\) for each fixed \(A\ge0\).
The comparison with v19 and v21 uses their definitions, with \(a=1\) in v21.
Their bounds under \(\mu\le1\) supply no estimate for this sequence.
The argument leaves open the proposed implication for \(0<\mu\le1\) and gives no Task completion.

## Construction and logarithmic averages

The denominator multiplicity is exactly \(\sum_{h=1}^s\lfloor a/2^h\rfloor\) for \(a=\lfloor K/n\rfloor\), whereas the numerator contributes at least \(a\).
A binary digit of weight \(2^i\) contributes \(2^i-1\) to this sum.
Thus every quotient multiplicity is nonnegative, every order through \(K\) survives and the multiplicity at one is exactly one.
The sign under reversal is negative because the binomial counts differ by one.
Here \(q=2^{l-1-2s}>1\) and the numerator degree is \(d(K+1)/(4K)<d/2\), so the perturbation in (3) misses both ends and is reciprocal.
After translation the reduction modulo two is \(X^d\), and the constant term \(6\) has valuation one.
On the circle the reversal identity gives \(z^{-b}B(z)^2=-|B(z)|^2\), so the centered expression for \(P\) is real and at least two.

For (6), the squarefree reciprocal divisor sum is at most \(1+\log m\), and the other Euler factors cost at most \(\sum_{j\ge1}j^{-2}\).
For \(m\le v^{-4}\), counting residues at both ends gives the asserted bound even when the intervals touch.
Above this cutoff the divisor rounding error after normalization is \(O((1+\log m)/\sqrt m)=O(v)\).
The reduction map on units is onto by choosing a lift prime to all primes missing from the smaller modulus.
Equal fibers therefore give the reduced primitive law under multiplication, including orders much smaller than the original one.

Off the integers, summation by parts gives the same geometric tail bound \(O(1/(Lr(t)))\) for the radial coefficients \(R^h/h\) uniformly as \(R\uparrow1\).
On distances above \(1/L\) each dyadic interval costs \(O(L^{-1}\log^\delta(2L))\) in mean absolute tail, with the last interval bounded using probability at most one.
Below \(1/L\) the logarithmic bound gives a summable geometric weight times \((\log(2L)+a)^{1+\delta}/L\) at depth \(a\).
The same division for the capped geometric sum gives (7), with \(u=1\) immediate.
For \(L=4u^2\) the total error from the \(u\) tails is bounded since \(i\le u<n\) keeps the reduced orders above one.
For the harmonic sum the exceptional terms cost at most \((u/n)(1+\log L)\), and the others cost \(O(\log^{1+\delta}(2u)\log L)\).
This proves (5) uniformly in the order.

The first coefficient of \(G\) is \(s/2\) because \(q>1\) and only the \(s\) denominator terms of frequency one contribute.
Its zero mean gives \(2\int G^+=\int|G|\).
Equation (4) places \(\log|P|\) between \(\log 2+2G^+\) and \(\log 8+2G^+\) almost everywhere.
The circle costs sum to \(O(s^3)\).
For primitive averages the small orders and the reduced orders at most \(K\) give zeros of \(B\), with no division by a vanishing denominator in the latter case when \(n>K\).
All remaining averages cost \(O(s^4)\) by (5).
The means at prime orders approach the circle integral for each fixed \(P\), since the excluded point has vanishing weight and \(\log|P|\) is continuous.
Thus \(\mu\le E\) needs no uniform convergence over the family.
Since \(\log d=l\log2\), both \(s^4=o(\log d)\) and the assertion for any prescribed divergent bound follow.
At \(l=s^5\) the factor \(2^s\) exceeds every fixed power of \(\log d\).

## The roots and finite lists

The exponent sum in the denominator is \(O(K^2)\), and the sum for the numerator is \(O(d)\).
Normalizing each binomial by its linear term gives total relative error \(O(d\rho)=o(1)\), including through inversion.
The remaining constant has logarithm \(K\log d+O(K\log K)\) by bounding all factorial logarithms, so \(D\rho\to\infty\) uniformly.
Dominance on the entire circle gives (10) by taking the logarithm and the normalized mean.
At every unit center the monic root formula gives the same truncation identity, including boundary zeros.

For \(C'=(C+1)/2\) the difference of the two means at one is \(2(C-C')\log d+o(1)\).
Three roots at distance at most \(d^{-C}\), counted with multiplicity, would exceed this difference.
The evaluations at \(u=-2,0,2\) have signs negative, positive, negative, and the uniform real expansion forces each crossing to have \(|u|=\sqrt3+o(1)\).
Reciprocation preserves this distance asymptotic since \(D\to\infty\).
This gives exactly the claimed pair, strictly inside the disk.

Only terms through degree \(b\) are needed in each inverse series because every exponent is nonnegative in its power series.
Submultiplicativity gives (11) and hence \(J_C(P)\le\log\|P\|_1+d\rho\).
The lower bound at order one has relative error \(O_C(\log K/\log d+1/K)=o(1)\).
On the finite list the constant contributes \(2P(1)/12=1\) and the two exponential terms vanish under \(P(S)\).
Uniformly for \(j\le d^A\), we have \(t\log\alpha=O((d+d^A)/D)=o(1)\) throughout the list, so quadratic vanishing bounds its norm by \(O((d+j)^2/D^2)\).
Thus \(2\log D-2\log(d+j)-O(1)\le-\log\eta_j\le\log\|P\|_1\), including \(j=1\).

## Integer errors on the whole line

At length \(2d\) the shift vectors of \(P\) have a unit triangular minor, so the perpendicular integer lattice has the same covolume by the unimodular completion in v17.
The evaluation determinant in the recurrence bound uses distinct roots and absolute discriminant at least one.
It gives covolume at most \((2d)^{d/2}e^{(2d-1)\mu}\).
A cube of side \(2\sqrt{2d}\,e^{2\mu}\) in orthonormal coordinates in the span has volume strictly larger than this bound.
The difference of two lattice points in a translate has Euclidean norm at most \(\sqrt d\) times the side length, and its coefficient length costs a further factor at most \(\sqrt{2d}\).
Removing an initial monomial preserves the norm.
This verifies the bound \(4d^{3/2}e^{2\mu}\) before any restriction on \(\mu\).

The complementary large-norm case already gives \(d^{-3/2-o(1)}\).
Below the strict threshold, integrality forces \(H(S)y=0\) and a constant cofactor would contradict \(y\ne0\).
The remaining recurrence determines both neighbors of every block because the two end coefficients are nonzero.
Finite block repetition gives a period \(L\) on all of \(\mathbb Z\).
The bounded difference \((S^L-1)x\) vanishes by injectivity of each factor on bounded two-sided lists, so \(x\) has that period as well.

Rationality of \(y\) gives the full primitive orbit for the largest occurring order \(n\), whence \(\varphi(n)\le\deg H<d\).
The totient bound gives \(n=O(d^2)\) first and \(n=O(d\log(2d))\) after substitution.
For \(p\mid n\) the corresponding shift exponent in \(T\) has valuation \(v_p(n)-1\) at \(p\) and retains the full valuations of \(L\) elsewhere.
Subtracting the identity from this shift kills each mode of order \(m\mid L\) with \(v_p(m)<v_p(n)\), and every smaller occurring order has such a deficit at some prime.
All primitive modes of order \(n\) survive.
When \(n=1\) the only modes are constants and the identity operator suffices.

The integer polynomial \(\sum_{a=0}^{n-1}(Ty)_aX^a\) evaluates at \(\xi^{-1}\) to \(n c_\xi\).
The product over the primitive orbit is a nonzero integer, including for a constant polynomial.
The corresponding coefficients of \(Tx\) have geometric mean at least \(e^{-V_n}/n\), since \(P\) has no unit zeros.
Combining this with \(\|T\|\le2^{\#\{p:p\mid n\}}\le n\) gives \(n^{-2}e^{-V_n}\) for the lower bound.
Both the logarithmic factor in the order bound and \(E=o(\log d)\) are absorbed uniformly before taking the infimum.

## Bounded measure and input limits

For the larger class in the last section, divisor inversion gives finite support for the signed binomial presentation of the cyclotomic product.
Anti-reciprocity forces \(B(1)=0\), so this support is nonempty.
Its sign is fixed by \(B(0)=1\).
The lower side of (8) bounds the first absolute moment by \(M\).
I checked the finite signed integer hypotheses and conclusion of C147 v209 (1), including its use of divisibility projections and the symmetric Fourier gap, against the adopted finding R1517.
I rely on its existing coverage of the underlying circle theorem and its external estimates.
This bounds the total absolute multiplicity in terms of \(M\), with no restriction on the indices.
Each positive factor costs at most two and each inverse factor through degree \(b\) costs at most \(b+1\).
Thus the lengths are polynomial in \(d\) and \(d^{1-C}\le1\) also at \(C=1\).
This argument needs no irreducibility of the resulting \(P\).

I found no unresolved mathematical or source input for these uses.
I used the recorded editions and passages below without a fresh inspection of the original external proofs.
I did not recheck the full arguments of the comparison theorems, the deeper external estimates behind v209 or the broader Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0986_v23.md#statement) | All definitions, hypotheses, (1) and (2), root count, both growth choices, fixed parameters and open bounded-measure question. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0986_v23.md#construction) | Quotient multiplicities, parity, degree, integrality, irreducibility and (3)–(4). |
| [Finding](#finding) | [Means](../../claims/Yin_C_G0986_v23.md#means) | Both probability laws, reduction, endpoints, radial limit, dyadic tails and exceptions in (5)–(7). |
| [Finding](#finding) | [Untruncated bounds](../../claims/Yin_C_G0986_v23.md#cost) | First coefficient, zero mean, (8), every primitive orbit and fixed-polynomial prime limit. |
| [Finding](#finding) | [Near one](../../claims/Yin_C_G0986_v23.md#near) | Uniform (9)–(11), circle means, multiplicities, real pair, reciprocal distances and maximum. |
| [Finding](#finding) | [Finite lists](../../claims/Yin_C_G0986_v23.md#finite) | Exact integer output and both norm bounds at every stated length. |
| [Finding](#finding) | [Whole line](../../claims/Yin_C_G0986_v23.md#whole) | Volume, strict norm split, two-sided periodicity, order and filter, numerator product and infimum. |
| [Finding](#finding) | [Bounded measure](../../claims/Yin_C_G0986_v23.md#bounded) | All allowed anti-reciprocal products and even degrees, signed exponents, length bounds and uniformity through \(C=1\). |
| [Finding](#finding) | [Truncated means](../../claims/Yin_C_G0986_v19.md#statement) | Definition of the maximum and distance cutoff, with the earlier measure restriction used for comparison only. |
| [Finding](#finding) | [Lifting thresholds](../../claims/Yin_C_G0986_v21.md#statement) | Absolute resultant, supremum, shift, infima and single-copy specialization for comparison. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1, Section 1, total logarithm, probability arclength and root formula. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Bell, April 2017, pp. 3 and 6–7, factorization, degree, integrality and irreducibility for every positive order. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | JT26 v1, Section 2, monic root product, absolute symmetry and coefficient length. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Conrad, Theorem 4.1, pp. 3–4, monic translate at the prime two. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, centered (1.2) with nonzero center value and possible boundary zeros. |
| [Finding](#finding) | [Binomial coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Fourier normalization, logarithmic integrability, zero mean and finite divisor inversion up to sign. |
| [Finding](#finding) | [Short multiple](../../claims/Yin_C_G0986_v17.md#finite) | Perpendicular lattice and derivation of (5) before the bounded-measure specialization. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0986_v17.md#basis) | First nonzero vector estimate in the rank-\(d\) span alone. |
| [Finding](#finding) | [Recurrence lattice](../../claims/Yin_C_G0986_v1.md#count) | Full solution lattice and upper covolume estimate at \(N=2d\) with arbitrary positive measure. |
| [Finding](#finding) | [Volume growth](../../claims/Yin_C_G0986_v2.md#growth) | Upper side of (1) at \(2d\) as used by v17. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0209_v1.md#gram-lower-certificate) | Equation (2), all distinct conjugates, discriminant and root-product exponent. |
| [Finding](#finding) | [Fundamental cell](../../claims/Yin_C_G0917_v156.md#fiber) | Translation mean by tiling and subtraction in the lattice span. |
| [Finding](#finding) | [Volume attribution](../literature/Fuk19/readme.md#edition) | Spring 2019, Section 1.3, Theorems 1.3.1–1.3.2, attribution for the strict inequality only. |
| [Finding](#finding) | [Integer product](../../claims/Yin_C_G0147_v245.md#proof) | Resultant determinant for the cyclotomic polynomial and a nonzero integral numerator polynomial, including constants. |
| [Finding](#finding) | [Signed binomial estimate](../../claims/Yin_C_G0147_v209.md#statement) | Bound (1) for nonempty finite supports and arbitrary nonzero signed integer exponents. |
| [Finding](#finding) | [Divisibility projections](../../claims/Yin_C_G0147_v134.md#divisibility) | Restored dilations and cost for simultaneous divisibility tests in v209. |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G0147_v208.md#statement) | Symmetric frequency set, coefficient gap and second-norm hypothesis in v209. |
| [Finding](#finding) | [Earlier independent review](Yin_R_G1517_v1.md#finding) | Adopted coverage of v209 (1) and its circle estimate at finite support only. |
