---
author: Yin
---

# Independent whole-proof review of constant terms at successive scales

## Finding

At 2026-12-13T01:26 UTC I found **no mathematical gap in (2) under the stated hypotheses at every stage** of [Yin_C_G0917_v68](../../claims/Yin_C_G0917_v68.md#statement), SHA-256 `2F7EDC3CDDC135A7A15691163A3F615F90C2EE45DD7F0117426E07537DCC7A3A`.
I recommend acceptance of that implication, with the source identifications below.
This finding makes no adoption decision.
It establishes neither the hypotheses in an application nor the [unrestricted Lehmer objective](../../tasks/Yin_T_G0001_v1.md#contract).

I reviewed for Yin as a separate Codex agent outside proof development and repair, with the fixed candidate, review instructions, rules and necessary inputs.
There was no proposer discussion or defense.
I checked the argument and the needed passages of v36, v37 and v39 directly before consulting their assessment rows and comparing [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding) and [R1561](Yin_R_G1561_v1.md#finding).
Their findings agree at the interfaces below.
No earlier verdict supplies the transfer to averaged quotients or the extension of the square estimate to complex coefficients.
This is a review of the entire written argument, without proof-assistant verification.

### Quantifiers and ranks

The limits defining the chain and the hypotheses on \(r_i,S_i,f_i\) refer to the same sequence.
For each stage the full-measure set of characters must work for **all** subsequences, angle choices and associated locally uniform limits.
Once a chain is fixed these conditions persist on every further subsequence.
If one first extracts a chain, (2) applies to that reindexed sequence.
To deduce (2) before extraction it suffices to have such data on a further subsequence of every subsequence.
A single successful extraction would not suffice.

Eventual positivity gives eventual strict signs on each finite list of nonzero elements by negation, hence injectivity on any fixed finite support by taking differences.
In particular \(Q_i(0)=q_0\) eventually and the same sign condition holds in each subgroup.
The basis maximum of [v39](../../claims/Yin_C_G0917_v39.md#complete) gives a vector of ratios of sup norm one, so a convergent subsequence defines a nonzero additive nondecreasing \(\lambda_l\).
Its image is a finitely generated torsion-free abelian group.
Lifting a basis splits off the image, so the kernel is free of strictly smaller rank and the chain has at most \(\operatorname{rank}\Gamma\) steps.
Each fixed basis vector of the kernel has image \(o(R_{i,l})\), so the next basis maximum is \(o(R_{i,l})\) when the kernel is nonzero.
A bounded subsequence of scales forces trivial kernel since an integer tending to zero is eventually zero.
In that case a further subsequence has constant images of a basis, yielding an injection into \(\mathbb Z\) and thus rank one at a positive-rank stage.
The proof also allows nondiscrete real images, coinciding weights and a constant face.
Rank zero needs no scales and follows at once by averaging (1), even if \(r_i\) does not approach one.

### Fourier limits and analytic representatives

Write \(B=\sup_i\|S_i\|_\infty\) and use normalized Haar measure throughout.
On any subsequence boundedness and countability give a common extraction for both sets of coefficients, including the two means.
For a nontrivial character indexed by \(\gamma\), the phase average vanishes once \(\nu_i(\gamma)\ne0\).
The product kernels in [v37](../../claims/Yin_C_G0917_v37.md#coprime) have mass one and concentrate at the identity, proving uniform approximation of continuous functions and hence weak convergence of these laws in every rank.
For a test polynomial \(T\) the limiting functional for an input bounded by \(M\) thus satisfies
\[
             |F(T)|\le M\|T\|_1\le M\|T\|_2.
\]
Continuous functions are dense in \(L^2\) by regularity of Haar measure, approximating indicator functions between compact and open sets.
Hilbert representation gives \(F(T)=\int T h\), conjugating the representing vector in the convention of Keh25.
The first inequality passes to \(L^2\) tests by probability normalization.
Testing with \(\overline h/|h|\) on \(\{|h|>M\}\) and zero elsewhere gives \(\|h\|_\infty\le M\).
This construction uses continuous tests against the moving laws and measurable tests only after passage to Haar measure.

For \(n=\nu_i(\gamma)\ge0\), the radial coefficient is \(r_i^n[z^n]S_i\), and Cauchy's estimate with radii tending to one bounds the Taylor coefficient by \(B\).
Thus the radial factors can be removed at each selected index.
Negative integer indices contribute zero, so initially it is the \(g^{(l)}\) that have no strictly negative coefficients.
Testing (1) at \(\nu_i(\gamma)\) costs at most its displayed \(L^1\) error and gives (3) by finite convolution since \(\nu_i(\gamma)-\nu_i(\beta)=\nu_i(\gamma-\beta)\).

At a fixed stage all nonzero coefficients of \(g\) have nonnegative weight.
For a finite Fourier tail \(H_s\) in the series for \(g_s\), supported on \(E\), orthogonality bounds \(\|H_s\|_2^2\) by \(\sum_{\gamma\in E}|\widehat g(\gamma)|^2\) uniformly on the half-plane.
If a compact \(J'\) contains the closed \(\delta\)-neighborhood of \(J\) there, disk averaging and Cauchy–Schwarz give
\[
 \int_K\sup_{s\in J}|H_s(\chi)|^2\,d\chi
 \le \frac{\operatorname{area}(J')}{\pi\delta^2}
                   \sum_{\gamma\in E}|\widehat g(\gamma)|^2 .
\]
On a nested compact exhaustion choose partial sums so successive differences have expected supremum at most \(2^{-k}\) on the \(k\)-th compact.
Their suprema are measurable by countable density.
Summability gives locally uniform convergence on a common full-measure set, hence holomorphy and joint measurability on extending by zero elsewhere.
Uniqueness in probability identifies this version with the \(L^2\) limit at each fixed \(s\).

In (5) the exact multiplier for \(n\ge0\) is \(e^{-ns/R_i}\), including the imaginary phase with negative sign.
The ratio limits and the preceding coefficient check give (5) on characters and uniform approximation gives it on continuous tests.
The same functional estimate gives \(|g_s|\le B\) first at fixed \(s\), then simultaneously by countable density and continuity.
As \(v\downarrow0\) the squared coefficient differences are dominated by \(|\widehat g(\gamma)|^2\), giving the asserted \(L^2\) convergence.

### Removability after averaging

For fixed \(s\) the denominator is a Laurent polynomial in \(\chi\) with nonzero coefficient \(q_0\).
Its zero set is null by the fiber argument of [v36](../../claims/Yin_C_G0917_v36.md#coprime), since vanishing on a positive-measure set would force the coefficient polynomials to vanish successively.
Taking \(s=0\) discards all identically zero restrictions.
Checking one \(s\) at a time gives no simultaneous assertion on the half-plane.

For a disk \(D\) in (6) the boundary minimum is continuous in \(\chi\).
For a nonzero continuous test \(T\) supported compactly in \(O\), let \(a>0\) be the minimum of \(|q_\chi(s)|\) on \(\operatorname{supp}T\times\partial D\).
Then \(T(\chi)s^j/q_\chi(s)\), extended by zero off the support, is continuous on \(K\times\partial D\).
Equation (5) applies at each contour point with this test.
The tested contour integrals are bounded on both sides by
\[
  \operatorname{length}(\partial D)\,\|T\|_\infty B
               \max_{\partial D}|s|^j/a ,
\]
which justifies the interchanges and dominated convergence.
The denominator on the right is formed with the limiting weights, exactly as required by the local hypothesis.

Let \(F_n\) be the closed tail set of phases in v68 for threshold \(\epsilon>0\).
Every point of \(\bigcap_n F_n\) is approached by bad phases with strictly increasing indices and lies in the support of \(T\).
The corresponding numerators on \(\mathcal H\) are holomorphic and bounded by \(B\) since the argument has modulus \(e^{-\Re s/R_i}<1\).
Cauchy estimates on interior disks and a diagonal selection as in [v37](../../claims/Yin_C_G0917_v37.md#transfer) give a locally uniform holomorphic limit, possibly zero.
The denominators converge uniformly on the contour with the same lower bound \(a\).
At a good limiting character, removability and Cauchy's theorem force the limiting integral to vanish, contradicting the threshold.
Thus the intersection is Haar null.
For each fixed \(n\), the limsup of the bad probabilities is at most \(\mu(F_n)\) by the closed-set bound, obtained by continuous majorants decreasing to its indicator.
Letting \(n\) increase and using the displayed uniform bound gives zero expectation in the limit.
No independence or absolute continuity of the approaching phase laws is required.

The left contour moment is locally bounded on \(O\) and annihilates all compactly supported continuous tests there.
By regularity it vanishes almost everywhere on \(O\).
Only the countably many disks with rational data and powers \(s^j\) for integers \(j\ge0\) need a common exceptional set.
For each remaining character and each isolated zero \(b\) of order \(k\), such a disk can isolate \(b\) in its interior with zero-free boundary.
For \(0\le j<k\), linear combinations give the moments with \((s-b)^j\).
Dividing these integrals by \(2\pi\mathrm i\) extracts exactly the coefficients of \((s-b)^{-j-1}\), so all principal parts vanish.
For joint measurability, set the raw ratio to zero at denominator zeros and take its limit at \(s+1/n\) as \(n\to\infty\) on the good set.
Isolation ensures eventual avoidance of zeros, and the extension agrees with the ratio elsewhere.

### The logarithmic estimate and the boundary

On a positive-rank face separate its finite support by the unimodular first row \((1,N,\ldots,N^{r-1})\) of [v37](../../claims/Yin_C_G0917_v37.md#means), avoiding the finitely many integer roots from support differences.
Let \(d\) be the coordinate span and \(A\) the sum of absolute coefficients on this face.
After a monomial shift each circle slice \(P\) has degree at most \(d\), coefficient sum at most \(A\) by nonnegative weights, and one coefficient of modulus \(|q_0|\).
Root expansion bounds every coefficient by \(2^d e^{m(P)}\), where \(m(P)\) is its mean logarithm by one-variable Jensen.
Consequently
\[
       \log |q_0|-d\log 2\le m(P)\le\log A .
\]
After centering, at most \(d\) rotated or reflected terms \(\log|1-\rho e^{it}|\) occur with \(0\le\rho\le1\).
The modulus is at most two and is at least \(1/2\) for \(\rho\le1/2\).
For \(\rho\ge1/2\) its square is at least \(2t^2/\pi^2\) on \([-\pi,\pi]\).
This proves the uniform square bound by integrability of \(\log^2|t|\) near zero and the triangle inequality, also for complex coefficients, degree drops and unit roots.
A constant slice uses only its mean.
No arithmetic, coprimality, pole-count or divisibility hypothesis from v36–v39 enters.

For each fixed \(s=v+\mathrm it\), set \(\tau_t(\gamma)=e^{-\mathrm it\lambda(\gamma)}\).
Translation of the \(L^2\) series gives \(g_s(\chi)=g_v(\chi\tau_t)\) almost everywhere, and the corresponding denominator identity holds everywhere.
The fixed-\(s\) null sets suffice for the resulting quotient identity almost everywhere and equality of laws.
With \(C=\max(1,\|f\|_\infty)\),
\[
  0\le \log^+(|u_\chi(v)|/C)
     \le \log^+(B/C)+\log^-|q_\chi(v)|
\]
almost everywhere, where \(\log^-x=\max(0,-\log x)\) for \(x>0\).
Thus the integrands have uniformly bounded \(L^2\) norms.
Their \(L^1\) tails above \(H>0\) are bounded by the common second moment bound divided by \(H\).

At positive \(v\) the extended quotient is continuous in \(v\) for almost every character.
At zero, outside \(\{|q_\chi(0)|\le\eta\}\) the denominator is eventually bounded below by \(\eta/2\) by uniform convergence.
There (4) gives
\[
 |u_\chi(v)-f(\chi)|\le
 \frac{2}{\eta}\bigl(|g_v(\chi)-g(\chi)|+
                  \|f\|_\infty |q_\chi(v)-q_\chi(0)|\bigr)
\]
almost everywhere.
The exceptional measure tends to zero as \(\eta\downarrow0\).
This gives convergence in probability to \(f\), hence convergence of the positive logarithms in probability to zero.
Truncation using the tail estimate gives continuity of \(L\) at positive points and \(L(0+)=0\), without assuming pointwise boundary limits of the analytic versions.

At a disk center where \(|u_\chi|\le C\) the submean inequality is immediate, including \(u_\chi\equiv0\).
Otherwise centered Jensen applies on every closed disk inside \(\mathcal H\) and replacing the boundary logarithm of \(|u_\chi|/C\) by its positive part only raises the mean.
In this second case the logarithmic singularities at boundary zeros are integrable.
Nonnegativity and joint measurability allow integration over characters and angles, and translation reduces the result to the submean inequality for \(L(\Re s)\).
Convolution with a nonnegative smooth approximate identity inside the half-plane preserves that inequality and imaginary translation invariance.
For a smoothed function \(h\) the circle mean about \(s\) minus \(h(s)\) is \(r^2\Delta h(s)/4+o(r^2)\).
Thus its real second derivative is nonnegative, and local uniform convergence gives convexity of \(L\).
Any positive secant slope would contradict boundedness above at infinity.
Nonnegativity and the limit zero at the left endpoint now give \(L=0\).
A countable dense set and holomorphy yield the simultaneous bound \(C\).
The same reasoning allows any fixed positive \(C\ge\|f\|_\infty\), with a changed finite logarithmic bound, and then \(C\downarrow0\) if \(f=0\).

### Fourier support and conclusion

The simultaneous bound permits integrating Cauchy's formula for \(u_\chi\) against \(\overline{\chi(\gamma)}\,d\chi\) on each interior disk, proving holomorphy of \(U_\gamma\).
With \(\psi=\chi\tau_t\) one has \(\overline{\chi(\gamma)}=\overline{\psi(\gamma)}e^{-\mathrm it\lambda(\gamma)}\).
Thus \(U_\gamma(v+\mathrm it)=e^{-\mathrm it\lambda(\gamma)}U_\gamma(v)\), so \(e^{\lambda(\gamma)s}U_\gamma(s)\) is constant on a vertical line and therefore throughout the half-plane.
For \(\lambda(\gamma)<0\) its modulus along the positive real axis is at most \(Ce^{v\lambda(\gamma)}\to0\).
Bounded convergence in probability gives \(L^1\) convergence of the quotients to \(f\) at zero, proving the claimed vanishing of \(\widehat f(\gamma)\).

For \(\alpha\in\ker\lambda\), equation (4) now gives
\[
 \widehat g(\alpha)
   =\sum_{\beta\in\Lambda}q_\beta\widehat f(\alpha-\beta)
   =\sum_{\beta\in\ker\lambda}q_\beta\widehat f(\alpha-\beta).
\]
Each omitted support term has \(\lambda(\alpha-\beta)=-\lambda(\beta)<0\).
The remaining coefficients agree with those of the next pair by the common extraction.
Fourier uniqueness gives the next product identity, with no restriction of an almost-everywhere function to a lower-dimensional null set.
At the trivial group this says \(q_0\lim_i\int f_i=\lim_i S_i(0)\) along the extraction.
Since \(q_0\ne0\), a subsequence on which the error in (2) stays away from zero is impossible.
No rate is asserted.

The last example works with \(\Gamma=\mathbb Z\), \(\nu_i=\mathrm{id}\), \(R_i=1\) and \(r_i\uparrow1\).
On the circle \((1-2z)^{-1}=-\sum_{k\ge1}2^{-k}z^{-k}\) has modulus at most one and mean zero, while \(S_i(0)/q_0=1\) and (1) is exact.
For \(\chi(1)=e^{\mathrm i\phi}\) the denominator vanishes at \(\log 2+\mathrm i\phi\), so removability fails.
The need to check later stages is visible with the same data on lexicographic \(\mathbb Z^2\), \(\nu_i(a,b)=ia+b\), \(Q=1-2X^{(0,1)}\), scales \(i,1\) and \(r_i=e^{-1/i^2}\).
The first denominator is constant in \(s\) and nonzero for every phase, while the second reproduces the failed test.

### Source completeness and inspection limits

The candidate names Hilbert representation, Cauchy's formula and Jensen without precise direct locators.
The overview link to v37 points to the phases, while the separate link in the bound section correctly locates the square estimate.
I found no unresolved mathematical input.
For source completeness the consuming assessment should retain the following references and distinguish the analytic disk formula from the polynomial calculation.

* I used [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain), IV.6.1 and IV.6.5, pp. 218–219 and 221, for subgroups and finitely generated torsion-free modules over \(\mathbb Z\).
  The density argument agrees with [Tao10, §1, proof of Proposition 1](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl), checked in the author's 28 March 2010 text.
  In v68 the measures are the pushforwards of uniform angles, and v37 gives the approximation argument for these laws.
* I checked [Keh25 U001](../literature/Keh25/Yin_U001.md#keh25-u001) and the May 2025 notes, [Theorem 5.17, p. 53](../../literature/pdf/Keh25.pdf#page=53), with the conjugate-linear first argument, and [Lemmas 5.26–5.27, pp. 55–56](../../literature/pdf/Keh25.pdf#page=55) for the dense orthonormal system.
  [Theorem 3.51, p. 38](../../literature/pdf/Keh25.pdf#page=38) and Theorem 3.58, p. 40, cover dominated convergence and completeness.
  In [Remark 3.54, p. 39](../../literature/pdf/Keh25.pdf#page=39) the last outer differential is misprinted as \(d\mu_1(y)\) over \(\Omega_2\).
  Interchanging the factor labels in the first equality gives \(d\mu_2(y)\), as needed here for nonnegative or absolutely integrable functions on finite product spaces.
  This typo is outside the representation theorem.
* In Sha23, 14 May 2023, I checked [Theorem 6.22, p. 46](../../literature/pdf/Sha23.pdf#page=46), [Theorem 6.26, p. 50](../../literature/pdf/Sha23.pdf#page=50) and Theorem 6.30, p. 53, on circles with a holomorphic neighborhood of the closed disk.
  [Theorem 7.16, p. 69](../../literature/pdf/Sha23.pdf#page=69), Lemma 7.20, p. 71, and Corollary 7.25, p. 72, cover isolation, finite order and the single-pole integral on a positively oriented circle.
* [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) agrees with the Haar normalization on [arXiv:0905.0604v1, p. 1](../../literature/pdf/Den09.pdf#page=1).
  I checked [Hay59, TIFR electronic edition, §1.5, Lemma 1, p. 13](../../literature/pdf/Hay59--tifr17.pdf#page=17) for the circle mean of each root factor, including a unit root, with the zero root immediate.
  For the submean step I verified [§1.2, (1.2), p. 4](../../literature/pdf/Hay59--tifr17.pdf#page=8) for the translated analytic function at a nonzero center value.
  Neither the defective general display described in [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) nor Den09's height sentence enters.

I accept these standard inputs at statement and application level, using the cited inspection of Hun74 and checking the indicated passages of the other sources.
I did not re-audit the external proofs, the unused arithmetic conclusions of the earlier claims or any later application.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v68 statement](../../claims/Yin_C_G0917_v68.md#statement) | Exact hypotheses, all ranks, construction of the chain, quantifiers in the removability assumption, (1) and (2). |
| [Finding](#finding) | [v68 coefficient limits](../../claims/Yin_C_G0917_v68.md#limits) | Common extraction, probability normalization, bounded representatives, radial coefficients, (3), (4) and the induction. |
| [Finding](#finding) | [v68 analytic versions](../../claims/Yin_C_G0917_v68.md#analytic) | Uniform square tails, compact supremum estimate, measurable holomorphic versions, (5) and convergence to the boundary. |
| [Finding](#finding) | [v68 division](../../claims/Yin_C_G0917_v68.md#division) | Full contour transfer (6), moving phases, exceptional sets, all principal parts and measurable extensions. |
| [Finding](#finding) | [v68 bound](../../claims/Yin_C_G0917_v68.md#bound) | Translation, complex coefficients, uniform logarithmic control, continuity at and above zero, Jensen, convexity and the simultaneous bound. |
| [Finding](#finding) | [v68 support](../../claims/Yin_C_G0917_v68.md#support) | Holomorphic Fourier integrals, signs, negative weights, descent to the mean and counterexample without removability. |
| [Finding](#finding) | [v36 notation](../../claims/Yin_C_G0917_v36.md#statement) | Character evaluation, additive weights and Haar convention only. |
| [Finding](#finding) | [v36 null sets](../../claims/Yin_C_G0917_v36.md#coprime) | Nonzero complex Laurent polynomial on the torus, including evaluation at zero. |
| [Finding](#finding) | [v37 phases](../../claims/Yin_C_G0917_v37.md#coprime) | Character averages, uniform approximation and weak convergence for each subgroup. |
| [Finding](#finding) | [v37 compactness](../../claims/Yin_C_G0917_v37.md#transfer) | Cauchy estimates and extraction for bounded holomorphic functions only. |
| [Finding](#finding) | [v37 square estimate](../../claims/Yin_C_G0917_v37.md#means) | Separation, slice means and uniform square bound applied to the fixed complex faces of v68. |
| [Finding](#finding) | [v39 scales](../../claims/Yin_C_G0917_v39.md#complete) | Basis maximum, subsequence, rank drop and bounded scale only. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | Freeness over the integers at IV.6.1 and IV.6.5. |
| [Finding](#finding) | [Keh25 U001](../literature/Keh25/Yin_U001.md#keh25-u001) | Complex Hilbert functional representation on the probability torus. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Normalization and one-variable polynomial formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with nonzero center value and possible circle zeros. |
