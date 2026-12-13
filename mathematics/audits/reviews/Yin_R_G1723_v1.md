---
author: Yin
---

# Earlier divisor terms and late octave sums for the integer family in C0917 v126

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of the full [statement](../../claims/Yin_C_G0917_v126.md#statement), including (1)–(4), with the conclusions and limits in [the final section](../../claims/Yin_C_G0917_v126.md#limits).**
I found no mathematical gap or unresolved premise at this scope.
This review makes no adoption or Task decision.

At 2026-12-13T10:23 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I checked the entire working [candidate](../../claims/Yin_C_G0917_v126.md#family), lines 1–193, SHA-256 `8678E08ACD9AC25A8BB12B43F3F928AEB8DEC693BD9CD965CB19B79A0DE16848`.
I had no role in development or repair and received no proposer discussion, development account or defense.
I read the fixed proof and the required mathematical inputs and formed my findings before consulting the earlier project proof reviews listed below.
The explicit choices of constants below verify the candidate's inequalities.

### The integer family and every positive power

For \(n=3^j\), \(j\) a positive integer, the exponents \(0,n-1,n,n+1,2n\) are distinct even at \(n=3\).
The coefficients \(1,-2,-7,-2,1\) give the asserted monicity, reciprocity and unit constant.
Over \(\mathbb F_2\) the reduction is \((z^{3n}-1)/(z^n-1)\).
The numerator is separable since \(3n\) is odd, so the remaining roots have exact order \(3^{j+1}\).
If \(x\equiv1\bmod 3\), then \(x^2+x+1\equiv3\bmod 9\), while \(1+x+\cdots+x^{r-1}\equiv r\bmod 3\) for \(3\nmid r\).
Starting at \(4\) gives \(v_3(4^l-1)=1+v_3(l)\).
An exponent giving one modulo three for the base two must be even, so the order of two modulo \(3^{j+1}\) is \(2\cdot3^j\).
A factor over \(\mathbb F_2\) containing any root contains all its successive squares, hence at least \(2n\) distinct roots.
This verifies [C0345 v142's order calculation](../../claims/Yin_C_G0345_v142.md#family) independently of its different central coefficient.
Monic rational factors would be integral and retain degree modulo two, so \(P_n\) is irreducible over \(\mathbb Q\) and separable.
Each root and its inverse are algebraic integers.

On the unit circle the two sides of the root equation lie in \([-2,2]\) and \([3,11]\).
Thus every root is nontorsion, and real coefficients and reciprocity pair the roots by \(z\mapsto1/\bar z\) at identical angles, with exactly \(n\) exterior roots.
The [construction in C0345 v147](../../claims/Yin_C_G0345_v147.md#construction) supplies the form of the example.
Its two-family hypotheses and its restriction \(n>3s\) are unnecessary here.

In the displayed ellipse equation the semiaxes are \(2\cosh u/\cosh(nu)\) and \(2\sinh u/\sinh(nu)\).
Their vertical to horizontal ratio is \(\tanh u/\tanh(nu)<1\).
Equality in the norm bound requires \(\sin\phi=0\) and alignment with the strictly positive horizontal translation, hence \(\cos\phi=1\).
The two summands in the upper bound decrease strictly since \(0<\tanh u<n\tanh(nu)\).
The endpoints \(11/2\) and zero give the unique crossing, attained at the positive real root.
This verifies the [maximal-root argument](../../claims/Yin_C_G0345_v147.md#house) with the actual coefficients.
For each integer \(r\ge1\), equality of two distinct conjugates' \(r\)-th powers would persist under a splitting-field automorphism taking the first to \(e^g\).
The second image would then be a distinct root of the same maximal modulus.
Consequently the images of \(\beta^r\) include \(2n\) distinct values and its degree is exactly \(2n\), since \(\mathbb Q(\beta^r)\subseteq\mathbb Q(\beta)\).
The full powered polynomial has integral coefficients by symmetry over \(\mathbb Z\), retains constant one and is itself the reciprocal minimum.

### Uniform depths and directions

At each fixed \(u>0\) the ratio tends to zero, forcing \(g\to0\).
The equality \(2\cosh(ng)=7+4\cosh g\) gives \(ng\to\operatorname{arcosh}(11/2)\).
The real part gives \(2\cosh(nu)\ge7-4\cosh u\ge7-4\cosh g\), eventually at least \(5/2\), as claimed.
In fact \(c_1=\log 2\) and \(c_2=\log 16\) work for every \(n\).
If \(nu\le\log 2\), then \(u\le(\log 2)/3<\log(4/3)\), giving \(2\cosh(nu)\le5/2\) but \(7-4\cosh u>17/6\).
At \(u=(\log 16)/n<\log 3\) the numerator of the ratio is below \(41/3\) and its denominator is \(16+1/16\).
Thus \(c_1<nu\le ng<c_2\) at every exterior root.

The monic root formula sums the \(n\) exterior depths, so \(c_1\le m(P_n)\le c_2\) without division by degree.
Each pair contributes twice the same reflected base \(e^{-u+\mathrm i\phi}\), giving \(|s_k|\le2n\,2^{-k/n}\) even when reflected bases coincide.
Conjugation makes the traces and their divisor transforms real.

Put \(t_k=\sum_\beta\beta^k\).
Reciprocity gives \(P_n(z)=\prod_\beta(1-\beta z)\), so \(-zP'_n/P_n=\sum_{k\ge1}t_kz^k\) formally.
The first possible nonzero term is at \(n-1\).
For fixed \(k>0\), replacing the powers by their directions changes the mean with denominator \(2n\) by at most \(e^{kc_2/n}-1=O_k(1/n)\).
That direction mean equals the exterior mean with denominator \(n\).
Negative modes follow by conjugation and the constant mode is one.
On the compact circle the trigonometric polynomials contain constants, separate points and are closed under conjugation.
Uniform approximation therefore gives weak convergence to probability arclength, using only the angular argument of [C0345 v147](../../claims/Yin_C_G0345_v147.md#radii).

### Fourier coefficients and all aliases

On the circle, removing \(e^{\mathrm i nt}\) from \(P_n(e^{\mathrm i t})\) leaves \(2\cos(nt)-7-4\cos t\le-1\).
Thus the sign in \(F(t,nt)\) is correct.
For \(|z|=1\) and \(|\beta|>1\) one has
\[
 |1-\beta z|=|\beta|\,|1-z/\bar\beta|.
\]
All reflected moduli are strictly below one, so for each fixed \(n\) the ordinary logarithmic series converge absolutely on the circle after reflection.
After restoring the boundary factors, the real parts give the constant term \(\sum_{|\beta|>1}\log|\beta|\) and the coefficient \(-s_k/(2k)\) at each positive frequency \(k\) against \(e^{-\mathrm i kt}\).
This checks the [C0909 v7 formula](../../claims/Yin_C_G0909_v7.md#coefficients) with \(P=P_n\), denominator and corrections one, and \(c_k=s_k/k\).
No small-measure inequality or boundary-zero limit enters.

The four coefficients of \(W\) are \(2/7,2/7,-1/7,-1/7\).
With \(q=6/7\), convolution bounds the absolute coefficient sum of \(W^j\) by \(q^j\) and its support by \(|u|+|l|\le j\).
The logarithmic expansion converges uniformly and absolutely in coefficients, with total contribution after \(\log7\) bounded by \(\sum_{j\ge1}q^j/j=\log7\).
For \(R\ge1\) the tail costs at most \(7q^{\lceil R\rceil}/\lceil R\rceil\).
Substitution sends each pair to exactly one frequency \(u+nl\), so grouping all aliases is legitimate.
The positive and negative frequencies of the real restriction have equal absolute sums.
Discarding the zero frequency gives
\[
 \sum_{k\ge1}\frac{|s_k|}{k}
 =\sum_{k\ne0}|\widehat f_n(k)|
 \le \sum_{(u,l)\ne(0,0)}|\widehat F(u,l)|\le\log7 .
\]

At \(k=n\) one has \(u=n(1-l)\), and only \(l=1\) avoids \(|u|\ge n\).
At \(k=n/3\), \(|u|=n|1/3-l|\ge n/3\) for every integer \(l\).
For fixed \(t\), \(2/B(t)\le2/3\) permits termwise integration.
The coefficients of \((e^{\mathrm i v}+e^{-\mathrm i v})^j\) are nonnegative, so the first harmonic is bounded above by \(-1/B(t)\le-1/11\) before averaging.
The factors converting the two Fourier coefficients to \(s_n/n\) and \(s_{n/3}/n\) are \(-2\) and \(-2/3\).
Thus (5) holds and
\[
 \frac{s_n-s_{n/3}}n\ge \frac2{11}-\frac{14}{n}(q^n+q^{n/3})>\frac18
 \qquad(n\ge81),
\]
since \(q^5<1/2\) makes each power below \(1/8\) in this range.

### Divisor contributions, rounding and real octaves

Write \(\rho(x)=x-\lfloor x+1/2\rfloor\).
Both half-integer ties leave \(-1/2\), and \(|\rho(x)|=\operatorname{dist}(x,\mathbb Z)\le |x|\).
With \(j=k/d\) the weight is \(1/(jd)\).
For \(x=M/j\ge1\) the inner sum of \(1/d\) on \((x,2x]\) is at most \((x+1)/x\le2\).
For \(x<1\) only \(d=1\) is possible.
Hence the second sum in (2) is at most \(2\log7\), uniformly for all real \(M\ge1\).

Take \(B_1=24\) and squarefree \(b'\) with all primes greater than \(B_1\).
In particular \(3\nmid b'\).
The nonzero Möbius terms have \(d=e\) or \(3e\) for \(e\mid b'\), with opposite signs.
Putting \(l=b'/e\) gives exactly
\[
 nb'g_{nb'}=\sum_{l\mid b'}\mu_{\rm M}(b'/l)(s_{nl}-s_{nl/3}).
\]
There is no extra factor of three.
The coefficient of \(s_n-s_{n/3}\) is \(\mu_{\rm M}(b')=\pm1\), and every remaining \(l\) exceeds 24.
Even after summing over all integers beyond 24 their total absolute contribution is at most
\[
 4n\sum_{l>24}2^{-l/3}
 =\frac{4n\,2^{-8}}{2^{1/3}-1}<\frac n{16}
\]
because \(2^{1/3}>5/4\).
The first difference has absolute value at most \(4n\).
For \(n\ge81\) and \(b'\ge9\) this gives
\[
 \frac1{16b'}\le |g_{nb'}|\le\frac{65}{16b'}<\frac12,
 \qquad \theta_{nb'}=g_{nb'},\qquad
 \frac{|s_{nb'}|}{nb'}\le\frac{2\,2^{-b'}}{b'} .
\]
These thresholds are independent.
The sign of \(g_{nb'}\) is \(\mu_{\rm M}(b')\), with the decisive term at proper divisors.
A uniform direct-term bound with constant \(C\) would force \(1/16\le 2C\,2^{-b'}\) for arbitrarily large admissible \(b'\).

For \(X=M/n\) and the fixed product \(W_0=\prod_{p\le24}p\) over primes, at least \(X/W_0-1\) integers in \((X,2X]\) are one modulo \(W_0\).
For a prime \(p>24\), imposing divisibility by \(p^2\) selects one class modulo \(W_0p^2\) by coprimality.
Only \(p\le\sqrt{2X}\) matter, and each excludes at most \(X/(W_0p^2)+1\) integers.
Since \(\sum_{j>24}j^{-2}\le1/24\), at least
\[
 \frac{23X}{24W_0}-1-\sqrt{2X}\ \ge\ \frac{X}{2W_0}
 \qquad (X\ge32 W_0^2)
\]
survive.
All are squarefree and meet the threshold in (3).
Their distinct indices lie in \((M,2M]\), each contributing at least \(1/(32X)\).
Thus (4) holds between \(1/(64W_0)\) and \(2\log7\), with the stated real endpoints and no dependence of the \(X\) threshold on \(n\).

### Comparison with the large-value counts

The comparison uses the full exterior difference in [v124 (1)](../../claims/Yin_C_G0917_v124.md#data).
To check the interface with [v123 (3)](../../claims/Yin_C_G0917_v123.md#powers), expand the reversal \(P_n=\prod_{m\ge1}(1-z^m)^{e_m}\) formally.
After division by the previously chosen factors, minus the coefficient of degree \(m\) determines the integer \(e_m\).
Division preserves integrality even for negative exponents and each degree uses finitely many factors.
Logarithmic differentiation gives \(t_k=\sum_{m\mid k}m e_m\), whence
\[
 e_k=\frac1k\sum_{d\mid k}\mu_{\rm M}(d)t_{k/d},\qquad
 \rho(g_k)=\rho\left(-\frac1k\sum_{d\mid k}\mu_{\rm M}(d)(t_{k/d}-s_{k/d})\right).
\]
Indeed \(\sum_{d\mid r}\mu_{\rm M}(d)\) vanishes for \(r>1\) by expanding over its primes, and \(\rho\) is invariant under integer translation.
Only exterior roots contribute to \(t_m-s_m\), each with \(e^{\mathrm i m\phi}(e^{mu}-e^{-mu})\).
Thus at \(a=1,h=0\) the very same \(\theta_k\) is \(\rho(-R_{\rm all}(k))\) in [v125 (1)](../../claims/Yin_C_G0917_v125.md#data), with the minus inside the rounding and \(m=k/d\) integral.
This identification uses the full divisor sum and rounds only after summation.

For \(0<c<1\), choose an integer \(J\ge0\) with \(2^{-J}<c\).
For real \(N>0\) the octaves with lower endpoints \(N2^{-j}\ge1\), \(0\le j\le J\), cover the integers in \([cN,2N]\) except possibly \(k=1\).
The strict inequality accounts for the closed lower endpoint.
The count at threshold \(\epsilon>0\) is at most \(1+2(J+1)\log(7)/\epsilon\), also for the restricted subset in [v123 (1)](../../claims/Yin_C_G0917_v123.md#rows).

In the notation of [v125 (4)](../../claims/Yin_C_G0917_v125.md#statement), take \(a=1\), \(h=0\), \(M_0\ge\log16\) and any fixed \(0<\delta<1\).
Then \(G=g\), \(L=\log(1/g)\to\infty\), \(N=T/g\), and \(N/n=T/(ng)\to\infty\) whenever \(L=o(T)\).
For instance \(T=L^{3/2}/\log L\) eventually satisfies both upper restrictions for every fixed \(c_*>0\).
Here \(\mathcal H_1(D)=1/D\), \(\mu_I\le M_0\), \(\mu_0=0\), \(J(1)=1\), so v125 (2)–(3) hold.
The auxiliary prime product in v124 has logarithm \(O(Y)=o(L)\) with \(Y=L/\sqrt{\log L}\), meeting its budget for fixed arc count.
Both proposed lower counts grow without bound since \(N(\log(2N))^{-\eta-o(1)}\to\infty\) for the fixed exponent.
Yet the angles cannot be covered even along a subsequence by a bounded number of shrinking arcs.
Otherwise pad the list of centers by repetitions and take a converging subsequence of the tuples.
A nonnegative continuous function supported away from the finite limiting set with positive arclength integral would eventually have exterior mean zero.

Thus the angular condition fails, and the example excludes the indicated extension of the counts after dropping it.
It does not contradict v125 under its hypotheses.
Only the data, scales and conclusions for comparison enter from v125.
Its proof, the Taylor estimates of v124 and the energy estimates of v123 are unnecessary for v126.
The positive lower bound for \(m(P_n)\) excludes a sequence with \(\mu\to0\).
The example neither establishes nor refutes the unrestricted gap in [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or [G0002](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and prior evidence

I found adequate source support at the uses above.
I checked the following passages in the retained editions and accept the indicated statements at their application scope.
These checks include the local specializations and do not constitute full audits of the external proofs.

- [Deninger, arXiv:0905.0604v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) defines the logarithmic integral with Haar probability.
  The constant-term calculation above verifies the [one-variable formula](../literature/Den09/Yin_U001.md#mahler-measure) here without singularities.
  The [height normalization issue](../literature/Den09/Yin_U001.md#height-normalization-finding) does not enter.
- Hungerford, *Algebra*, retained Springer printing, [V.5.5, p. 280](../../literature/pdf/Hun74.pdf#page=306) gives squaring over \(\mathbb F_2\), and [III.2.26, p. 132](../../literature/pdf/Hun74.pdf#page=158) gives uniqueness of the simultaneous residue modulo the product for the coprime integers \(W_0,p^2\).
- I used J. S. Milne, *Fields and Galois Theory*, Kea Books, 2022, [Proposition 1.14, p. 8](../../literature/pdf/Mil22.pdf#page=18), [Proposition 4.5, pp. 59–60](../../literature/pdf/Mil22.pdf#page=69) and [Theorem 5.36, p. 100](../../literature/pdf/Mil22.pdf#page=110) for monic factors, transitivity on the separable irreducible polynomial and symmetric polynomials over \(\mathbb Z\).
  The page references identify the retained book edition.
- [Walkden, 4 January 2018, Theorem 1.2.2, p. 9](../../literature/pdf/Wal18.pdf#page=10) gives uniform density with the hypotheses checked above.
  Only uniform approximation is used for these varying probability measures.
- For the scale comparison I checked [Kedlaya, spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) at modulus and residue one with \(A=3,\epsilon=1\).
  It gives \(\pi(Y)\ll Y/\log Y\), hence \(\sum_{p\le Y}\log p\ll Y\) as in [v123](../../claims/Yin_C_G0917_v123.md#means).
  The squarefree lower bound in (4) uses only the elementary count above.

After the independent checks I compared the corresponding arguments and bindings in [R0562 v142](Yin_R_G0562_v142.md#prefix-house-perron-family) and [v147](Yin_R_G0562_v147.md#house-precision-distinct-cost) for the earlier families and [R1162](Yin_R_G1162_v1.md#finding) and [R1483](Yin_R_G1483_v1.md#finding) for reflection.
For Euler inversion and rounding I compared [R0562 v1869](Yin_R_G0562_v1869.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R1693](Yin_R_G1693_v1.md#finding), [R1701](Yin_R_G1701_v1.md#finding), [R1703](Yin_R_G1703_v1.md#finding), [R1720](Yin_R_G1720_v1.md#finding) and [R1721](Yin_R_G1721_v1.md#finding) at the interfaces below.
They agree at these uses.
No earlier verdict supplies the new estimates, and I found no circular dependence.
This is a mathematical proof review without proof-assistant verification or a novelty assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v126 opening](../../claims/Yin_C_G0917_v126.md#earlier-divisor-terms-of-a-rounded-coefficient-on-a-degree-preserving-integer-family) | Lines 7–10, mathematical purpose, construction provenance and review boundary. |
| [Finding](#finding) | [v126 family](../../claims/Yin_C_G0917_v126.md#family) | All parameters, roots, reflection with multiplicity, divisor transform, rounding and logarithmic house. |
| [Finding](#finding) | [v126 statement](../../claims/Yin_C_G0917_v126.md#statement) | Entire statement, integer and powered degrees, angles, (1)–(4), absolute constants, real octaves and independent thresholds. |
| [Finding](#finding) | [v126 roots](../../claims/Yin_C_G0917_v126.md#roots) | Reduction, orbit length, units, ellipse equality, all powers, uniform depths, total measure, traces and weak limit. |
| [Finding](#finding) | [v126 Fourier argument](../../claims/Yin_C_G0917_v126.md#fourier) | Absolute convergence, both coefficient conventions, all aliases, first part of (2), sign, normalization and both errors in (5). |
| [Finding](#finding) | [v126 earlier divisors](../../claims/Yin_C_G0917_v126.md#aliases) | Second part of (2), full Möbius separation, tail, rounding, direct term, squarefree count and (3)–(4). |
| [Finding](#finding) | [v126 limits](../../claims/Yin_C_G0917_v126.md#limits) | Fixed-threshold counts, both v125 scales, moving arcs, failure of direct domination and positive-measure limitation. |
| [Finding](#finding) | [C0345 v142](../../claims/Yin_C_G0345_v142.md#family) | Order of two and full orbit for the same reduction only. |
| [Finding](#finding) | [C0345 v147 construction](../../claims/Yin_C_G0345_v147.md#construction) | Central Laurent form, parity and circle comparison as adapted in v126. |
| [Finding](#finding) | [C0345 v147 ellipse](../../claims/Yin_C_G0345_v147.md#house) | Decreasing ratio, equality and transitivity for the new first harmonic. |
| [Finding](#finding) | [C0345 v147 directions](../../claims/Yin_C_G0345_v147.md#radii) | Fixed moments and paired exterior directions only. |
| [Finding](#finding) | [C0909 v7](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected factor bases, positive frequencies and divisor normalization only. |
| [Finding](#finding) | [C0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Constant boundary modulus for one exterior factor. |
| [Finding](#finding) | [C0904 v176](../../claims/Yin_C_G0904_v176.md#integrality) | Integral binomial removal only, without any Salem assumption. |
| [Finding](#finding) | [C0917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Integral formal expansion for a constant-one series. |
| [Finding](#finding) | [v111 lists](../../claims/Yin_C_G0917_v111.md#statement) | Reversal, ordinary and reflected traces with every occurrence. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Lines 128–129, integer exponents and the trace identity before specialization. |
| [Finding](#finding) | [v112 data](../../claims/Yin_C_G0917_v112.md#data) | Full conjugate list, reversal and traces in the rounding convention. |
| [Finding](#finding) | [v114 rounding](../../claims/Yin_C_G0917_v114.md#rounding) | Same denominator and signed remainder at ties in (3). |
| [Finding](#finding) | [v123 powers](../../claims/Yin_C_G0917_v123.md#powers) | Polynomial hypotheses, exact reflection, integer translation and sign in (3). |
| [Finding](#finding) | [v123 rows](../../claims/Yin_C_G0917_v123.md#rows) | Restricted set contained in the full interval and fixed exponent for comparison. |
| [Finding](#finding) | [v123 prime estimate](../../claims/Yin_C_G0917_v123.md#means) | Modulus-one bound for the v124 prime product only. |
| [Finding](#finding) | [v124 data](../../claims/Yin_C_G0917_v124.md#data) | Full difference (1), angles before division, growth conditions and auxiliary product for multiplier one. |
| [Finding](#finding) | [v125 data](../../claims/Yin_C_G0917_v125.md#data) | Conditions (1)–(3) with full exterior list, zero cutoff and multiplier one. |
| [Finding](#finding) | [v125 comparison](../../claims/Yin_C_G0917_v125.md#statement) | Both ranges and proposed counts of (4) only, without using or reviewing their proof. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, probability arclength and monic root sum. |
| [Finding](#finding) | [Hun74 U006](../literature/Hun74/Yin_U006.md#hun74-u006) | Lemma V.5.5 for characteristic two. |
| [Finding](#finding) | [Hun74 congruences](../../literature/pdf/Hun74.pdf#page=158) | Corollary III.2.26 for the two coprime moduli. |
| [Finding](#finding) | [Milne, monic factors](../../literature/pdf/Mil22.pdf#page=18) | Kea Books 2022, Proposition 1.14 for reduction to the integral case. |
| [Finding](#finding) | [Milne, transitivity](../../literature/pdf/Mil22.pdf#page=69) | Kea Books 2022, Proposition 4.5 on the original conjugates. |
| [Finding](#finding) | [Milne, symmetric polynomials](../../literature/pdf/Mil22.pdf#page=110) | Kea Books 2022, Theorem 5.36 over the integers for powered coefficients. |
| [Finding](#finding) | [Wal18](../../literature/pdf/Wal18.pdf#page=10) | Theorem 1.2.2 for continuous functions on the circle. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for the scale comparison only. |
| [Finding](#finding) | [G0001 scope](../../tasks/Yin_T_G0001_v1.md#contract) | Original gap question for comparison only, without completion review. |
| [Finding](#finding) | [G0002 scope](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted positive gap and normalization for the last sentence only. |
