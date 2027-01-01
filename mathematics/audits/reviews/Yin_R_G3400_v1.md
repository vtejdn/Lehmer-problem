---
author: Yin
---

# Independent review of the dominant coefficient and the logarithmic orbit estimate

## Finding

I find the complete argument of [C1036 v5](../../claims/Yin_C_G1036_v5.md#statement) valid under its stated sequence hypotheses, including equality in the upper bound on the limit superior in (1).
The strict lower bound on the largest coefficient fraction gives a gap above one half along the given sequence.
The comparison of logarithms is one-sided.
The application to strict records and the example at a larger length ratio are conditional on the existence of shrinking records.
This finding concerns the intermediate Claim only and leaves both alternatives of Lehmer's problem open.

Sheng Yin is the human record author.
At 2027-01-01T17:58 UTC I completed this review as a delegated agent in a fresh isolated context with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1036_v5.md` with SHA-256 `D49C02149A3A33AD8678D97AD2FAB8EEE24F49F64A10F22793812F544CB5FBAF`.
I formed my initial findings from the candidate and the relevant mathematical statements and arguments before consulting the fixed input decisions, earlier findings and source inspection reports.
I received no proof-development discussion or author defense.
I then checked the cited evidence at the interfaces described below.

### Moving dimension and damping

The monomial shift preserves the orbit mean because each unit satisfies \(\mathbb E\log|\sigma x_j|=0\).
It also preserves coefficient moduli and torus moduli.
For a shifted exponent \(k\) put \(l_j=\log|\sigma x_j|\).
The loss in its real exponent after damping is
\[
 b_\sigma-\sum_j k_j l_j
 =\sum_{l_j\ge0}(D_j-k_j)l_j+\sum_{l_j<0}k_j|l_j|
 \in\left[0,\sum_j D_j|l_j|\right].
\]
The bound \(1-e^{-s}\le s\) for \(s\ge0\) gives (4) after summing with absolute coefficient weights.
Equal extension counts and the unit norm give \(\mathbb E b_\sigma=\sum_jD_jh(x_j)\) and \(\mathbb E|l_j|=2h(x_j)\).
Both normalized values lie in the closed unit disk, so the mean error also tends to zero for each fixed power of their moduli, including after multiplication by the bounded test factor.

For any violating subsequence in (5), choose one offending nonzero vector per index.
A torsion value of \(x^v\) would give a nontrivial relation by taking a positive power.
The resulting one-dimensional sequence is strict since every proper algebraic subgroup of the multiplicative group is finite.
Its height is at most \(\sum_j |v_j|h(x_j)\le A\sum_jD_jh(x_j)\), using the unit norm also for negative powers.
The phase map is bounded and continuous on the punctured plane, its circle mean is zero, and every embedding of the smaller field occurs equally often.
Thus Bil97, Theorem 1.1, contradicts the violation.

For each fixed frequency range multiplier the uniform error times the sum of absolute coefficients bounds the difference of the two means.
This removes dependence on the number of frequencies and the dimension.
Zero spans force the corresponding frequency coordinates to vanish, including the case of a single monomial.
The fixed products in (7) and (8) meet these bounds by convolution.
For (6) the tail after degree \(N\) is bounded by \(\sum_{k>N}2^{-k}/k\), and every retained frequency \(kv\) is nonzero.
The truncation can therefore be fixed before taking the sequence limit.

### Logarithmic lower bound and correlation

For \(w=|Z_\sigma g(z_\sigma)|^2\) the mean logarithm is at least
\[
 -2\log(Le^{-W})-2\mathbb E b_\sigma+2\mathbb E\log|g(z_\sigma)|.
\]
All terms are finite since the orbit values are nonzero and \(|g|\ge1/2\).
The limit inferior is at least \(\log(3/8)\), so concavity and the moment comparison give (7).
If the Haar second moment tends to \(q=3/8\), then \(\mathbb E w\to q\).
The expected difference between the tangent at \(q\) and \(\log w\) tends to zero.
Since \(-(\log w)''\ge(9/4)^{-2}\) on \(0<w\le9/4\), this controls \(\mathbb E(w-q)^2\) even for very small \(w\).
The second and fourth moment comparisons give (8).

On a subsequence with \(a\to a_*\le1/2\) and \(b\to b_*\), the bound \(3/8\le\liminf S\le a_*^2+(1-a_*)b_*\) forces \(b_*>0\).
For \(v=w-u\) in the exponent notation of the candidate, the edges along each coset of \(\mathbb Z v\) are consecutive integer steps, even if \(v\) is nonprimitive.
Removing the distinguished edge and charging outwards on its two sides uses each remaining position there at most once.
Using the forward endpoint in every other coset has the same property.
The total other contribution is at most \(ac\), hence \(|C_v|\ge a(b-c)\).
For complex coefficients the cross term in the norm square is exactly \(-2\operatorname{Re}(\overline{\lambda}C_v)\) because \(C_v=\sum_\nu A_{\nu+v}\overline{A_\nu}\).
The chosen phase of \(\lambda\) therefore gives the stated negative term, including zero correlation.

For \(0\le t\le1/4\) the limiting interval for \(a_*\) is \([(1-t)/2,1/2]\).
The sum \(a_*^2+(1-t-a_*)^2\) increases there and \(a_*(1-2t-a_*)\) decreases there.
Together with the remainder square bound \(c^2\) these give (9).
The identity \(L_t-2R_t=t+2t^2\) permits the multiplier, and expansion gives \(L_t^2-3L_t/8-R_t^2=t(t-1/4)^2(4t-2)\).
This is strictly negative in the interior.
At either endpoint (7) forces equality in the second moment bound, and any fixed deficit in \(S\) along a further subsequence would violate it.
For \(t\ge1/4\) the two bounds on \(b_*\) give the stated linear and strictly convex quadratic bounds.
Equality requires \((a_*,b_*)=(3/8,3/8)\) or \((1/2,1/4)\).
The former gives at most \(22/64\) from the sum of three squares, leaving only the latter and \(t=1/4\).

### Strictness and transfer

Equation (8) bounds every nonconstant Fourier coefficient of \(|fg|^2\) by the same vanishing \(L^2\) norm after subtracting \(3/8\), by Cauchy–Schwarz.
At \(t=0\) the two retained terms multiplied by \(g\) have extreme coefficients \(A_u\) and \(-\lambda A_w\) at \(u\) and \(u+2v\).
Only these give the difference \(2v\), with product modulus tending to \(1/8\) regardless of the middle coefficient.
At \(t=1/4\) the residual square sum tends to \(1/16\) and the residual mass tends to \(1/4\).
Their ratio bounds the largest residual modulus from below and the mass bounds it from above.
The three retained terms thus have limiting moduli \(1/2,1/4,1/4\).
Translation invariance of lexicographic order makes the difference of the extreme exponents unique among ordered pairs, giving a coefficient with modulus at least \(1/16-o(1)\).
In both cases the discarded coefficient mass is \(o(1)\), so boundedness of the factors gives a uniform \(o(1)\) change in the squared modulus.
Both contradictions hold for moving frequencies.

Strict dominance gives a fixed positive lower bound \(\eta\) for \(|f(z_\sigma)|\) on the tail.
After division by the dominant term the remaining sum has coefficient norm bounded by a fixed \(\rho<1\).
The logarithmic expansion has tail at most \(\sum_{k>N}\rho^k/k\), and fixed truncations meet (5) after separating the constant term.
The tangent bound for \(\log\) at \(|f(z_\sigma)|\) controls the increase to \(\log|Z_\sigma|\) by \(|Z_\sigma-f(z_\sigma)|/\eta\).
Restoring the mean damping and adding \(\log L\) on both sides proves the comparison without a lower bound on the damped orbit moduli.
When \(Le^{-W}\to1\), the logarithmic lower bound for \(g=1\) tends to zero.
Concavity and the second moment comparison then give \(1-o(1)\le S\le a\le1\).
With \(B=Le^{-W}\) the coefficient distance to the dominant monomial with its phase and unit modulus is \(|Ba-1|+B(1-a)\to0\) after undoing the shift.

### Arithmetic application and example

For strict records, bounded degree and bounded measure give only finitely many integer polynomials by the coefficient bounds, so \(d\to\infty\).
Strict decrease rules out a zero root and a factorization into positive degrees by additivity and nonnegativity.
The leading and constant coefficients have modulus one on the tail, and Smy71 applies once \(e^\mu<\theta_0\).
For a degree drop to \(K_0=\mathbb Q(x^k)\), the extensions of each embedding of \(K_0\) give the same modulus of \(x\).
Thus the norm \(\gamma\) down to \(K_0\) is a unit with \(m(\gamma)=\mu/[K_0:\mathbb Q(\gamma)]>0\) of smaller degree, contradicting strict decrease even at equality.
Consequently no two distinct roots have torsion quotient, compression is trivial and the labels are inverse pairs.
The block bound gives \(b\gg d/\log^{212}(3d)\) at bounded measure, so two labels omit a position in every block as required by C345 v270.
The pair conclusion also follows directly from C345 v264 since equality of nonzero powers would force equal absolute exponents by the common positive height \(\mu/d\), giving a torsion quotient or product.

Each Laurent value is integral because the coordinates are units.
The product over the pair orbit is fixed by the splitting group and hence is a nonzero rational integer.
For each chosen embedding its valuation is at least \(s_p|J_p|\) since every omitted term has nonnegative valuation.
Summation over distinct primes and division by the orbit size give \(W\) as a lower bound for the mean logarithm with exactly the embedding weights in (1).
The span hypothesis gives the required height sum, independently of precision.
The Frobenius case uses graph points belonging to the chosen orbit and assumes the stated valuation inequalities.
Transitivity gives equal fiber size \(n/d\le d\).
A rational polynomial vanishing at one pair vanishes at all pairs, and interpolation first in the second coordinate and then in the first proves injectivity for degrees strictly below \(n/d\) and \(d\), respectively.
The full rectangle satisfies the span condition since \((D_1+D_2)\mu/d\le2\mu\).

For the last example the unit norm puts every conjugate modulus in \([e^{-\mu},e^\mu]\).
Both zeros lie off the circle, so a bounded continuous cutoff agrees with the logarithm on this entire annulus eventually.
One-dimensional equidistribution and the root formula give \(W\to\log(1+\sqrt2)\).
The ratio \(4/(1+\sqrt2)\) exceeds \(\sqrt{8/3}\) while the largest coefficient fraction equals one half.
Under the same existence hypothesis, replacing the threshold in (1) by this ratio or any larger value would invalidate strict dominance.
The example uses the orbit mean for \(W\) and leaves both sharpness and the behavior of (3) beyond the proved range unresolved.

### Source evidence and review limits

I found the source identification and hypothesis matches sufficient for these uses.
Den09 supplies normalized Haar measure and natural logarithms.
Hay59 gives the centered Jensen formula after removal of zero roots, with integrable boundary zeros contributing zero correction, so the root sum retains the leading coefficient.
Smy08 supplies the division by degree and the embedding weights for height.
I used Bil97 only for bounded continuous tests in dimension one and Mil22 for the finite Galois action and fixed field.
I checked the selected decisions and supporting findings in C933 v35 and C345 v264 and v270 at the precise uses of strict records, compression and independence.
I checked the norm multiplicity in C231 v1 directly and confirmed the scope of its self-review.
I relied on the recorded source evidence at statement and applicability depth and did not re-audit the original publications or the full group classification behind C345 v270.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 v5 statement](../../claims/Yin_C_G1036_v5.md#statement) | I checked all sequence hypotheses, both conclusions of (2), monomial approximation, (3) and the rectangle. |
| [Finding](#finding) | [Orbit comparison](../../claims/Yin_C_G1036_v5.md#orbit) | I checked the shift, damping, uniform character estimate and binomial logarithm in (4)–(6). |
| [Finding](#finding) | [Binomial test](../../claims/Yin_C_G1036_v5.md#test) | I checked (7)–(10), the complex phase, the count along each coset and the optimization for all residual masses. |
| [Finding](#finding) | [Equality cases](../../claims/Yin_C_G1036_v5.md#endpoints) | I checked the two extreme frequencies, the residual concentration and the uniform errors in both truncations. |
| [Finding](#finding) | [Logarithmic comparison](../../claims/Yin_C_G1036_v5.md#transfer) | I checked the convergent expansion, one-sided transfer and normalization of the monomial. |
| [Finding](#finding) | [Application and limit](../../claims/Yin_C_G1036_v5.md#application) | I checked the valuation sum, orbit multiplicities, degree rectangle and conditional example. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the arXiv v1 conventions in Section 1, pages 1–2, for the Haar probability integral. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local derivation of the root sum with multiplicities and leading coefficient. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the applicability of Part I, (1.2), pages 3–4, including zeros on the circle. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the arXiv v2 conventions on pages 322–327 for degree, places and extension counts. |
| [Finding](#finding) | [Bil97 equidistribution](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked Theorem 1.1 on published pages 465–467 for strict sequences of single units and both bounded tests. |
| [Finding](#finding) | [Mil22 splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and conjugate action in the 2022 book, Chapter 3, pages 42 and 44–46. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima in (9), unit and reciprocal properties, growing degree and preservation of every power degree. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | I checked trivial compression, inverse pairs and the common-height test for dependence. |
| [Finding](#finding) | [C345 v270 independence](../../claims/Yin_C_G0345_v270.md#statement) | I checked the bounded measure, compressed degree and omissions required for the two representatives. |
| [Finding](#finding) | [C345 v270 block sizes](../../claims/Yin_C_G0345_v270.md#partition) | I checked the growth of the minimal blocks used for the omission condition. |
| [Finding](#finding) | [C345 v270 relations](../../claims/Yin_C_G0345_v270.md#rank) | I checked the consequence of a missing coefficient in each block for a relation among the chosen representatives. |
| [Finding](#finding) | [C345 v264 block estimate](../../claims/Yin_C_G0345_v264.md#block) | I checked the pair degree bound and the fixed-rank substitution in (2). |
| [Finding](#finding) | [AD99 pair bound](../literature/AD99/Yin_U001.md#ad99-u001) | I checked Theorem 1.6 on published pages 145–148 at rank two with joint degree and exponent 212. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on published page 169 for the monic irreducible record. |
| [Finding](#finding) | [Smy71 source scope](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection of pages 169–175 and the scope of its endpoint qualification. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the degree and measure formulas (17)–(18) under an actual degree drop. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the independent coverage of C933 v35 at the strict record reduction. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the independent coverage of the block size and omitted-label implication at C345 v270. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | I checked the independent coverage of label separation and the two-height estimate at C345 v264. |
| [Finding](#finding) | [R515 v1](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-review scope for the norm multiplicity in C231 v1. |
