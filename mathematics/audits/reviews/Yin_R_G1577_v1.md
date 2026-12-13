---
author: Yin
---

# Independent review of the signed primitive norms and the difference of two powers

## Finding

**I recommend acceptance of [C0917 v54](../../claims/Yin_C_G0917_v54.md#statement) at its stated scope.**
I found no gap in (1)–(9), (R), the two arithmetic controls or the conditional application.
In particular the coefficient in (1) is positive, the cost in (8) uses \(p/\log 2\) inside the norm, and (9) counts valuations in the original field.
The estimate needed to bound that norm along shrinking families is still open.
This finding makes no Claim or Task decision.

At 2026-12-13T00:14 UTC I completed this initial whole-proof review as a separate Codex agent for Yin, the human record author.
I had no role in the development or repair and received the fixed input and requirements without proposer discussion or defense.
I read the statement, argument, sources and necessary mathematical passages and formed my findings before consulting the earlier project reviews of the dependencies.
I checked the working file through line 530, 29,429 bytes, SHA-256 `C824A4443DFD2F68F81D5E5C0E81153EA861BE8C6EAAE5C13443D2068E7CC139`.
This is a mathematical review without proof-assistant verification.

### Conventions and external inputs (lines 17–101)

Extension of embeddings in characteristic zero counts each conjugate of \(\alpha^n\) exactly \([F:\mathbb Q(\alpha^n)]\) times.
The powered polynomial is monic integral by symmetry and integrality, with constant coefficient \(\pm1\), and its absolute resultant is the original-field norm.
No conjugate is zero or has a torsion power.
In particular both norms in the definition are positive integers, allowing value one after removing primes.
The reflected list is closed under conjugation, which gives real \(S_j\).
I checked the probability and total logarithm convention in Den09 v1, §1, p. 1 and the degree factor in Smy08 v2, pp. 322–323, (1)–(5).
Here \(h_{\rm abs}=\mu/d\).
The normalized-height sentence in Den09 and the unqualified use of a powered minimum in Smy08, §4.2, p. 326 would be unsafe in these roles.
The candidate uses the corrected conventions in the cited units.

I checked [Green and Tao, Annals 175 (2012), pp. 541–543](../../literature/pdf/GT12.pdf#page=2) including the printed inequalities.
Equation (1.1) gives Davenport's bound uniformly over all real frequencies, including zero.
For Theorem 1.1 take the connected simply connected additive group \(\mathbb R\), discrete cocompact lattice \(\mathbb Z\), \(G_0=G_1=\mathbb R\) and trivial higher groups.
Dimension and filtration degree one are allowed.
The standard lattice basis has zero brackets and qualifies with fixed rationality parameter \(2\).
The first differences of \(j\theta\) are constant and the second differences vanish.
Cosine and sine of \(2\pi x\) take values in \([-1,1]\) and have fixed Lipschitz bounds on this quotient.
Thus the bound for every fixed positive exponent and integer \(N\ge2\) is independent of \(\theta\).
For \(N=\lfloor X\rfloor\ge2\) the ratio \(\log(2X)/\log N\) is bounded, and \(1\le X<2\) is immediate.
This verifies finiteness of \({\cal D}_b\) without an effective numerical estimate.

For the other input I checked [Wüstholz, 2002, §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5) and the two-logarithm conversion in Wus02 U001.
A rational unit would be torsion, so \(d\ge2\).
Each \(w=w_\beta\) is a unit of degree \(d\) with the same absolute height as \(\alpha\), since conjugation preserves the height and inversion interchanges the positive and negative logarithms of a unit.
The arguments \(w,-1\) differ from zero and one and generate a field of degree \(d\).
Take the principal logarithms with \(\log(-1)=i\pi\) and \(j\) nearest to \(v\arg(w)/(2\pi)\).
The integer coefficients \(v,-2j\) are not both zero, even for \(j=0\), and exponentiation rules out a zero form.
We have \(|2j|\le v+1\le2v\) and \(|\log|w||\le\mu\le1\).
The modified heights of the arguments are at most \((1+\pi)/d,\pi/d\), and the primitive coefficient height after modification is at most \(\max(1/d,\log(2v))=\log(2v)\).
Within distance \(1/2\) of one the selected logarithm of \(w^v\) has modulus at most twice that distance by integration along the segment.
Outside this disk \(\log 2\) suffices as the upper bound for the negative log distance.
Since \(18\cdot 3!\cdot 2^3\cdot32^4(1+\pi)\pi<1.2\cdot10^{10}\), the displayed \(B_d\) covers both the theorem and the extra \(\log2\).

The radial identity gives a factor \(\sqrt t\ge1/2\) for \(t\ge1/4\), and \(1-t\ge3/4\) against \(|1-z|\le2\) otherwise.
Also \(q\ge4,\ L\ge 2^{128}\) and \(d,q\le L^{1/32}\), so \(d B_d\le4\cdot10^{12}L^{1/8}\le L\).
All uses of the distance bound below allow bases on the circle.

### The two inversions (lines 106–175)

Each exterior term in \(\log|1-\beta^{sm}|\) contributes \(sm\log|\beta|\) in addition to the reflected logarithm.
Subtracting the terms for \(s=q,a\) in that order gives \(cm\).
The nonzero integer norm and the pointwise bound \(p\max(1,|\beta|^{am(p-1)})\) give both bounds on \(H\).

For (3) write \(U=4qnY\).
On \(Y<m\le Z\le2Y\), \(2snm\le U\) for both choices of \(s\).
The distance after damping is at least \(3U^{-B_d}/8\).
The geometric tail after summation by parts therefore costs at most \((16/3)U^{B_d}/H_0\le U^{-b-2}\), including the radial boundary.
The two initial sums ending at \(Y\) and at a variable endpoint up to \(2Y\) cost together at most \(3{\cal D}_bY/\log^b(2Y)\).
The decreasing radial weight divided by \(m\) costs at most \(1/Y\) in partial summation.
The harmonic factor is at most \((4B_d+2b+12)\log U\).
With \(2d\) logarithms and \(\sum_{Y<m\le2Y}1/m\le2\), the stated \(10^3(b+1){\cal D}_b dB_d\) suffices, since \(\log(2Y)\le U\).
The inequality for \(\log U\) follows by bounding the sum of the reciprocals of \(\log(2qn)\) and \(\log(2Y)\) by three.
For \(b\ge3\),
\[
 \sum_{i\ge0}(\log(2Y)+i\log2)^{1-b}
 \le (\log(2Y))^{2-b}
       \left(\frac1{\log(2Y)}+\frac1{(b-2)\log2}\right)
 \le 3(\log(2Y))^{2-b}.
\]
This gives (3) within \(10^5\), for every \(n\ge1\) and uniformly in the damping.
For \(\rho<1\) the sum at combined index \(t=ml\) is absolutely majorized by \(2d\tau(t)\rho^{ant}/t\).
Its signed divisor sum leaves \(t=1\), with the negative Taylor sign giving \(S_{an}-S_{qn}\) in the limit.
The uniform tail permits taking the limit through finite initial segments, without assuming absolute convergence at \(\rho=1\).

The preimage order equation gives precisely \(qv\) with \(v\mid r\) and \((q,r/v)=1\).
The simple preimages in characteristic zero account for the whole monic polynomial and give \(\sum_v\varphi(qv)=r\varphi(q)=r(p-1)a\) on this set.
Subtracting the degree terms before inversion and keeping the full \(p\)-part of \(r\) fixed proves (4), with no division of \(n\).

### The interval and both moving ranges (lines 180–301)

In \(r=jm\) the nonzero terms require squarefree coprime \(j,m\) and \(p\nmid j\).
Thus the sign becomes \(\mu_{\rm M}(m)\mu_{\rm M}^2(j)\) and the denominator splits as in (5), even when \(p\mid m\).
For (6), away from \(V\) the two nonconstant local coefficients of \(b\) are \(1/(\ell-1)\) and \(-\ell/(\ell-1)\).
They cancel at \(s=1\), while at \(\ell\mid V\) only the factor \(1-1/\ell\) remains.
At \(3/4\) the logarithmic cost outside \(V\) is at most \(4\sum_{j\ge2}j^{-3/2}<20\).
The remaining product is at most \(V\), or \(O_\epsilon(V^\epsilon)\) since only finitely many local factors exceed \(\ell^\epsilon\).
The harmonic interval error is at most \(2\min(h/x,1)\) by integration for \(h\le x\) and because at most one term occurs for \(h>x\).
Using \(\min(h/x,1)\le(h/x)^{1/4}\) verifies the constant in (6).

For \(n\le2d,\ m\le2K\), \(\log(2qnm)\le L+\log(8qd)\le2L\), giving the asserted \(10L^2\) bound for \(|\Gamma|\).
Through \(J\), multiplying the error bound by \(L^{100}\) and then taking its logarithm gives at most
\[
  \log20+20+(102+1/32)\log L+\tfrac94 L^{1/4}-L/4<0
\]
throughout \(L\ge2^{128}\).
With \(V=qm\) the factor \(\varphi(V)/V\) leaves exactly \((\log 2)/(qm)\).
In (3) at \(J\) the denominator is at least \(L^{2046/4}\), whereas \(dB_d\log(2qn)\le L^2\).
This gives the claimed \(C_0L^{-100}\) tail.

For (R), division of each local series by \(1-\ell^{-s}\) gives the displayed \(b_V\).
When \(p\nmid V\) the weighted case still has trivial factor at \(p\).
For \(\delta=1/\log L\), the logarithm of the first absolute product is at most
\(9\log(2L)+9/\log(2L)\), using \((2L)^\delta\le3\), the harmonic sum for small primes and \(2L/\log(2L)\) as the count above \(2L\).
The other logarithm costs at most \(6\sum_{j\ge2}j^{-7/4}\le8\).
This gives \(L^{40}\) uniformly in \(V\le e^{2L}\) and \(p\).
For \(h\le\sqrt Z\), \(\log(2Z/h)\ge L^{1/4}/2\) and the frequency is \(h\theta\).
For the rest the cost after division by \(Z\) is at most \(L^{40}Z^{-\delta/2}\).
Here \(L^{1/4}\ge1024(\log L)^2\) at the lower endpoint and the ratio increases thereafter.
Hence the two bounds together are at most
\[
       (2^{2048}{\cal D}_{2048}+1)L^{-472}\le C_0 L^{-450}.
\]
For fixed \(A\) one may take \(b\ge4(A+40)\) in the small-divisor term and use the faster than polynomial decay of the other term.

At cutoff \(\lceil e^{L^3}\rceil\) the error per logarithm is at most \(2e^{2L^2-L^3}\le e^{-L^3/2}\).
The endpoint difference in (R), followed by decreasing radial weights, costs \(2C_0ZL^{-450}\) per harmonic.
The \(2d\) factors and harmonic sum \(\le2L^3\) give \(8d C_0 ZL^{-447}\).
The truncation error with \(|u_V(m)|\le2(1+\log m)\) fits within the remaining allowance in \(100 C_0 ZL^{-445}\).
The weight bound follows by extracting the factors \((1-\ell^{-2})^{-1}\) and summing \(1/h\) over squarefree divisors.
In the reversed sum \(j\le2K/J\le e^{2L}\), the lower endpoint is at least \(J\), and the ratio of upper to lower endpoint is at most two.
The formula for \(\varphi(qm)\) selects precisely the second weight, omitting the local correction at \(p\).
Partial summation now costs at most \(200C_0L^{-445}\), even for an interval with a single term.
The \(j=1\) range accounts for \(K<m\le2K\).
No estimate by short interval length or use of (6) at \(x<1\) occurs.
Finally \(\sum_{j\le2K}1/\varphi(j)\le2(1+\log(2K))^2\le10L^2\).
Together the three errors cost at most \(3C_0L^{-100}\).

### Conductor primes and exact orders (lines 306–336 and 451–480)

For \(\ell\mid R_n(r)\), a common residue root has order \((qr)_{\ell'}\) by separability at the tame index and the Frobenius power in the reduction of the cyclotomic polynomial.
Its degree is at most \(d\), so squarefreeness gives \(r\le\ell(\ell^d-1)\).
In particular \(\log\ell>L/(d+1)>\log\max(2d+1,q)\).
A prime of the norm dividing \(qr\) must then occur exactly once in \(r=\ell u\), with \(\ell\nmid qu\), and the same residue root shows \(\ell\mid R_n(u)\).

I checked [C0147 v65](../../claims/Yin_C_G0147_v65.md#digits) before comparing [R1318](Yin_R_G1318_v1.md#finding).
Its polynomial is \(P_{[n]}\), its power is one and its conductor is \(qr\), so \(E=\ell-1\).
Every occupied residue block has multiplicity \(s\le d<E\).
Over the unramified field splitting the residue classes, the translated monic block has all lower coefficients divisible by \(\ell\), so each root has depth at least \(1/s\) from the tame lift with \(v(\ell)=1\).
The primitive \(\ell\)-part has depth \(1/E\) by the shifted cyclotomic polynomial.
The strict inequality makes every distance valuation exactly \(1/E\) in the matching block.
Summing over its \(E\) lifts costs \(s\), and other classes contribute zero.
Thus \(v_\ell(R_n(r))\le d\), also for repeated powers and repeated reductions.

For fixed \(\ell,n\), each of at most \(d\) residue roots supplies only one order \(qu\).
Up to \(K^{2/3}\) there are at most \(K^{2/3}\) primes, so their unweighted loss is at most \(d^2K^{2/3}\log(2K)\).
For larger contributing primes, \(\sum_\ell\log\ell\le\log R_n(u)\le H(nu)\) at each fixed \(u\le2K^{1/3}\), since \(v=u\) occurs in the factorization and all factors are positive integers.
Multiplying by \(d\) and using \(\sum_{u\le2K^{1/3}}u\le4K^{2/3}\) gives the other two terms.
The preceding totient bound gives \(1/\varphi(qr)\le6L/K\).
With \(c\le q,\ n\le2d\) the right side is at most \(100 L^4 e^{-L/3}\le L^{-100}\).
This is an absolute sum over the whole squarefree interval.

For (9), write \(h=h_{\mathfrak l}\).
Away from \(qr\) the required order of the powered residue is \(qr\), so \(h=qrg\) with \(g=\gcd(h,n)\).
Conversely \(g\mid n\) gives \(\gcd(qrg,n)=g\gcd(qr,n/g)\), proving sufficiency and uniqueness.
Every prime dividing \(qr\) contributes its full part of \(n\) to \(g\).
For any ideal counted on the right, \(qrg\mid\ell^{f_{\mathfrak l}}-1\) with \(f_{\mathfrak l}\le d\).
Thus \(\ell\nmid qr\) and \(\ell^d>qr>K\) give \(\ell>2d\ge n\).
At this ideal each \(\Phi_t(\alpha^n)\) for \(t\mid qr,\ t<qr\) is a unit by exact order, and the geometric quotient \((\alpha^{nqr}-1)/(\alpha^h-1)\) reduces to \(n/g\ne0\).
This proves both valuation equalities without any restriction on ramification.
The contribution is \(v_{\mathfrak l}(\alpha^h-1)f_{\mathfrak l}\log\ell\) with no further degree factor, in agreement with [C0147 v6](../../claims/Yin_C_G0147_v6.md#places) and [R1255](Yin_R_G1255_v1.md#finding).
There are finitely many terms for each \(h\) by nonvanishing.
Each ideal supplies at most one \(r\) per \(n\), so the union over a prescribed rational prime costs at most \(2d^2\) deletions.
The stated floor respects the common budget, for primitive contributions and deletion of entire conductors only.

**Boundary test.**
Let \(\gamma=(1+\sqrt5)/2,\ \alpha=\sqrt\gamma\).
The norm of \(\gamma\) in its quadratic field is \(-1\), so it is not a square there and \(P=X^4-X^2-1\) is the degree-four minimum with \(\mu=\log\gamma\).
At \(q=4,\ n=6\) one has \(P_{[6]}=(X^2-4X-1)^2\).
For even squarefree \(r\) the possible \(g\) are \(2,6\) if \(3\nmid r\) and only \(6\) if \(3\mid r\).
To test the size hypothesis, take \(r=2\) **outside** the allowed interval.
Using \(\gamma^2=\gamma+1\) gives
\[
 \Phi_{16}(\alpha)=3\gamma^2,\qquad
 \Phi_{48}(\alpha)=6\gamma^4,\qquad
 \Phi_8(\alpha^6)=18\gamma^6.
\]
At each ideal over three the residue of \(\alpha\) has order \(16\) by the first identity and separability.
No other characteristic contributes to \(I_{16}\), and the only possible characteristics from the second identity, two and three, both divide \(48\).
Since \(\gamma\) is a unit and \([F:\mathbb Q]=4\), this gives \(I_{16}=4\log3,\ I_{48}=0\), whereas \(\log R_6^\circ(2)=8\log3\).
At characteristic three one has \(n/g=3\).
This explains exactly why the geometric quotient must be checked in addition to the order equation.

### Deletions and centering (lines 341–384)

Counting multiples of \(h^2\) costs at most one per \(h\le\sqrt{2K}\) beyond \(K/h^2\), and the omitted tail costs at most \(K/\lfloor\sqrt{2K}\rfloor\).
This gives the stated \(5\sqrt K\) error and leaves at least \(K/3\) entries after deletion.
Equation (4) and the uniform logarithm bound give \(10L^2\tau(r)\) before weighting and \(60L^3\tau(r)/K\) afterwards.
The four-divisor majorant holds since \((j+2)(j+3)-6(j+1)=j(j-1)\ge0\).
Counting ordered products gives the stated first and second moment bounds.
Thus the deleted divisor sum is at most \(\sqrt{KL^{-40}\cdot16KL^3}=4K L^{-37/2}\).
The two losses are \(40L^{-33/2}\) after division by \(K\) and \(240L^{-31/2}\) with the totient weight.
The full weighted absolute error is at most \(240L^4\).
These estimates require no independence of the deletion rule from any of the observations.

Davenport at zero costs \(3{\cal D}_{2048}K L^{-2048}\) before deletion, since nonsquarefree indices have zero Möbius weight.
Adding the deletion count and dividing by \(K/3\) proves the stated bound on \(|\bar b|\).
Centering on the actual remaining set kills \(n\mu\) exactly.
Using \(|\bar b|\le1\) for the discarded prime factors gives \(2L^{-100}\), and centering \(E_n\) costs at most \(240L^4|\bar b|\).
With the other two losses the total is bounded by
\[
  (2+240+720+2160{\cal D}_{2048}+3C_0)L^{-10}
   \le C_* L^{-10}.
\]
No summation of a uniform error over \(K\) conductors is implicit.
For the ordinary mean the bound is \(3(240L^4+L^{-100})/K\le10^3L^4/K\).
The two weights on the signs are \(2N_-/|\mathcal S|\) and \(-2N_+/|\mathcal S|\).
The coefficient of \(Z_+-Z_-\) is therefore \(|\mathcal S|(1-\bar b^2)/2\), of order \(K\) as \(L\to\infty\).

### The determinant and its normalization (lines 389–446)

I checked [Hayman, Part I, §1.2, printed pp. 1–4](../../literature/pdf/Hay59--tifr17.pdf#page=8) at the centered corollary (1.2), including boundary zeros.
The individual factors are entire and equal one at zero, with logarithmically integrable singularities and no poles.
They give \(m(F_j)=j\mu\) and zero cost for the cyclotomic products.
Any initial monomial of the nonzero difference has modulus one on the circle.
Reflection removes \(j\log^+|\beta|\) from each powered logarithm.
The Taylor coefficients after reflection are dominated in absolute value by \(1/n\), so the radial limits exist in \(L^2\) and agree away from the finite zero set with the boundary logarithms after taking real parts.
The conjugate pairing leaves cosine coefficient \((-S_{qn}+S_{an})/n\), with mean \(c\) before centering.
Only the factor calculation in [C0917 v32](../../claims/Yin_C_G0917_v32.md#coordinates) is used, without its rotated pair or discriminant assumptions.

The sine product identity gives the indicated second difference in turns.
Its mean is zero, so twice the integral of a majorant for its positive part suffices.
Using \(|\sin\pi x|\ge2\|x\|\) and
\(\int_{\mathbb R}\log(1+(u/x)^2)\,dx=2\pi u\) for \(u\ge0\) by parts gives \(2\pi^2\|h\|\).
The kernel integral before normalization is \(T^2+2\sum_{j<T,\ j\ge1}j^2=(2T^3+T)/3\).
For \(T\ge2\), the unnormalized first moment is at most
\(T^2+(T^2-4)/16\) by the two ranges, so its normalized value is at most \(3/T\), also for \(T=2\).
Averaging half the second difference and using rotation invariance costs \(3\pi^2/T\) per factor.
Poisson convolution at radius \(|w_\beta|^j<1\) multiplies the \(n\)-th mode by \(|w_\beta|^{j|n|}\) and contracts \(L^1\).
This verifies the extension of the [C0147 v51 kernel calculation](../../claims/Yin_C_G0147_v51.md#cutoff) to the \(2d\) factors here.

The even probability kernel has coefficients bounded by one and degree \(2T-2=2\lceil d/a\rceil\le2d\).
Thus the cost of replacing \(J_T*f\) by \(qV/\log2\) is at most \(C_*q(1+\log(2d))L^{-10}/\log2\) in supremum norm.
The measures \(q\mu\) and \(a\mu\) differ, so \(X-Y\ne0\).
Away from finitely many zeros, \(|X-Y|\le2\max(|X|,|Y|)\) gives the displayed log inequality.
Its absolute log ratio is the absolute value of \(a\log|A/B|+c+f\).
After integration and division by \(a\), the two mean terms and the positive shift give \((M+c)/(2a)=p\mu\).
The two errors acquire the factor \(1/(2a)\), giving exactly \(3\pi^2 d/(aT)\) and the last term of (8), and \(q/a=p\) inside the norm.
Here \(d/(aT)<1\), \(p\mu\le M_0/a\) in the stated window and \(p(1+\log(2d))L^{-10}\) is bounded by the initial size condition.
The error bounds are independent of the degrees of the correcting products.

### Arithmetic controls (lines 485–520)

After cancellation, divisor inversion in [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) and the sign fixed at zero represent each allowed ratio by integral binomial exponents.
Full powering sends the complete \(h\)-th root set onto the roots of order dividing \(h/(h,j)\), each with multiplicity \((h,j)\).
The two gcds coincide for \(v_p(h)\le k\), and otherwise equal \(q,a\) at the respective powers.
This gives the stated \(a\)-th power multiplier, also under cancellations of signed multisets.
Multiplication by \(U/V_0\) is bijective on admissible ratios and the padded denominator retains measure \(a\mu\).
The integrated log identity follows by division off a finite set and yields equality of optimized costs in both directions.
Fixed choices of \(A,B\) need not preserve cost.
The factors \(\Phi_{U_i},\Phi_{2V_i}\) in C0147 v125 and \(\Phi_\ell(z^s)\) in C0917 v23 are precisely torsion additions.
They must be stripped for the norm argument, since a powered torsion root of order \(qr\) gives a zero resultant.

For monic rational \(P\), rationality of the full power coefficients follows by symmetry.
The maximum local coefficient norm is multiplicative by reduction after scaling by a largest coefficient over a local splitting field.
The monic term and minimality of \(D_0\) give \(\|P\|_\ell=\ell^{v_\ell(D_0)}\) at every prime.
On factoring, each maximum becomes its \(n\)-th power, also at collisions.
Thus \(D_0^n P_{[n]}\) has coefficient norm one at every finite prime and is primitive integral.
This checks the use of [C0917 v44](../../claims/Yin_C_G0917_v44.md#primitive) without its extra hypotheses for grid or collision results.
The full resultant gains \(D_0^{n\varphi(qr)}\), since the second polynomial has degree \(\varphi(qr)\).
The archimedean calculation of (4) still works for the monic full list with \(\mu_\infty\), giving the combined main term \(n(\mu_\infty+\log D_0)\varphi(qr)\).
After totient division the added \(n\log D_0\) disappears under centering.
Primes of this scalar dividing \(qr\) are lost on taking the primitive part, so the same comparison need not survive that operation.
For instance, at \(P=X-1/2,\ q=4\), the full rational value \(\Phi_{qr}(2^{-n})\) has valuation \(-n\varphi(qr)\) at two by monicity.
Clearing makes the resultant odd, so discarding the two-part before comparison would lose this entire shift.

C0910 v6 has a nonintegral trace constant, incompatible with an integral reciprocal lift by the triangular coefficient map.
C0916 v5 has a numerator prime to three at exact denominator \(3^e,\ e\ge1\).
Consequently both models pay at least \(\log2\) initially, then \((p+1)a\log D_0\) in the sum of the two measures and \((q-a)\log D_0\) in the change of their difference.
Neither falls in the required integral window on clearing.

I compared the preceding interfaces with [R1551](Yin_R_G1551_v1.md#finding), [R1303](Yin_R_G1303_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding), [R1378](Yin_R_G1378_v1.md#finding), [R1523](Yin_R_G1523_v1.md#finding), [R1567](Yin_R_G1567_v1.md#finding), [R1241](Yin_R_G1241_v1.md#finding) and [R1184](Yin_R_G1184_v1.md#finding).
Only the indicated factor, kernel, padding and denominator facts enter here.

### The fixed-window implication and source limits (lines 10–15, 407 and 525–530)

I checked [C0917 v41, (3)](../../claims/Yin_C_G0917_v41.md#statement) through its proof and compared [R1563](Yin_R_G1563_v1.md#finding) and its bindings.
The 13,546-byte text before the assessment reproduces the reviewed SHA-256 `B8DF463F7550FB4106A957CCCEDEB8EACE957341F5CC008C316DC88AE4A00DCC`.
I use that independent coverage for the unchanged underlying results.
The following points matter for this application.

* For \(X=A^a F_{pa},Y=B^a F_a\) the coefficients are integral and both constants are one.
  In [Mazur and Petrenko, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) the matrix is the integral companion matrix of \(P\), the prime is \(p\) and the exponent parameter is \(k+1\).
  Reversing characteristic coefficients gives congruence of the two full power polynomials modulo \(p^{k+1}\), hence \(F_{pa}/F_a\equiv1\) at that depth.
  For [Pomerat and Straub, v1, Theorem 1.1 and Proposition 1.2, pp. 1–2](https://arxiv.org/pdf/2406.12010v1#page=1) the ratio is an integral unit series, the root exponent is \(1/p^k\) in lowest terms, and extracting every \(p^k\)-th coefficient still gives one modulo \(p^{k+1}\).
  Directly the scaled binomial at order \(l\ge1\) has valuation \(l-v_p(l!)\ge1\), and at all other primes recursion divides by a unit.
  This checks [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) and [R1544](Yin_R_G1544_v1.md#finding) in the required orientation.
  Multiplying the root by \(A/B\) preserves integrality.
  The positive difference of measures precludes a torsion-only quotient, and each negative exterior base \(\beta^a\) has the positive image \(\beta^{pa}\).
  No injectivity or bound on the common prime is needed.
* Under bounded normalized cost the fixed deletion in [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) precedes the choice of any test rank.
  At \(N=n_{k_0+1}\) its nonempty list gives \(D=N/\log a\ge1/(10M_0)>1\), and (18) places each later fixed rank within \(O_T(D)\).
  The fixed count meets [v28 (2)](../../claims/Yin_C_G0917_v28.md#statement) eventually.
  Its bounded earlier mass and single interpolation through \(2N\) permit subtraction of all earlier columns.
  Through \(N+h-1\), \(h=\lfloor\sqrt{ND}\rfloor\), no higher retained harmonic occurs.
  At each fixed cutoff \(0<\alpha_0<1\) the omitted cost is at most \(2M_0a^{\alpha_0(1+h/N)-1}=o(1)\).
  The logarithmic derivatives in v41 (8) therefore give the required \((1+l/N)e_{N+l}\) after shifting.
  The real analytic pair has bounded numerator mean by the cutoff kernel and the integral-one Poisson derivatives, at most \(M_0D/\alpha_0\) Blaschke factors, center modulus at least \(e^{-M_0}\) for the denominator and actual pole mass at most \(M_0\).
* For [v34 (2)](../../claims/Yin_C_G0917_v34.md#statement) the signed interpolation follows by subtracting the interpolating measure from the earlier harmonic columns including the entry at \(N\).
  Its arc threshold \(v_-N/R\) exceeds \(\log a\) by a fixed relative margin for \(1\le R=o(D)\) on every applicable subsequence and for \(R=D,\ v_->1\).
  Below the line at \(R=D\) the replacement cutoff \(\alpha_0>v_+\) excludes poles with the same Taylor data.
  This is the allowed change in [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement), with \(h/D\to\infty,\ h/N\to0\) and nonzero initial coefficient.
  Its bound is independent of the fixed multiple of \(D\).
  One can thus take a fixed rank exceeding the deletion plus that bound, then a multiple containing that rank, a contradiction.
  The infimum follows by choosing corrections within one before dividing by \(a\).

I compared these premises with [R1548](Yin_R_G1548_v1.md#finding), [R1553](Yin_R_G1553_v1.md#finding), [R1557](Yin_R_G1557_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding).
In the [v40 argument](../../claims/Yin_C_G0917_v40.md#limit) I checked the separate finite and zero-weight premises of [v39](../../claims/Yin_C_G0917_v39.md#statement), the [v37](../../claims/Yin_C_G0917_v37.md#statement) exclusion, mass and integral hypotheses and their use in [v36 (2)](../../claims/Yin_C_G0917_v36.md#statement).
In particular the zero-weight denominator divides a product of binomials and has logarithmic measure zero.
The integral reduced denominator has measure strictly below \((\log 2)/8\), and the quotient is integrable with right-half-plane poles restricted to real part one.
I checked the external thresholds in [Boyd, §5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) for integral measure-one polynomials up to Laurent units, [Smyth, p. 169](../../literature/pdf/Smy71.pdf#page=1) for nonzero algebraic integers other than one below the strict product threshold, and [Dimitrov, v1, Theorem 1](../../literature/pdf/Dim19.pdf#page=1) for the monic irreducible noncyclotomic minimum of degree \(d'>1\) in v36.
Its reciprocal roots have only two moduli \(e^{\pm w}\) with \(w>0\), so the house bound gives \(d'w/2\ge(\log2)/8\).
For [Jaming, Kellay and Saba, v2, Theorem 1.1(i), pp. 3–4](../../literature/pdf/JKS24.pdf#page=3) the late numerator frequencies are distinct ordered integers with nonzero integral coefficients.
The long average equals one period, giving \(26H\ge\sum_{j=1}^t1/(j+1)\ge\log((t+2)/2)\) for \(t\) terms and numerator mean bound \(H\).
This is uniform in the chosen multiple.
I rely on R1563 at its recorded scope for deeper analytic and finite interpolation inputs, including its source qualifications.

A bounded norm in (8) on the proposed subsequence bounds the normalized infimum above, contradicting (3).
For a fixed \(0<u<(\log2)/48\) the first dyadic \(a\) tends to infinity and eventually \(u\le a\mu<2u\), so \(M_0=6u\) works.
Taking a different \(K,\mathcal S,A,B\) at each input preserves all estimates.
Below \(\log2\), discarding zero roots leaves unit content and extreme coefficients of absolute value one, since each is bounded in modulus by the multiplicative measure.
A positive-measure irreducible factor then gives a nontorsion unit minimum of no greater measure, as in [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) and [R1126](Yin_R_G1126_v1.md#finding).
This suffices for the unrestricted reduction without the further descent or reciprocity restriction.
The missing cancellation must give bounded cost on a subsequence of every hypothetical shrinking family.
No such bound, general gap or shrinking construction follows here.

**Source assessment.**
The substantive external inputs are adequately identified and applicable at the scopes above.
I accept their statements at those scopes and checked the local conversions.
I did not re-audit the original external proofs, independently repeat all earlier transitive reviews, assess later consumers or determine effective Davenport constants.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v54 statement](../../claims/Yin_C_G0917_v54.md#statement) | Entire statement, definitions, multiplicities, simultaneous frequencies, arbitrary deletions, (1) and the announced applications at the recorded hash. |
| [Finding](#finding) | [External estimates](../../claims/Yin_C_G0917_v54.md#sources) | All source hypotheses, height and distance conversions, damping, parameter floor and absolute constants. |
| [Finding](#finding) | [Two inversions](../../claims/Yin_C_G0917_v54.md#inversion) | Full proof of (2)–(4), signs, real endpoints, convergence, all orders and prime parts. |
| [Finding](#finding) | [Interval weights](../../claims/Yin_C_G0917_v54.md#weights) | (5)–(6), local factors, both error constants, density cancellation and the short initial range. |
| [Finding](#finding) | [Restricted sums](../../claims/Yin_C_G0917_v54.md#restricted) | Both weights in (R), arbitrary fixed saving, moving moduli and phases, harmonic and radial costs, reversed range and total error. |
| [Finding](#finding) | [Conductor primes](../../claims/Yin_C_G0917_v54.md#removal) | Reduction, valuation threshold, two prime ranges, unweighted loss and normalized (7). |
| [Finding](#finding) | [Deletions](../../claims/Yin_C_G0917_v54.md#deletions) | Counts, both divisor moments, both deletion losses, centering, (1), ordinary mean and sign counts. |
| [Finding](#finding) | [Determinant](../../claims/Yin_C_G0917_v54.md#determinant) | Full proof of (8), normalization, sign, frequencies, kernel constants, nonvanishing, correction degrees and uniform additive costs. |
| [Finding](#finding) | [Exact orders](../../claims/Yin_C_G0917_v54.md#orders) | All of (9), original ideal valuations, uniqueness, prime exclusions, simultaneous avoidance and its limits. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G0917_v54.md#controls) | Torsion removal, two-way optimization, examples, primitive normalization, full resultant shift, centering and both measure costs. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0917_v54.md#application) | Conditional contradiction, full quantifiers, fixed dyadic threshold, unrestricted reduction and open obligation. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength and total logarithmic measure. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height of a unit and the degree factor. |
| [Finding](#finding) | [Smy08 U001 correction](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Full conjugate multiplicity and the limit of the minimum-only comparison. |
| [Finding](#finding) | [GT12 published statement](../../literature/pdf/GT12.pdf#page=2) | Printed pp. 541–543, (1.1) and Theorem 1.1 for all linear phases and fixed exponents. |
| [Finding](#finding) | [Wus02 U001 theorem](../literature/Wus02/Yin_U001.md#logarithmic-form) | Nonzero form, field, heights, coefficient vector and two-logarithm constant. |
| [Finding](#finding) | [Wus02 U001 conversion](../literature/Wus02/Yin_U001.md#unit-circle) | Nearest logarithm and distance bound for every reflected base. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and circle singularities. |
| [Finding](#finding) | [C0147 v65 orders](../../claims/Yin_C_G0147_v65.md#splitting) | Tame order of a common root with the full polynomial. |
| [Finding](#finding) | [C0147 v65 valuations](../../claims/Yin_C_G0147_v65.md#digits) | Strict multiplicity case of (4) at power one and conductor qr. |
| [Finding](#finding) | [C0147 v6](../../claims/Yin_C_G0147_v6.md#places) | Prime-to-characteristic order and original-field contribution only. |
| [Finding](#finding) | [C0917 v32](../../claims/Yin_C_G0917_v32.md#coordinates) | Reflected linear factors and square-integrable limits only. |
| [Finding](#finding) | [C0147 v51](../../claims/Yin_C_G0147_v51.md#cutoff) | Symmetric kernel argument behind the explicit estimates. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial inversion and sign after cancellation. |
| [Finding](#finding) | [C0147 v125](../../claims/Yin_C_G0147_v125.md#tests) | Torsion padding of the Salem seed only. |
| [Finding](#finding) | [C0917 v23](../../claims/Yin_C_G0917_v23.md#reducible) | Cyclotomic padding of the fixed quadratic only. |
| [Finding](#finding) | [C0917 v44](../../claims/Yin_C_G0917_v44.md#primitive) | Local coefficient norm and exact power denominator only. |
| [Finding](#finding) | [C0910 v6](../../claims/Yin_C_G0910_v6.md#range) | Genuine denominator and total cost, using the trace constant in the amplification. |
| [Finding](#finding) | [C0916 v5](../../claims/Yin_C_G0916_v5.md#model) | Genuine power-of-three denominator and cost from the realization. |
| [Finding](#finding) | [C0917 v41 theorem](../../claims/Yin_C_G0917_v41.md#statement) | Unrotated divergence (3), varying primes, window and unrestricted corrections. |
| [Finding](#finding) | [C0917 v41 starting order](../../claims/Yin_C_G0917_v41.md#indices) | Fixed ranks, common deletion and interpolation at the selected inputs. |
| [Finding](#finding) | [C0917 v41 witness](../../claims/Yin_C_G0917_v41.md#witness) | Taylor data, mass, real pair and horizon for the divergence input. |
| [Finding](#finding) | [C0917 v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Pole hypotheses at all required scales and the fixed-rank contradiction. |
| [Finding](#finding) | [C0917 v41 application](../../claims/Yin_C_G0917_v41.md#applications) | Arithmetic hypotheses, infimum, normalization and first crossing. |
| [Finding](#finding) | [C0917 v25 powers](../../claims/Yin_C_G0917_v25.md#mixed) | Congruence (16) and integral root at the two adjacent powers. |
| [Finding](#finding) | [C0917 v25 reduction](../../claims/Yin_C_G0917_v25.md#dyadic) | Unit reduction and dyadic crossing only. |
| [Finding](#finding) | [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Passage below log two to a positive-measure unit factor. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison to the unrestricted question only, without a completion finding. |
