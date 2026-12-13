---
author: Yin
---

# Independent whole-proof review of the first energy crossing in C0917 v104

<a id="finding"></a>
## Finding on the exterior list and the reflected traces

**I recommend acceptance of [C0917 v104](../../claims/Yin_C_G0917_v104.md#statement) at its stated scope.**
I found no mathematical gap, erroneous constant or unresolved necessary input in (1)–(7) or the accompanying consequences.
This finding covers the statement, definitions and all five argument sections of the fixed candidate.
It makes no assessment or adoption decision.

At 2026-12-13T07:14 UTC I completed the mathematical inspection as an independent Codex reviewer for Yin, the human record author.
I took no part in development or repair and received no proposer discussion, defense or earlier verdict on this candidate.
I formed my findings from the fixed text, applicable rules, dependency arguments and source evidence before consulting the project review findings on those inputs.
The reviewed file was `mathematics/claims/Yin_C_G0917_v104.md`, lines 1–262, 12,606 bytes, SHA-256 `70D7787A04965DE54A5934F2D5042C97AC7EB1B5328ABD7184794BBFE6396605`.

### Weights, norms and the multiplier (lines 10–121)

The bound \(|w_j|\le1\) applies separately to each label, including repetitions, and \(\delta\) charges every label even if its weight vanishes.
The sum of weights at a distinct base can exceed one in modulus.
Conjugation with the same real weights makes \(r_n\) real.
Survival requires a nonzero combined weight at just one distinct base, even if the weights sum to zero over the entire list.
For \(h=\lfloor T\rfloor\ge1\), \(B_T=(h/T)B_h\), and \(\sqrt{A_H}\) is the maximum of the weighted prefix seminorms, including the norm at \(H\).
These facts justify all real cutoffs and triangle inequalities.

Write \(\alpha_j=1/\gamma_j\), \(M_S=\sum_{j\in S}u_j\) and \(\partial=z\,d/dz\).
The factor \(D_j=-\gamma_j(z-\alpha_j)/(1-\bar\alpha_j z)\) has constant one and circle modulus \(e^{u_j}\).
On the circle the logarithmic derivative is a Poisson kernel, and orthogonality also gives the coefficient sum
\[
 \frac{\partial D_j}{D_j}=\frac{1-|\alpha_j|^2}{|z-\alpha_j|^2},
 \qquad
 \sum_{a\ge1}|d_a|^2=e^{2M_S}-1\le(e^2-1)\delta .
\]
The first formula follows from \((1-\bar\alpha_j z)(z-\alpha_j)=z|z-\alpha_j|^2\), and integration of the geometric series gives mass one.
For the second, the poles of \(D\) are outside the closed disk, so termwise orthogonality is valid and removes precisely \(|d_0|^2=1\).
Convexity on \([0,1]\) gives the displayed constant.

The Taylor expansion of \(-\partial D_j/D_j\) at zero has coefficient \(\gamma_j^n-\bar\gamma_j^{-n}\) at \(n>0\) and zero constant.
The unsigned product \(D\) cancels each simple interior pole before the boundary coefficient is taken, including at a repeated base with arbitrary signs.
Truncating the derivative at \(m\) leaves the coefficient of degree \(m\) of the product unchanged.
Dividing by \(m\) and integrating the absolute boundary value costs at most
\[
 e^{M_S}\sum_{j\in S}|w_j|/m\le e\delta,
\]
since \(mu_j\ge1\) on \(S\).
This uses the factor calculation of [v95](../../claims/Yin_C_G0917_v95.md#cutoff), without invoking its occupied-index theorem or imposing its main-list sign or power condition.

For \(mu_j<1\), modulating the probability with coefficients \(e^{-v|n|}\) by \(z^{\pm m}\) and multiplying the sum by \(e^{mv}\) gives \(e^{nv}+e^{-nv}\) for \(0\le n\le m\), including equality at the endpoint.
At \(v=0\) one may take the point mass at one.
Rotating the measure by \(\bar\gamma_j/|\gamma_j|\) supplies \((\gamma_j/|\gamma_j|)^n\) with the convention \(z^{-n}\).
Integration in \(v\) costs at most \(2|w_j|(e^{mu_j}-1)/m\le2e|w_j|u_j\).
This verifies the shallow part of v95 (3) for the actual weights.
With \(a=m-n\), the multiplier paired with \(z^{-m}d\sigma\) is exactly \(\sum_{a=0}^{m-1}(1-a/m)d_a z^a\).
Expanding \(m^{-1}|\sum_{j=0}^{m-1}z^j|^2\) gives the weights \(1-|a|/m\) for \(|a|<m\) and integral one.
Convolution therefore costs at most \(e^{M_S}\) in supremum norm, and the shallow coefficient costs at most \(2e^2\delta\).

Isolating the diagonal and using Cauchy–Schwarz on the other coefficients proves (4) in the explicit form
\[
 |r_m|\le (e+2e^2)\delta+
 \sqrt{(e^2-1)\delta}\left(\sum_{n<m}(n/m)^2|r_n|^2\right)^{1/2}.
\]
This covers \(m=1\), either empty sublist, and equality \(mu_j=1\) on the retained side.

### First crossing (lines 37–61 and 123–138)

At \(\alpha=1/\gamma\) the residue of \(-\sum_j w_j\partial D_j/D_j\) is \(-\alpha\sum_{\gamma_j=\gamma}w_j\).
The reflected poles lie outside the disk.
Thus the rational germ \(\sum n r_n z^n\) has a genuine interior pole, impossible if \(B_m(r)\) is bounded since \(|r_m|^2\le B_m(r)\).
If all combined weights vanished, \(r\) would vanish identically.
No uniform lower bound on a surviving weight is needed.

At \(2\le m\le H\), the sum in (4) is at most \((m-1)B_{m-1}(r)/m<K\).
At one it is zero.
Putting \(C_*=e+2e^2+\sqrt{e^2-1}\), we have \(\delta\le\sqrt{\delta K}=\delta^{\eta/2}\), hence
\[
 \max_{n\le H}|r_n|\le C_*\delta^{\eta/2},\qquad
 K\le B_H(r)=A_H(r)\le K+C_*^2\delta^\eta,\qquad
 H\ge C_*^{-2}\delta^{-1}.
\]
The earlier contribution to \(B_H\) is less than \(K\), also when it is empty.
The last inequality uses \(\sum_{n\le H}n/H=(H+1)/2\le H\).
Minimality suffices throughout, with no monotonicity assumption and no upper bound on the time of crossing.

### The integer estimate used at every scale (lines 143–152)

For \(A_H(r-Je)\le K\), put \(y=Je\) on the prefix.
For every \(1\le T\le H\),
\[
 \sqrt{B_T(y)}\le \sqrt K+\sqrt{K+C_*^2\delta^\eta}.
\]
The zero extension of \(e\) in [v88 (1)](../../claims/Yin_C_G0917_v88.md#statement) leaves these entries of \(y\) unchanged because each divisor index is at most the output index.
Its \(B_T\) is exactly \(B_T(y)\).
The estimate is \(O_\varepsilon(B_T(1+B_T)^\varepsilon)\) for the absolute sum of the signed integers in \((T/2,T]\).
Since \(K>1\), this proves (5) with \(\varepsilon=\eta/8\), independently of \(H\), the number of labels and all coefficient sizes.
Control only at \(H\) would allow a loss of \(H/T\) in the energy bound at \(T\), so this argument for (3) uses the entire prefix maximum.

I checked the following steps of v88 leading to (1), including the uniformity needed when \(H\) is arbitrarily large.

* In [the harmonic estimate](../../claims/Yin_C_G0917_v88.md#harmonic), partial summation of the modulus-one prime count with error \(O(x/\log^3 x)\) gives a reciprocal sum \(\log\log x+c+O((\log x)^{-2})\).
  The interval from \(\sqrt B\) to \(B^{3/4}\) thus has limiting mass \(\log(3/2)\), and at most \(Y\) extra exclusions cost \(Y/\sqrt B\) for \(B\ge Y^8\).
  The inverse product on the extra primes costs \(O(1)\).
  For \(D=|D_1|>B^{1/4}/2\) the term at one in the small sum suffices.
  For \(1\le D\le B^{1/4}/2\), removing excluded prime powers and squares gives harmonic mass \(\gg\log B/(\log(2Y)+\log(2+D))\).
  Deleting a tested prime \(p\) preserves the earlier history and multiplies the weight by \(p\).
  Its conditional inclusion probability is at most \(1/(p+1)\).
  Below the cap, congruence preserves the minimum absolute residue, and above it omission alone contributes at least \((1-1/p)(p+1)^2/4\ge p^2/4\).
  The terminal cap is covered either by distinct products with the large primes or by \(B^{-1/8}D_m^2>B^{7/8}/4\).
  This gives (5) of v88, including the linear dependence on \(D\) since \(\log(2+D)\ll D\) for \(D\ge1\).
  The zero case is immediate.
* For [the cyclic calculation](../../claims/Yin_C_G0917_v88.md#cyclic), removing the smooth divisors leaves the rough convolution \(z\).
  Differences of \(W_a\) are integers satisfying the required prime congruences since the extra terms at \(ap\) carry a factor \(p\).
  For order \(k\) the subgroup indicator has coefficient \(\mathbf1_{k\mid m}/m\).
  When \((a,k)=1\), reducing \(a/(kl)=s/m\) has inverse \(l=am/(ks)\), giving \(w_a(k)=(a/k)z_{aN/k}\).
  Removing the part of \(a\) supported on the primes of \(k\) costs \(k/\varphi(k)\) in reciprocal weight.
  Together with the \(\varphi(k)\) characters this leaves precisely the weight \(a'/k\) in (8).
* In [conditioning](../../claims/Yin_C_G0917_v88.md#conditioning), the initial independent-copy difference \(W_1(X)-W_1(X')\) is an integer, so its absolute value is bounded by its square.
  Replacing the prime-power coordinates above \(P\) gives the preceding conditional law when the original point is conditioned through \(P^2\).
  Under the unconditioned law the squared difference averages to twice the variance from orders containing a prime above \(P\), by character orthogonality.
  The conditioning cost \(O(\log P)\) divided by \(\log(P^\alpha)\) is bounded for fixed \(\alpha\).
  The large strips are disjoint and the small weights sum to \(O(1)\).
  This gives (6) with no loss in the number of thresholds.
* In [the row bound](../../claims/Yin_C_G0917_v88.md#rows) only \(b=1\) is needed.
  Conjugating by square roots of the index gives the majorant \(1/\sqrt l\) for smooth multipliers.
  At each rough part the transpose is multiplication by \(V_1\) followed by orthogonal projection, since the retained monomials have \(u=dl\).
  Hölder costs \(s^{1/(2s_0)}\) on \(s\) output parts.
  The centered independent logarithms are bounded by \(O(p^{-1/2})\), so the exponential moment gives log cost \(O(s_0(1+\log\log(3Y)))\).
  The stated choice of \(s_0\ge2\) makes the combined factor, including \(\log(2Y)\) and squaring the row bound, \(O_\rho(s^\rho)\) for every fixed \(\rho>0\) when \(Y\asymp(2+s)^2\).
* For [simultaneous tests](../../claims/Yin_C_G0917_v88.md#simultaneous) take \(\alpha=1/2\) and \(Y\) sufficiently large as above.
  The \(s\) occupied targets are at most the terminal index and at most \(\binom{s}{2}\) extra primes separate their smooth parts.
  Reduced fractions give distinct outputs within a target, all in the prefix since \(a\le\sqrt k\).
  Different targets retain distinct smooth parts and multiplication by \(N/H\) gives the required output weight \(aN/(kH)\).
  For terminal energy \(C\) and octave mass \(W\), integrality and (9)–(10) give \(s\le W\ll_\rho Cs^\rho+\sqrt C\,s^{(1+\rho)/2}\).
  For \(s>0\) either term gives \(s^{1-\rho}\ll_\rho C\), hence \(W\ll_\rho C^{1/(1-\rho)}\).
  Taking \(0<\rho<1\) with \(\rho/(1-\rho)\le\varepsilon\) suffices for both small and large \(C\).
  Empty support costs zero.
  For real \(T\), the octave lies in the terminal octave of \(h=\lfloor T\rfloor\), whose normalized energy is at most \(2B_T\).

### Correlation and the infimum (lines 154–183)

In the \(B_H\) inner product a column at \(i\) pairs with \(r\) with modulus at most \((i/H)\lfloor H/i\rfloor\max_{n\le H}|r_n|\).
Its squared norm is \((i/H)\sum_{l\le H/i}1/l\), at most \(2^{-j}(1+(j+1)\log 2)\) in octave \(j\).
There are at most \(J_0=\lceil4\log_2 K\rceil\) early octaves in the ordering from \(H\) downwards.
For the rest the column triangle inequality and (5) cost
\[
 O_\eta\!\left(K^{1+\varepsilon}2^{-J_0/2}\sqrt{1+J_0}\right)
   =O_\eta\!\left(K^{-1+\varepsilon}\sqrt{1+\log K}\right)
\]
in norm, including an empty remainder.
Pairing these columns by Cauchy–Schwarz and the earlier ones individually gives
\[
 \frac{|\langle r,y\rangle_H|}{K}
 \ll_\eta (1+\log K)\delta^{\eta/2-(1-\eta)\varepsilon}
          +K^{-3/2+\varepsilon}\sqrt{1+\log K}=o_\eta(1).
\]
Here \(\eta/2-(1-\eta)\varepsilon=\eta(3+\eta)/8>0\).
There is no factor depending on \(\log H\).
Expansion with cross term \(-2\Re\langle r,y\rangle_H\) proves (3) uniformly.
It gives \(A_H(r-y)\ge B_H(r-y)\ge K-o_\eta(K)\) on the tested lists, while every other list already exceeds \(K\).
The zero list gives the upper bound \(K+O(\delta^\eta)\) directly, whether or not it satisfies the hypothesis of (3).
Thus the infimum requires no minimizer, sign restriction, a priori size bound or interchange of pointwise limits and infima.

### Integral germs, corrections and octaves (lines 185–229)

Each polynomial has constant term one, so its exterior depth is the sum of \(\log^+|\gamma|\) over all factors \(1-\gamma z\), with no leading factor left over.
Conjugation preserves each polynomial list and its real exponent.
Zero exponents contribute nothing to the logarithm but their depths still count.
The identity [v96 (5)](../../claims/Yin_C_G0917_v96.md#boundary) is used only factor by factor.
Taking \(X=Y=1\) removes the main pair.
Zero weights are harmless in this identity, and cyclotomic factors may be taken separately with signs \(+1,-1\).

For \(|\gamma|>1\) one has \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on the circle.
For \(|\gamma|=1\), the identity
\[
 |1-\lambda\gamma z|^2=(1-\lambda)^2+\lambda|1-\gamma z|^2
\]
gives an integrable logarithmic majorant for \(1/2\le\lambda<1\), so radial passage is valid.
For \(n>0\) the log modulus has coefficient \(-(\gamma^\flat)^n/(2n)\), whereas the formal negative log gives \(+\gamma^n/n\).
Taking real weights and summing yields \(x_n+r_n=-[z^n]\log(ZA/B)\).
The boundary calculation needs no continuous choice of fractional powers there.

The assumed integral germ remains integral under multiplication and unit division.
After removing the first \(j-1\) binomial powers the negative of the coefficient at \(j\) uniquely determines the next integer exponent.
Each formal degree uses finitely many factors, and taking the negative logarithm gives exactly \(Je\).
Conversely, from the original exponents \(e^*_j\), a prescribed vector through \(H\) is obtained by the finite product of \((1-z^j)^{e_j-e_j^*}\).
Factoring by exact root orders with \(1-z\) at order one and separating positive and negative powers gives allowed \(A,B\), including empty products.
These factors change neither exterior data nor \(H\).
Thus the attainable prefixes are exactly \(x=Je-r\), and invariance under overall sign proves (6).
Realizing the zero Euler prefix may require a correction.

For a maximizing integer \(m\), on \((m2^{-j-1},m2^{-j}]\) the weight \(n/m\) is at most \(2^{-j}\).
The nonempty intervals have upper endpoints at least one, and summing costs at most two.
This gives the claimed \(1/2-o_\eta(1)\) factor for some interval for each correction.
The argument does not specify a common interval across corrections or require a terminal maximizer.
Indeed, adjoining the polynomial \((1-z)^q\) with exponent one to the input leaves the crossing unchanged and adds \(q/n\) to the uncorrected \(x_n\).
For \(m\ge2\) the coefficient of \(q^2\) in \(B_m\) is \(m^{-1}\sum_{n\le m}1/n\le3/4\), against one at \(m=1\).
At any fixed input with \(H>1\) a sufficiently large integer \(q\) therefore moves the maximum to one.

### Full powers and what remains open (lines 231–262)

With \(M\) the integral companion matrix of the monic minimum, \(F_j=\det(I-zM^j)\) has constant term one, integral coefficients and all powered conjugates with multiplicities.
Thus \(m(F_j)=j\mu\) and \((\beta^j)^\flat=(\beta^\flat)^j\).
For \(F_1\) this gives \(\delta=\mu\), \(x_n=s_n/n\) and \(r_n=(t_n-s_n)/n\).
The asymptotic conclusion in this case requires \(\mu\to0\).

For \(a=2^k\), \(k\ge1\), [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) uses \(p=2,\ m=a\).
The matrix congruence with exponent parameter \(k+1\), followed by reversal, gives \(F_{2a}\equiv F_a\bmod 2^{k+1}\).
One can check the digit gain directly from \(F_j(z)F_j(-z)=F_{2j}(z^2)\).
Off-diagonal terms pair with a factor two and diagonal terms are signed squares, so the first step fixes the coefficients modulo two and each subsequent step improves positive congruence depth by one.

Division gives \(F_a/F_{2a}=1+2aD\) with \(D\in z\mathbb Z[[z]]\).
For \(l\ge1\),
\[
 (2a)^l\binom{1/a}{l}=\frac{2^l\prod_{i=0}^{l-1}(1-ia)}{l!},
 \qquad v_2\left((2a)^l\binom{1/a}{l}\right)=l-v_2(l!)\ge1.
\]
At odd primes the coefficient recursion divides by the unit \(a\).
The unique formal root over \(\mathbb Q\) with constant one is therefore integral and so is its inverse, the orientation in [v90](../../claims/Yin_C_G0917_v90.md#orbit).
This is the witness-one case of the root test and holds also for fixed \(k\).

The two weights are \(+1/a,-1/a\) on \(F_{2a},F_a\), respectively.
The unsigned depth is \(3a\mu\), while the signed weighted sum of depths is \((2a\mu-a\mu)/a=\mu>0\).
Thus some combined exterior weight survives even with collisions.
The formal coefficient is \((t_{2an}-t_{an})/(an)\) and the reflected coefficient is \((s_{2an}-s_{an})/(an)\).
Subtracting gives the stated \(r_n\), and inserting the formula for \(x_n\) in \(B_m(x)\) gives precisely \(1/(a^2m)\) times the sum with denominator \(n\) in (7).
There is no parity projection or degree-preservation requirement.

The conclusions are uniform for each fixed \(0<\eta<1\) as the total depth tends to zero.
The interpolation and tail conditions of v90 (18) serve only for comparison.
A fixed positive window for \(a\mu\) gives no such divergence from (7).
For a later \(L\ge m\), positivity alone gives only \(B_m(x)\le(L/m)B_L(x)\), with a potentially unbounded loss.
The result is a necessary lower bound on hypothetical shrinking inputs.
It provides neither their existence nor an upper bound contradicting it, and supplies no completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted disjunction](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and prior evidence

I found adequate identification and support for the inputs used here.
I used the recorded primary-source inspections at their statement and formula scope and checked their applicability and the local calculations above.
I did not conduct new whole-source proof audits, a priority search or proof-assistant verification.

* I accept the probability normalization and one-variable root formula in [Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001), including integrable boundary zeros.
  The center value is one and the circle radius is one.
  No normalized height or assertion about general bounded measurable functions is used.
* [GMR18 v2, §7, (7.2)–(7.4), p. 14](../literature/GMR18/Yin_U001.md#gmr18-u001) gives the boundary derivative for zeros strictly inside the disk.
  The constant multiplier leaves the logarithmic derivative unchanged.
  [ABR01, pp. 12–15, (1.15)–(1.16) and Proposition 1.20](../literature/ABR01/readme.md#selected-poisson-attribution) gives the positive disk kernel and unit mass.
  The [Fejér identity in Smy08 v2, §4](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems) uses upper index \(m-1\) here.
  The finite expansion, analytic coefficient orthogonality and convolution estimate were checked directly.
* For v88 I accept [Ked07, Spring 2007, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus and residue one, error exponent three and auxiliary parameter one, and [Wil74, Theorem 1, p. 356](../literature/Wil74/Yin_U001.md#prime-product) at modulus one.
  Only asymptotic constants are required.
  The local exponential estimate is [Hoe63, p. 22, (4.12)–(4.16)](../literature/Hoe63/Yin_U001.md#independent-sum) at width \(2h\), giving exponent \(t^2h^2/2\).
  The torus comparison in v88 supplies no additional matrix theorem.
* [Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../claims/Yin_C_G0345_v206.md#congruence) applies to the integral companion matrix.
  [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) and [R1497](Yin_R_G1497_v1.md#finding) identify Pomerat and Straub, arXiv:2406.12010v1, Theorem 1.1 and Proposition 1.2, pp. 1–2.
  The local calculations verify the required congruence and extraction independently of the general results.

After forming my findings I compared the relevant arguments and bindings of [R1636](Yin_R_G1636_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding), [R1649](Yin_R_G1649_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1638](Yin_R_G1638_v1.md#finding).
The pre-assessment bodies of v96 and v25 match their reviewed digests.
I reproduced the other reviewed digests in memory by omitting the two added attributions in v88 at lines 84 and 276, restoring the old links in v95 at lines 84 and 340, and removing the explicit window qualification in v90 at line 518, respectively.
The current v95 link at line 84 reaches [v29 (12)](../../claims/Yin_C_G0917_v29.md#endpoint), and the v90 qualification concerns a separate conclusion.
These differences preserve the inputs checked here.
I also compared [R1548](Yin_R_G1548_v1.md#finding), [R1626](Yin_R_G1626_v1.md#finding) and [R1522](Yin_R_G1522_v1.md#finding) on the derivative, boundary passage and integral root.
I found no cycle or reliance on an unresolved stronger assertion.
The prior reviews cover their own inputs only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v104 statement](../../claims/Yin_C_G0917_v104.md#statement) | Entire candidate, (1)–(7), every hypothesis, uniformity, comparisons, applications and limits. |
| [Finding](#finding) | [v104 definitions](../../claims/Yin_C_G0917_v104.md#scale) | Occurrence weights, survival, unsigned depth, real cutoffs, first crossing, lattice and conditional expansion. |
| [Finding](#finding) | [v104 multiplier](../../claims/Yin_C_G0917_v104.md#multiplier) | All of (4), analytic continuation after multiplication, endpoints, Poisson interpolation, Fejér weights and absolute constants. |
| [Finding](#finding) | [v104 crossing](../../claims/Yin_C_G0917_v104.md#threshold) | Residues, existence, uniform maximum, overshoot, equality of energies and growth of the first index. |
| [Finding](#finding) | [v104 correlation](../../claims/Yin_C_G0917_v104.md#orthogonality) | Every prefix in (5), column estimates, split, errors, (3) and both bounds for the full infimum in (2). |
| [Finding](#finding) | [v104 integral germs](../../claims/Yin_C_G0917_v104.md#application) | Reflection, Euler integrality, both directions of the correction correspondence, (6) and the octave consequence. |
| [Finding](#finding) | [v104 full powers](../../claims/Yin_C_G0917_v104.md#dyadic) | Ordinary and dyadic traces, integral root, surviving weight, (7), scale conditions and remaining question. |
| [Finding](#finding) | [v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Distinction between the two lists and applicability to real weights of modulus at most one per occurrence. |
| [Finding](#finding) | [v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | Additional-list part of (3), constant-one product and derivative cancellation only. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | (8), normalization and the single-factor derivative on the circle. |
| [Finding](#finding) | [v29 endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | Modulation in (12), phase convention and variation per occurrence. |
| [Finding](#finding) | [v29 spacing](../../claims/Yin_C_G0917_v29.md#spacing) | First identity in (17) and supremum estimate for the Fejér mean. |
| [Finding](#finding) | [v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Divisor transform, zero extension, normalized energy and real octaves. |
| [Finding](#finding) | [v88 statement](../../claims/Yin_C_G0917_v88.md#statement) | (1) for unrestricted signed integral prefixes and each fixed positive exponent. |
| [Finding](#finding) | [v88 harmonic estimate](../../claims/Yin_C_G0917_v88.md#harmonic) | Proof of (5), both size regimes, harmonic mass, congruences and caps. |
| [Finding](#finding) | [v88 cyclic calculation](../../claims/Yin_C_G0917_v88.md#cyclic) | Rough convolution, integral differences, reduced fractions and character counts in (6)–(8). |
| [Finding](#finding) | [v88 conditioning](../../claims/Yin_C_G0917_v88.md#conditioning) | Coupling, conditional variance, disjoint strips and proof of (6) at the needed exponent. |
| [Finding](#finding) | [v88 rows](../../claims/Yin_C_G0917_v88.md#rows) | (9) for the first majorant, orthogonal projection, exponential moment and optimized loss. |
| [Finding](#finding) | [v88 simultaneous tests](../../claims/Yin_C_G0917_v88.md#simultaneous) | Separation, weighted (10), absorption and real cutoffs through the proof of (1). |
| [Finding](#finding) | [C0909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Divisor operators on a prefix. |
| [Finding](#finding) | [v96 boundary](../../claims/Yin_C_G0917_v96.md#boundary) | (5) with trivial main pair, arbitrary real weights and separate cyclotomic factors. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#outer) | Radial passage at unit-circle zeros. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Recursion, uniqueness and finite binomial changes of coordinates. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Cyclotomic factorization and positive Fourier coefficients in (2). |
| [Finding](#finding) | [v25 mixed powers](../../claims/Yin_C_G0917_v25.md#mixed) | (16) and the integral root immediately following it for the prime two and full lists. |
| [Finding](#finding) | [v90 orbit](../../claims/Yin_C_G0917_v90.md#orbit) | Inversion, signs and full-list conventions through (18), with the octave hypothesis for comparison only. |
| [Finding](#finding) | [v22 dyadic quotient](../../claims/Yin_C_G0917_v22.md#power) | Root calculation modulo twice the dyadic order. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | (3) at two, prior to any degree assumption. |
| [Finding](#finding) | [C0904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Gain of one digit on squaring the full list. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Characteristic polynomial congruence at the prime two and reversal. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one, sufficiency for dyadic orders and integrality at the other primes. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and one-variable root normalization. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary zeros. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Boundary logarithmic derivative with multiplicities. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson kernel and mass one. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems) | Finite Fejér identity only. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus-one prime count and partial summation for v88. |
| [Finding](#finding) | [Wil74](../literature/Wil74/Yin_U001.md#prime-product) | Modulus-one prime product in v88. |
| [Finding](#finding) | [Hoe63](../literature/Hoe63/Yin_U001.md#independent-sum) | Symmetric exponential moment in the proof of the row estimate. |
