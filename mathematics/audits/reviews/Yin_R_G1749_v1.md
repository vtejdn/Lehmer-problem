---
author: Yin
---

# Independent whole-proof review of the progression estimate in G0917 v158

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of (3) and (4) under (1) and (2) in the [fixed statement](../../claims/Yin_C_G0917_v158.md#statement).**
I found no mathematical gap or unresolved necessary premise.
One step works for every starting prime in the interval.
The order and observations may depend on that prime, and the scale in (4) may depend on the signed vector.
This finding makes no adoption decision.

At 2026-12-13T11:53 UTC I reached this finding as an independent Codex reviewer for Sheng Yin, the human record author.
I checked the entire working candidate, lines 1–301, SHA-256 `3F7DE59E02F8C207C981032AA6B0D4475DB6B41D3D00EA9EF89FCDC2D8947BB6`.
I had no role in proof development or repair and received no proposer discussion or defense.
I formed my findings from the fixed text, the review brief, the applicable rules and the mathematical inputs before consulting prior project findings.
I then compared the relevant checks in [R1720](Yin_R_G1720_v1.md#finding), [R1721](Yin_R_G1721_v1.md#finding), [R1742](Yin_R_G1742_v1.md#finding) and [R1748](Yin_R_G1748_v1.md#finding).
For v157 I inspected (1) and (2) and their proofs in the version with SHA-256 `D983428F18608A9633E1D22F5942F5FBF962226C41B82C81774FA050627A5271`.

### Data and one step for all starting primes

Reflection replaces \(u_i\) by \(-u_i\) without changing the argument and fixes any nonexterior entries.
Subtracting the reflected coefficient from the original one gives the stated \(r_l\) with divisor exponent \(l/d\) and denominator \(l\), including every repetition.
This agrees with [v144](../../claims/Yin_C_G0917_v144.md#data) and [v150](../../claims/Yin_C_G0917_v150.md#data).
The exceptional primes of [v150](../../claims/Yin_C_G0917_v150.md#good) belong to its pairwise separation argument.
The hypotheses of v158 impose no such test, fixed bound on the number of deep labels or power saving on \(\mu\).

For \(G\ge1\), \(H=N=L/G\to\infty\), while for \(0<G<1\), \(H=L\) and \(\log N=\log L+\log(1/G)=o(L)\).
Thus \(\log N=o(H)\), \(\log Y=L+\log G=L+o(L)\) and \(Y/N\to\infty\).
In particular \(M=e^{o(L)}\) and every prime under consideration exceeds both \(M\) and \(D\) eventually.

Take \(K\) with \(\sum_{\ell\le x,\ \ell\ {\rm prime}}\log\ell\le Kx\) for large \(x\) from [v123](../../claims/Yin_C_G0917_v123.md#means).
Choosing \(0<\epsilon<\sigma/(2K)\) suffices.
With \(B_0=\lceil e^{4\sigma L}\rceil\), two of the \(B_0^m+1\) center tuples lie in the same box of side \(2\pi/B_0\).
Their positive index difference is independent of \(p_0\).
After multiplication by \(Q\),
\[
 \log q\le (4m+1/2)\sigma L+o(1)<L/4,\qquad
 |\phi_i|\le 2\pi e^{-7\sigma L/2}+c e^{-3L/4}/L\le e^{-3\sigma L}.
\]
Choosing an angular lift next to the center changes the integer in (5) by a multiple of \(q\), preserving membership in \(Q\mathbb Z\).
Uniqueness of the small representative gives opposite residuals under conjugation and zero for either real sign.
The comparison in lines 99–101 means \(|\phi_i-\phi_A|\le cqg/L\) for a label and its center, whence the pair bound \(2cqg/L\).
It requires no absolute bound \(cqg/L\) on \(|\phi_A|\).
The small differences agree as real numbers since they agree modulo \(2\pi\) and tend to zero.

Because \(n/d\) and \(p_0\) are integers, initial phases pair by conjugation even with arbitrary lifts.
For integral \(s\) the discarded angle \(2\pi ns l_i/d\) is a multiple of \(2\pi\).
Every squarefree \(d\le D\) divides \(Q\), and nonsquarefree terms vanish.
On the whole real interval \(qR/Y\le e^{(-3/4+h+o(1))L}=o(1)\), so \(w>0\), \(w/p_0=1+o(1)\) and (6) is smooth and real, including at the endpoints.

### Alignment and the full divisor sum

Fix any \(p_0\).
One of at most \(24^m\) boxes contains at least \(4c_0CN\) indexed tuples, counting repeats.
Subtracting its least index gives distinct differences and leaves at least \(3c_0CN-1\) in the prescribed band.
The angular error is at most \(\pi/12+2Cc\le5\pi/36<\pi/6\).
This uses the arc radius before powering and \(n\le CN\), even when \(M>CN\).

Write \(F(n)=\sum_{d\mid n}1/d\).
Counting multiples gives totals at most \(2M\) for \(F\) and \(M/D\) for its tail above \(D\).
The cuts \(F(n)\le8/c_0\) and tail at most \(D^{-1/2}\) therefore remove at most \(c_0M/4+M/\sqrt D\) indices.
A positive proportion remains even if \(D\ge M\).

For every prime shift in (3), \(p\nmid n\), so the divisors of \(pn\) are exactly \(e\) and \(pe\) for \(e\mid n\).
The modulus per occurrence and divisor \(d\) is at most \(2u_i e^{pn u_i/d}/d\) by integration.
Since \(png\le2CL\), all divisors on the omitted list cost at most \(2\mu_*e^{2CLu_*/g}(1+1/p)F(n)=o(1)\) by (2).
For the retained list, omitted divisors comprise \(e>D\) and **all** \(pe\), including \(p\) itself.
Their total is at most \(2M_0e^{2CL/D}(D^{-1/2}+F(n)/p)=o(1)\) since \(L/D\to1/\epsilon\).
This proves the uniform individual approximation, including \(u_*=0\) and the equality case \(u_i=u_*\) on the omitted side.

### The scale at every order in (7)

One may take \(C=100(m+1)/(c_0h)\), \(0<c\le\pi/(36C)\) and \(J=\lceil3C/\sigma\rceil\).
The maximum depth belongs to \(E\) even at \(u_*=\tau g\).
On \(E\), \(q\tau g\le|\lambda_i|\le e^{-2\sigma L}\) eventually, and at maximum depth \(|\lambda_i|\ge g\).
Thus the denominators defining \(B\) exceed \(\sigma\), and \(1\le B\le1/\sigma\).
Since \(t=(n/N)(p_0/Y)\in[c_0C,2C]\), (7) has length at least \(m+1\), minimum at least \(100/h\) and maximum below \(3C/\sigma\).
It contains \(m\) consecutive integers between 6 and \(J\).

For every such admissible \(k\), \(ta_i-k(\gamma_i-h/2)\le0\) throughout \(E\).
At a maximizer of \(B\) the expression equals \((tB-k)a_i/B\ge-\zeta k\).
Using \(1\le |E|\le M_0e^L/\tau\) yields
\[
 -0.51hkL\le\log U_{n,k}\le-0.50hkL+L+O_{m,M_0}(1).
\]
Adding \((k-1)\log n-\log p_0=-L+o(L)\) uniformly for \(k\le J\) gives lower bound \(-(0.51hk+1)L+o(L)\) and upper bound \(-0.50hkL+o(L)\).
As \(hk\ge100\), both margins in (8) hold before choosing the order.

### Derivatives throughout the real interval

For \(i\in E\) both signs give \(|z|=n|\lambda_i|/d\), so \(|z|R\le M e^{-(2\sigma-h)L}=o(1)\).
Differentiating \(1/w\) exactly \(j\) times produces \(j!(-q/w)^j/w\).
After extracting \((n|\lambda_i|)^k\), the absolute contributions with \(j\ge1\) in the product rule are bounded by
\[
 \sum_{j=1}^k\frac{k!}{(k-j)!}d^{-(k-j)}
       \left(\frac{q}{wn|\lambda_i|}\right)^j=O_m(1/L),
\]
since \(wnu_i\ge(1-o(1))c_0C\tau L\) and \(J\) is fixed.
This comparison works through \(j=k\) even for growing \(d\).
For \(d=1\) and positive sign the leading multiplier is \((n\lambda_i)^k\).
The factors \(e^{zs}=1+o(1)\) and \(p_0/w=1+o(1)\) give exactly the normalization \(n^{k-1}/p_0\) in (9) with an absolute error \(o(D_{n,k})\) after summation.
For the negative sign or \(d\ge2\) the exponential ratio to \(e^{np_0u_i}\) is at most \(e^{-np_0u_i/2+o(1)}\).
Even \(O(D)\) such terms cost \(o(D_{n,k})\) since \(np_0u_i\ge c_0 C\tau L\).
These estimates never divide by a possibly cancelling complex sum.

On \(\mathcal A\setminus E\), integrating the paired exponentials cancels the entire \(nw\) denominator and leaves the factor \(1/d\).
Inside the integral the rate is \(n(qv+\mathrm i\phi_i)/d\) with \(|v|\le u_i\).
Here \(nqRg=o(1)\), \(nwu_i/d\le\tau tL+o(1)\le\tau kL+o(1)\) and \(qu_i+|\phi_i|\le e^{-2\sigma L}\).
The length \(2u_i\) and \(\sum_{d\ge1}d^{-1-k}\le2\) bound the derivative total divided by \(D_{n,k}\) by
\[
 4M_0 n^k \exp\big(-(2\sigma-\tau-0.56h)kL+o(1)\big)=o(1).
\]
The coefficient \(2\sigma-\tau-0.56h=1.819\sigma\) is positive.
This covers arbitrarily small retained depths and arbitrarily many occurrences.
Thus (9) holds uniformly for all admissible orders, with \(S_{n,k}\) real by conjugation and \(|S_{n,k}|\le1\).

### Discrete variation and sector selection

The groups stay fixed as \(n\) varies.
In [v157 (2)](../../claims/Yin_C_G0917_v157.md#variance) take one unit weight per occurrence, depths \(a_i\in[\tau,1]\), sample times \(np_0g\) and spacing bound \(G\).
For the tilted mean \(A\), differentiation gives \(A'=V\) and \(V'=\sum p_i(a_i-A)^3\), as the centered first moment vanishes.
Thus \(|V'|\le V\) and \(e^t V(t)\) is nondecreasing, including for a constant depth.
On each right cell of length \(b=\min(1,G)\) the variance is at least its sampled value divided by \(e\).
The cells have disjoint interiors and the integral over their union is at most one by the range and monotonicity of \(A\).
The last cell is legitimate since the tilt exists for all real times.
As \(Mb\ge CH\), at most \(emM/(C\sqrt H)=o(M)\) indices fail the simultaneous cut.
There is no loss exponential in \(G\).

At each surviving \(n\), \(\Re w_A\ge T_A/2\ge |w_A|/2\) and \(|z_A|\ge\tau qg>0\).
The center comparison from (5) gives the displayed relative error in v158 and \(|\lambda_i/z_A|\le1+2/\tau\) eventually.
For every \(1\le k\le J\), the group error divided by \(T_A|z_A|^k\) is bounded by
\[
 \xi=J(1+2/\tau)^{J-1}\tau^{-1}(H^{-1/4}+c/L)=o(1)
\]
by factoring the difference of powers and taking the weighted mean absolute deviation.
This bounds both the complex error with the unit phases and the absolute-power error.
The tilt uses only \(e^{np_0u_i}\), so both nodes and coefficients stay fixed over the whole window.

I checked the compactness argument for [v157 (1)](../../claims/Yin_C_G0917_v157.md#powers) with arbitrary radius and weight ratios.
If the maximum normalized modulus in a window tends to zero, fix the window and label count \(r\le m\) on a subsequence and take the simultaneous limits there.
A label present at \(k\) has a positive limiting share of the total magnitude at \(k\).
Every label of asymptotically smaller radius has bounded magnitude relative to it at \(k\), hence negligible relative magnitude at \(k+1\).
Thus the highest present class at \(k\) is no higher than the lowest at \(k+1\).
With \(s\) classes there are at most \(s-1\) mixed orders and at most one contiguous block occupied solely by each class.
If no block has the length of its class or more, the window has at most \(s-1+\sum_j(r_j-1)=r-1<m\) orders.

In a qualifying block a reference label present once controls the entire class throughout, since radius ratios within it have finite positive limits and there are only finitely many orders.
The class share tends to one there, so all outside terms are negligible on that reference scale.
Within this class, dividing weights by the reference weight modulus and nodes by the reference radius gives finite limits with nonzero limiting bases.
After merging equal limiting bases, the coefficient at the reference base has real part at least \(1/2\) by the sector condition.
For distinct merged bases \(x_1,\ldots,x_d\) and first order \(K'\), the first \(d\) vanishing equations have determinant \(\prod_j x_j^{K'}\prod_{i<j}(x_j-x_i)\ne0\), forcing every coefficient to vanish.
This contradiction gives a constant \(0<\rho\le1\) depending only on \(m,1/2,J\), including for coincident nodes and a single group.

For the selected order, put \(W_k=\sum_A T_A|z_A|^k\).
The sector bound gives at least \(\rho W_k/2\) in modulus at **that order**.
Both the numerator error and \(|U_{n,k}-W_k|\) are at most \(\xi W_k\).
Hence \(|S_{n,k}|\ge(\rho/2-\xi)/(1+\xi)\ge c_1=\rho/4\) eventually.
Choosing one successful order for each \(n\) and then taking a largest class among at most \(J\) choices leaves at least \(c_0 CN/J\) indices eventually by the counts above.

### Signed bounds and scope

By (9) the derivative magnitudes on the full real interval are between \(c_1D_{n,k}/2\) and \(2D_{n,k}\).
The common order, common \(E\) and positive weights give for \(n<l\)
\[
 \frac{D_{n,k}}{D_{l,k}}\le(n/l)^{k-1}e^{-\tau p_0g(l-n)}
 \le e^{-\tau G(l-n)} .
\]
Take \(C_1\ge\max(1,\tau^{-1}\log(1+8/c_1))\).
Each greedy choice accounts for at most \(\lceil C_1\max(1,1/G)\rceil\) integers including itself.
Since \(N/\max(1,1/G)=H\), any fixed \(0<\kappa<c_0 C/(J(C_1+1))\) allows thinning to the exact floor in (3).
Also \(c_0CN\ge(c_0/2)M\) eventually.

For the last nonzero index \(l\), all earlier signed terms together have modulus at most \(2D_{l,k}\sum_{j\ge1}e^{-\tau C_1 j}\le c_1D_{l,k}/4\).
The triangle inequalities give the claimed bounds \(c_1D_{l,k}/4\) and \(3D_{l,k}\), also for singleton support.
Continuity therefore fixes the sign of each such real derivative sum on the interval.
Taking \(\lambda=D_{l,k}\) works simultaneously for every real shift since \(\log R=hL+o(1)\) and \(1/3<0.48<0.56<2/3\).
The comparison constants are uniform in the vector and multiplicities for fixed parameters.
The proof gives individual \(o(1)\) approximation at prime shifts and derivative control of signed sums of the smooth functions.
It asserts no summed approximation error, supply of further primes on each progression, estimate for growing \(m\), or resolution of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and dependency limits

I found the source evidence adequate for these uses.
For [Ked07, Spring 2007, Theorem 4, p. 3](../literature/Ked07/Yin_U001.md#siegel-walfisz) I used the recorded statement inspection and the original-source checks in R1720 and R1721.
Modulus and residue one with \(A=3\) and source parameter \(\epsilon=1\) give \(\pi(x)\ll x/\log x\) for large \(x\), hence the required logarithmic prime sum by multiplication by \(\log x\).
I accept this statement at that scope.
The rest of the counting theorem of v123 is unnecessary.

The box construction is simultaneous Dirichlet approximation, identified in [EPFL DISOPT, Lecture 10, p. 8](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) and checked in R1721.
In turns with parameter \(B_0\) and dimension \(r\le m\), the common denominator is at most \(B_0^r\) with residual at most \(1/B_0\).
The construction and the separate count of aligned differences are proved directly, as in [v124](../../claims/Yin_C_G0917_v124.md#shifts).
Its Taylor conclusion and grid restrictions are unused.
The [MV25 inspection](../literature/MV25/Yin_U001.md#mv25-u001) confirms the comparison in v157 with Theorem K.3 and Corollary K.4, printed p. 350.
Their largest-radius and partial-sum bound supplies no premise for the weighted estimate.
I used these existing source records without a fresh audit of the external proofs.
The cancellation estimate (3) of v157 and its differencing inputs are outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v158 statement](../../claims/Yin_C_G0917_v158.md#statement) | Entire assertion (1)–(4), all quantifiers, fixed parameters, every starting prime and uniformity. |
| [Finding](#finding) | [v158 data](../../claims/Yin_C_G0917_v158.md#data) | Exterior multiplicities, reflection, growth regimes, unpowered arcs, threshold and both conclusions. |
| [Finding](#finding) | [v158 step](../../claims/Yin_C_G0917_v158.md#step) | Prime product, common integer, lifts, residual comparisons, smooth real functions and prime shifts in (5)–(6). |
| [Finding](#finding) | [v158 band](../../claims/Yin_C_G0917_v158.md#band) | Alignment counts, reciprocal divisors, shallow mass and every omitted divisor of the full index in (3). |
| [Finding](#finding) | [v158 orders](../../claims/Yin_C_G0917_v158.md#orders) | Nonempty deep set, constants, interval, both bounds of (8) throughout (7) and multiplicity cost. |
| [Finding](#finding) | [v158 derivative](../../claims/Yin_C_G0917_v158.md#derivative) | All terms of (9), denominator derivatives, real shifts, both signs, all retained divisors and small depths. |
| [Finding](#finding) | [v158 groups](../../claims/Yin_C_G0917_v158.md#groups) | Discrete variation, relative errors for every fixed order, sector hypotheses, normalization and common order. |
| [Finding](#finding) | [v158 spacing](../../claims/Yin_C_G0917_v158.md#spacing) | Geometric comparison, exact cardinality, all signed vectors and scale with the floor in (4). |
| [Finding](#finding) | [v157 statement](../../claims/Yin_C_G0917_v157.md#statement) | Only (1) and (2), their hypotheses, order dependence and application to the groups in v158. |
| [Finding](#finding) | [v157 powers](../../claims/Yin_C_G0917_v157.md#powers) | Proof of (1), changing dominant classes, normalization at each order, collisions and sector constant. |
| [Finding](#finding) | [v157 variance](../../claims/Yin_C_G0917_v157.md#variance) | Proof of (2) and sampling at spacing at least \(G\) for each fixed group. |
| [Finding](#finding) | [v123 means](../../claims/Yin_C_G0917_v123.md#means) | Lines 127–130 only for the upper bound on the logarithm of the prime product. |
| [Finding](#finding) | [Ked07 statement](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for the prime count at modulus one, using existing statement inspection. |
| [Finding](#finding) | [v124 shifts](../../claims/Yin_C_G0917_v124.md#shifts) | Box method, lifts and conjugation comparison only. |
| [Finding](#finding) | [v124 alignment](../../claims/Yin_C_G0917_v124.md#interval) | Subtracting the least tuple index and transferring center errors only. |
| [Finding](#finding) | [v124 variation](../../claims/Yin_C_G0917_v124.md#variation) | Tilt differentiation compared with v157 only. |
| [Finding](#finding) | [v144 data](../../claims/Yin_C_G0917_v144.md#data) | Reflection and original minus reflected normalization only. |
| [Finding](#finding) | [v150 data](../../claims/Yin_C_G0917_v150.md#data) | Displacement definition and comparison of hypotheses only. |
| [Finding](#finding) | [v150 separation](../../claims/Yin_C_G0917_v150.md#good) | Earlier starting-prime exclusion for comparison only. |
| [Finding](#finding) | [EPF26 attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Simultaneous approximation in turns on slide 8, attribution only. |
| [Finding](#finding) | [MV25 comparison](../literature/MV25/Yin_U001.md#mv25-u001) | K.3 and K.4 scales in the v157 comparison only. |
