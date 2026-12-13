---
author: Yin
---

# Independent review of the dyadic cyclotomic correction in C917 v32

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T22:47 UTC I found [C917 v32](../../claims/Yin_C_G0917_v32.md#statement) mathematically sound throughout and recommend adoption at its stated scope.
I checked the entire 15,475-byte candidate, lines 1–295, SHA-256 `7AB6611B92A09CCE70D607C098CF723336AB2F29AEA636BB73B8D919D4FC4232`.
This finding covers (1)–(11), the intermediate estimates and the concluding limitations.
The construction gives a degree-dependent upper bound, and the sharpness assertion concerns abstract quadratic distance.
I make no adoption decision and give no completion verdict for [G0001](../../tasks/Yin_T_G0001_v1.md#task-coordination) or its [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

Yin is the human record author.
I am a separate Codex reviewer with no role in developing or repairing the argument.
I received the fixed input and review scope without proposer discussion, defense or a verdict on this candidate.
I worked through the mathematics and the required dependency passages before comparing the earlier project findings identified below.
I checked the interfaces directly and used earlier coverage only within its inspected scope.

### Determinant, arithmetic and the exterior data (lines 17–65, 101–132 and 153–179)

The full conjugate list makes each \(F_j\) integral by symmetry and both trace lists real by conjugation invariance.
If the largest conjugate modulus is \(b\), then \(b>1\) by \(\mu>0\).
A zero from a base of modulus \(b^{2a}\) in \(F_{2a}(z)\) cannot occur in \(B^aF_a(z)\).
Its occurrence in \(F_{2a}(-z)\) would force two distinct conjugates to agree at power \(4a\).
Thus the first term vanishes there and the second does not, even for empty products, common factors or unequal degrees.
The determinant is a nonzero integer polynomial with zero constant term.

Subtracting denominator power sums from numerator power sums gives
\((1-(-1)^n)(t_{2an}-t_{an})\), and reflection commutes with the two powers and the sign.
The negative logarithm contributes \(1/n\) and normalization contributes \(1/a\), giving both identities (4).
The difference \(t_j-s_j\) removes all bases on or inside the circle.
Writing \(r(\Lambda)\) for the differences in [C909 v8](../../claims/Yin_C_G0909_v8.md#test) and \(\Lambda_j\) for the exterior bases at power \(j\), I obtain
\[
 ar=r(-\Lambda_a)+r(\Lambda_{2a})-r(\Lambda_a)-r(-\Lambda_{2a}).
\]
The signed combination and division by \(a\) precede rounding, and \(\theta\) takes the opposite error sign from the convention for \(\epsilon\) there.
No multiset converse is needed.

For the root argument I checked the orientation in [v22](../../claims/Yin_C_G0917_v22.md#power).
The full polynomial congruence with \(p=2\) gives \(F_a\equiv F_{2a}\pmod{2a}\) on reversal.
Indeed squaring all roots transforms each monic coefficient \(c_i\) into \(c_i^2+2Q_i(c)\) with \(Q_i\) integral by symmetric polynomials modulo two.
This fixes integral vectors modulo two and gains one digit from any positive congruence depth, giving \(t+1\) digits after the first comparison and \(t\) iterations.
Division at zero gives \(1+2azD\) with \(D\) integral.
For \(a>1\) the scaled binomial coefficient \((2a)^m\binom{1/a}{m}\) has valuation \(m-v_2(m!)\ge1\) at two for \(m\ge1\), and at odd primes root recursion divides by a unit.
Thus \(F_a/F_{2a}=G^a\) with integral constant-one \(G\), also immediate for \(a=1\).
Here \(X/Y=(G(-z)/G(z))^a\), the inverse of the quotient in v22 (5) with \(H=1,\ \xi=-1\).
Removing each first residual coefficient by its negative as binomial exponent preserves integrality even for negative powers.
At any fixed order the product is finite and its negative log has coefficient list \(Je\).
The convolution coefficient for divisor \(q\) in either inverse composition is \(q^{-1}\sum_{l\mid q}\mu_{\rm M}(l)=\mathbf1_{q=1}\).
This identifies \(e\) without any analytic convergence of the formal root.

Independently, for \(b_j=t_j-s_j\) and odd \(m\), pairing divisors \(l,2l\) of \(2am\) in the Möbius sum gives
\[
 4u_{2am}=\frac{2}{am}\sum_{l\mid m}\mu_{\rm M}(l)(b_{2am/l}-b_{am/l}).
\]
At \(2m\) only divisors \(2l\) survive, multiplying the odd answer by \(-1/2\).
At multiples of four every divisor leaving an odd quotient is nonsquarefree.
Replacing \(b_j\) by \(t_j\) or \(s_j\) gives (7) for \(e\) or \(Kx\).
In particular \(v\) is the integral exponent list of \(F_1\), so the factors \(4,-2,0\) prove integrality again.

The exterior layer determines \(Kr,h,\theta\).
The finite correcting list is \(k=h-e=\lfloor 1/2-Kx\rfloor\) coordinatewise, with the full-orbit integral list \(e\) subtracted.
Rounding at \(m\) and \(2m\) is separate.
For example the two roots of \(P(z)=z^2-3z+1\) are positive reciprocals and remain distinct under every positive power.
At \(a=1\) the first two entries of \(e\) are \(8,-4\), those of \(Kr\) are \(4\sqrt5,-2\sqrt5\), and \(h\) starts with \(9,-4\), giving \(k_1=1,\ k_2=0\).
At a half-integer the prescribed floor gives \(\theta_n=1/2\), consistent with (5).
Since \(|s_j|\le d\), we have \(|x_n|\le4d/(an)\) and \(|(Kx)_n|\le4d\tau(n)/(an)\le8d/(a\sqrt n)\).
Thus \(k_n=0\) for \(n>(16d/a)^2\).
The distance bound in (5) follows by testing the integer \(e_n\).

### Boundary values and the constant in (2) (lines 66–84, 86–115 and 135–151)

Each exterior quotient \(B_\gamma\) equals one at zero and has boundary modulus \(|\gamma|\) by squaring.
The reflected factors have no open-disk zeros.
The full list gives \(m(F_j)=j\mu\) and both corrected terms have mean log modulus \(3a\mu\), since each cyclotomic factor has logarithmic measure zero.
In particular \(|\mathcal B|=1\) on the circle.
For the reflected logarithms, radial convergence in \(L^2\) follows from \(\sum n^{-2}<\infty\), and the pointwise radial values off finitely many zeros identify the real parts.
Only the unreflected logarithm in (4) needs the germ interpretation.

Splitting the signs of any finite integral list gives allowed products, including the zero list.
For the reverse direction cancel common factors, invert \(z^n-1=\prod_{l\mid n}\Phi_l(z)\) over divisors and fix the overall sign at zero.
This accounts for the coprime monic convention in [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates).
The binomial log contributes \(Jk\) to the negative analytic log divided by \(a\).
Taking radial limits of the finite factors proves the exponential identity (6) almost everywhere, without passing an exponential through an \(L^2\) limit.
In the real part each positive coefficient is halved, hence \(-2\widehat g(n)=y_n\), and the equal means give \(\widehat g(0)=0\).
For (1), \(y=x+Jk=Jh-r=J\theta\) by finite divisor sums at each coordinate.

The maximum identity applies to the two nonzero polynomials even at shared zeros up to a null set.
The triangle inequality costs \(\log 2\), and half the absolute log difference integrates to \(a\|g\|_1/2\).
Probability measure and Parseval on both frequency signs give
\(\|g\|_1\le\|g\|_2=\|y\|_2/\sqrt2\).
Division by \(a\) gives exactly \(3\mu+(\log 2)/a+\|J\theta\|_2/(2\sqrt2)\).
The infimum uses only the admissibility of this pair.

### Powered discriminants (lines 181–210)

For each \(j=a,2a\) full degree makes the powered list the distinct roots of the monic integral minimum.
Its absolute discriminant is at least one, even if some reflected points coincide.
The two squared differences in the radial and disk comparisons are
\[
 |1-\rho z|^2-\rho|1-z|^2=(1-\rho)(1-\rho|z|^2),\qquad
 |1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2).
\]
These are nonnegative on the closed disk.
Reflecting both exterior points divides their distance by the product of their moduli, and a mixed pair gives equality in the unregularized comparison by direct division.

The series for \(-\log|1-\rho w_i\bar w_l|\) converges absolutely before summation over the finitely many ordered pairs.
The diagonal costs at most \(d\log(2D_*)\) since \(1-e^{-1/D_*}\ge1/(2D_*)\).
The off-diagonal distances contribute minus the log absolute discriminant.
There are \(d(d-1)\) factors \(\sqrt\rho\), and each positive log modulus occurs \(2(d-1)\) times.
Dropping the odd restriction, using \(\rho^n\ge e^{-1}\) through \(H\) and squaring the difference gives the explicit upper bound
\[
 E(H)\le \frac{8\exp(1)}{a^2}
 \left(2d\log(2D_*)+\frac{d(d-1)}{D_*}+6(d-1)a\mu\right).
\]
This implies (8) for all \(H\ge1\) before imposing \(a\mu\le1\).
Only the reflected discriminant argument is reused from C345 v108 and C901 v320.
Neither the parent polynomial nor any special exterior distribution is required.

### Weighted estimates and all scales (lines 212–262)

In (9) split \(l^{-1}=l^{-1/4}l^{-3/4}\) for Cauchy–Schwarz.
With \(n=lj\), each divisor of \(lj\) splits into factors dividing \(l,j\), so \(W(lj)\le W(l)W(j)\).
The remaining sum is exactly
\(\sum_l W(l)l^{-3/2}=\sum_{q,m}q^{-2}m^{-3/2}=\zeta(2)\zeta(3/2)\).
Nonnegative summation covers infinite inputs.
For \(Kx\) the unweighted divisor count costs \(\tau(n)\) after squaring.
The interval \(H/j\le l<2H/j\) contains at most \(2H/j\) positive integers with \(l^{-2}\le(j/H)^2\).
Thus the block sum of \(Q_n\) is at most \(2E(2H)/H\), including \(j>H\).

For \((v,l)=(1,1),(2,2),(3,4)\), the prime-power bounds give \(\tau^{v-1}\le\tau_l\).
For the last pair the difference \(\binom{i+3}3-(i+1)^2\) is \((i+1)i(i-1)/6\).
Splitting prime exponents gives \(\tau_l(qm)\le\tau_l(q)\tau_l(m)\).
The squarefree expansion majorizing \(W^v\) has \(b_p\ll_v p^{-1/2}\), including the prime two.
Summing the first \(l-1\) factors harmonically bounds the contribution at \(q\le H\) by a constant times
\(b_q\tau_l(q)(H/q)\log^{l-1}(2H)\).
The residual product \(\prod_p(1+l b_p/p)\) converges by comparison with \(\sum_{n\ge2}n^{-3/2}\).
This gives exactly the log powers \(0,1,3\) with absolute constants.

By (5), \(|\theta_n|^2\le\min(1/4,\tau(n)Q_n)\).
Use the constant bound for \(O(H)\).
For the powers \(1/2\) and \(2/3\), Hölder with pairs \((2,2)\) and \((3,3/2)\) gives respectively
\[
 (H\log(2H))^{1/2}(E(2H)/H)^{1/2},\qquad
 (H\log^3(2H))^{1/3}(E(2H)/H)^{2/3}
\]
up to absolute factors.
These are the other two terms of (10).

Under \(a\mu\le1\) we have \(L\ge\log3>1\) and
\(H_1\ll\sqrt d\log^2(2d)\ll d\), since \(\log^2(2d)/\sqrt d\) is bounded for \(d\ge1\).
Thus (8) gives \(E(2H)\ll R^2\) up to \(H_1\), where also \(\log(2H)\ll L\).
The small blocks sum geometrically to \(O(H_0)\), and \(H_1/H_0=L\) gives \(O(1+\log L)\) middle blocks of cost \(O(R\sqrt L)\) each.
Each range \(2^jH_1<H\le2^{j+1}H_1\) contains at most one dyadic \(H\).
Here \(E(2H)\ll R^2(1+j)\) by (8) and \(\log(2H)\ll L(1+j)\).
The third term costs at most a constant times
\[
 R^{4/3}(1+j)^{2/3}\,2^{-j/3}R^{-1/3}L^{-1/2}\,L(1+j)
 =R\sqrt L\,2^{-j/3}(1+j)^{5/3}.
\]
This is summable, so (9) gives the squared norm in (3).
The unnormalized cost in (2) is consequently
\(O(1+aR^{1/2}L^{1/4}\sqrt{1+\log L})\).
It is \(O(a)\) for \(d\log(2d)\le a^2\).
Otherwise \(aR^{1/2}\ll\sqrt a(d\log(2d))^{1/4}\), and \(L\ll\log(2d)\) supplies another quarter power of the logarithm with \(1+\log L\ll1+\log\log(3d)\).
In particular the bound for the actual determinant is
\[
 m(D_{A,B})\ll a+\sqrt a\,d^{1/4}\sqrt{\log(2d)(1+\log\log(3d))},
\]
as in (3).

### Sharpness and the remaining uniformity question (lines 264–295)

For mean-zero even real \(f\), adding a finite signed binomial logarithm preserves the zero mean and adds \(-Jk/2\) at positive frequencies.
The correction lattice is symmetric, so the squared distance is \(\frac12\inf_k\|x+Jk\|_2^2\) with the convention of [C912 v8](../../claims/Yin_C_G0912_v8.md#dilation).
For \(-M\cos t\) the coefficients at \(\pm1\) are \(-M/2\), giving energy \(M^2\) and \((Kx)_n=M\mu_{\rm M}(n)/n\).

On \([2M,3M]\) the odd squarefree count is at least \(M/18-O(\sqrt M)\).
Indeed the odd count is \(M/2+O(1)\), and discarding multiples of \(m^2\) for \(3\le m\le\sqrt{3M}\) costs at most \(M(1/9+1/3)+O(\sqrt M)\) by the integral tail bound.
At each surviving index the distance is \(M/n\in[1/3,1/2]\), unchanged by adding integral \(k_n\).
For \(v=x+Jk\), the inner harmonic sum in the bound for \(Kv\) is at most \((3M/j)(j/(2M))=3/2\).
Consequently \(M\ll\sum_{2M\le n\le3M}|(Kv)_n|\le(3/2)\sqrt{3M}\|v\|_2\) for all large \(M\).

Conversely nearest-integer correction to \(-Kx\) vanishes beyond \(2M\).
In (9) applied to \(Kx+k\), the weighted square sum through \(M\) is \(O(M)\).
On \(2^jM<n\le2^{j+1}M\) the error is at most \(2^{-j}\) and the weight sum is \(O(2^jM)\).
This gives \(O(M)\) in squared norm since \(J(Kx+k)=v\).
Thus (11) gives order \(M^{1/2}=(M^2)^{1/4}\) in norm, or order \(M\) in squared distance.
It establishes no lower bound for the first absolute moment or determinant, no orbit realization and no necessity of the logarithmic losses.

I checked the comparison with [v25 (14)](../../claims/Yin_C_G0917_v25.md#dyadic) by taking its two polynomials to be \(A^aX,B^aY\).
Their measure sum is \(6a\mu\), their quotient has integral formal \(a\)-th root \((A/B)G(-z)/G(z)\), and the maximal base survives.
The lower bound is uniform over both products for \(L_a=\min(\log a,\log(1/(6a\mu)))\) sufficiently large.
It gives \(\mathcal D_a(P)/a\gg L_a^{1/4}/(\log L_a)^3\), diverging when \(a\to\infty\) and \(a\mu\to0\).
The \(L\) in (3) is a different parameter.
The range \(a\mu\le1\) alone does not ensure the lower bound's threshold or bounded \(R\).
The sufficient upper estimate in v25 asks for \(m(D_{A,B})=O(a)\) on a subsequence of every hypothetical shrinking family for some dyadic \(a\to\infty\) with \(a\mu\to0\).
No such uniform estimate or unrestricted Lehmer conclusion follows here.

### Sources and limits of reliance

I found no unresolved necessary source or attribution issue at this scope.
I used the recorded source inspections of [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) for natural logarithms and Haar probability, and [Hay59, Part I, §1.2, (1.2), printed pp. 1–4](../literature/Hay59/Yin_U001.md#hay59-u001) for the centered real mean.
Removing the initial monomial leaves a polynomial nonzero at the center and changes no boundary modulus.
Circle zeros are logarithmically integrable and contribute zero to the Jensen sum.
Neither the height wording in Den09 nor the defective general display in the electronic Hay59 text is used.
The [MP10 matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) at prime two and exponent \(t+1\) and the [PS24 v1 root test](../../claims/Yin_C_G0858_v4.md#root-test) with witness one identify the locally checked arithmetic in v22.
I did not re-audit the original source proofs.

After direct inspection I compared [R1522](Yin_R_G1522_v1.md#finding) for the dyadic root and determinant and [R1544](Yin_R_G1544_v1.md#finding) for the lower-bound comparison.
The current v22 file and the first 35,016 bytes of v25 match the respective SHA-256 values recorded in R1544.
I rely on the [reviewed v25 lower bound](../../claims/Yin_C_G0917_v25.md#decision-integral-determinant) only for context and checked its application here, without repeating its finite interpolation and disk arguments.
No lower bound enters the upper estimates.
I also compared the pertinent parts of [R1483](Yin_R_G1483_v1.md#finding), [R1484](Yin_R_G1484_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1473](Yin_R_G1473_v1.md#finding), the [first](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) and [second](Yin_R_G0562_v1434.md#finding) discriminant checks and [R1180](Yin_R_G1180_v1.md#finding).
The singleton objection in R1484 concerns a converse outside the formulas used here.
This is a mathematical review of the fixed text, with no proof-assistant verification or coverage of subsequent versions.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v32 statement](../../claims/Yin_C_G0917_v32.md#statement) | All assumptions, determinant and infimum, (1)–(3), uniformity, products and limits of sharpness. |
| [Finding](#finding) | [v32 coordinates](../../claims/Yin_C_G0917_v32.md#coordinates) | Full proof of (4)–(6) and (2), formal and boundary logarithms, integrality, support, all ratios and exact constants. |
| [Finding](#finding) | [v32 layer](../../claims/Yin_C_G0917_v32.md#layer) | All three lists and all valuations in (7), separate rounding and the independent integrality argument. |
| [Finding](#finding) | [v32 energy](../../claims/Yin_C_G0917_v32.md#energy) | Full proof of (8) at both powers for arbitrary cutoff, pair comparisons and discriminants. |
| [Finding](#finding) | [v32 summation](../../claims/Yin_C_G0917_v32.md#rounding) | (9)–(10), weighted divisor estimates, both cutoffs, infinite tail and both conclusions of (3). |
| [Finding](#finding) | [v32 sharpness](../../claims/Yin_C_G0917_v32.md#sharpness) | Lattice normalization, both inequalities in (11), power of energy and the remaining dyadic question. |
| [Finding](#finding) | [v22 hypotheses](../../claims/Yin_C_G0917_v22.md#statement) | Conjugates, all-power degree assumption, constant-one convention and rotation at minus one. |
| [Finding](#finding) | [v22 power](../../claims/Yin_C_G0917_v22.md#power) | Dyadic congruence, integral root, orientation of (5) and survival at maximal modulus. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and multiplication of exponents only. |
| [Finding](#finding) | [v22 determinant](../../claims/Yin_C_G0917_v22.md#criterion) | Independent products, sign and nonvanishing only. |
| [Finding](#finding) | [v25 lower bound](../../claims/Yin_C_G0917_v25.md#statement) | Hypotheses, root order, measure sum and separate size restriction of (2) for comparison. |
| [Finding](#finding) | [v25 dyadic application](../../claims/Yin_C_G0917_v25.md#dyadic) | Application of (14), uniformity and quantifiers of the missing upper bound only. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence (3) at two and reversal only. |
| [Finding](#finding) | [Matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) | MP10, Theorem 1.1(ii), p. 184, for the integral companion matrix. |
| [Finding](#finding) | [Root test](../../claims/Yin_C_G0858_v4.md#root-test) | PS24 v1, Theorem 1.1 and Proposition 1.2, pp. 1–2, dyadic witness one and local extraction. |
| [Finding](#finding) | [Divisor operators](../../claims/Yin_C_G0909_v7.md#coefficients) | Signed reflection, inverse weights, positive Fourier coefficients and real norm only. |
| [Finding](#finding) | [Exterior data](../../claims/Yin_C_G0909_v8.md#test) | Reflected differences and rounding convention in (1) only. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Factorization, constant boundary modulus and circle logarithms only. |
| [Finding](#finding) | [Binomial coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite ratio inversion, signs and (2) at positive frequencies. |
| [Finding](#finding) | [Maximum identity](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) for the two corrected polynomials only. |
| [Finding](#finding) | [Discriminant method](../../claims/Yin_C_G0345_v108.md#phases) | Reflected distance comparison and ordered-pair expansion in (3). |
| [Finding](#finding) | [Powered energy](../../claims/Yin_C_G0901_v320.md#center) | Full reflected list and smoothing before any deletion or special measure bound. |
| [Finding](#finding) | [Quadratic distance](../../claims/Yin_C_G0912_v8.md#dilation) | Signed finite logarithm lattice and distance convention only. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, Haar probability and total polynomial measure. |
| [Finding](#finding) | [Centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Jensen signs, multiplicities, circle zeros and removal of the initial monomial. |
