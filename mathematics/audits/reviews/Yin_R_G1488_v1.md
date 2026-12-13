---
author: Yin
---

# Independent review of the exterior tests after finite prime deletion

<a id="finding"></a>
## Exact realization and both bounds hold at the stated scopes

At 2026-12-12T17:21 UTC I reached this finding in an independent whole-proof review for Yin of [G0909 v11](../../claims/Yin_C_G0909_v11.md#deletion), working-file SHA-256 `D9E3A245C38FD1E10E6ABE76EFDF27415904E65CFDC739750F0EEDD01576ADE0`.
I found no mathematical gap in (1)–(4) or their stated applications.
The all-layer criterion needs no separation and no control of denominator growth.
The coprime tests and the quantitative statement hold under the stated separation of distinct points, allowing repetitions.
One can take \(c=10^{-4}\) in (4).
This finding supports acceptance of the fixed argument and makes no adoption or Task decision.

I was the separate Codex reviewer and took no part in development or repair.
I received the fixed candidate and review instructions without proposer discussion, defense or a prior verdict on v11.
I formed my findings from the mathematics and the required dependency arguments before consulting project review findings.
The comparisons below use only the indicated interfaces.

### Divisor operators and both directions of the arithmetic tests

Conjugation invariance makes \(r,u\) real, with the stated rounding convention giving \(-1/2\le\epsilon_n<1/2\).
In both \(KJ\) and \(JK\) the coefficient of \(x_{n/b}\) for \(b\mid n\) is
\[
 b^{-1}\sum_{d\mid b}\mu_{\rm M}(d)=\mathbf1_{b=1}.
\]
These are finite identities in each coordinate.
They survive restriction to any divisor-closed set, in particular the coprime indices and their strict prefix.
A single layer \(b(n)=a>1\) generally lacks this property.

Reverse a fixed monic integral realization, dropping zero roots.
The resulting polynomial has constant term one and negative logarithm with coefficients \(c+r\), where all reflected bases have modulus at most one.
Successive cancellation at index \(j\) uses the negative of the residual coefficient as exponent of \(1-z^j\), an integer even when division introduces an infinite series.
The contribution of that exponent to degree \(n\) of the negative logarithm has weight \(j/n\) for \(j\mid n\).
Thus the exponents are \(v=K(c+r)\), giving \(r-Jv=-c\) and allowing every \(M_b=1\).
With \(d\) the fixed reversed degree, \(|c_n|\le d/n\) and
\[
 \operatorname{dist}(Mu_n,\mathbb Z)\le M|(Kc)_n|\le Md\,\tau(n)/n .
\]
One realization may be chosen for each list.
No uniform degree bound over its possible realizations is used.
The prime-power estimate in v8 gives \(\tau(n)\ll_\delta n^\delta\), so \(0<\delta<1-1/p\) proves (2) for every indicated \(M,p\).

Conversely, nearest multiples in (2) give an error of magnitude \(\operatorname{dist}(Mu_n,\mathbb Z)/M\) on the coprime set, including ties.
Its zero extension lies in \(\ell^p\).
For \(1/t=3/2-1/p\), the kernel \(1/a\) belongs to \(\ell^t\) since \(1<t<2\).
The convolution inequality in v7 follows by applying Hölder over factorizations with reciprocal exponents \(1/q,1/p-1/q,1/t-1/q\) for \(1/t=1+1/q-1/p\).
For nonnegative inputs \(x,y\) split \(x_a y_b\) into \((x_a^p y_b^t)^{1/q},x_a^{1-p/q},y_b^{1-t/q}\), omitting a zero power.
The last two sums are bounded by the full power sums, and summing the first after raising to \(q\) counts each ordered pair once.
With \(q=2\), truncation and coordinatewise finiteness give a square-summable output.
At coprime indices this output equals \(r-Jv\) by inversion, with \(M_1=M\).
This proves the restricted hypothesis of (1).

### The projected integral function

The coefficient multiplier of \(\Delta_a\) is zero unless \(a\mid n\), and otherwise is \(\sum_{d\mid(P,n/a)}\mu_{\rm M}(d)\).
This selects exactly \(b(n)=a\).
In (3) the identity before projection is formal.
The coefficients \(-r+H=-Jv\) are exactly those of \(\sum_{j\ge1}v_j\log(1-z^j)\) by the same weight \(j/n\) and a minus sign.
Under the restricted hypothesis the unprojected series need not converge in any neighborhood of zero for arbitrary extensions of \(v\).
Only the projected series is needed as an analytic germ.

For \(j=bt\) with \(t\) coprime to \(P\), the surviving powers in \(A_{ad}\log(1-z^j)\) have exponent divisible by \(\operatorname{lcm}(ad,j)\), giving the factor \(\gcd(ad,j)/(ad)\).
If \(b\nmid a\), take a prime \(\ell\) with \(v_\ell(b)>v_\ell(a)\).
Replacing \(d\) by \(\ell d\) for \(\ell\nmid d\) multiplies both gcd and averaging order by \(\ell\) and leaves the lcm unchanged.
The paired signs cancel.
If \(b\mid a\), the gcd is \(b\) and the lcm is \(adt\).
The exponent of \(1-z^{adt}\) is then \(M'b\,\mu_{\rm M}(d)(P/d)v_{bt}\), integral because only the finitely many \(M_b\) with \(b\mid a\) enter \(M'\).
Negative integer powers also have integral series and only finitely many factors contribute to each degree.
For \(a=1\) this uses only \(M_1\) and the coprime data.

Analytically each rotated \(B\) for \(d\mid P\) has exponent \(M'(P/d)\mu_{\rm M}(d)\).
Their rational product has neither zeros nor poles on the unit circle.
Its finitely many disk poles are away from zero and contribute at most the sum of \(\log(1/|\beta|)\) over poles \(\beta\) with multiplicities to the radial pole term.
Its positive logarithm is bounded on a closed annulus about the circle chosen free of zeros and poles.
The remaining factor is the exponential of the projected \(H\) series scaled by \(M'aP\).
Cauchy–Schwarz gives holomorphy in the disk, and the mean positive logarithm of this zero-free factor is at most \(M'aP\|\Delta_a H\|_2\) by circle orthogonality.
Thus the full meromorphic hypothesis of G0147 v201 (2) holds along radii tending to one for each fixed layer.
No uniform radial bound in \(a,M'\) or \(P\) enters (4).

I checked v201 through the reduced quotient, including the transfer of v199.
At a permitted radius, canceling poles by the Blaschke product and dividing both numerators by the outer factor for \(\log^+|F_a|\) gives two functions bounded by one, by boundary majorization.
Conjugation symmetry follows from the real Taylor germ.
The denominator at zero is at least \(\eta=e^{-H_*}>0\) for the radial bound \(H_*\).
A diagonal limit has real coefficients of combined squared sum at most two and satisfies \(A=B_0F_a\) coefficientwise with \(B_0(0)\ge\eta\).
For integer polynomials \(X,Y\), the first nonzero coefficient of \(F_aX+Y\) would give a coefficient of \(AX+B_0Y\) of magnitude at least \(\eta\).

For rounding step \(\eta/4\) and independent uniform digits from \(-L\) through \(L\), the second and fourth moment bounds \(L^2v,3L^4v^2\) for squared weight sum \(v\) give the two entropy bounds in v199 (4).
Indeed comparison with weights \(e^{-t j^2}\) at \(t=L^{-2}\) costs \(\log L+O_\eta(1)\) for \(v\le2\).
At \(t=\log(1+1/v)\) the normalizing sum is at most \(1+2v\) and \(tv^2\le v\), giving \(O_{\eta,L}(v)\) including the deterministic zero case separately.
The polynomial growth bound on iterated sumsets of the large indices gives shifts \(T\) with at most \(3|T|/2\) large output positions and an advance bound on \(|T|\).
The next threshold can therefore make the discarded error less than \(\eta/2\) per coefficient.
Since the total energy is at most two, among sufficiently many disjoint bands one has energy below any prescribed positive tolerance.
Off the large output positions the retained weights have total squared sum at most that tolerance times \(|T|\).
Choosing \(L\) large before the energy tolerance makes joint entropy strictly below \(2|T|\log(2L+1)\).
A collision costs at most \(\eta/4\) before restoring tails, forcing \(F_aX+Y=0\) for a nonzero pair.
This gives rationality without any prior rationality assumption on the exterior points.

For a reduced fraction \(U/V\) with primitive integral \(V\), the Taylor series gives integral \(U=VF_a\).
Bézout gives \(m/V\) integral as a series for some nonzero integer \(m\).
Reducing \(V(m/V)=m\) modulo each prime divisor of \(m\) forces divisibility of the series by that prime since \(V\) remains nonzero in the power series domain.
Iteration yields integral \(1/V\).
Choosing the sign and using \(F_a(0)=1\) gives \(U(0)=V(0)=1\).

### Signed orders and exact multiplicities

For every exterior \(x\), a numerator factor of \(B(\omega z)\) contributes at \(1/x\) precisely for an input equal to \(\omega^{-1}x\).
The reflected denominators have no disk zeros.
Inversion permutes the rotations, so the signed order is \(M'aP\Delta_a f(x)\), including cancellation and zero orders.
The reversals of \(U\) and \(V\) are both monic integral polynomials.
Thus \(x\) is an algebraic integer whenever the order at \(1/x\) is nonzero, even for a pole.
Rational coefficients preserve signed order between any two exterior conjugates, including equality at zero order.
No assertion about conjugates crossing the unit circle is required.

For every prime \(p\mid P\), the local factor of \(\Delta_a\) is \(A_{p^{v_p(a)}}-A_{p^{v_p(a)+1}}\), since rotation groups of coprime orders multiply bijectively.
Summing over \(a\mid P^k\) telescopes independently at each prime.
At every exterior point \(|A_j f|\le|\Lambda|/j\) by distinctness of the rotations.
The uniform error from the identity is thus at most
\[
 |\Lambda|\left(\prod_{p\mid P}(1+p^{-k-1})-1\right)\longrightarrow0 .
\]
Each point in the list has some nonzero projection and hence is integral.
Equality of the projections on exterior conjugates passes to the limit without summing the varying clearing factors.

In the separated case the orbit of a support point \(x\) contains no other support point.
On the \(p\)-th roots of unity the kernel of \(p(I-A_p)\) has weight \(p-1\) at the identity and \(-1\) elsewhere.
The product of these kernels times \(f(x)\) gives the displayed profile \(P\Delta_1f\) on the orbit.
At the original point it equals \(\varphi(P)f(x)>0\).
Every changed prime component divides the absolute size by \(p-1\) and reverses the sign.
A tie in absolute value away from \(x\) requires changing just the component at two, which makes the value negative.
Thus \(x\) is integral and is the unique maximizer on its orbit.
An automorphism sending \(x\) to an exterior conjugate permutes the \(P\)-th roots of unity and carries the whole orbit to an exterior orbit with the same profile by equality of signed orders at every conjugate pair in those two orbits.
Its positive maximum ensures that the image orbit meets the input support.
Uniqueness places the image of \(x\) at that support point, and division by \(\varphi(P)\) recovers the same multiplicity.

In either case take the monic minimum once per represented conjugacy class raised to this common multiplicity.
Separability gives exactly the desired exterior list, including repetitions, without adding any other exterior root.
For \(P=1\) the profile is \(f\) and the projection is the identity.
For \(P>1\) the full rotation orbit of \(3/2\) is conjugation invariant and both power sums in \(r_n\) vanish for \(P\nmid n\).
Every divisor of a coprime index is coprime, so \(u_n=0\) there as well.
Both restricted tests pass with \(v=0\) and vanishing distances despite the nonintegral rational point.

### First crossing and the cost of deleting primes

If there were no coprime crossing, inversion would give \(|r_n|\le(1+\log n)/2\) on the coprime set.
Then \(\exp(P\Delta_1\log B)\) would extend to a zero-free holomorphic function on the disk.
Its rational rotation product has order \(\varphi(P)f(x)>0\) at an original reciprocal point by the same direct order computation, contradicting uniqueness of meromorphic continuation.
This use of the profile requires no arithmetic premise.
On the strict coprime prefix all divisor coordinates round to zero, so \(h^\circ=r^\circ\), regardless of ties at \(N\).

Write \(\theta=2^s\mu\).
For each prime \(\ell\in S\), choose \(\xi_\ell\) uniformly among all \(\ell\)-th roots of unity, including one, independently across primes.
For a coprime index \(n\), powering by \(n\) permutes each group, so \(\mathbb E\xi_\ell^n=0\).
Independence gives \(\mathbb E D_n=1\) and \(\mathbb E|D_n|^2=2^s\), since each difference satisfies \(\mathbb E|1-\xi_\ell^n|^2=2\).
If a selected prime divides \(n\), its factor vanishes.
For \(S=\varnothing\) the multiplier is one.
In the exponential of the mixed difference write \(A/C\) for the products of rotations from the even and odd subsets.
The series \(-\log(A/C)\) has coefficients \(w_n=D_n r_n\).
Each factor is analytic through the closed disk, equals one at zero and has boundary modulus \(e^\mu\), by \(|1-\lambda z|=|\lambda||1-z/\bar\lambda|\) there.
Counting repetitions, \(AC\) uses \(2^s\) rotations even if some cancel in the ratio.
Thus each nonconstant coefficient list \(a,b,d\) of \(A,C,AC\), respectively, has norm at most \(\sqrt{e^{2\theta}-1}\le3\sqrt\theta\) for \(0<\theta\le1\) by Parseval and convexity.

I checked both v7 matrix bounds for \(T=M_N^+\).
On \(j\ge k^2/N\), using \(j+k=N/a\) and weights \(i^{-1/2}\) gives weighted row sums at most \(\sqrt{j/N}\sum_{a<N/j}a^{-1/2}\le2\).
The reciprocal weighted column sums have prefactor \(k^{3/2}/N\) multiplying the sum of \(j^{-1/2}\).
For \(j\ge k\) one has \(j\ge N/(2a)\) and \(a\le N/k\), giving at most \(\sqrt2\) after multiplication.
For \(k^2/N\le j<k\), consecutive \(N/a-k\) are separated by at least \(k^2/N\) and the first is at least that large.
Summing up to \(N/k\) terms gives a further contribution at most two.
Weighted Cauchy–Schwarz bounds the norm on this region by \(\sqrt{2(2+\sqrt2)}\).
On \(j<k^2/N\) spacing leaves at most one entry per column.
For dyadic \(D\le k<2D\), \(D<N\), column sums are at most \(2D/N\) and row sums at most two by counting \(a\le N/D\).
Summing the norms \(2\sqrt{D/N}\) gives at most \(2/(1-2^{-1/2})\), hence \(\|T\|_{2\to2}\le10\) in total.

Each full column has norm at most \(\sqrt{k/N}\) by the same count \(a\le N/k\).
For a unit vector the adjoint output on this block has supremum at most \(\sqrt{2D/N}\) and quadratic norm at most ten.
Writing \(1/p+1/p'=1\) and \(\beta_p=1/p-1/2>0\), its \(\ell^{p'}\) norm is at most \(10^{2/p'}(2D/N)^{\beta_p}\), including the supremum for \(p=1\).
Block duality and geometric summation therefore give
\[
 \|T y\|_2\le C_pY_p(y),\qquad
 C_p=\max\{10,10^{2/p'}2^{\beta_p}/(1-2^{-\beta_p})\}.
\]

Multiplying the negative logarithmic derivative by \(zAC\) gives \(zAC'-zA'C\).
Summing its coefficients at \(m\mid N\) with weights \(\mu_{\rm M}(N/m)/N\) gives
\[
 (Kw)_N+\sum_j d_j(M_N w)_j
 =\sum_{m\mid N}\mu_{\rm M}(N/m)\frac mN(b_m-a_m)
 +\sum_{j+k\mid N}\frac{\mu_{\rm M}(N/(j+k))}{N}(k-j)a_j b_k
\]
with positive \(j,k\).
This is a coefficient identity for complex germs at arbitrary \(N\), so v7 needs no crossing of \(Kw\) here.
The linear weights have norm at most \(\sqrt{\zeta(2)}<\sqrt2\), and \(|k-j|\le k+j\) bounds the bilinear term using \(T+T^{\mathsf t}\).
Consequently
\[
 |(Kw)_N|\le 9\sqrt\theta+180\theta+3\sqrt\theta\,\|M_Nw\|_2 .
\]
All divisors of \(N\) are coprime to \(P\), hence \(\mathbb E(Kw)_N=u_N\).
The matrix only uses \(k<N\).
The probability \(L^2\) triangle inequality in each row, followed by summing squares, gives
\[
 \mathbb E\|M_Nw\|_2\le(\mathbb E\|M_Nw\|_2^2)^{1/2}
 \le 2^{s/2}\|T|h^\circ|\|_2 .
\]
No independence across indices or between the coefficient lists and \(w\) is used.
For \(\theta<10^{-4}\) the first two costs sum to less than \(1/4\).
Since \(|u_N|\ge1/2\), this excludes \(N=1\) in that range and yields
\[
 \frac{1}{12\,2^s\sqrt\mu}\le\|T|h^\circ|\|_2
 \le C_p\mathcal B_p(h^\circ).
\]
The last step uses positivity on \(|x|+|y|\) for each split and then the infimum.

For \(q=(p+2)/2\) and \(\gamma=1/p-1/q\), input block \(l\) contributes to output block \(m\) only for \(d=m-l\ge0\) and \(2^{d-1}<a<2^{d+1}\).
The kernel there has \(\ell^t\) norm at most \(4\cdot2^{-d\gamma}\) with \(1/t=1-\gamma\).
The convolution proof above includes \(p=1,t=q\).
Restricting the output of \(J\epsilon^\circ\) gives \(h^\circ\), so
\[
 \mathcal B_q(h^\circ)\le Y_q(h^\circ)
 \le \frac{4}{1-2^{-\gamma}}Y_p(\epsilon^\circ).
\]
This proves (4) with constants depending only on \(p\).
The two factors \(2^{s/2}\) come from the analytic coefficient bound and the row estimate.
The clearing factor \(P\) enters neither cost.
The comment on differencing describes this proof and establishes no optimality claim.

### Applications, sources and limits

Both singleton examples in v8 have a genuinely nonintegral monic rational minimum.
In G0910 v6 the trace constant of valuation \(-J\) and the strict inequalities on the intermediate terms force each root valuation to be \(-J/g\) for trace degree \(g\).
Since \((J,g)=1\), rational factor degrees are multiples of \(g\).
A real trace embedding in \((-2,2)\) makes the quadratic discriminant negative, so the reciprocal lift is irreducible.
Its integral triangular change of coefficients would recover an integral trace polynomial from an integral lift, impossible at the constant.
In G0916 v5 the power-of-two degree and even paired coefficients give a pure power modulo two after translation by one.
The central coefficient vanishes modulo four, so the translated constant is two modulo four.
This gives Eisenstein irreducibility since a nontrivial monic factorization over \(\mathbb Z_{(2)}\) would make both constants even, and a monic rational factorization descends to that ring by primitivity.
A numerator prime to three over \(3^e\), \(e>0\), ensures nonintegrality.
Both exterior lists are singletons and separated for every \(P\).
Omitting multiples of the denominator prime still leaves both tests false.
This uses no converse based solely on conjugate moduli, the issue identified in [R1484](Yin_R_G1484_v1.md#finding) for v8.

For the [unrestricted gap question](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth), positive total measures tending to zero eventually lie below \(\log 2\).
The leading coefficient then has modulus one, and one may keep just the positive-measure irreducible factors with multiplicities.
For each such root \(\alpha\) choose an exponent \(L\) killing every torsion ratio of conjugates and put \(z=\alpha^L\), \(F=\mathbb Q(z)\), \(e=[\mathbb Q(\alpha):F]\).
Distinct conjugates of \(z\) stay distinct under every power.
For \(\delta=N_{\mathbb Q(\alpha)/F}(\alpha)\), one has \(\delta^L=z^e\), so every positive power of \(\delta\) generates \(F\).
Over each embedding of \(F\), all \(e\) extensions give the same modulus of \(\alpha\), whose \(e\)-th power is the modulus of the image of \(\delta\).
Monicity and this count give equality of total logarithmic measures.
One may repeat the same representative for equal values.
Between different values a torsion ratio would equate powered conjugates and hence their measures, which are the common exponent times the different original measures.
Thus separation can be achieved preserving even the sum with multiplicities.
Along the proposed subsequence \(2^s\sqrt\mu\to0\) implies \(2^s\mu\to0\), and (4) contradicts a bounded restricted mixed norm for fixed \(p<2\).
This proves the stated sufficient implication for a gap.
The infinite-tail tests supply no such uniform upper bound and the unrestricted gap remains open.

I compared the applicable proofs and bindings in [R1439](Yin_R_G1439_v1.md#finding), [R1473](Yin_R_G1473_v1.md#finding), [R1477](Yin_R_G1477_v1.md#finding), [R1483](Yin_R_G1483_v1.md#finding), [R1484](Yin_R_G1484_v1.md#finding) and [R0562 v541](Yin_R_G0562_v541.md#finding).
For the model premises I also checked the corresponding parts of [R1237](Yin_R_G1237_v1.md#finding), [R1241](Yin_R_G1241_v1.md#finding) and [R1184](Yin_R_G1184_v1.md#finding).
In particular v8's pole-free application alone would be insufficient here.
The meromorphic proof in v201 covers the needed poles.

I found no outstanding source issue at these interfaces.
I used the recorded [Cantor definition](../literature/Can63/Yin_U001.md#bounded-characteristic) and [Theorem 1](../literature/Can63/Yin_U001.md#cantor-rationality), pp. 362 and 365, for the quotient of bounded holomorphic functions with integral Taylor germ.
For the reduced quotient v201 now credits Fatou's lemma as checked in R1477, Berstel and Reutenauer, April 2010 manuscript, Chapter 7, Corollary 1.2, p. 122.
The weighted Schur test in v7 matches Tec24, Exercise 7.2, Lemma 0.1, with squared weight ratio at exponent two.
Young's inequality there matches Mor20, Theorem 1.1, p. 108, on the positive rationals under multiplication with counting measure and zero extension.
I used the source checks in R1483 for these identifications and for Parseval on the closed span of the circle exponentials.
These steps have direct proofs at the scopes used here.
I did not reopen the original publications or audit their proofs.
I found no circular or unresolved mathematical premise.
This review excludes unrelated bounds on lengths, degrees, resultants and signed sums, historical credit for the proposal, and Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Deletion tests](../../claims/Yin_C_G0909_v11.md#deletion) | Full hypotheses, unrestricted (1), coprime (1) and (2) under separation, both quantifiers, singleton exclusions and gap representatives. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0909_v11.md#rotation) | Necessity, convolution, layer selection, formal and analytic (3), integer powers, radial hypothesis, reversal and signed orders on exterior conjugates. |
| [Finding](#finding) | [Multiplicities](../../claims/Yin_C_G0909_v11.md#recovery) | Both reconstructions, uniform limit, orbit maxima including two and the empty set, exact realization and counterexample. |
| [Finding](#finding) | [Quantitative bound](../../claims/Yin_C_G0909_v11.md#cost) | Statement and proof of both bounds in (4), first crossing, strict prefix, mixed differences, second moments, matrix estimates, absorption, all exponents and the subsequence implication. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0909_v8.md#test) | Multiset, reflection, real rounding and exact admissibility definitions only. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0909_v8.md#arithmetic) | Necessity by reversal and integral exponents, divisor count and global convolution into the quadratic norm. |
| [Finding](#finding) | [Norms](../../claims/Yin_C_G0909_v8.md#scales) | Dyadic and mixed norm conventions, restriction and small total measure. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0909_v8.md#controls) | Two nonintegral singleton minima only. |
| [Finding](#finding) | [Divisor maps](../../claims/Yin_C_G0909_v7.md#coefficients) | Both inverses, reflected bases, normalization and divisor-closed restrictions. |
| [Finding](#finding) | [Analytic factors](../../claims/Yin_C_G0909_v7.md#analytic) | Normalized products and quadratic bounds for numerator, denominator and product. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0909_v7.md#matrix) | Absolute matrix, both uniform bounds in (6) and endpoint at one. |
| [Finding](#finding) | [Logarithmic derivative](../../claims/Yin_C_G0909_v7.md#crossing) | Identity (7) and upper bound before (8) for a complex quotient at any index. |
| [Finding](#finding) | [Convolution](../../claims/Yin_C_G0909_v7.md#integers) | Global divisor convolution and dyadic (10) for the indicated input and output exponents. |
| [Finding](#finding) | [Reflected factor](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual factor and boundary modulus only. |
| [Finding](#finding) | [Euler inversion](../../claims/Yin_C_G0147_v180.md#last) | Formal integral recursion and logarithmic weights. |
| [Finding](#finding) | [Meromorphic series](../../claims/Yin_C_G0147_v201.md#poles) | Hypothesis (2) with poles through rationality, coprimality and constant-one normalization. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Transfer of the first surviving coefficient test to v201. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Both digit entropy bounds and parameter order. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Sumset growth, thresholds and band energy. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Joint entropy, restored tails and exact relation. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Quotient definition for meromorphic functions. |
| [Finding](#finding) | [Rationality](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 identification for the integral Taylor germ. |
| [Finding](#finding) | [Norm representative](../../claims/Yin_C_G0345_v421.md#norm) | Generation by every positive power and exact preservation of total measure for integral roots. |
| [Finding](#finding) | [Combined representatives](../../claims/Yin_C_G0345_v421.md#realization) | Exclusion of cross-orbit torsion for unequal values only. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding count and residual index one in this application. |
| [Finding](#finding) | [Normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, leading coefficient, multiplicities and primitive minima. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0910_v6.md#range) | Unique exterior root and genuine denominator of its monic minimum. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_G0910_v6.md#amplification) | Trace coefficients, preservation of signature and irreducibility. |
| [Finding](#finding) | [Seed](../../claims/Yin_C_G0910_v6.md#seed) | Exterior and compact real trace embeddings and application of the perturbation. |
| [Finding](#finding) | [Valuation](../../claims/Yin_C_G0910_v5.md#arithmetic) | Root valuation, rational factor degrees and quadratic lift. |
| [Finding](#finding) | [Rational model](../../claims/Yin_C_G0916_v5.md#model) | Unique exterior point and nonintegral minimum with denominator prime three. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0916_v5.md#realization) | Persistence of signature, shifted Eisenstein test and denominator in a free coefficient. |
