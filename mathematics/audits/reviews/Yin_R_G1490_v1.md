---
author: Yin
---

# Independent review of total Mahler measure and angular concentration for aligned cyclotomic products

<a id="finding"></a>
## The estimates hold and the constructed total measure diverges

At 2026-12-12T17:36 UTC I found the full argument of [G0345 v901](../../claims/Yin_C_G0345_v901.md#statement) mathematically sound at its stated scope.
The reviewed working file had SHA-256 `20728442C24EC25E2F0025EB6A82936CD013D6DA36E0B86D40F6F0FE956E216D`.
I recommend acceptance of the estimates, applications, construction and necessary conditions in this version.
The example fails as a shrinking counterexample because its total logarithmic measure is asymptotic to \(n^{20}\).
This finding makes no adoption or Task decision.

I was the separate reviewing agent for Yin and took no part in developing or repairing the proof.
I received the fixed candidate and checking instructions without proposer discussion, defenses or prior verdicts on it.
I worked through the statements, proofs and necessary mathematical inputs before consulting the earlier project review findings identified below.
I checked the new applications directly, including the changes to the first-coefficient and frequency arguments.
The review concerns mathematical proof and source applicability.
It gives no computer formalization or numerical root certificate.

### Alignment and the cancellation identity

The only cyclotomic factor with constant coefficient \(-1\) is \(z-1\).
Its multiplicity is even in each product and hence in the monic gcd.
Reversal therefore fixes both products and their reductions.
Since \(\deg(z^\ell Y)=D-\ell<D\), \(P\) is monic with constant term one, and reversal in degree \(D\) fixes \(z^\ell Y\).
In [v214](../../claims/Yin_C_G0345_v214.md#phase) take \(g=1\), the delayed product \(Y\), the other product \(X\) and delay \(\ell\), allowing the overall sign.
The phase difference vanishes modulo \(\pi\).
The sine projection supplies no lower bound in this case.

The numerator of \(Q-1\) over \(X\) is \(Y-X\) of degree \(D\) with zero constant coefficient.
Thus \(1\le r\le D\), also with the reduced degree after cancellation.
Division by the gcd leaves \(Q,r,\ell,N\) unchanged and removes only circle roots from \(P\).
The means of the log moduli of \(X,Y\) vanish at each radius through one.
The radial series of each log distance has Fourier factors \(e^{-s|j|}\) and square-summable boundary coefficients.
Hence the stated Poisson convolution is valid from \(s=0\) as well, and positivity and mass one give monotonicity of \(B\).
Taking the positive part of the mean-zero difference gives the asserted formula for \(H\).

The mean of \(\log|te^{iu}-a|\) is \(\log\max(t,|a|)\), including equality of the radii.
Applying this formula to numerators and denominators gives \(0\le m_t(F)=m_t(P)\le\mu\) and \(m_t(G)\ge\log\ell\), since \(G(0)=\ell\) and there are no open-disk poles.
It gives continuity of these means at one even in the presence of boundary poles.
The derivative identities are \(L=-RG/F\) and \(L-G=-G/F\).
Taking the logarithm of their maximum modulus gives (3) almost everywhere with only integrable logarithmic singularities.
At \(t=1\) the left side is \(H\).
For \(t=e^{-a}\) in \(I_s\), the inequality \((x-\ell a)_+\ge x_+-\ell a\) gives the lower bound \(B(s)-\ell s\).

### The coefficient and the center

Because \(X(0)=1\), the first nonconstant Taylor coefficient \(c\) of \(Q\) is a nonzero integer.
For the allowed radii the normalized \(V=G(tz)/\ell\) starts with \(1+(rc t^r/\ell)z^r\) through degree \(r\).
Each factor of \(U\) is one at zero and has boundary modulus \(1/|a|\).
All zeros have been removed from \(V/U\) on a neighborhood of the closed disk, so the analytic logarithm with value zero at zero exists there after shrinking the neighborhood.
Jensen gives \(\|U\|_\infty=e^{m_t(G)}/\ell\).

In \(U\mathcal D\log V\) the coefficient at \(r\) is \(r^2ct^r/\ell\).
Division by \(r\) gives \(u_r\) from \(\mathcal D U\) and weights \(1-j/r\) for \(0\le j<r\) from \(U\mathcal D h\).
The positive-index coefficients of \(h\) are twice the corresponding Fourier coefficients of its real part.
Subtracting any real constant changes none of them, including when \(r=1\).
The kernel \(r^{-1}|\sum_{j=0}^{r-1}e^{iju}|^2\) is nonnegative of mass one and gives exactly the displayed weights on the analytic series.
Thus both \(|u_r|\) and \(\|K_r\|_\infty\) are at most \(e^{m_t(G)}/\ell\).
Multiplying through by \(\ell\) proves (4) with the factor \(2\) and no residual normalization.

Put \(p=\int(g_t-w)_+\,d\nu\).
Since \(\int(g_t-w)=-d\), the absolute integral is \(d+2p\).
For \(d\le0\) or \(N=\ell\) we have \(d\le v\).
Otherwise \(N=r\), and \(|c|\ge1,\ t^r\ge e^{-1}\) give
\[
 e^d\le e^{v+1}(b+2d),\qquad b=1+4C_0.
\]
Indeed \(A/(r|c|t^r)\le e^{v+1}\).
As \((b+2d)e^{-d/2}\le b+4\), first \(d\le2v+2+2\log(b+4)\), then
\[
 d\le v+1+\log\big(b+4v+4+4\log(b+4)\big).
\]
This gives the single logarithmic loss in (6) uniformly, including \(v=0\).
Only finitely many radii meet zeros of the nonzero rational \(G\).

### Absolute constants on the annulus and on the circle

The choice of \(\rho\) excludes finitely many radii and keeps \(x=t/\rho\) in \([e^{-3s/4},e^{-s/6}]\).
In particular \(x\ge e^{-1}\), \(1-x\ge s/(6e)\), \(|I_s|\ge s/(2e)\) and the \(x\)-interval has length at most \(s/2\).
Differentiating the analytic Poisson kernel and multiplying by \(z\) gives \(2ze^{iv}/(e^{iv}-z)^2\).
Its absolute angular integral equals \(2x/(1-x^2)=1/\sinh(-\log x)\le6/s\).
The Euler derivative absorbs the radial change of variable.
Since \(-\log\rho\ge s/4\), the \(G\) term in (7) costs at most \((1+12B_*)/s\).
For \(F\), the positive log integral is at most \(\log2+B_*\) and the signed mean is nonnegative.
Removing its disk zeros by unit-boundary-modulus factors therefore leaves a contribution at most \(12(\log2+B_*)/s\).
Jensen at zero for \(F(\rho z)\) gives precisely (8).

For a removed zero \(a\), put \(q=|a|\).
The normalized average of \(1/(|z-a||1-\bar a z|)\) in this calculation is at most \(600/s\).
For \(q<1/4\) it is at most \(1/((e^{-1}-1/4)(3/4))<12\).
Otherwise rotate the angle and take \(\gamma=1/(\pi\sqrt e)\).
The squared distances are \((x-q)^2+4xq\sin^2(u/2)\) and \((1-xq)^2+4xq\sin^2(u/2)\).
For \(s\le |u|\le\pi\) both distances are at least \(\gamma|u|\), costing at most \(1/(\pi\gamma^2s)\).
For \(|u|<s\) they are at least \(\gamma\sqrt{(x-q)^2+u^2}\) and \(s/(6e)\), respectively.
The integral of the inverse square root in \(dx\,du\) is at most \((2\pi+1)s\) by integrating on the disk of radius \(s\) and bounding the remaining rectangle of area at most \(s^2\).
Using \(dt=\rho\,dx\) and dividing by \(2\pi|I_s|\) bounds this part by \(6e^2(2\pi+1)/(\pi\gamma s)\).
The two bounds sum to less than \(600/s\).
The factor \(x(1-q^2)\le2(1-q)\) and (8) bound the sum of the zero contributions by \(1200(\log2+B_*)/s\).
Adding the two Poisson estimates and the constant term thus allows \(C_1=2000\) in the choice of \(A\) following (7).
This is an averaged bound for \(L\), even though its angular absolute integral can be infinite at a zero radius.

With this \(A\), the supremum for \(G\) gives (5) with \(C_0=1\).
We have \(A\ge N,\ t^r\ge e^{-sr}\ge e^{-1}\) and \(\ell s\le1\).
Concavity bounds the joint average of the last integrand in (3) by \(\log A\) using \(|L|+|G|\).
The logarithms are integrable also in the joint average by the pointwise factorization in (3).
Subtracting \(m_t(G)\) via (6) gives (9).
Using \(\log(2+v)\le v+\log2\) and \(2\log(1+y)\le y/2+O(1)\) gives the half-weight recursion.
At step \(j\) the new \(\eta\) is \(\eta+j\log4\).
The remainder \(2^{-k}H\) tends to zero for each fixed input, and summing the other terms gives \(2\mu+4\eta+O(1)\) uniformly.
Substituting at \(s/4\) into (9) contributes at most \(\log(2+\mu+\eta)+O(1)\) each from \(\log(1+B_*)\) and \(\log(2+v)\).
Thus (1) has coefficients one on \(\mu,\eta\) and two on the logarithm.

For (10) the inside term on the unit circle is \(\overline{(1+\bar\alpha z)/(1-\bar\alpha z)}=(z+\alpha)/(z-\alpha)\), also for \(\alpha=0\).
The outside term has the opposite sign in the decomposition, with circle roots assigned outside.
Each \(1+U/D\) has real part at least one inside, with no interior poles.
The root formula gives its boundary logarithmic mean \(\log(1+U(0)/D)\le\log2\).
The product bound with prefactor \(3/2\) therefore gives \(\int\log^+(|J_T|/D)\le\log6\), including constant \(T\).
For \(X,Y\) the outside identity alone holds at every smaller radius.
Since \(\ell\le D/2\), (5) holds there with \(A=D,\ C_0=\log3+2\log6\).
On the boundary \(L-G=J_P-\ell-J_Y\), so bounding the maximum with the three normalized factors gives \(\log D+\log3+3\log6\) for the last integral in (3).
Taking \(t\uparrow1\) in (6) for fixed \(r\) gives the lower bound in (2) with \(v=\lambda\).
The triangle inequality gives the upper bound.
For example \(X=1+z^{2\ell}, Y=1\) gives \(r=D,\lambda=0,\mu=0\) for both signs and \(G=\ell(1-z^{2\ell})/(1+z^{2\ell})\), testing boundary zeros and poles together.

### Initial frequencies, separation and prime partitions

Cyclotomic inversion gives the finite coordinates with sign fixed by \(Q(0)=1\).
The first occupied index is \(r\), with \(c=-a_r\).
For \(k\mid j\) the dilation in \(J\) uses the coefficient at \(j/k\) of \(f_{ks}\), preserving \(e^{-sj}\).
The weights \(\mu_{\rm M}(k)/k\) invert the divisor weights \(1/d\), and omitted divisors have \(j/k<r\) through \(K_0r\).
Thus the signed coefficient is \(-e^{-sj}a_j/2\) there.
Probability normalization preserves each dilation norm and \(B(ks)\le B(s)\).
Equation (1) at \(\eta=\log(4C)\) gives the claimed cost of \(J\).

The smooth symbols at scale \(M\) have second differences of total absolute size \(O(1/M)\).
Splitting the kernel integral at \(1/M\) therefore gives a uniform bound per scale.
With \(h_*=\lceil\log_2 C\rceil\) the total symbol at positive \(j\) is \(\chi(j/(2^{h_*}r))-\chi(2j/r)\).
It is one through the required interval and vanishes above \(4Cr\le K_0r\).
No earlier frequencies occur, and \(sj_i\le1/4\) for the retained ranks since \(r\le N\).
The ordered inequality gives at least \(e^{-1/4}/52\) times the left side of (11) in the projected norm.
The harmonic sum and the number of scales account for its two logarithmic factors.

If all indices lie in this range and \(\mu\le1\), integrality bounds the harmonic sum through \(b\), then \(b\), then the total absolute weight by \(b+1\) times the weighted sum.
This bounds \(H\) for fixed \(C\).
For the [separation theorem](../../claims/Yin_C_G0147_v204.md#separation) the original pair is \((P,1)\), the correcting pair is \((1,X)\), and \(w=0\).
Both constant coefficients are one and positive \(\mu\) supplies an exterior zero that no cyclotomic factor can cancel.
Thus for sufficiently small positive \(\mu\),
\[
 c'\log\log(1/\mu)\le\|\log|P/X|\|_1
   =2\int\log^+|F|\,d\nu-\mu\le 2(H+\log2)
\]
for an absolute \(c'>0\).
This proves the gap alternative and, without the support restriction, the divergence of \(H\) along any such shrinking sequence.

I checked the separation premise through its proof of (1).
Removal of the maximal common substitution acts on the nontorsion part by a left inverse and on each binomial by deletion or exact index division.
The norm cost is at most \(\prod_{p\in\Pi}(p+1)/(p-1)=O(1)\).
Noninvariance survives on an interior circle by conjugating a nontorsion inverse algebraic integer and lifting through the substitution.
In the notation of v204 the sparsity assumption gives \(N\le Y^{(\log2)/64}\), so both \(s(2N)^4=o(Y/\log Y)\) and \(2^{s+1}N/Y=o(1)\).
The deletion and allocation leave the same residue partition on every nonempty block union.
The first possible Taylor coefficient on each orbit is a nonempty character sum with at most \(N\) terms, below the least prime divisor even for the prime-power groups.
The union bound therefore gives the mixed difference.
For each proper divisor \(k\) choose a prime dividing the squarefree product but missing from \(k\).
At the projected discrepancy radius its rotation difference kills every contribution with \(b\mid k,\ b>1\) by invariance on the larger source radius.
The first power survives with sign \(\pm1\).

Consequently the first coprime log coefficient is nonzero and integral by successive binomial cancellation, with divisibility by \(k\) from the power congruences and coprimality.
The rotated products have equal degrees and total measure at most \(2^s(1+2Y)^s e^{-L}<\log2\).
The first-coefficient estimate gives the row lower bound \(3/16-1/(2^{s+1}k)\ge1/8\).
The input frequencies \(bn\) with \((n,r)=1\) have gcd \(b\) with \(r\), so the joint squared norm costs at most \(e^{2s/Y}\).
The \(2^s-1\) rows contradict the \(O(N)\) centered \(L^2\) bound from the measurable sublevel estimate.
This argument needs no restriction on quotients of roots.
For the conversion to (1), the unreduced corrected pair has height \(H_{\rm pair}=(\mu+\|\log|F|\|_1)/2\).
The [integer presentation bound](../../claims/Yin_C_G0147_v203.md#estimate) applies to that pair with normalized arclength.
Its shift sets have size ratio at most \(3/2\) and the rounding cost off the exceptional set is at most \(|S|\).
A collision has coefficient error at most \(e^{-H_{\rm pair}}/4\), whereas a first nonzero integer coefficient before division gives at least \(e^{-H_{\rm pair}}\) after division.
Hence the double exponential length bounds the support, and taking two logarithms gives the required divergence.

For (12), cancellation removes exactly \(k\) copies of \(z-1\) from each original product.
The signed degree difference is even and is nonzero modulo each selected prime because only its own \(M/p\) survives.
The orientation and positive integral half-shift follow.
Jensen in the linear variable gives exactly \(H\) in [v330 (3)–(4)](../../claims/Yin_C_G0345_v330.md#statement), invariant under exchanging the products.
The off-diagonal covariance factors \(1/(pq)\) give a squared norm \(O(k)\).
For the lower bound the common fractional coordinate \(x\) leaves independent uniform residues by the Chinese remainder theorem.
On \(1/4\le x\le3/4\), the endpoint logarithms have bounded fourth moment by the integrable fourth power of \(\log y\) on \((0,1)\).
The cosine has variance \(1/2\) for each odd prime and the absolute derivative of \(\tfrac12\log(2-2c)\) is at least \(1/4\), giving variance at least \(1/32\) for each log term.
Conditional differencing with an independent copy gives second moment \(\gg k\) and fourth moment \(O(k^2)\).
Interpolation and the triangle inequality recover the uniform \(\sqrt k\) lower bound after integration.
The distinct signed indices \(M/p\) give \(r=M/p_{\max}\) and \(D/N\le k p_{\max}/p_{\min}\).
The entire lower loss in (2) is \(o(\sqrt k)\) in the stated regime, proving (12) for either sign.

### The integer lift, the profile and the house

Even exponents remove the leading and reversal signs of \(1-z^{jh}\).
The plus binomials are monic reciprocal cyclotomic products by the quotient in the candidate.
All constant terms are one.
Each \(c_{jh}\) differs from twice the real argument of the rounding function by at most one, including ties.
Summing \(2K/h+1\) gives \(O(Kn\log n)\), and weighting by \(jh\) gives \(O(n^2(KT+T^2))=O(n^{34})\).
The fast degrees contribute \(2nM+2n(n+1)\) to \(D\) and \(n(n^{59}-1)\) to the half-difference.
The slow degrees are even, so \(\ell=n^{60}-n+O(n^{34})\) is a positive integer eventually and \(D\sim2n^{61}\).

A root of \(1+z^{2a}\) has order dividing \(4a\) but not \(2a\), hence the asserted exact 2-adic valuation.
The even \(u_i\) and odd \(v_i\) exclude shared fast roots across the two lists.
The indices near \(2M\) and \(4M\) are in disjoint ranges, distinct within each by parity before scaling and spacing within each list.
All exceed \(nT\), so uniqueness for the quotient retains all \(4n\) after gcd removal.
At index one the rounding is exact because \(n\mid K\).
For fixed \(j\), the leading contribution is \((-1)^j\binom{2K(1-1/n)}j\).
Using any higher index leaves at most \(j-1\) selections out of \(O_j(K)\) relevant factors.
The resulting \(O_j(K^{j-1})\) error and the absence of the delayed and fast terms at these degrees prove the coefficient asymptotic.

Orthogonality of the cosine series gives the inner product in the proof of (16) with factor \(\tfrac12\sum_{a\ge1}a^{-2}=\pi^2/12\).
The common multiples give \(\gcd(h,k)^2/(hk)\).
After the extra weights \(1/(hk)\), summing over common divisors bounds the squared tail by
\[
 O\left(\sum_{d\le T}d^{-2}(d/T)^2+\sum_{d>T}d^{-2}\right)=O(1/T).
\]
The mean and sine coefficients vanish, and the divisor sum for each cosine coefficient leaves only \(-\cos t\).
The negative sign in \(c_{jh}\) therefore gives the positive Fejér weights in \(\log|B_n/A_n|/K\).
The normalized errors from truncation, rounding and the fast factors are respectively \(O(n^{-5}), O(n^{-7}), O(n^{-19})\).
These estimates allow coincident slow indices.

The kernel has integral one and is bounded by \(\pi^2/(nt^2)\) for \(0<|t|\le\pi\).
Splitting at \(n^{-1/2}\) gives \(\int\min(1,\mathcal F_n)\,d\nu=O(n^{-1/2})\).
The positive-part map and the probability \(L^2\) error give \(H=K(1+O(n^{-1/2}))\).
Here \(D/N\le D/\ell=O(n)\), so (2) loses only \(O(\log n)\).
For the additional assertion with arbitrary aligned inputs and the same \(K=n^{20}\), convolution at \(s=1/(n^3N)\) contracts the error and changes the kernel by at most \(n^2s\le n^{-1}\).
This gives the same asymptotic for \(B(s)\).
The upper bound \(\mu\le H+\log2\) makes the loss in (1) with \(\eta=3\log n\) only \(O(\log n)\), independently of \(D/N\).

Every interior root is nonzero and satisfies \(z^\ell Q(z)=1\).
For \(s\le1\), \(1-e^{-s}\ge s/2\), so the absolute log of each binomial is at most \(\log(2/s)\).
For \(s>1\) each absolute log is bounded by an absolute constant.
There are \(O(n^{21}\log n)\) factors with multiplicity, so \(\ell s=\log|Q(z)|\) rules out this range since \(\ell\sim n^{60}\).
For \(n^{-40}\le s\le1\) the extra logarithm is at most \(40\log n+\log2\).
Smaller \(s\) already satisfies the bound.
Inversion pairs the interior and exterior roots with multiplicity, giving \(b_n=O(n^{-39}\log^2 n)\) and house \(e^{b_n}\to1\).
Since \(0<\mu_n\le J_n b_n\) eventually, \(J_n\gg n^{59}/\log^2 n\).

### Counting roots outside the arc

On \(I_n^c\) the profile is at most \(-3/4\) after subtracting one.
On \(E_n\), the quantity \(K^{-1}\log|B_n/A_n|\) exceeds \(-1/2\) almost everywhere.
Thus (16) gives \(\nu(E_n)=O(n^{-10})\) by the squared \(1/4\) discrepancy.
The trigonometric difference defining \(E_n\) cannot vanish identically because the mean log ratio is zero.
Its degree is at most \(\max(\deg A_n,\deg B_n)\), so its zeros and the two arc endpoints give \(O(n^{34})\) boundary points.

Each grid has \(2u_i\) simple equally spaced points.
Pairwise intersections have size at most \(2\gcd(u_i,u_j)\le4n\) since \(u_i-u_j=2(i-j)\).
Counting all deleted occurrences by twice the sum of pair intersections costs \(O(n^3)\).
The displayed rational angles give circular separation at least \(2\pi/(8M)^2\) for distinct points.
With \(c_0=\pi/32\) and the stated \(\delta\), intervals about retained points are disjoint.
The discrepancy per arc over all grids is \(O(n)\).
Deleting \(E_n\) therefore costs \(O(Dn^{-10}+n^{35})\), and the boundary and slow-zero neighborhoods cost \(O(n^{34}(D\delta+n))=O(n^{35})\).
The missing slow degree is \(O(n^{34})\), proving (17).

The endpoints are at distances between \(\delta\) and \(\pi/(2u_i)\) from the nearest point of each grid.
The sine chord bound gives \(2|\cos(u_it)|\ge4u_i\delta/\pi\).
Hence \(|U_n|\ge(c_1/M)^n>2^n e^{-K/2}\) since \(n\log M=o(K)\).
The intervals avoid \(I_n\cup E_n\) and the zeros of \(A_n\).
Consequently \(|X|>|Y|\) at both endpoints, and \(X\) has exactly one simple zero between them.
After multiplication by \(e^{-iDt/2}\) the two real functions for \(X,P_n\) agree in sign at each endpoint.
The sign change forces at least one circle root of \(P_n\) in each interval, including for arcs crossing the argument cut by periodic continuation.

For a monic polynomial with roots \(\alpha\), the Euler derivative of the logarithm of its reversal is \(-\sum_{j\ge1}(\sum_\alpha\alpha^j)z^j\) near zero.
The reversals for \(P_n,X\) agree modulo \(z^\ell\), so their power sums agree through \(n^{10}<\ell\).
Each fast grid sums to zero there because \(j<2u_i\).
Reciprocity gives \(\sum_\alpha|\log|\alpha||=2\mu_n\).
Thus the radial error in (18) is at most \(2j e^{jb_n}\mu_n=O(n^{30})\) uniformly since \(n^{10}b_n=o(1)\).
The slow contribution is at most \(\deg A_n=O(n^{34})\).

For \(w=n^{-4}\) the mass of the kernel of order \(n^{10}\) outside \([-w,w]\) is \(O(n^{-6})\) by integration of the inverse square bound.
Enlargement adds \(w/\pi\) in probability measure.
Every point in \(I_n^c\) sees the full central mass, so division by that mass gives a pointwise majorant with constant term at most \(\nu(I_n^c)+O(n^{-4})\).
The other coefficients are bounded and fewer than \(2n^{10}\) occur.
Summation costs \(O(n^{44})\) by (18) and conjugation.
Subtracting the lower count (17) on the same arc leaves at most \(O(Dn^{-4})=O(n^{57})\) off-circle occurrences because \(D\sim2n^{61}\).
This bounds the exterior subset, and multiplication by \(b_n\) gives \(O(n^{18}\log^2 n)=O(Kn^{-2}\log^2 n)\).
Both exceptional fractions are \(O(n^{-2}\log^2 n)\).
All counts here include multiplicities.

### Source completeness and scope of reliance

I found no unresolved substantive source input.
I inspected the retained Den09 arXiv v1, pp. 1–2, for Haar normalization and logarithmic integrability, and JKS24 arXiv v2, pp. 1, 3–4, for Theorem 1.1(i) and the integer-period equality.
The latter allows arbitrary complex coefficients ordered by increasing frequency and gives \(1/26\) with denominator rank plus one after \(t=2\pi x\).
No finite-time hypothesis is needed.
The normalized-height sentence in Den09 plays no role.
I used [Hay59, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for the centered Jensen convention and [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) for cyclotomic factorization and integrality.
I checked [CGHR23, Theorem 3.1 and (3-1), p. 152, and §4, pp. 154–155](https://doi.org/10.1017/S1446788722000118) in the published text.
The theorem permits dependence on initial values.
The differentiated formula agrees after dilation and multiplication by \(z\), and the direct calculation above gives the required absolute constants.
I accept the established external inputs at statement and applicability depth without certifying the original proofs.

For the phase comparison, coefficient method, Fourier coordinates and initial projection I compared [R0562 v214](Yin_R_G0562_v214.md#two-cyclotomic-blocks), [R1162](Yin_R_G1162_v1.md#finding), [R1383](Yin_R_G1383_v1.md#finding) and [R1387](Yin_R_G1387_v1.md#finding).
For the prime energy I checked [R0562 v328](Yin_R_G0562_v328.md#integral-band-dips-review) and [R0562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review).
For separation I used the unchanged coverage of [R1481](Yin_R_G1481_v1.md#finding) through v204 (1), including its cited prime, sublevel, character and Kronecker inputs.
I also compared [R1171](Yin_R_G1171_v1.md#finding) for the coefficient and operator steps and [R1473](Yin_R_G1473_v1.md#finding) and [R1480](Yin_R_G1480_v1.md#finding) for the denominator and length arguments.
Normalized arclength meets the restriction in R1480.
The new rational coefficient calculation, annular estimate, radial inversion and integral construction were checked here.
I found no circular dependency.

The [original question](../../tasks/Yin_T_G0001_v1.md#contract) concerns the infimum of positive total logarithmic measures over unrestricted primitive integer polynomials.
In (13) the product of all expanding moduli is \(\exp((1+O(n^{-1/2}))n^{20})\).
Removing common cyclotomic factors preserves this product.
There is no conclusion about irreducibility, the number of Galois orbits or a gap for one factor with an uncontrolled complement.
For hypothetical \(0<\mu\to0\), separation forces \(H\to\infty\), (2) forces \(\lambda+\log(2+\lambda)\ge H-O(1)\) even after reduction, and (1) gives \(B(c/N)=O_c(1)\) for fixed \(0<c\le1\).
Thus \(H-\mu\sim H\) while the smoothed positive mass is negligible relative to \(H\).
These necessary conditions leave the disparate-scale case and the unrestricted Task open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statements and normalization](../../claims/Yin_C_G0345_v901.md#statement) | Alignment, common factors, radial means, (1)–(2) with absolute constants and both announced applications. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0345_v901.md#identity) | Jensen bounds, rational singularities, (3) and both evaluations of its left side. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0345_v901.md#centering) | Normalized inner factors, every center in (4), the exact norm identity, (5)–(6) and passage to radius one. |
| [Finding](#finding) | [Annular estimate](../../claims/Yin_C_G0345_v901.md#annulus) | Differentiated Poisson formula, absolute constants, zero costs, (7)–(8) and integrability at intermediate zeros. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0345_v901.md#iteration) | Choice of scale, averaging, (9), uniform recursion and both logarithmic losses in (1). |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G0345_v901.md#boundary) | Both root classes in (10), normalized bounds, boundary limit and (2) for the original or reduced degree. |
| [Finding](#finding) | [Frequency estimate and gap](../../claims/Yin_C_G0345_v901.md#frequencies) | Full (11), radial inversion, initial ranks, ordered inequality and the fixed-range alternative including zero measure. |
| [Finding](#finding) | [Prime partitions](../../claims/Yin_C_G0345_v901.md#prime-partitions) | Gcd, constant terms, nonzero even degree difference, first index, energy comparison and (12) for both signs. |
| [Finding](#finding) | [Integer construction](../../claims/Yin_C_G0345_v901.md#construction) | All definitions and claims in (13)–(15), rounding, parity, degree, delay, root orders, signed support and fixed coefficients. |
| [Finding](#finding) | [Profile and total measure](../../claims/Yin_C_G0345_v901.md#profile) | Covariances, tail, (16), positive part, measure asymptotic and the assertion without a degree ratio bound. |
| [Finding](#finding) | [House and exterior count](../../claims/Yin_C_G0345_v901.md#house) | Interior root equation, both radial ranges, inversion and the remaining bounds in (14). |
| [Finding](#finding) | [Circle roots](../../claims/Yin_C_G0345_v901.md#circle-roots) | Exceptional set, grid intersections and separation, all deletions, endpoint signs and (17). |
| [Finding](#finding) | [All directions](../../claims/Yin_C_G0345_v901.md#directions) | Power sums, (18), Fejér majorant, subtraction on the same arc, both bounds in (15) and relative errors. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v901.md#limits) | Product of expanding moduli, absence of individual-factor conclusions, necessary conditions and unresolved regimes. |
| [Finding](#finding) | [Relative phase](../../claims/Yin_C_G0345_v214.md#phase) | Reversal and the vanishing projection in the equal-sign centered case, for comparison. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, integrability and total measure with multiplicity. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Boundary zeros and centered means applied separately to rational numerators and denominators. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Factorization and integral coefficients for the signed coordinates and the actual lift. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Inner factors and Fejér weights adapted locally, and the equal-degree complex pair bound in the separation proof. |
| [Finding](#finding) | [Binomial coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Existence, uniqueness, sign, probability Fourier coefficients and the square-integrable radial limit. |
| [Finding](#finding) | [Initial extraction](../../claims/Yin_C_G0147_v134.md#scales) | Truncated divisor inversion and one-sided smooth projection, with radial weights checked in v901. |
| [Finding](#finding) | [Ordered Fourier inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), arbitrary complex coefficients, increasing integer frequencies, probability normalization and constant. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0147_v204.md#separation) | Equation (1) for the original pair (P,1), correction 1/X and center zero with a surviving exterior root. |
| [Finding](#finding) | [Common substitutions](../../claims/Yin_C_G0147_v204.md#periods) | Integral normalization, interior conjugate, exact removal and uniform operator bound. |
| [Finding](#finding) | [Distinguishing primes](../../claims/Yin_C_G0147_v204.md#blocks) | Centered norm, prime deletion budget, allocation and equality of residue partitions. |
| [Finding](#finding) | [Rotation differences](../../claims/Yin_C_G0147_v204.md#rotations) | Character support below the least prime, simultaneous choice and maximal discrepancy radius. |
| [Finding](#finding) | [Proper divisors](../../claims/Yin_C_G0147_v204.md#powers) | Invariance on lifted fibers and integrality at the first coprime coefficient. |
| [Finding](#finding) | [Joint estimate](../../claims/Yin_C_G0147_v204.md#rows) | Equal-degree products, measure and coefficient bounds, disjoint input frequencies and support contradiction. |
| [Finding](#finding) | [Conversion to logarithmic separation](../../claims/Yin_C_G0147_v204.md#consequences) | Presentation length, original total measure and centered norm through the proof of (1) only. |
| [Finding](#finding) | [Presentation length](../../claims/Yin_C_G0147_v203.md#estimate) | Unreduced integer pairs with normalized arclength, using the length assertion in v204. |
| [Finding](#finding) | [Balanced family](../../claims/Yin_C_G0345_v330.md#statement) | Products and uniform two-sided estimate in (3)–(4) for the selected odd primes. |
| [Finding](#finding) | [Prime energy proof](../../claims/Yin_C_G0345_v330.md#prime-energy) | Conditional independence, moments and symmetrization for the square-root estimate. |
| [Finding](#finding) | [Original prime identities](../../claims/Yin_C_G0345_v328.md#example) | Gcd cancellation, mean maximum and covariance only. |
| [Finding](#finding) | [Original objective](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison with the unrestricted positive-measure question only. |
