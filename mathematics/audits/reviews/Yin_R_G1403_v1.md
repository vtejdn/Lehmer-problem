---
author: Yin
---

# Review of the boundary logarithm for a Pisot seed with a sparse return factor

<a id="finding"></a>
## Uniformity in the return degree

At 2026-12-11 07:08 UTC an agent for Yin independently reviewed the complete proposed G0147 v149, including the full power-sum estimate and its consequences.
The reviewer received the candidate and assignment without proof-development discussion, author explanations or an earlier finding on the candidate, and took no part in its development.
The bounds on the boundary integrals, the signed binomial count and the first doubling coefficients follow under the stated hypotheses.

For a nonzero integer function its supremum norm is at least one and at most its normalized Fourier algebra norm, as required to apply Sanders's theorem.
Clearing the \(l\) cyclic cosets multiplies each numerator monomial by \(l-1\) binomials, giving at most \(l2^{l-1}\) terms before collection.
Fourier inversion gives distinct simple poles with nonzero residues at the inverse support, which equals the support by reality.
At each root of unity the first potentially nonzero Taylor coefficient of \(E+\tau D\) has the form \(u+\tau v\) with \(u,v\) algebraic and at least one nonzero.
Consequently the sparse-polynomial torsion bound applies to the common factor with its full multiplicities, including coincidences among the factors of \(D\).
Thus \(B\) uses at most \(l+J_{l2^{l-1}+2^l}\) rotated binomials with signed exponents counted in absolute value.
For a condition \(z^a=\omega\), Galois averaging gives weight \(1/\varphi(t)\) exactly when \(z^a\) is primitive of order \(t=\operatorname{ord}\omega\).
Inclusion–exclusion on \(e\mid t\) gives complete groups \(\mu_{ae}\), at total coefficient length at most two, also for \(t=1\).
For a common multiple \(L\) of their orders the value at primitive order \(d\mid L\) is \(\sum_{d\mid b\mid L}c_b\).
Downward inversion gives every collected coefficient \(c_b\) integral, preserving the length bound after collection.
The corresponding product equals the normalized reduced denominator by equality of divisors and constant terms.
The zero function gives the empty product.

For an entirely cyclotomic return the plus sign is excluded by \(f(1)<0\), and the all-circle bound applies with \(1-(z^{h-1}f)(0)\le1+\Theta\).
The torsion divisor of the resulting sparse multiple is precisely the cyclotomic multiplier up to normalization since \(f\) has no torsion root.
Each rotated binomial has the same finite absolute logarithmic integral by Haar invariance.
For the other case, degree \(N=h+\deg f\) and winding \(N-2\) leave exactly one simple reciprocal real pair off the circle, with all other crossings simple and positive.
Each noncyclotomic irreducible unit factor must contain an exterior root, so the unique such factor \(P\) has multiplicative measure \(|r|\).
The source estimates place \(|r|\) in a bounded interval separated from one and give coefficient length at most \(2^{s-1}|r|\) by summing the ordered binomial bounds.

