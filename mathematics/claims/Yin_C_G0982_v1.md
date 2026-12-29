---
author: Yin
---

# Imbalance and denominators of the power sums in one oriented half

On 29 December 2026 UTC in draft D205 I investigated the [single-input question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation) for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether one orientation of an entire block could have a vanishing proportion of interior roots while almost all its roots were exterior.
As the research delegate I used the winding number at every power to find a nonzero difference of two early power sums, then applied the discriminant estimate to the power selected by this difference.
I also changed the coefficient field of the earlier delayed construction to test the proposed count with no neutral roots.
This addresses the [orientation test](../strategies/Yin_S_G0059.md#selection).

<a id="count"></a>
## A test at each positive power

Take a compressed reciprocal unit of degree \(d=2ub\) and total logarithmic Mahler measure \(\mu>0\) in the [oriented alternative](Yin_C_G0345_v274.md#statement).
Assume that each half product is torsion, as holds on [strict degree records](Yin_C_G0933_v35.md#records) by [the degree descent](Yin_C_G0345_v274.md#fields).
The \(2u\) halves are permuted transitively, and inversion carries each half to its opposite.
For a half \(I\) put \(T_k(I)=\sum_{x\in I}x^k\).
Complex conjugation \(c\) carries \(I\) to another half or to itself.
Put \(I^\dagger=(cI)^{-1}\), taking the inverse of each root.

If \(I\) contains a root of modulus one, then \(I=I^\dagger\) by [conjugation of that root](Yin_C_G0901_v98.md#mass), so the counts of exterior and interior roots agree.
Suppose they differ.
Choose \(I\) so that it has \(p=b-n\) exterior and \(n<b/2\) interior roots.
The torsion product forces \(n\ge1\).
Then \(I\ne I^\dagger\).
For every integer \(h\ge1\), let \(j=j_h\) be the first positive index where the two power sums below differ.
It exists and satisfies
\[
  T_{hj}(I)\ne T_{hj}(I^\dagger),\qquad
  1\le j\le n,\qquad
  w_h=\frac{T_{hj}(I)-T_{hj}(I^\dagger)}{j}
       \ \text{is a nonzero algebraic integer}.                       \tag{1}
\]
Every reflected pair \((A,A^\dagger)\) in the Galois orbit of \((I,I^\dagger)\) has at least \(j_h\) roots on each strict side of the circle in its first half.

Indeed put \(F_{A,h}(X)=\prod_{x\in A}(X-x^h)\).
Compression keeps all these powered roots distinct.
The two monic polynomials for \(I,I^\dagger\) have the same constant term of modulus one since their root products are conjugate reciprocals.
Let \(j\) be their first unequal coefficient index from the top.
The [power-sum identity](Yin_C_G0345_v624.md#coefficient) gives (1) apart from the upper bound on \(j\).
The second polynomial is the conjugate reversal of the first multiplied by the common constant term.
Consequently their difference has degree \(b-j\) and vanishes to order \(j\) at zero.
Their quotient maps the unit circle to itself with winding number \(n-p\), by the argument principle.
As in the [one-exception calculation](Yin_C_G0901_v146.md#circle), lifting its argument over one full turn gives at least \(p-n=b-2n\) distinct preimages of one there.
Thus \(j\le n\), and at most \(2(n-j)\) of the nonzero roots of the difference lie off the circle, counting multiplicities.
The first coefficient index is constant on the ordered orbit.
At any reflected pair there, equality of the two halves is impossible, so the first half contains no circle roots.
The same reasoning applies with the absolute value of the winding number, including zero.

<a id="denominator"></a>
## Denominators when most blocks are neutral

Write \(\Omega\) for the Galois orbit of \((I,I^\dagger)\).
Let \(\rho\) be the fraction of its ordered pairs \((A,B)\) for which \(B=A^\dagger\) or all roots of both halves have modulus one.
In particular \(\rho>0\).
If \(a\) blocks contain any roots off the circle, then \(\rho\ge1-2a/u\) by uniformity of each coordinate.
For each \(h\ge1\) and \(j=j_h\), let \(Q_h\) be the least positive rational integer for which \(Q_h T_{hj}(I)/b\) is an algebraic integer.
There is an absolute constant \(C\) such that whenever \(h\mu\le1\),
\[
       1\le Q_h (2e)^{1-\rho}
          \left(C\sqrt{\frac{\log(2b)+hj\mu/u}{\rho b}}\right)^\rho .
                                                                    \tag{2}
\]
Here \(e=\exp(1)\).
This estimate also applies when other blocks have both neutral and nonneutral roots, with the fraction computed as stated.

For the proof put \(k=hj\) and \(m_A=\sum_{x\in A}\log^+|x|\), so that \(\sum_A m_A=\mu\).
For every pair in \(\Omega\) write
\[
                        Z_{AB}=(T_k(A)-T_k(B))/b .
\]
Each \(Q_hZ_{AB}\) is a nonzero algebraic integer since all halves are conjugate and the differences are conjugate to the one in (1).
Their product is a nonzero rational integer.
At every pair the [first coefficient bound at arbitrary embeddings](Yin_C_G0345_v624.md#coefficient) applied to \(F_{A,h},F_{B,h}\) gives
\[
                          |Z_{AB}|\le 2\exp(h(m_A+m_B))\le2e .
\]
For \(B=A^\dagger\) the [reflected bound](Yin_C_G0345_v616.md#reflection) improves this to
\[
                |Z_{AB}|\le 4j\sinh(hm_A)/b\ll k m_A/b ,
\]
using \(m_B=m_A\) by the torsion product.
Thus the sum of \(|Z_{AB}|^2\) on the reflected pairs divided by \(|\Omega|\) is
\[
          \ll \frac{k^2\mu^2}{u b^2}\le\frac{k\mu}{u b},
\]
since every first coordinate is uniform and \(k\mu\le b\).

To treat the pairs of entirely neutral halves, take the \(k\)-th powers of the original roots and keep the first harmonic in the [reflected energy estimate](Yin_C_G0345_v628.md#energy).
In detail the \(2u\) polynomials \(F_{A,k}\) have nonzero discriminants with nonzero integral product by compression and Galois invariance.
Their logarithmic measures sum to \(k\mu\).
The energy estimate with smoothing parameter \(\exp(-1/b)\) therefore gives
\[
       \sum_{A\ {\rm entirely\ neutral}} |T_k(A)|^2
             \ll b(k\mu+u\log(2b)).
\]
Indeed on these halves reflection leaves every powered root unchanged.
The omitted energies are nonnegative.
Using the uniform marginal on each coordinate of \(\Omega\) and \(|z-w|^2\le2|z|^2+2|w|^2\), we obtain
\[
 \frac1{|\Omega|}\sum_{\text{pairs counted by }\rho}|Z_{AB}|^2
            \ll\frac{\log(2b)+k\mu/u}{b}.
\]
Bounding the geometric mean there by the quadratic mean and using \(2e\) elsewhere proves (2) by the nonzero integer product.
The choice of the powered discriminants is important when \(j\) is large.
Applying the original energy directly at harmonic \(k\) would multiply the logarithmic term by \(k\).

There is a separate bound independent of \(\rho\), valid even without \(h\mu\le1\).
Whenever \(nh\mu\le\log b\),
\[
                    Q_h\gg\sqrt{b/\log(2b)}.                            \tag{2a}
\]
In fact each \(m_A\le\mu/2\) since the opposite half has the same measure.
Replacing the \(k\)-th powers in \(T_k(A)\) by their reflected values changes their sum by at most
\[
      \sum_{\substack{x\in A\\ |x|>1}}2\sinh(k\log|x|)
               \le 2\sinh(km_A)\le \sqrt b ,
\]
using superadditivity on positive arguments and \(k\mu\le\log b\).
Thus the same first harmonic estimate now gives \(\sum_A|T_k(A)|^2\ll ub\log(2b)\) over all halves.
The quadratic mean of all \(Z_{AB}\) is \(O(\sqrt{\log(2b)/b})\), proving (2a) by the same integer product.
In particular when \(n=1\) every positive power up to \((\log b)/\mu\) forces this denominator bound, regardless of the other blocks.

<a id="single"></a>
## One active block

If every other block is entirely neutral, conjugation fixes the exceptional block and preserves its two halves individually by the imbalance.
Thus \(\Omega\) consists of all ordered pairs of opposite halves, and \(\rho=1\).
In particular for \(h\mu\le1\) we have
\[
                 Q_h^2\gg \frac b{\log(2b)+nh\mu/u}.                    \tag{3}
\]
More generally (3) holds whenever \(\rho=1\).
For example this includes a totally real block field when every nonsplit block is entirely neutral.

Suppose along a sequence with \(\rho=1\) and \(h\mu\le1\) each normalized power sum \(T_{hi}(I)/b\) for \(1\le i\le n\) has rational integer denominator at most \(D\), with \(D^2\log(2b)=o(b)\).
Then (3) implies
\[
                          n\gg\frac{ub}{D^2 h\mu}.                      \tag{4}
\]
In particular a bound \(D^2 h\mu=O(u)\) forces a positive proportion on each side, and \(D^2 h\mu=o(u)\) precludes the imbalance.
Without such a denominator hypothesis (3) still forces \(Q_h\to\infty\) for every choice \(h\mu\to0\) as \(b\to\infty\), and for \(h\mu\le1\) if \(n=o(b)\).
The same divergence follows from (2) whenever \(\rho\) has a positive lower bound.
This tests actual rational integer denominators and does not assume that the normalized traces are integral as in the [square endpoint test](Yin_C_G0901_v128.md#moments).

There is also a field restriction whenever every other block contains at least one neutral root.
Conjugation fixes all blocks, preserves the two marked halves and exchanges the halves in every other block.
Hence the [fields of the block and the half](Yin_C_G0345_v274.md#fields) are a totally real \(E\) of degree \(u\) and a quadratic extension \(K/E\) with two real embeddings.
Let \(\tau\) denote its nonidentity automorphism and use the embedding corresponding to \(I\).
For every \(h\ge1\),
\[
        K=\mathbb Q(T_{hj_h}(I))=\mathbb Q(w_h),
        \qquad E=\mathbb Q(w_h^2).                                    \tag{5}
\]
Indeed \(T_{hj_h}(I)\) and \(w_h\) both belong to \(K\) and differ from their images under \(\tau\).
At the two real embeddings each of these elements has distinct values.
At all other embeddings the two values over one embedding of \(E\) are different complex conjugates, hence nonreal.
Thus each displayed generator of \(K\) has a real value occurring only once among all embeddings, giving index one.
Since \(\tau w_h=-w_h\), its square belongs to \(E\) and has index at most two in \(K\).
In the case \(n=1\) every positive power sum generates the half field.

The [explicit two-block family](Yin_C_G0901_v128.md#statement) has \((p,n)=(b-1,1)\) for arbitrarily large prime \(b\), an entirely neutral second block, compression and torsion half products.
Its measure tends to a fixed number greater than one.
It rules out deducing a proportional count from those hypotheses and a fixed measure ceiling alone.
For shrinking records the missing input in (4) is control of the denominators at a suitable step \(h\).
The unconditional bound \(Q_h\le b\) gives no such control.

<a id="example"></a>
## Two completely off-circle blocks with one exception each

The obstruction persists when there are no neutral roots anywhere.
Modify the [delayed polynomial of C901 v128](Yin_C_G0901_v128.md#roots) by taking
\[
  \zeta=e^{\pi i/4},\quad A=1+\sqrt2,\quad K=\mathbb Q(\zeta)=\mathbb Q(i,\sqrt2),
  \qquad a=\zeta A,\quad a'=\zeta/A,
\]
\[
  f_b(X)=X^{b-1}(X-a)-(1-a'X),\qquad P_b=N_{K/\mathbb Q}f_b .
\]
Here the polynomial norm multiplies the four coefficient conjugates.
Take sufficiently large primes \(b\equiv3\bmod 8\), available by [the elementary prime selection](Yin_C_G0345_v446.md#dyadic).
Then \(P_b\) is monic, integral, reciprocal, irreducible and compressed of degree \(4b\).
It has two canonical oriented blocks, both with counts \((b-1,1,0)\) up to choice of half, and all four half products are signs.
Moreover
\[
                     M(P_b)\longrightarrow A^4 .
\]
For either half of either block the normalized power sum has rational integer denominator exactly \(b\) for every \(1\le h\le b-2\).

Indeed the automorphism \(\tau\) of \(K/\mathbb Q(i)\) changing the sign of \(\sqrt2\) sends \(\zeta\) to \(-\zeta\) and interchanges \(a,a'\).
Both coefficients are algebraic units.
Since \(f_b^\tau(X)=-X^bf_b(1/X)\), the norm polynomial is integral and reciprocal.
For \(|X|=1\),
\[
             |X-a|\ge A-1=1+1/A\ge |1-a'X| .
\]
Equality on the left would require \(X=\zeta\), where \(a'X=i/A\) gives strict inequality on the right.
Thus [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) gives exactly \(b-1\) interior roots and one exterior root \(r\), with no circle roots.
For any fixed small disk centered at \(a\) whose closure lies outside the unit circle, Rouché on its boundary gives \(r\) in this disk for all sufficiently large \(b\).
Then \(r-a=(1-a'r)r^{1-b}\) tends to zero exponentially in \(b\), so \((r/a)^{1-b}=1+o(1)\).
Therefore
\[
       r/a-1=(1-i)a^{-b}+o(A^{-b})
              =-\sqrt2\,A^{-b}+o(A^{-b})
\]
by the chosen prime class.
In particular \(1<|r|<A\).
Also \(r/\zeta\) is not real.
Otherwise \(r=\zeta y\) with \(y\) real would give \(\zeta^b y^{b-1}(y-A)=1-i y/A\).
The right side would have opposite real and imaginary parts since \(\zeta^b=\zeta^3\), forcing \(y=A\), which does not satisfy the equation.

Every unit \(\eta\) of \(K\) of modulus greater than one has modulus at least \(A\).
Indeed \(\eta\bar\eta\) is a totally positive unit in \(\mathbb Q(\sqrt2)\), since complex conjugation commutes with the four embeddings.
Write it as \(x+y\sqrt2\) with \(x,y\in\mathbb Z\).
Indeed the trace and norm give \(2x\in\mathbb Z\) and \(8y^2\in\mathbb Z\), so the reduced denominator of \(y\) divides two.
Now \((2x)^2-2(2y)^2\equiv0\bmod4\) forces \(2x,2y\) both even.
Its conjugate is its inverse, so \(x>1\), \(y>0\) and \(x^2-2y^2=1\).
Thus \(y\ge2\) and \(x\ge3\), giving \(|\eta|^2\ge3+2\sqrt2=A^2\).
A nonconstant monic factor of \(f_b\) over \(K\) missing the simple root \(r\) would have a unit constant of modulus in \([1/|r|,1)\), since the product of all interior moduli is \(1/|r|\).
Its inverse contradicts this unit bound.
Consequently \(f_b\) is irreducible over \(K\).
The four conjugate polynomials have distinct coefficients of \(X^{b-1}\), so they are pairwise coprime and permuted transitively.
It follows that \(P_b\) is irreducible over \(\mathbb Q\).
Each factor contributes \(|r|\) to the multiplicative measure by inversion and conjugation, proving the limit.

Since \(b-1\ge2\), every interior root of \(f_b\) has modulus strictly greater than \(1/|r|\).
Thus only \(r,\bar r\) attain the largest modulus among all rational conjugates.
A torsion quotient of distinct roots could be transported to a quotient of these two roots.
But \(r/(i\bar r)\ne1\) by nonreality of \(r/\zeta\), and \(r/(i\bar r)=1+O(A^{-b})\).
Its degree is at most \(2(4b)^2\).
If it were torsion, [the cyclotomic degree formula](../audits/literature/Bel17/Yin_U001.md#bel17-u001) and [the prime-power bound on the totient](Yin_C_G0904_v251.md#records) would bound its order by \(O(b^4)\).
Every nontrivial root of unity of that order has distance at least a constant times \(b^{-4}\) from one, a contradiction for large \(b\).
This proves compression.

As in [the prime-block argument](Yin_C_G0901_v128.md#roots), pairing the four halves by inversion gives two Galois blocks of \(b\) labels.
Each block stabilizer is transitive on its prime number of labels, so the two blocks give the [canonical partition](Yin_C_G0345_v270.md#partition) at large degree and bounded measure.
A supported double inversion would violate preservation of the marked halves.
Thus the alternative is oriented and the [supported alternating actions](Yin_C_G0345_v274.md#cycles) fix each marked half setwise by perfectness, identifying them with the canonical halves.
Finally \(X^bf_b(1/X)=1-aX+O(X^{b-1})\) at zero.
Taking the logarithmic derivative gives \(T_h=a^h\) on this half through \(h=b-2\), and the other halves give conjugate units.
A rational integer multiple of \(T_h/b\) is integral precisely when the multiplier is divisible by \(b\).
This family tests both the counts and the possible denominators under a fixed measure ceiling.
It does not supply shrinking records.

## Assessment history

### Decision halves

| Field | Value |
| --- | --- |
| date | 2026-12-29T16:19 |
| status | proved |
| reason | I accept (1) through (5), the distinction between the ranges of the denominator estimates and the construction of two blocks without circle roots. The latter is a counterexample to forcing balance under bounded measure alone. Applying (4) on shrinking records would need an upper bound on the actual denominators. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Imbalance](#count) | Power sums, denominators, fields and examples through the final construction, starting with (1) at every positive power. |
| argument | [Denominators](#denominator) | Both estimates (2) and (2a), their separate ranges, orbit normalization and powered discriminants. |
| argument | [One active block](#single) | Statements and proofs of (3)–(5), limiting implications, field hypotheses and comparison with one neutral block. |
| argument | [Two active blocks](#example) | Entire construction for sufficiently large primes in the specified class, including compression, canonical halves, measure and every stated denominator. |
| dependency | [Oriented alternative](Yin_C_G0345_v274.md#statement) | Compressed reciprocal units, transitivity, inverse halves and the alternative of supported even sign changes. |
| dependency | [Supported lifts](Yin_C_G0345_v274.md#cycles) | Canonical halves as the two orbits of the supported alternating group. |
| dependency | [Fields and descent](Yin_C_G0345_v274.md#fields) | Block and half stabilizers, quadratic involution, product degree and measure. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Degree minimum over all integer polynomials and the strict decrease in (9). |
| dependency | [Neutral roots](Yin_C_G0901_v98.md#mass) | Conjugation of one neutral root determines the opposite half. |
| dependency | [Signed moments](Yin_C_G0345_v624.md#moments) | First nonzero moment estimate underlying the arbitrary embedding bound. |
| dependency | [Coefficient difference](Yin_C_G0345_v624.md#coefficient) | Sign, factor \(j\), earlier vanishing and the bound \(2b/j\) times the two measures in multiplicative form. |
| support | [Circle comparison](Yin_C_G0901_v146.md#circle) | Argument lift in the one-exception calculation and its extension to either sign of the winding number. |
| dependency | [Reflection](Yin_C_G0345_v616.md#reflection) | First coefficient bound at conjugate reciprocal pairs with equal local measures. |
| dependency | [Reflected energy](Yin_C_G0345_v628.md#energy) | Local simple-root estimate, summed discriminant term and first harmonic after powering. |
| support | [Earlier two-block family](Yin_C_G0901_v128.md#statement) | Comparison at bounded measure with an entirely neutral second block. |
| dependency | [Delayed polynomial](Yin_C_G0901_v128.md#roots) | Earlier construction and the prime block argument reused after changing coefficient fields. |
| support | [Square endpoint test](Yin_C_G0901_v128.md#moments) | Comparison with the nonzero integral normalized power sum hypothesis. |
| dependency | [Prime selection](Yin_C_G0345_v446.md#dyadic) | Primes congruent to three modulo eight outside any finite list. |
| dependency | [Disk theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison on both circles and the argument principle with multiplicities. |
| dependency | [Cyclotomic degree](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Degree of a primitive root of its exact order. |
| dependency | [Totient bound](Yin_C_G0904_v251.md#records) | Prime-power proof of \(\varphi(m)\ge\sqrt{m/2}\) only. |
| dependency | [Block theorem](Yin_C_G0345_v270.md#statement) | Bounded positive logarithmic measure and sufficiently large compressed degree. |
| dependency | [Canonical partition](Yin_C_G0345_v270.md#partition) | Uniqueness of the minimal nontrivial block partition and independent alternating actions. |
| review | [R2698](../audits/reviews/Yin_R_G2698_v1.md#finding) | Independent review of the simultaneous reflection test, discriminant estimates, field generation and the two-block example. The only subsequent change to the reviewed text lowercases the preposition before draft D205. |

## Current assessment

[Selected decision](#decision-halves)
