---
author: Yin
---

# Independent whole-proof review of first absolute moments under dilation

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v76](../../claims/Yin_C_G0917_v76.md#statement) at its stated scope.**
I found no mathematical gap or unresolved necessary input in (1)–(8), the record specialization, the small-measure consequences or either control.
The result bounds the total absolute weight of all indices outside the multiples of \(r\) in each admissible correction of bounded cost.
It transfers boundedness of the infima without asserting equality of their values.
This finding makes no adoption or Task decision.

At 2026-12-13T02:42 UTC I completed this review as the independent Codex reviewer for Yin, the human record author.
I had no part in proof development or repair and received the fixed input and scope without proposer discussion, defense or a prior verdict.
I checked lines 1–244 of the 15,097-byte working file, SHA-256 `E15E540449B923C74D7891BCC0BF22C4230A304BB37F58BBD9AAD2003767167C`.
I worked through the candidate, the necessary mathematical premises and their applications before consulting earlier project review findings.
The review covers the whole argument by mathematical inspection.
The first-discrepancy tests below address the additional review request.
The fixed text states no separate theorem about the first discrepancy.

### Coordinates, projections and the individual bounds (lines 10–78)

With the sign chosen so the value at zero is one, \(1-z^n\) is the product of the normalized factors of orders dividing \(n\), including \(1-z\) at order one.
Inverting on divisors gives integral signed exponents for every normalized cyclotomic quotient.
Conversely splitting signs in the exponent list produces two admissible products, and cancellation preserves the ratio.
For \(L_1\) the radial real logarithm has mean zero and Fourier coefficients \(-\rho^j/(2j)\) at \(\pm j\), \(j>0\), for \(0<\rho<1\).
Square summability gives the limit in \(L^2\), identified pointwise off \(1\), hence integrability and zero mean.
Powering preserves probability arclength, so \(D_n\) is isometric on \(L^1\) and \(\|L_n\|_1=\lambda:=\|L_1\|_1\).
The positive coefficients of \(-2G_c\) are \(\sum_{d\mid j}c_{j/d}/d\) at \(j\), a triangular system with diagonal one.
These facts agree with [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates).
They require no Fourier series convergence for the given \(f\).

The map \(\omega\mapsto\omega^n\) on the \(q\)-th roots has kernel size \(d=(n,q)\).
The product under the logarithm in the rotation average is \((1-z^{nq/d})^d\), giving exactly \(d/q\) in (3).
Equivalently \(\Pi_q=D_q V_q\) for the inverse-image average in [C0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility).
The finitely many singular points are null, and rotation and powering preserve null preimages.
For \(q=\ell^e\) the full \(\ell\)-part of \(r\), the function \(D_r f\) and all columns omitted from \(B_q\) are invariant under these rotations.
Thus \(\|(I-\Pi_q)B_q\|_1\le 2H\) by contraction.
For each retained column, \(v_\ell(n)\le e-1\) keeps the gcd unchanged on replacing \(q\) by \(q/\ell\) and divides the lcm by \(\ell\).
This includes \(e=1\) and \(v_\ell(n)=e-1\).
Hence \(\Pi_q B_q=\ell^{-1}D_\ell\Pi_{q/\ell}B_q\) and
\[
  \|B_q\|_1\le \frac{2\ell}{\ell-1}H\le4H .
\]

Let \(K\) be an absolute constant in [C0147 v209 (1)](../../claims/Yin_C_G0147_v209.md#statement) and put \(\Phi(x)=K(1+x)^3\log^8(2+x)\).
Both applications of (4) are to the entire finite sum on its own distinct nonzero support with integral coefficients of either sign.
In particular \(C_1(H)=\exp(\Phi(4H))\) suffices for the absolute weight failing any one condition, including an empty failure set.
There is no application to an infinite Euler expansion or to the general input \(f\).

I checked the exponents in this input against the v209 argument.
Writing \(u=\log(2t)\), \(v=1+\log\log(3+t)\) and \(h=\|G\|_1\) there, the least frequency gives \(h\ge1/2\).
The inverse tail past \(64t^2\) costs at most \(W/(4t)\), giving \(\max|c_n|\ll hu\) and the forward harmonic bound \(\|G\|_2\ll h\sqrt t\,u^2\).
The degree \(O(u)\) truncation, second derivative and signed sums cost \(O(hu^5)\) for the singleton failure blocks, so at most \(O(h^2u^{10})\) conditions can each have an index failing that condition alone.
Using all prime factors of the maximal coprime family gives sieve error \(O(hu/t^2+h^3u^{13}/u^{20})\), below \(1/8\) for large \(t\) and \(h\le u\).
For [v208 (2)](../../claims/Yin_C_G0147_v208.md#statement) on the \(2t\) signed frequencies one can therefore take \(M\asymp hv\), \(D\asymp hu^2v\) with sufficiently large constants.
Then \(l=\log(2(4M^2D^2+2))\ll v\) and \(\log^5(2Ml)\ll h^2+v^3\).
The two terms in that bound give \(u\ll hv^4(h^2+v^3)+h^3v^8\ll h^3v^8\).
Using \(v^8\ll\sqrt u\) gives \(u\ll h^6\), hence \(v\ll\log(2+h)\).
Together with \(W\ll thu\) this yields (4), with bounded \(t\) or \(h>u\) covered directly by the weight bound.

### All failed conditions together (lines 80–117)

Write \(S,t,G_*,W_*\) as in v76.
If \(t=0\), including \(r=1\), deletion costs zero.
Otherwise assign each index once, even if several prime powers fail.
The assigned weight for \(\ell\) is at most the full weight in \(B_q\), and \(\ell\mid r/(n,r)\) gives the saving \(1/\ell\).
No estimate by the total number of primes in \(r\) is needed.
There are at most \(t\) assigned primes, so those exceeding \(t\) contribute at most one, which suffices alone for \(t=1\).
For \(t\ge2\) and \(\sigma=1+1/\log t\), one has \(\ell^{-1}\le e\ell^{-\sigma}\le -e\log(1-\ell^{-\sigma})\) for \(\ell\le t\).
The finite product expands into a subseries of \(\sum_{n\ge1}n^{-\sigma}\le1+1/(\sigma-1)=1+\log t\).
Thus the elementary estimate in v76 suffices independently of the sharper prime asymptotic in v134.

In particular, for \(t\ge1\),
\[
 \|G_*\|_1\le 2H+\lambda C_1(H)\big(1+e\log(1+\log t)\big)=:J_H(t).
\]
Here the \(2H\) bounds the complement of \(\Pi_r\) applied to the full corrected input, and the remaining term bounds the projection of \(G_*\) by (3), even with coincident images.
Integrality gives \(t\le W_*\), so \(\log(2+t)\le\log(2+W_*)\le\Phi(J_H(t))\).
For fixed \(H\), \(J_H(t)=O_H(B_t)\), and \(B_t^3\log^8(2+B_t)=o(\log(2+t))\) since any fixed powers of \(\log x,\log\log x\) grow more slowly than \(x=\log(3+t)\).
Only finitely many positive integers \(t\) can satisfy \(\log(2+t)\le\Phi(J_H(t))\).
If \(T(H)\) is their maximum, taken as zero for the empty set, summing the assigned group bounds now gives \(C(H)=T(H)C_1(H)\) as one valid choice.
No effective numerical value for \(K\) is required.

Deleting all these terms costs at most \(\lambda W_*\) by the triangle inequality.
The remainder equals \(D_r(f+G_{\widetilde c})\) exactly with \(\widetilde c_j=c_{rj}\), proving (2).
For a uniform bound \(B\) on the dilated infima, use \(H=B+1\) throughout, since each infimum is finite by the empty correction.
The reverse implication follows by placing any correction at indices \(rj\).
No minimizer is assumed.
Taking \(f=-N L_1\) and \(c_r=N\) alone gives zero cost for arbitrary positive integers \(N\).
The [quadratic comparison](../../claims/Yin_C_G0917_v46.md#statement) uses a Hilbert space and, for all positive indices, columns \(-2L_j\).
Its sign averaging preserves the expected square, which supplies the stated comparison only in its own space.

### Full powers and degree records (lines 119–168)

The indices \(s,j\) and exponents \(k\) are integers as required by the polynomial, gcd and prime-power notation.
The symmetric coefficients of \(F_j^P\) are integers and its constant is one.
In the probability normalization of [Den09](../literature/Den09/Yin_U001.md#mahler-measure) and [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization), each \(1-\beta^j z\) contributes \(j\log^+|\beta|\), including zero contribution and an integrable logarithmic singularity for \(|\beta|=1\).
Thus \(m(F_j^P)=j\mu\) with all occurrences counted.
Substitution in \(P\) preserves the boundary integral and the unit constant term.

For each occurrence of \(\beta\ne0\), the \(s\) distinct roots of \(X^s=\beta\) form a coset of the \(s\)-th roots of unity.
Powering by \(j\) gives the \(s/g_j\) roots of \(X^{s/g_j}=\beta^{j/g_j}\) with fiber size \(g_j=(s,j)\).
Their binomial product, repeated \(g_j\) times, gives (5) after multiplication over the original occurrences.
Coincidences between different occurrences must also be retained.

* If \(v_p(s)\le k\), both gcds equal \(g=p^{v_p(s)}\).
  The full ratio is \(\left(F_{pa'}^P(z^r)/F_{a'}^P(z^r)\right)^g\), where \(a'=a/g\) and \(r=s/g\) is prime to \(p\).
  The coefficient of the logarithm is \(g/a=1/a'\), giving (6) and precisely the two boundedness implications already proved.
  Equality \(v_p(s)=k\) gives \(a'=1\).
* If \(v_p(s)\ge k+1\), the two gcds are \(pa,a\) respectively.
  The two polynomials are \(F_1^P(z^r)^{pa}\) and \(F_1^P(z^{pr})^a\), now with \(r=s/(pa)\).
  This gives (7) with the dilation on the entire logarithm, including when \(p\mid r\).
  The two cases exhaust \(s\) also at \(k=0\).

For the reciprocal record, [C0345 v61](../../claims/Yin_C_G0345_v61.md#fibers) applies to any positive exterior count.
The equal-size torsion classes give distinct class products by raising to a common multiple of the torsion orders.
They form a single integral orbit of the same total measure.
A nontrivial class would contradict the least degree attaining the record, so no two conjugates coalesce under any positive power.
If \(\alpha=\zeta v^u\) for a unit \(v\in K=\mathbb Q(\alpha)\) and \(u>1\), summing positive parts of logarithmic moduli over all \(K\)-embeddings gives \(0<m(v)=\mu/(u[K:\mathbb Q(v)])<\mu\).
This contradicts [record minimality](../../claims/Yin_C_G0345_v78.md#minimum) through degree \([K:\mathbb Q]\).
Thus the unit class is primitive.
For \(y^s=\alpha\), both \(y,y^{-1}\) are integral and \(K\subseteq E=\mathbb Q(y)\).
The norm satisfies \(s[N_{E/K}(y)]=[E:K][\alpha]\) modulo torsion, so \(s\mid[E:K]\) by primitivity, while \(X^s-\alpha\) gives the reverse bound.
This checks the [untwisted v336 argument](../../claims/Yin_C_G0345_v336.md#norm).
The resulting absolute degree \(s\deg P\) proves irreducibility of \(Q\).
For \(s>1\), \(y^s\) already has smaller degree, and \(Q\) itself cannot be a new strict degree record at the same measure.

### The two exclusions and the unrotated difference (lines 170–208)

For [C0147 v211 (1)](../../claims/Yin_C_G0147_v211.md#statement), use the sum \(\delta\) of the two polynomial measures before cancellation.
At \(0<\delta<\mu_0\) the lower bound with \(L=\log(1/\delta)\) is \(c L^{1/4}/(\log L)^3\), diverging as \(\delta\downarrow0\).
The proof allows \(c=1/4\) for sufficiently small absolute \(\mu_0\), uniformly in both cyclotomic products, with center zero allowed.
The survival hypothesis is essential.
Here every pair has constant terms one, so a quotient supported only on torsion points after cancellation would have zero mean log modulus by its normalized linear factors.

In (7) use \((F_1^P)^p,F_1^P(z^p)\).
Their measures are \(p\mu,\mu\), giving positive difference and \(0<\delta=(p+1)\mu\le M_0/a\).
An infinite subsequence in this case would have diverging undilated infima, contradicting (2) under the proposed boundedness.
In (6), if \(a'\) fails to tend to infinity, pass to a subsequence with \(a'\le A_0\) fixed as an upper bound.
Then \(g=a/a'\to\infty\), and \(F_{pa'}^P,F_{a'}^P\) have positive measure difference \((p-1)a'\mu\) and sum at most \(M_0/g\).
Multiply the bounded corrected function supplied by (2) by \(a'\).
The correction list becomes \(a'\widetilde c\), still integral with finite support, and the cost increases by at most the factor \(A_0\).
This again contradicts v211, including when \(a'=1\).
In the remaining case \(a'\to\infty\), the original polynomial has the transferred bounded cost and \((p+1)a'\mu\le M_0\).
This argument uses smallness only along the two excluded subsequences and allows \(p,P,s\) to vary.

For \(X=A^a F_{pa}^P,\ Y=B^a F_a^P\), set \(M=m(X)+m(Y)=(p+1)a\mu\).
The unequal means imply \(X-Y\ne0\).
Off the finite zero sets,
\[
 \log\max(|X|,|Y|)=\tfrac12\big(\log|X|+\log|Y|+|\log|X/Y||\big),
 \qquad \log|X/Y|=a(f_{p,a}^P+G_c).
\]
The integrals are finite even with common zeros.
Using \(|X-Y|\le2\max(|X|,|Y|)\), dividing by \(a\) and taking the infimum over all ratios \(A/B\) gives the upper bound \((\log 2)/a+(p+1)\mu/2+\mathcal L_{p,a}(P)/2\) in (8).
The same calculation applies to \(Q\).

For a substituted minimum [C0917 v41 (3)](../../claims/Yin_C_G0917_v41.md#statement) applies directly.
For a general full \(Q\), take \(b=a\) in (2) there and form \(X,Y\) with \(Q\).
The reversed characteristic polynomial of the \(j\)-th power of its integral companion matrix is \(F_j^Q\), even with repeated eigenvalues.
[MP10, Theorem 1.1(ii), p. 184](../../claims/Yin_C_G0345_v206.md#congruence) at exponent \(k+1\) gives precision \(p^{k+1}\) for the adjacent powers.
The local proof groups based closed walks other than repetitions into orbits of length \(p^{k+1}\) and applies the trace congruence to integral exterior powers, so it requires no separability.
Division by \(F_a^Q\) is integral at zero.
This also checks the reversal of the ratio in [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed).

For \(k\ge1\) the quotient is \(1+p^{k+1}Z\), \(Z\in z\mathbb Z[[z]]\).
The [PS24 witness-one test](../../claims/Yin_C_G0858_v4.md#root-test) works because \(v_p(p^{(k+1)i}\binom{1/a}{i})=i-v_p(i!)\ge1\) for \(i\ge1\), also at two.
At every other prime the formal coefficient recursion divides by a unit.
Thus the unique formal root over \(\mathbb Q\) with constant one is integral, and multiplying it by \(A/B\) gives the required root of \(X/Y\).
The case \(a=1\) is immediate outside the diverging window.
Unequal means ensure a surviving nontorsion divisor, and every negative exterior occurrence \(\gamma^a\) has \(\gamma^{pa}\) on the positive list before cancellation.
The same \(p\) works for all occurrences of an input.
The total mass counts both lists and is at most the fixed \(M_0<(\log 2)/8\).
These are the general v41 hypotheses, without a degree or injectivity condition.
Selecting costs within one of each infimum would add at most \(1/a\) after division, so divergence holds for the normalized infima as well.

In particular, (8) and this divergence already force \(\mathcal L_{p,a}(Q)\to\infty\) in the stated window, since the first two terms are at most \((\log 2+M_0/2)/a\).
The earlier necessary conditions for boundedness are valid conditional implications and supply no bounded family.
The argument uses no reverse inequality to (8), no estimate comparing determinants on different orbits and no assertion at equality in the threshold.

### First discrepancy and what deletion preserves

For a general \(f\), suppose \(S\ne\varnothing\) and put \(m_0=\min S\).
All Fourier coefficients of \(D_r f+G_c\) at positive orders below \(m_0\) outside \(r\mathbb Z\) vanish.
At \(m_0\) the coefficient is \(-c_{m_0}/2\), since neither the invariant part nor any other occupied divisor contributes.
Thus \(|c_{m_0}|\le2H\), so \(S\) is empty for \(H<1/2\), in particular for zero cost.
This checks the first frequency outside the dilation, independently of any Taylor representation of \(f\).

For the polynomial pair with \(Q\), write the integral root of the corrected ratio as
\[
 R=(A/B)U(z^r),\qquad
 U=\begin{cases}
 (F_{pa'}^P/F_{a'}^P)^{1/a'} &\text{in (6)},\\
 (F_1^P)^p/F_1^P(z^p) &\text{in (7)}.
 \end{cases}
\]
This follows from (5) with constant term one, before taking absolute values.
By [successive binomial removal](../../claims/Yin_C_G0917_v22.md#euler), if \(U\) has Euler exponents \(b_j\), those of \(R\) are \(e_n=c_n\) for \(r\nmid n\) and \(e_{rj}=c_{rj}+b_j\).
Let \(h\) be the first surviving nonzero exponent.
It exists since \(X\ne Y\).
As \(X/Y=R^a\) and \(Y(0)=1\),
\[
 \operatorname{ord}_0(X-Y)=h,\qquad [z^h]\big(X-Y\big)=-a e_h .
\]
Thus the discrepancy has magnitude at least \(a\).
Before correction the congruence gives divisibility by \(pa\).
Arbitrary corrections only guarantee the factor \(a\), as multiplying the uncorrected root by \(1-z\) changes its linear coefficient by \(-1\) while the original linear coefficient is divisible by \(p\).
For \(a=1\) the same congruence has precision \(p\).
Deletion leaves the multiples of \(r\) unchanged in the Euler list, so the first remaining index is \(r\) times the first occupied order of the reduced corrected root.
It may differ from \(h\).
One can cancel any finite prefix with a finite signed binomial correction, with no promise of bounded cost.

As a quantitative check, [C0917 v5 (1)](../../claims/Yin_C_G0917_v5.md#coefficient) gives
\[
 |e_h|\le e^M\big(a^{-1}+2\|f_{p,a}^Q+G_c\|_1\big).
\]
Indeed, for the reflected factors \(B_X,B_Y\) in v5 the coefficient of \(B_Y z B_X'-B_X z B_Y'\) at \(h\), divided by \(h\), has weights \(1-2j/h\) on the products \([z^j]B_Y\,[z^{h-j}]B_X\).
Cauchy–Schwarz bounds it by \(\|B_Y\|_2\|B_X\|_2=e^M\).
The remaining term pairs the log-modulus difference with twice a modulated Fejér mean of \(B_XB_Y\), whose unmodulated mean has supremum at most \(e^M\).
A zero base contributes the factor one throughout, so unequal degrees cause no loss as in [v22](../../claims/Yin_C_G0917_v22.md#comparison).
Equivalently \(4\int\log\max(|X|,|Y|)\,d\nu-2M=2\|\log|X/Y|\|_1\).
This check concerns the first surviving term and cannot replace the bound on the whole weight in (1).

### Padding and denominators (lines 210–244)

In [v54](../../claims/Yin_C_G0917_v54.md#controls) the full \(h\)-th root set maps under the \(j\)-th power with multiplicity \((h,j)\) onto the \(h/(h,j)\)-th root set.
Signed binomial identities persist since equal multisets have equal images with multiplicities.
When \(v_p(h)\le k\) the two gcds coincide.
Otherwise they are \(pa,a\) and the extra ratio for that binomial is
\[
 \left(\frac{(1-z^{h/(pa)})^p}{1-z^{h/a}}\right)^a .
\]
Thus the whole multiplier is \(V^a\) for an admissible ratio \(V\).
Translation by its integral exponent list is bijective, so the optimized first moment is unchanged.
Replacing \(A/B\) by \((A/B)/V\) in the padded problem preserves \(X/Y\), including its first discrepancy from one.
Since \(m(Y)=a\mu\) remains fixed, division away from the finite zero set gives the same \(m(X-Y)=m(Y)+\int\log|X/Y-1|\,d\nu\).
The bijection works both ways, without preserving the cost for each fixed pair of products.
Substitution preserves monicity, integrality and torsion of every root of the padding, so the same reasoning works in either order.
The added factors in [C0147 v125](../../claims/Yin_C_G0147_v125.md#tests) and [C0917 v23](../../claims/Yin_C_G0917_v23.md#reducible) are precisely of these types, respectively \(\Phi_{U_i}\Phi_{2V_i}\) and \(\Phi_\ell(z^s)\).
No common-target or rotated estimate is used.

For rational monic \(P\), symmetry gives rational \(F_j^P\).
The finite coefficient norm is multiplicative over a local splitting field since scaling by a largest coefficient leaves two nonzero reductions with nonzero product.
Reversal preserves the maximum, and minimal clearing with the monic coefficient included gives \(\|F_1^P\|_\ell=\ell^{v_\ell(D)}\).
The linear factors then give \(\|F_j^P\|_\ell=\ell^{jv_\ell(D)}\) without any collision restriction.
Consequently \(D^jF_j^P\) has norm one at every finite prime, hence is primitive integral.
Only this calculation from [v44](../../claims/Yin_C_G0917_v44.md#primitive) is used.
Substitution inserts zeros and preserves \(\mu_\infty\) by the boundary integral.
A monic cyclotomic factor has every finite norm one and logarithmic measure zero.
The primitive measures at the two powers are therefore \(pa(\mu_\infty+\log D)\) and \(a(\mu_\infty+\log D)\).
Their sum is as claimed, and the scalar ratio \(D^{(p-1)a}\) adds exactly \((p-1)\log D\) after division by \(a\).
For \(D>1\) the sum is at least \((p+1)a\log 2\), and the cleared constants \(D^{pa},D^a\) also fail the constant-one normalization.

In [C0910 v6](../../claims/Yin_C_G0910_v6.md#amplification) the negative valuation of the trace constant survives as a genuine denominator because the reciprocal lift has a unit triangular inverse over the integers.
[C0916 v5](../../claims/Yin_C_G0916_v5.md#realization) uses a free numerator prime to three at denominator \(3^e\).
[C0917 v31](../../claims/Yin_C_G0917_v31.md#mesh) prescribes \(2/3^f\) at \(m_0=2an_0\).
In that last example the first trace defect is \(-m_0\,2/3^f\), giving the first nonconstant coefficient \(4a/3^f\) of \(F_{2a}\) at \(n_0\), while \(F_a\) is still one through that order.
The [rotated root there](../../claims/Yin_C_G0917_v31.md#prefix) has Euler defect \(-8/3^f\) by the additional factor two at the odd order.
These long initial agreements do not furnish the integral hypothesis.
The archimedean function still belongs to \(L^1\), so (1) remains applicable.

### Dependency evidence, sources and limits

I checked the following fixed interfaces against their selected independent findings after deriving the applications above.

* [R1517](Yin_R_G1517_v1.md#finding) covers the finite signed estimate and [v208](../../claims/Yin_C_G0147_v208.md#regularity), including the exact hypotheses for the [Sanders estimates](../literature/San20/Yin_U001.md#local-regularity).
  The current v208 and source unit match its updated digests.
  I checked the present v209 reasoning directly.
  Its closing qualification about constant-one polynomials affects no finite list here.
  The coordinate and projection conventions also match [R1383](Yin_R_G1383_v1.md#finding) and [R1387](Yin_R_G1387_v1.md#finding).
* The v211 proof through line 489 matches the 27,339-byte version in [R1527](Yin_R_G1527_v1.md#finding).
  Its infinite occupancy comes from the surviving nontorsion divisor.
  I checked that [v210](../../claims/Yin_C_G0147_v210.md#statement) supplies the two sieve accuracies on the required interior interval under the assumed small norm.
  The recovery in v211 groups all multiples of \(d\) before truncation, and splitting the other classes modulo \(k\) leaves step \(h\) after division even when \((h,k)>1\).
  The resulting separated-character lower bound of order \(L^{1/4}/\log L\) contradicts the smoothed upper bound \(O(L^{1/4}/(\log L)^2)\).
  I reuse R1527 at its recorded analytic and finite-group source depth.
* The v41 proof through line 240 matches the 13,546-byte input of [R1563](Yin_R_G1563_v1.md#finding).
  I checked its passage from fixed-rank deletion to the translated interval and back.
  At \(D=N/\log b\) the horizon \(\lfloor\sqrt{ND}\rfloor\) is \(o(N)\) and grows relative to \(D\).
  The pole count at cutoff \(1/2\) is at most \(2M_0D\) and the mass at most \(M_0\).
  The power condition gives angular exclusion at smaller scales and above real part one at scale \(D\).
  For a rectangle strictly below one, choosing the cutoff above its largest real part and below one preserves the required Taylor agreement through order \(\lfloor\sqrt{ND}\rfloor-1\).
  Thus [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement) bounds the translated mass independently of the fixed interval multiple.
  One may choose \(T>k_0+L_*\) first and then \(C>1+C_T\) in v41, a contradiction at fixed rank.
  I reuse R1563 for the underlying analytic and arithmetic results at its explicit bindings.
  Neither this proof nor the first-moment inputs assume the dilation assertion in v76.
* The record arguments agree with [R0562 v61](Yin_R_G0562_v61.md#four-exterior-radii), [v78](Yin_R_G0562_v78.md#record-field-restrictions) and [v336](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review).
  For the first-coefficient checks I compared [R1162](Yin_R_G1162_v1.md#finding) and [R1522](Yin_R_G1522_v1.md#finding).
  For the Hilbert space comparison, padding and denominator I compared [R1569](Yin_R_G1569_v1.md#finding), [R1577](Yin_R_G1577_v1.md#finding) and [R1567](Yin_R_G1567_v1.md#finding).
  The examples are used only for the indicated factors and coefficients, as checked against [R1378](Yin_R_G1378_v1.md#finding), [R1523](Yin_R_G1523_v1.md#finding), [R1241](Yin_R_G1241_v1.md#finding), [R1184](Yin_R_G1184_v1.md#finding) and [R1550](Yin_R_G1550_v1.md#finding).

**Source completeness.**
I found adequate identification for the substantive inputs at the scopes used.
I used the recorded Den09 v1 §1 and Smy08 v2 §1 conventions, with no transfer of a normalized height or a reduced power polynomial.
For Mazur–Petrenko and Pomerat–Straub I checked the local proofs and reused the source identifications in [R0562 v206](Yin_R_G0562_v206.md#uniform-radical-bound), [R1497](Yin_R_G1497_v1.md#finding) and [R1544](Yin_R_G1544_v1.md#finding), including PS24, arXiv:2406.12010v1, Theorem 1.1 and Proposition 1.2, pp. 1–2.
For v209 and C0858 v4 the current pre-assessment texts have different digests from the original review inputs.
The comparisons concern the matching mathematical passages verified above, without extending historical reviews to other text.
I did not re-audit the original external proofs, reprove every transitive project theorem or perform proof-assistant verification.
Neither alternative in the [common Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) adopted by [G0001](../../tasks/Yin_T_G0001_v1.md#contract) is settled here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v76 statement](../../claims/Yin_C_G0917_v76.md#statement) | All hypotheses and conclusions (1)–(2), uniformity, the two infima, the unrestricted weight on multiples and the comparison. |
| [Finding](#finding) | [v76 coordinates](../../claims/Yin_C_G0917_v76.md#distance) | The definitions, sign and constant conventions, empty correction, integrability, norms and admissible ratios. |
| [Finding](#finding) | [v76 projections](../../claims/Yin_C_G0917_v76.md#projections) | All of (3)–(4), invariance, the prime-power identity, the constants 2 and 4 and the weight per failed condition. |
| [Finding](#finding) | [v76 simultaneous deletion](../../claims/Yin_C_G0917_v76.md#union) | One assignment per index, reciprocal sum, second use of (4), growth, all boundary cases and both transfers. |
| [Finding](#finding) | [v76 full powers](../../claims/Yin_C_G0917_v76.md#powers) | All of (5)–(7), every multiplicity and valuation case, degree preservation for the seed and irreducibility for the record substitution. |
| [Finding](#finding) | [v76 comparison functions](../../claims/Yin_C_G0917_v76.md#comparison) | Full lists, normalization, integrality, positive total logarithmic measure and the case of exponent one. |
| [Finding](#finding) | [v76 small window](../../claims/Yin_C_G0917_v76.md#window) | Both subsequence exclusions, surviving divisors, integer rescaling, (8), divergence for minima and reducible inputs, and the first-discrepancy checks above. |
| [Finding](#finding) | [v76 padding](../../claims/Yin_C_G0917_v76.md#padding) | Signed multisets, both valuation cases, invariance of both infima, examples and order of substitution. |
| [Finding](#finding) | [v76 primitive normalization](../../claims/Yin_C_G0917_v76.md#denominators) | Exact clearing at every finite place, substitution, padding, both scalar costs, all three controls and the remaining limitation. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite binomial inversion and positive-frequency normalization including the first occupied divisor. |
| [Finding](#finding) | [C0147 v134](../../claims/Yin_C_G0147_v134.md#divisibility) | Relation to inverse-image averaging, prime powers and the prime sum used inside v209. |
| [Finding](#finding) | [C0147 v209 (1)](../../claims/Yin_C_G0147_v209.md#statement) | Complete finite signed lists, absolute constant, both applications and the powers three and eight. |
| [Finding](#finding) | [v209 size estimates](../../claims/Yin_C_G0147_v209.md#sizes) | Least index and the inverse and forward tails used in (2). |
| [Finding](#finding) | [v209 divisibility witnesses](../../claims/Yin_C_G0147_v209.md#witnesses) | Overlap, derivative loss and the signed bound yielding (3). |
| [Finding](#finding) | [v209 sieve](../../claims/Yin_C_G0147_v209.md#sieve) | All covering primes, absolute error and the gap at every frequency. |
| [Finding](#finding) | [v209 growth](../../claims/Yin_C_G0147_v209.md#conclusion) | Substitution in the circle estimate and inversion of the logarithmic loss. |
| [Finding](#finding) | [C0147 v208 (2)](../../claims/Yin_C_G0147_v208.md#statement) | Gap thresholds, symmetric support, energy criterion and precise logarithms at the v209 parameters. |
| [Finding](#finding) | [v208 smoothing](../../claims/Yin_C_G0147_v208.md#regularity) | Finite group and covering estimates for the gap bound, with R1517 source qualifications. |
| [Finding](#finding) | [C0147 v211 (1)](../../claims/Yin_C_G0147_v211.md#statement) | Two small positive sums of measures, constant-one pairs, survival after cancellation, arbitrary corrections, uniformity at center zero. |
| [Finding](#finding) | [v211 recovery](../../claims/Yin_C_G0147_v211.md#ramanujan) | Regrouping all multiples, progressions with shared primes and the projection terms. |
| [Finding](#finding) | [v211 centering](../../claims/Yin_C_G0147_v211.md#conclusion) | Diverging lower bound, absolute constant and independence from corrections. |
| [Finding](#finding) | [C0147 v210](../../claims/Yin_C_G0147_v210.md#statement) | Interior multiplier estimates (1)–(3) and their small-norm hypotheses in v211. |
| [Finding](#finding) | [C0917 v46](../../claims/Yin_C_G0917_v46.md#statement) | Comparison only with the quadratic spaces, sign identity and exact dilation equality. |
| [Finding](#finding) | [C0917 v41](../../claims/Yin_C_G0917_v41.md#statement) | Full power conventions and precise hypotheses of (2) and (3), including varying primes, common factors and the strict threshold. |
| [Finding](#finding) | [v41 starting order](../../claims/Yin_C_G0917_v41.md#indices) | Uniform deletion, fixed ranks and the scale of the translated list. |
| [Finding](#finding) | [v41 witnesses](../../claims/Yin_C_G0917_v41.md#witness) | Unchanged translated coefficients, allowed cutoff, multiplicity, pole and norm bounds. |
| [Finding](#finding) | [v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Smaller and critical scales, uniform interval bound and order of quantifiers. |
| [Finding](#finding) | [v41 application](../../claims/Yin_C_G0917_v41.md#applications) | Unrotated quotient, root, signed lists, noncancellation and passage to the infimum. |
| [Finding](#finding) | [C0917 v40 (4)](../../claims/Yin_C_G0917_v40.md#statement) | Scale hypotheses, permitted witness changes, strict mass bound and independence of the interval multiple in v41. |
| [Finding](#finding) | [C0917 v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) | Adjacent prime powers, inversion of the formal ratio and the full characteristic polynomial. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | MP10 exponent and exterior-power proof for any integral matrix. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | PS24 witness one at the prime power and local integrality at every other prime. |
| [Finding](#finding) | [C0345 v78](../../claims/Yin_C_G0345_v78.md#minimum) | First degree of the positive minimum and the resulting primitive unit class. |
| [Finding](#finding) | [C0345 v61](../../claims/Yin_C_G0345_v61.md#fibers) | Torsion compression at any positive exterior count, preserving total measure. |
| [Finding](#finding) | [C0345 v336](../../claims/Yin_C_G0345_v336.md#norm) | Relative norm with numerator one, denominator s and trivial twist. |
| [Finding](#finding) | [C0917 v22 Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Additional discrepancy check only, including integral recursion and finite cancellation. |
| [Finding](#finding) | [C0917 v5 (1)](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality only for the additional bound at the first discrepancy. |
| [Finding](#finding) | [C0917 v22 zero bases](../../claims/Yin_C_G0917_v22.md#comparison) | Extension of the coefficient calculation to unequal degrees only. |
| [Finding](#finding) | [C0917 v54](../../claims/Yin_C_G0917_v54.md#controls) | Signed padding identities and invariance under optimization. |
| [Finding](#finding) | [C0917 v44](../../claims/Yin_C_G0917_v44.md#primitive) | Multiplicative finite coefficient norms and full power denominators only. |
| [Finding](#finding) | [C0147 v125](../../claims/Yin_C_G0147_v125.md#tests) | Cyclotomic additions to the fixed Salem seed only. |
| [Finding](#finding) | [C0917 v23](../../claims/Yin_C_G0917_v23.md#reducible) | Cyclotomic factors after substitution, appended to the fixed quadratic only. |
| [Finding](#finding) | [C0910 v6](../../claims/Yin_C_G0910_v6.md#range) | Monic rational input and genuine denominator prime. |
| [Finding](#finding) | [v6 perturbation](../../claims/Yin_C_G0910_v6.md#amplification) | Trace constant with negative valuation and the integral triangular lift. |
| [Finding](#finding) | [C0916 v5](../../claims/Yin_C_G0916_v5.md#model) | Rational input with integral prefix and positive denominator cost. |
| [Finding](#finding) | [v5 realization](../../claims/Yin_C_G0916_v5.md#realization) | Numerator prime to three at an exact power-of-three denominator. |
| [Finding](#finding) | [C0917 v31](../../claims/Yin_C_G0917_v31.md#statement) | Genuine denominator and the scope of the initial coefficient tests. |
| [Finding](#finding) | [v31 mesh](../../claims/Yin_C_G0917_v31.md#mesh) | Exact denominator from the prescribed numerator two. |
| [Finding](#finding) | [v31 prefix](../../claims/Yin_C_G0917_v31.md#prefix) | First trace and Euler defects, distinguishing the rotated root from the full power polynomial. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability arclength and integrability of nonzero polynomial logarithms. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Linear factors including boundary zeros, leading coefficient and full total measure. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#local-regularity) | Recorded finite-group estimates in v208 and v211 at their checked statement and application scope. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison with the unrestricted alternatives only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Scope of the common question only, without a completion finding. |
