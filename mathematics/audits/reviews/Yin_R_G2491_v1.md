---
author: Yin
---

# Independent review of integer squares below a positive reciprocal polynomial

<a id="finding"></a>
## Exact multipliers and a single dominated square

At 2026-12-28T11:17 UTC I found the full argument of [C962 v1](../../claims/Yin_C_G0962_v1.md#question) valid at its stated scope.
I checked the candidate before assessment with SHA-256 `56960E34F4A5E2415394225BDA4CB15CEF046E15627C15C88FA56560A0C622E0`.
The scalar cost is unbounded already for one block.
For a growing number of blocks and the prescribed choices of \(n\), even the integral of the positive logarithm of an exact integral multiplier is unbounded.
Both families admit a single dominated integer square at cost one.

I was a separate Codex reviewer for Sheng Yin and took no part in developing the proof.
I received the fixed candidate and review scope without development discussion, author defenses or a prior verdict.
I formed and reported my first findings from the candidate and the relevant mathematical passages of C147 and C868 before consulting their assessments, earlier reviews and source evidence.
I used the prior findings listed below for the unchanged inputs within their recorded scopes.

### The pole estimate and the two comparisons

A monomial shift preserves the modulus on the circle and coprimality since \(P_0(0)=1\).
The series of \(1/P_0\) has integral coefficients, and strict positivity excludes circle zeros of \(P_0\).
Irreducibility and nondivisibility prevent the numerator from cancelling any pole.
By reciprocity the disk pole mass equals the total exterior logarithmic sum \(\mu>0\).
The radial pole sum tends to \(\mu\), and uniform convergence on circles near the boundary bounds the limiting mean of the positive logarithm by \(\log^+ b\).
For \(0<\mu<1\), C147 v288 (5) with \(H_*=1+\mu+\log^+ b\) gives \(\log\log(1/\mu)\le C(2+\mu+\log^+ b)\).
For sufficiently small \(\mu\) one can take \(c=1/(2C)\) in the claimed lower bound.
This use allows all disk poles.
In the exact scalar identity the coefficient at \(g\) is \(b\), hence integral.
If every row were divisible by \(P_0\), reciprocity would supply a second factor from each reversed row, impossible for \(bz^{-g}P_0\) with \(b>0\).

For the positive irreducible quartic the constant coefficient three permits only three signed unit coefficients in total.
Two positive lags require a single trinomial, whose width must then be two and whose lag-one coefficient is even.
The doubled identity has coefficients \(6,2,2\) at lags zero through two.
For a strictly positive symmetric integral symbol the real factor after a positive constant subtraction gives an interior Gram matrix.
The rational correction of each diagonal sum preserves positivity for sufficiently small errors.
Rational elimination, clearing the factor and weight denominators and repeating the rows give an integer multiplier that can depend on the input.

### Specialization and lifting

For each integer \(r\ge1\) and power of two \(n>16\), the three positive-sign monomials have geometric mean \(X^2Y^2Z^2\).
A zero of \(H_i\) would force \(X_i=Z_i=0\), impossible because a power of an element of order six cannot have order four.
The degree-six terms in each block have exponents at most \(6n^{3i-1}\), and \(8n^{3i-3}<8n^{3i-1}\).
This leaves the unique top term of \(Z_i^8\) in each block and proves the stated degree and both endpoint coefficients.
Modulo two only the product of those eighth powers remains, giving \((z+1)^{2g}\) after shifting.
Each \(H_i(1)=330\), so for \(r\ge2\) the extra term contributes exactly two modulo four, while \(r=1\) already has this residue.
Translation therefore meets the monic Eisenstein criterion at two in both cases.

Submultiplicativity before specialization allows one absolute \(K\), since the extra product has length at most \(2\cdot 3^{8r}\).
The row \(\prod_i X_i^4\) has span \(8\sum_i n^{3i-3}<2g\).
Each shifted \(X_i\) is a power substitution into \(z^2-z+1\), so its logarithmic mean is zero, including the integrable singularities.
Integrating the product lower bound and using the coefficient length above gives (1).

In (2) all rows and the nonzero multiplier may have arbitrary finite Laurent support.
Every coincidence compares at most four unknown exponents and two known vectors with coordinates of modulus at most eight.
For rank \(h\) each determinant coefficient has absolute value at most \(20^{h+1}\) since each augmented row has sum norm at most twenty.
The strict inequality \(n>20^{q+1}\) forces each digit to vanish successively, even for signed digits.
This covers rank zero, and full row rank already gives the desired column inclusion.
With \(DU=B\) and \(Dv=0\), each original class of equal frequencies still cancels.
Restriction to \((at,t)\) recovers each exponent, so no distinct terms of the multiplier merge.
The analytic identity (4) holds on the real parameter space without requiring integral entries of \(U\).

### The singular slices and the costs

At the chosen angles the coordinate derivatives are \(-\sqrt3,-2,-2\).
The degree-six term is \(2M\) in these linear coordinates times the product of the other positive block values, including the empty product.
Nearby points with \(X\ne0\) give positivity of \(F_r\), forcing any nonzero limiting multiplier value to be positive.
The least order among the real and imaginary parts would have to be three, since their real leading squares cannot cancel.
Undoing the linear change would then give a real cubic square decomposition of \(M\).
The pure sixth powers eliminate the pure \(X,Y\) cubes.
The zero coefficients with \(Z\)-powers two and four successively eliminate \(X^2Z,Y^2Z\) and \(XZ^2,YZ^2\).
Only the square of \(XYZ\) could contribute to the negative mixed coefficient.

The other blocks can be approximated simultaneously by positive ones, giving vanishing on every indicated slice for every \(\psi\).
Independence of exponentials in the complementary variables rules out a singleton fiber for each block projection.
For any surviving frequency and any remaining block, choose a preimage and a second preimage frequency differing only in that remaining block.
They still differ after the first projection.
Thus each successive projection reduces cardinality by at least a factor two, and the final nonempty image proves \(s\ge2^r\).

Each nonzero integer row coefficient contributes at least one to the constant term of \(TP\), which is at most \(\ell(T)K^r\).
This gives (5) since \(s\le\ell(T)\).
For \(r=1\) and constant \(T=b\), we have \(s=1\), so \(\log n\le (1+(1+K)b)\log20\) and \(\deg P_0=16n^2\).
For general \(r\) with the stated larger \(n\), a length below \(2^r\) would violate both alternatives of (3).
Take the integral pair \(z^kT,z^k\) for any sufficiently large \(k\).
Its joint height is exactly \(h(T)\) for normalized arclength.
The short presentation in C147 v203 gives the nonzero integral multiplier \(U_0(z)V_0(z^{-1})\) with rows \(V_0 A_j\).
Hence \(r\log 2\le2\exp(C(1+h(T)))\), proving (6) uniformly over all such multipliers.
A common denominator \(D\) clearing the rows to integral Laurent polynomials yields \(h(D D^*)=2h(D)\), with \(D^*(z)=D(z^{-1})\).

For the contrast I expanded the displayed squares.
After division by two the terms with \(Z\)-powers zero and two are \(X^2Y^2(X^2+Y^2)^2-2X^2Y^2(X^2+Y^2)Z^2\).
The remaining terms are \(-3X^2Y^2Z^4+(X^2+Y^2)Z^6+Z^8\), giving exactly \(LM\).
The positive multiplier \(L\) is bounded by \(9+4+4\), and multiplying out the other squares therefore gives the asserted bounded one-block construction.

### Sources and limits

I checked the title page and Example 2.1 on pp. 3–4 of Ahmadi and Parrilo, arXiv:0903.1287v1, directly against the retained PDF.
Equation (3) and the next paragraph identify the sextic and the quadratic multiplier.
This is secondary attribution, with the obstruction and the doubled integral identity verified locally.
I found no missing substantive source input.
I used the recorded monic Eisenstein statement and normalized circle formula without a fresh audit of their original proofs.
I did not inspect Motzkin's original publication, the cited decomposition in Ahmadi and Parrilo's reference [20], or every transitive proof behind the accepted project estimates.
I checked the origin locators without reviewing the strategy or draft history.
The examples have \(\mu\ge r\log2\), so they leave the general single-square question and the unrestricted Lehmer problem open.
This finding covers the intermediate Claim alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0962_v1.md#question) | Full input class, dominated row, scalar implication, pole cost and comparisons. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0962_v1.md#example) | Every block count and allowed power of two, positivity, irreducibility, degree, row and (1). |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0962_v1.md#lifting) | Unrestricted finite supports in (2), all coincidences, minors, signed digits and (4). |
| [Finding](#finding) | [Singularity](../../claims/Yin_C_G0962_v1.md#singularity) | Taylor terms, cubic obstruction, vanishing on slices, frequency projections and (3). |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0962_v1.md#cost) | (5), scalar growth, joint choice of parameters, (6) and common integral denominators. |
| [Finding](#finding) | [Contrast](../../claims/Yin_C_G0962_v1.md#contrast) | Integral identity, positive bounded one-block multiplier and limits of the examples. |
| [Finding](#finding) | [Pole bound](../../claims/Yin_C_G0147_v288.md#poles) | Equation (5) for integer Taylor germs with positive total pole mass and the radial bound. |
| [Finding](#finding) | [Short quotient](../../claims/Yin_C_G0147_v203.md#estimate) | Both length bounds in (1) for nonzero integral pairs with normalized arclength. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0868_v6.md#doubled-quartic-minimum-rank) | Positivity, irreducibility, unrestricted undoubled obstruction and (19). |
| [Finding](#finding) | [Clearing](../../claims/Yin_C_G0868_v6.md#finite-sos-feasibility-and-source-limits) | Equation (23) for strictly positive integral symbols. |
| [Finding](#finding) | [Three coefficients](../../ledger/Yin_L_G0133_v8.md#positive-polynomial-integer-sos-control) | All possible distributions among finite Laurent rows for the undoubled quartic. |
| [Finding](#finding) | [Gram statement](../../claims/Yin_C_G0034_v1.md#minimal-rational-gram-statement) | Strict real rational positivity and actual radius. |
| [Finding](#finding) | [Real factor](../../claims/Yin_C_G0034_v1.md#strict-real-spectral-factor-local-proof) | Interior point from a positive shift and conjugate reciprocal pairing. |
| [Finding](#finding) | [Rational correction](../../claims/Yin_C_G0034_v1.md#rational-affine-gram-density-and-pd) | Exact diagonal sums and positive margin. |
| [Finding](#finding) | [Rational weights](../../claims/Yin_C_G0034_v1.md#minimal-rational-gram-ldl-and-boundaries) | Positive rational pivots and rational polynomial rows. |
| [Finding](#finding) | [Motzkin form](../literature/AP09/readme.md#edition) | Example 2.1, equation (3) and the following multiplier statement in v1. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 on pp. 3–4 for the monic translate. |
| [Finding](#finding) | [Circle formula](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, monomial invariance and unit-circle zeros. |
| [Finding](#finding) | [R2488](Yin_R_G2488_v1.md#finding) | Unchanged proof of the total pole mass estimate in C147 v288. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Unchanged short quotient estimate in C147 v203 for normalized arclength. |
| [Finding](#finding) | [R1091 v6](Yin_R_G1091_v6.md#integral-reflection-whole-proof-finding) | Quartic obstruction, doubled certificate and rational Gram comparison only. |
| [Finding](#finding) | [Contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and distinction from the full question. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Origin locator only. |
| [Finding](#finding) | [Supply](../../strategies/Yin_S_G0042.md#supply) | Origin locator only. |
