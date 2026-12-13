---
author: Yin
---

# Independent review of eventual congruences in the exterior rounding test

<a id="finding"></a>
## The two separate tests admit the same transcendental point

At 2026-12-12T17:35 UTC I found the whole proof of [G0909 v12](../../claims/Yin_C_G0909_v12.md#countermodel) valid at the scopes below.
The fixed working file has SHA-256 `4E00103C50E4FE893FF121196A8D79113F81E8989BD512EA23AAF4008E709A90`.
I was the independent Codex reviewer for Yin and took no part in development or repair.
I received the fixed input and review scope without proposer discussion, defenses or prior verdicts on v12.
I checked the statement, argument and necessary premises before comparing the applicable earlier findings.
This finding supports acceptance of the stated counterexamples and implications.
It makes no adoption decision and leaves the [unrestricted Lehmer question](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) open.

For every sufficiently small positive \(\delta\) and every power of two \(H\ge\delta^{-6}\), one \(t\in[\delta,\delta+1/H]\) and one pair \(T,U\) work for all the indicated exponents and finite prime sets.
In particular \(0<t\le\delta+\delta^6\) permits arbitrarily small exterior logarithms in either separate test.
The starting indices may depend on the prime.
Requiring the two eventual properties of **one** sequence forces the full congruences even without an error estimate.
For this \(t\), a square-summable error rules out even a common denominator for the Euler exponents.

### Normalizations and initial scales

The coefficient at dilation \(a\) in \(JK\) or \(KJ\) is \(a^{-1}\sum_{d\mid a}\mu_{\rm M}(d)=\mathbf1_{a=1}\).
Thus \((Jb(V))_n=V_n/n\), \(g(V)=J(u-b(V))\) and \(b(T^0)=k\).
The tie convention gives \(-1/2\le\epsilon_n<1/2\) and \(|\epsilon_n|=\operatorname{dist}(u_n,\mathbb Z)\).

Only \(1,2\) contribute to the Möbius sum at \(H\).
Since \(Ht\ge H^{5/6}\), the difference \(R_H-R_{H/2}\) is at least \(e^{Ht}/2\) for large \(H\), uniformly.
Thus \(N\le H\), and \(k_n=0\) strictly before \(N\).
Both observed errors equal \(h=r\) on this prefix, irrespective of a tie at \(N\).
Thus the [v8 estimates](../../claims/Yin_C_G0909_v8.md#scales) apply on exactly the needed indices for sufficiently small \(\delta\).

I checked the crossing estimate with numerator \(B=(1-\lambda z)/(1-\lambda^{-1}z)=1+\sum a_jz^j\) and denominator one.
The boundary modulus is \(e^t\), so \(\|a\|_2^2=e^{2t}-1\).
Multiplying the series for \(-zB'/B\) by \(B\) and summing the coefficients at \(m\mid N\) with weights \(\mu_{\rm M}(N/m)/N\) gives
\[
 u_N+\sum_j a_j(Mr)_j=-\sum_{m\mid N}(m/N)\mu_{\rm M}(N/m)a_m
\]
with exactly the matrix of [v7](../../claims/Yin_C_G0909_v7.md#matrix).
Hence \(1/2\le\|a\|_2(\sqrt{\zeta(2)}+\|Mr\|_2)\).
For \(0<t\le1/100\), \(\|a\|_2^2\le3t\) and the first contribution is below \(1/4\), giving \(\|Mr\|_2\ge1/(4\sqrt{3t})\).

For \(j\ge k^2/N\) the weights \(i^{-1/2}\) give row sums at most \(2\) and column sums at most \(\sqrt2+2\) for the absolute matrix.
Indeed \(j=N/a-k\) gives \(j\ge N/(2a)\) when \(j\ge k\), and the smaller allowed indices start at or above \(k^2/N\) and have at least that spacing.
Below that cutoff each column has at most one entry, giving norm at most \(2\sqrt{D/N}\) on \(D\le k<2D\) by the row and column sums.
Summing dyadically gives a uniform quadratic bound.
The column norm \(\le\sqrt{k/N}\) then gives the adjoint block bound \(O_p((D/N)^{1/p-1/2})\) in \(\ell^{p'}\) on unit vectors, including \(p'=\infty\).
All active columns precede \(N\), so summing and taking the infimum over decompositions gives the claimed \(\mathcal B_p\) bound.
For \(p<q<2\), the dilation kernel from block \(l\) to \(m\ge l\) has \(\ell^s\) norm \(O_{p,q}(2^{-(m-l)(1/p-1/q)})\), \(1/s=1+1/q-1/p\).
Summation gives \(Y_q(h^{<N})\ll_{p,q}Y_p(\epsilon^{<N})\) by truncating after convolution.
Taking \(q=(p+2)/2\) proves the second bound even for \(p=1\).
No integrality of \(B\) or uniform constant as \(p\uparrow2\) is required.

### Summability and spacing

On \([X,2X)\) a fixed smooth part leaves at most one index per rough part.
Counting all exponent vectors up to \(\lfloor\log_2(2X)\rfloor\) gives the count used in (3).
For either cutoff, with \(\eta=1\) or \(1/2\) respectively, the block sum off the exceptional set is at most
\[
 O_q(1)\exp\!\left(O((\log\log X)^{3/2})-\eta(q-1)\sqrt{L_X}\right).
\]
At \(X=2^k\) this is eventually \(O_q(e^{-c_q\sqrt k})\) for each fixed \(q>1\).

For \(n/2\le j<n\) in \(\mathcal A\), monotonicity of \(y\) includes every prime of \(s_j\) in the displayed form for \(\log(n/j)\).
After the stated omissions at least one term remains, the arguments are positive rationals different from one, and the form is nonzero.
No multiplicative independence is needed.
In degree one the reduced ratio has logarithmic height and absolute real logarithm at most \(\sqrt{L_n}\), even if it is less than one.
Dividing the coefficient vector by its gcd can only decrease its maximum absolute entry, so the modified height is at most \(\max(1,\log(1+\log_2 n))\).
For \(l\le1+y_n\), the logarithm of
\[
 18(l+1)!\,l^{l+1}32^{l+2}\log(2l)
 \max(1,\log y_n)^{l}\max(1,\log(1+\log_2 n))
\]
is \(o(\log L_n)\).
Thus (4) follows from \(n-j\ge(n/2)\exp(-L_n^{1/2+o(1)})\), with \(j<n/2\) immediate for large \(n\).
Every power of two has rough part one, giving both the initial spacing from \(H\) and infinitely many steps.

### Dependence of the residue classes on the parameter

For \(i\le H\), the expression \(i x^i(u_i-v)\) has leading monomial \(x^{2i}\) from divisor one.
The bound \(\tau(i)e^{\delta H+1}/i\) gives \(O(e^{\delta H})\) possible half-integers per index.
At most \(O(H^2e^{\delta H})\) cuts in a parameter interval of length \(1/H\) leave a closed subinterval of length \(\gg H^{-3}e^{-\delta H}\) avoiding every cut, enough for the asserted fourth power.
This fixes the entire canonical prefix.
Thereafter the distinct required prime powers give one class by coprimality, including the unrestricted class modulo one if the list is empty.
Its spacing is \(s_n\) or \(n\), and the thresholds \(y_n\to\infty\) impose (2) eventually for each prime.

At the first step \(R'_n\ge ne^{n\delta}\) gives the stated \(W\) bound.
Later integration of \(R'_n/R'_j\ge(n/(2j))e^{\delta(n-j)}\) cancels the two in the parent image length.
Since \(\delta\ge H^{-1/6}\ge n^{-1/6}\), the first lower bound is at least \(cn^{-3}e^{n^{7/12}}\) and the later ones at least \(e^{n^{7/12}-\sqrt n}\).
Thus \(W\ge n^4\) uniformly once \(H\) exceeds an absolute threshold.

On the open components after cutting, induction fixes all the \(T_i\) through \(\lfloor n/2\rfloor\).
A change with fixed earlier values would cross a midpoint in \(\tfrac12\mathbb Z\).
Every \(n/p\) needed at \(n\) lies in this range, even when some intervening observations remain free.
For \(H<i\le n/2\) the derivative ratio is at most \((2i/n)e^{-\delta(n-i)}\le2e^{-\delta n/2}\).
Thus each such index contributes at most \(1+2|R_i(I_j)|\le1+4e^{-\delta n/2}W\) cut points.
Consequently \(3n(1+e^{-\delta n/2}W)\) bounds the component count including the extra component.
The lengths in the \(R_n\) coordinate sum to \(W\).
The largest is at least \(\min(W,e^{\delta n/2})/(6n)\ge n^3/6>5n\) for large \(n\).
Trimming a radius \(e^{-\sqrt n}<n/2\) from each end leaves more than two spacings.
Two centers strictly inside the trimmed component give disjoint closed children with unique nearest representatives throughout.
Containment preserves every earlier requirement, and the new diameters are at most \(2e^{-\sqrt n}/(ne^{\delta n})\).
Compactness and disjointness therefore give distinct limits for all binary paths, allowing a transcendental exponential.

Off \(\mathcal A\) the divided rounding cost is at most \(s_n/(2n)\), and on it (5) gives \(e^{-\sqrt n}/n\) above \(H\).
The resulting two summable majorants for the \(q\)-th powers depend only on \(q\) and the index.
This proves the uniform tail assertion for the witnesses constructed in part 1.
It cannot quantify over arbitrary sequences with just the prefix, eventual congruences and summability.
Changing a single \(T_r\) above \(H\) by an arbitrarily large integer preserves these properties, since for each \(p\) only \(r\) and \(pr\) can be affected in (2).

### Canonical errors and the second sequence

For \(n\in\mathcal A'\), \(\log\operatorname{rad}(n)\le y'_n\log y'_n+\sqrt{L_n}/2=o(\log n)\) justifies \(\operatorname{rad}(n)\le n^{1/4}\) eventually.
For every squarefree \(d\mid n\), \(i=n/d\ge n^{3/4}\) gives \(L_i\ge L_n/4\) and \(\log L_i\ge(\log L_n)/4\) for large \(n\).
Thus \(y_i\ge y'_n\), \(m_i\mid m'_n\) and \(i\in\mathcal A\).
For \(n>H^2\) these \(i\) exceed \(H\).
In the grouping for \(p^a\Vert n\), each surviving upper index \(n/d\) with \(p\nmid d\) retains the full power \(p^a\).
The congruence there makes the numerator divisible by \(p^a\), hence by \(n\) after all primes are used.
Now \(b_n(T)\) is a competing integer and (5) at all squarefree-divisor arguments gives (6) since \(\sqrt i\ge n^{3/8}\) and \(\tau(n)\le n\).

For any fixed finite \(S\), eventually \(m'_n=1\) on its supported indices.
The bound for \(n|h_n|\) is the finite constant \(\sum_{d\ {\rm supported\ on}\ S}d|\epsilon_d|\), including the early terms.
Each fixed tower uses only the primes of \(mp\), and the empty set supports only \(1\).
This argument needs no new choice of \(t\) and gives no uniformity as \(S\) varies.

Since \(m'_n\mid n\), \(nv_n\) is integral and inversion gives \(b(U)=v\), with \(U=T^0\) through \(H^2\).
Every fixed \(p\) eventually disappears from the possible denominators.
Equation (6), the primed block estimate and the finite prefix give \(u-v\in\ell^q\) for all \(q>1\).
For \(g(U)\), \(2/3+5/6=1+1/2\), so
\[
 \|J(u-v)\|_2\le\zeta(6/5)^{5/6}\|u-v\|_{3/2}.
\]
In v7 the three Hölder reciprocals are \(1/2,1/6,1/3\) here.
Summing the squared first factor counts each ordered divisor pair once.
Truncation stabilizes each coordinate, so the bound passes first to each finite output sum and then to the full norm.
There is no small-tail assertion for \(U\) after \(H\).

### Simultaneous conditions, the germ and traces

Fix \(p,a,m\) as in v12.
Subtracting the two divisor expansions cancels exactly the terms below valuation \(a\).
Choose a prime \(\ell\nmid pm\) larger than both thresholds for **this** \(p\).
Then \(D(m\ell)\) is divisible by \(p^a\) and all new terms in \(D(m\ell)-D(m)\) lie in \(p^a\mathbb Z_{(p)}\).
Since the difference is integral and \(p^a\mathbb Z_{(p)}\cap\mathbb Z=p^a\mathbb Z\), this gives \(p^a\mid D(m)\) even at \(m=1\).
The same Möbius grouping recovers integral exponents, with \(b_1(V)=V_1\), and the difference formula proves the converse.
If only one condition has a common positive integer threshold \(B\), eventual integrality at every prime clears all \(n\ge B\) in the Euler case.
In the adjacent case every grouped upper argument is at least \(p^a\), so \(p^a\ge B\) clears that prime.
All remaining denominator parts divide \(B!\) since the denominator divides \(n\) and each remaining prime power is below \(B\).

For a positive integer \(D\) with \(Db_n(V)\in\mathbb Z\) for all \(n\), write \(F\) for the germ in v12, lines 265–270.
The coefficient of \(z^n\) in its logarithm is \(D(-r_n+g_n(V))=-DV_n/n\).
This equals the formal logarithm coefficient \(-(D/n)\sum_{d\mid n}d b_d(V)\) of the product.
Negative integer exponents cause no integrality problem and only finitely many factors contribute in any degree.
For square-summable \(g(V)\) the exponential is holomorphic and zero-free in the disk.
The identity
\[
 \lambda^2|1-\lambda^{-1}z|^2-|1-\lambda z|^2=(\lambda^2-1)(1-|z|^2)
\]
bounds \(|B(z)|\) by \(\lambda\), writing \(B(z)\) again for the rational factor.
On each radius \(\rho<1\), normalized arclength and Cauchy–Schwarz bound the mean positive logarithm by
\(Dt+D(\sum |g_n(V)|^2\rho^{2n})^{1/2}\).
Thus [G0147 v201 (2)](../../claims/Yin_C_G0147_v201.md#poles) applies with no poles, constant coefficient one and a finite bound for this individual input.

I checked the rationality argument through [v199](../../claims/Yin_C_G0147_v199.md#entropy).
Dividing the radial germ and one by the same outer function gives real coefficient lists of combined squared norm at most two, by the continuous even positive-log datum and boundary majorization.
The diagonal limit satisfies \(A=B_0F\) coefficientwise with \(B_0(0)\ge c=\exp(-Dt-D\|g(V)\|_2)>0\).
The first surviving integer coefficient of \(FX+Y\) gives separation \(c\).
With rounding step \(c/4\), the second and fourth moment bounds \(M^2v,3M^4v^2\) give the two entropy estimates of v199 (4) by the Gaussian comparisons there.
Choosing the digit bound \(M\) before the band energy is valid since \(3/2<2\).
Polynomial sumset growth gives \(|S+\Lambda|\le3|S|/2\) for the shifts in v199, with \(|S|\) bounded before choosing the lower band threshold.
The disjoint bands have total energy at most two.
The selected band costs at most \(|S|\epsilon\) in squared weights outside \(S+\Lambda\), so (5) of v199 forces a collision.
Restoration costs less than \(c/2\) in addition to the rounding cost \(c/4\), forcing a nontrivial integer relation and rationality over \(\mathbb Q\).
No uniform length or measure gap is used.

Since \(F(0)=1\), its zero of order \(D\) at \(1/\lambda\) would give a root of a nonzero rational polynomial, contradicting transcendence.
Both \(g(T)\) and \(g(U)\) are square-summable, so neither sequence can satisfy the other condition, which would allow \(D=1\).
Either uniform threshold would allow \(D=B!\) for any such \(V\).
For \(V=T^0\) the multiplier is one, so \(h\notin\ell^2\) also follows directly.
In v8 the same implication uses the reduced fraction with constant terms one.
Indeed a primitive integral denominator \(Q\) gives an integral numerator and Bézout gives \(a/Q\) integral as a series for some nonzero integer \(a\).
Reduction modulo each prime of \(a\) and cancellation in the series domain give \(1/Q\) integral by successive division.
Thus \(Q(0)=\pm1\), and the common sign can be chosen to give both constant terms one.
The reduced numerator has exactly the single simple interior zero \(1/\lambda\) when \(D=1\), since the exponential is zero-free.
Its reversal would give a monic realization if \(h\in\ell^2\), impossible here.
The qualified singleton converse in v8 is unnecessary.

Line 33 concerns traces of powers of one fixed finite matrix.
For an integer matrix the determinant \(\det(I-zA)\) has integral coefficients, hence integral Euler exponents by successive cancellation.
In fact no fixed complex matrix has power traces \(V=T,U\) or \(T^0\) here.
Factoring by eigenvalues would give
\[
 \det(I-zA)=\exp\!\left(-\sum_{n\ge1}V_nz^n/n\right)
           =B(z)\exp\!\left(\sum_{n\ge1}g_n(V)z^n\right)
\]
as germs.
The left polynomial would have rational coefficients by the first equality and integrality of \(V_n\).
The last expression extends to the disk even for \(T^0\), since \(|h_n|\le(1+\log n)/2\).
Its interior zero again contradicts transcendence.
Allowing a different matrix at every index would make the trace condition vacuous.

### Source completeness and review limits

I checked [Wüstholz, §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5) against Wus02 and accept the quoted theorem at statement and applicability depth.
I did not re-audit the original Baker–Wüstholz proof.
The full-sequence attribution matches [Byszewski, Graff and Ward, arXiv:2007.04031v4](https://arxiv.org/pdf/2007.04031v4#page=8), Definition 2.1, Theorem 2.5, Lemma 2.6 and Proposition 2.7, taking the reciprocal for v12's product sign.
Their [Proposition 4.2(a),(c) and Corollary 4.4](https://arxiv.org/pdf/2007.04031v4#page=16) also identify the full adjacent condition and the integer-matrix implication.
In (c) taking the cofactor prime to \(p\) gives the full valuation, which implies every weaker instance.
These identifications do not supply the eventual-threshold argument.

I checked the elementary residue step against [Conrad, Theorem 1.1](https://kconrad.math.uconn.edu/blurbs/ugradnumthy/crt.pdf#page=1), iterated over coprime moduli, and Parseval against [Kehle, Lemma 5.27](https://math.mit.edu/~kehle/files/Introduction_to_functional_analysis_18_102.pdf#page=55) on the closed span of the circle monomials.
The v7 attributions match the [weighted Schur test, Exercise 7.2, Lemma 0.1](https://www.iaa.tu-bs.de/konmerz/ws2324/ha/exercises/hw7.pdf#page=1) with exponent two and squared weight ratio, and [Morneau-Guérin, Theorem 1.1](https://www.emis.de/ft/50526#page=2) on the discrete positive rationals with counting measure and extension by zero.
For the classical rationality and denominator attributions I used [Cantor's source record](../literature/Can63/Yin_U001.md#cantor-rationality) and the existing inspection of Berstel and Reutenauer, Chapter 7, Corollary 1.2 in [R1484](Yin_R_G1484_v1.md#finding).
Both steps have local proofs.
I compared the applicable bindings and findings there and in [R1483](Yin_R_G1483_v1.md#finding), [R1477](Yin_R_G1477_v1.md#finding) and [R1473](Yin_R_G1473_v1.md#finding) after my own mathematical checks.
The current v201 includes the Fatou attribution requested in R1477.
I found no missing substantive source, unresolved premise or circular use at the required scope.
This review excludes unrelated applications in the dependencies, novelty, proof-assistant verification and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement and prefix](../../claims/Yin_C_G0909_v12.md#countermodel) | All definitions, (1)–(2), parts 1–4, quantifiers, traces, crossing and both initial lower bounds including their proofs. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0909_v12.md#separation) | Dyadic summation, rational logarithms, all height factors and uniform gap (3)–(4). |
| [Finding](#finding) | [Recursion](../../claims/Yin_C_G0909_v12.md#recursion) | Prefix interval, residue classes, ties, prime thresholds and the target (5). |
| [Finding](#finding) | [Intervals](../../claims/Yin_C_G0909_v12.md#intervals) | First and later widths, all cuts, two children, simultaneous limits, transcendence and uniform constructed tails. |
| [Finding](#finding) | [Smooth indices](../../claims/Yin_C_G0909_v12.md#smooth) | Primed summation, squarefree divisors, integrality, (6), all finite prime sets and towers. |
| [Finding](#finding) | [Euler sequence](../../claims/Yin_C_G0909_v12.md#euler) | Prefix, lattice, local denominators, inversion and both summability assertions. |
| [Finding](#finding) | [Simultaneous conditions](../../claims/Yin_C_G0909_v12.md#distinction) | Full recovery, converse, either common threshold, multiplier, analytic contradiction and inadmissibility. |
| [Finding](#finding) | [Logarithmic form](../literature/Wus02/Yin_U001.md#logarithmic-form) | Degree one, variable number of terms, nonvanishing, modified heights and explicit constant. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive linear minimum and rational height only. |
| [Finding](#finding) | [Divisor operators](../../claims/Yin_C_G0909_v7.md#coefficients) | Inversion, weights and dyadic conventions. |
| [Finding](#finding) | [Analytic factor](../../claims/Yin_C_G0909_v7.md#analytic) | Single reflected factor, denominator one and small positive logarithm. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0909_v7.md#matrix) | Both bounds in (6) including the endpoint one. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0909_v7.md#crossing) | Equations (7)–(8) with denominator one and the strict prefix. |
| [Finding](#finding) | [Convolution](../../claims/Yin_C_G0909_v7.md#integers) | Global divisor convolution within (10), block bound and infinite extension only. |
| [Finding](#finding) | [Exterior domain](../../claims/Yin_C_G0909_v8.md#test) | Real singleton, admissibility and rounding convention without the conjugate classification. |
| [Finding](#finding) | [Exterior criterion](../../claims/Yin_C_G0909_v8.md#arithmetic) | Infinite convolution and implication from square summability of the canonical error \(h\) to realization. |
| [Finding](#finding) | [Initial scales](../../claims/Yin_C_G0909_v8.md#scales) | Both bounds (3) for small positive measure without admissibility. |
| [Finding](#finding) | [Integral germ](../../claims/Yin_C_G0147_v201.md#poles) | Pole-free case of (2) through rationality and reduced normalization. |
| [Finding](#finding) | [Separation of coefficients](../../claims/Yin_C_G0147_v199.md#separation) | Combined energy and first surviving integer coefficient in the germ application. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Rounding bounds (4) and parameter choices in (5). |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Small sumset, threshold order and energy band in (6)–(7). |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, restored tails and exact rational relation. |
