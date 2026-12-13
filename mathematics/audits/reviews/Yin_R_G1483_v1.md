---
author: Yin
---

# Independent review of the support bound from the first large Euler coordinate

<a id="finding"></a>
## The polynomial support bound holds for both choices of coefficients

At 2026-12-12T15:40 UTC I found no decisive gap in the proof of (1)–(10) at the scopes below.
I reviewed the whole [working candidate G0909 v7](../../claims/Yin_C_G0909_v7.md#support) for Yin, SHA-256 `7A1A70A19560CEB40575BA5CB6FF60796E9C2F8FEB4B7D8731255163AFA84362`.
I was the separate reviewing agent and took no part in developing or repairing the argument.
I received the fixed input and the checking instructions without proposer discussion, defenses or prior verdicts on v7.
I formed my findings from the candidate, the mathematical premises and their supporting arguments before consulting the earlier Claim assessments and review findings.

With a surviving nontorsion zero or pole in \(\mathbb C^\times\), the absolute bound is
\[
 m(P)+m(Q)=\mu\gg\frac{1}{k^2 L(k)^4},
 \qquad k=\max\bigl(\#\operatorname{supp}U,\#\operatorname{supp}V\bigr),
 \qquad L(t)=1+\log\log(3+t).
\]
It holds for every indicated correction and complex presentation, even with common factors.
Each rule proves the support conclusion using its own first crossing.
For each rule \(N\) exists and \(N\ll_\epsilon(\deg P+\deg Q)^{2+\epsilon}\) for every fixed \(\epsilon>0\), without a smallness restriction.
The proof of (3)–(4) uses (5) and (8) for sufficiently small positive \(\mu\).
In particular the square-root estimate in (5) is local in \(\mu\).
The result supplies no lower bound for an individual factor obtained by discarding other positive measure, and its right side tends to zero as the term count grows.
It does not settle the [unrestricted Lehmer question](../../tasks/Yin_T_G0001_v1.md#contract).
This finding covers only the specified version and makes no priority, adoption or completion decision.

### Signed lists, existence and the cutoff (2)

The bases are reciprocals of nonzero roots.
Reversing a constant-one integral polynomial gives a monic integral polynomial, and \(m(P)=\sum_P\log^+|\alpha|\), with the corresponding identity for \(Q\).
All conjugates of a surviving nontorsion base have the same nonzero signed multiplicity.
Kronecker's theorem applied to its minimal polynomial gives a conjugate of modulus greater than one, so \(\mu>0\).
Its reciprocal gives an interior zero or pole of \(R\) since all replacement bases have modulus at most one.
Both rules fix every torsion base, and common factors cancel in both signed lists.
Thus the corrections leave \(r\), and hence \(N\) for the chosen rule, unchanged.

The divisor kernels compose to the identity since the coefficient at dilation \(b\) is \(b^{-1}\sum_{a\mid b}\mu_{\rm M}(a)\).
If the crossing never occurred, \(r=JKr\) would give \(|r_n|\le(1+\log n)/2\).
Then \(\exp(-\sum r_nz^n)\) would be holomorphic and zero-free in the disk and agree with the rational \(R\) as a germ, contradicting its interior divisor by meromorphic uniqueness.

The sign normalization gives \(F\in1+z\mathbb Z[[z]]\) even though \(U,V\) can be complex.
After division by the earlier Euler factors the coefficient at \(z^n\) determines the integer \(-e_n\).
Comparing \(-\log F\) with the Euler expansion gives \(c+r=Je\), hence \(e=K(c+r)\).
Below \(N\), a nonzero \(e_n\) satisfies \(|(Kc)_n|>|e_n|-1/2\ge |e_n|/2\).
This only uses triangular identities and the strict inequality before the first crossing.

For the cutoff alone recompute \(e,c\) from \(P/Q\).
Now each nonzero \(e_n\) below \(N\) requires \(1/2\le d\,2^{\omega(n)}/n\) since each squarefree divisor contributes at most \(d/n\).
Taking \(\delta=\epsilon/(2+\epsilon)\) in \(2^{\omega(n)}\ll_\delta n^\delta\) bounds all such indices by \(O_\epsilon(d^{1+\epsilon/2})\).
The latter divisor estimate follows by absorbing only the primes with \(p^\delta<2\) into the constant.
The sum of these distinct indices is \(O_\epsilon(d^{2+\epsilon})\), regardless of the sizes of their exponents.
The rational function \(-z(P'Q-PQ')/(PQ)\) has both degrees at most \(d\) and residue \(-s\beta\ne0\) at a surviving point \(\beta\) of signed order \(s\).
The finite Euler sum in v7 has only torsion poles and both degrees bounded by the sum of its contributing indices.
The nonzero difference vanishes to order at least \(N\) by agreement through \(N-1\).
Clearing denominators with constant term one therefore gives (2), even for an empty sum or \(N=1\).

### The two factorizations and (5)

For \(|\alpha|>1\), the reflected factor \((1-\alpha z)/(1-z/\bar\alpha)\) has boundary modulus \(|\alpha|\) and its denominator has no zero on the closed disk.
Thus \(P/P_f\) and \(Q/Q_f\) give the required \(A,B\) for reflection.
Only the individual factors of G0917 v5 are used, so its equal-degree hypothesis for comparing first coefficients does not enter.

For projection, squaring on the circle gives the displayed identity in v7 with \(\gamma=\alpha/|\alpha|\).
The product of the moduli of the bases is the absolute leading coefficient, at least one and equal to one for \(\mu<\log 2\).
Consequently \(|P_o|\le |P|=e^{m(P)}|P_f|\).
All circle factors of \(P_f\) cancel in \(P_o/P_f\), with at least the requisite multiplicities, and the bound extends at the canceled points by continuity.
The same reasoning applies to \(Q\).
The maximum principle bounds both products in v7 by \(e^\mu\).
Their constant terms are one and their ratio is \(P Q_o/(Q P_o)\) as required.
This works for either sign of the individual contributions to \(r\).

Subtracting the squared constant coefficient in Parseval leaves at most \(e^{2\mu}-1\) for each of \(A,B\) and \(e^{4\mu}-1\) for \(AB\).
These give (5) uniformly in the small-measure regime of (3).
A global reading of (5) would be false.
For example \(P=1-tz,\ Q=C=D=1\) with integer \(t\ge2\) gives \(\mu=\log t\) and in both constructions \(A=(1-tz)/(1-z/t)\), so \(\|a\|_2^2=t^2-1\).
Here \(N=1\) for both rules and the matrix vanishes.
The proof uses the elementary large-measure case of (1) separately.

### The divisor matrix and the lower bound (6)–(8)

The matrix has no active row or column beyond \(N-1\).
On \(j\ge k^2/N\) the row sum with ratio \(w_k/w_j\) is at most \(\sqrt{j/N}\sum_{a<N/j}a^{-1/2}=O(1)\).
For the reciprocal column ratio the prefactor is \(k^{3/2}/N\).
When \(j\ge k\) one has \(j\ge N/(2a)\), so the remaining sum of \(j^{-1/2}\) is \(O(N/k^{3/2})\).
For \(k^2/N\le j<k\), distinct \(a,b\le N/k\) give spacing \(N|a-b|/(ab)\ge k^2/N\).
The first allowed \(j\) is at least \(k^2/N\).
Thus the remaining sum on this part is at most
\[
  \frac{\sqrt N}{k}\sum_{i\le N/k}i^{-1/2}\ll \frac{N}{k^{3/2}}.
\]
Weighted Cauchy–Schwarz bounds the norm by the geometric mean of the two uniform sums.

On \(0<j<k^2/N\) the same spacing permits at most one entry per column.
In a block \(K_0\le k<2K_0\) the column sums are at most \(2K_0/N\) and each row has at most \(N/K_0\) possible denominators.
The resulting norm \(O(\sqrt{K_0/N})\) sums geometrically up to \(N\).
This proves the first assertion for the absolute matrix, so it bounds the signed matrix and the transpose as well.

For the whole matrix at most \(N/k\) entries of size at most \(k/N\) give column norm at most \(\sqrt{k/N}\).
For unit \(u\) the block of \((M^+)^*u\) has bounded quadratic norm and supremum at most \(\sqrt{2K_0/N}\).
Using \(\|v\|_{p'}\le\|v\|_2^{2/p'}\|v\|_\infty^{1-2/p'}\) gives the exponent \(1/p-1/2\), with the supremum itself at \(p=1\).
Pairing on each block and summing proves the second assertion of (6) for fixed \(p<2\).
There is no uniform endpoint assertion for \(Y_2\).

Near zero, \(-ABzR'/R=zAB'-zA'B\).
Taking degree \(m\) gives exactly \(m(b_m-a_m)\) and the weights \(k-j\) in (7).
After summation over \(m\mid N\), the multiplier on \(r_m\) is \((m/N)\mu_{\rm M}(N/m)\), and on \(d_jr_k\) it is \(M_{jk}\).
The linear coefficient vector has squared weight sum at most \(\zeta(2)\).
The mixed term is bounded using \(|k-j|\le k+j\) and both orientations of \(M^+\).
Equations (5) and (6) therefore give
\[
  \tfrac12\le |(Kr)_N|
       \le C\sqrt{\mu}+C\mu+C\sqrt{\mu}\,\|Mr\|_2 .
\]
An absolute choice of \(\mu_0\) absorbs the first two terms and gives (8), excluding \(N=1\) in this range.
No convergence of the series for \(r\) on the circle is needed.

### Integer corrections, (9)–(10) and the mixed estimate (3)

Assigning the whole integer at each index to the larger transformed part gives \(|e'|\le4|Kx|\) and \(|e''|\le4|Ky|\), also for complex decompositions and ties.
For \(g=\gcd(u,v)\) the row Gram entries of \(K\) are bounded in modulus by \(\sum_{a\mid g}a^2/(uv)\).
For the column Gram entries of \(J\) the bound is \(\sum_{\operatorname{lcm}(u,v)\mid n}uv/n^2\), even after extending the summation past the prefix.
Both are at most \(\zeta(2)g^2/(uv)\).

I checked LR17b, arXiv:1408.2334v1, pp. 3–5, including (5) and Theorem 5.
For \(f(t)=\{t\}-1/2\) the mean is zero and \(\widehat f(j)=-1/(2\pi i j)\) for \(j\ne0\).
The matched harmonics \(vj/g,uj/g\) give inner product \(g^2/(12uv)\) for \(f(ut),f(vt)\).
Taking the full sum in the maximal inequality with the \(h\) distinct indices in increasing order gives the unnormalized gcd matrix bound \(O(L(h)^2)\) for the ordinary Euclidean quadratic form on unit vectors.
The entry bound one handles small \(h\).
The extra \(1/h\) in the differently normalized display (4) on p. 3 plays no role.
Testing on absolute values and taking square roots gives norm \(O(L(h))\) for each restricted map.
Integrality gives \(\sqrt h\le\|e'\|_2\ll L(h)X\) for \(h>0\), hence \(h^{1/4}\ll X\) and \(L(h)\ll L(X)\).
Applying the column bound gives (9), trivially also when \(h=0\).
No separation or reciprocity hypothesis from G0904 v227 enters this use.

For (10) the input and output blocks force \(m\ge l\) and the two strict bounds on the dilation in v7.
Its restricted kernel has \(\ell^s\) norm \(O_{p,q}(2^{(m-l)(1/s-1)})\), with \(1/s-1=1/q-1/p<0\).
In the three-factor Hölder step the reciprocal exponents sum to one.
The sums in the last two factors are bounded by the full power sums because either divisor determines the other.
Raising to \(q\) and summing counts each ordered pair once in the first factor, giving \(\|u\|_p^q\|v\|_s^q\) as an upper bound.
At \(p=1\) one has \(s=q\) and the last factor is omitted.
Summing the decaying block bounds proves (10) for both kernels by absolute domination.

Choose \(p<q<q'<2\) depending only on \(p\).
Triangularity allows restriction after each transform, so \(Y_{q'}(Je'')\ll_p Y_q(e'')\ll_p Y_p(y)\).
Applying (6) to \(Je'-x\) in \(\ell^2\), and separately to \(Je''\) and \(y\) with exponents \(q'\) and \(p\), proves
\[
  \mu^{-1/2}\ll \|Mr\|_2\ll_p X L(X)^2+Y_p(y).
\]
This includes both pure cases.
The comment about infinitely many scales is valid as uniform control of prefixes, for example by restricting an ambient error with one unit entry per dyadic block.
For a fixed rational input \(c_n=O_F(1/n)\), so a global identity \(c=x+y\) with \(x\in\ell^2\) would itself force \(y\in\ell^2\).
Only the prefix identity is required.

### Both passages to support, (4) and (1)

For reflection each exterior factor changes the boundary logarithm by a constant relative to its reflected factor.
For \(|\gamma|=1\) radial approximation gives the logarithm in \(L^2\) by square summability of \(1/n\) and pointwise convergence off the zero.
Thus the positive coefficients for the convention \(e^{-int}\) in the integral are \(-c_n/2\), and reality gives \(2W^2=\|c\|_2^2\).
Using \(y=0\) in (3), bounding the prefix by the full norm and using \(L(\sqrt2 W)\ll L(W)\) proves (4).

The second-moment argument of G0147 v204 applies before any use of its prime sets.
For an \(h\)-term complex polynomial normalized to circle supremum one, BS13, Theorem 2.1, p. 556, applies on \([0,2\pi]\) with imaginary exponents.
For \(h\ge2\) the normalized measure of the sublevel set at \(e^{-t}\) is at most \(A_*e^{-t/(h-1)}\).
Integration against \(2t\,dt\) bounds the squared logarithmic norm by \(2A_*(h-1)^2\).
A normalized monomial has zero logarithm.
Centering removes the scalar and contracts the norm, and an integral monomial has unit modulus.
Subtracting the two centered logarithms therefore gives \(W\ll k\).

For radial projection \(\gamma=\overline{\beta/|\beta|}\) for a nonzero root \(\beta=1/\alpha\).
Thus \(nc_n\) is the conjugate of the signed angular sum of \(U,V\), with zero roots omitted and common roots canceled with multiplicity.
The argument in G0904 v223 uses no Salem hypothesis for its upper bound.
On a root-free bounding ray a suitably rotated real part has at most \(h-1\) positive zeros by Descartes, hence total net argument change at most \(h\pi\).
After removing zero roots the outer and inner arcs contribute the degree times the opening angle and zero in the respective limits.
The argument principle on the sector gives absolute discrepancy at most \(h\), including half-open arcs by one-sided perturbation.
The cumulative centered signed measure on \([0,t)\) is therefore bounded by \(2k\).
Its periodic derivative includes any atom at zero, and integration by parts gives nonconstant Fourier coefficient magnitudes \(|c_n|/(2\pi)\) at positive frequencies.
Bessel's inequality gives \(\|c\|_2\le4\pi k\) on the full sequence.

Either route now yields \(\mu^{-1/2}\ll k L(k)^2\) for small positive \(\mu\), since \(L\) is increasing and \(L(Ck)\ll_C L(k)\).
For \(\mu\ge\mu_0\) the lower bound follows by decreasing the absolute constant.
A quotient of monomials cannot meet the survival hypothesis.
For a single integer polynomial the root formula bounds both extreme nonzero coefficients by \(e^{m}\) after removing powers of \(z\).
Below \(\log 2\) their moduli are therefore one, so positive measure forces a nontorsion root and sign normalization gives the asserted specialization with denominator one.
A single term has measure zero or at least \(\log 2\).

### Source coverage and limits

I checked the root formula in Smy08, (1)–(2), the centered identity in Hay59, p. 4, (1.2), and the root-squaring proof of Kronecker in MV226, version 1.0 at 25cfec7, Section 3.
The powered monic polynomials stay in a finite coefficient box, and repetition permutes nonzero powered roots, forcing torsion.
I checked the necessary direction of AF14, arXiv:1307.6842v2, Proposition 1, pp. 2–3, for the real parts on rays.
I accept the stated applications of LR17b and BS13 after checking their retained theorem statements and the specializations above.
I did not audit the original proofs of the maximal inequality or the Turán–Nazarov inequality.

For attribution, the factor in G0917 is the Blaschke factor of GMR18, arXiv:1512.05444v2, Section 2, at \(1/\alpha\) divided by its value at zero.
The sequence and Hilbert space inequalities agree with Keh25, Theorem 1.40, Remark 1.42, Proposition 5.3 and Lemma 5.27, using the closed span of the relevant exponentials for the norm identities.
The weighted Cauchy–Schwarz step in (6) is the [weighted Schur test, Lemma 0.1, Exercise 7.2](https://www.iaa.tu-bs.de/konmerz/ws2324/ha/exercises/hw7.pdf#page=1) with counting measure, exponent two and weight \((w_k/w_j)^2\).
The convolution step within (10) is [Young's inequality, Morneau-Guérin, Theorem 1.1, p. 108](https://www.emis.de/ft/50526#page=2) on the discrete multiplicative group of positive rationals, extending by zero off the positive integers and using exponents \(p,s,q\).
These last two attributions supplement v7's direct calculations.
The matrix estimates and the dyadic summation were checked here and require no unverified external extension.

I checked Dob06, Theorem 1, p. 202, as a comparison for the full polynomial with more than one term and multiplicative measure above one.
The earlier G0147 v204 gives \(\log k\gg\sqrt{\log(1/\mu)}\) and a separate first-moment conclusion, whereas (1) forces \(\log k\gg\log(1/\mu)\) for small \(\mu\).
Neither comparison is a proof premise.

After my initial checks I compared the relevant arguments and bindings in [R1439](Yin_R_G1439_v1.md#finding), [R1162](Yin_R_G1162_v1.md#finding), [R1481](Yin_R_G1481_v1.md#finding), [R1104](Yin_R_G1104_v1.md#fixed-template-whole), [R0562 v1939](Yin_R_G0562_v1939.md#finding) and [R0562 v1941](Yin_R_G0562_v1941.md#finding).
Their applicable scopes agree with the uses above.
I found no circular dependency or unresolved mathematical premise.
I did not re-audit unrelated conclusions of those materials or undertake a novelty search.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0909_v7.md#support) | Statement and proof of (1), total measure, arbitrary corrections and presentations, the single-polynomial consequence and the two comparisons. |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0909_v7.md#coefficients) | Both signed rules, existence, (2)–(4), all prefix decompositions, full Fourier and angular conversions and both deductions of (1). |
| [Finding](#finding) | [Analytic factors](../../claims/Yin_C_G0909_v7.md#analytic) | Interior divisor, inversion, both factorizations, boundary cancellations, exact exponential bounds and (5) for small measure. |
| [Finding](#finding) | [Divisor matrix](../../claims/Yin_C_G0909_v7.md#matrix) | Both bounds in (6) for every positive integer index, including the spacing split and the endpoint at one. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0909_v7.md#crossing) | Formal identity (7), divisor summation, both bilinear terms, absorption and strict prefix in (8). |
| [Finding](#finding) | [Integral corrections](../../claims/Yin_C_G0909_v7.md#integers) | Rounding, integral split, (9), (10) for both operators, zero support and recovery of (3). |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0909_v7.md#cutoff) | (2) for each rule, uncorrected degrees, finite Euler sum, nonzero difference and order at zero. |
| [Finding](#finding) | [Formal exponents](../../claims/Yin_C_G0147_v180.md#last) | Integer recursion, signs, inversion, prime divisor bound and finite rational comparison. |
| [Finding](#finding) | [Reflected factors](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual normalized factors and boundary logarithm at circle roots. |
| [Finding](#finding) | [Restricted divisor maps](../../claims/Yin_C_G0904_v227.md#integer) | Row and column Gram estimates on an arbitrary finite support and its cardinality bound. |
| [Finding](#finding) | [Signed discrepancies](../../claims/Yin_C_G0904_v223.md#support) | Periodic primitive and Fourier estimate for arbitrary nonzero complex numerator and denominator. |
| [Finding](#finding) | [Sector argument](../../claims/Yin_C_G0879_v1.md#angular-count) | Root counts with multiplicity and half-open arcs after monomial removal. |
| [Finding](#finding) | [Sparse logarithms](../../claims/Yin_C_G0147_v204.md#blocks) | Sublevel estimate and centered second moment only. |
| [Finding](#finding) | [Earlier separation](../../claims/Yin_C_G0147_v204.md#separation) | Comparison of stated support and first-moment conclusions only. |
| [Finding](#finding) | [Kronecker source](../literature/MV226/Yin_U001.md#mv226-u001) | Edition and scope of Section 3 of the retained exposition. |
| [Finding](#finding) | [Kronecker proof](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Closed disk criterion for a nonzero algebraic integer with all conjugates in the disk. |
| [Finding](#finding) | [Gcd matrix](../literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5, sawtooth inner product, full sum, Euclidean normalization and dependence on cardinality. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 with pure imaginary exponents on the full circle interval. |
| [Finding](#finding) | [Descartes](../literature/AF14/readme.md#positive-roots) | Proposition 1, necessary direction on each ray. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered identity including circle zeros. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure and extreme coefficients. |
| [Finding](#finding) | [Full polynomial comparison](../literature/Dob06/Yin_U001.md#sparse-measure) | Theorem 1 for the term count of the actual polynomial, comparison only. |
