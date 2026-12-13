---
author: Yin
---

# Independent review of the exterior multiset criterion

<a id="finding"></a>
## The exterior test and the scope of its singleton converse

At 2026-12-12T15:53 UTC I completed an independent mathematical review for Yin of all four sections of [G0909 v8](../../claims/Yin_C_G0909_v8.md#test), working-file SHA-256 `311751A664942F1B1E995BEB6A50CE1FAFD95BCA99155D277B82287211EBDB47`.
The four conditions are equivalent on the full stated domain.
The Pisot–Salem test, both bounds in (3), the sufficient condition for a Lehmer gap and the controls hold.
**One explanatory converse needs a qualification.**
I do not endorse line 35 as an implication from the conjugate modulus condition alone.
There is also a source omission at lines 35–36.

I was the separate Codex reviewer and took no part in development or repair.
I received the fixed input and scope without proposer discussion, defenses or prior findings on v8.
I read the mathematics and formed my findings before comparing the relevant earlier reviews.
I derived the required v7 interfaces directly.
I first inspected v7 at SHA-256 `7A1A70A19560CEB40575BA5CB6FF60796E9C2F8FEB4B7D8731255163AFA84362` and checked the relevant passages again at `53F6FD0298851D419F728B930B946169892A3EA13F4E280D93638F186EF08CA7`.
The explicit small-measure range, prefix clarification and classical citations in the latter leave the uses below unchanged.
This review makes no adoption or Task decision.

### The singleton qualification

A monic integer realization forces \(\lambda\) to be an algebraic integer.
Its monic minimum then divides the realization, so no other conjugate can lie outside the closed disk.
Conversely, the minimum realizes the singleton under these **two** conditions, by separability.
At line 35 the integrality condition is implicit at best.
For instance \(3/2\) has no other conjugates, and \((7+\sqrt{33})/4\) has just one other conjugate, its reciprocal.
Their primitive minima \(2x-3\) and \(2x^2-7x+2\) are irreducible and nonmonic, so neither singleton is admissible.
Even the rational models cited at line 100 illustrate the same distinction.
The converse is valid for the two named classes, both of which already require integrality.
The issue does not enter the proof of \(4\Rightarrow1\).

For the [Pisot convention](../literature/DP55/Yin_U002.md#least-limit) all other conjugates have modulus strictly less than one, allowing degree one.
If there is a circle conjugate, its complex conjugate is its inverse, so the irreducible polynomial and its reciprocal share a root and are proportional.
The unique exterior conjugate then forces exactly one interior conjugate, \(\lambda^{-1}\).
The circle conjugate cannot be \(1\) or \(-1\), so there are at least four roots, as required by the [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number).
I checked this equivalence in [Smyth, *Seventy years of Salem numbers*, pp. 1–2, Lemma 1](../../literature/pdf/Smy15.pdf#page=2), including its proof.
The candidate should state the algebraic-integer hypothesis in the converse and identify this standard criterion.
The source supplies exactly the needed assertion with that hypothesis.

### Arithmetic and analytic equivalence

Conjugation invariance makes the sums real, and the specified rounding gives \(\epsilon_n\in[-1/2,1/2)\) with absolute value the distance to \(\mathbb Z\).
The coefficient at dilation \(a\) of either product \(JK,KJ\) is \(a^{-1}\sum_{d\mid a}\mu_{\rm M}(d)=\mathbf1_{a=1}\).
Thus inversion is coordinatewise, including on every initial interval.

Reversal discards zero roots and preserves the multiplicities of all nonzero bases.
In the formal expansion of \(P\), division successively by the factors \((1-z^j)^{e_j}\) cancels the next coefficient with an integer exponent of the opposite sign.
Negative powers also have integral series.
Comparing \(-\log P\) gives \(Je=c+r\), with the divisor weight \(j/n\) on \(e_j\) for \(j\mid n\).
Consequently \(|\epsilon_n|\le|u_n-e_n|=|(Kc)_n|\le d\tau(n)/n\) since every reflected base has modulus at most one.
A fixed realizing degree may be chosen for each list.
The prime-power estimate in line 49 has only finitely many exceptional primes, each with a finite supremum over its exponent.
For any \(p>1\) choose \(0<\delta<1-1/p\) to obtain summability of the \(p\)-th powers.
For (2) the omitted contribution is \(n^{-1}\sum_{a\mid n}\mu_{\rm M}(a)\lambda^{-n/a}\), also bounded by \(\tau(n)/n\).
The distance function is 1-Lipschitz, proving equivalence in both directions.

For v7 (10), let \(1\le p<q<\infty\), \(1/s=1+1/q-1/p\).
Hölder on pairs \(ab=n\) has reciprocal exponents \(1/q,1/p-1/q,1/s-1/q\), all nonnegative with sum one.
The third factor drops out for \(p=1\).
After raising to \(q\), the first factor contributes \(\sum_{ab=n}|v_a|^p|w_b|^s\), and the other factors cost at most \(\|v\|_p^{q-p}\|w\|_s^{q-s}\).
Each ordered pair occurs once in summing over \(n\), giving the convolution bound with constant one.
For condition 3 take \(q=2\), so \(1<s<2\) and \(\|h\|_2\le\zeta(s)^{1/s}\|\epsilon\|_p\).
Truncation of both inputs stabilizes each coordinate, and the uniform bound passes to every finite output sum and then to the full norm.

Under condition 4, \(H(z)=\sum h_nz^n\) converges locally absolutely by Cauchy–Schwarz.
Each denominator zero of \(B\) lies outside the closed disk, and on the circle \(|1-\lambda z|=|\lambda||1-z/\bar\lambda|\).
The germ of \(\log B\) has coefficients \(-r_n\).
Since \(h=r-Jk\), exponentiation gives the stated Euler product for \(F\) coefficient by coefficient.
Only indices up to a given degree affect that degree, even when \(k\) grows rapidly.
No analytic convergence of the product is used.
For every \(0<\rho<1\), normalized arclength gives
\[
 \int\log^+|F(\rho z)|\,d\nu
 \le \mu+\int|H(\rho z)|\,d\nu
 \le \mu+\Big(\sum |h_n|^2\rho^{2n}\Big)^{1/2}.
\]
Thus G0147 v201 (2) holds with no poles, a finite bound depending on this list, and \(F(0)=1\).

I checked the rationality and normalization part of v201 directly.
For each \(\rho\), divide \(F(\rho z)\) and \(1\) by the exponential of the analytic Poisson integral of the continuous even datum \(\log^+|F(\rho z)|\), normalized to be real at zero.
Both quotients have modulus at most one by boundary majorization, real coefficients by symmetry and combined squared coefficient norm at most two by Parseval.
Passing to a common coefficient subsequence gives \(A=D_0F\), \(D_0(0)\ge c=\exp(-\mu-\|h\|_2)>0\).
The first surviving integer coefficient of \(FX+Y\) gives separation \(c\) for \(AX+D_0Y\).
In v199, for a weighted sum of independent digits uniform on \(\{-M,\ldots,M\}\) with squared weights summing to \(v\), the second and fourth moments are at most \(M^2v\) and \(3M^4v^2\).
Rounding with step \(c/4\) and the two Gaussian comparisons give entropy at most \(\log M+O_c(1)\) for \(v\le2\) and \(O_{c,M}(v)\) everywhere.
Polynomial growth of finite sumsets gives \(|S+\Lambda'|\le3|S|/2\) for the large coefficient positions \(\Lambda'\) augmented by zero.
Choosing \(M\) first, then a sufficiently low-energy band among the disjoint bands, gives total entropy strictly below \(2|S|\log(2M+1)\).
The threshold for the discarded pairs is chosen after bounding \(|S|\), so the collision costs at most \(c/4\) plus less than \(c/2\) on restoration.
This proves an integer polynomial relation and hence rationality over \(\mathbb Q\).

For a reduced fraction \(U/D\) with \(D\) primitive integral, \(U=DF\) has integer coefficients.
Bézout gives \(a/D\in\mathbb Z[[z]]\) for some nonzero integer \(a\).
Modulo each prime dividing \(a\), the series ring is a domain and \(D\) stays nonzero, so successive division gives \(1/D\in\mathbb Z[[z]]\).
Thus \(D(0)=\pm1\), and a common sign gives \(U(0)=D(0)=1\).
Coprimality and holomorphy exclude denominator zeros in the disk.
The exponential never vanishes, so the numerator's interior zeros are precisely \(1/\lambda\) with their listed orders.
Reversal is monic and integral and sends just these zeros outside, completing the cycle.

### The two prefix bounds

If the threshold were never reached, \(r=Ju\) would satisfy \(|r_n|\le(1+\log n)/2\).
Then \(\exp(-\sum r_nz^n)\) would equal \(B\) by continuation in the disk and would have no zeros, contradicting nonemptiness.
On \(n<N\), strict inequality gives \(k_n=0\) and \(h_n=r_n\).
No assertion about the tie at \(N\) is needed.

In v7 take \(R=A=B_{\rm v8}\) and denominator one.
In its notation \(b=0,\ d=a\), and \(S=\|a\|_2=(e^{2\mu}-1)^{1/2}\) by the exact boundary modulus.
Multiplying \(-zR'/R=\sum m r_mz^m\) by \(R\) and summing coefficients at \(m\mid N\) with weights \(\mu_{\rm M}(N/m)/N\) gives
\[
 u_N+\sum_j a_j(Mr)_j
 =-\sum_{m\mid N}\frac mN\mu_{\rm M}(N/m)a_m .
\]
This verifies the sign, the factor \(k/N\) in the matrix and the strict cutoff \(j,k<N\).
It uses no algebraicity, radial projection, degree bound or integrality of \(B\).
Consequently \(1/2\le S(\sqrt{\zeta(2)}+\|Mr\|_2)\).
For \(0<\mu\le1/100\), \(S^2\le3\mu\) and \(S\sqrt{\zeta(2)}<1/4\), giving
\[
                 \|Mr\|_2\ge (4\sqrt{3\mu})^{-1}.
\]
This also rules out \(N=1\) in this range.

Here are explicit checks of v7 (6).
On \(j\ge k^2/N\) the weighted row sums of \(M^+\) for \(w_i=i^{-1/2}\) are at most \(2\) by summing \(a^{-1/2}\) for \(a<N/j\).
The weighted column contribution for \(j\ge k\) is at most \(\sqrt2\) since \(j\ge N/(2a)\) and \(a\le N/k\).
For \(k^2/N\le j<k\), consecutive values \(N/a-k\) are separated by at least \(k^2/N\).
The \(i\)-th increasing value is at least \(ik^2/N\), so this part contributes at most \(2\) after multiplication by \(k^{3/2}/N\).
Cauchy–Schwarz with reciprocal weight ratios gives norm at most \(\sqrt{2(2+\sqrt2)}\).
For \(j<k^2/N\) the spacing leaves at most one entry per column.
In \(D\le k<2D\) each row has at most \(N/D\) entries, so the column and row sums are at most \(2D/N\) and \(2\), respectively.
Summing \(2\sqrt{D/N}\) over dyadic \(D<N\) adds at most \(2/(1-2^{-1/2})\).
Thus \(10\) suffices for the full quadratic operator norm.

Each column has norm at most \(\sqrt{k/N}\) by its at most \(N/k\) entries.
For a unit vector the adjoint output on that block has supremum at most \(\sqrt{2D/N}\) and quadratic norm at most \(10\).
With \(1/p+1/p'=1\) and \(\theta_p=1/p-1/2>0\), its \(\ell^{p'}\) norm is at most \(10^{2/p'}(2D/N)^{\theta_p}\), including \(p'=\infty\).
Since \(|Mv|\le M^+|v|\) entrywise and \(Mr=Mh^{<N}\), duality and summation give, for every split \(h^{<N}=x+y\),
\[
 \|Mr\|_2\le C_p\big(\|x\|_2+Y_p(y)\big),\qquad
 C_p=\max\{10,10^{2/p'}2^{\theta_p}/(1-2^{-\theta_p})\}.
\]
Taking the infimum proves the first bound of (3).

For the second take \(q=(p+2)/2\), \(\theta=1/p-1/q>0\).
From input block \(l\) to output block \(m\) one needs \(d=m-l\ge0\) and \(2^{d-1}<a<2^{d+1}\).
The kernel has \(\ell^s\) norm at most \(4\cdot2^{-d\theta}\) there for \(1/s=1-\theta\).
The convolution estimate above and triangularity give
\[
 \mathcal B_q(h^{<N})\le Y_q(h^{<N})
 \le \frac{4}{1-2^{-\theta}}Y_p(\epsilon^{<N}).
\]
Here one restricts the output of \(J\) after restricting the input.
This proves the claim uniformly over lists for every fixed \(1\le p<2\), without an endpoint assertion at two.

Truncation contracts both costs in every split.
If positive total logarithmic measures tended to zero, eventually both extremal nonzero coefficients would have modulus one by the root formula in the two orientations after removing a monomial.
Sign normalization gives monic realizations with nonempty exterior lists and exactly those measures.
The first bound in (3) then contradicts even the proposed little-oh estimate on a subsequence for fixed \(p\).
Finiteness for each list follows by taking \(x=h\) in condition 4 and gives no such control.
For the indicator of \(\{2^j:0\le j<t\}\) with \(t\) a positive integer, \(Y_p=1\) and the quadratic norm is \(\sqrt t\).

### Arithmetic controls

In G0910 v6 the small negative constant perturbation of \((x-2)C_\ell(x)\) moves the simple root at two to the right since \(C_\ell(2)=2\).
The other roots remain simple in \((-2,2)\).
The lift \((z-1)^2(z^{2\ell}+1)-q^{-J}z^{\ell+1}\) has power sums two through every prescribed index below \(\ell\).
The added reciprocal blocks have no low terms after the constant and their phases can avoid all coincidences and endpoints.
The leading trace coefficients are fixed by a unit triangular transformation.
The remaining coefficients admit arbitrarily close one-prime approximations preserving this open signature.
For trace degree \(g\), the constant coefficient has valuation \(-J\) with \(\gcd(J,g)=1\).
Choosing \(J\) sufficiently large after the nonconstant entries puts each intermediate coefficient strictly above the line joining \((0,-J)\) and \((g,0)\).
At a root of valuation different from \(-J/g\), either the leading or constant term alone would have the least valuation, which is impossible.
Any monic rational factor thus has degree divisible by \(g\).
A compact real embedding makes \(x^2-4\) negative, giving the irreducible quadratic lift.
The inverse triangular transformation would take an integral monic lift back to an integral trace polynomial, impossible at its constant.

In G0916 v5 twice the prescribed coefficients \(\cosh(n\eta)/n\) give the Taylor logarithm of \(1/V\) through \(K\) since \(V=(1-e^\eta z)(1-e^{-\eta}z)\).
Taylor approximation of the exponential preserves the jet of \(1/V\) and nonvanishing on the closed disk.
The increasing phase of \(z^DO^*/O\) gives \(D+\deg O\) simple circle roots, while \(D>K\) keeps the jet of \(SV\).
The positive reciprocal pair and simple circle roots persist under the real reciprocal perturbation by isolation and reciprocal conjugation.
With degree a power of two, shifting by one gives a pure power modulo two and constant two modulo four by the paired even coefficients and central multiple of four.
This gives Eisenstein irreducibility, and a free numerator prime to three over \(3^e\), \(e>0\), forces a genuine denominator.
Hence both singleton lists fail condition 3, despite long integral data in their respective polynomials.

A fixed initial segment of the rounding data cannot decide admissibility for unrestricted multisets.
For \(m\) beyond that segment take the roots of \((z^m-2)(z^m-3)\) and, separately, of \((z^m-3/2)(z^m-4)\).
Both lists have size \(2m\), measure \(\log6\), and zero \(r,u,\epsilon,h\) through \(m-1\) by rotation.
Only the first is admissible, since an algebraic integer cannot have \(m\)-th power \(3/2\).
This tests the finite-prefix interpretation without imposing any fixed degree.
Cyclotomic factors add only circle roots, so even repeated factors leave (1) unchanged, independently of any changes to full traces.

Let a realization have coefficient length at most \(T\), unchanged by reversal, with \(s\le T\) nonzero terms.
Then \(1\le\sup|P|\le T\) and \(0\le\mu\le\log T\).
In G0147 v203 the measurable-set inequality on one period has purely imaginary frequencies, so for \(s\ge2\) it gives \(\nu\{|P|<e^{-t}\}\le A_0 e^{-t/(s-1)}\) for \(t\ge0\), including null sets.
Integration against \(2t\,dt\) bounds the negative logarithm's second moment by \(2A_0(s-1)^2\), also valid for one term.
At frequency \(n>0\) the centered log modulus has Fourier coefficient \(-c_n/2\).
For a circle base the radial coefficients converge in \(\ell^2\) by domination by \(1/n\), and the pointwise limit away from the zero identifies the boundary logarithm.
Thus
\[
 \|c\|_2^2=2\|\log|P|-\mu\|_{L^2(d\nu)}^2
 \le 2\big((\log T)^2+2A_0(s-1)^2\big).
\]

On any finite prefix \(b=e-k=Kc+\epsilon\) is integral and \(|Kc|\ge |b|-1/2\ge |b|/2\) on its support, including ties.
Let \(t\) be the support size, \(X\) the prefix norm of \(c\), and \(L(x)=1+\log\log(3+x)\).
For support indices \(u,v\) the absolute row Gram entries of \(K\) and column Gram entries of \(J\) are bounded respectively by
\[
 \frac{\sum_{d\mid\gcd(u,v)}d^2}{uv},\qquad
 \sum_{\operatorname{lcm}(u,v)\mid n}\frac{uv}{n^2},
\]
both at most \(\zeta(2)\gcd(u,v)^2/(uv)\).
For \(t>0\), take the terminal sum in LR17b Theorem 5 with the distinct dilations in increasing order and \(f(x)=\{x\}-1/2\).
Its mean is zero, its nonzero Fourier coefficients are \(-1/(2\pi i j)\), and matching harmonics give inner products \(\gcd(u,v)^2/(12uv)\).
Thus the unnormalized gcd matrix has norm \(O(L(t)^2)\), with bounded small sizes handled entrywise.
The extra \(1/t\) in the separate printed formula (4) is never used.
Taking absolute test coefficients gives restricted map norms \(O(L(t))\).
Hence \(\sqrt t\le\|b\|_2\ll L(t)X\) and \(L(t)\ll t^{1/4}\) give \(t\ll(1+X)^4\).
It follows that \(\|Jb\|_2\ll L(X)^2X\) on the prefix, trivially also for empty support.
This argument needs no crossing restriction.
Since \(Jb=c+h\), increasing the prefix proves the asserted uniform bound in terms of \(T\) alone.

For odd \(n\ge3\), the four nonzero coefficients in line 111 have absolute sum eight.
The circle map \(z^n(z-3)/(1-3z)\) winds \(n-1\) times, giving at least \(n-1\) distinct preimages of \(-1\).
Values \(-8\) at three and \(4^n-11>0\) at four give an exterior root, and reciprocity gives the remaining interior root.
A torsion root \(\xi\) would make \(\xi^n+\xi=(1+\xi^{n+1})/3\) an algebraic integer with all conjugates of modulus at most \(2/3\).
Its norm forces vanishing, hence \(\xi^{n-1}=\xi^{n+1}=-1\), impossible for odd \(n\).
The factor containing the exterior root must contain its inverse by the unit constant term.
Any remaining factor would be cyclotomic by Kronecker, proving the Salem assertion even at \(n=3\).
The measures exceed \(\log3\), so this family gives no shrinking sequence.

### Sources and limits

I inspected [Cantor, pp. 362 and 365](../../literature/pdf/Can63.pdf#page=1) and [Berstel and Reutenauer, Chapter 7, Corollary 1.2, p. 122](../../literature/pdf/BR10.pdf#page=134).
The uniform positive-log mean satisfies the holomorphic bounded-characteristic criterion, and the reduced rational fraction can be scaled to denominator constant one.
These are the classical rationality and Fatou normalization identifications for steps proved locally in v201.
I accept [Lewko and Radziwiłł, Theorem 5](../../literature/pdf/LR17b--arxiv.pdf#page=5) and [Turán–Nazarov as stated by Bownik and Speegle, Theorem 2.1](../../literature/pdf/BS13--author-journal.pdf#page=3) at statement and applicability depth after checking the retained pages and the specializations above.
I did not re-audit these external proofs.
For the weighted Schur test and Young's inequality I used the direct estimates above and compared the attribution locators in v7 and [R1483](Yin_R_G1483_v1.md#finding).
I did not reopen those two remote sources.

After my own checks I compared the corresponding parts of [R1439](Yin_R_G1439_v1.md#finding), [R1473](Yin_R_G1473_v1.md#finding), [R1477](Yin_R_G1477_v1.md#finding), [R1480](Yin_R_G1480_v1.md#finding), [R0562 v1941](Yin_R_G0562_v1941.md#finding), [R1237](Yin_R_G1237_v1.md#finding), [R1241](Yin_R_G1241_v1.md#finding), [R1184](Yin_R_G1184_v1.md#finding), [R1378](Yin_R_G1378_v1.md#finding) and [R1479](Yin_R_G1479_v1.md#finding).
The current v201 credits Fatou's lemma and v203 explicitly uses normalized arclength.
I found no circular or unresolved mathematical input for the conclusions stated at the start of this finding.
The checks exclude the separate v7 support theorem and cutoff, the uniform denominator length in v201, unrelated resultant and separation estimates of the controls, and the history of the strategy attribution at line 76.
No unrestricted upper bound on \(\mathcal B_p(h)\) or answer to [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) follows.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Test](../../claims/Yin_C_G0909_v8.md#test) | Full multiset domain, (1), equivalence of conditions 1–4, singleton test and (2), with the precise exception and missing source at lines 35–36. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0909_v8.md#arithmetic) | All four implications, real rounding, divisor bounds, formal integrality, analytic mean, rational reduction and exact multiplicities. |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0909_v8.md#scales) | Both inequalities (3) without admissibility, uniformity and endpoints, sufficient subsequence criterion, truncation and example. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0909_v8.md#controls) | Both failed rational models, finite prefixes, cyclotomic invariance, full quadratic bound for bounded length and growing Salem family. |
| [Finding](#finding) | [Coefficient conventions](../../claims/Yin_C_G0909_v7.md#coefficients) | Inverse weights, zero extension, dyadic norms and reflected Fourier formula. |
| [Finding](#finding) | [Analytic factors](../../claims/Yin_C_G0909_v7.md#analytic) | Single numerator, denominator one, existence and quadratic excess for the exterior product. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0909_v7.md#matrix) | Both absolute matrix estimates (6), spacing, weighted sums and block duality including exponent one. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0909_v7.md#crossing) | Specialization of (7)–(8) with zero denominator tail and the strict prefix. |
| [Finding](#finding) | [Integers](../../claims/Yin_C_G0909_v7.md#integers) | Integral domination in (9) on arbitrary prefixes, global convolution proof and dyadic (10) for the required exponents. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0147_v180.md#last) | Integral recursion, sign and Möbius inversion for constant-one series. |
| [Finding](#finding) | [Meromorphic series](../../claims/Yin_C_G0147_v201.md#poles) | Pole-free case of (2) through rationality, coprimality and denominator normalization. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v199.md#separation) | Real coefficient energy and separation by the first nonzero integer coefficient in the germ application. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Two rounding bounds and choice of parameters for separation. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Small sumset, threshold order and disjoint bands. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0147_v199.md#collision) | Output entropy, restored tails and exact rational relation. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Normalized factors, constant boundary modulus and circle logarithms only. |
| [Finding](#finding) | [Restricted maps](../../claims/Yin_C_G0904_v227.md#integer) | Absolute row and column Gram bounds and cardinality argument only. |
| [Finding](#finding) | [Moment](../../claims/Yin_C_G0147_v203.md#moment) | Single integer polynomial of bounded length, Haar sublevel bound and integration with no degree dependence. |
| [Finding](#finding) | [One prime](../../claims/Yin_C_G0910_v6.md#range) | Unique positive exterior root, irreducible monic rational minimum and genuine denominator. |
| [Finding](#finding) | [Seed](../../claims/Yin_C_G0910_v6.md#seed) | Simple trace roots and initial agreement. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_G0910_v6.md#amplification) | Reciprocal blocks, open signature and fixed rational prefix in the trace lift. |
| [Finding](#finding) | [Prime valuation](../../claims/Yin_C_G0910_v5.md#arithmetic) | Single valuation, degree divisibility, compact embedding and denominator obstruction. |
| [Finding](#finding) | [Integral initial coefficients](../../claims/Yin_C_G0916_v5.md#model) | Positive reciprocal pair, zero prefix, irreducibility and denominator at three. |
| [Finding](#finding) | [Low harmonics](../../claims/Yin_C_G0916_v5.md#frequencies) | Prescribed first coefficients of the even trigonometric polynomial. |
| [Finding](#finding) | [Rational realization](../../claims/Yin_C_G0916_v5.md#realization) | Outer Taylor jet, simple roots and congruences in the approximation. |
| [Finding](#finding) | [Circle realization](../../claims/Yin_C_G0921_v1.md#realization) | Positive phase derivative and full circle count. |
| [Finding](#finding) | [Cyclotomic products](../../claims/Yin_C_G0147_v125.md#tests) | Invariance of the exterior multiset only. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0925_v1.md#salem) | Length eight and Salem minimality for every odd delay at least three. |
| [Finding](#finding) | [Winding](../../claims/Yin_C_G0147_v140.md#roots) | Circle preimage count for the linear seed. |
| [Finding](#finding) | [Pisot definition](../literature/DP55/Yin_U002.md#least-limit) | Positive real algebraic integer and strict disk condition. |
| [Finding](#finding) | [Salem definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree, inverse and circle conjugates, with the equivalent criterion checked in Smyth Lemma 1. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities and primitive minimum convention. |
| [Finding](#finding) | [Bounded characteristic](../literature/Can63/Yin_U001.md#bounded-characteristic) | Holomorphic integral criterion and normalized arclength. |
| [Finding](#finding) | [Cantor](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 for the integral Taylor series as attribution. |
| [Finding](#finding) | [Gcd estimate](../literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5 for sawtooth dilates and the unnormalized matrix. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 with purely imaginary exponents and arbitrary positive-measure sublevel sets. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integral factors with nonzero constant and all roots on the circle. |
