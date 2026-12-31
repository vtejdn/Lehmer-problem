---
author: Yin
---

# Independent review of the expanding eigenvalue count for an adjugate product

## Finding

At 2026-12-31T03:22 UTC I independently reviewed the entire working version of [C1008 v1](../../claims/Yin_C_G1008_v1.md#statement) for Sheng Yin.
The SHA-256 of the file was `1BDA78078CED46036439F89F7133E6C6FDDA8B15428C0761ECE1EBA0F2D29093`.
I worked in a separate context as a delegated agent and took no part in developing the proof.
I formed my initial findings from this version and the cited mathematical sections of the input Claims with assessment histories and selectors excluded.
I then checked the applicable input decisions, review evidence, local source records and Task context.
I received no prior verdict on this candidate, development discussion or author defense.

I found no mathematical gap in (3)–(10), the construction through (20) or the conditional estimate for the signed determinant.
In particular the restriction to one irreducible active factor over \(\mathbb C(z)\) preserves the limiting ratio \(m(P)/L\) for each fixed admissible \(P\) and fixed \(L>m(P)\).
This review concerns an intermediate result.
It gives no Task verdict.

### Determinant, integrability and degree

Over the fraction field the scalar \(P\) in \(P B^{-1}\) contributes \(P^{k+1}\) to the determinant and the inverse contributes \(P^{-1}\).
At a zero of \(P\), either all order-\(k\) minors vanish or the image of the adjugate lies in a line, so left multiplication leaves rank at most one.
The sign change puts a root in \((0,1)\).
Since the constant coefficient has modulus one, the sum of the negative parts of the root logarithms is \(\mu\), and their positive parts sum to \(\mu-\log|\operatorname{lc}P|\).
This proves (11) also for nonmonic \(P\).

The circle formula applies after removing any power of \(z\), with nonzero center value and integrable logarithms at the boundary zeros.
The determinant has mean logarithm \(k\mu>0\).
On disjoint small circles around the distinct roots of a fixed monic specialization, a sufficiently small coefficient perturbation has modulus below the positive minimum of the original modulus.
The disk counts preserve the multiplicities in these neighborhoods, giving continuity of the multiset and boundedness of the sum of positive logarithms on the compact parameter circle.
Off the finite determinant zero set the sum of negative parts is the positive sum minus \(f\).
It therefore integrates to \(E-k\mu\), giving both assertions of (12) and \(k\mu\le E\le bL\) under (2).

In C904 v317 (9), substituting \(s=e^{-h}\) and \(z=e^{\mathrm i\theta}\) gives the interior expression directly.
For an exterior root \(\gamma\), conjugating \(z/\gamma\) gives \(e^{-\mathrm i\theta}\gamma/|\gamma|^2\), with the constant \(\log|\gamma|\) retained.
The derivative per root is \(\Re(t/(1-t))=(K_{e^{-h}w_\gamma}-1)/2\) for \(t=e^{-h}w_\gamma e^{-\mathrm i\theta}\).
Thus the constant in (13) is exactly \(N\).
The differentiated series converges locally uniformly for \(h>0\), and the majorant for the kernel derivative has mass \(2e^{-h}/(1-e^{-2h})=1/\sinh h\).

At \(h=k/(100N)\le 1/100\), (11) loses at most \(2\mu/h\) roots outside the specified annulus.
On each retained arc the \(k\) copies alone contribute at least \(k/(9h)>2N\), so (13) bounds \(S_h\) there by \(4|\partial_h f_h|\).
Each copy integrates to at least \(1/(9\pi)\) on its own arc.
Summing those integrals is valid even for coincident roots because the integral on the union includes each nonnegative summand separately.
Consequently \(kdh\le72\pi E+2k\mu\le(72\pi+2)E\), also when the retained count has zero lower bound.
This yields the constant in (3) and forces \(\deg C/(kd)\to\infty\) when \(E/k\to0\).

### Selection and rational pairing

Over each of the three unique factorization domains in the proof, two primitive parts have primitive product.
A scalar in the fraction field relating this product to the original primitive polynomial has zero valuation at every prime and is a unit.
The leading coefficients are therefore units, which justifies monic descent.
At \(z=0\) the product of the constant coefficients in \(Y\) is \(\pm1\), so a Laurent unit among these polynomial coefficients must be \(\pm1\).
At a zero of \(P\) the nullity is at least \(k\), and every discarded factor is nonzero at \(Y=0\).
Hence \(k\le s\le k+1\).

Any common monic irreducible factor of \(H\) and \(H^\sharp\) divides \(H^\sharp\) by monic division in the Laurent ring.
Its constant coefficient would divide one there, contrary to its selection.
Clearing a Bézout identity and excluding zeros of \(H(z,0)\) leaves only finitely many exceptional circle points.
Reciprocal conjugation then excludes every zero pair factor, including a self-pair.
Characteristic zero makes the product of distinct irreducibles separable, so its discriminant permits local root lists away from finitely many points.
A countable cover with first available chart and restored multiplicities gives the required measurability.

Permuting either formal list in \(\mathcal D\) permutes the factors indexed by permutations.
Successive subtraction of the leading elementary symmetric products preserves symmetry in the other list and terminates in bounded degree with integral coefficients.
Thus specialization to the two signed coefficient lists is valid even for repeated entries.
At a regular circle point the second list may be taken to be the conjugate of the first.
Every permutation product is then nonzero by (4).
The one rational function in (5) satisfies the monic equation identically since it does so on infinitely many regular points.
The nonzero constant term excludes \(R=0\), and monic descent for \(T-R\) puts \(R\) in \(\mathbb Z[z,z^{-1}]\).
Its logarithmic mean is nonnegative by the integer leading coefficient after removing the monomial.

For each equal-value match the factor has modulus \(e^{2(u_i)_+}(1-e^{-2|u_i|})\), including exchanges of repeated labels.
The other factors cost at most \(\log 2\) each beyond the two positive parts.
The permutation counts every positive part twice in (14).
The nonpositive matched sum is bounded below by the integrable function \(\log|R|-2\sum_i(u_i)_+-s\log2\).
For \(\rho>0\) the matched measure has mass \(\rho s\) before normalization, and (12) bounds the normalized mean of \(|u_i|\) by \(2E/(\rho s)\).
The logarithmic function in (14) has derivative \(2/(e^{2x}-1)\), positive and decreasing on \(x>0\).
Jensen's inequality and \(1-e^{-2x}=2e^{-x}\sinh x\) yield \(\sinh(2E/(\rho s))\ge2^{-1/\rho}\).
Together with \(s\ge k\), this rules out every fixed positive lower bound on \(\rho\) along a paired subsequence with \(E/k\to0\).
The case \(\rho=0\) needs no division, and (5) supplies no existence assertion for a pairing.
Since \(0<\mu\le E/k\), these estimates give all of (7), also when \(bL/k\to0\) under (2) with variable \(L\).

### Cyclotomic products and the two disk comparisons

I used the [selected C901 v13 theorem](../../claims/Yin_C_G0901_v13.md#decision-cyclotomic-moments-and-arc-length) at the scope of its [independent review](Yin_R_G0562_v1068.md#finding).
The [C901 v14 decision](../../claims/Yin_C_G0901_v14.md#decision-pure-cyclotomic-coefficient-rate) and [review](Yin_R_G0562_v1069.md#finding) cover the finite separation, rounding and constant case.
I checked the extension to a continuous even \(v\) directly.

The function \(g=\log|P|-v\) has Haar mean zero and continuous lower truncations, even at a zero of \(P\).
The truncated moment set is the compact convex hull of the continuous point-value vectors.
A strict separator from the upper orthant must be nonnegative in every coordinate, and a zero first coordinate is impossible by testing Haar measure on the truncated cyclotomic logarithms.
Normalizing and testing point masses would give (16) after lowering the truncations.
Under failure of (16) the resulting intersection measures may therefore be symmetrized and a weakly convergent subsequence chosen.
For each fixed index and truncation level, the fixed truncation dominates all sufficiently late corresponding truncations.
Weak convergence followed by monotone convergence from an upper bound gives one even probability with every cyclotomic logarithmic integral nonnegative and \(g\)-integral at least \(\tau>0\).
C901 v13 forces Haar measure, a contradiction.
Upward rounding costs a fixed finite sum of nonnegative log suprema, and at a zero of a positive-weight factor the product is zero.
This proves (15) for every sufficiently large integer, including the empty support case.

The choice of \(\eta\) gives \(L-\mu-2\eta>\eta>0\).
The floor in \(q\) costs at most \(\log2\le a\eta\), so (17) retains the full scalar contribution and gives \(\delta\ge\beta(L-3\eta)-\mu>0\).
The new \(v\) is continuous at zeros because \(\log^+|G|\) vanishes there and nearby.
Its mean is \(\mu\), and it is fixed before \(k\) varies.
The extra \(1+z^M\) allows arbitrarily large degrees in the prescribed residue class at cost at most \(\log2\).
Using \(\ell\ge\beta k\) gives \(|V|\le e^{-\delta k/2}\max(1,|W|)\) uniformly, including at zeros.

On the outer circle the two error ratios sum to at most \(e^{-\eta\ell}+e^{-\delta k/2}\), eventually strictly below one.
For the inner comparison the two possible values of \(r^\ell\) differ by at least \(1-e^{-\beta}\).
The larger distance from \(|W|\) is at least half that difference when \(|W|\le2\) and at least \(|W|/2\) otherwise.
Since \(r^{k-\ell}\ge e^{-1}\), this proves (20) with a positive constant independent of the angle.
Both comparisons are strict on the chosen boundaries and use entire polynomials.
The inner comparison counts at least \(k-\ell\) roots in an open disk of radius at most one even when \(W=0\), \(V=0\) or \(|W|=1\).

### Integral realization, irreducibility and scope

The entry at \(e_{k-\ell+1}\) in the last companion column contributes the coefficient of \(Y^{k-\ell}\).
The determinant is \((-1)^k C\), and the identity \(P^kJ_0(z,Y/P)=H_k(z,Y)\) extends polynomially across the zeros of \(P\).
The scalar \(q\) occurs in the middle coefficient and contributes no separate factor to \(\det A=(-1)^kP^k C\).
Thus the same integral pair gives the two counts with only the additional eigenvalue \(1\).

Fixing \(k\) first, the rescaled middle coefficient decays because \(\ell(\deg U/a-D/k)<0\).
The limiting polynomial \(T^k+1\) has all roots of modulus one, so every root before rescaling has modulus \(x^{D/k}(1+o(1))\).
A monic degree-\(j\) factor over \(\mathbb C(z)\) has polynomial coefficients by monic descent.
Its constant coefficient in \(Y\) divides the nonzero polynomial \(C\).
The modulus of that coefficient grows as \(x^{Dj/k}(1+o(1))\), forcing \(Dj/k\) to be an integer.
Since \(D\equiv1\bmod k\), no \(0<j<k\) is possible.
Scaling by the nonzero field element \(P\) preserves irreducibility, and \(P^kC\) has positive degree and nonzero constant term, so it is a Laurent nonunit.
The active factor is exactly \(H_k\).

For every fixed admissible \(\beta\) all thresholds can be met for every sufficiently large \(k\), with \(M\) chosen separately for each \(k\).
The lower bound \(bL\ge k\mu\) applies to both classes, and \(\ell/k<\beta+a/k\) gives the common upper limit after sending \(k\) to infinity and then \(\beta\) down to \(\mu/L\).
This order gives no uniform threshold as the inputs vary and starts with \(P\) already supplied.

For the signed determinant, irreducibility and the nonzero root exclude a factor \(z\) in \(F_n\).
Measure zero would give leading coefficient \(\pm1\) and all roots in the closed disk, so sign normalization puts \(F_n\) under the stated Kronecker theorem, contradicting infinite order.
The nonzero integral quotient has nonnegative measure.
Independent rows have a positive definite Hermitian Gram matrix with diagonal \(n\) and determinant \(|D_n|^2\).
Orthogonalization gives \(|D_n|\le n^{n/2}\) directly, and dependent rows give zero.
Integration yields the claimed \(n\log n/(2r_n)\) upper bound.
Both the existence of the proposed sequence and the proposed uniform multiplicity bound remain unproved here.

I checked the external inputs against the cited local source evidence at the editions and passages below.
I did not re-audit the original source proofs.
The Nay18 edition note identifies the singleton block comparison, and the determinant bound above follows independently from the row calculation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1008_v1.md#origin) | I checked the role of determinant multiplicity and the fixed input in the proposed construction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1008_v1.md#statement) | I checked all hypotheses, quantifiers and conclusions in (1)–(10), including both infima and the full eigenvalue list. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G1008_v1.md#det) | I checked rank loss, strict positivity, the leading coefficient and the two logarithmic integrals. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G1008_v1.md#degree) | I checked the kernel normalization, derivative, overlapping arcs and exact constant in (3). |
| [Finding](#finding) | [Active roots](../../claims/Yin_C_G1008_v1.md#active) | I checked monic descent, specialization, reciprocal coprimality and measurable lists with multiplicities. |
| [Finding](#finding) | [Pairing](../../claims/Yin_C_G1008_v1.md#pairing) | I checked separate symmetry, Laurent integrality, the matched measure, Jensen's inequality and the subsequence conclusion. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G1008_v1.md#weights) | I checked separation, weak limits, all cyclotomic inequalities and integer rounding for a continuous even upper bound. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G1008_v1.md#coefficients) | I checked the order of choices, scalar loss, positive slack and degree adjustment in (17)–(18). |
| [Finding](#finding) | [Disk counts](../../claims/Yin_C_G1008_v1.md#disks) | I checked strict dominance, both possible inner radii, coefficient zeros and uniformity in the angle. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G1008_v1.md#realization) | I checked the integral matrices, field irreducibility, active factor, eventual nonemptiness and both limits. |
| [Finding](#finding) | [Limits and signed determinant](../../claims/Yin_C_G1008_v1.md#limits) | I checked the conditional implications, the positivity criterion and the multiplicity estimate with its unresolved existence hypothesis. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the context of the unchanged individual objective. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the fixed polynomial limit with the unrestricted total measure question solely to delimit scope. |
| [Finding](#finding) | [C938 v2](../../claims/Yin_C_G0938_v2.md#affine) | The regular representation illustrates repeated blocks and supplies motivation only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1, §1, pp. 1–2 for probability arclength, natural logarithms, Laurent monomials and the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition, Part I, §1.2, (1.2) for the nonzero center and logarithmically integrable boundary zeros. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44 of the 14 May 2023 notes, pp. 83–84, for strict comparison and open disk counts with multiplicity. |
| [Finding](#finding) | [C904 v317](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9) for interior, exterior and boundary roots with the stated radial parameter. |
| [Finding](#finding) | [C904 v319](../../claims/Yin_C_G0904_v319.md#multiplicity) | I checked the adaptation of (4)–(5) to one kernel per root and one scale for the repeated copies. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product statement in Lemma III.6.11, pp. 162–163 and the three coefficient domains. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked the coefficient ring and the leading monomial elimination in the Kea Books edition, Theorem 5.36, pp. 99–101. |
| [Finding](#finding) | [C926 v48](../../claims/Yin_C_G0926_v48.md#integral-energy) | I checked the comparison with the singular value product solely as motivation for (14). |
| [Finding](#finding) | [C901 v13](../../claims/Yin_C_G0901_v13.md#statement) | I checked conjugation invariance and nonnegative logarithmic moments at every positive index for the limiting probability. |
| [Finding](#finding) | [C901 v14 separation](../../claims/Yin_C_G0901_v14.md#dual) | I checked the hypotheses retained in extending (3) to the function with the prescribed continuous term subtracted. |
| [Finding](#finding) | [C901 v14 rounding](../../claims/Yin_C_G0901_v14.md#integer) | I checked the fixed finite support and the supremum cost of rounding upwards. |
| [Finding](#finding) | [C901 v14 constant case](../../claims/Yin_C_G0901_v14.md#statement) | I checked the alternative use of (1) for a fixed real polynomial with budget \(a^2\) by domination of the circle supremum by the coefficient sum. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | I checked the monic integral, nonzero constant and closed disk hypotheses in version 1.0, §3. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked the attribution to arXiv:1704.05421v2, Theorem 1.1, pp. 1–2 and the positive definite singleton block application. |
