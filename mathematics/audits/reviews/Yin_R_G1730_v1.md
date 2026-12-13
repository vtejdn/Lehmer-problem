---
author: Yin
---

# Independent review of the real exterior interpolation bound in G0917 v134

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [G0917 v134](../../claims/Yin_C_G0917_v134.md#statement) at its stated scope, including the upper endpoint of the range of \(j\).**
I found no mathematical gap or unresolved source premise in (1)–(11).
This is a review for Yin at 2026-12-13T11:00 UTC of the file with SHA-256 `43752F53AEDA60AF45AD8FC199AED490C5C4360AB9018FFA638170F599CEFD7C`.
I worked in a separate agent context outside proof development, with the fixed text, the review brief, local rules and necessary inputs, without proposer discussion.
I checked the argument and dependency premises directly, including the original GM26 statement, before comparing the source unit and earlier findings.
I derived the cancellation and the four-moment estimate without assuming v129.
This finding makes no adoption decision.

### Quantifiers, crossing and arithmetic data

Fix \(M_0>0\).
For every allowed list and \(j\), \(g\le G\le L_0^{-2}\), so \(2\log L_0\le L\le L_0\).
In particular all estimates as \(L\to\infty\) below apply even if \(j\) varies with the list.
The maximum is attained and positive, and \(\sum U_i=j\mu\) over exterior occurrences, including multiplicities.
The finite integrals defining \(A\) are smooth and pairing gives \(A'(t)>0\) for \(t>0\).
At \(Gt=L/4\) the upper bound \(2\mu G^2e^{Gt}\) is at most \(2M_0e^{-7L/4}=o(e^{-21L/16})\).
At \(Gt=4L_0\), integrating just the top occurrence on \([3G/4,G]\) gives at least
\[
  \frac9{64}\frac{G^3}{j}e^{3L_0}
       =\frac9{64}e^{2L_0-2L}\ge\frac9{64}.
\]
Thus \(t_0\) exists uniquely.
Applying the upper bound at equality gives \(T\ge 11L/16-\log(2\mu)\), proving all of (1), including \(T\asymp_\alpha L_0\) under \(\mu\le g^\alpha\).

Conjugation invariance makes both Euler lists real.
For the polynomial assertion the reversal \(D=\prod_i(1-\beta_i z)\) is integral with constant term one.
In the [v22 recursion](../../claims/Yin_C_G0917_v22.md#euler), removal of earlier factors leaves an integral series whose coefficient at \(m\) determines the exponent \(e_m\) of \(1-z^m\) as its negative.
Both signs of an integral exponent preserve integrality and only finitely many factors matter at each order.
Comparing coefficients of \(-zD'/D\) gives \(\sum_i\beta_i^k=\sum_{m\mid k}m e_m\), whence \(e_k=f_k\) by divisor inversion.
No irreducibility, degree preservation or reciprocal pairing is required.
For general lists integrality through the specified multiples and (2) are hypotheses.
The [v120 convention](../../claims/Yin_C_G0917_v120.md#statement) is exactly its reflected choice, with no transfer of its bounded exterior count or its density assertion.

### Continuous interpolation and signs

Interior and unit occurrences cancel identically.
For \(n=2rs\) with distinct primes avoiding \(2j\), every nonzero Möbius term has divisor \(dq\) with \(d\mid 2j\) and \(q\in\{1,r,s,rs\}\).
At \(q=1\) the exponent \((2j/d)rs\) has the parity of \(2j/d\).
Freezing this sign and integrating in (4) with its prefactor gives the signed difference of the two exponentials divided by \(jn\).
Thus the interpolation is real and smooth for continuous arguments without taking a real power of a negative base.
For \(q>1\) each difference in absolute value after normalization is bounded by \(2u_i e^{2T/q}/(dq)\) when \(n\le2t_0\), giving (5).

For derivative order \(k\ge2\) the paired integrand at \(v>0\) is \(2v^k\cosh(tv)\) or \(2v^k\sinh(tv)\) according to parity.
It is positive and increasing in \(t>0\).
Rescaling the limits by \(1/d\) gives \(d^{-k-1}\) times the corresponding derivative at \(t/d\).
The \(d=1\) signs are positive for every exterior occurrence, including negative bases, and the relative error is at most
\(\sum_{d\ge2}d^{-3}\le 1/8+\int_2^\infty x^{-3}\,dx=1/4\).
This gives both constants and the strict derivative signs in (6).
The argument uses the even leading exponent and does not infer positivity for an arbitrary signed sum at odd powers.

### Short intervals and the upper endpoint

In the two cases of the [rectangle construction](../../claims/Yin_C_G0917_v134.md#rectangle), respectively, the bounds in (7) are
\[
\begin{array}{c|cc}
 (a,b)& T Y_s/S\ \text{at most}&T Y_r/R\\ \hline
 (1/2,0.45)&L^{-1/2}e^{-9L/50}&2\sqrt L\,e^{-L/20}\\
 (5/8,0.36)&4L^{-1/2}e^{-L/200}&2\sqrt L\,e^{-3L/200}.
\end{array}
\]
Indeed \(R=T e^{(1-a)L}/(2\sqrt L)\), and the bounds on \(T\) for the middle column are \(e^{L/5}\) and \(4e^{L/2}\).
Equality at the split belongs to the first case.

I tested \(j=\lfloor e^{L_0}/L_0^2\rfloor\), where \(L=2\log L_0+o(1)\).
Here \(\log j\) can be of order \(L_0\), and subtracting a global count of forbidden primes from each individual interval need not give a positive estimate.
Uniformly up to this endpoint \(S/L_0\ge\sqrt L\).
In the first case \(R/L_0\ge\sqrt L/8\) by (1), and in the second \(R/L_0>e^{3L/40}/(2\sqrt L)\) by the split.
Thus \(D_*=\min(R,S)\) satisfies \(L_0/D_*=o(1)\) even at the smallest allowed \(L\).
In particular (5) on the proposed rectangle is \(O_{M_0}((1+\log(2j))e^{O(L_0/D_*)}/D_*)=o(1)\) by the harmonic sum.

I checked Guth and Maynard, *New large value estimates for Dirichlet polynomials*, arXiv:2405.20552v2, 7 April 2026, [Corollary 1.4, printed and PDF p. 3](../../literature/pdf/GM26--arxiv-v2.pdf#page=3).
The 52-page original matches the [edition record](../literature/GM26/readme.md#edition) and SHA-256 `915392cf7d0ecd108479814a9a1481e23423ef63415776471cec3975ae482cae`.
I accept this external theorem at statement and applicability depth.
I also read the derivation in [§13.2, pp. 50–52](../../literature/pdf/GM26--arxiv-v2.pdf#page=50) for context without auditing the source proof or its large-value and zero-density inputs.
For one given length \(X^{2/15+\epsilon}\le y\le X^{0.99}\) the exceptional count among **integer** \(x\in[X,2X]\) is \(O(X\exp(-(\log X)^{1/4}))\).
The count in \((x,x+y]\) elsewhere is \(y/\log x+O_\epsilon(y\exp(-(\log x)^{1/4}))\).
Since \(\log x=\log X+O(1)\), this gives \(y/(2\log X)\) as a lower bound eventually, as in [GM26 U001](../literature/GM26/Yin_U001.md#most-starts).
No exceptional set common to all lengths is required.

With \(\epsilon=1/30\) the lower exponent is \(1/6\).
For \(X=S\), \(\log X/L=a+o(1)\), and \(5/48<0.12<0.99/2\).
For \(X=R/2\), \(\log X=(1-a)L+\log T-\tfrac12\log L-\log4\).
The two ranges of \(\log X/L\), up to \(o(1)\), lie in \([1/2,7/10]\) and \([23/40,7/8]\).
Thus \(7/48<0.36\le b\le0.45<0.99/2\).
All margins are strict and \(\log X\asymp L\) in both applications.

At either scale the total number of incidences of starts with excluded primes is at most \((y+1)\log(2j)/\log X\), since every such prime exceeds \(X\).
A loss exceeding \(y/(4\log X)\) therefore affects at most \(4(1+1/y)\log(2j)=o(X)\) starts.
This estimate allows arbitrary concentration of the prime divisors of \(j\).
The surviving count is \(\gg y/L\), with \(\lfloor y\rfloor\) consecutive integers available.

For \(6S/5\le z\le9S/5\) the second unrounded start \(w=RS/z\) lies in \([5R/9,5R/6]\).
Both floors remain in the required ranges.
The first exceptional set removes \(o(S)\) length in \(z\), and the second removes at most \(o(R)\cdot O(S/R)=o(S)\) by \(|dz/dw|=RS/w^2\) on this range.
This includes the unit cells of the integer starts even when \(R/S\) is unbounded or tends to zero.
For a surviving choice, \(s=z+O(Y_s)\), \(r=w+O(Y_r)\) throughout the real rectangle, including rounding.
Hence
\[
 G|2rs-t_0|\ll T(Y_s/S+Y_r/R+Y_sY_r/(SR))=o(1).
\]
This proves (8), ensures every integer product \(2rs\) lies through \(M\) since \(T\to\infty\), and justifies the use of (5).
Since \(|A'|\le GA\), (6) gives \(F''(2rs)\asymp e^{-21L/16}\) on the whole continuous rectangle.

### Cancellation with a bilinear twist

Write \(I=|\mathcal I|\), \(J=|\mathcal J|\) and \(\nu=21/16\).
Cauchy–Schwarz removes the row factors at the cost of averaging the squared column sum over \(r\).
The diagonal costs \(1/J\), and each ordered off-diagonal pair costs at most \(J^{-2}\) times the absolute normalized row sum.
For \(s>s'\), \(P''=8(s^2F''(2rs)-(s')^2F''(2rs'))\) is independent of the twist.
Its lower bound follows from \(s^2-(s')^2\gg S\) and increasing \(F''\).
Its upper bound follows by dropping the subtracted term.
Also \(P'''=16(s^3F'''(2rs)-(s')^3F'''(2rs'))>0\) by (6).
The reverse order conjugates the row sum.

The dyadic levels are intervals, with \(O(L)\) levels between \(cS e^{-\nu L}\) and \(CS^2 e^{-\nu L}\), the latter \(O(L e^{-L/16})\).
On one level \(\lambda\le P''\le2\lambda\) of length \(V\), consecutive increments differ by the integral of \(P''(n+u+v)\) over the unit square when all three points belong to the interval.
Their spacing is at least \(\lambda\) and their range has length \(O(V\lambda)\).
Each of \(O(1+V\lambda)\) relevant integers accounts for \(O(\lambda^{-1/2})\) increments within \(\sqrt\lambda\).
The other increments split monotonically into at most \(O(1+V\lambda)\) pieces between consecutive integers.
On each, the reciprocal difference multiplier has supremum and variation \(O(\lambda^{-1/2})\), the latter by integrating the inverse squared distance to the integers.
Summation by parts and the bounded endpoint cost give \(O(V\sqrt\lambda+\lambda^{-1/2})\), also for a singleton.
This checks the estimate even when the increments cross many integers.

Summing lengths for the first term and counting levels for the second gives the normalized bound
\[
 O\left(\sqrt L\,e^{-(\nu/2-a)L}
       +L^{3/4} e^{-(b-(\nu-a)/2)L}\right).
\]
The two exponent margins are \((5/32,7/160)\) and \((1/32,13/800)\), respectively.
Including \(1/J\ll e^{-0.12L}\) and taking the square root permits \(\epsilon_0=1/200\) in (9) for all weights and real twists.

### Four moments and the contradiction

For distinct selected primes, \(n_{\mathcal Q}=(2,j)\) and \(2x_{n/d}/d=B_{n/d}/(rs)\).
Grouping the divisors \(b,br,bs,brs\) gives the signs \(+,-,-,+\) times \(\mu_{\rm M}(b)\) in (10).
For even \(j\) only \(b=1\) occurs, and all four indices have 2-adic valuation one and avoid every odd prime of \(j\).
For odd \(j\), including \(j=1\), both \(b=1,2\) occur, all indices are coprime to \(j\) and none is divisible by four.
They are positive and at most \(2rs\le M\).
Thus the same measure supplies all brackets.
By (2), \(Z-2y_{jn}\in\mathbb Z\), since \(n_{\mathcal Q}\mid2\).
Consequently \(2(f_{jn}-y_{jn})+Z\) is integral, and (4)–(5) give (11) with the stated plus sign and uniform real error.

Use only the Fourier expression on the rest of the rectangle.
For each \(b\) the four characters at \(t\) are the mixed twist of frequency \(-2t/b\), the corresponding row and column characters and a constant in \(r,s\).
The factors \(R/(2r)\) and \(S/s\) have modulus at most one.
Hence the total absolute weight \(W\) is at most \(16\|\sigma\|_{\rm TV}/(RS)=32\|\sigma\|_{\rm TV}/t_0\).
The class of tests in (9) is closed under products by adding frequencies and multiplying separate factors.
The exponential series therefore costs at most \(\sum_{k\ge0}(2\pi W)^k/k!=e^{2\pi W}\) using product measures.
Absolute convergence justifies all exchanges even where \(Z\) is complex.

Failure of the uniform (3) for fixed \(M_0\) gives a sequence with \(g\to0\) and \(\|\sigma\|_{\rm TV}/(t_0L)\to0\), hence \(W=o(L)\).
Absorbing the two prime indicators separately in (9) bounds the sum divided by \(IJ\) by \(O(e^{-L/200+o(L)})\).
The selected pairs have density \(\gg L^{-2}\) by (8).
On the distinct pairs the real part is \(1+o(1)\).
For a shared prime \(r=s\) the divisor splitting need not hold, but the same index checks apply to \(2r^2/b,2r/b,2r/b,2/b\).
Thus \(Z\) there is real and the loss is at most twice the diagonal density, which is bounded by \(1/\max(I,J)=o(L^{-2})\).
This gives the contradictory lower bound \(\gg L^{-2}\) and proves (3).

### Source completeness and limits

The [v18 calculation](../../claims/Yin_C_G0917_v18.md#curvature) identifies the second derivative estimate of Graham and Kolesnik, [GK91, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8).
I used the source inspections in [R1501](Yin_R_G1501_v1.md#finding) and [R1502](Yin_R_G1502_v1.md#finding) for attribution.
The present phase is real and smooth with curvature ratio at most two on each piece, and a half-open endpoint convention costs at most one term.
The direct proof above covers the larger increment range here.
For the Euler transform, [R1501](Yin_R_G1501_v1.md#finding) identifies [BGW21, §2.2, (2) and Lemma 2.6, pp. 6–8](https://arxiv.org/pdf/2007.04031v4#page=6) with input \(\sum_i\beta_i^k\) and generating series \(D\).
Both calculations are supplied locally.

The Euler and reflection checks agree with [R1522](Yin_R_G1522_v1.md#finding) and [R1709](Yin_R_G1709_v1.md#finding).
The [v129 product argument](../../claims/Yin_C_G0917_v129.md#inversion) and the corresponding comparison in [R1729](Yin_R_G1729_v1.md#finding) explain the method only.
No prime-power restriction, auxiliary phase selection, earlier cancellation theorem or prior verdict is needed.
I found no circular reliance.
The bound is necessary for the prescribed moments at the exterior-list cutoff for each \(j\), with no degree bound and no constraint on the other Fourier coefficients.
The proof gives neither an opposing upper bound nor (6) for nonreal exterior arguments.
It does not establish a downstream application or settle the [unrestricted G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v134 statement](../../claims/Yin_C_G0917_v134.md#statement) | All list, multiplicity, power and uniformity quantifiers, (1)–(3), polynomial instance and limits. |
| [Finding](#finding) | [v134 scale](../../claims/Yin_C_G0917_v134.md#scale) | Crossing, cutoff, reflected Euler lists, (2), prescribed indices, Fourier normalization and total variation. |
| [Finding](#finding) | [v134 phase](../../claims/Yin_C_G0917_v134.md#phase) | Proof of (1), continuous signed interpolation (4), omitted divisors (5) and derivative bounds (6). |
| [Finding](#finding) | [v134 rectangle](../../claims/Yin_C_G0917_v134.md#rectangle) | Both regimes, (7)–(8), exceptional sets after deletion, joint floors, uniform error and continuous curvature at the endpoint. |
| [Finding](#finding) | [v134 cancellation](../../claims/Yin_C_G0917_v134.md#cancellation) | Full (9), dyadic estimates, twists, both orders, diagonal and exponent margins. |
| [Finding](#finding) | [v134 arithmetic](../../claims/Yin_C_G0917_v134.md#arithmetic) | (10)–(11), all four moments per bracket, complex measures, product series, diagonal and uniform (3). |
| [Finding](#finding) | [GM26 U001](../literature/GM26/Yin_U001.md#most-starts) | Corollary 1.4 in the retained v2, p. 3, one length per scale, integer starts and both error terms. |
| [Finding](#finding) | [v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Integral binomial exponents for constant-one series and their application to the reversal. |
| [Finding](#finding) | [v120 reflected convention](../../claims/Yin_C_G0917_v120.md#statement) | Definitions and normalization only. |
| [Finding](#finding) | [v18 curvature](../../claims/Yin_C_G0917_v18.md#curvature) | Increment argument and attribution only, with the many-crossing estimate checked directly in v134. |
| [Finding](#finding) | [v129 inversion](../../claims/Yin_C_G0917_v129.md#inversion) | Origin of the product calculation only, with the entire v134 contraction checked afresh. |
