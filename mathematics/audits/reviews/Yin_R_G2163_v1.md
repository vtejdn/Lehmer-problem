---
author: Yin
---

# Independent review of the initial rational approximation and the Mahler measure gap

## Finding

At 2026-12-26T12:26 UTC I found no gap in [C345 v956](../../claims/Yin_C_G0345_v956.md#statement), including (2) for complex coefficients and its uniform gap for integer inputs.
The divergence test in the last paragraph is valid in that section's integer setting.
Extending the test to arbitrary complex output polynomials would be false, as shown below.
The argument gives no approximation of bounded height for unrestricted records and no verdict on the original Task.

Sheng Yin is the human author of this record.
I reviewed the entire fixed working candidate as a separate Codex agent with no role in its development or repair.
Its SHA-256 was `36BFDCA49476FDAE8F4B32B25B5D507B0E14A498685B66B6EE21C03C4115AAB4`.
I received the fixed input, scope, governing instructions and the main agent's startup checks.
I formed my initial findings from the candidate and the relevant mathematical arguments before consulting the selected decisions and earlier review findings for the inputs.
I received no proposer dialogue or defense and used no drafts or strategy materials.
The review covers all six argument sections and the actual interfaces below, without adopting a Claim assessment.

### Normalization, common factors and the radius

With circle probability and natural logarithms, a normalized polynomial \(C\) has
\[
 m(C)=\sum_{|\alpha|<1}-\log|\alpha|,\qquad
 \|L_C\|_1=2H(C)-m(C).
\]
The first formula follows by eliminating the leading coefficient using the constant term.
Each logarithm is integrable even with repeated circle zeros.
Taking the maximum of \(L_A,L_B\) almost everywhere proves both equalities in (1) for complex coefficients, including common zeros.
In particular \(m(A)+m(B)+\|L_R\|_1=2h(A,B)\).
No arithmetic assertion of C147 v199 is used.

A common normalized factor \(F\) adds exactly \(m(F)\) to the joint height and preserves the order of agreement.
For instance take \(P=1+X^d\), \(q=d\) and \(A=B=(1-X)^N(1-e^{a/N}X)^N\) with \(a>0\).
Then \(R=1\) and \(h(A,B)=a\) at every positive integer \(N\).
The common boundary logarithms cancel almost everywhere and each of \(\sigma_A,\sigma_B\) has an atom of mass \(a\) at angle zero.
Thus the proof must allow arbitrarily large degrees, repeated denominator zeros before cancellation and concentration at a single angle.
If \(PB=A\) exactly, then \(h(A,B)=m(B)+H(P)\), which already proves (2).

For (3) the sets \(\{b_\tau\ge s\}\) equal \(\{J_\sigma(\cdot,s)\ge\tau\}\) for \(s>0\).
The empty case gives zero, and \(J_\sigma(t,b_\tau(t))=\tau\) whenever \(b_\tau(t)>0\) by continuity, strict decrease and decay at infinity.
For a single atom of mass \(w\) at \(u\) the radius is exactly \(\sqrt{(w/\tau-D(t,u)^2)_+}\).
For general measures the inner ball and successive annuli give the factor four, and failure of (4) at every index would imply
\(\tau\le(\tau/4)\sum_{j\ge0}(j+1)^{-2}<\tau\).
At fixed \(j\), a surviving ball of positive radius would force every subsequent choice to have at least half that radius, impossible for disjoint balls on the circle.
Discarding every ball meeting the selected closed ball prevents double counting even at shared endpoints carrying atoms.
Each discarded ball has radius at most twice the selected radius, so the center lies within \(3r_i\) and its \(b_\tau\) is at most \(2^{1-j}r_i\).
The same bound covers selected centers.
Using \(\omega(B(t_i,3r_i))\le3r_i/\pi\), also for balls covering the circle, gives the bound
\[
 \frac{96}{\pi}\,2^{-j}(j+1)^2\frac{\sigma(\mathbb T)}{\tau}
\]
for the integral of each majorant.
The sum converges, with no density assumption on \(\sigma\).

### Poisson estimates and the choice of scale

The real part of \(-\sum_{k\ge1}w^k z^k/k\) has the claimed boundary value for \(|w|\le1\).
Square summability gives radial \(L^2\) convergence and the pointwise limit away from a possible zero identifies it.
Convolution with \(K_y\) multiplies the \(k\)-th mode by \(e^{-y|k|}\).
For an interior root \(\alpha=e^{-\lambda+i\phi}\), dividing both squared moduli in \(|1-\bar\alpha z|^2/|z-\alpha|^2\) by \(2e^{-y-\lambda}\) gives (5) with the stated sign.
An extra power \(X^k\) contributes \(-ky\) inside and zero on the circle, so the upper estimate also applies after removing any zeros at zero and scaling by a nonzero constant.

For (6), if \(\lambda\le4S+1\), the numerator increment is \(2\sinh(sv)\sinh\lambda\ll_S s\lambda\).
Outside the near case the denominator controls \(s^2+x^2\) because either \(|sv-\lambda|\ge s/2\) or \(x\ge s\).
In the near case \(s\lambda/(s^2+x^2)\ge1/4\) and \(u=v-\lambda/s\) places the integration interval in \([-3,2]\).
The majorant \(\log(1+4C_S/u^2)\) is integrable there, even when the polynomial has a zero at an endpoint of the radial interval.
For \(\lambda>4S+1\) the derivative in absolute value is at most \(\coth(1/2)\) throughout the required interval and \(\lambda/(s^2+x^2)\ge(4S+1)/(S^2+\pi^2)\).
Summation counts every multiplicity.
For (7), the squared modulus inequality loses \(y/2\) per factor after reflection, including unit parameters.
At a boundary zero the required positive part is zero.

The product bound gives \(H(P)\le m(P)+d\log2\), so the discarded cases are immediate and otherwise \(\gamma(\mathbb T)\le4(1+\log2)d<8d\).
For a nonzero difference take \(Q=(PB-A)/X^q\).
The boundary estimate uses \(|P-R|\le2e^f\) almost everywhere.
The interior upper estimate for \(Q\) gives \(-qy\) on restoring \(X^q\), and subtraction of \(\log|B|\) cancels \(U_{L_B}\) and leaves \(+G_B\).
The ratio identity and (8) are needed off the finite exceptional radii for each datum and angle.
There is no uniform bound needed on their number.

One may take \(C_0=32\).
For \(s\le1\) use \(\sinh(sv)\le s\sinh2\) and denominator at least \(2(s^2+x^2)/\pi^2\).
For \(s\ge1\) use \(K_{sv}\le\coth(1/2)\) and \((1+s)s/(s^2+x^2)\ge1/(1+\pi^2)\).
With \(\tau=(\delta/(32C_0))^2\) one has \(C_0\tau(1+S)\le(1+\sqrt8)\delta/32<\delta/8\).
Taking the maximum with \(1/d\) can only decrease \(J_\gamma\) and adds at most one to the integral of \(d\,s\).
This gives (9), and (7) at \(y=s\) gives (10) with room to spare.
The scale uses the full boundary data through \(\gamma\).
The coefficient agreement supplies the decay in (8).

### Propagation and absorption

In fact \(\lambda(\mathbb T)=m(P)+2h(A,B)\) by (1).
The measure controlling the exceptional angles includes \(|L_R|\omega\) as well as root masses.
If (11) fails for fixed \(\delta,\epsilon\), take \(T=n,\eta=1/n\) and denote \(ds\) by \(M\).
The integral in the proof is at most \(C'_S sJ_\lambda(t,s)=o(M)\) by (6) and the real kernel bound.
Each nonnegative term divided by \(M\) tends to zero in measure, and \(|U_{L_R}|\le U_{|L_R|}\).
Consequently \(\log|R(z)|/M\to0\) in measure.
Outside sets of vanishing length one has \(G_B\le\delta M/8\) and \(|\log|R(z)||\le\delta M/4\).
Eventually \(\log2\le\delta M/8\), while \(qsv\ge\delta M\).
Thus (8) gives an exponent at most \(-5\delta M/8\), while \(|R(z)|\ge e^{-\delta M/4}\).
There \(|P/R-1|\le e^{-\delta M/4}\), so \(\log|P/R|\) tends uniformly to zero on the retained sets.
Adding \(G_P\) to \(\log|P|\) at the interior point proves (12) in measure.
No convergence of the unscaled logarithms on exceptional sets is required.

For complex \(v\) with \(\Re v\ge a>0,\ |v|\le D\), each factor in parentheses in the denominator has modulus at least \(1-e^{-sa}\gg_{a,S}s\).
This suffices for \(|x|\le2Ds\).
Otherwise angular distance to zero after the shift by \(-s\Im v\) is at least \(|x|/2\), even across the cut at \(\pi\).
The squared modulus \((1-r)^2+2r(1-\cos\theta)\) with \(r=e^{-s\Re v}\ge e^{-SD}\) then controls \(x^2\) for each factor.
The numerator is \(O_{S,D}(s)\), giving the asserted complex kernel bound.
In particular
\[
 |U_L(t,sv)|/M\le C_{a,D,S}J_\gamma(t,s)/d\le C_{a,D,S}\tau .
\]
For each datum the Fourier series is locally normally convergent in the right half-plane.
Only the Poisson extension is continued, so zeros of the polynomials create no branch choice.

On the disk used in the proof the real part is at least \(\epsilon/2\).
Circle averaging bounds each Taylor coefficient by the common bound times \((3/2-\epsilon/2)^{-k}\) at order \(k\).
Both \([1,2]\) and \(\epsilon\) lie strictly inside, so the diagonal subsequence converges uniformly on a smaller closed disk containing them.
By (12) the continuous limit vanishes everywhere on the real interval.
Its Taylor series at the center is therefore zero.
At \(v=\epsilon\), (7) now gives \(L(t)/M\le o(1)+\epsilon/2\) along the subsequence, contradicting \(L(t)/M>\epsilon\).
This proves uniform (11) without interchanging an endpoint limit and a sequence limit.

The set \(M<T\) costs at most \(2T\).
Where \(J_\lambda(t,s)>\eta d\), the radius for \(\lambda\) at threshold \(\eta d\) dominates \(s\), so (3) and (10) cost at most \(2C\lambda(\mathbb T)/\eta\).
Adding both bounds is valid even if the two sets overlap.
On the remainder, (11) costs at most \(\epsilon\int M\,d\omega\).
After fixing \(\delta,\tau\), choosing \(\epsilon=\min(1/2,\tau/(4C))\) leaves the coefficient of \(H(P)\) on the right at most \(1/2\).
Only then are \(\eta,T\) needed.
This proves (2) with dependence on \(\delta\) alone.

### Integer consequence and endpoints

For \(K<0\) the class is empty.
For \(K\ge0\), use \(\delta'=\min(\delta,1)\).
When \(m(P)<1\), one fixed bound for \(\|\log|P|\|_1\) is \(H_*=2C_{\delta'}(2+K)\).
Thus the pair \(P,1\) meets C147 v198 (1) whenever \(m(P)<\min(1,\delta(H_*))\), where \(\delta(H_*)\) denotes that theorem's threshold.
A finite signed binomial product has mean logarithm zero by integrability and additivity almost everywhere, also for negative exponents.
It is this pair that must have integer coefficients.
No degree bound, coprimality or integrality of \(A,B\) enters the comparison.

For a zero block take \(A=B=1\).
For a bounded initial sum take the truncation and \(B=1\), since that sum is at least one and bounds the boundary modulus of the truncation.
This includes \(q=1\) and \(q>d\) with zero padding.
Reversal sends the boundary modulus at \(t\) to that at \(-t\) and keeps degree \(d\) when the original constant is nonzero.
A sign change normalizes an end equal to \(-1\) without changing either integral.
The normalized constant polynomial has measure zero.

On a sequence of strict records with measures tending to zero, the constant term is eventually one.
Below \(\log2\) a zero root could be removed without changing the measure, and a proper factorization would give a lower-degree positive competitor by additivity.
The monic irreducible minimizer has nonzero constant of modulus one, and below \(\log\theta_0\) Smyth's strict inequality gives positive reciprocity.
For such records \(P,1\) gives a finite upper bound on the infimum of admissible heights for each input.
A bounded subsequence of infima would give a common height bound by choosing within one of each infimum.
The gap just proved rules this out, with no assertion of attainment needed.

The same inference requires that the constructed polynomials remain integral, with positive measures tending to zero and the fraction measured against the new degree.
Multiplying by a monic reciprocal cyclotomic product of constant one preserves the measure and meets this requirement.
If “any polynomials” in the final paragraph were extended beyond the integer section, \(P_n=1-(1+1/n)X^n\) would have \(q=d=n\), \(A=B=1\) and \(m(P_n)=\log(1+1/n)\downarrow0\).
One can even take \(n\) to be the degree of the input record, since these degrees tend to infinity.
This rules out that broader reading and leaves the stated complex estimate intact.

### Arithmetic support and source scope

I checked the qualitative implication used from C147 v198 and compared it with R1472.
For the pair \(P,1\) with \(m(P)>0\) the finite-product case is already impossible.
In the infinite case the two bounded analytic functions have common value \(\exp(-(m(P)+\|L_P\|_1)/2)\ge e^{-(1+H_*)/2}\) at zero once the measure is at most one.
This bounds each fixed exponent recursively.
In the ordered limit choose a translation trivial on all predecessors with \(|\chi_{\gamma_J}(y)-1|\ge1\) at a new generator.
The coefficient of the translated cross difference there has modulus \(|a_J|\,|\chi_{\gamma_J}(y)-1|\widehat B(0)^2\ge\widehat B(0)^2\).
Regularized inverse factors have nonnegative spectrum and constant one, and each paired ratio is bounded by two and converges almost everywhere to one for a fixed prefix.
This allows removal before varying the prefix, so translation continuity forces finite generation even for a non-Archimedean order.

For fixed prefix length and scale ratio in v198, the coefficient error costs at most \(\sum_{k\le N}|\ell_k|\sqrt{e^{2\mu_i}-1}=o(1)\) in \(\ell^2\).
The dyadic cutoffs preserve the required coefficients and the correction costs \(o(1)\) in circle \(L^1\).
Möbius inversion kills every unoccupied index through \(N\).
The occupied ones therefore have the exact first ranks for JKS24, regardless of later complex coefficients.
The resulting harmonic sum bound controls each fixed prefix after deletion and hence gives (6) of v198 without requiring uniform convergence for growing prefixes.
Every remaining generator costs at least one in the limiting scale, so the damped product converges absolutely for positive damping and coefficient division is locally finite even with a kernel of the scale map.
Jensen on translated circles and Fatou for \(-\log|B'_t|\ge0\) via the bounded Fejér means give the required uniform variation bound.
The weak limit has precisely the symmetric divisor coefficients of v197.

I checked the relevant v197 lattice arguments against this input.
Each noncentral row becomes an integer Fourier–Stieltjes transform on multiplication by its first coordinate.
The coset decomposition reduces infinite support to a line with a nonzero periodic part.
In (7) of v197, the change under the fixed shift is less than the lattice spacing \(1/s\) for large primes, so the difference is periodic.
The disjoint sets of new roots would each require at least \((p-1)\|\nu_s^{\rm at}\|/p^2\) in the same finite dominating measure.
This excludes infinite rows.
For the determinant step, disintegration gives the absolutely continuous projected densities simultaneously in every positive row.
The off-diagonal squared norms divided by \(N\) tend to zero by summability of the Taylor coefficient squares.
The logarithmic majorant \(\log 2+2V\) is integrable, whereas every nonzero integral Laurent determinant has nonnegative mean logarithm.
Fatou excludes infinitely many nonzero determinants.
The first recurrence discrepancy would give a larger nonzero determinant by the indicated column elimination, including the empty initial determinant.
The resulting uniform degree bound gives \(|a(l,w)|\le4D/\sqrt l\), hence finite support by integrality in every coordinate.
This contradicts the infinite tail.
The separate uniform bound on exponents of finite products and the power applications are unnecessary here.

I found no unresolved source issue for these uses.
I used the linked source inspections at their recorded editions and passages, without a new inspection of the original publications or an independent audit of their proofs.
Hay59's centered formula (1.2) and treatment of boundary zeros supply the real log modulus despite the malformed electronic display of Theorem 1.
C917 v5 supplies the individual reflected factor and Fourier series, which do not require the equal-degree matching hypothesis of its larger result.
JKS24 and San20 supply the ordered inequality and coset representation respectively.
Can63 identifies the determinant method only.
The integrality used in v197 holds before specialization.
Smy71 is used only for the eventual normalization of records.
I matched the pre-assessment texts through the last mathematical line with one terminating LF in C147 v197, C147 v198 and C933 v35 to the digests in R1471, R1472 and R1890 respectively.
The bindings below distinguish those checks from the direct inputs of v956.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v956 Statement](../../claims/Yin_C_G0345_v956.md#statement) | Natural log total measure, (1)–(2), all normalized complex pairs, arbitrary degrees and the precise integer consequences. |
| [Finding](#finding) | [C345 v956 Angular radius](../../claims/Yin_C_G0345_v956.md#radius) | Threshold equality, angular annuli, atoms, closed balls, countable selection and (3)–(4). |
| [Finding](#finding) | [C345 v956 Poisson extension](../../claims/Yin_C_G0345_v956.md#radial) | Reflection, boundary and interior zeros, radial integration and the boundary comparison in (5)–(7). |
| [Finding](#finding) | [C345 v956 Scale](../../claims/Yin_C_G0345_v956.md#scale) | Cancellation, vanishing difference, kernel constants, threshold choice and (8)–(10). |
| [Finding](#finding) | [C345 v956 Continuation](../../claims/Yin_C_G0345_v956.md#propagation) | Uniform quantifiers, convergence in measure, complex kernel, disk, subsequence and contradiction in (11)–(12). |
| [Finding](#finding) | [C345 v956 Integration](../../claims/Yin_C_G0345_v956.md#absorption) | All three regions, integral cost and order of choices for absorption. |
| [Finding](#finding) | [C345 v956 Integer inputs](../../claims/Yin_C_G0345_v956.md#gap) | Application to the complete polynomial, truncation, end coefficients, sign, records, infimum and the integer hypothesis on the output. |
| [Finding](#finding) | [C147 v199 Pair height](../../claims/Yin_C_G0147_v199.md#height) | Definition and identity (1) only, rechecked pointwise for complex data and integrated. |
| [Finding](#finding) | [C917 v5 Reflected factors](../../claims/Yin_C_G0917_v5.md#coefficient) | One-factor logarithm and circle Fourier coefficients including boundary zeros, also the reflected derivative in v198. |
| [Finding](#finding) | [C917 v5 Selected version](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient) | Identification of the reflected-factor argument and its reviewed scope. |
| [Finding](#finding) | [C147 v198 Comparison theorem](../../claims/Yin_C_G0147_v198.md#gap) | Fixed finite norm bound for the normalized integer pair and finiteness of the signed expansion. |
| [Finding](#finding) | [C147 v198 Ordered pair](../../claims/Yin_C_G0147_v198.md#pair) | Constant bound, prefix coefficients, translations, removal of denominators and finite generation. |
| [Finding](#finding) | [C147 v198 Initial ranks](../../claims/Yin_C_G0147_v198.md#block) | Germ derivative, fixed cutoffs, norm error, Möbius inversion and increasing-rank inequality. |
| [Finding](#finding) | [C147 v198 Tail](../../claims/Yin_C_G0147_v198.md#damping) | Growth, locally finite multiplication, Jensen and the real measure with divisor coefficients. |
| [Finding](#finding) | [C147 v198 Selected version](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons) | The proved comparison (1) and the finding selected for its argument. |
| [Finding](#finding) | [C147 v197 Ordered limit](../../claims/Yin_C_G0147_v197.md#limit) | Eventual relations, Haar limits and bounds on limiting densities used in v198. |
| [Finding](#finding) | [C147 v197 Generator separation](../../claims/Yin_C_G0147_v197.md#lattice) | Characters trivial on predecessors and translation continuity only. |
| [Finding](#finding) | [C147 v197 Lattice rows](../../claims/Yin_C_G0147_v197.md#slices) | Divisor array, integral rows, periodic atomic parts and disjoint mass contradiction. |
| [Finding](#finding) | [C147 v197 Determinants](../../claims/Yin_C_G0147_v197.md#hankel) | Real fibers, determinant bound, integrality, recurrence and finite support. |
| [Finding](#finding) | [C147 v197 Selected version](../../claims/Yin_C_G0147_v197.md#decision-bounded-signed-products) | Identification of the lattice arguments used by v198 and the corresponding finding. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), degree minimality, extreme coefficients, irreducibility and eventual reciprocity. |
| [Finding](#finding) | [C933 v35 Selected version](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Scope and review selection for the record argument alone. |
| [Finding](#finding) | [C345 v151 Earlier comparison](../../claims/Yin_C_G0345_v151.md#statement) | Introductory comparison with the degree and exterior-count bounds for minimal unit polynomials only. |
| [Finding](#finding) | [Hay59 Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, pp. 1–4, centered (1.2), signs, multiplicity and circle zeros. |
| [Finding](#finding) | [JKS24 Ordered inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | arXiv:2303.10919v2, Theorem 1.1(i), pp. 3–4, arbitrary coefficients and integer period average in v198. |
| [Finding](#finding) | [San20 Coset representation](../literature/San20/Yin_U001.md#fourier-stieltjes) | Published §12, (12.2) and Corollary 12.4 on discrete lattice rows and lines in v197. |
| [Finding](#finding) | [Can63 Method](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1, p. 365, attribution and scope of the scalar method adapted in v197. |
| [Finding](#finding) | [Smy71 Strict threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, multiplicative threshold and positive reciprocity of the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 Inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175, extent of the retained source check. |
| [Finding](#finding) | [Smy71 Endpoint qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The constant case in the source coefficient lemma does not affect the threshold used here. |
| [Finding](#finding) | [R1162 Prior finding](Yin_R_G1162_v1.md#finding) | Reflection and the boundary series for C917 v5, including shared zeros. |
| [Finding](#finding) | [R1472 Prior finding](Yin_R_G1472_v1.md#finding) | C147 v198 comparison proof, exact dependencies, applicability limits and pre-assessment digest. |
| [Finding](#finding) | [R1471 Prior finding](Yin_R_G1471_v1.md#finding) | C147 v197 lattice rows, determinants, source interfaces and pre-assessment digest. |
| [Finding](#finding) | [R1890 Prior finding](Yin_R_G1890_v1.md#finding) | C933 v35 strict records, normalization, strict threshold and pre-assessment digest. |
