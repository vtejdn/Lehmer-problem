---
author: Yin
---

# Independent whole-proof review of the reciprocal Perron example in G0917 v165

## Finding

At 2026-12-13T13:03 UTC, I found **no mathematical gap** in the [fixed statement and proof](../../claims/Yin_C_G0917_v165.md#statement), SHA-256 `181F91FF71186D53F806AAC23279BA37BBC88FFA0E6E76C57DB098A2948933AE`.
The finding supports adoption of v165 at exactly \(n=32\), including its use of the digit-height estimate.
For every section through \(s\ge32\) there is a field embedding sending \(x_s\) to \(r_s\), yet their limits \(x,\omega\) cannot be conjugate because \(P(x)=0\) and \(P(\omega)\ne0\).
The example satisfies neither the Salem signature nor the small-measure hypothesis discussed below.
This review makes no adoption or Task decision.

I was a separate Codex reviewer for Yin, outside proof development, with no proposer discussion or defense.
I checked the candidate and the necessary proofs in v162–164 directly, formed my findings before reading previous project reviews and used exact integer and rational calculations to check the certificates.
I then compared [R1758](Yin_R_G1758_v1.md#finding) and [R1759](Yin_R_G1759_v1.md#finding) with these checks.
Their SHA-256 values match the respective v162 and v163 texts through the last proof line before the appended assessments.
I checked the required parts of v164 directly at SHA-256 `574C1049F3B110AF3ADFE83F3A429DE4D12667A032D3D36416B8C67F35A2D50D` without relying on a separate verdict.
The verification below concerns the arguments used at 32, including the first section and repeated sections.
It does not require the other dynamical degrees, the hypothetical Salem specialization of v164 or a proof of any conjecture on irreducibility of sections.

### Trace, irreducibility and degree

Expanding the recurrence independently gave
\[
 L_{12}-1-t=t^{12}-12t^{10}+54t^8-112t^6+105t^4-36t^2-t+1.
\]
Division by \(t-1\) gives precisely (3), with no remainder.
Multiplication by \(z^{11}\) clears all negative powers of \(Q(z+z^{-1})\) and gives both extreme coefficients one.
The coefficient of \(z\) in \(P\) is one by comparing degree one in \((1-z+z^2)P=N\), so no substitution \(z\mapsto z^j\) with \(j\ge2\) is possible.

Reduction gives the six terms of degrees 6 through 11 and constant \(-1\).
I independently checked all eleven strings by successive multiplications by \(t\) through exponent \(177147\).
For a remainder vector \(v_0,\ldots,v_{10}\), shift up one place with zero fill, add the old \(v_{10}\) at index zero and subtract it at indices 6 through 10, all modulo three.
Reading at \(3^j\) gives exactly the displayed rows, ending at \(t\).
Cubing the preceding remainder triples the exponents in characteristic three and gives the same next power after reduction.
The evaluations at \(0,1,-1\) are all \(2\) modulo three.
For any root, the eleventh Frobenius iterate fixes it, so its least period divides 11 and cannot be one.
Every factor over the prime field having this root must contain all eleven distinct iterates.
This proves irreducibility without assuming the quotient ring is a field in the remainder calculation.
A rational factorization of monic \(Q\) would give monic integer factors retaining their degrees modulo three, which is impossible.

I get \(Q(0)=-1\) and \(2^{11}Q(1/2)=14287\).
For every root \(t_0\) of \(Q\) the embedding of \(\mathbb Q(t_0)\) obtained by sending it to the intervening real root takes \(t_0^2-4\) to a negative number.
Thus the quadratic is irreducible even when the chosen \(t_0\) itself is nonreal.
Since \(t_0=z+z^{-1}\in\mathbb Q(z)\), the tower degree is 22, proving irreducibility of \(P\).
Its constant term and reciprocity give the unit and inverse assertions.

### Real root, degree interval and strict dominance

Evaluating the signed monomials over the common denominator \(10^{4l}\) and flooring after scaling by \(10^6\) gives \((84,5280,-1104)\) and \((-1021,5658,-739)\) in row order.
The quadratic divisor is positive for real arguments.
The signs locate \(x\), and monotonicity of the two trinomials gives \(\theta_{31}<x<\theta_{32}\).
Inversion gives the strict interior of the degree-32 interval, well below the golden ratio.
The trace derivative formula follows by differentiating \(2\cosh(12v)\) against \(2\cosh v\).
The series gives \(\sinh(12v)\ge12\sinh v\), so the trace difference increases from \(-1\) at 2.
On the positive real axis \(t\) decreases to 2 and increases thereafter, giving just the reciprocal pair and \(P<0\) on \((x,1)\).

For \(r\ge\beta>1\) this same increase yields \(b\ge1+a\), with equality only at \(\beta\).
The two trigonometric equations are \(b\cos(12\theta)=1+a\cos\theta\) and \(B\sin(12\theta)=A\sin\theta\), with \(b,B>0\).
The quadratic in \(y\) has leading coefficient \((a/b)^2-(A/B)^2>0\) by strict increase of \(\tanh\).
Its value at \(1\) exceeds that at \(-1\) by \(4a/b^2\) and is at most one.
The identity forces \(y=1\) and \(r=\beta\), ruling out ties including a negative real tie.

### The first disk at 32

In this section I use the notation of v162 at \(n=32\).
For \(0<\theta<\pi/3\), \(\rho\ge1\) is excluded by \(|1-z|<\rho\).
For \(0<\rho<1\), the logarithmic radial derivative of \(\rho^{32}/|1-z|\) exceeds \(32-1/2\) by \(\Re(z/(1-z))>-1/2\).
The ratio crosses one continuously and strictly, so the phase \(32\theta-\arg(1-z)\) crosses \(2\pi\) between the two angles in (4).
The principal logarithm is valid since \(\Re(1-z)>0\).
The difference quotient of the logarithmic map along any segment in the left half-plane has positive real part by the same derivative bound.
This gives uniqueness for \(2\pi i\), the only possible positive multiple through angle \(2\pi/32\).

For each degree \(l\) and \(U=A_0+iB_0\) I computed \(\sum_j L_j U^j(10^6)^{l-j}\) by Gaussian integer powers and divided its squared norm by \(10^{12l}\).
In (6) the pair after step \(j\) represents \(10^{6(l-j)}\sum_{k=j}^l L_k v^{k-j}\), so the recurrence computes the same norm after scaling.
For \(G_{32},G'_{32}\) at \(v_1\) the scaled floors are \(3,350\).
The radius \(10^{-5}\) disk has slopes between \(0.156\) and \(0.162\), hence arguments in (4) by the stated arctangent bounds, and modulus below \(0.9453\).
The constant and Taylor remainder are bounded together by \(3\cdot10^{-6}+528\cdot10^{-10}<5\cdot10^{-5}\), below the linear modulus.
Rouché thus isolates \(w\).
Consequently \(b=|w|^{31}<0.17485\), and v162 (5) gives \(\Re(w/(1-w))>1.444\) using \(0.175\) in its denominator and numerator bounds.

The exponential series to degree eight with the stated geometric tail gives \(0.5347<c<0.535\) by comparison with \(1.7071<1+1/\sqrt2<1.7072\).
Since \(\sin\arg w>3/32\), the closed disk is above the real axis.
There \(|z|^{31}\le b(1+c/32)^{31}<0.29260\).
For v162 (7), rotating by \(e^{-it}\) gives frequencies \(j-1\), and the telescoping cosine bound gives the loss \(D_{32}\Delta\).
Summing \((j-1)^2c^j/j!\) from \(j=1\) bounds \(D_{32}\) by \(0.28249132\), while \(E>1.69941\).
The tail begins no earlier than 63 with gaps at least 31.
In (8) the denominator is positive and the factor from the numerator is at most \(\exp(-(63/32)c\Delta/J^2)\).
Rational substitution gives \((63/32)c/J^2>1.018\) and \(B_{32}<0.70311\).
The affine lower bound exceeds \(0.699+0.5347/32\) at zero and \(0.133\) at two, both above the corresponding values of \(0.704e^{-\Delta}\).
Convexity proves strict domination throughout.
The normalized trinomial's linear modulus is at least \(c\), exceeding \(e^c-1-c\).
Rouché therefore counts one zero with multiplicity first for \(G_{32}\), then for every allowed section and series.
Uniform convergence on the closed disk and exclusion of boundary zeros imply convergence to its unique interior zero.

For the additional simplicity needed in v164, \(q=|z|^{31}\le0.2928<e^{-1}\) makes \(t|z|^t\) decreasing for \(t\ge31\) at nonzero \(z\).
The bounds for \(H,zH'\) follow by summing \(q^j,31j q^j\), respectively.
The decreasing expression \((1-q)(1-2q)-q\) is still \(0.00026368\) at the endpoint.
Thus \(1+H\ne0\) and \(|zH'/(1+H)|<31\), making the real part of \(zf'(z)/(1-z)\) at a zero greater than \(32-1/2-31=1/2\).

### Separation, exterior roots and measure

The same direct power calculation gives both rows for \(N,N'\) and \(10^{12}|v|^2\), respectively
\[
 (4273708750262,4972,893506060121),\qquad (138,22803,1148938432178).
\]
The radius of \(\mathcal D_{32}\) is below \(0.535\cdot0.9453/32=0.015804234375\).
Allowing for the center error still gives distance below \(0.016\) from \(v_1\).
Along the entire segment from \(v_1\) the modulus is below one, so \(|N'|\le60\) gives \(|N|>2.06-0.96=1.10\) on the closed disk.
This excludes \(P\) even at the boundary.

Squaring the endpoints verifies \(1.071<|v_2|<1.079\), giving the claimed annulus for its nonreal disk.
The floors give \(|N(v_2)|^2<139\cdot10^{-12}\) and \(|N'(v_2)|^2\ge2280.3\).
The four second derivative coefficients sum in modulus to 950, so the remainder on the circle is at most \(475(1.08)^{22}10^{-10}<2.59\cdot10^{-7}\).
Together with the constant term this is strictly below \(47\cdot10^{-5}\).
Rouché gives one simple exterior root there.
It survives division since the quadratic roots have modulus one.
Its conjugate and \(\beta\) are distinct additional roots of the same irreducible polynomial.
These three factors alone give \(M(P)>1.07^2/0.9228>1.2406>1.23\) in the total convention.
No exhaustive exterior count or exact measure is required.

### Greedy digits, sections and the height estimate

With \(T_0=1\) the binary floor rule gives (4) of v164 by telescoping, since \(0\le T_i<1\) for \(i>0\).
A terminating word would give a polynomial \(D\) divisible by \(P\) at \(x\), impossible since \(D(\beta)\le1-\beta<0\).
After digit one the first \(j>1\) with \(x^j\le1-x\) is 32 by the two strict signs.
Two later ones separated by \(l\) require \(x+x^{l+1}<1\) by the proper shift bound \(T_{i-1}<1\), hence \(l\ge31\).
In particular \(k_s\) always exists.
Every section has at least two ones, so \(D_s(1)\le-1\) and \(D_s'\le-1\) on \([0,1]\).
The positive tail at \(x\) gives
\[
 0<x_s-x\le D_s(x)\le x^{k_s}/(1-x).
\]
Thus \(x<x_s<1\), \(x_s\to x\) and \(-P(x_s)>0\).
At \(s=32\) we have \(D_s=-G_{32}\), and repeated sections cause no problem since the degree is the last retained exponent.

The additional greedy checks in v164 are consistent with this use.
A proper shift starts at a smaller remainder and differs lexicographically downwards, because equal successive digits multiply the remainder difference by \(\beta>1\).
Truncation preserves strictness by the retained last one.
If any positive shift value at \(x_s\) were at least one, choosing the last maximizing index would give \(V_i-1<x_s^l(V_i-1)\) at the first mismatch, impossible for \(V_i\ge1\).
Thus the padded word obeys the floor rule at \(\gamma_s\).
Also \(D_s(x)\ge x^{k_s}\), the derivatives are uniformly bounded on \([x,x_s]\) for large \(s\) by the geometric derivative series, and \(P'(x)\ne0\).
These give \(-P(x_s)\asymp_\beta x^{k_s}\), eventually below one.
The first greedy index in v164 (7) is \(k_s+O_\beta(1)\), since the denominator \(\log\gamma_s=\log\beta+O_\beta(x^{k_s})\) and \(k_sx^{k_s}\to0\).

For \(S_s=-D_s=CH\) in v163 the monic integral factors have constant terms of modulus one.
Reciprocity of the minimal factor \(C\) would give a second positive root, and a unit-circle root would make \(C,C^*\) share a root and force that reciprocity up to sign.
For \(W=\pm CH^*\) normalized at one, \(WW^*=S_sS_s^*\) fixes the endpoint product and squared coefficient sum.
Evaluation at one then gives zero sum of the nonnegative interior integers \(w_j^2-w_j\).
The sign \(w_0=1\) is excluded by \(W(x_s)=0\).
Lag one forces exponent one and excludes adjacent positive exponents.
For each lag 2 through 30 the lag itself cannot be an exponent by its smaller distance to one, so the zero correlation excludes that distance as well.
Hence for \(d=\deg S_s\ge32\) and \(q=|r_s|^{31}\),
\[
 |W^*(r_s)-1|\le q/(1-q)+|r_s|^d\le q/(1-q)+q<0.707.
\]
Thus \(H(r_s)\ne0\) and evaluation of \(\mathbb Q[X]/(C)\) at \(r_s\) gives the claimed embedding for every section.
The disk argument and separation now give (2) without taking a limit of embeddings.

I checked both directions of v164 (3) for this model.
Isolation of zeros on \(|z|\le|\omega|\) gives the minimum \(R\).
Equality in the triangle bound on \(|z|\le x\) forces \(z=x\) by the linear digit, so \(x<R\le|\omega|<1\).
There is no need to identify the minimizing zero \(\xi\) with \(\omega\).
Simplicity up to \(R\) allows a disk about \(\xi\) in \(|z|<\rho<1\) with \(D(z)/(z-\xi)\) bounded away from zero.
The tail bound \(\rho^{k_s}/(1-\rho)\) gives a unique nearby section zero \(\xi_s=\xi+O(\rho^{k_s})\) by Rouché and evaluation there.
The strict radial bound persists, so v163 supplies an embedding to \(\xi_s\) for large \(s\).
Eventual periodicity gives a rational expression with denominator \(1-z^p\), nonzero at both arguments.
Conjugating this expression yields the height lower bound
\[
 (1-|\xi_s|)|P(\xi_s)|\,|\xi_s|^{-u}.
\]
The prefactor tends to a positive number.
For fixed integer \(B\ge0\), \((k_s+B)\rho^{k_s}\to0\) makes the exponential factor comparable to \(R^{-u}\) uniformly for \(1\le u\le k_s+B\).
For arbitrary \(u_s\to\infty\) the lower bound still diverges since eventually \(|\xi_s|<\rho\).

For the upper bound common zeros through radius \(R\) are removable in \(P/D\), and the remaining poles there are simple and on that circle.
Subtracting the finitely many principal parts leaves a function holomorphic on a slightly larger closed disk.
Cauchy's estimate there and the geometric series for each pole give (10).
The difference \(P/D_s-P/D=-(P/D)(D_s-D)/D_s\) starts no earlier than \(k_s\).
Below \(k_s+B\) its coefficients are uniformly bounded, since the two other series contribute only indices below \(B\), with coefficients of \(1/D_s\) bounded by the ordered composition count at positive indices and one at zero.
For \(B=0\) there is no correction.
The integral truncation \(A_{s,u}\) therefore has coefficient absolute sum \(O_{\beta,B}(R^{-u})\).
The polynomial \(-P+D_sA_{s,u}\) starts at or after \(u\) and represents the required value with this height bound.
Adding \(z^uD_s\) when necessary enforces a nonzero digit at \(u\) at cost at most one.
The truncation works for existence at every delay, so integer heights have a minimum.
This proves the stated uniform range and excludes bounded digits at any diverging first index, even along a subsequence.
In particular the delayed greedy expansions of the residual cannot be eventually periodic for large \(s\).

### Source checks and limits

I found no unresolved source premise for this use.
I checked the [disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) against [Sha23, Corollary 7.44](../../literature/pdf/Sha23.pdf#page=83), pp. 83–84, including the interpolation argument and the multiplicity convention of Theorem 7.43 on p. 81.
All comparisons above are strict on the circles with holomorphy on neighborhoods of the closed disks.
For v164 (10) I checked [Theorem 6.30](../../literature/pdf/Sha23.pdf#page=53), dividing the derivative bound at zero by the factorial.
I accept the argument principle and Cauchy integral formula without reviewing their underlying proofs.
For the algebra I checked [Hungerford, III.6.11 and III.6.13](../../literature/pdf/Hun74.pdf#page=188), pp. 162–163, for primitive products and irreducibility over the fraction field of \(\mathbb Z\), and [V.1.6 and V.1.8(ii)](../../literature/pdf/Hun74.pdf#page=260), pp. 234–235, for degrees and evaluation at roots of the same irreducible polynomial.
These standard inputs are accepted at statement and applicability level.

I checked [VG24, arXiv:2401.05843v1](../../literature/pdf/VG24--arxiv-v1.pdf#page=6), pp. 2, 4–7, 12, 15–16 and 18–25.
Definitions 2.2–2.3 agree with the interval and sign convention, and the forward digit conditions in Proposition 2.8 are proved directly here.
The first root and radius agree with (4.3) and Lemma 4.7.
Maximizing \((Y-1)/(Y(2Y-1))\) for \(Y=e^{\pi/a}\) gives \(Y=1+1/\sqrt2\) by the derivative numerator \(1-2(Y-1)^2\).
The [incorrect printed maximum](../literature/VG24/Yin_U001.md#radius) does not enter the disk proof.
I checked the reversal attribution in [DVG18, Lemma 4 and Proposition 6](https://arxiv.org/pdf/1902.09814v1#page=20), printed pp. 19–20.
The required common factor follows locally without identifying the entire nonreciprocal part in VG24, Theorem 4.10.

The passage from Corollary 4.9 to (4.33) uses more than convergence of section conjugates.
For the same eventually periodic representation of \(-P(x_s)\), a common digit bound \(m\) and first index \(u_s\to\infty\) would give
\[
 |P(r_s)|\le m|r_s|^{u_s}/(1-|r_s|)\longrightarrow0
\]
by the uniform disk bound, contradicting separation.
The embedding sends \(x_s\) to \(r_s\) and \(\gamma_s\) to \(1/r_s\).
Switching to \(-P(\gamma_s)\) only shifts indices by 22 by reciprocity.
The greedy delay and existence of a finite alphabet for each individual base do not give this joint control, consistent with the [source inspection](../literature/VG24/Yin_U001.md#vg24-u001).

The exterior pair excludes the [Salem signature](../literature/Smy08/Yin_U003.md#smy08-salem-number) of [Smy08, §8.1](../../literature/pdf/Smy08.pdf#page=14), printed p. 335, required for VG24, Theorem 1.1.
In [DVG21, arXiv:2012.15135v3, §3.2](https://arxiv.org/pdf/2012.15135#page=11), p. 11 imposes \(M(\beta)<1.176280\ldots\) and excludes proper power substitutions before Proposition 3.5 on p. 13.
Here the substitution condition holds but \(M(\beta)=M(P)>1.23\), regardless of the small size of \(\beta\).
These comparisons cover the indicated passages only.
The example leaves both restricted conclusions and the [unrestricted Lehmer question](../../tasks/Yin_T_G0001_v1.md#contract) undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v165.md#statement) | Entire stated model, (1)–(2), all cutoffs from 32, exterior pair, measure and scope of the counterexample. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G0917_v165.md#trace) | Identity (3), coefficient and composition tests, all Frobenius residues, both irreducibility steps and unit property. |
| [Finding](#finding) | [Base](../../claims/Yin_C_G0917_v165.md#base) | Both rational rows, exact dynamical degree, sign interval, real pair and strict dominance including equality cases. |
| [Finding](#finding) | [Disks](../../claims/Yin_C_G0917_v165.md#disks) | Both Gaussian integer rows, closed disk separation, exterior Rouché comparison, conjugation and total measure bound. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0917_v165.md#limit) | Entire deduction, embeddings, both limits, sign, height and delay obstruction, source comparisons and exclusions. |
| [Finding](#finding) | [v162 statement](../../claims/Yin_C_G0917_v162.md#statement) | First disk, admissible series and sections, bound (2), counts and convergence at 32. |
| [Finding](#finding) | [v162 branch](../../claims/Yin_C_G0917_v162.md#branch) | Identification of the upper root of least argument at 32. |
| [Finding](#finding) | [v162 bounds](../../claims/Yin_C_G0917_v162.md#bounds) | First center, isolating radius, (5) at 32 and recurrence (6) for the actual polynomials. |
| [Finding](#finding) | [v162 circle](../../claims/Yin_C_G0917_v162.md#circle) | Strict comparison (7)–(8), multiplicity and compactness argument at 32. |
| [Finding](#finding) | [v162 simplicity](../../claims/Yin_C_G0917_v162.md#simple) | All zeros through the indicated radial bound at 32 for the pole and approximation arguments. |
| [Finding](#finding) | [v163 statement](../../claims/Yin_C_G0917_v163.md#statement) | Criterion (1) at \(r_s\) and eventually at \(\xi_s\), including the trinomial when applicable. |
| [Finding](#finding) | [v163 reversal](../../claims/Yin_C_G0917_v163.md#flip) | Unit-circle exclusion and sign and coefficient restrictions for the actual finite sections. |
| [Finding](#finding) | [v163 lags](../../claims/Yin_C_G0917_v163.md#lags) | Lags 1 through 30, complementary factor exclusion and field embeddings. |
| [Finding](#finding) | [v163 disk consequence](../../claims/Yin_C_G0917_v163.md#limit) | First paragraph only, uniform numerical criterion at 32 with actual section degree. |
| [Finding](#finding) | [v164 statement](../../claims/Yin_C_G0917_v164.md#statement) | Conventions, hypotheses, minimum (1), representations (2), both sides of (3) and divergence at arbitrary growing delays for this base. |
| [Finding](#finding) | [v164 digits](../../claims/Yin_C_G0917_v164.md#digits) | Infinite greedy word of unity, gaps, existence of \(k_s\), section roots (4)–(6) and padded word. |
| [Finding](#finding) | [v164 delay](../../claims/Yin_C_G0917_v164.md#delay) | Greedy delay of the positive residual in this example, distinguished from the start of a periodic replacement. |
| [Finding](#finding) | [v164 lower bound](../../claims/Yin_C_G0917_v164.md#lower) | Existence and range of \(R\), (8)–(9), eventual periodicity and uniformity for fixed \(B\). |
| [Finding](#finding) | [v164 upper bound](../../claims/Yin_C_G0917_v164.md#upper) | Simple poles, (10)–(11), finite realization and forced leading digit through \(k_s+B\). |
| [Finding](#finding) | [Disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary comparison counting multiplicities for all disks used. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique exterior conjugate requirement. |
| [Finding](#finding) | [Total measure](../../tasks/Yin_T_G0002_v1.md#contract) | Product convention only. |
| [Finding](#finding) | [VG24 definitions](../../literature/pdf/VG24--arxiv-v1.pdf#page=6) | Degree interval, greedy expansion and sign of the series. |
| [Finding](#finding) | [VG24 comparison](../../literature/pdf/VG24--arxiv-v1.pdf#page=18) | Scope of Corollary 4.9 through (4.33) and of the asserted Salem bound. |
