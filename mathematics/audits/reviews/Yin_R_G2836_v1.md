---
author: Yin
---

# Period resultants and eight rotations in C979 v11

## Finding

At 2026-12-30T08:43 UTC I found the full argument of [C979 v11](../../claims/Yin_C_G0979_v11.md#statement) valid under its stated hypotheses.
I checked the entire working file with SHA-256 `2B99E6C2E93AD1DA9E9ABFD89A5BFC2CF1C60ABEA5908792530D29821D2BBDE9`.
The lower bound holds at every positive period after removal of all cyclotomic factors with multiplicity.
The dilation gives uniform growth of the third measure.
The translation shows a limitation of (2) even for arbitrary samples.
The proof leaves divergence for arbitrary placements on shrinking strict records open.
This intermediate review makes no adoption or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed input, mathematical objective, scope and startup facts without development dialogue or author defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the applicable input decisions, prior findings and local source inspections.

### Inputs and the integral mean

I used probability arclength and total natural logarithmic measure, including the leading coefficient and every root multiplicity.
The record comparison includes all nonzero integer polynomials through degree \(d\).
Below \(\log 2\) a strict monic minimizer has no zero root and has constant coefficient of modulus one.
A proper factorization would give a lower degree factor of positive measure at most the minimum.
The strict threshold of Smyth in C933 v35 applies eventually and gives reciprocity with constant term one.
For \(L=\mathbb Q(\alpha^n)\subseteq K=\mathbb Q(\alpha)\), all extensions of an embedding of \(L\) give the same modulus on \(\alpha\).
Thus the unit \(\gamma=\mathrm N_{K/L}\alpha\) satisfies \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
A proper subfield would contradict strict decrease even if the two measures were equal.
This works for all positive powers on the same tail.

For the general input, positive measure and irreducibility exclude torsion roots, so inverse pairing gives even degree.
A common root of \(P,P_-\) would make two distinct embeddings agree on a square of full degree.
In the formal product, division by all earlier factors preserves integral coefficients and the negative of the residual coefficient determines the next exponent, including negative values.
For either sign \(\epsilon_j\), divisibility by \(1+\epsilon_j X^j\) follows from \(2j\mid M_j\).
The leading coefficients in \(D_j\) multiply to one and the two signs under inversion cancel.
Cancelling \(1+X^j\) modulo two yields \(D_j\equiv1+X^{M_j}\), so \(P_-\equiv P\) gives an integral mean.
The orders of the cofactor roots have exponent of two at most three in \(B\) and exactly four in \(A\), even across different or coincident placements.
The disjoint input roots avoid both lists, giving coprimality of \(A,B\) and hence of either with \(C\).
All three are monic reciprocal of degree \(D\) with constant term one, and the cofactors contribute zero to the measures of \(A,B\).
Negation inverts \(U_N\) and fixes \(W,E\), giving the asserted product for \(R\).

### Conductors and the dyadic grid

For a primitive root of order \(2^a t\) with \(t\) odd and \(a\ge5\), all the factors of \(R\) are regular and nonzero.
The exponents \(1+b2^{a-2}t\) are units modulo the order and realize all four quarter turns.
Vanishing of \(C\) would give \(R=-1\) at each turn.
The products on the two opposite pairs agree, and the quarter turn inverts \(b_2\) and fixes \(b_4,E\).
This forces \(b_2^4=1\), hence \(8\zeta^2(1+\zeta^4)=0\), impossible at these orders.

When \(w_t>0\), order \(16t\) forces \(A=0\) and \(B\ne0\).
At order \(2^b t\) with \(0\le b\le3\), every placement power has odd order, so \(A\ne0\).
Each \(j\in I_t\) supplies a vanishing numerator in \(D_j\), and a single uncancelled zero forces \(B=0\).
At \(t=1\) the two required equations at \(j=2,4\) are incompatible.
For \(t>1\) cancellation requires \(t\mid j\) for every such index, excluding both even indices and forcing \(b\le1\).
Order \(t\) requires all these signs negative and order \(2t\) requires all positive.
Since the list is nonempty, at most one order can occur.
If one order occurs, at least one numerator zero survives at every primitive root of the other order, giving \(2C=A\ne0\).
This argument uses necessity alone and permits arbitrary positive multiplicities.

For \(n=2^b n_{\rm o}\), the orders dividing \(32n\) and failing to divide \(16n\) are precisely \(2^{b+5}t\) with \(t\mid n_{\rm o}\).
Writing \(a=b+5\), each class has \(\varphi(2^a)\varphi(t)\) elements and the total is \(16n\).
One prime over two in the indicated common cyclotomic field suffices with \(v(2)=1\).
The geometric sum for any nonidentity odd order root excludes reduction to one, also for the quotient of distinct odd order roots.
Every root of order a power of two reduces to one.
For \(s\ge1\) and a primitive \(2^s\)-th root \(\rho\), the quotients of \(1-\rho^u\) by \(1-\rho\) for odd positive \(u\) reduce to one.
Their numerator product over the odd classes is two, giving valuation \(1/\varphi(2^s)\) for \(1-\rho\) and also for \(1+\rho\) when \(s\ge2\).
For a root whose order has nontrivial odd part, both signs give valuation zero.

The order of \(\zeta^j\) has exponent of two at least three, so every signed \(b_j\) factor is a unit.
The order of \(\zeta^M\) is \(2^{a-3}t/\gcd(t,m_M)\), with \(a-3\ge2\) even at odd \(n\).
Both placement binomials have valuation \(8/\varphi(2^a)=2^{-b-1}\) exactly when \(t\mid m_M\) and zero otherwise.
Thus each row contributes \(8w_t/\varphi(2^a)\) besides its integral input, and division by two costs one in (3).

### Full removal and the resultant

Monic integral division and rational irreducibility remove every torsion root with its full multiplicity and leave the measure unchanged.
On a class with \(w_t>0\), all roots of \(F\) of different odd part contribute zero valuation, regardless of repetitions.
For \(\zeta=\rho\theta\) with respective orders \(2^a,t\), precisely \(\theta\) at order \(t\) and \(-\theta\) at order \(2t\) have the required reduction.
Each matching difference has valuation \(1/\varphi(2^a)\).
Only one order can occur, so the exact loss summed on this class is \(\varphi(t)e_t\).

For each positive \(e_t\), the primitive roots \(\xi\) of the opposite order give a difference \(2\xi\) from a root of the occurring factor.
All remaining differences and the residual quotient are integral, so \(e_t\le v(C(\xi))\).
Exactly the placements with \(t\mid m_M\) give \(\xi^M=1\), and the rest have nontrivial odd order.
It follows that \(v(C(\xi))=w_t-1+v(P(\xi))\).
These sets have sizes \(\varphi(t)\), are disjoint across the odd parts, and lie in \(X^{2n}=1\).
The product of \(P\) over that grid is a nonzero integer by the multiplication determinant.
Its valuation times \(\log 2\) is bounded by the logarithm of its absolute value, at most \(d\log 2+2n\mu\) by the root product.
Since \(m_M\) is odd, summing \(\varphi(t)w_t\) over \(t\mid n_{\rm o}\) gives precisely \(G_n\).
Dropping the negative contributions from the subtraction of one gives (4).

The classes of positive weight give \(8G_n\) before the division cost of at most \(16n\) and the loss in (4).
For zero weight the integral quotient \(C_0\) already gives a nonnegative valuation, with no restriction needed on the lower conductors removed there.
The same applies throughout \(X^{16n}=1\), since \(C_0\) has no torsion root.
The product over \(X^{32n}=1\) is a nonzero integer and reversing the resultant preserves absolute value.
This proves (1), including even periods and repeated placements.

### Arbitrary samples and progressions

The polynomial of differences has degree \(32S\).
On the circle the omitted factors in the Vandermonde product have modulus one.
Orthogonalizing the \(K\) rows bounds the determinant by the product of their norms \(K^{K/2}\), including a zero determinant at collisions.
The disk maximum bound for the polynomial and its reversal gives the exterior factor \(\max(1,|z|)^{32S}\).
Each occurrence of a difference and every root multiplicity of \(C_0\) enters the product.
The case \(C_0=1\) gives the empty product one without dividing by its degree.
Using \(m(C_0)=m(C)\) and \(\deg C_0\le D\), summing (1) gives (2) with the full \(\binom K2 d\log 2\) term.

At step \(q\), division by \(L+1\) gives weights \(1-n/(L+1)\) with sum \(L/2\) and first moment \(L(L+2)/6\).
Cancelling \(g_M\) leaves coprime \(m_M/g_M,q/g_M\), so the divisor sum for \(\gcd(m_M,qn)\) holds for even \(q\) too.
For \(a\le H\) and \(L\ge2H\), at least \(L/(4a)\) multiples through \(L/2\) have weight at least \(1/2\).
This gives the factor \(L/8\) in (5).
For fixed integer \(B_0\ge2\) and \(L=B_0H\), division by \(D\log H\) leaves \(1/2+o(1)\) on the right when both measures are bounded.
The bound \(\limsup HJ(q,H)/(D\log H)\le4/(7B_0\log 2)\) holds for each such \(B_0\), so nonnegativity gives the stated limit of zero.
With only \(\mu\) bounded, choose \(7B_0\eta\log 2/8>1\) on the indicated subsequence.
The terms independent of \(m(C)\) still total \(1/2+o(1)\) and its coefficient is at most \(32B_0(B_0+2)qH^2/(6D\log H)\).
This gives (6) with constant depending only on \(\eta\) and with the stated dependence of the onset.

### Two families of placements

Reflection about \(6r\) preserves the odd progression.
A common zero of \(P_r,P_{r,-}\) would satisfy both \(z^{12r}=-1\) and \(z^{4r}=1\) by telescoping the odd sum.
Conjugacy under negation excludes torsion orders divisible by four, and the values at \(1,-1\) exclude orders one and two.
For the remaining orders \(n,2n\) with \(n>1\) odd, substitution of \(\pm e^{2\pi i/n}\) in the telescoped product gives the cited Laurent equation.
The centered residue \(t\) of \(4r\) satisfies \(4|t|\le8\pi\), hence \(|t|\le6\).
Those finitely many Laurent polynomials have nonzero lowest coefficient, including two at \(t=0\).
The selected common multiples \(r\) are unbounded and would force \(n\mid r\), hence \(t=0\) and \(e^{4\pi i/n}=1\), impossible.
This verifies the weaker root hypotheses for both examples.
Through \(N=12r+1\) the odd terms of \(\log P_r\) come only from the linear odd sum, since \(3(4r+1)>N\).
No occupied odd exponent has a proper odd multiple through \(N\), so the Euler recursion gives exactly the stated indices and signs, including \(c_N=-1\).
The sign change between zero and one and reciprocity give positive measure.
Multiplication by \(1-X^2\) preserves that measure and leaves at most six terms of total coefficient length at most six, giving both the DS17 gap and the upper bound \(\log 6\).

For every positive odd \(q\) the dilated placements satisfy all three conditions, including divisibility at \(2,4\).
The \(2r+2\) consecutive odd bases have mean \(6r\), and adding \(N\) gives the sum \(12r^2+24r+1\).
Thus \(D/(qr^2)=96+192/r+8/r^2+12/(qr)\) lies between 96 and 200 for \(r\ge2\).
For each odd \(a\le r\), disjoint blocks of length \(a\) give at least \(r/a\) multiples among the \(2r\) odd indices, including \(a=1\).
The union bound over odd prime divisors loses at most \(H_{\rm o}(r)\sum_{n\ge3}n^{-2}\le H_{\rm o}(r)/2\).
Pairing successive odd and even terms gives \(H_{\rm o}(r)\ge\log(r+1)/2\).
Hence \(rJ(q,r)\ge D\log r/800\), while \(qr^2/D\le1/96\) and \(dr/(D\log r)\le1/(8q\log r)\).
These bounds make the constant and onset in (7) uniform even for unbounded odd \(q\).

Every allowed even translation preserves odd bases, distinctness and the required divisibilities.
The ratio of extreme placements tends uniformly to one, so eventually at most two dyadic intervals suffice.
For distinct bases their gcd divides a nonzero difference of size at most \(12r\).
Since the least common multiple of the two gcds with \(n\) divides \(n\), their product is at most \(12rn\).
Thus at most one exceeds \(\sqrt{12rn}\), giving \(G_n\le2n\) for \(n\ge Z=12rk^2\).
For smaller differences the bound \(kn\) and at most \(K\) occurrences of each difference cost at most \(KkZ^2/2\) in the sum.
Eventually \(7kZ^2\le D\) uniformly by \(D\ge8ke^r\).
Since \(\log K\ge\log 2\) for every \(K\ge2\), the degree term absorbs this cost after multiplication by \(7\log 2\), and \(14S\log 2\le16S\log 2\).
This proves the limitation of (2) with \(D\) simultaneously for every sample.
At \(n=1\), (1) gives at least \((2r+5)\log 2-2\log 6>0\) for \(r\ge2\).
The quotient therefore has positive degree, and its nonzero roots cannot all have modulus at most one.
Indeed the integral polynomials on their powers would have bounded coefficients at fixed degree, forcing repetition of a power of each root and hence torsion.

### The eight rotations and the scope of the conclusion

The finite orders of the zeros and poles give integrable logarithmic singularities.
With \(g\) as defined in the proof of (8), the identity \(1+R=2C/A\) gives \(\int g=h-\log 2-m(C)\).
The triangle inequality gives \(g\ge-\log 2\) and \(0\le g^+-\ell\le\log 2\), proving both end bounds of (8) and the dense family saving by (7).
Negation cancels the logarithms from \(U_N\), quarter turns invert \(b_2\), eighth turns invert \(b_4\), and all eight rotations fix \(E\).
Thus the average of \(\log|R|\) is \(\log|E|\).
Equal degree reciprocity makes \(R\) real on the circle, and conjugation negates each \(b_j\).
For odd \(\lambda\), \(W_b^2 E^2\) is strictly negative almost everywhere.
Each opposite pair then has a positive member with zero loss, proving \(\ell_{(5)}=0\) almost everywhere.

For \(y\ge2\) write \(\varepsilon=e^{-y}\).
Five losses above \(y\) force at least one complete pair with each value of \(R\) within \(\varepsilon\) of \(-1\).
The product error is at most \(2\varepsilon+\varepsilon^2\le3\varepsilon\), and averaging the logarithms of the two moduli gives \(\big|\log|W_b|+\log|E|\big|\le2\varepsilon\).
For \(x\ge0\), the two extreme ranges of \(|E|\) thus force \(|W_b|\le2e^{-x}\) or \(|W_b|\ge e^x/2\), respectively.
The double zeros at \(\pm1\) and simple poles at \(X^4=-1\) are disjoint.
Local comparison with squared distance and inverse distance, followed by the union over four rotations, gives the two asserted absolute arclength bounds, also for bounded \(x\).

Six losses above \(y\) force at least two complete pairs.
Subtracting the products and dividing by one of modulus at least \((1-\varepsilon)^2>1/2\) gives the factor \(12\varepsilon\) after cancellation of \(E^2\).
The four coefficients \(-4i^b\) at degree two are distinct, so each of the six rational differences in the majorant is nonzero as a function.
The sum of the six \(\log^-\) terms covers every possible pair, even if the pair changes with \(y\).
Taking \(y\) up to the sixth loss proves the bound when it exceeds two, and \(\log 12>2\) covers the rest.
The fixed sum is integrable and bounds each of the three smallest losses.

For shrinking records the order-two specialization in C979 v10 uses reduced degree sum \(2d\), measure sum \(2\mu\) and the unchanged odd indices below \(N\).
The trivial torsion stabilizer follows from full power degrees, so C979 v5 forces \(\lambda\to\infty\) uniformly in the choices.
At a primitive sixteenth root \(A\) has order \(\lambda\) and \(B\) is nonzero.
The common multiplier for the integral pair at the identity change of rows is regular there, so the multiplied \(A\) has at least \(\lambda+1\) terms by the Vandermonde matrix of Euler derivatives.
The cited bound on the union of supports then gives \(h\to\infty\).
Rotation invariance makes the integral of the sum of all eight losses equal to \(8\int\ell\).
Removing the three bounded integrals and applying (8) gives the stated \(h+O(1)\) after division by eight on every bounded-\(m(C)\) subsequence.
The fifth-loss estimates alone give no general bound on its integral over small sets.
The proposed further choice with \(HJ\ge\eta D\log H\) would contradict the necessary condition on such a subsequence.
Obtaining that choice from the record hypotheses remains an additional obligation, and neither family has shrinking input measure.

### Source support and review limits

I found the linked inspections sufficient for the uses below.
Den09 gives the total measure convention and the one-variable formula independently of its separate normalized-height issue.
Bel17 and Mil22 supply integral cyclotomic factors and conjugacy over the rationals.
The26b supports the normalized valuation at a prime over two in the finite separable extension, with the underlying discrete valuation ring facts accepted at the recorded depth.
JT26 gives the resultant convention with multiplicities.
The comparison with Lou97 uses a power of two as the index ratio and \(\varphi(2t)=\varphi(t)\) for odd \(t\), with the smaller index one covered by evaluation at one.
The count correction recorded for its Lemma 2 leaves this exponent intact.
Sil12 supplies the weight comparison, and the proof here counts each original pair and estimates each multiple separately.
DS17 applies to the actual six-term product without any irreducibility condition.
Smy08 records Kronecker's criterion with products and repetitions, and the candidate proves the needed implication directly.
I used Smy71 at the strict threshold in the record reduction.

I checked the selected findings at their actual interfaces.
The mathematical texts before assessment of C979 v7, v10 and v5, C917 v22, C933 v35 and C147 v293 and v310 match their review digests with LF line endings and one final LF.
I checked the determinant estimate in C345 v646 directly.
For the opening comparison, C979 v10 gives \(\delta/M_*\gg r/\log(2r)\) and \(h\ll\log^2(2r)\), so the ratio of that cost to \(1+h\) tends to infinity.
I relied on the local source inspections and the established results at the passages identified below.
I did not re-audit the original external proofs or the entire transitive proofs of the earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Opening comparison](../../claims/Yin_C_G0979_v11.md#origin) | I checked the roles of the construction, the radical cost in (C) and the dense example. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0979_v11.md#statement) | I checked the hypotheses, total measure, (1) and (2), sequence quantifiers, both examples and the rotation claims. |
| [Finding](#finding) | [Cyclotomic orders](../../claims/Yin_C_G0979_v11.md#orders) | I checked all exponents of two, both signs, the odd part one and the opposite order test. |
| [Finding](#finding) | [Grid valuations](../../claims/Yin_C_G0979_v11.md#grid) | I checked the exact classes, reduction, units, repetitions and the loss from division by two in (3). |
| [Finding](#finding) | [Full removal](../../claims/Yin_C_G0979_v11.md#removal) | I checked every multiplicity in (4), the zero weight classes, the two integer products and (1). |
| [Finding](#finding) | [All differences](../../claims/Yin_C_G0979_v11.md#differences) | I checked the polynomial of degree 32 times the sum of differences, its reversal, all repetitions and the constant quotient case in (2). |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0979_v11.md#progression) | I checked the weights, the divisor count, (5), the order of the two limits and the subsequence bound (6). |
| [Finding](#finding) | [Common odd dilation](../../claims/Yin_C_G0979_v11.md#family) | I checked the root assumptions, placement sum, totient estimate and uniformity of (7) over all positive odd dilations. |
| [Finding](#finding) | [Common translation](../../claims/Yin_C_G0979_v11.md#translation) | I checked admissibility, dyadic concentration, the bound for every sample and the separate strict positivity argument. |
| [Finding](#finding) | [Eight rotations](../../claims/Yin_C_G0979_v11.md#rotations) | I checked (8), parity, both fifth-loss bounds and the absolute integrable bound for the sixth through eighth losses. |
| [Finding](#finding) | [Remaining implication](../../claims/Yin_C_G0979_v11.md#limits) | I checked the use of height growth, the factor of one eighth on the sum of the five largest losses and the unresolved quantifiers. |
| [Finding](#finding) | [C917 v22](../../claims/Yin_C_G0917_v22.md#euler) | I checked successive formal division and uniqueness for signed integral exponents. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), the strict thresholds and the norm descent for every power. |
| [Finding](#finding) | [C979 v7 construction](../../claims/Yin_C_G0979_v7.md#construction) | I checked (8) and (9) for either sign, repeated placements and the weaker root hypotheses in the examples. |
| [Finding](#finding) | [C979 v7 ratios](../../claims/Yin_C_G0979_v7.md#orders) | I checked the product under negation and the factorization in (10). |
| [Finding](#finding) | [C979 v10 statement](../../claims/Yin_C_G0979_v10.md#statement) | I checked (1) through (4), the radical cost in (C) and the quantifiers in (6). |
| [Finding](#finding) | [C979 v10 pole grid](../../claims/Yin_C_G0979_v10.md#grid) | I checked the source of the radical degree term in (B) for the opening comparison. |
| [Finding](#finding) | [C979 v10 loss](../../claims/Yin_C_G0979_v10.md#loss) | I checked the signed integral identity for the arithmetic mean and its relation to (C). |
| [Finding](#finding) | [C979 v10 projection](../../claims/Yin_C_G0979_v10.md#projection) | I checked the cancellations in the eight-term average in (8). |
| [Finding](#finding) | [C979 v10 growth](../../claims/Yin_C_G0979_v10.md#growth) | I checked the order-two estimate and the common pole argument giving height divergence in (6). |
| [Finding](#finding) | [C979 v10 example](../../claims/Yin_C_G0979_v10.md#family) | I checked the family in (11), the telescoping in (12) and both input measure bounds. |
| [Finding](#finding) | [C979 v10 root orders](../../claims/Yin_C_G0979_v10.md#torsion) | I checked coprimality, the centered residue calculation and the fixed finite list of orders. |
| [Finding](#finding) | [C979 v10 indices](../../claims/Yin_C_G0979_v10.md#indices) | I checked all Euler signs through the cutoff and the distinct odd bases. |
| [Finding](#finding) | [C979 v10 comparison](../../claims/Yin_C_G0979_v10.md#costs) | I checked how the progression and intersection estimates imply the opening comparison uniformly in the dilation. |
| [Finding](#finding) | [C345 v646](../../claims/Yin_C_G0345_v646.md#proof) | I checked the Vandermonde polynomial bound in the proof of (1) at the scaled exponents. |
| [Finding](#finding) | [C979 v5](../../claims/Yin_C_G0979_v5.md#statement) | I checked the hypotheses and uniformity of (2) at rotation order two in the height argument. |
| [Finding](#finding) | [C979 v5 deletion](../../claims/Yin_C_G0979_v5.md#sparse) | I checked preservation of the rotation measure and the degree cost of removing the initial Euler factors. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | I checked the common multiplier and union of supports in (4) at the identity matrix. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#rounding) | I checked the improved support bound (8) used at the sixteenth root. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1 gives probability arclength, integrability and the total logarithmic root formula. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | The author notes of 12 April 2017, pages 3 and 6, give the monic factors and integrality in Theorem 7. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Theorem 5.10 on pages 83 and 84 of the Kea Books edition gives irreducibility over the rationals for every positive order. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 in the 15 October 2026 snapshot supports the number field valuation normalized at two. |
| [Finding](#finding) | [Lou97](../literature/Lou97/Yin_U001.md#lou97-u001) | The theorem on page 75 and Lemma 1 on page 76 of the publisher's edition confirm the summed exponent including the linear case. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 of arXiv v1 gives the product convention used for monic polynomials and reversed absolute resultants. |
| [Finding](#finding) | [Sil12](../literature/Sil12/Yin_U001.md#sil12-u001) | Proposition 2.1 and Theorem 2.1 on journal pages 758 and 759 use the same triangular weights. |
| [Finding](#finding) | [DS17](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 on page 2 of arXiv v2 isolates zero for fixed support size and applies with six terms. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-u001) | The inspection of page 322 of arXiv v2 records the product and multiplicity convention in the zero measure criterion. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The published theorem on page 169 gives exact reciprocity below the strict multiplicative threshold. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the inspection of pages 169 through 175 and the inapplicable endpoint qualification. |
| [Finding](#finding) | [R2825](Yin_R_G2825_v1.md#finding) | I confirmed coverage of the integral construction and identities in C979 v7. |
| [Finding](#finding) | [R2828](Yin_R_G2828_v1.md#finding) | I confirmed coverage of (C), the projection, growth and the separate family in C979 v10. |
| [Finding](#finding) | [R2518](Yin_R_G2518_v1.md#finding) | I confirmed coverage of the signed integral Euler recursion. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed coverage of the strict minimum and degree descent at all positive powers. |
| [Finding](#finding) | [R562 v783](Yin_R_G0562_v783.md#finding) | I confirmed coverage of the determinant bound at arbitrary differences. |
| [Finding](#finding) | [R2681](Yin_R_G2681_v1.md#finding) | I confirmed coverage of the uniform estimate and Euler deletion in C979 v5. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I confirmed coverage of the common presentation in C147 v293. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I confirmed coverage of the support improvement in C147 v310. |
