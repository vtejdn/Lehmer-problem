---
author: Yin
---

# Independent review of the determinant bound for integral lift ends in C933 v150

## Finding

At 2026-12-27T03:50 UTC I found no mathematical gap in [C933 v150](../../claims/Yin_C_G0933_v150.md#statement).
Under (1)–(3), the overlap count and the conditional average give (4) uniformly for positive total natural logarithmic Mahler measure tending to zero.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v150.md`, lines 1–291, 14,591 bytes, SHA-256 `9321AF58A0BE2F888F00B1717BF94264959BE6AFCA76FFA64D4CDE6BC95CF937`.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, review questions, original objective and startup facts.
I formed my initial findings from the candidate and the mathematical passages of its cited inputs with assessment histories and prior findings withheld.
I then checked the selected input decisions, source evidence and the relevant portions of earlier independent findings.
I used no development dialogue, author defense or concurrent review of v150.

### The circle and the determinant

I use the same cyclic translation for the lift, the error and the point defining \(E\).
It multiplies each correction polynomial by a monomial and preserves the existence of its specified ordinary translate.
Modulo one, \(z=A(S)x\), so \(P^s(S)z\) is integral for every positive integer \(s\).
The degree bounds give \(D+a<n\) and the spacing gives \(M\le n-m-1\), hence \(T<2n\).

The excluded radii have total length at most \(1/(2n)\) in an interval of length \(1/n\).
At a remaining radius the weight is continuous and positive.
The geometric mean of \(|p(r\zeta)|\) is at least the absolute leading coefficient times \(r^{\deg p}\), including for constants and for zeros on the integration circle.
For nonzero integral \(p\) this gives (5) by the quadratic mean inequality, since \(L\le r^d e^\mu\le e^3\).
This lower bound concerns integer tests, which suffice for the lattice separation.

For (6) take the list of \(D\) disk parameters consisting of \(s\) copies of each \(c_i\).
For distinct parameters the Cauchy determinant of the geometric kernels contains a squared Vandermonde factor.
The reversed complementary products evaluated at the conjugate parameters give a diagonal matrix whose determinant has that same modulus.
Dividing by the evaluation Vandermonde gives the modulus of the basis change, whose square cancels the factor in the Gram determinant.
This part of C147 v74 uses only the open disk condition.
Near each fixed interior tuple the denominator is bounded away from zero on the circle, so all Gram entries extend continuously even when reflection identifies two parameters.
Conjugate pairs in the product and conjugation symmetry of the weight give the absolute product and real Gram matrix used in (6).
Scaling column \(k\) by \(r^k L^{-s}\) gives the factor \(r^{D(D-1)}L^{-2sD}\).

Each diagonal denominator is at least \(1-|c_i|\ge 1/(12dn)\).
For an inside root \(i\) and outside root \(j\) the denominator is \(|\beta_i-\beta_j|/|\beta_j|\), including when \(c_i=c_j\).
For two roots on the same side, \(|c_i-c_j|=r|\beta_i-\beta_j|/(L_iL_j)\) and the squared denominator exceeds its square by \((1-|c_i|^2)(1-|c_j|^2)\).
The product of distances over ordered pairs of distinct original roots is the absolute discriminant of the monic separable integer polynomial \(P\).
It is at least one.
Each \(L_i\) occurs \(2(d-1)\) times in the off-diagonal bound before taking the power \(s^2\).
After the diagonal estimate and the discriminant bound, the remaining factor is \(r^{ds(s-1)}L^{-2s^2}\le r^{-ds(s+1)}\), proving (7).

### Dual lattice count

By the change of variables \(q=V^{1/2}p\), the supremum of \(|p^{\mathsf T}t|/\|p\|_V\) in (8) over nonzero real tests is \(\|V^{-1/2}t\|_2\).
The lattice \(R_0^{-1}V^{-1/2}\mathbb Z^D\) has reciprocal covolume \(R_0^D\sqrt{\det V}\).
Its dual is \(R_0V^{1/2}\mathbb Z^D\), so (5) applied to an integer difference gives spacing at least \(n^9\).
Equation (3) of C345 v917 applies at Gaussian parameter one and translation zero.
Each lattice point in the primal unit ball contributes at least \(e^{-\pi}\).

The open balls of radius \(n^9/2\) about dual points in shell \(j\) are disjoint and lie in the ball of radius \((j+3/2)n^9\).
Their volume ratio bounds the count by \((2j+3)^D\).
For \(j\ge1\) the weighted bound is at most \(\exp(2Dj-\pi j^2 n^{18})\le e^{-j}\), whose sum is less than one.
Only the origin lies in shell zero.
Thus
\[
 \log\mathcal N\le\pi+\log 2+D(9\log n+3s)+\tfrac12 ds^2\log(12dn).
\]
Since \(D=sd<n\), all these costs fit (9), including the exponential factor in \(R_0\).

### Integral differences at a common observation

Both \(pA\) and \(pG_\nu\) have degree less than \(n\).
The coefficient norm comparison costs \(\sqrt n\), and the squared mean is nondecreasing in the radius term by term.
The bounds on the numerators at radius \(r\) cost \(e^2 n\) and \(e^2 n^2\), respectively.
The shifts taking \(G_\nu\) back to \(H_\nu\) preserve the cyclic supremum bound even if coefficients are summed in a residue class.
Using \(\|u\|_\infty\le1/2\) and \(v\le n\) therefore gives (10)–(11) for every real test.

The first \(d\) columns are coordinate vectors, so \(G\ge I_d\) and every offset in a given translate is unique at the chosen point.
There \(y_b-y_{b_0}=u_{b_0}-u_b\bmod1\).
Monicity and \(P(0)=\pm1\) propagate this equality in both directions for the real continuation reduced modulo one and the toral sequence \((F_b-F_{b_0})(S)x\).
Since \(z\bmod1=A(S)x\) and \(A(S)\) commutes with the word difference, both terms in \(t_b\) reduce to \(A(S)(F_b-F_{b_0})(S)x\) at every index.
This argument permits a nonperiodic \(h_b\).
The \(G\)-norm of its starting vector is at most \(2\rho\), bounding each of the first \(T\) observations by \(2\rho\).

The last end starts at \(g\), and the last index accessed by \(p(S)A(S)h_b\) there is at most \(g+D-1+a=j_0+T-1\).
Both ends therefore use only controlled observations.
With \(\ell(F_b-F_{b_0})\le2n^2\), the coefficient multiplying \(\|p\|_V\) in the bound for either end is at most \(4e^2 n^{11/2}\le R_0\).
Thus the two vectors are integral and both meet (8) with the same base index.

Equality of two pairs leaves the truncated difference supported in \([j_0+D,g-1]\).
Applying \(P^s(S)\) extends this support at most to \([j_0,g-1]\).
For every \(j\) in the latter interval, \([j,j+D]\subset J\), so both recurrence terms vanish and the remaining difference acts on \(w^*\).
The word uses only indices in \([1-m,g+m-2]\), where the flanks in (2) leave exactly the contribution of \(U\).
With the convention \(X^{-j}\), the forward shift multiplies the finite Laurent sum by \(X\).
This proves (12) with both sides zero outside the stated index interval.
Clearing powers of \(X\) preserves the multiplicity at \(P\), and monic division preserves integral quotients.
Since \(U\) has multiplicity less than \(s\), the word difference is divisible by \(P\).
The two residues coincide, proving the pointwise bound \(\mathcal N^2\) even for coincident centers.

### Integration, conditioning and uniformity

Evaluation at the original roots has determinant of modulus at least one and takes the observation columns to powers of the roots.
The row norms are at most \(\sqrt T\max(1,|\beta_i|)^T\), giving \(\sqrt{\det G}\le T^{d/2}e^{T\mu}\).
The cube of side \(2\rho/\sqrt d\) in the radius-\(\rho\) ball gives the asserted volume bound.
Averaging opposite offsets loses at most \(2\pi^2\sum_{i<M}(v_i^{\mathsf T}u')^2\le2\pi^2\rho^2\) in the cosine sum.
Convexity, symmetry of the ellipsoid and the pointwise multiplicity bound give (13) with \(\rho=1/16\).

For one coefficient the characteristic function at frequency \(t\) is \(\exp((\mu/2)(\cos(2\pi t)-1))\).
For each \(j\in J\) the indices \(j,\ldots,j+m-1\) lie in the interval defining \(E\).
The cosine defect bound gives the unconditional mean in v148 (7) for the original point \(x\).
Integrating the squared modulus of the characteristic function of the remainder vector over the full coefficient torus selects equality of two independent residues and gives \(e^{-m\mu}Z_m(\mu)\).
This calculation precedes the length cutoff.

The first absolute moment is at most \(\mu/2\), giving \(1-\tau\le1/(2n)\).
Decomposing the unconditional mean over the event and its complement bounds the change by \(2M(1-\tau)\le M/n\).
Each conditional residue mass is at most its unconditional mass divided by \(\tau\).
Jensen's inequality for the half exponent followed by squaring and Cauchy–Schwarz thus costs \(\mu M/n-2\log\tau=O(1)\) after taking logarithms.
The volume loss beyond \(T\mu\) is \(O(d\log(2n))\), and the two ends cost \(2\log\mathcal N\).

At each fixed \(P\), the supremum defining \(p_P\) controls both lengths simultaneously.
After division by \(M\mu\), the left side of (4) minus one is bounded above by
\[
 \frac aM+\frac{m(D-1)}{M(m+g)}
 +\left(1+\frac mM\right)\frac{p_P(\mu)}{\mu}
 +O\left(\frac{ds^2\log(2n)}{M\mu}\right).
\]
Here the second term is the exact increase from \(m/M\) to \(m/(m+g)\).
Condition (3) gives \(a+D=o(m)\) and makes the last term vanish since \(M\ge m\).
The first assertion of v136 (1) makes the pressure term vanish for all monic inputs in this regime.
No condition on \(g/m\) or on the individual quotient coefficients enters this passage.

### Input evidence and limits

The selected decisions in [C147 v74](../../claims/Yin_C_G0147_v74.md#decision-phase-determinant), [C345 v917](../../claims/Yin_C_G0345_v917.md#decision-loss-from-half-integral-coefficient), [C933 v148](../../claims/Yin_C_G0933_v148.md#decision-local-pressure) and [C933 v136](../../claims/Yin_C_G0933_v136.md#decision-one-frequency-transition) cover the inputs used here.
I compared the determinant and Gaussian calculations with the corresponding passages of [R1327](Yin_R_G1327_v1.md#finding) and [R1583](Yin_R_G1583_v1.md#finding).
I checked the scope of [R2246](Yin_R_G2246_v1.md#finding) and [R2247](Yin_R_G2247_v1.md#finding) for the v148 identities.
I use the established pressure theorem at its statement and checked the normalization, quantifiers and order of limits against [R2152](Yin_R_G2152_v1.md#finding) and [R2153](Yin_R_G2153_v1.md#finding).
For both v148 and v136 the prefix through the final line of mathematics matches the byte count and hash recorded by both reviewers.
I did not repeat the underlying pressure proof or its transitive audits.

I used [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) for the one-variable formula over complex coefficients, with its recorded inspection of arXiv math/0701397v2, printed pages 322–327.
The leading factor and integrable logarithmic zeros apply also to the scaled polynomials at radius \(r\).
I relied on that source inspection and did not reread the original paper.

A deleted piece on at most \(n\) consecutive indices with entries bounded by \(n\) has coefficient length at most \(n^2\).
When divisible as stipulated, translating the piece to ordinary exponents gives an ordinary quotient since \(P(0)\ne0\).
The estimate requires the nondivisible block and flanks in (2) after the allowed deletions.
It supplies neither their existence nor an energy upper bound.
This intermediate review makes no inference about a subsequent application and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v150 Method](../../claims/Yin_C_G0933_v150.md#origin) | I distinguished the mathematical inputs from the motivation for the two ends. |
| [Finding](#finding) | [v150 Statement](../../claims/Yin_C_G0933_v150.md#statement) | I checked the cycle, lifts, translates, flanks, total measure, hypotheses (1)–(3) and uniform conclusion (4). |
| [Finding](#finding) | [v150 Metric](../../claims/Yin_C_G0933_v150.md#metric) | I checked the radius, positivity, geometric means and lower bound for nonzero integer vectors in (5). |
| [Finding](#finding) | [v150 Determinant](../../claims/Yin_C_G0933_v150.md#determinant) | I checked (6)–(7) for repeated parameters, both reflection cases and all scaling exponents. |
| [Finding](#finding) | [v150 Integer vectors](../../claims/Yin_C_G0933_v150.md#integer) | I checked the dual norm, covolume, shell count and uniform logarithmic cost in (8)–(9). |
| [Finding](#finding) | [v150 Overlap](../../claims/Yin_C_G0933_v150.md#overlap) | I checked (10)–(12), the common observation, both integral vectors and injectivity of the pair. |
| [Finding](#finding) | [v150 Pressure](../../claims/Yin_C_G0933_v150.md#pressure) | I checked (13), the two unconditional formulas, conditioning, both finite lengths and every normalized loss. |
| [Finding](#finding) | [v150 Scope](../../claims/Yin_C_G0933_v150.md#scope) | I checked the size of a translated deletion and the remaining hypotheses for use. |
| [Finding](#finding) | [v148 Statement](../../claims/Yin_C_G0933_v148.md#statement) | I matched the remainder columns, Haar probability, pressure and index conventions. |
| [Finding](#finding) | [v148 Separation](../../claims/Yin_C_G0933_v148.md#separation) | I checked the bilateral recurrence and the support and multiplicity argument of (5) for equal end differences. |
| [Finding](#finding) | [v148 Volume](../../claims/Yin_C_G0933_v148.md#volume) | I checked the evaluation determinant and the opposite offsets estimate at the radius in v150. |
| [Finding](#finding) | [v148 Averaging](../../claims/Yin_C_G0933_v148.md#averaging) | I checked the Poisson law and the unconditional mean and collision identities (7) and (9). |
| [Finding](#finding) | [C147 v74 Gram matrix](../../claims/Yin_C_G0147_v74.md#determinant) | I identified the normalized circle measure and the definition of the Gram determinant for the divided monomials. |
| [Finding](#finding) | [C147 v74 Covariance](../../claims/Yin_C_G0147_v74.md#covariance) | I checked the Cauchy determinant, change of basis and continuity for arbitrary interior multisets. |
| [Finding](#finding) | [C345 v917 Gaussian sum](../../claims/Yin_C_G0345_v917.md#gaussian) | I checked (3) at unit scale and zero shift for the full transformed lattice. |
| [Finding](#finding) | [v136 Pressure theorem](../../claims/Yin_C_G0933_v136.md#statement) | I checked the length supremum and the first assertion of (1) for the original frequency as the total measure tends to zero. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the recorded one-variable root formula, multiplicities and logarithmic normalization used in (5). |
