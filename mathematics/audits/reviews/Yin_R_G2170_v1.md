---
author: Yin
---
# Arbitrary rotations and the degree cost of cancelling initial Euler factors

## Finding

At 2026-12-26T13:04 UTC I found **no mathematical gap in (2), (3) or (4)** of [C345 v962](../../claims/Yin_C_G0345_v962.md#statement) under the stated hypotheses.
The average in (2) is over the entire group, and the threshold in (3) depends only on the fixed fraction.
The divergence in (4) includes the infimum over all orders and allows both cyclotomic products to vary without degree restrictions.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh context with no role in proof development or repair.
I received the fixed input, the requested checks, the original objective and the main agent's startup information for the synchronized base `9a2b0988`.
I checked the entire working candidate, lines 1–204, 10,605 bytes, SHA-256 `302A9C5FFE4B08AFFEFD5633A7A4D44DCA45F6482F0A6F325D7904EB70156BB3`.
I formed my initial findings from its mathematics and the relevant mathematical passages of the cited inputs before consulting their decisions, source evidence and the earlier findings listed below.
I used no development dialogue, author defense or prior verdict on v962.

### Normalization and strict records

Inversion permutes the conjugates without fixed points since the unit is nontorsion.
Each pair contributes constant term one to the monic polynomial and is unchanged as a pair on reversal.
This gives the displayed factorization of \(P\).
Throughout, \(\mu=\sum_\beta\log^+|\beta|\) counts every conjugate with no division by \(d\).
For a constant-one polynomial written as \(\prod(1-\gamma z)\), the corresponding sum is \(\sum\log^+|\gamma|\).
Each circle zero gives an integrable logarithmic singularity, so subtraction of two such logs is legitimate even with multiple or common zeros.

In C933 v35 (9), below \(\log 2\) both endpoint coefficients of a minimizer at a strict drop have modulus one.
Indeed a zero at the origin could be removed, and the multiplicative measure bounds both endpoint coefficients.
A proper factorization would give a lower-degree positive competitor by additivity and nonnegativity.
Let \(\theta_0>1\) be the real root of \(x^3-x-1\).
Smyth's strict threshold gives reciprocity of the monic irreducible minimizer once \(e^\mu<\theta_0\), since its root is neither zero nor one.
For any positive integer \(n\), put \(K=\mathbb Q(\alpha)\), \(L=\mathbb Q(\alpha^n)\) and \(\gamma=N_{K/L}\alpha\).
All extensions of each embedding of \(L\) give the same modulus on \(\alpha\), so for every embedding \(\tau\) of \(L\) we have \(\sum_{\sigma\mid\tau}\log^+|\sigma\alpha|=\log^+|\tau\gamma|\).
Thus \(\mu=[L:\mathbb Q(\gamma)]m(\gamma)\) in minimal-polynomial notation.
If \(L\ne K\), the lower-degree unit \(\gamma\) contradicts strict minimality even when its measure equals \(\mu\).
This verifies the record assertion without assuming a shrinking sequence exists.

### The projection and its uniform lower bound

Averaging rotations keeps frequencies divisible by the order, while averaging inverse images under \(w\mapsto w^p\) reads frequency \(pn\) at \(n\) by change of variable.
Both maps contract the first absolute moment.
For a prime \(l\mid k\), \(g=(I-A_l)(f-A_k f)\), giving (5) with no factor depending on the subgroup index.
For \(n>0\) the coefficient of \(\log|1-\beta z|\) is \(-(\beta^\flat)^n/(2n)\), where \(\beta^\flat=\beta/\max(1,|\beta|)^2\).
This follows by taking real parts, with the square-summable radial limit on the circle and reflection to \(1/\bar\beta\) outside.
For \(C/E\), cancel common factors for the binomial identity of C147 v130, invert the factorization by exact orders and fix the sign by the value at zero.
This gives the finite signed list \(a\), including the zero list, and contribution \(Ja\) to \(-2\widehat f\).

In \((Ja)_{pn}\) the divisors \(j=pi\) give exactly \((Ja)_n/p\).
All others are the divisors of \(n\) prime to \(p\), so the remaining sum equals \(Jc-D_pJc/p\) with \(c_i=a_{pi}\) and \(D_p\) insertion at multiples of \(p\).
This works at every \(p\)-valuation of \(n\).
For \(H(z)=\prod_i(1-z^i)^{c_i}\) it is the coefficient of \(z^n\) in
\[
           -p^{-1}\log\big(H(z)^p/H(z^p)\big).
\]
Splitting the signs gives precisely the two products allowed in v116, with the substitution linked to the same list.
Only the divisor identity of v117 is used, independently of its growing prime window.
Taking \(p=3\) for \(l=2\) and \(p=2\) otherwise ensures \(l\ne p\), even when both divide \(k\).
Thus testing \(l\nmid pn\) and \(l\nmid n\) gives the same answer.
The trace term is \((s_{pn}-s_n)/(pn)\), proving (6) including the prescribed zeros.

The density \(-2(T_p-I/p)g\) has norm at most \(4(1+1/p)\Delta_k\le6\Delta_k\).
Counting pairs of powers in \(F_m\) gives multiplier \(n/m\) for the complementary convolution on \(1\le n\le m\), including \(n=m\) and \(m=1\).
Its variation cost is at most two.
The separate measures thus prove \(W_\infty(X)\le12\Delta_k\) without any compatibility requirement.

I checked the singleton case of C917 v116 (2) with \(S=\{l\}\) and depth \(t=2(p+1)\mu\).
In v116 (4), \(Y=X+\rho=K_{\{p,l\}}Je\) for the projected integral list \(e\) of that argument.
At each deleted index the cofactor still contains \(l\) when the divisor is prime to \(l\), so its projected entry vanishes.
At a retained index every divisor already avoids \(l\).
For a conjugate \(\beta_0\) of maximal modulus, a collision \(\omega\beta^p=\beta_0^p\) with \(\omega^l=1\) would give \(\beta^{pl}=\beta_0^{pl}\).
Degree preservation at \(pl\) forces \(\beta=\beta_0\).
The lower powers and reflections have strictly smaller modulus, leaving coefficient \((1-1/l)/p>0\) at the maximal base.
The pole of \(\sum n\rho_n z^n\) at \(\beta_0^{-p}\) forces \(\rho\) to be unbounded, whereas \(X\) is bounded for each input.
Bounding each octave mass of \(e\) by \(B\) would give \(|Y_n|\le2B\) by grouping the divisors in \([2^j,2^{j+1})\).
This proves existence of the crossing without uniform separation of the poles.

The crossing estimate counts two rotated copies before cancellation.
At interpolation scale \(m\), depths \(u_i\ge1/m\) cost \(O(t)\) by the unit integrals of the logarithmic derivatives after clearing poles, and the remaining modulated Poisson measures cost at most \(2e\sum u_i\) before the bounded derivative cutoff.
The clearing product has constant term one and differs from one in \(L^2\) by \(O(\sqrt t)\).
In the case \(1+W_\infty(X)\le t^{-1/2}\), the earlier columns on an octave ending at \(T\) cost \(O(\sqrt{i/T})\) per unit at \(i\le T\).
Summing over halves gives weighted norm \(O(t^{-1/2})\) through the first crossing after omitting the crossing entry.
At that index the cleared earlier terms contribute \(O(t^{-1/2})\) by Cauchy–Schwarz, while the coefficient on the left of v116 (7) is \(O(1+W_\infty(X))\).
The diagonal is one and the rotation difference has expectation one at this retained index, so averaging bounds the omitted entry by \(O(t^{-1/2})\) too.
Thus removing the clearing product costs \(O(1)\), and inverting the two prime factors costs at most \((1-1/p)^{-1}(1-1/l)^{-1}\le3\).
Hence \(W_N(Je)\ll1+W_\infty(X)\) at the crossing index \(N\) of v116.
The maximum octave mass \(A_*\) on this prefix satisfies \(\log(2+A_*)=\tfrac12\log(1/t)+O(1)\).
Thus the lower bound \(\Psi(\log(2+A_*))\) in v109 (1) divided by \(\Psi(\log(1/t))\) tends to \(2^{-1/10}\), and divergence absorbs the additive one.
The complementary case already dominates it.
The finite cutoff with \(c_0=1\) also costs only a bounded tail in v116 since the rotated weight is at most \(2V\) and the horizon is \(\lceil V\rceil\).
Neither the crossing index nor \(V\) needs to be bounded by the approximation order in v962.
As \(t\) equals \(6\mu\) or \(8\mu\), \(\log(1/t)=\log(1/\mu)+O(1)\) and \(\Psi(\log(1/t))/\Psi(\log(1/\mu))\to1\) uniformly.
This proves (7).

### Reduction and the two signs of the resultant

Before reduction both entries have degree \(D\), constant term one and mean \(\mu\).
Removing the same normalized factor subtracts its nonnegative mean from both, leaving equal means in \([0,\mu]\).
The normalized gcd is defined over \(\mathbb Q(\zeta)\).
Over a splitting field it deletes precisely the common linear factors with their minimum multiplicities.
The remaining coefficients are elementary symmetric expressions up to sign in algebraic integers, since the reciprocal roots are conjugates of the unit or roots of unity, possibly multiplied by \(\zeta\).
This also proves integrality when Euclidean division in the coefficient field alone would give only field membership.

Let \(K_k\) be the splitting field of \(z^k-1\).
Every \(\sigma\in\operatorname{Gal}(K_k/\mathbb Q)\) takes the original pair to the pair at \(\sigma\zeta\) and preserves coprimality, degrees and the normalization at zero.
Uniqueness therefore gives \((\sigma U_\zeta,\sigma V_\zeta)=(U_{\sigma\zeta},V_{\sigma\zeta})\).
The actual-degree Sylvester determinant commutes with this action.
Its value is nonzero by coprimality, with value one for the reduced identity pair.
The product over all \(k\) roots belongs to \(\mathbb Q\) and is an algebraic integer, hence has absolute value at least one.
This proves (8) even with several orbits and unbounded field degrees.
No field condition on \(A_\zeta,B_\zeta\) enters this argument.

For each rotation, \(V_\zeta(0)B_\zeta(0)=1\) turns (1) into \(z^N\mid U_\zeta B_\zeta-V_\zeta A_\zeta\), including exact equality.
The complex comparison in C345 v961 (1) applies with upper degree \(D\), even after a large cancellation, and \(q=N\ge\delta D\).
In particular
\[
 h_\zeta\le C_\delta\big(1+2\mu+b_\zeta+D^{-1}\log^-|R_\zeta|\big).
\]
In checking v961 we may assume \(m(U_\zeta)+m(V_\zeta)\le D\) and \(b_\zeta\le h_\zeta\), since otherwise the root product bound or the approximant height gives the comparison directly.
The Poisson bound in v961 retains both denominator charges with positive signs after restoring \(-qy\).
The integrated charge of the four entries and the absolute log ratio of the approximants is bounded by \(2\mu+2b_\zeta\) by the maximum identity.
The radius majorant satisfies \(D\int s\,d\nu\ll_\delta1+h_\zeta+b_\zeta\), and its Lipschitz bound limits the loss of Poisson mass at radius \(\epsilon s\) to \(O_\delta(\sqrt\epsilon)\).
The common energy and one-sided radial estimate then give a boundary error \(O_\delta(\sqrt\epsilon(1+h_\zeta+D^{-1}\log^-|R_\zeta|))\).
The normalized Poisson integrals are locally bounded in the scaled right half-plane, so convergence in measure on the real segment forces every subsequential holomorphic limit to vanish at the fixed return radius.
Choosing \(\epsilon\) and then the continuation tolerance small at fixed \(\delta\) absorbs the two height terms.
The exceptional-set constants multiply only the bounded term and the input charges.
This explains the uniformity in the degrees of both approximants and in the possible poles.

For the energy sign put \(F=\frac12\log(|U_\zeta|^2+|V_\zeta|^2)\) and let \(a,b\) be the actual two degrees.
With unit weights, C917 v87 (3) gives
\[
  2\mathcal D(F)+\log|R_\zeta|\le(a+b)\bar F,\qquad
  h_\zeta\le\bar F\le h_\zeta+\tfrac12\log 2 .
\]
I checked the sign from (9)–(11) there.
For the smoothed reflected logs \(u_r,v_r\) and their log Euclidean norm \(F_r\), the two differences \(u_r-F_r,v_r-F_r\) are oppositely monotone functions of \(u_r-v_r\).
Their energy pairing is nonpositive by the difference integral.
The reflected cross evaluation is at least \(\log|R_\zeta|-a\,m(V_\zeta)-rab\), since double damping costs at most \(r\) per pair and the reflected constants restore the first entry's mean.
The second mean cancels in (11).
Uniform convergence of \(F_r\) for each coprime pair and lower semicontinuity of the nonnegative energy series give the displayed inequality, including circle zeros and constant entries.

Write \(r_\zeta^\pm=D^{-1}\log^\pm|R_\zeta|\).
First restrict v961 to \(|R_\zeta|\ge1\), where \(r_\zeta^-=0\).
On this set the energy estimate and \(a+b\le2D\) imply
\[
   r_\zeta^+\le 2h_\zeta+\log 2\ll_\delta 1+\mu+b_\zeta .
\]
On the complement \(r_\zeta^+=0\).
Only now use (8) to bound the sum of \(r_\zeta^-\) by the sum of these estimates, then average the full comparison.
This order introduces no unknown mean height on the right.
Integrating \(2\max(x,y)-x-y=|x-y|\) for the two reduced boundary logs gives
\[
 \|f-f(\zeta\,\cdot)\|_1=2h_\zeta-m(U_\zeta)-m(V_\zeta)\le2h_\zeta .
\]
Consequently \(\Delta_k\ll_\delta 1+\mu+k^{-1}\sum_\zeta b_\zeta\).
The divergent rate in (7) absorbs the bounded term, giving (2) with no loss in \(k\).

### The strict cutoff and the infimum

If the support in \(1\le j<N\) lies in \(k\mathbb Z\), then \(Z(\zeta z)\equiv Z(z)\pmod{z^N}\) for every \(k\)-th root.
Division preserves this congruence since the constant term is one.
The choice \(A_\zeta=B_\zeta=1\) has zero height throughout, contradicting (2).
For the empty support take \(k=2\), and for a nonempty support with gcd greater than one take that gcd.
The threshold works simultaneously for every such choice.

Inverting \(E\) preserves integral formal coefficients.
Removing the previously determined binomials makes the negative of the next residual coefficient the unique next integer exponent.
Modulo \(z^N\) only the finitely many indices \(j<N\) matter.
After removing those with \(k\nmid j\), every remaining factor through this order is a series in \(z^k\), including negative powers of the binomials.
Each positive removed exponent adds its binomials to the denominator and each negative one adds them to the numerator.
Thus the degree sum before cancellation is exactly \(D+W\), regardless of overlaps.
For any fixed \(M\ge0\), \(W\le MD\) would give \(N\ge\delta(D+W)/(1+M)\).
Apply (3) with the fixed positive fraction \(\delta/(1+M)\) to the enlarged lists and the same \(P\).
The contradiction excludes all such \(k,C,E,N\) at once for sufficiently small \(\mu\) depending only on \(\delta,M\).
Letting the test bound \(M\) be arbitrarily large proves (4) without interchanging an infimum and a limit.

### Source evidence and limits

I found no unresolved source issue affecting these uses.
I accepted the recorded Hay59 TIFR electronic edition, Part I §1.2, pp. 1–4, centered (1.2) with the boundary-zero argument, taking account of the malformed Theorem 1 display.
Smy71, published p. 169, supplies the strict reciprocity threshold with the endpoint qualification in the source unit irrelevant here.
Den09 §1 and Smy08 give the same total measure convention.
The logarithmic derivative in v116 agrees with GMR18, arXiv v2, §7 (7.2)–(7.4), since constant scaling cancels.

I compared the selected fixed input decisions and the relevant prior findings after my own checks.
The UTF-8 mathematical texts with LF endings through lines 309 of C345 v961 and 238, 274, 267 and 187 of C917 v105, v109, v116 and v117 respectively reproduce the working digests in R2167/R2168, R1689, R1691, R1705 and R1706.
For C917 v87 and C345 v956 I checked the current passages directly in view of the digest differences reported in R2168.
For the finite signed-list bound in v109 I relied on the established proof and R1691 at (1), including its qualifications on the Sanders v5 estimates.
The growth calculation uses separate bounds for dimension and norm, so with \(L=\log(2+A_*)\) and \(x=L^{1/10}\) the covering cost \(O(x^6\log(2L)+x^{10}/(\log L)^3)\) is \(o(L)\).
I did not re-audit the entire earlier finite-group argument or the external originals.

This review covers the intermediate implication at each fixed fraction.
It supplies no uniform estimate as the fraction tends to zero, no upper bound for the cost on general records and no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v962 statement](../../claims/Yin_C_G0345_v962.md#statement) | Entire fixed statement, introduction, strict records, arbitrary orders and products, approximation (1) and uniform conclusions (2)–(4). |
| [Finding](#finding) | [C345 v962 mean difference](../../claims/Yin_C_G0345_v962.md#average) | All of (5)–(7), projection, signed linked list, separate Fejér measures and uniform singleton estimate. |
| [Finding](#finding) | [C345 v962 resultants](../../claims/Yin_C_G0345_v962.md#resultants) | Normalized reduction, integrality, equivariance, (8), both estimates in order and the full average proving (2). |
| [Finding](#finding) | [C345 v962 indices](../../claims/Yin_C_G0345_v962.md#indices) | Gcd including empty support, strict cutoff, signed cancellation, degree accounting and uniform infimum. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict minimum in (9), unit and irreducibility, eventual reciprocity and preservation of every power degree. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(18), fiber multiplicities and total measure under degree loss. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2), interior depths, integrable boundary zeros, repeated factors and normalized means. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published pp. 169–175, inspection scope and qualification of the coefficient lemma. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 and reversal of the monic minimum. |
| [Finding](#finding) | [Smy71 limits](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Constant-function endpoint outside the use in the record argument. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, additivity and total logarithmic measure for strict minima. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability measure and natural logarithms for the one-variable polynomial formulas in C917. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Exact orders, normalization at zero, common factors and finite signed binomial coordinates. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Single-factor reflection, positive Fourier coefficient and radial boundary limit. |
| [Finding](#finding) | [C917 v117 list](../../claims/Yin_C_G0917_v117.md#transform) | Notation for the common finite correction and sampling of its coefficients. |
| [Finding](#finding) | [C917 v117 identity](../../claims/Yin_C_G0917_v117.md#identity) | Equation (4) for any prime, all valuations, including the substituted denominator. |
| [Finding](#finding) | [C917 v105 interpolation](../../claims/Yin_C_G0917_v105.md#measure) | Equation (1), separate complex measures at each integer scale, endpoint and free other frequencies. |
| [Finding](#finding) | [C917 v116 statement](../../claims/Yin_C_G0917_v116.md#statement) | All-power hypothesis, full reflected lists, operator conventions and uniform (2) for one deleted prime. |
| [Finding](#finding) | [C917 v116 projection](../../claims/Yin_C_G0917_v116.md#projection) | Equation (1), substituted correction, prescribed zeros, depth, weighted degree and fraction one in (2). |
| [Finding](#finding) | [C917 v116 pole](../../claims/Yin_C_G0917_v116.md#pole) | Equation (4), cofactor projection, maximal base in (5) and existence of a first crossing. |
| [Finding](#finding) | [C917 v116 rotations](../../claims/Yin_C_G0917_v116.md#rotations) | Two copies, unweighted depth, clearing deep poles and complex interpolation of shallow terms. |
| [Finding](#finding) | [C917 v116 crossing](../../claims/Yin_C_G0917_v116.md#weighted) | Earlier columns, endpoint, recovery, bounded inverse and v109 (1) at the infinite horizon. |
| [Finding](#finding) | [C917 v116 finite cutoff](../../claims/Yin_C_G0917_v116.md#cutoff) | Equation (8) and the bounded loss for the new pair of cyclotomic products. |
| [Finding](#finding) | [C917 v111 traces](../../claims/Yin_C_G0917_v111.md#statement) | Full conjugate multiplicities and reflection conventions only. |
| [Finding](#finding) | [C917 v111 divisor calculation](../../claims/Yin_C_G0917_v111.md#identity) | Finite identity (7) at the prime exponent with the same divisor in the normalization. |
| [Finding](#finding) | [C917 v95](../../claims/Yin_C_G0917_v95.md#cutoff) | Two Poisson modulations, logarithmic derivative and clearing the poles. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | arXiv v2, printed p. 14, derivative of a finite Blaschke product up to scalar. |
| [Finding](#finding) | [C917 v25](../../claims/Yin_C_G0917_v25.md#interpolation) | Bounded kernel norm from absolute second differences for the derivative cutoff. |
| [Finding](#finding) | [C917 v106 interpolation](../../claims/Yin_C_G0917_v106.md#bounds) | Clearing product and coefficient estimate at the first crossing used in v116. |
| [Finding](#finding) | [C917 v106 tail](../../claims/Yin_C_G0917_v106.md#application) | Smooth frequency decomposition and cost per reflected base for (8) of v116. |
| [Finding](#finding) | [C917 v105 extension](../../claims/Yin_C_G0917_v105.md#bands) | Weighted analytic extension (3) from separate lower scales. |
| [Finding](#finding) | [C917 v105 columns](../../claims/Yin_C_G0917_v105.md#indices) | Quadratic column estimate over successive halves. |
| [Finding](#finding) | [C917 v109 rate](../../claims/Yin_C_G0917_v109.md#statement) | Equation (1) for signed integer prefixes with an absolute threshold independent of length. |
| [Finding](#finding) | [C917 v109 earlier octave](../../claims/Yin_C_G0917_v109.md#population) | Growth of the occupied count with the varying norm bound, using R1691. |
| [Finding](#finding) | [C917 v109 estimates](../../claims/Yin_C_G0917_v109.md#sieves) | Distinct norm and dimension bounds, covering cost and surviving shifts at the recorded scope. |
| [Finding](#finding) | [C917 v109 final band](../../claims/Yin_C_G0917_v109.md#period) | Rate from the fixed band and reciprocal sum, with earlier coverage in R1691. |
| [Finding](#finding) | [San20 normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Finite-group average and dual sum in the v109 input. |
| [Finding](#finding) | [San20 estimates](../literature/San20/Yin_U001.md#local-regularity) | arXiv v5, Propositions 7.1 and 8.1 and Lemmas 3.8 and 4.2 at the v109 parameter choices, with R1691's qualifications. |
| [Finding](#finding) | [C345 v961 comparison theorem](../../claims/Yin_C_G0345_v961.md#statement) | Complex case (1), normalized arbitrary approximants, coprime reduced entries, degree bound D and order N. |
| [Finding](#finding) | [C345 v961 common norm](../../claims/Yin_C_G0345_v961.md#energy) | Equations (3)–(5), sign, nonpositive pairing and radial energy. |
| [Finding](#finding) | [C345 v961 scale](../../claims/Yin_C_G0345_v961.md#radius) | Lipschitz majorant, first moment and dependence on the fixed fraction. |
| [Finding](#finding) | [C345 v961 boundary error](../../claims/Yin_C_G0345_v961.md#transfer) | Lower kernel mass, negative part and the signed estimate (10). |
| [Finding](#finding) | [C345 v961 approximation](../../claims/Yin_C_G0345_v961.md#comparison) | Both denominator charges, exact equality, singular radii and compact continuation in (11)–(12). |
| [Finding](#finding) | [C345 v961 absorption](../../claims/Yin_C_G0345_v961.md#absorption) | Exceptional angles, order of choices and uniform comparison constant. |
| [Finding](#finding) | [C345 v956 radius](../../claims/Yin_C_G0345_v956.md#radius) | First moment in (3) for general positive measures, including atoms. |
| [Finding](#finding) | [C345 v956 radial bounds](../../claims/Yin_C_G0345_v956.md#radial) | Reflected factors, averaged interior logarithmic singularities and one-sided estimate (5)–(7). |
| [Finding](#finding) | [C345 v956 kernel](../../claims/Yin_C_G0345_v956.md#scale) | Real segment bound with absolute constant before the choice of threshold. |
| [Finding](#finding) | [C345 v956 continuation](../../claims/Yin_C_G0345_v956.md#propagation) | Complex kernel on compact subsets and convergent Taylor subsequence. |
| [Finding](#finding) | [C917 v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | Reflected bases, means and boundary moduli. |
| [Finding](#finding) | [C917 v87 entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Two complex singletons with unit weights, constants and ordinary resultants at actual degrees. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Equation (3), nonnegative two-sided energy, sign and degree factor for the positive logarithm. |
| [Finding](#finding) | [C917 v87 pairing](../../claims/Yin_C_G0917_v87.md#smooth) | Real bilinear pairing with both Fourier signs. |
| [Finding](#finding) | [C917 v87 evaluation](../../claims/Yin_C_G0917_v87.md#arithmetic) | Equations (9)–(11), cross distances, mean cancellation, smoothing and lower semicontinuity. |
| [Finding](#finding) | [C917 v22 recursion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral expansion for any formal integral unit with constant one and finite cancellation through a prescribed order. |
| [Finding](#finding) | [C904 v176 recursion](../../claims/Yin_C_G0904_v176.md#integrality) | Successive division and multiplication by binomials preserve integrality at every order. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record paragraph only, strict drops, reciprocity threshold and degree descent. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the embedding product and multiplicity for the norm descent. |
| [Finding](#finding) | [R1383](Yin_R_G1383_v1.md#finding) | Fourier coordinates and divisor inversion. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Reflection and the circle logarithm at unit modulus. |
| [Finding](#finding) | [R1706](Yin_R_G1706_v1.md#finding) | The linked correction in v117 (4) and its match with the v116 projection. |
| [Finding](#finding) | [R1689](Yin_R_G1689_v1.md#finding) | Separate measures and the weighted extension convention in v105. |
| [Finding](#finding) | [R1705](Yin_R_G1705_v1.md#finding) | Independent coverage of v116 (2), retained indices, pole, first crossing and weighted degree cutoff. |
| [Finding](#finding) | [R1691](Yin_R_G1691_v1.md#finding) | Independent support for v109 (1), rates, final band and source qualifications including the Sanders spectral threshold and translation. |
| [Finding](#finding) | [R2167](Yin_R_G2167_v1.md#finding) | Complex case of v961 (1), energy sign and final absorption. |
| [Finding](#finding) | [R2168](Yin_R_G2168_v1.md#finding) | Complex comparison, both poles, moving radius and scope of the earlier input digests. |
| [Finding](#finding) | [R1628](Yin_R_G1628_v1.md#finding) | Reflected distances, actual degrees and signs in v87 (9)–(11) for comparison. |
| [Finding](#finding) | [R1522](Yin_R_G1522_v1.md#finding) | Formal Euler recursion at integral constant term one and finite prefix removal. |
