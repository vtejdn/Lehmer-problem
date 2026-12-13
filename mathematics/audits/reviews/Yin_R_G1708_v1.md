---
author: Yin
---

# Independent review of positive density for signed exterior power sums

## Finding

**The whole proof of (2) in [C917 v119](../../claims/Yin_C_G0917_v119.md#statement) passes at its stated scope.**
For each fixed positive integer \(m\), the same \(c,\epsilon\) and smallness threshold for \(g\) work for every admissible nonempty list of length at most \(m\), all allowed signed weights and angles, both endpoints and the interior of the \(\omega\) interval, and every allowed real sequence \((b_d)\).
The successful indices can depend on these data.
I found no unresolved premise or necessary repair.
This evidence supports adoption and makes no assessment selection.

At 2026-12-13T09:20 UTC I completed this review as an independent Codex reviewer for Yin, the human record author.
I had no part in development and no discussion with the proposer.
I received the fixed candidate and the requested tests, then reconstructed v119 and the entire [product estimate in v115](../../claims/Yin_C_G0917_v115.md#statement) before reading [R1704](Yin_R_G1704_v1.md#finding).
I subsequently compared that finding, its four bindings and the [v115 decision](../../claims/Yin_C_G0917_v115.md#decision-polynomial-product-shifts) with the actual argument and checked the method citations.
The v119 input has SHA256 `44C825227F5944846B5641D60C0A618FEB7C96DE01536D831760FDDD4B90A23C`.
The entire initial v115 input, SHA256 `DCA60B68DE07874486000046EE56827F478710B1CDD0E4EB08033CE237F9074C`, remains the identical first 9,969 bytes after the assessment was appended.
The resulting v115 file has SHA256 `64CB21F7409BF789C9BA75A2E48A53648A39C759284C54F321F9687531C2863D`.

### Common shift and real approximation

Throughout \(L^{5/4}\le T\le L^{3/2}\) we have \(L^{1/4}\le U\le\sqrt L\).
For any integer \(y\in[N,2N]\), integrating \(e^{(y/d)x}\) over \([-u_i,u_i]\) accounts for the division by \(y/d\) in \(r_{y/d}\).
Consequently the absolute tail after weighting by \(\omega b_d/d\) is at most
\[
 2m^2 e^{-3L/4}(1+\log(2N))=o(1),
\]
since \(2T/D\le L/4\).
This does not require the large divisors to persist under translation.

For the \(B\) of (3), the number of boxes is at most \(B^m\).
Two of the \(B^m+1\) multiples yield a positive difference \(q_0\le B^m\) with all errors at most \(2\pi/B\) in radians.
Here \(\log Q\le D\log D=O(\sqrt L\log L)\), so
\[
 \log(QB^m)\le (4m\sigma+o(1))L<L/4,\qquad
 2\pi Q/B\le e^{-3\sigma L}.
\]
Thus one \(q=Qq_0\) works for every starting index and every order.
For every \(d\le D\), \(d\mid Q\) preserves the divisibility test and makes \(2\pi Q l_i s/d\) an integer multiple of \(2\pi\) for integral \(s\).
The factor \(1/d\) cancels the \(d\) from \(1/((n+qs)/d)\), leaving exactly (4).

The small residuals of conjugate labels are opposite even for angle lifts differing by whole turns.
A real label has \(q_0\theta_i\in\pi\mathbb Z\) within \(2\pi/B<\pi\) of \(2\pi\mathbb Z\), hence zero residual, including for negative bases.
As \(n/d\) is integral, both exponential terms pair under conjugation for every real \(s\) in the approximation interval.
The denominator is real there, so all Taylor coefficients are real.

On the disk of radius \(R=e^{\sigma L}\), \(qR/n=o(1)\) and \(|\lambda_i^\pm|R\le(e^{-3L/4}+e^{-3\sigma L})R=o(1)\).
There is no pole in the disk.
The coefficient bound \(O_m(D e^{2T} R^{-j})\) follows also by averaging the absolutely convergent exponential and denominator series against the \(j\)-th Fourier mode on the circle.
Since \(H^2/R\le e^{-(\sigma-2h)L}\) and \((\sigma-2h)L(k+1)\ge8T\), the absolute Taylor error is \(O_m(D e^{-6T})\).
Also \(qH^2\le e^{(1/4+2h)L}=o(N)\), so the divisor bound applies at every required shift of \(n\in[N,3N/2]\).

### Orders and coefficient normalization

The lower cutoff on \(\Lambda_i\) gives \(\beta_i\le1+\log(4/\sigma)/L\), and the preceding bound on \(|\lambda_i^\pm|\) gives \(\beta_i\ge2\sigma\) eventually.
Thus \(\beta_i-h\ge1.9\sigma\), and \(t_i=1\) for some label while \(0\le\alpha\le1/4\).
These give \(2/3\le B_*\le1/\sigma\).
For \(x=n/N,\ y=j/U\) in (5), the normalized logarithm in (6) is the maximum of
\[
 (t_i-\alpha)-(\beta_i-h)B_*+(x-1)t_i-(\beta_i-h)(y-B_*).
\]
It is at most \(\zeta\) and at least \(-\zeta\) by using a maximizing ratio for the lower bound.
For \(t_i<\sigma/4\) the same expression is at most
\((1+\zeta)\sigma/4-1.9\sigma(2/3)<-\sigma\).
This gives the claimed relative suppression even with the slack in (6).
Every maximizer belongs to \(E\), where \(|\lambda_i|\ge qu_i\ge\sigma qg/4\), including equality at the cutoff.

Expanding \(n/(n+qs)\) gives the displayed falling factorial in (7) with sign \((-1)^l\).
Put \(v_i=jq/(n\Lambda_i)\le4j/(\sigma T)=O_m(1/L)\).
After division by \(\Lambda_i^j\), the term of index \(l\) is bounded by \(v_i^l d^{-(j-l)}\) for either exponential.
For \(d=1\) the terms with \(l>0\) therefore cost \(O_m(1/L)\).
For \(d\ge2\) the sum is at most \((1/d+v_i)^j\le(3/4)^j\).
Here \(e^{\pm nu_i/d}\le e^{nu_i}\), and \(D(3/4)^j\le(8U+1)(3/4)^{2U/3}=o(1)\).
At \(d=1\) the negative exponential on \(E\) loses at least the factor \(e^{-\sigma T/2}\).
These estimates give an additive uniform \(o(1)\) on the scale of (7), even when \(S_j(n)\) vanishes.
Only the leading divisor uses \(b_1=1\).

### Separation, phases and the uniform lower bound

A failure of uniformity in (8) would give a sequence with \(g\to0\) and normalized mean square tending to zero, allowing all the data, \(T,q,j\) and the maximizing labels to vary.
The finite bound \(m\) permits simultaneous subsequences for the labels in \(E\), weights and all scaled differences.
Finite angular differences on this scale have eventually additive small representatives, so the grouping is transitive.

For distinct groups, if the scaled angular distance diverges, the variation of \(A_i A_l\) is at most two because its logarithm is concave and the product lies in \([0,1]\).
Summation by parts therefore costs \(O(1/|\theta_i-\theta_l|_{2\pi})=o(N)\) before normalization.
If \(N|u_i-u_l|\to\infty\), bounding the product by the smaller of the two reciprocal amplitude ratios gives the exponential in v119.
Its sum is at most \(2/(1-e^{-|u_i-u_l|})=o(N)\), uniformly in the crossing location, including a crossing inside the interval.
The remaining phase factors have modulus one and the weights are bounded.

Some fixed \(l\) along a subsequence attains \(A_l=1\) on at least \(\zeta N/(2m)\) integers.
Within its group \(q\theta_{il}=O(q/N)=o(1)\), so congruence modulo \(2\pi\) with \(\phi_i-\phi_l=o(1)\) is equality eventually.
Hence \(\lambda_i/\lambda_l=1+O(1/T)\) along this subsequence and its \(j\)-th power tends to one since \(j/T=O_m(1/L)\).
Factoring out the full \(l\)-term without its weight leaves the stated \(F(n/N)+o(1)\) uniformly, because the scaled differences converge and \(n/N\) stays bounded.

For opposite signs the sum of the absolute values of the real and imaginary parts of \(z_i-z_{i'}\) is at least one by (1).
Equal exponents thus combine with the same sign and each limiting weight has modulus at least \(1/m\).
At \(r\) distinct exponents the derivatives of orders \(0,\ldots,r-1\) at zero give an invertible Vandermonde system.
Consequently \(F\) is nonzero as an entire function and has only finitely many zeros on the compact interval.
Removing finitely many neighborhoods of total length below \(\zeta/(4m)\) costs at most \(\zeta N/(4m)+O(1)\) grid points.
The positive minimum off these neighborhoods may depend on the subsequence.
It still contradicts convergence to zero, since a positive fraction of maximizers remains, the other group norms are nonnegative and all mixed terms are \(o(1)\) after normalization.
This proves a lower bound depending only on \(m\), with no uniform bound on the finite limiting differences needed.

### Full check of the product estimate in v115

For every \(k\ge2\) and fixed \(0<\eta<1\), put \(t=\lceil2k\log(1/\eta)\rceil\).
Starting with \(J_k(X)\le X^{2k}\), the proposed \(t\) increments give
\[
 s=k(1+t)\le A_\eta k^2,\qquad A_\eta=1+2\log(1/\eta),\qquad
 \Delta_s\le K e^{-t/(2k)}\le\eta k^2.
\]
At every step \(E_s=2s-K+\Delta_s\) lies between \(2k\) and \(2s\) by its positive increment.
Orthogonality counts ordered pairs, and inserting a prescribed integer difference adds a unit phase in the integral, so its count is bounded by the zero-difference count.

For \(Y=X^{1/k}\ge(2k)^{20}\), each prime power contributes at most one to the factorial valuation difference in the central binomial coefficient with half-size \(b=\lfloor Y/2\rfloor\).
Each prime therefore contributes a factor at most \(2b\).
Here \(b\log4-\log(2b+1)\ge Y/3\) and \(\sqrt Y\ge6\log Y\) since \(Y\ge2^{40}\).
This leaves at least \(\sqrt Y>2k^3\) primes above \(\sqrt Y\) through \(Y\).
At most \(k^2(k-1)\) divide the nonzero difference product, by comparing its logarithm with \(\log X/(2k)\) per prime.
Tuples with fewer than \(k\) values admit a padded list of \(k-1\) values and at most \(k^{s+k}\) position assignments.
Their squared count costs at most \(k^{2(s+k)}X^{2k-2}\).
Overlaps in the cover are harmless by coordinatewise domination of the vector of counts and the triangle inequality, at cost \((1+2k^3(s+k)^k)^2\) in energy.

For a distinguished class the free variables split by a common residue using convexity at cost \(p^{2s-1}\), followed by \(p\) residue choices.
Translation by \(-a\) preserves the equalities in both directions because the lengths agree.
The free powers vanish modulo \(p^j\) in coordinate \(j\), leaving at most \(p^{\sum_j(k-j)}\) extensions of the prescribed congruences to modulus \(p^k\).
Newton's identities modulo \(p>k\) fix the translated multiset, hence at most \(k!\) orders.
The digit matrix has determinant \(k!\prod_{i<l}(y_l-y_i)\) up to sign, a unit even with a zero translated residue.
All nonlinear corrections at digit \(l\ge1\) vanish modulo \(p^{l+1}\), so lifting is unique.
Since \(p^k\le X\), each order and prescription give at most \((2X/p^k)^k\) representatives.

After division by \(p\) the free interval has length at most \(\lceil X/p\rceil\).
The prescribed differences are integral after division by \(p^j\), and translating this interval changes them by a fixed triangular map.
Using \(J_s(\lceil X/p\rceil)\) and the \(X^k\) choices for the first tuple yields \(X^{2k+E_s}\) and the prime exponent
\[
 2s+k(k-1)/2-k^2-E_s=-\Delta_s.
\]
Thus \(p\ge X^{1/(2k)}\) gives the claimed recurrence.
The factor \(k!2^{k+2s}\), exceptional class and cover cost together have logarithm \(O_\eta(k^2\log(2k))\) per step.
For smaller \(X\), including one, the trivial estimate costs at most \(X^{K-\Delta_{s+k}}\le(2k)^{20kK}\).
Iterating the maximum charges this threshold once and multiplies at most \(t\) large-range costs, giving the logarithmic loss \(O_\eta(k^3\log(2k))\) in (2) of v115.

For the product moment let \(B(w)=H^{-1}\sum_v\mathrm e(\sum_j a_jw_jv^j)\) over \(1\le v\le H\).
The first convexity step cancels \(a_0\) in the expansion and gives \(I^{2s}\le\sum_w H^{-2s}R(w)|B(w)|\).
The weights sum to one, so the second step gives the same average of \(|B(w)|^{2s}\) as an upper bound for \(I^{4s^2}\).
Expansion produces exactly \(H^{-4s}\) in the double sum.
For every \(w\), the inner unnormalized sum is \(H^{2s}|B(w)|^{2s}\ge0\), permitting replacement of the outer multiplicity throughout the box.
Only after summing over that box and taking absolute values does one bound the second multiplicity.
The geometric estimate includes integral phases by the length bound.

For \(V=sH^j\) and a qualifying \(a=|a_j|\), at most \(2Va+2\) nearest integers occur.
On each side of one integer a first term costs at most \(2V+1\), and the rest cost \(O(a^{-1}\log(2V))\) by spacing, including rational coefficients, exact hits and ties assigned once.
Dividing by \((2V+1)^2\) gives the three terms of v115, bounded together by \(O_\rho((\log H)^{3/2}H^{-j/2})\le H^{-j/3}\).
Indeed \(1/(aV^2)\le H^{-j/2}/s^2\) and \(s\le A_{\rho/24}\log H\).
This includes both coefficient endpoints and both signs.
Every other coefficient costs at most its trivial square.

The box factor \((3s)^{2k}H^{2K}\) cancels the power \(H^{-2K}\) from the normalized mean values.
With \(\eta=\rho/24\), the remaining exponent is at most \(-\rho k^2/4\).
The logarithmic losses consume at most \((\rho/8)k^2\log H\) eventually because \(k\log(2k)/\log H\to0\) uniformly for \(2\le k\le\sqrt{\log H}\).
Taking the \(4s^2\)-th root permits
\[
 c_\rho=\frac{\rho}{32 A_{\rho/24}^2}
\]
for every fixed \(0<\rho\le1/2\), with the threshold depending only on \(\rho\).
This requires the stated total weight and need only give a constant saving at the upper degree scale.

### Relative counts and the last choice of constants

Let \(\nu>0\) depend only on \(m\) and lower-bound (8).
Choose \(0<a<1\) with \(a^2+m^4 a<\nu\).
There are at most \(N\) starting integers in (5) eventually, so \(|S_j|\le m^2\) forces at least \(aN\) with \(|S_j|\ge a\) at each order.
The order interval contains at least \(\zeta U/3\) integers eventually, all at least \(2U/3\) and below \(k\le11U/\sigma\).
Thus with \(\delta=\zeta\sigma/33\) there are at least \(\delta k\) such orders, each at least \(\delta k\).
Of the resulting \(a\delta Nk\) or more pairs, discarding rows with fewer than \(\tau k\) good orders for \(\tau=a\delta/2\) leaves at least \(\tau Nk\) pairs on at least \(\tau N\) rows.

For each good pair the normalized coefficient in (7) has modulus between \(a/2\) and \(m^2+1\) eventually.
Hence
\[
 \big|\log |a_j(n)|+j\log H\big|
 \le4\zeta T+O_m(L+U\log(2U))+o(T)
 <\tfrac12 j\log H.
\]
Indeed \(U\ge L^{1/4}\), \(4\zeta=h/25\), and \(j\log H\ge(2h/3-o(1))T\).
This accounts for \(n j!\) and the floor in \(H\).
Each retained row thus meets the v115 window with weight at least \(\rho k^2\) for \(\rho=\tau\delta\in(0,1/2]\), fixed before \(c\).

Choose \(0<c\le1\) so that
\[
 \frac{h\sigma^2}{100c^2}>\max\{1,(\log4)/c_\rho\}.
\]
Eventually \(cL^{3/2}\ge L^{5/4}\), and at this endpoint \((\log H)/k^2\) tends to the left side.
This supplies both the degree condition and the saving \(1/4\) for all retained rows simultaneously.
The two numerical conditions persist for smaller \(T\) in the preliminary range by monotonicity of \(k\), with separation always tested at the actual \(N\).
The preliminary upper bound \(T\le L^{3/2}\) alone does not ensure these conditions.

The two absolute approximation errors change the average by \(o(1)\) since \(\mathrm e(x)=\exp(2\pi\mathrm i x)\) is \(2\pi\)-Lipschitz on the real axis.
The resulting modulus is at most \(1/3\).
If \(p\) is the fraction of ordered pairs at distance at least \(1/6\), the mean real part is at least \((1-p)/2-p\), giving \(p\ge1/9\).
All indices lie between \(N\) and \((1+\zeta)N+qH^2<2N\).
For a fixed output and ordered pair the common \(q\) determines the starting integer uniquely, even if many pairs have equal products.
At least \(\tau N H^2/9\) triples thus yield at least \(\tau N/9\) distinct indices.
Taking \(\epsilon=\min\{1/6,\tau/9\}\) proves both bounds in (2), including every permitted deletion of Möbius terms.

### Sources and limits

The [v13 comparison](../../claims/Yin_C_G0917_v13.md#bands) refers to its [successive bands](../../claims/Yin_C_G0917_v13.md#rows), where \(f'\le af\) and \(a e^B=o(1)\) in that notation.
It supplies no premise here.
The simultaneous box argument is the elementary Dirichlet construction recorded in the [EPF26 source check](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution), with the angles in turns and denominator bound \(B^r\) for a list of length \(r\) before multiplication by \(Q\).
The finite argument in v119 gives (3) directly.

I checked [MV25, §24.1, pp. 41–46](https://personal.science.psu.edu/rcv4/Vol3/Vol3.pdf#page=49) and the [notes on p. 75](https://personal.science.psu.edu/rcv4/Vol3/Vol3.pdf#page=83).
Lemma 24.4 gives Linnik's distinct-residue bound for \(p>k\).
Theorem 24.5 with \(x=X,\ r=1+t,\ b=kr=s\) also suffices for (2) of v115 since its defect is \(k^2(1-1/k)^r/2\) and its logarithmic cost is \(O(rk^2\log k)\).
I checked [KMS22, arXiv:2001.03380v4, §2.5, pp. 6–7](https://arxiv.org/pdf/2001.03380v4#page=6) and [reference 12 on p. 28](https://arxiv.org/pdf/2001.03380v4#page=28).
The authors credit Korobov's Lemma 3.
Their comparison has unit weights here, length \(H\), moment parameter \(s\) and \(N_{s,k}(H)=J_s(H)\).
For a qualifying coefficient the reduced fraction with numerator \(\operatorname{sgn}(a_j)\) and denominator \(q_j=\lfloor1/|a_j|\rfloor\) has error at most \(q_j^{-2}\), and a nearest integer suffices elsewhere.
These attributions are supported.
Both estimates needed in v115 are proved locally, with no imported uniformity, circular dependency or outstanding source issue at this scope.
I did not audit the external proofs in full or determine historical priority.

Dropping (1) would allow identical real bases with opposite weights to cancel identically.
Even with positive weights, all \(m\)-th roots of unity scaled by \(e^g\) with unit weights and only \(b_1\) retained give zero off the multiples of \(m\).
Thus the dependence of the density on \(m\) is essential.
The review covers neither later applications nor completion of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v119 statement](../../claims/Yin_C_G0917_v119.md#statement) | All quantifiers, signed separation, normalization, uniform density and distance in (2), and allowed divisor weights. |
| [Finding](#finding) | [v119 progression](../../claims/Yin_C_G0917_v119.md#progression) | Preliminary range, common simultaneous shift, small and omitted divisors, real Taylor polynomial and absolute errors. |
| [Finding](#finding) | [v119 orders](../../claims/Yin_C_G0917_v119.md#orders) | Full order window, maximizing labels, (6), normalized coefficient (7) and uniform losses. |
| [Finding](#finding) | [v119 phases](../../claims/Yin_C_G0917_v119.md#phases) | Uniform (8), grouping, mixed terms, relative phases, signed limiting coefficients and surviving grid points. |
| [Finding](#finding) | [v119 density](../../claims/Yin_C_G0917_v119.md#density) | Pair counts, coefficient weight, choice of constants, application of v115, transfer to distinct indices and limits. |
| [Finding](#finding) | [v115 statement](../../claims/Yin_C_G0917_v115.md#statement) | Full real polynomial estimate (1), admissible parameters, weight, method citations and use in v119. |
| [Finding](#finding) | [v115 mean values](../../claims/Yin_C_G0917_v115.md#mean) | Prescribed differences, induction, supply of primes, tuple cover and uniformity of (2). |
| [Finding](#finding) | [v115 residue count](../../claims/Yin_C_G0917_v115.md#lifting) | Translation, lifting, scaling, recurrence and accumulated constants for every integer length. |
| [Finding](#finding) | [v115 products](../../claims/Yin_C_G0917_v115.md#shifts) | Both moments, positivity, geometric sums, coefficient endpoints, uniform final exponent and limits. |
