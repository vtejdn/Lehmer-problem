---
author: Yin
---

# Independent review of logarithmic separation for signed exterior lists

<a id="finding"></a>
## Finding on G0917 v18

At 2026-12-12T19:14 UTC I found no mathematical gap in the full proof of G0917 v18.
Under the signed-list assumptions, (1) and the absolute large-\(A_0\) threshold, (3) forces \(\|\eta\|_{\rm TV}\ge A_0/(100b_*)\).
In particular (2) holds with lower bound \(A_0/(200b_*)\) for the corrected logarithm.
The supplementary estimate (13), the Salem bound (14) and the other power specializations hold under their respective hypotheses.
I recommend acceptance at this scope.
No assessment or Task decision is made here.

I was the separate reviewing agent for Sheng Yin and took no part in developing or repairing the proof.
I received the [fixed candidate](../../claims/Yin_C_G0917_v18.md#separation) and the review instructions without proposer discussion, development summaries or defenses.
The working text reviewed on 2026-12-12 has SHA-256 `5EA4A8223754791225A6480B613F93F835FE92044D900818F03D292AD1489406`.
I formed my findings from the statement, argument and necessary inputs before consulting the earlier project review findings identified below.
I checked the estimates analytically, including their uniformity when the number of points, weights, angle representation and radial gap all vary.

Write \(A=A_0\) and \(X=\exp(\epsilon A)\).
The threshold is absolute under (1), with \(100A\le L\le X\).
The sign condition concerns every surviving point at the top after one common choice of orientation.
A tie of opposite signs there is excluded.
There is no fixed bound on the multiplicities, but their weighted sum \(S\) is constrained by (1).
The arbitrary cyclotomic factors and real center remain outside that budget.
Inversion interchanges the correction factors and sends \(w\) to \(-w\), preserving the norm.

### From the logarithm to the finite moment condition

The reversal of a monic polynomial is the product of \(1-\alpha z\) over its roots.
The denominator thus has an integral inverse series, and eliminating each successive nonconstant coefficient by an integral power of \(1-z^h\) leaves earlier coefficients unchanged.
Applying \(-z\,d/dz\) to the formal logarithm gives \(t_n=\sum_{h\mid n}hm_h\).
Hence \(\sum_{d\mid n}\mu_{\rm M}(d)(t_{n/d}/(n/d))/d=m_n\), including the sign of a denominator factor.
This uses the reversal argument of [G0917 v13](../../claims/Yin_C_G0917_v13.md#bands) without its Salem or energy hypotheses.
The reciprocal-root convention in [G0904 v176](../../claims/Yin_C_G0904_v176.md#integrality) is unnecessary for a reversed product.

With \(z^{-n}\) in the integral, one factor \(\log|z-\alpha|\) contributes \(-\bar\gamma^n/(2n)\) for the folded \(\gamma\) of [G0909 v7](../../claims/Yin_C_G0909_v7.md#coefficients).
Conjugation invariance converts the signed sum to the one using \(\gamma^n\).
The radial series converges in \(L^2\) at radius one by square summability of \(1/n\), with the pointwise limit away from the zero identifying the logarithm.
Constants from reflection and centering disappear at positive frequencies.
Only exterior points contribute a difference, exactly
\[
  (\lambda_i^n-\bar\lambda_i^{-n})/n
  =e^{\mathrm i n\theta_i}\int_{-u_i}^{u_i}e^{nv}\,dv.
\]
Common factors cancel and cyclotomic roots contribute no difference.
Thus \(y_n+R(n)=t_n/n\) for \(\eta=-2f\,d\nu\), with variation \(2\|f\|_1\).
This explains the change from \(100\) to \(200\) in (2).
For a signed list satisfying the hypotheses, the stronger measure argument requires (3) only on the specified prefix and uses no polynomial realization of the list.

### The common step and the separating polynomial

The box argument uses a positive index difference \(a\le Q^r\) even if some multiples coincide.
For \(q=2M_0a\) it gives residuals at most \(1/Q\) in turns before applying the integer vectors, hence \(|\phi_i|\le2\pi W_0/Q\).
As \(Q^r\le e^{0.04L}\), the ceilings give
\[
  2G^{1/8}\le qG\le4e^{-0.085L}\le e^{-0.08L},\qquad
  k(qG+\max|\phi_i|)\le X e^{-8A}+2\pi X^2e^{-3A}\le\delta .
\]
This excludes the principal-argument cut on conjugate pairs and even \(q\) gives zero phase for either real direction.
The representation with \(r=k\) uses the coordinate vectors.

Since \(L,k,W_0,S,\log(G/\Delta)\le X\), we have \(B_0=O(X^2)\), so \(100L\le B_0\le X^3\) and \(100kB_0\le D\le X^5\) eventually.
Rounding gives \(B_0\le Gn_0\le B_0+qG+G\le2B_0\), so \(kn_0\le N_0\).
Also \(x_*=n_0/q\le B_0G^{-1/8}\le e^{0.14L}\) and \(\log N_0\le L+\log(2kB_0+G)\le2L\).
All these bounds are uniform in \(r\).

For \(v=\Delta/G\in(0,1]\), a retained node of negative weight has modulus at most \(e^{-v}\le1-v/2\).
The interval for \(\rho\) has length \(v/8\) and at most \(k+1\) gaps, so the midpoint of a longest gap has distance at least \(h\) even from moduli outside the interval.
The factor \(t\) also has modulus at least \(3/4>h\).
At a node \(z\), substitution of \(\chi(z)=0\) reduces the integrand to \(1/(t-z)\).
Taking the complement of the interior indicator and including the zero node therefore gives \(P_0(0)=0\) and selects precisely the outer nodes, including repetitions.
Only this interpolation mechanism from [G0147 v107](../../claims/Yin_C_G0147_v107.md#filter) is used.

The coefficient length of \(\chi\) is at most \(2^s\), and dividing each monomial difference costs at most \(s+1\) for \(|t|\le1\).
The contour factor after normalization is \(\rho\le1\) and \(|\chi(t)|\ge h^{s+1}\) on the contour.
Thus the length is at most \(1+(s+1)2^sh^{-s-1}\le(4/h)^{k+2}=e^{B_0/100-L}\).
Every selected weight is positive and at least one is present, so the weighted value is an integer at least one.
The triangle inequality now gives (6) with \(1\le j\le s\), also for \(s=1\) or no negative weights.

### The entire phase, curvature and twisted sum

At \(x=m+1/q\) the angular expression inside the parentheses in (7) is \(\theta_i+m\phi_i\), congruent to \((qm+1)\theta_i\).
The multiplier \(j/d\) is integral and the radial exponent is exactly \(nv/d\).
Conjugate terms pair for every real \(x\), and a negative real point retains the constant sign \((-1)^{j/d}\).
Consequently \(F\) is real throughout the interval, with the claimed values on the progression.

As a cancellation test for this identity, take the four points \(e^G\mathrm i^\ell\), \(0\le\ell<4\), of weight one and \(e^{G/4}\) of weight \(-1\) in the abstract list.
Odd \(n_0\) permutes the four normalized nodes, so the first three sums in (6) vanish and \(j=4\) is forced.
Writing \(J_u(h)=\int_{-u}^u e^{hv}\,dv\) and \(h=qm+1\), one gets
\[
  R(4h)-R(2h)/2
    =4J_G(4h)-J_{G/4}(4h)+J_{G/4}(2h)/2 .
\]
The term with \(d=4\) vanishes by Möbius weighting.
The last term tests the sign and reciprocal factor on a point omitted from interpolation.

Put \(T_*=Gn_*\) and \(b=b(j)=\sum_{d\mid j}|\mu_{\rm M}(d)|/d\le1+\log k\).
By (6) the signed sum of the ordinary retained powers in the \(d=1\) term has modulus at least
\[
 e^{T_*-B_0/100}/n_*\ge e^{0.97T_*}
\]
since \(\log n_*\le2L\) and \(T_*\ge B_0\ge100L\).
The reflected terms there cost at most \(2S/T_*\).
All other \(d=1\) terms and every \(d>1\) term together cost at most \(2bS e^{T_*/2}\), using the integral length \(2u_i\) even for arbitrarily small \(u_i\).
Since \(bS\le X^2\), the two errors together are less than half the leading lower bound and \(|F(x_*)|\ge e^{B_0/2}\).

Differentiation under the finite sum of compact integrals multiplies each integrand by \(\lambda=(j/d)(qv+\mathrm i\phi_i)\) per derivative.
The absolute integrated weight at zero is at most \(2bS\), \(|\lambda|\le\delta\) and \(\Re\lambda\le kqG\).
These give the two initial bounds and \(|F''|\le2bS e^2\delta^2<\delta\) through \(2/\delta\).
If this curvature threshold were never exceeded through \(x_*\), twice integrating would bound \(|F(x_*)|\) by \(2X^2(1+e^{0.14L})+e^{0.28L}/2<e^{B_0/2}\).
Continuity thus supplies the first hit \(t>2/\delta\) and \(|H|\le1\) on the full rescaled interval.

The coefficient of each rescaled exponential includes \(\delta^{-1}\lambda^2e^{\lambda t}\).
In absolute integral the cost is at most \(2bS\delta e^{2kB_0}\) since \(qGt\le Gn_0\).
For \(|y|\le1\), \(|\lambda/\delta|\le1\), the degree \(D\) exponential tail is at most \(e/(D+1)!\) and its differentiated tail at most \(e/D!\).
The larger total error is bounded by \(6bS\delta e^{2kB_0}/D!\le12e^{(2-100\log 2)kB_0}<1/100\).
In particular no bound on the unrescaled coefficients independent of \(t\) has been assumed.

For the resulting polynomial of norm at most two, the cosine coefficients have modulus at most four.
The change of variables contributes \(2/|\sin v|\) and \(|\sin(lv)|\le l|\sin v|\) gives the bound \(8\sum_{l=1}^D l^2\le8D^3\), extending by continuity to the endpoints.
Thus \(\|H'\|_\infty\le9D^3\) and \(H\) varies from its endpoint by at most \(9/40\) over length \(\delta h_0\).
This gives constant sign and the bounds \(\delta/2\le |F''|\le\delta\).
The left endpoint is positive and the right margin of two allows all forward differences.
Counting integers gives \(M\ge h_0-3\ge h_0/2\ge e^{(1-15\epsilon)A}/80\ge e^{0.99A}\), with \(j(qm+1)\le n_*\).

For any twist the consecutive increments differ by the integral of \(F''\) over two successive unit shifts, with triangular weight of mass one.
They are monotone in a range of length at most \(h_0\delta<1/2\).
At most \(1+4/\sqrt\delta\) lie within \(\sqrt\delta\) of an integer for large \(A\).
On each remaining segment between integers, both the endpoint sizes and variation of \(1/(\mathrm e(v)-1)\) are \(O(\delta^{-1/2})\), by integration of the inverse squared distance.
There are boundedly many segments, so telescoping the forward differences by summation by parts proves (8) on the whole interval for either sign of curvature.
Even with the extra \(M\sqrt\delta\) term the relative bound is \(O(e^{-A/2}+e^{-0.49A})\), allowing the coefficient one at exponent \(-0.48A\).

### Sieve weights, remaining divisors and the contradiction

I checked [Ked07, Theorem 4, p. 3](https://kskedlaya.org/18.785/errorbounds2.pdf#page=3) against the [source unit](../literature/Ked07/Yin_U001.md#siegel-walfisz).
I accept the prime-counting statement for modulus and residue one, exponent three and fixed auxiliary parameter one.
The totient is one and no progression theorem with growing modulus is needed.
I did not audit its source proof or extract a numerical threshold.
Partial summation gives the reciprocal-prime formula since the endpoint error tends to zero and the error integral converges like \(\int^\infty dx/(x\log^3 x)\).
Expansion of the logarithms costs \(O(\sum_p p^{-2})\) and gives both products.
For \(b_*\) the primes above \(Y=\max(2,\log k)\) cost at most \(\log k/(Y\log 2)\) in the logarithm.
This proves the claimed double-logarithmic bound including \(k=1\).

Deleting primes dividing \(q\) increases the lower product and never removes a possible divisor of \(qm+1\).
The limit \(\log 2<1\) allows a fixed \(Y_0\) above which all the block reciprocal sums are at most one.
For \(\omega_i>0\) the even truncation equals \(\binom{\omega_i-1}{l_i}\le E_i\), and at zero \(U_i=X_i=1\).
Telescoping with the exact small-prime indicator proves (9).
In particular a bad index with \(\omega_i=l_i+1\) can have \(U_i=1\), so bounding its weight matters.

In the uniform residue model the Chinese remainder theorem gives independent prime events of probabilities \(1/p\).
The block avoidance probability is at least \(e^{-2}\) and the elementary symmetric sum for \(\mathbb E_0 E_i\) is at most \(1/(l_i+1)!\).
Relative to avoidance, each excess is at most \(e^2/(l_i+1)!\).
Their sum is bounded by \(e^2(156/155)/11!<10^{-4}\), proving both expectation bounds by block independence.
Each squarefree \(d\) specifies all the selected subsets and, in \(W'\), the unique block at level \(l_i+1\).
Thus the absolute coefficients are at most one.
The exact last block costs a fixed factor and \(\sum_{i\ge0}(11+2i)2^{-i}=26\), so each expansion has at most \(z^{30}\) terms supported through \(z^{30}\).
Coprimality with \(q\) gives one class modulo each \(d\), hence total counting error \(O(z^{30})=o(MV_z)\) as \(V_z\gg1/A\).
This gives \(0.9\) and \(0.01\) in (10).
Each class indicator costs one in total absolute Fourier coefficients, yielding (11) uniformly without an additional factor of \(d\).

Suppose \(V=\|\eta\|_{\rm TV}<A/(100b_*)\).
Symmetrizing the complex measure by conjugation and reflection replaces each coefficient by its real part and preserves (3) since \(R\) is real.
It suffices to keep the original variation \(V\) as an upper bound.
The pushforward for \(d\mid j\) tests \(z^{-j/d}z^{-mjq/d}=z^{-n/d}\), so \(\widehat{\eta_*}(m)=w_m\) with variation at most \(bV\).
This identity holds also at bad indices.

On good indices \(j\le k\le X<z\) gives \(\gcd(j,qm+1)=1\).
Splitting a squarefree divisor as \(d b'\) gives the full \(F+w_m\) for \(b'=1\).
For \(b'>1\), \(Gn/(db')\le2kB_0/z\le2X^4/z=o(1)\), whence the radial term is bounded by \(3S\).
There are at most \(2L/\log2\) distinct prime factors of \(qm+1\).
Even summing all prime powers, the reciprocal tail is at most \(\exp(O(L/z))-1=O(L/z)\).
Thus the distance in (12) is \(O(b(V+3S)L/z)=O(X^3/z)=o(1)\) under the assumed strict variation bound.
This uses no condition on the divisors at bad indices.

The real part of the phase exponential is at least \(1-o(1)\) on good indices by (12) and at least \(-1\) elsewhere.
Thus (10) gives a real part of the weighted sum at least \(((1-o(1))0.9-2(0.01))MV_z\ge0.8MV_z\).
The measure exponential converges absolutely by submultiplicativity of variation and has coefficients \(\mathrm e(w_m)\) by multiplicativity under convolution.
Integrating (11) with twist \(-\arg z'/(2\pi)\) at a circle point \(z'\) costs at most \(e^{2\pi bV}\le e^{2\pi A/100}\).
Since \(0.03-0.48+2\pi/100<-0.38\), the resulting bound is \(o(MV_z)\).
This proves the variation assertion and (2) with the stated non-strict inequalities.

### Supplement and specializations

For \(M=N_0\) the extra radii satisfy \(M u_i'\le1/5+G/(10kB_0)<1\).
The functions \(s\mapsto\psi(s)e^{vMs}\) have uniformly bounded derivatives through order two on fixed compact support.
Sampling at \(n/M\) gives \(O(M)\) coefficients of bounded size and second differences of size \(O(M^{-2})\).
Multiplication by \((1-e^{\mathrm i t})^2\) takes second differences, giving a kernel bound \(O(\min(M,1/(Mt^2)))\) on \(0<|t|\le\pi\).
Splitting at \(|t|=1/M\) gives the uniform \(L^1\) bound.
Translation by \(-\theta_i'\) multiplies the coefficient at \(n\) by \(e^{\mathrm i n\theta_i'}\), the required sign.
Since the cutoff equals one through \(N_0\), integrating and adding these measures supplies exactly the missing radial differences on the entire prefix at cost at most \(CS'\).
The first list alone determines (1) and the threshold.
This proves (13) for any finite supplementary list meeting the radius and symmetry conditions.
For bounded \(S'\) the cost is negligible compared with \(A/b_*\), since \(\log k\le\epsilon A\) implies \(b_*\ll1+\log(2+A)\).

Full powering preserves monicity and integrality by symmetric polynomials, with constant term of modulus one by the product of roots.
Only exponent \(E\) reaches \(Eg\), and all contributions there have the chosen positive sign.
Survivors of negative weight have logarithmic radius at most \((E-1)g\), giving \(\Delta\ge g\) and \(\log(G/\Delta)\le\log E\) also when \(E=1\).
Counting before collisions gives \(k\le Js\) and the triangle inequality gives \(S\le\mu\sum_e e|c_e|\).
Each survivor has a representative with log radius \(eu\) and angle \(e\theta\) modulo \(2\pi\).
The common step controls the principal argument after multiplication by \(q\), with vector norm at most \(E\) on the original \(J\) slots, or one on the \(k\) survivors.
Neither choice assumes degree preservation for a minimal polynomial of a power.

For a Salem minimum the sole exterior root is positive, so distinct exponents give distinct radii, \(k=s\), \(g=\mu\), and one zero angle suffices with \(W_0=1\).
With \(H=\log(1/\mu)\), the budget in (14) bounds the left side of (1) by \(O(1+B+H+e^{10^{-8}H})\), whereas \(X\ge e^{10^{-7}(1-10^{-8})H}\).
Thus (1) holds eventually for each fixed budget, and \(s\le E\) and \(L\ge(1-10^{-8})H\) give (14) uniformly over the corrections and centers.

For \(1\le a<b\), \(G=\beta=b\mu\), \(\Delta=(b-a)\mu\), \(k=2\), \(b_*=3/2\) and \(S=(a+b)\mu\le2\beta\).
The gap term \(\log(b/(b-a))\le\log b\le\beta^{-10^{-8}}\) is absorbed by \(X=\beta^{-10^{-7}}\).
This gives order at least \(\log(1/\beta)\) even for \(a=b-1\).
For example, conditionally as \(\mu\to0\), \(b=\lfloor\mu^{-2/3}\rfloor\) and \(a=b-1\) meet this test but have \(\Delta=\mu<\beta^2\).
The [v16 comparison](../../claims/Yin_C_G0917_v16.md#separation) beyond the displayed sufficient range for \(\log b\) retains its own small-\(\beta\) and \(\Delta\ge\beta^2\) requirements.
Indeed that spacing itself implies \(\log(G/\Delta)\le L\).
The growing-\(J\) example follows with \(r=J\) since \(A/\log L\to\infty\), \(k=O(J)\) and the weight and exponent budgets are bounded.

### Source coverage and limits

The following identifications explain the established methods used in the local calculations.

- [BGW21, arXiv v4, §2.2, pp. 6–8](https://arxiv.org/pdf/2007.04031v4#page=6) gives the divisor transform \(B\), equation (2) and Lemma 2.6.
  With input \(t_n\), its generating series \(1-\sum c_n z^n\) is the reversed quotient and \(B(t)_n=m_n\).
- [EPF26, PDF p. 8](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) gives Dirichlet simultaneous approximation for the \(r\) scaled angles, with common denominator at most \(Q^r\) and residual at most \(1/Q\).
  The integer-box proof supplies the step directly.
- [Sha04, §1.1, pp. 1–2 of the linked text](https://www.damtp.cam.ac.uk/user/na/people/Alexei/papers/markov.pdf#page=1) gives the sharper \(D^2\) Markov bound on \([-1,1]\), hence \(4D^2\) for norm two on \([-1,0]\).
- [GK91, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8) matches the real shifted and linearly twisted phase with second derivative of absolute value between \(\delta/2\) and \(\delta\).
  Its half-open integer-endpoint convention allows separating the first summand at cost one.
- [For23, Lemma 2.2, p. 16](https://ford126.web.illinois.edu/sieve2023.pdf#page=16) and [Lemma 3.1 and (3.1), p. 30](https://ford126.web.illinois.edu/sieve2023.pdf#page=30) give the even block truncations and one-block excess for the part of \(qm+1\) supported on the sieving primes.
  The exact small block can be factored out.
  The [Mertens product on p. 6](https://ford126.web.illinois.edu/sieve2023.pdf#page=6) agrees with the product estimate after setting \(x\) there equal to the square of the cutoff.

I checked the cited passages at statement or method scope and checked the adaptations above directly.
BGW21 and EPF26 supply additional attribution for the locally proved identities and approximation.
I found no unresolved source premise at the scope used.
I did not audit the external works in full or assess novelty.

After the independent checks I compared the relevant arguments and bindings in [R1250](Yin_R_G1250_v1.md#finding), [R0562 v1869](Yin_R_G0562_v1869.md#finding), [R1483](Yin_R_G1483_v1.md#finding), [R1360](Yin_R_G1360_v1.md#finding), [R1450](Yin_R_G1450_v1.md#finding) and [R1461](Yin_R_G1461_v1.md#finding).
Their applicable scopes agree with the Euler, reflection, interpolation, progression and comparison uses above.
The [v17 hypothesis](../../claims/Yin_C_G0917_v17.md#separation) requires a gap of at least \(C_Jg/\log(1/g)\) for fixed exterior count.
Neither its angular matching result nor its curvature argument is required here.
No earlier verdict supplies the new estimates.

The conclusion concerns the specified logarithmic norms and finite moment obstruction.
It supplies neither a shrinking Salem sequence nor an unrestricted upper bound on the corrected norm.
The angle budget or smallness of \(G\) can fail.
This finding does not decide the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [Yin's individual Task](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0917_v18.md#separation) | Entire signed-list statement, orientation, angle representation, (1), uniformity, both bounds in (2) and unrestricted corrections and centers. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0917_v18.md#moments) | Complex measure assertion (3), prefix, signed Euler inversion, folded Fourier coefficients and deduction of (2). |
| [Finding](#finding) | [Step](../../claims/Yin_C_G0917_v18.md#step) | Simultaneous approximation, even step, branch conventions, ceilings and all bounds in (4) and (5). |
| [Finding](#finding) | [Filter](../../claims/Yin_C_G0917_v18.md#filter) | Radial separation, repeated nodes, coefficient length, positive integer and the full range of (6). |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G0917_v18.md#curvature) | Entire phase (7), all divisors of the multiplier, growth, derivatives, first hit, Taylor tails, polynomial estimate, integer interval and uniform (8). |
| [Finding](#finding) | [Sieve](../../claims/Yin_C_G0917_v18.md#sieve) | Prime products, divisor weight, block construction, exact small primes, counting errors and estimates (9)–(11). |
| [Finding](#finding) | [Contradiction](../../claims/Yin_C_G0917_v18.md#contradiction) | Real symmetrization, shifted measures, all remaining divisors, (12), good and bad weights, convolution and final constants. |
| [Finding](#finding) | [Supplement](../../claims/Yin_C_G0917_v18.md#diffuse) | Radius cutoff, kernel norm, translation, signed measure addition, (13) and bounded supplementary budget. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0917_v18.md#powers) | Full powers, collisions, both angular budgets, Salem estimates including (14), adjacent pairs, comparison range and growing exterior count. |
| [Finding](#finding) | [Euler coordinates](../../claims/Yin_C_G0917_v13.md#bands) | Integral formal elimination and Möbius normalization for the reversed quotient only. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0909_v7.md#coefficients) | Folded linear factors, boundary limit and coefficient convention only. |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G0147_v107.md#filter) | Divided difference and node values, including coincident nodes, with the new contour and length estimate checked in v18. |
| [Finding](#finding) | [Progression](../../claims/Yin_C_G0917_v16.md#progression) | Increment summation and convolution mechanism with the v18 sign, twist and divisor weights. |
| [Finding](#finding) | [Prime counting](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, modulus one and exponent three at statement scope, with partial summation checked here. |
| [Finding](#finding) | [Salem spacing](../../claims/Yin_C_G0917_v16.md#separation) | Comparison only with the earlier small-radius and squared-gap hypotheses. |
| [Finding](#finding) | [Bounded exterior count](../../claims/Yin_C_G0917_v17.md#separation) | Comparison only with the fixed-count house gap for two integral lists. |
