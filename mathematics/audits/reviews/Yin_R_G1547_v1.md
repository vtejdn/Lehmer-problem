---
author: Yin
---

# Rational comparison for a logarithmic derivative on successive ranges of orders

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T22:37 UTC I found (1)–(15) and the final integral range in [G0917 v27](../../claims/Yin_C_G0917_v27.md#statement) valid at their stated scope.
I recommend acceptance of the complete argument with absolute constants in (2) and (4).
I found no unresolved proof or source obligation at this scope.
This finding makes no adoption or Task decision.

Yin is the record author.
I reviewed as a separate Codex agent with no role in proof development or repair.
I received the fixed candidate and the requested checks without proposer discussion, defense or an earlier verdict on it.
I checked the argument and the premises it needs and formed my findings before consulting the prior project reviews of those premises.
Line numbers refer to the 19,311-byte working file with SHA-256 `1CB39CBE01C6604AFF377EC4DB0548246F14D2AB4A76F56DD9C65987E6D0ED5B`.

### Statement, conventions and endpoints (lines 7–71)

The hypotheses force a nonconstant quotient since a constant would be one.
For \(P=z^u(c+\cdots)\), \(c\ne0\), [centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) applied after removing \(z^u\) gives, for \(s\ge0\),
\[
 m_s(P)=\log|c|-us+\sum_{\substack{P(\alpha)=0\\0<|\alpha|<1}}(-\log|\alpha|-s)_+ ,
\]
counting roots with multiplicity.
This uses the [total logarithmic measure](../literature/Den09/Yin_U001.md#mahler-measure) with probability arclength.
Roots on the integration circle give integrable logarithms and zero Jensen weight at that radius.
Even at simultaneous zeros the log maximum is integrable since it is bounded below by either log modulus and above by a finite constant.
Thus \(h\ge\max(m_s(X),m_s(Y))\ge0\), and the three zero sums at \(s=0\) give \(M+Z_D\).
An integral \(D\) has \(|c|\ge1\).
For \(D=c z^u\) with \(0<|c|<1\), \(Z_D=0\) even though \(m(D)<0\).

If \(u=\operatorname{ord}_0D\), then \(F=uc z^u+O(z^{u+1})\) for the corresponding \(c\).
Consequently \(d(k)=0\) exactly for \(k<u\), and the only constant admissible in (1) is zero.
The Taylor polynomial gives \(d(k)\le k\), so the feasible degrees have a minimum, which is nondecreasing by nesting of the approximation conditions.
The right endpoint \(J=n_{j+1}\) demands agreement through \(J-1\), including the constant.
Each minimum can be chosen independently over \(\mathbb C\).
The [shifted Hankel comparison](../../claims/Yin_C_G0858_v4.md#hankel) uses coefficientwise congruence modulo \(p^s\) over local integers and rank over \(\mathbb Q_p\).
No such condition enters (1).

For (3) use the zero-constant logarithms of units.
The factor \(\exp(a_n\log(1-z^n))\) begins with \(1-a_nz^n\) through degree \(n\), so division by earlier factors gives existence and uniqueness over \(\mathbb C\).
This needs no global single-valued binomial power.
The [quadratic estimate](../../claims/Yin_C_G0917_v24.md#statement) provides the comparison for integral exponents only.
Its integrality restriction is absent from the area calculation below.

### Center, substitution and local area (lines 73–129)

In a regular chart, \(\Delta\big(\tfrac12\log(1+|R|^2)\big)=2|R'|^2/(1+|R|^2)^2\).
The reciprocal chart gives the same density at a pole.
Removing each common power from the pair adds the smaller order as an atom for the log Euclidean norm under \(\Delta/(2\pi)\).
The exponential parametrizes the punctured disk once per period and its Jacobian is included in \(R^\#\).
Thus the Euclidean log mean exceeds its central value \(\tfrac12\log2\) by the area and atom integral with weight \((v-s)_+\), as in [v24, (3)](../../claims/Yin_C_G0917_v24.md#area).
The maximum is at most the norm, and common atoms cost at most \(M\), giving (5).

Under \(z\mapsto z^l\) the means at \(s/l\) recover the original means by periodicity and the initial coefficient of \(D\) is unchanged.
Uniform convergence to the constant pair on \(|z|\le e^{-1/4}\) makes the Euclidean mean there at most one above its central value.
Then \(v\le2(v-1/4)\) for \(v\ge1/2\) gives cost at most two.
One can also arrange \(s/l<1/16\) even for \(N=1\).
The chain rule gives \(lF(z^l)\), zero through \(l-1\).
Coprime polynomials stay coprime by substitution in a Bézout identity, so each transformed model has degree \(lD_j\), also for zero.
The new vanishing order is at least \(lJ\), sufficient at the shortened last endpoint \(lN+1\le l(N+1)\), even when the last start is \(lN\).
The added interval has degree zero, the old degree ratios persist and only the last log length can decrease.
No estimate depends on how large \(l\) is.

The two side lengths lie between \(a/65\) and \(a/64\), so the half diagonal is less than \(\rho=a/32\).
Each \(8E_C\) lies at depths between \(3a/4\) and \(9a/4\), with radius below \(\pi\).
This gives boundedly many dyadic choices at a point and the center spacing gives bounded overlap within each choice, including the periodic seam.

I checked Ahlfors [§21, (B₁), p. 181](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=25) and [§26, (b₁), pp. 188–189](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/5546-11511_2006_Article_BF02420945.pdf#page=33).
The diameter-one sphere gives exactly \(S_R\) and half the length \(L\) in [v20](../../claims/Yin_C_G0917_v20.md#ahlfors).
I also checked the finite disk hypotheses and counts in [Zhang v1, Definitions 1.2–1.3 and Theorem A](https://arxiv.org/pdf/2307.04623v1#page=2) and [Lin, Chen and Zhang v2, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/2305.13526v2#page=2).
The lifted disk is a Jordan domain and the nonconstant map extends meromorphically past its closure.
It is open and orientation preserving with branching, has finite fibers there by isolation and has finite spherical boundary length.
For \(0,1,\infty\), \(S(r)\le n+kL(r)\) with absolute \(k\), distinct interior preimages and multiplicities for area and length.
For radii from \(4\rho\) to \(6\rho\) one can use the count \(n\) in the open larger disk and \(L(r)^2\le8\pi^2rS'(r)\) by Cauchy–Schwarz.
If \(S(4\rho)>n\), integration of \(S'/(S-n)^2\) gives \(S(4\rho)-n\le8\pi^2k^2/\log(3/2)\).
This uses the permitted \(\eta=1/2\) in v20, (7).
After cancellation each preimage still forces a zero of \(X,D,Y\), respectively, inside \(8E_C\).
This proves (6) and charges \(\sum a q_C\ll M+Z_D\) globally, including the constant costs where \(q_C>0\).

When \(q_C=0\), the pair \((1,R)\) has two zero-free entries on \(3E_C\).
The harmonic normalization makes its log norm nonpositive and zero on the boundary.
Its negative is the Green potential with mass \(S_R(3E_C)=O(1)\).
For \(|w|\le\rho,\ |w'|<3\rho\) in centered coordinates the kernel numerator divided by \(3\rho\) is at most \(4\rho\), so the stated \(6\rho\) bound suffices.
Polar integration gives \(O(\rho^2)\) per source.
At a point of \(E_C\) the norm and hence one entry are bounded below absolutely.
The negative log modulus of that entry increases by at most a factor of \(2\cdot5\) from this point to \(2E_C\) by the two Poisson ratios on \(3E_C\).
The quotient in the resulting chart is bounded there, so Cauchy's estimate with margin \(\rho\) proves (7).

### Logarithmic derivative and comparison (lines 131–223)

Here \(8s\le a\le1/4\) in the substituted notation.
For \(T=X,Y\), factor \(T(e^{-s}\zeta)\) as in [G0147 v210](../../claims/Yin_C_G0147_v210.md#analytic).
For each \(1-\lambda\zeta\) with \(|\lambda|>1\) the disk factor is
\[
 \frac{1-\lambda\zeta}{|\lambda|(1-\zeta/\bar\lambda)}.
\]
It has boundary modulus one, so \(-\log|B(0)|=m_s(X)+m_s(Y)\le M\).
This works separately for each polynomial, including a constant, repeated or shared roots and unequal degrees.
The remaining logarithms have the Poisson representation up to constants, also for circle factors by the square-summable coefficients \(-\lambda^k/k\) when \(|\lambda|=1\).
The scaled quotient uses \(X\) above \(Y\), hence the sign \(B_X'B_Y-B_XB_Y'\) and the plus sign on \(Bg'\).
The factor \(\zeta\) implements \(z\,d/dz\) exactly.
This expression extends \(BF\) across every interior pole, without continuing a logarithm through a zero.

The boundary log ratio has absolute integral \(2h-m_s(X)-m_s(Y)\le2h\).
The derivative of the analytic Poisson kernel has modulus \(2/|\xi-\zeta|^2\) for \(|\xi|=1\).
Averaging at \(r_0=e^{s-a/4}\) gives \(\langle |g'|\rangle_{a/4}\le4h/(1-r_0^2)\) by the geometric series.
Since \(1-r_0\ge a/16\), Cauchy's estimate for both bounded disk factors gives \(\langle a|BF|\rangle_{a/4}\ll 1+h\).
Even if \(B\) vanishes on the averaging circle, Jensen gives \(\langle-\log|B|\rangle\le M\).
The almost everywhere bound by \(-\log|B|+\log(1+a|BF|)\) for \(\log^+(a|F|)\) proves (8) by concavity.

Write \(H=1+M+\log(2+h)\), so \(A=64H\).
Each slab costs \(O(1)\) in the constant terms of (6).
Those with \(a<8s\) have \(s/2\le a<8s\), at most four scales including every unassigned slab.
For fixed \(J\), \(J/A<1/a<J\) costs \(O(\log A)\).
The equalities \(a=8s\) and \(aJ=A\) are permitted in the comparison, and \(ad=1\) pays the full unit in (15).

The circle \(v=a/4\) is strictly inside the scaled disk.
The triple is analytic past this circle, including at a pole of \(F\), and \(\max(|Q|,a|P|)>0\) by reduction.
The majorant data can have integrable log singularities at boundary poles of \(QF\).
The analytic exponential \(O\) is zero-free in the open comparison disk and only almost everywhere boundary data are needed.
For each nonzero analytic entry, factoring its zeros gives Poisson domination of its log modulus, with equality for the harmonic part and the boundary-zero factors.
An identically zero entry requires no logarithm.
Thus division by \(O\) bounds all three moduli by one.
The normalized difference has norm at most two and vanishes to order at least \(J\), proving (9) by dividing by \((z/e^{-a/4})^J\) and taking increasing radii.
If \(G=F\), this difference is identically zero and the argument never takes its logarithm.

Write \(L(v)=\langle\log\max(|Q|,a|P|)\rangle_v\).
Reversing both to degree \(d\) expresses \(L(v)+dv\) as the corresponding circular mean at radius \(e^v\), increasing weakly by subharmonicity.
Thus \(L(a/4)-L(v)\le d(v-a/4)\le7ad/4\), including unequal degrees and \(P=0,Q=1\).
The mean defining \(\log|O|\) is at most \(L(a/4)\) plus (8), and Jensen again controls \(B\).
This gives (10) with \(W\ge0\), allowing infinite values at isolated zeros of \(B\).

There are at most \(2d\) roots of the nonzero polynomials \(P,Q\) with multiplicity, so overlap bounds the discarded cost by \(O(ad)\) per slab.
For \(ad<1\), integrating (10) gives \(\int W\,dv\,dx\ll aH\) there.
Each rectangle discarded for \(W\) contributes at least a constant times \(a^2(aJ/100)\) to that integral, giving (11) in units of summed \(a\).
On any rectangle left, \(4E_C\) lies in \(v>a/4>s\) and avoids the zeros of \(B,Q\) and of nonzero \(P\).
The larger entry selected at the witness point has negative log modulus \(W\) there.
This one entry stays nonzero and its nonnegative harmonic loss on \(C\) is at most \((5/3)^2aJ/100=aJ/36\).
Dividing (9) by the maximum of the two comparison moduli therefore leaves decay at least \((3/4-1/36)aJ=13aJ/18\), stronger than (12).
No separation of distinct poles or bound on the model coefficients enters this estimate.

### Variation and integration by parts (lines 225–288)

For \(G\ne0\), \(p=-z(P'/P-Q'/Q)\).
The two signs and the two sides of the circle give four kernel sums and a constant of modulus at most \(2d\), including roots at zero.
For an exterior node the identity is \(z/(z-c)=1-1/(1-z/c)\).
For either orientation a nonempty sum of \(k\) kernels has positive real part, value \(k\) at zero and a principal square root with argument bounded by \(\pi/4\).
The mean value property bounds the square-root mean by \(\sqrt{2k}\).
Since the total count is at most \(2d\), subadditivity gives (13).
At equal radii take nearby depths avoiding the finite exceptional list and use Fatou off finitely many angles.
This includes circles through poles or zeros of \(G\).

At a witness for \(a|p|>1\), the radius-\(\rho\) disk lies in \(2E_C\), with \(p\) holomorphic on \(4E_C\).
The sub-mean bound gives integral of \(|p|^{1/2}\) at least \(\pi a^{3/2}/1024\) on this disk.
Bounded overlap and (13) on an enlarged depth interval of length \(O(a)\) thus give discarded cost \(O(a^{-1/2}a\sqrt d)\).
On retained rectangles \(|p|\le a^{-1/2}|p|^{1/2}\) gives the same bound for its integral.

On retained neighborhoods the derivatives of \(\log|R|\) in \(v,x\) are \(-\Re F,\Im F\), since the complex derivatives along the axes are \(-F,-iF\) for a local logarithm.
Hence \(\nabla\Phi=q(-\Re F,\Im F)\) has length \(q|F|=R^\#\).
No smoothness of \(\Phi\) at excluded zeros or poles is used.
The direction field is single-valued and each directional derivative along an axis has norm at most \(|p|\).
Put \(E=q|F-G|\), \(\delta=e^{-aJ/2}\).
The projection onto \(V\) is at least \(q|G|-E\), giving \(R^\#\le V\cdot\nabla\Phi+2E\).
By (12) and \(q\le1/2\),
\[
 E\le\frac{2\delta}{1-2\delta}(1/a+R^\#).
\]
Since \(\delta\le e^{-32}<1/10\), the coefficient retained on the left is at least \(1/2\) before doubling, so (14) holds with \(C_1=10\) even for negative projection.
For \(G=0\) use (12) with \(V=0\) and omit the \(p\) test.
A nonzero constant would have \(p=0\) but cannot match the prescribed constant term.

For each fixed \(j\), the conditions \(1/J<a\le1/n_j\), \(8s\le a\le1/4\), \(aJ\ge A\) and \(ad<1\) select consecutive dyadic scales, possibly none.
By (7), \(v(R^\#)^2/\pi\ll R^\#\) with a single absolute constant on all retained rectangles.
The integration by parts in (14) is therefore unweighted.
The same \(\Phi V\) has opposite normal fluxes across each shared segment, including the periodic seam and neighboring slabs with different angular subdivisions after splitting the segments at all endpoints.
No matching is needed between different \(j\).
There are at most two end circles per band, of total length \(4\pi\), and all other exposed lengths are bounded by discarded perimeters already charged at \(O(a)\) each.
The factor \(|\Phi|\le\pi/2\) controls the flux, and \(|\operatorname{div} V|\le2|p|\) gives the claimed \(O(\sqrt{ad})\) interior cost per slab.
The error costs \(O(\delta)\) since the full slab area is \(2\pi a\).

### Summation, absorption and integral range (lines 290–348)

For each band \(\sum H/(aJ)\le2H/A\) and \(\sum e^{-aJ/2}\le\sum_{k\ge0}e^{-2^k A/2}\).
Thus each is \(O(1)\), absorbed with the end circles in \(O(r\log A)\).
The cost \(ad\) for \(ad<1\) is at most \(\sqrt{ad}\), and each \(ad\ge1\) in the double sum pays one.
Together with the global zero cost this proves (15).
For interval \(j\) the inner sum is at most \(\sqrt{D_j/n_j}/(1-2^{-1/2})\).
It vanishes if \(J/n_j<A\), explaining the gain for close orders in this part of the estimate.
Otherwise there are at most \(1+\log_2(J/n_j)\ll\log(J/n_j)\) scales.
The double sum is therefore \(O(\mathcal B)\) for the original partition by the degree ratios and shortened endpoint, and \(r+1\le2r\).

For (4), uniqueness places the transformed support exactly at \(ln\) for the original occupied \(n\), with unchanged exponents.
Even an original first index one leaves room for the zero model before \(l\).
Logarithmic differentiation by \(z\,d/dz\) preserves the precision modulo \(z^J\) and gives the displayed negative sum.
Multiplying once by each occupied denominator through the current start clears it, with numerator and denominator degrees at most the sum of those orders.
Cancellation can only help.
Each dyadic \(a\) occurs for at most one \(j\), with \(a\le1/n\) for each participating \(n\).
Subadditivity therefore charges at most \(1/(1-2^{-1/2})\) per occupied order in (15), also for adjacent orders.
With no occupied order the sum is zero and there is one interval.
For example \(Y=1,\ X=1+c z^{N+1}\) with \(c\ne0\) admits degree zero throughout.
For \(Y=1,\ X=1-e z^N\) the sole occupied order is \(N\), the exact model is \(-Ne z^N/(1-e z^N)\), and its poles lie on the circle of radius \(e^{-s}\).
These tests also cover both possibilities at \(N=1\).

For \(T=r\) or \(1+t\), the only remaining height on the right is bounded by an absolute multiple \(K T\log A\) after all interval costs have been combined.
Since \(2+h\le(2+T)(1+h/T)\),
\[
 \log A\le\log64+\log(2+M+\log(2+T))+\log(1+\log(1+h/T)).
\]
With \(x=h/T\ge0\), the last term is at most \(\log(1+x)\le\epsilon x+O_\epsilon(1)\).
Taking \(K\epsilon\le1/2\) absorbs at most half the height.
The remaining linear cost fits the positive logarithmic factor, also after replacing \(3+t\) by \(2+t\) inside the inner logarithm.
The implied constants in (2) and (4) are independent of coefficient size, gaps, degrees, pole separation and the substitution.

In the integer case the [Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) preserves integrality under division by each unit, and raising to \(b\ge1\) multiplies the exponents by \(b\), preserving support.
Write \(L_b=\log(2+\log(2+b))>1\).
Then \(t\le b/L_b\le b\), and for \(M\le M_0\) the last term of (4) is \(O_{M_0}((1+b/L_b)L_b)=O_{M_0}(b)\) since \(L_b\ll b\).
For \(b=1\) the threshold permits only \(t=0\).
Using \(Z_D\le m(D)\) gives the asserted uniform bound for \(h_{1/N}/b\) with constants depending only on the two fixed bounds.
As \(b\to\infty\), \(b/L_b\) exceeds the order \(\sqrt b\) afforded by the quadratic term of v24.
This comparison is conditional on the difference bound and imposes no relation between \(N\) and \(b\).
It supplies neither that bound nor either alternative of the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Evidence and limits

I accept the covering inequality at the statement, metric and disk application scope checked above.
For the Mahler and Jensen conventions I used the recorded inspections of Den09 v1, §1 and Hay59, Part I, §1.2, (1.2), including the latter's boundary qualification.
For the disk potential I used the [kernel calculation](../../claims/Yin_C_G0345_v904.md#area) with the recorded Cherry–Eremenko v2, §3 normalization and the [disk Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution).
I did not re-audit the original external proofs or perform proof-assistant verification.

After the independent checks I compared the relevant arguments and bindings in [R1543](Yin_R_G1543_v1.md#finding), [R1514](Yin_R_G1514_v1.md#finding), [R1503](Yin_R_G1503_v1.md#finding), [R1526](Yin_R_G1526_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1477](Yin_R_G1477_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding) and the comparison scope in [R1497](Yin_R_G1497_v1.md#finding).
The reflection and kernel arguments are used only at the elementary interfaces below.
No small-measure, arithmetic, moment rationality or Hankel theorem enters the complex estimate.
This review covers the fixed v27 argument only and gives no finding on later versions, novelty or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v27.md#statement) | All hypotheses, definitions, (1)–(4), minima, comparisons and uniform quantifiers. |
| [Finding](#finding) | [Area](../../claims/Yin_C_G0917_v27.md#area) | (5)–(7), center, substitution, partitions, disk geometry, counting and derivative bound. |
| [Finding](#finding) | [Mean](../../claims/Yin_C_G0917_v27.md#logarithm) | (8), scaling, reflection, poles, boundary logs and uniform constants. |
| [Finding](#finding) | [Slab comparison](../../claims/Yin_C_G0917_v27.md#normalized) | (9)–(12), full slab choices, normalization, reversal, exceptional costs and decay. |
| [Finding](#finding) | [Direction](../../claims/Yin_C_G0917_v27.md#direction) | (13)–(14), equal radii, variation, absorption, zero model and flux across neighboring slabs. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G0917_v27.md#sum) | (15), both sums, endpoints, return from substitution and absorption proving (2) and (4). |
| [Finding](#finding) | [Integral range](../../claims/Yin_C_G0917_v27.md#range) | Exponent scaling, full stated threshold, uniformity in \(N\) and the remaining difference hypothesis. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm and probability normalization in one variable. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicities, circle roots and first coefficient after monomial removal. |
| [Finding](#finding) | [Radial convention](../../claims/Yin_C_G0917_v24.md#statement) | Definitions and comparison with (1) for integral exponents. |
| [Finding](#finding) | [Single pair](../../claims/Yin_C_G0917_v24.md#area) | (2)–(3), common zeros, power change and bound at large depths without integrality. |
| [Finding](#finding) | [Spherical area](../../claims/Yin_C_G0917_v20.md#ahlfors) | (6)–(7), Ahlfors hypothesis match, normalization and integrated three-value bound. |
| [Finding](#finding) | [Harmonic normalization](../../claims/Yin_C_G0917_v20.md#local) | Harmonic division and Green integral applied to a zero-free pair. |
| [Finding](#finding) | [Center](../../claims/Yin_C_G0917_v20.md#center) | (13), exponential pullback and Jensen weights for one pair. |
| [Finding](#finding) | [Green potential](../../claims/Yin_C_G0345_v904.md#area) | Disk kernel, Riesz normalization and Poisson ratios only. |
| [Finding](#finding) | [Disk Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Kernel mass, positivity and reproduction for continuous harmonic boundary data. |
| [Finding](#finding) | [Reflected factors](../../claims/Yin_C_G0147_v210.md#analytic) | Factorwise Poisson representation and analytic logarithmic derivative with the changed sign and normalization. |
| [Finding](#finding) | [Individual reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Factor identity for arbitrary complex coefficients without the matching assumption. |
| [Finding](#finding) | [Circle logarithm](../../claims/Yin_C_G0147_v130.md#coordinates) | Square-integrable radial limit for linear factors. |
| [Finding](#finding) | [Cauchy kernels](../../claims/Yin_C_G0147_v201.md#transform) | Reflection, signs and positive-real-part square-root bound only. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, uniqueness and powers. |
| [Finding](#finding) | [Hankel convention](../../claims/Yin_C_G0858_v4.md#hankel) | Definition of local approximation for comparison only. |
