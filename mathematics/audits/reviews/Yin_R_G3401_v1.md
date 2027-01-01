---
author: Yin
---

# Independent review of the dominant coefficient estimate on small orbits

## Finding

At 2027-01-01T17:59 UTC I found the full argument of [C1036 v5](../../claims/Yin_C_G1036_v5.md#statement) valid at its stated scope, including equality in the upper bound \(\sqrt{8/3}\) for the limit superior.
The strict coefficient conclusion and the logarithmic comparison both follow for varying dimensions and supports.
The two-variable application and the conditional example also hold.
This intermediate review makes no Task assessment.

Sheng Yin is the human record author.
I worked as a separate agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the fixed candidate and the relevant mathematical arguments in its Claim inputs with assessment histories withheld.
I then checked the applicable input decisions, earlier findings and local source evidence at the interfaces below.
I received no development dialogue or author defense.
The SHA-256 of the entire working file `Yin_C_G1036_v5.md` is `D49C02149A3A33AD8678D97AD2FAB8EEE24F49F64A10F22793812F544CB5FBAF`.
The finding applies to those bytes, with the fixed Claim versions and the cited passages identified below.

### Orbit averages in varying dimension

Translating the support into \(\prod_j[0,D_j]\) changes the orbit logarithm by a linear combination of mean log moduli of units, each zero by the norm.
It preserves the coefficient moduli and the torus modulus.
For \(s_j=\log|\sigma x_j|\), the damping exponent of the shifted term \(k\) is \(\sum_j(D_j s_j^+-k_j s_j)\), between zero and \(\sum_jD_j|s_j|\).
Consequently \(1-e^{-t}\le t\) for \(t\ge0\) gives (4) with upper bound \(2\sum_jD_jh(x_j)\).
Indeed the positive and negative parts of each \(s_j\) have equal mean \(h(x_j)\), with every complex embedding counted.
Also \(\mathbb E b_\sigma=\sum_jD_jh(x_j)\).

For fixed \(A\), any sequence violating uniformity in (5) would select nonzero \(v\) with \(h(x^v)\le\sum_j|v_j|h(x_j)\le A\sum_jD_jh(x_j)\to0\).
A torsion value would give a relation after taking a positive power, so these points avoid every proper algebraic subgroup in dimension one.
The full embedding average pushes forward to the conjugate average of \(x^v\) by equal extension counts.
Bilu's theorem applied to the real and imaginary parts of the bounded continuous phase on \(\mathbb C^\times\) gives zero in the limit, a contradiction.
Zero spans force the corresponding frequencies to vanish, including the vacuous case when all spans vanish.

For a polynomial test the error is bounded by the supremum of the absolute values in (5) times the sum of absolute coefficients.
For \(|fg|^{2k}\), \(k=1,2\), these sums are at most \((3/2)^{2k}\) and each frequency coordinate has modulus at most \(k(D_j+|v_j|)\le4D_j\).
This follows by taking differences of exponents of \(fg\) before summing \(k\) differences, with \(v=0\) for this count when \(g=1\).
Replacing the phase value of \(f\) by \(Z_\sigma\) costs \(o(1)\) by (4) and the bounded moduli.
For the logarithm in (6) truncation at \(N\) costs at most \(\sum_{m>N}2^{-m}/m\), and every retained frequency \(mv\) is nonzero and covered by (5) with \(A=N\).
All these comparisons allow the phase of \(\lambda\) to depend on the polynomial.

### The second moment and strictness

Put \(q=Le^{-W}\), \(p=3/8\) and \(H=|Z_\sigma g(z_\sigma)|^2\).
Finiteness of the lower bound and \(|g|\ge1/2\) give \(0<H\le9/4\).
The log mean is at least \(-2\log q-2\mathbb E b_\sigma+2\mathbb E\log|g(z_\sigma)|\), with limit inferior at least \(\log p\).
This and the second moment comparison give (7), from which concavity yields the moment lower bound on every subsequence.
If \(\mathbb E H\to p\), the nonnegative mean tangent error \(\log p+(\mathbb E H-p)/p-\mathbb E\log H\) tends to zero.
Since \(-(\log t)''\ge(9/4)^{-2}\) throughout the range, this forces \(\mathbb E(H-p)^2\to0\) even if some values approach zero.
The two moment comparisons give (8) by expansion of the square.

Suppose there is a subsequence with \(a\to a_*\le1/2\), \(b\to b_*\) and \(c\to t\).
For \(g=1\), \(p\le\liminf S\) and \(S\le a^2+(1-a)b\) force \(b_*>0\).
For the two largest terms use \(v=w-u\).
In their coset of \(\mathbb Z v\), number \(u,w\) by \(0,1\).
Every other edge \((i,i+1)\) charges \(i\) for \(i<0\) and \(i+1\) for \(i\ge1\).
In each other coset charge the second endpoint.
These charges are distinct and avoid both largest positions even with gaps or a nonprimitive \(v\).
The other products therefore cost at most \(ac\), giving \(|C_v|\ge ab-ac\).
The cross term in the integral is \(-2\operatorname{Re}(\overline\lambda C_v)\), so the stated phase minimizes it at fixed modulus.

For \(0\le t\le1/4\), \(a_*\) lies in \([(1-t)/2,1/2]\).
The sum \(a_*^2+(1-t-a_*)^2\) increases there and \(a_*(1-2t-a_*)\) decreases there.
Bounding the remaining squares by \(c^2\) gives the upper bound \(L_t\) and the correlation gives the lower bound \(R_t\) in (9).
Here \(L_t\ge p\) and \(L_t-2R_t=t+2t^2\ge0\).
With modulus \(R_t/L_t\) the upper bound for the limit superior of the integral minus \(p\) is \(t(t-1/4)^2(4t-2)/L_t\) by expansion.
It is negative in the interior.
At either endpoint the integral converges to \(p\) and \(S\to L_t\), since a fixed deficit in \(S\) on any subsequence would lower the bound strictly.

For \(t\ge1/4\) the bound \(b_*\le\min(a_*,3/4-a_*)\) gives at most \(a_*\) up to \(3/8\).
On \([3/8,1/2]\) the upper bound minus \(p\) equals \(2(a_*-3/8)(a_*-1/2)\).
Equality forces the upper bound on \(b_*\) to be attained, hence \(t=1/4\).
The pair \((3/8,3/8)\) gives a sum of squares at most \(22/64\) in the limit, leaving only \((1/2,1/4)\).

At \(t=0\) the outer terms of the two-term truncation times \(g\) have exponents \(u,u+2v\).
Their unique contribution at \(2v\) in the squared modulus has magnitude \(|\lambda|ab\to1/8\).
At \(t=1/4\), \(g=1\) and the residual squares sum to \(1/16+o(1)\) with residual mass \(1/4+o(1)\).
Their ratio bounds the next largest modulus from below, forcing it to tend to \(1/4\).
For the resulting trinomial the difference between the lexicographic extremes is attained uniquely by translation invariance of that order.
Its Fourier coefficient has magnitude at least \(1/16-o(1)\).
Both truncations cost \(o(1)\) uniformly in squared modulus by the discarded coefficient mass.
At every nonzero frequency, even one varying along the sequence, Cauchy–Schwarz bounds the coefficient modulus by the square root of the integral in (8), excluding both cases.

### Logarithms and normalization

The strict limit inferior gives \(|f|\ge2a-1\ge\eta>0\) on the torus eventually.
Dividing the remainder by the dominant term gives coefficient sum at most \(\rho<1\) uniformly.
The real part of each power of order \(m\) has frequencies within \(mD_j\) in coordinate \(j\) and coefficient sum at most \(\rho^m\).
The common tail bound \(\sum_{m>N}\rho^m/m\) permits first using (5) at fixed truncation and then passing to the logarithm, with the constant \(\log a\) canceling.
The tangent inequality at \(|f(z_\sigma)|\) bounds the excess of \(\log|Z_\sigma|\) by \(\eta^{-1}|Z_\sigma-f(z_\sigma)|\).
This needs no lower bound for \(|Z_\sigma|\) uniform in the embeddings.
Adding \(\mathbb E b_\sigma=o(1)\) and restoring \(\log L\) on both sides gives the direction in (2).
When \(q\to1\), the log mean bound for \(g=1\) gives \(S\to1\), hence \(a\to1\) since \(S\le a\le1\).
Undoing the shift and matching the phase gives coefficient error \(|qa-1|+q(1-a)\to0\).

### The arithmetic specialization and example

Bounded degree gives only finitely many integer polynomials below the fixed measure ceiling by the coefficient bounds, so shrinking records have \(d\to\infty\).
Strict decrease excludes zero roots and forces irreducibility, since additivity would otherwise give a lower-degree factor with positive measure at most \(\mu\).
The nonzero extreme coefficients have modulus at most \(e^\mu<2\) eventually, so they have modulus one.
Smyth's strict multiplicative threshold gives reciprocity once \(e^\mu<\theta_0\).
For a root \(\alpha\), a proper field \(E=\mathbb Q(\alpha^k)\subsetneq K=\mathbb Q(\alpha)\) would give a lower-degree unit \(\gamma=N_{K/E}\alpha\).
All extensions of each embedding of \(E\) have the same modulus on \(\alpha\), giving \(\mu=[E:\mathbb Q(\gamma)]m(\gamma)\).
Even equality of measures contradicts strict decrease.
Thus no distinct roots have torsion quotient, compression is trivial and the labels are inverse pairs.
In C345 v270 the measure is eventually bounded by a fixed constant and \(b\gg d/\log^{212}(3d)\to\infty\), so two labels omit a position in every block.
I also checked the pair conclusion directly from C345 v264.
A relation \(x^i=y^j\) with both exponents nonzero forces \(|i|=|j|\) by equal positive height \(\mu/d\), yielding a torsion quotient with \(y\) or \(y^{-1}\).
A single nonzero exponent would force torsion.

The span hypothesis now gives exactly the height sum in (1).
The product over distinct pairs is invariant in the rational splitting field and integral because negative powers of units remain integral.
Its nonzero integer value has \(p\)-valuation at least \(s_p|J_p|\) since even the omitted pairs have nonnegative valuation in the chosen embedding.
Summing at the selected primes gives at least \(nW\) for the real log modulus of the product.
The embeddings of the pair field correspond to the \(n\) pairs, each with the same extension count, giving (1) and then (3).
This uses only the stipulated inequalities on each subset, including any eligible Frobenius graph.
Each of the \(d\) first coordinates has \(n/d\le d\) distinct partners by transitivity.
A rational polynomial vanishing at one pair vanishes at all pairs.
Degrees below \(n/d\) in the second variable and below \(d\) in the first force successively every coefficient and the polynomial to vanish.
These rectangle spans also give a height sum at most \(2\mu\).

For \(1+2X-X^2\) the length is four and the largest modulus is two.
The unit norm and total measure bound every conjugate modulus between \(e^{-\mu}\) and \(e^\mu\).
Both roots \(1\pm\sqrt2\) lie away from a fixed closed annulus about the circle, so the cutoff gives a single bounded continuous test agreeing eventually at all conjugates.
The nontorsion points have height tending to zero.
Bilu and the root formula give \(W\to\log(1+\sqrt2)\), since just the positive root lies outside.
Thus the conditional example has limiting ratio \(4/(1+\sqrt2)>\sqrt{8/3}\) and leaves the optimal threshold undetermined.
It uses the orbit mean and yields no finite-place saving example.

### Source evidence and limits

I checked the local records of primary inspection at the cited editions and accept the established statements at the indicated scopes.
I did not reopen original publications or independently audit their proofs.
Den09 supplies Haar probability and natural logarithms.
After removing zeros at zero, Hay59 (1.2) adds the interior terms \(\log(1/|\alpha|)\) to the log modulus at zero, retaining the leading coefficient and all multiplicities.
The boundary argument gives integrability and zero correction at circle roots.
Smy08 supplies the degree divisor for height, avoiding the normalization issue recorded for Den09.
I used Bil97 only in dimension one and Mil22 for finite Galois action and fixed fields.
For the block size comparison, AD99 Theorem 1.6 uses the absolute joint degree \(J\le2db\) and exponent \(2(3(3!)^2-2)=212\).
Together with \(J\le d^2\) this gives the stated growth at bounded measure for two independent representatives in a block.
I checked the existing rank and record reviews only for the indicated interfaces.
The classification of possible block actions upstream of C345 v270 lies outside this review.
The direct pair check above covers precisely the independence needed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1036_v5.md#origin) | The opening question supplies context for the length restriction and the scope of the integral comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1036_v5.md#statement) | I checked the varying data, endpoint, both conclusions, monomial limit and conditional application. |
| [Finding](#finding) | [Phase averages](../../claims/Yin_C_G1036_v5.md#orbit) | I checked (4)–(6), the unit shift, strictness, field multiplicities and uniform truncation. |
| [Finding](#finding) | [Binomial test](../../claims/Yin_C_G1036_v5.md#test) | I checked (7)–(10), the variance bound, the correlation charges, the phase and the optimization on both intervals. |
| [Finding](#finding) | [Equality cases](../../claims/Yin_C_G1036_v5.md#endpoints) | I checked both truncations and their nonzero Fourier coefficients at moving frequencies. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_G1036_v5.md#transfer) | I checked the uniform series, direction of comparison, rescaling and coefficient error. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G1036_v5.md#application) | I checked the orbit norm, local contributions, rectangle and the conditional example including its limiting ratio. |
| [Finding](#finding) | [Haar normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 (arXiv v1, Section 1, pages 1–2) supplies the probability integral and the logarithm convention. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the recorded derivation for zero roots, circle zeros, multiplicities and the leading coefficient. |
| [Finding](#finding) | [Height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the degree factor required for the absolute height of an algebraic integer. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Hay59 (Part I, Section 1.2, pages 3–4) supplies the centered identity (1.2) and the boundary argument. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Smy08 (arXiv v2, pages 322–327) gives total measure divided by degree and the weights for the embedding average. |
| [Finding](#finding) | [Small points](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1 of Bil97 (published edition, pages 465–467) applies to the selected monomials and the fixed annular test. |
| [Finding](#finding) | [Bilu evidence](../literature/Bil97/Yin_U001.md#bil97-u001) | I checked the edition and the limits of the recorded statement inspection for Theorem 1.1. |
| [Finding](#finding) | [Splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | Chapters 2–3 of Mil22 supply the finite Galois action, conjugate orbits and rational fixed field used for the product. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decrease, the unit and reciprocal properties, preservation of power degree and the shrinking regime. |
| [Finding](#finding) | [Record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selected scope for the record argument and its evidence. |
| [Finding](#finding) | [Record review](Yin_R_G1890_v1.md#finding) | I compared the independent finding for strict minima and norm descent with the use here. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | The theorem on page 169 of Smy71 applies below the strict multiplicative threshold to the monic irreducible minimizer. |
| [Finding](#finding) | [Reciprocity evidence](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on pages 169–175 and the qualification concerning the coefficient lemma. |
| [Finding](#finding) | [Power descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at a degree drop, including equal moduli in each fiber and the exact measure multiplicity. |
| [Finding](#finding) | [Norm hypothesis](../../claims/Yin_C_G0231_v1.md#statement) | Part D applies to a nonzero nontorsion algebraic integer at a positive exponent lowering the degree. |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | I confirmed the selection of the retained norm proof and its self-review. |
| [Finding](#finding) | [Descent review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the self-review on the norm identity used by the record argument. |
| [Finding](#finding) | [Labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked trivial compression, inverse pairs and direct independence by equality of the two heights. |
| [Finding](#finding) | [Block growth](../../claims/Yin_C_G0345_v264.md#block) | I checked the two-coordinate specialization in (2) for independent labels at bounded measure. |
| [Finding](#finding) | [Product inequality](../literature/AD99/Yin_U001.md#ad99-u001) | Pages 145–148 of AD99 give the hypotheses, joint degree and exponent of Theorem 1.6 used for block growth. |
| [Finding](#finding) | [Rank two](../literature/AD99/Yin_U001.md#exact-selected-statement) | I checked the absolute product bound at two independent coordinates with exponent 212. |
| [Finding](#finding) | [Label decision](../../claims/Yin_C_G0345_v264.md#decision-alternating-sections-mahler-spectrum-reviewed) | I checked the selected compression and block-size inputs for this physical version. |
| [Finding](#finding) | [Label review](Yin_R_G0562_v264.md#finding) | I checked the earlier coverage of compression, pair independence and the two-height estimate. |
| [Finding](#finding) | [Omission criterion](../../claims/Yin_C_G0345_v270.md#statement) | I checked the bound on the number of blocks and the omission hypothesis for two distinct inverse pairs. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked how the uniform lower bound on block size gives the required growth. |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0345_v270.md#rank) | I checked why a zero coordinate on every block rules out a relation under the stated alternating actions. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0345_v270.md#decision-independent-alternating-blocks-reviewed) | I checked selection of the omission result and the scope of its fixed supporting inputs. |
| [Finding](#finding) | [Rank review](Yin_R_G0562_v270.md#finding) | I checked the independent coverage of block sizes and signed relations and its stated reliance on the separate classification input. |
