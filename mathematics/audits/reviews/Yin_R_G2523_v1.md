---
author: Yin
---

# Independent review of the cost of presenting a quotient

## Finding

At 2026-12-28T14:18 UTC I found no mathematical gap in the full statement and argument of [C147 v293](../../claims/Yin_C_G0147_v293.md#cost), including (1)–(9), (S1)–(S4) and the variants with prescribed poles.
I reviewed the candidate with SHA-256 `404DCAE7BDBACC4FBC9DDE096E45D5EBAA86469200E6EC980FE0190B3DA6287C` before any assessment was appended.
I was an isolated Codex reviewer for Sheng Yin and had no role in developing the proof.
I formed and reported my first findings from the candidate and the needed mathematical inputs before consulting the selected assessments and review bindings of the dependencies.
I excluded drafts, strategy discussions and author defenses.
The task links identify the setting of this intermediate claim.
I did not audit the development history or review either task for completion.

### Transfer and sharp examples

A proposed improvement in either total cost has at most \(K\) terms because each nonzero integer coefficient costs at least one.
A box of rank \(n<r\) also meets this cutoff, even counting both supports separately.
In each component the contributions cancel independently, and neither side can vanish alone in a domain.
Simple paths give lifts of norm at most \(Kd\), so differences of product exponents have norm at most \(2(K+1)d<B\).
This makes the lifted product identity exact even if the specialized pair has acquired common factors.
Factorization in the integer Laurent ring gives the same integral multiplier on both sides, since the assumed coprimality includes content.
An exposing functional perturbed to avoid ties in the multiplier gives a uniquely decomposable product term for each exposed vertex.
Its coefficient cannot decrease in modulus, and uniqueness excludes counting the same product term twice within one member.
This also proves the partial vertex bounds used later.

The convex hull of the lifted union contains a translate of the original full-dimensional hull by Minkowski addition.
If there were fewer than \(r\) generators, the coordinates of \(n+1\) independent lifts would give \(n+1\) vectors in \([-2R,2R]^n\).
At rank \(s\le n\) a maximal minor gives an integral dependence with coefficients bounded by \(s!(2R)^s\), with a single coefficient one sufficient at rank zero.
Its image among the lifts is nonzero by independence and has norm at most \((n+1)n!(2R)^nKd<B\), contradicting the kernel condition.
This includes \(n=0\).
The argument needs separation only in a finite box, so for the later maps one can first fix \(k\), any prescribed data and the radius cap, then take \(B\) large and finally \(N\) large.
For a fixed relation involving \(n,N\), cancellation of the linear term in \(N\) leaves a nonzero multiple of \(\sqrt N\) up to bounded error.
No uniform threshold over varying data is required.

In (2) the winding number gives at least \(N-1\) distinct circle roots, which together with the exterior root and its inverse exhaust the degree.
At a hypothetical torsion zero \(\xi\), the algebraic integer \(\xi^N+\xi\) either vanishes, forcing \(\xi^2=1\) and \(\xi^{N-1}=-1\), or has all conjugates of modulus one, forcing a primitive sixth root with \(6\mid N+1\).
Both cases contradict the progression.
The unit norm puts the inverse in the exterior root's orbit, and Kronecker excludes a remaining circle factor.
Sending one conjugate to the sole exterior root precludes any collision under a positive power.
The root equation gives the stated \(5\cdot 2^{-N}\) error.
The real part of \(S\) exceeds \(k/2\) in the disk and equals \(k/2\) on the circle away from the poles.
Its numerator is therefore zero-free in the disk, with constant term \(k\), and its denominator has zero logarithmic measure.
Dividing by \(|S|\) and using \(\int |T|\le k\) gives the upper factor \(2+14/k+2\le11\).
Jensen at the constant term \(k\) of \(W+T\) gives the lower bound with loss at most \(\log7\).

Evaluation at each \(X_i=1\) and the coprime coefficients of the linear polynomial in \(H\) establish coprimality in (3).
The independent directions include \(Y,Z_j\) by subtraction of the \(t\) direction.
The coefficients \(k-|I|\) in absolute value sum to \(k2^{k-1}\), with just the full subset missing.
The four denominator blocks have total coefficient weight \(6\cdot2^k\).
Together these give all three minima in (1), attained on a single unit cube with cyclotomic multiplier.
The prior length and box estimates apply with probability arclength, and binary expansion uses only \(O(\log(2R))\) radius-one generators per original generator.
The lower examples allow any finite cap chosen from a height upper bound before specialization.

For the fixed principal parts, reduction modulo each factor of \(P_0\) leaves the coprime original numerator times the clearing factors.
The new factors are tested separately at \(X_i=1\) and, when present, \(H=1\).
Even for monomial \(P_0\), the nonzero constant of \(G_0\) supplies the missing affine direction.
The lowest \(t\) face of the denominator has \(2^k\) vertices, doubled by \(1-H\) in the proper case.
The latter perturbation vanishes to order \(a\) at zero, preserving the Taylor coefficients through degree \(a-1\) when the original function is regular there.
It preserves principal parts away from roots of unity.
A common prime of the specialized coefficient lists would divide first \(P_0\) and then \(G_0\) by the domain property modulo that prime.
Other cancellations are cyclotomic and hence cost zero logarithmic measure.
The height losses follow by bounding the new maximum by the old maximum times \(7+|W|+|T|\).

### Positive transformed moments

In (S1) and (S3) the separation of the two reflected blocks gives properness and the stated initial coefficients, including the qualification when \(J(0)=0\).
The respective reciprocal and antireciprocal denominator signs give the same identity \(F(z)+F(1/z)=1\).
Partial fractions then have equal reciprocal weights, which are real by conjugation.
At \(b\) the denominator derivative is negative and the numerator is positive by termwise comparison in (S1) and by \(J(b)>0\) with \(d+N-2n\to\infty\) in (S3).
Thus the prescribed irreducible factor survives.
Differentiating the phase at a circle root in (S1) gives \(\xi P_N'(\xi)=-B_0(\xi)\phi'(\theta)\).
Differentiating \(1-z^N\) at a grid point in (S3) gives \(-N/\xi\).
These signs yield both displayed real weight formulas.

For a fixed nonzero second character index the frequency divided by \(N\) stays away from integers for odd index and has distance comparable to \(N^{-1/2}\) for even index.
The phase correction has bounded total variation along the ordered roots, so partial summation costs \(O(\sqrt N)\) before normalization.
The grid average in (S3) is eventually exactly zero for each nonconstant character.
The first-coordinate exceptional set in (S3) is finite, and every other section of the sign boundary is finite.
For each fixed regular first coordinate a real part must be strictly below \(-1/2\) for the weight to be negative.
This occupies less than half the second circle, so the limiting negative proportion is strictly below one half for fixed data.
This leaves room for the original \(d-2\) circle roots and the extra factor at \(1\) in (S3).
Removing the negative atoms gives a real monic \(U\) of degree less than \(n\), with positive \(U(b)U(\beta)\) by conjugate pairing and even multiplicity at \(1\).
The moment formula uses atoms at the inverse roots, with weights multiplied by the squared moduli there.
The initial gap gives \(\mathcal L(P_U)=\int P_U\,d\nu\), the normalization required for the radial estimate.
Fatou's lemma off the finitely many boundary poles bounds \(\int\log^+|F_N|\) by \(\Gamma(P_U)+O(1)\).
Since \(z^{-n}(G_N-B_0)\) has constant term \(k\), Jensen and \(|P_N|+|B_0|\le9\) give \(h(G_N,P_N)\ge\log k-\log9\).
Subtracting the bounded \(m(P_N)\) gives \(\Gamma(P_U)\ge\log k-O(1)\) in (S1).

The two extreme \(\tau\) faces in (S2) each have \(s(J_0)=(q+2)2^k-2\) and length \((q+k)2^k\).
The remaining numerator face and denominator add respectively two and four cubes of terms, with total length \(9\cdot2^k\).
All coordinates lie in \([-1,1]\), so the lower bounds are attained simultaneously.
In (S3) retaining just the two \(t\) endpoints on the middle face and the four denominator endpoint cubes suffices for the same term lower bound.
The maximum on the circle is bounded by \(3\max(|J|,|P_0|)\), and the reverse estimate uses the constant term of the shifted difference and the zero log measure of \(1-z^N\).
These give (S4) and the stated bounds for \(J=W+T\).
The conclusion for a shrinking Salem sequence is conditional and allows extra cyclotomic poles and growing height.

### Upper bounds, recovery and sharpness

Nonconstancy makes the Vandermonde product a nonzero integral polynomial.
Iterated Jensen controls its logarithmic integral even at common zeros, and the row norm bound leaves an error \(\log p/(2(p-1))\) in the lower bound for \(H\).
The area spanned by the real and imaginary parts of \(A^{1/2}v\) is at most half the sum of their squared norms, namely \(v^*Av/2\).
Using \(\det A=1+b^2\) in the product of the two conjugate norm squares gives the asserted real reduction, with only \(\log\sqrt2\) lost on returning to the maximum norm.
The reduced lattice basis gives \(l_1^4\le4/3\), \(l_1l_2\le2/\sqrt3\), and nonnegativity of the first polynomial measure gives \(l_1\ge e^{-H}/\sqrt2\).
Consequently (6) and (7) hold even for an ill-conditioned original matrix.

The analytic majorant needs only real coefficients for symmetry and gives total squared mass at most two.
Integrality enters at the first differing polynomial coefficient, necessarily on a rank-increasing row and scaled there by four.
No record of the remaining infinite tail is needed.
Independence gives the second moment bound \(32D^2e^{4H}v_x\), and nearest-integer rounding at most quadruples it.
The Gaussian comparison therefore has an absolute entropy bound off \(T\), independent of \(D\).
The box doubling factor is at most \(2^{d_0}\), whereas \((1+\delta)^J>2^{d_0}\).
Each failed mass test adds a disjoint set of mass greater than \(\epsilon\), so \(n\le d_0=O(e^{4H})\) and \(\log(2R)=O((1+H)e^{4H})\).
The support bound follows from \((2R+1)^n\).
With at most \(2|S|\) retained rows, the input exceeds the output per shift by at least \(\tfrac12\log D-\log2-1-4C_1\).
One absolute choice of \(D\) gives both nonzero differences and the same rational multiplier for the whole integer span.
Unimodularity recovers integral products and coprimality, when assumed, forces an integral multiplier.

After removal of the common initial monomial the two vanishing-constant cases in (9) follow from integer constant terms or the nonzero integral bracket.
Otherwise normalizing both constants to one gives nonnegative individual measures and joint height at most \(K+\log J_0\).
The first differing coefficient controls the integer bracket with exactly the same normalizing denominator as the product of multiplicative measures.
I checked the arbitrary-degree passage by the common higher term perturbation and uniform logarithmic tails.
Taking logarithms of (9) absorbs the remaining \(\log(1+\log J_0)\), and the opposite digit bounds pair each \(Q_i\) with \(e^{m(A_i)}\), proving (5) simultaneously for every nonzero \(F\).
For the identity basis the digits already give \(O(e^h)\), forced by \(az/1\).
For constant quotients in this case the common integer factor has nonnegative measure and the reduced constant pair suffices.

Diagonal rescaling makes \(H=\tfrac12\log k+O(1)\) in both sharp examples, since the normalized geometric sum has log mean zero and modulus at least one half.
The ranks are comparable to \(k^2\), establishing sharpness of the exponent four when \(M\) may vary.
For pole selection, the invertible replacement of \(G\) by \(A_i=aG+bP\) with \(a\ne0\) preserves the minimum order, and multiplying both by \(C\) shifts both orders equally.
Removing the common box translation and choosing one lift per occupied exponent gives the required Laurent list with a nonzero direction by nonconstancy.
The weight \((e_1-e_2)_+\le e_1\) for \(CP,CA_i\) selects the nontorsion poles in \(\mathbb C^\times\).
The asserted length bound uses \(m(A_i)\le2H+O(1)\), leaving only \(m(P)\) as additional input.
Jensen gives the pole sum for a reduced denominator with constant term one.
There is no uniform bound here for \(H\) along shrinking records or a sharpness conclusion for fixed \(M=I\) in (4).

### Source scope

I found no unresolved source issue affecting these claims.
I used the recorded inspections of Gauss's lemma, the centered Jensen formula including boundary zeros, and Kronecker's theorem at the hypotheses below.
I did not re-audit their original proofs.
I checked the rendered pages 96–98 of Rin26, Hexagon 2612.06106v1, against the recorded edition and digest.
Lemma IV.2.1 splits the coefficients into three scales before the entropy comparison.
Theorem IV.1.1 uses coprimality over the rational Laurent ring and a common multiplier of multiplicative measure one.
This is a comparison only.
I did not certify that theorem, re-review unrelated conclusions of the cited claims or check historical priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C147 v293 origin](../../claims/Yin_C_G0147_v293.md#origin) | Distinction between a quotient presentation and a pole polynomial, with the task links as context. |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0147_v293.md#cost) | All three minima, normalization, arbitrary prescribed finite radius cap and asymptotic orders in (1). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0147_v293.md#transfer) | Cutoff, components, Laurent content, vertex costs and rank obstruction including rank zero. |
| [Finding](#finding) | [Family](../../claims/Yin_C_G0147_v293.md#family) | Salem polynomial, power degrees, uniform height, lift, counts and simultaneous attainment in (2)–(3). |
| [Finding](#finding) | [Fixed poles](../../claims/Yin_C_G0147_v293.md#fixed) | Both perturbations, principal parts, properness, cancellation, height and dimension under the prescribed data. |
| [Finding](#finding) | [Sequence](../../claims/Yin_C_G0147_v293.md#sequence) | (S1)–(S2), initial gap, signs, distribution, transformed moments, cost and separated exponent map. |
| [Finding](#finding) | [Prescribed Salem number](../../claims/Yin_C_G0147_v293.md#salem) | (S3)–(S4), fixed and varying inputs, zero weights, parity at one, endpoint vertices and conditional scope. |
| [Finding](#finding) | [Upper bounds](../../claims/Yin_C_G0147_v293.md#upper) | Full (4)–(5), constants, identity case, Vandermonde lower bound and real change of coordinates. |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0147_v293.md#digits) | Lattice reduction, (6)–(7), analytic denominator and comparisons. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0147_v293.md#rows) | Prefix ranks, collision, variance, (8), shift sets and common multiplier. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v293.md#recover) | All constant-term cases of (9), absorption and uniform (5) for one multiplier. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0147_v293.md#sharp) | Varying matrix, both families, finite radius, order preservation, length and normalized pole mass. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the originating question only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and scope of the open question only. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | Probability arclength and joint log maximum. |
| [Finding](#finding) | [C147 v199 majorant](../../claims/Yin_C_G0147_v199.md#separation) | Poisson construction, real symmetry and coefficient energy before integer separation. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Discrete Gaussian comparison for every positive parameter. |
| [Finding](#finding) | [C147 v203 estimate](../../claims/Yin_C_G0147_v203.md#estimate) | Length for arbitrary nonzero integral pairs with normalized arclength. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Box cover, disjoint mass and simultaneous translation with the new ratio. |
| [Finding](#finding) | [C147 v203 rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Earlier length and box construction used for comparison. |
| [Finding](#finding) | [C147 v285 box](../../claims/Yin_C_G0147_v285.md#box) | Shared shift set, rank, radius and choice of lifts. |
| [Finding](#finding) | [C147 v285 cost](../../claims/Yin_C_G0147_v285.md#statement) | Gap, positive moments and scale normalization of the multiplier. |
| [Finding](#finding) | [C147 v285 radial bound](../../claims/Yin_C_G0147_v285.md#proof) | Identity (3), normalized variation and radial estimate (4). |
| [Finding](#finding) | [C147 v201 transform](../../claims/Yin_C_G0147_v201.md#transform) | Reflected pole and square-root estimate at variation two only. |
| [Finding](#finding) | [C904 v280 lift](../../claims/Yin_C_G0904_v280.md#lift) | Disjoint components, simple paths and injection on product supports. |
| [Finding](#finding) | [C147 v288 derivative](../../claims/Yin_C_G0147_v288.md#derivative) | Newton additivity by generic exposed terms and continuity. |
| [Finding](#finding) | [C909 v10 cost](../../claims/Yin_C_G0909_v10.md#cost) | Root count, torsion exclusion and Salem irreducibility for \(N\equiv1\bmod6,\ N\ge7\). |
| [Finding](#finding) | [C345 v994 example](../../claims/Yin_C_G0345_v994.md#example) | Circle winding, orbit of the exterior root, every positive power and explicit root bound. |
| [Finding](#finding) | [C147 v286 statement](../../claims/Yin_C_G0147_v286.md#statement) | Exact sequence hypotheses and moment identity (1) with positive exterior weight. |
| [Finding](#finding) | [C345 v331 pair](../../claims/Yin_C_G0345_v331.md#pair) | Iterated Jensen and logarithmic integrability on the product torus. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | Initial independent rows and triangular effect of analytic division. |
| [Finding](#finding) | [C904 v289 minor](../../claims/Yin_C_G0904_v289.md#minor) | Comparison with determinant-one changes in the rank argument. |
| [Finding](#finding) | [C904 v289 difference](../../claims/Yin_C_G0904_v289.md#difference) | First differing coefficient estimate (4) with arbitrary degrees and constant terms one. |
| [Finding](#finding) | [C917 v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Reflection, coefficient extraction and Fejér mean in the first inequality of (1). |
| [Finding](#finding) | [C904 v276 tails](../../claims/Yin_C_G0904_v276.md#sublevel) | Uniform lower logarithmic tails for the fixed-size degree perturbation. |
| [Finding](#finding) | [C147 v289 selection](../../claims/Yin_C_G0147_v289.md#selection) | Admissibility of the two lifted polynomials and the positive order difference on nontorsion points. |
| [Finding](#finding) | [Hun74 Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, multiplicativity of content over a unique factorization domain. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, (1.2), nonzero center after initial monomial removal and integrable boundary zeros. |
| [Finding](#finding) | [MV226 Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integral factors with nonzero constant and all roots on the circle. |
| [Finding](#finding) | [Rin26 edition](../literature/Rin26/readme.md#edition) | Version 1 identity and SHA-256 of the local source. |
| [Finding](#finding) | [Rin26 comparison](../../literature/pdf/Rin26--hexagon-v1.pdf#page=96) | Rendered pp. 96–98, Theorem IV.1.1 and the scale separation in Lemma IV.2.1 only. |