Write \(a=|r+r^{-1}|\) and \(\sigma=\operatorname{sgn}r\).
The residue of \(Y\) at each circle preimage is \(-2\zeta w_\zeta\), and \(D_r\) vanishes at both off-circle poles.
The remaining Laurent polynomial has order at most one at zero and infinity, and inversion interchanges the equal conjugate weights and negates the kernel sum.
Its zero constant term gives \(\sum_\zeta D_r(\zeta)w_\zeta=a-\sigma Y'(0)\).
Here \(D_r(\zeta)\ge a-2>0\) and \(|Y'(0)|\le2|f(0)|\le2\Theta\), giving the advertised uniform bound even when the circle sum is empty.
The coefficients of \(K_r\) and \(K_{1/r}\) in the remaining partial fractions for \(Y-H\) agree because inversion negates each kernel while interchanging its pole.
The residual constant vanishes by the same inversion, so evaluation at zero fixes the coefficient.
The uniform gap of \(|r|\) from one bounds both kernels on the circle.
Since \(\Re H\ge0\) in the disk, radial Fatou applied to the nonnegative harmonic function \(\log|1+H|\) gives its claimed boundary integral bound.
Away from finitely many poles \(H\) is purely imaginary and \(|1-Y|\le |1+H|(1+\|Y-H\|_\infty)\) there.

The integral Laurent series of \(P(z)P(1/z)Y\) follows from the unit constant denominator of \(Y\) and integral coefficients of \(P\).
After removing the surviving simple kernels the remainder has no finite nonzero pole and has orders at most \(\deg P\) at zero and infinity.
Every residue class in the finite period has a representative above \(\deg P\), proving integral moments even for unbounded degrees.
Their exact algebra norm is \(2\sum_\zeta |P(\zeta)|^2w_\zeta\), bounded by \(2\|P\|_\infty^2W\).
Every torsion root of \(C\) survives with positive mass by coprimality, and \(C\) is squarefree, so the support result recovers its entire normalized divisor.
The empty torsion set gives \(C=1\) after normalization.
Taking positive logarithmic parts in \(2z^hf=F(1-Y)\), then applying the circle triangle inequality to either sign at any delay, gives the two assertions on \(A\).

For each monic polynomial in use, Jensen gives \(\|\log|Q|\|_1=2A(Q)-m(Q)\le2A(Q)\).
In the Fourier coefficient of \(\log|f|\), summing the interior linear factors uses the conjugation-invariant list of interior roots, and the single exterior factor contributes \(\theta^{-j}\) after multiplication by \(-2j\).
The full \(j\)-th trace therefore differs from \(\theta^j-\theta^{-j}\) by at most \(4j A(f)\) for every \(j\).
If \(A(f)\le K\), the two errors at \(2j,j\) total at most \(12jK\).
Smyth's theorem gives \(\theta=M(f)\ge\rho>1\), where \(\rho\) is the positive real root of \(x^3-x-1\).
The main term in the difference exceeds \(\rho^{2j}-\rho^j\), since \(\theta^{-j}-\theta^{-2j}>0\) and \(u^2-u\) increases for \(u>1\).
For some \(J\) depending only on \(K\), this exponential difference exceeds \(12jK\) at every \(j\ge J\), so the first discrepancy index is at most \(J\).
If the minimum term count over all delays and signs stayed bounded on a subsequence, choosing one realizing return for each seed there would bound \(|T_2-T_1|\) by the estimates at \(j=1,2\) and the common upper bound on \(\theta\).
This proves the asserted divergence of the least count whenever the absolute trace difference tends to infinity.

Reversal preserves boundary modulus, and multiplication over the two square roots bounds the absolute logarithmic integral for the constant-one root-square polynomial by twice that for the reversed original.
Its logarithmic measure is exactly \(2m(Q)\).
The two-polynomial case with weights \(1,-1\) in the weighted inequality therefore bounds the genuine first coefficient uniformly.
It exists for these seed and Salem minima since \(m(Q)>0\).
The Salem assertion uses the finite cofactor list only at sufficiently large delays on the seed-dependent progression.
The positive lower bound from a sparse \(P\ne1\) concerns this particular return's measure, while the bounded-degree theorem gives the stronger all-delay gap under its own hypothesis.
The review compared Sanders, Dobrowolski–Smyth and Akhtari–Vaaler with their retained primary statements and used the previously established project inputs at the interfaces below.
It includes no new audit of the external proofs and no formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Boundary logarithms and first coefficients](../../claims/Yin_C_G0147_v149.md#boundary) | Both signs at every delay, normalized cofactor, all-order error bound, uniform strict doubling, divergence of the least term count, first coefficients for seeds and progression minima, and scope of the gap comparison. |
| [Finding](#finding) | [Fourier support](../../claims/Yin_C_G0147_v149.md#support) | Entire finite-group argument, numerator and denominator counts, torsion multiplicities, averaging, integral coefficients and logarithmic norm. |
| [Finding](#finding) | [Circle mass](../../claims/Yin_C_G0147_v149.md#mass) | Both branches, uniform off-circle separation, the signed constant-term identity, both kernel coefficients and the harmonic estimate. |
| [Finding](#finding) | [Cyclotomic factor](../../claims/Yin_C_G0147_v149.md#filter) | Laurent remainder, exact integral moments, uniform Fourier norm, extraction of all torsion factors and recovery of every delay bound. |
| [Finding](#finding) | [Finite cofactor list](../../claims/Yin_C_G0147_v141.md#progression) | Fixed finite list uniformly over the seeds for all sufficiently large delays on the specified progression. |
| [Finding](#finding) | [Circle Fourier identity](../../claims/Yin_C_G0147_v145.md#regular-fourier) | Linear-factor formula with the unique exterior Pisot root, conjugation symmetry and the \(2j\) normalization on the probability circle. |
| [Finding](#finding) | [Smyth's nonreciprocal bound](../literature/Smy71/Yin_U001.md#smy71-u001) | Published theorem on p. 169 for a nonreciprocal algebraic integer, with \(M(f)=\theta\) and a uniform lower bound above one. |
| [Finding](#finding) | [Weighted coefficient inequality](../../claims/Yin_C_G0147_v95.md#weighted) | Constant-one polynomials, genuine first nonzero term, exponent and centered boundary integral for weights of opposite sign. |
| [Finding](#finding) | [Bounded-degree comparison](../../claims/Yin_C_G0147_v147.md#bounded-return) | Uniform positive all-delay gap under a bound on exceptional degree. |
| [Finding](#finding) | [Periodic generating series](../../claims/Yin_C_G0147_v83.md#period) | Residue classes of the actual period, their monomial numerators and product of binomial denominators. |
| [Finding](#finding) | [Full torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Arbitrary complex coefficients and multiplicities, including the transcendental linear combination and the cyclotomic multiple of the seed. |
| [Finding](#finding) | [Prime-power estimate](../../claims/Yin_C_G0147_v139.md#variation) | Coefficient length of the averaged indicator, including the factor at two and the trivial order. |
| [Finding](#finding) | [All-circle return](../../claims/Yin_C_G0147_v142.md#return) | Minus sign, possible multiplicities and uniform coefficient length of a cyclotomic multiple for bounded seed norm. |
| [Finding](#finding) | [Circle roots and filtered residues](../../claims/Yin_C_G0147_v147.md#weights) | Degree-independent root allocation, simplicity, orientation, exterior radius bound, unit denominator and filtered kernel identity. |
| [Finding](#finding) | [Integral moments](../../claims/Yin_C_G0147_v147.md#sparse) | Periodicity beyond the finite Laurent remainder and the normalized Fourier norm of the surviving simple kernels. |
| [Finding](#finding) | [Pisot winding number](../../claims/Yin_C_G0147_v140.md#roots) | Coprimality and winding \(N-2\) for either rotated target. |
| [Finding](#finding) | [Finite Fourier algebra theorem](../literature/San20/Yin_U001.md#san20-u001) | Normalized Fourier transform and Theorem 1.1, pp. 1–2 in arXiv v5, including a bound independent of the finite group. |
| [Finding](#finding) | [Fixed-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2, p. 2 in the retained preprint, applied to the positive logarithmic measure of the integer factor \(P\). |
| [Finding](#finding) | [Coefficient bound](../literature/AV19/Yin_U001.md#av19-u001) | Theorem 1.1, p. 2 in arXiv v1, summing the coefficient bounds over the ordered nonzero support using multiplicative measure. |
