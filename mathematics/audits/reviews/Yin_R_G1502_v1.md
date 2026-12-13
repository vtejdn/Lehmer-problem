---
author: Yin
---

# Signed products on the even-delay Salem family and rational reciprocal polynomials

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T19:14 UTC I independently reviewed the [fixed candidate](../../claims/Yin_C_G0917_v19.md#controls) for Yin, the human record author.
Its SHA-256 was `A4DC7969FE11C78123E21B5715237FF8CFF5B6BDFDA37591F8736C869FA142F2`.
I was outside proof development and received the fixed input and review assignment without proposer discussion or defenses.
I checked the statements, proofs and necessary interfaces before consulting prior project findings on the related arguments.
I found **no mathematical gap in (1), (2) or (3)** or in the stated consequences.
This finding supports acceptance at those scopes and makes no assessment decision.

### Normalization and the two-prime test

The logs are real and even almost everywhere, including after any allowed correction and centering.
For a monic polynomial with nonzero constant term, [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) at radius one subtracts the interior root logs from the log modulus at zero.
This leaves the exterior root logs, with multiplicities and integrable singularities at boundary roots.
Powering multiplies this mean by \(e\), and each cyclotomic log has mean zero.
This verifies the signed mean and the absolute budget before cancellation.

The real parts of the damped log series for \(1-z\) converge in \(L^2\) by square summability of \(1/n\) and identification of the pointwise limit off one.
Thus \(\log|1-z^h|\) gives \(y(n)=h/n\) for \(h\mid n\) and zero otherwise.
On multiples of \(h\), inversion gives \((h/n)\sum_{d\mid n/h}\mu_{\rm M}(d)=\mathbf1_{n=h}\).
Cyclotomic factorization and inversion give integral combinations in both directions.
Constants affect no positive row.
Multiplying over the \(e\) inverse images gives the full powered modulus root by root, and integrating the sum of logs against the character of index \(n\) gives \(e\widehat{\log|P|}(en)\).
This checks (4) even at collisions.

After Cauchy–Schwarz the enlargement applies to nonnegative squares.
For \(h=|q-q'|>0\) the absolute second derivative is \(2R^3h/(qq'x^3)\), between \(h/(64R^2)\) and \(2h/(9R^2)\) throughout.
I checked [Graham and Kolesnik, Theorem 2.2, p. 8](https://assets.cambridge.org/97805213/39278/excerpt/9780521339278_excerpt.pdf#page=8) in the publisher's excerpt.
The phase is real and twice continuously differentiable with \(\lambda=h/(64R^2)\) and ratio bound \(128/9\), independently of the twist and sign of \(T\).
The resulting bound is \(O(\sqrt h+R/\sqrt h)\) including endpoints.
The direct proof works too.
Monotone increments with spacing comparable to \(h/R^2\) span \(O(h/R)=O(1)\), hence meet only boundedly many integer neighborhoods of radius \(\sqrt h/R\).
Their deletion costs \(O(1+R/\sqrt h)\), and on each remaining interval the reciprocal difference multiplier has supremum and variation \(O(R/\sqrt h)\).
The diagonal costs \(O(R^2)\) and the other terms cost \(O(R\sum_{h\le R}(\sqrt h+R/\sqrt h))=O(R^{5/2})\).
The outside factor \(O(R)\) in the square gives (7).

The pushforwards select exactly the divisors of \(m\) with total variation at most \(2b(m)V\).
Only primes among \(p,q\) absent from \(m\) add squarefree divisors, of total reciprocal weight at most \(b(m)(2/R+1/R^2)\).
This verifies the \(6b(m)V/R\) error even if either or both primes divide \(m\).
Failure of (6) makes the real phases modulo one lie within \(1/100+0.006\log R/R<1/6\) for large \(R\).
Their exponential average therefore has real part at least \(1/2\).
The convolution series converges absolutely in variation by submultiplicativity, has coefficient \(\mathrm e(-\widehat\sigma(n))\), and costs at most \(\exp(4\pi b(m)V)\).
Integrating the uniform twist with \(\tau=-t/(2\pi)\) and dividing by at least \(R^2/(16\log^2 R)\) bounds that average in modulus by
\(O((\log R)^2R^{-1/4+4\pi/1000})=o(1)\).
This proves (6) uniformly in \(m\).
The conclusion applies separately to every corrected and centered function with the same lower bound, hence to the infimum.

I checked [Ked07, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) with modulus one, \(A=3\) and \(\epsilon=1\).
Each prime interval of length \(R\) here has count asymptotic to \(R/\log R\), ample after the stated deletions.
The same input covers the dyadic choices of \(\ell\) and the primes near \(Y\).
In partial summation for \(1/p\) the endpoint error tends to zero and the integrated error converges by \(\int_2^\infty dt/(t\log^3t)<\infty\).
Weight \((\log p)/p\) gives \(O(\log x)\).
The summable log-product remainders give both estimates in (8), the second by division.

### The Salem minimum and its Fourier series

Multiplication by \(z-1\) gives the displayed \(F_N\).
The pointwise reciprocal of the disk automorphism contributes winding \(-1\) and phase derivative \(-3/(5-4\cos t)\).
The combined derivative is at least \(N-3\), giving exactly \(N-1\) simple circle roots, including one at \(z=1\).
The signs from \(F_N'(1)=3-N\) and \(F_N(2)=3\), followed by anti-reciprocity, exhaust the remaining two roots.
For every fixed \(1<t<2\), the negative \(t^N(t-2)\) eventually dominates.
In fact the exterior root increases with \(N\) since increasing the delay decreases the polynomial at that root.

Modulo two the derivative of \(z^{N+1}+1\) is \(z^N\), so the reduction is squarefree.
For odd \(s\) the disjoint reduced cyclotomic factors of \(z^s-1\) separate exact orders by excluding all proper divisors.
Substitution into \(\Phi_{2s}\) gives \(\overline{\Phi_{2^vs}}=\overline{\Phi_s}^{\,2^{v-1}}\) for \(v\ge1\), so the reduced roots still have order \(s\) and now have multiplicity \(2^{v-1}\).
Consequently \(v\le1\) and \(s\mid N+1\).
For odd order the substitution gives \(2(\zeta-\zeta^{-1})\), leaving only \(\zeta=1\).
For order \(2s\) the quotient \((N+1)/s\) is odd, giving \(2(\zeta+\zeta^{-1}-1)\), which requires order six, excluded by \(3\nmid N+1\).
This also excludes order two.
The unit constant of each monic integral factor forces the contracting and expanding roots together.
Any remaining factor has only circle roots and is excluded by [Kronecker's theorem](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
This proves irreducibility and the Salem assertion even at \(N=6\).
Transitivity would send any collision to one involving the unique largest root, which is impossible.
The powered minima thus have full degree, distinct largest moduli and no common or torsion factors.
The extra powered root of \(F_N\) is always one, so passing between the two polynomials translates the group of allowed corrections.

For (10), pushing forward by the circle phase gives density at most \((N-1)/(N-3)\) by summing inverse speeds.
This transfers the damped log convergence to \(L^1\).
On the circle \(B(z)=b_0(1/z)\), so in the \(j\)-th term taking the real part selects both indices \(jN-n,jN+n\), each with multiplier \(1/j\) after applying \(-2\).
The factor \(2z-1\) gives \(2^{-n}/n\).
On radius \(4/3\) the quotient bound is \((11/3)/(2/3)=11/2\).
The Cauchy majorants therefore have successive ratio at most \(6(3/4)^N\), bounded away from one for sufficiently large \(N\).
This justifies passage to the undamped coefficients at each \(n\).
The zero index contributes exactly \(M_N(n)\).
All other nonnegative indices are at least \(L_1\) since both \(N,n\) are multiples of it.
The two tails start at \(\lfloor n/N\rfloor+1\) and \(1\), respectively, proving the uniform (9).
The crude bound follows from \(\log^+|F_N|\le\log6\) and nonnegative log mean.
It does not require the geometric estimate at \(N=6\).

### Isolation on the progression

Since \(j\mid D_0\), \(m\) is integral.
We have \(a/2\le R^3\le a^2K/2\), so deleting divisors of \(j\) costs \(O(\log R)\), and \(r\le8R^2=o(a^5)\).
Besides primes at most \(K\), only \(\ell,p,q\) can occur in \(mr\) for large \(a\).
Thus \(v_\ell(mr)=1\) and \(b(mr)\ll\log(2K)\).
The absolute row weight before the divisor sum is at most \(a^2K(K+1)/2\).
The crude bound for \(\ell\mid d\) costs this weight times \(O(b(mr)/\ell)\).
Otherwise \(n\) is a positive multiple of \(\ell\) and \(n/N=ir/(jd)\le r\).
The same weight times \(O(b(mr)(2^{-\ell}+6^{r+1}(3/4)^\ell))\) tends uniformly to zero.

For a main term \(jd\mid ir\) forces \(j\mid i\) since \((j,r)=1\), and hence \(i=j\) since \(1\le i\le j\).
Exactly \(d\mid r\) remain, regardless of \((m,r)\).
Writing \(x=-1/2\), the coefficient is
\[
 \frac{ec_e}{r}\sum_{d\mid r}\mu_{\rm M}(d)x^{r/d}
 =\frac{ec_e}{r}(x^{pq}-x^q-x^p+x).
\]
Since \(pq\ge3R^2\), the first three terms cost \(O(R2^{-R})\), leaving \(T/(pq)\) with the stated negative sign in \(T\).
The total error is eventually below \(1/100\) for every allowed vector and every allowed \(\ell\).
Equation (6) gives (1) since \(\log R\gg\log a\) and \(\log(2K)\asymp\log\log a\).
The vector \((1,-2,1)\) cancels both the degree and the signed measure.
At center zero each correction still has mean zero, so the positive log integral is half the absolute one.

### Density, separation within one group and the common delay

The exact \(\mathcal S\)-part counts a prime once for each power dividing \(e\).
At most \((X+1)/p^v+1\) integers in the interval are divisible by \(p^v\).
The mean of \(\log b\) is therefore bounded by \(\sum_{p\in\mathcal S}\log p/(p-1)+Y\log(2X)/(X+1)\).
Division by \(\log B_0\) gives a discarded fraction \(O(1/\sqrt{\log B_0})+o(1)\).
This set is independent of the cap.

For the maximal active \(s\), \(X/B_0\le s\le2X\) and \(C_s\ge1\).
Writing \(L=\log B_0\), we have \(t=2\sqrt L+O(1)\) and \(\log(M_0/t)\ge\sqrt L-O(\log L)\).
The product formula for the binomial coefficient gives \(\binom{M_0}t\ge(M_0/t)^t>B_0\) eventually.
The products are distinct by unique factorization and bounded by \(Y^t\le B_0^2\).
Factoring \(x_i\) out of each row gives the Vandermonde determinant with \(B_0(B_0+1)/2\) total factors including those removed.
Their moduli are at least \(2^{-B_0^2-1}\), since unequal powers differ in modulus by at least half the larger one.
The cofactor bound gives
\[
 \max_i|A_{h_i}|\ge
 \frac{C_s\,2^{-(B_0^2+1)B_0(B_0+1)/2}}{B_0 B_0!}.
\]
Inverting \(G\) costs at most \(h_i\le B_0^2\).
Every selected divisor, including \(h=1\), has \(b(h)\le\exp(2t/Y)=O(1)\).
This proves (12) even when \(A_1=0\).
For instance \(u_5=1,u_7=-4\) alone give \(A_1=0\) and \(G_5=-255/2^{33}\).

It follows that \(R^3\ge C_s X\exp(-O(B_0^4))/B_0^3\ge C_s X^{3/4}\) eventually.
Consequently \(R\ge X^{1/4}\), \(C_s\le R^3\) and deleting prime divisors of \(s\) costs \(O(\log R)\).
The two test primes exceed \(B_0^2\) and \((s,hr)=1\).
Since \(s\mid D_1\) and \(D_1\) has no factors from \(\mathcal S\), only \(2,3\) and primes in \((Y,2X]\) need be counted for \(D_1/s\).
The bounded factors from \(h,\ell\) and (8) prove (13).

For an active \(s'b'\), the condition \(sd\mid s'b'hr\) forces \(s\mid s'\) because \((s,b'hr)=1\).
Maximality forces equality.
The common divisor constraint then reduces exactly to
\[
 \gcd(b'hr,(N/s)hr)=hr
\]
since \((b',N/s)=1\).
This works even for primes shared by \(b'\) and \(h\) or by \(r\) and \(N/s\).
All \(d\mid hr\) are \(\ell\)-free.
The factor \(sb'/d\) divided by \(b'hr/d\) gives \(s/(hr)\), so the entire main contribution is \(sG_{hr}/(hr)\).
Writing \(d=pq\delta\) contributes \(+G_h\) to \(G_{hpq}\).
At most \(3h\) other terms remain, each bounded by \(B_0 C_s2^{-R}\).
After rescaling, \(O(XB_0 R2^{-R})=o(1)\) uniformly over all caps by the lower bound on \(R\).

Choose \(X\) first so this last error is below \(1/300\) and all absolute thresholds hold.
For fixed \(X,C_X\) the integer vectors and all their chosen prime pairs form a finite list independent of \(\ell\).
Once \(\ell>\max(2X,p,q)\), it occurs exactly once in \(mr\).
The discarded divisors cost \(O(C_X X^2 b(mr)/\ell)\).
For the rest \(n\ge\ell\) is divisible by \(\ell\) and \(n/N\le2Xhr\), giving the displayed replacement error by (9).
Here \(b(mr)\le b(m)b(r)\) stays bounded for fixed \(X\).
Both errors together fall below \(1/300\) for the entire list for every sufficiently large prime \(\ell\).
Thus the total is below \(1/100\), and (6) gives \(\gg\log Y\asymp\sqrt{\log\log X}\).
This proves (2) with one common \(N\) at a time, arbitrarily large, with a threshold allowed to depend on the cap.

### Joint prescription and rational realization

A vector of weighted size at most \(B\) has support in \([1,B]\) and \(|c_e|\le B/e\).
There are finitely many, so separate scales can meet all three strict inequalities and the prime count and test thresholds.
Each index in (14) has exactly one or two prime factors above \(B\), counted with multiplicity.
Removing them recovers the small multiplier.
They identify the block and the disjoint intervals identify their roles.
Repeated one-prime prescriptions agree and all these indices exceed \(K_1\).
Thus the assignments for different vectors can coexist, including opposite signs.

For the assigned block \(y_c(pq)=R^3/(pq)\), \(y_c(p)=y_c(q)=0\), and \(y_c(1)=-2\sum c_e\sinh(e\eta)\).
The last term in inversion has positive multiplier \(1/(pq)\), hence costs at most \(2B\sinh(B\eta)/R^2<1/1000\).
Row errors below \(1/(1000B)\) cost at most \((1+1/p)(1+1/q)/1000\le4/1000\) after weighting and inversion.
The slack holds simultaneously with no restriction on the corrections.

For a root \(\alpha\), expansion of \(\log|z-\alpha|\) gives the positive row \((\bar\alpha/\max(1,|\alpha|)^2)^n/n\) in the \(y\) convention.
For real polynomials conjugation permutes the multiset, giving the formula in the candidate.
This checks reflection directly for rational coefficients too.
Thus \(y_V(n)=2e^{-n\eta}/n\) and on low rows \((y_V-y)/2=\cosh(n\eta)/n\).
The exponent defining \(O_\infty\) has real part \(b\) on the circle and agrees with \(-\log V\) through degree \(K_1\) at zero.
Exponentiation and truncation preserve \(VO\equiv1\bmod z^{K_1+1}\).
Uniform relative approximation to a zero-free function on the compact disk gives the stated log accuracy and nonvanishing.

Once the finite rows and \(O\) are fixed, arbitrarily large powers of two allow all conditions on \(M,D\).
The reflected roots of \(O\) lie strictly inside the disk.
Each Blaschke factor contributes the displayed positive Poisson kernel to phase speed.
The speed is at least \(D\) and the winding \(D+d\), giving exactly \(D+d\) simple circle roots for \(O+z^DO^*\).
Its leading and constant coefficients are one and reversal interchanges the summands.
The density bound \((D+d)/D\le2\) transfers the radial \(L^1\) limit.
For \(0<\rho<1\) the analytic log series converges uniformly and starts at degree \(D\), so its real part and then its limit have no frequencies \(|n|<D\).
Consequently \(P^0\) retains the exact zero coefficients and their reflections, the simple pair \(e^{\pm\eta}\) and all target rows to within \(2/(10000B)\).

At fixed \(M\), the reflected pairs can be rounded on mesh \(2/3^v\) and the free central numerator can even be chosen \(4\bmod12\).
This keeps the central numerator prime to three and makes \(3^vP\) primitive.
Translation and its inverse preserve content.
The leading numerator is odd, the paired even interior terms contribute multiples of four at one, and the endpoints contribute \(2\cdot3^v\equiv2\bmod4\).
The shift reduces to \(z^M\) modulo two since \(M\) is a power of two.
Both factors in a nontrivial integral factorization would retain positive degrees modulo two and have even constants, contradicting the constant modulo four.
Primitivity transfers the conclusion to \(\mathbb Q\).

At the simple roots the derivative is nonzero, giving one nearby root per disjoint neighborhood for sufficiently close coefficients.
Near each original positive root, complex conjugation preserves the nearby root by uniqueness, so it remains real and positive.
Near each original circle root, the image of the perturbed root under \(z\mapsto1/\bar z\) tends to the same original root and must coincide with the perturbed root by uniqueness.
The measure can therefore be kept strictly between \(\eta/2\) and \(2\eta\).
The continuous reflected formula permits the additional error \(1/(5000B)\) on all finitely many rows at once, even though the exterior radius can change.
The sum of both errors is below \(1/(1000B)\).
With \(m=1\), (6) gives a lower bound greater than \(H+1\) for each block, proving (3) for the same polynomial.
Transitivity again ensures full degree under every positive power.
The primitive measure is \(v\log3+m(P)\) with \(v\ge1\).
No uniform perturbation radius as \(M\) or the parameters vary is needed.

As supplementary checks I evaluated the main-term divisor sums in exact rational arithmetic on individual progression and density basis vectors, including \(pq\mid m\).
For example, with \(s=96\), smaller groups \(88,78\), \(b'\in\{5,7\}\), \(h\mid35\), \(r=11\cdot13\) and \(N=6\operatorname{lcm}(96,88,78)\cdot1013\), both smaller groups give zero and the top group gives the coefficient above even for \(b'\mid h\).
I also checked the block identities for all 52 nonzero vectors of weighted size at most five at \(\eta=\log2\), with two distinct primes per side and disjoint prime sets.
These are finite algebra checks only.
The threshold, density and existence conclusions use the estimates and continuity arguments above.

### Dependency scope, attribution and limits

I accepted the centered Hay59 formula and Ked07 prime count at statement scope after checking the indicated original pages, without re-auditing their full proofs.
The latter supplies no numerical threshold here.
I also checked the root-squaring proof in MV226, version 1.0 at commit `25cfec788c330430968048a3f95a88e2d952f440`, §§2(g)–3.
The monic iterates stay in a finite coefficient box, and repetition permutes the powered roots, forcing each nonzero root to be torsion.
For cyclotomic factorization and irreducibility I used [Bel17, pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) at its recorded scope, including the minimal polynomial of a primitive root, without a new proof audit of irreducibility.

The draft names Eisenstein without a precise locator.
For any adoption, the matching reference is [Conrad, Con26d, Appendix A, Theorems A.2 and A.4, pp. 6–8](../../literature/pdf/Con26d--author.pdf#page=6).
I inspected the primitive factorization and nonmonic criterion there directly.
[The earlier source unit](../literature/Con26d/Yin_U001.md#con26d-u001) covers only the monic variants.
For attribution of the Mertens estimate in (8), [Williams, Wil74, p. 353, (1.1)](../../literature/pdf/Wil74.pdf#page=1) gives the product with minus signs.
Taking logs with summable quadratic remainders gives the reciprocal-prime asymptotic, and multiplication by \(\prod_{p\le x}(1-p^{-2})\) converts the reciprocal product to the plus product.
I checked this statement only.
These locators supplement the local derivations and leave no unresolved mathematical premise.

After my checks I compared the earlier findings on the [odd delay](Yin_R_G1324_v1.md#finding), [order argument](Yin_R_G1277_v1.md#finding), [convolution](Yin_R_G1450_v1.md#finding), [reflection](Yin_R_G1483_v1.md#finding), [circle completion](Yin_R_G1178_v1.md#finding) and [rational power model](Yin_R_G1184_v1.md#finding).
These are precedents or comparisons.
The present proof verifies its own even delays, convolution sign, Fourier convention for real polynomials and simultaneous realization.
In particular it uses neither the small-radius separation theorem of v16 nor any premise from [v18](../../claims/Yin_C_G0917_v18.md#separation).
The earlier rational model has bounded centered first moments, with quadratic norm at least \(2H_j\) and absolute tail integral at least \(1/64\) above \(H_j\) for its admissible sums.
The comparison transfers none of its additional cross-seed or periodic-profile conclusions to (3).

For \(\eta_j=1/j\), the absolute measure condition in the example implies \(\sum e|c_e|<2j^2\).
The choice \(c_1=1\) forces divergence even with the mean as center and no correction.
In (1) and (2) coprimality leaves the entire absolute budget, at least \(a\,m(P_N)\) or \(X\,m(P_N)\), respectively.
Adjoined cyclotomic multisets stay Galois invariant under powers, so they translate the correction group without affecting the infimum.
Common nontorsion factors can instead cancel, as the root \(4\) does between powers one and two of \((z-2)(z-4)\) with opposite signs.
The integer examples have growing budgets and the rational examples pay at least \(\log3\) in normalization.
Neither addresses the full gap required by [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted formulation cited by the candidate](../../tasks/Yin_T_G0002_v1.md#contract).
This mathematical review makes no Task completion or formalization claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statements](../../claims/Yin_C_G0917_v19.md#controls) | Definitions, means, budgets and all hypotheses, simultaneous quantifiers and conclusions of (1)–(3). |
| [Finding](#finding) | [Two-prime test](../../claims/Yin_C_G0917_v19.md#rows) | (4)–(8), multiplicity, corrections, arbitrary common prime divisors, derivative and variation bounds, constants and prime estimates. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0917_v19.md#salem) | Roots, torsion, irreducibility, degree and measure, boundary limits, exact series (10) and uniform (9). |
| [Finding](#finding) | [Progression](../../claims/Yin_C_G0917_v19.md#progression) | (11), all divisors, uniform errors, sign and scale, (1) and both cancellations. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0917_v19.md#density) | Retained fraction, (12)–(13), group isolation, full signed sum, cap and common delay, absolute growth in (2). |
| [Finding](#finding) | [Rational targets](../../claims/Yin_C_G0917_v19.md#rational) | All blocks in (14), low rows, compatibility, weighted errors and simultaneous test margin. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0917_v19.md#realization) | Taylor coefficients, missing frequencies, perturbation, primitive Eisenstein shift, degree, pair and measure, continuity and (3). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0917_v19.md#limits) | Shrinking rational measures, prior model comparison, integer budgets, reducible inputs and unrestricted scope. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered disk identity and boundary zeros at radius one. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one, prime intervals and partial summation. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Monic integral factors with nonzero constant and all roots in the closed disk. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Integrality, divisor factorization and irreducibility for exact torsion orders. |
| [Finding](#finding) | [Odd delay](../../claims/Yin_C_G0147_v71.md#heights) | Origin of the polynomial only. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0147_v25.md#torsion) | Modulo two order method and its application to the changed polynomial. |
| [Finding](#finding) | [Convolution precedent](../../claims/Yin_C_G0917_v16.md#progression) | Convolution exponential and additive twists only. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0909_v7.md#coefficients) | Individual reflected factors and translation from bases to conjugation-invariant root lists. |
| [Finding](#finding) | [Binomial logs](../../claims/Yin_C_G0916_v5.md#rows) | Cyclotomic span and Fourier normalization. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0916_v5.md#orbit) | Inverse-image average with the full multiplier. |
| [Finding](#finding) | [Rational precedent](../../claims/Yin_C_G0916_v5.md#realization) | Outer polynomial, reciprocal completion, perturbation and power degrees. |
| [Finding](#finding) | [Earlier moment bounds](../../claims/Yin_C_G0916_v5.md#model) | Bounded first moments and quadratic and tail comparison only. |
| [Finding](#finding) | [Circle precedent](../../claims/Yin_C_G0921_v1.md#realization) | Undilated phase argument and stability of simple roots only. |
