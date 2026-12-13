---
author: Yin
---

# Independent whole-proof review of shifted singular values and cyclic samples in C917 v169

## Finding

**I recommend acceptance of the mathematics of [C917 v169](../../claims/Yin_C_G0917_v169.md#statement) at its stated scope.**
I found no failed implication, circular dependence or unresolved mathematical premise in (1)–(17).
Equations (8), (12) and (13) serve as hypotheses in the indicated implications.
The two corrected tests exclude small exceptional sets on hypothetical shrinking families without (8).
The candidate leaves the required approximations open.
There is an attribution follow-up for (7) detailed below.

At 2026-12-13T13:16 UTC I completed this review for Sheng Yin, the record author, as a separate Codex reviewer outside proof development and repair.
I received the fixed input and review scope without proposer discussion, defense or a prior verdict on v169.
I checked the statement, proofs and dependency premises before consulting prior project findings.
I inspected all 524 lines of the 29,944-byte working candidate, SHA-256 `23BB865426D3F0F30915705F800BBA04A997334DD02C345BE0A78709F3E855F9`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the reviewed file independently of that base.
This finding makes no Claim or Task decision.

### Matrix hypotheses and orientations

The [v146 hypotheses](../../claims/Yin_C_G0917_v146.md#data) imply \(d\ge2\) even, since odd degree would force a common zero at \(-1\).
The unit constant terms give inverse Taylor matrices \(A,A^{-1}\) with diagonal one.
The nonconstant coefficients of \(R\) and \(R^{-1}\) are multiples of \(q\) since their differences from one are \((Q-P)/P\) and \((P-Q)/Q\).
Reciprocity identifies the coefficient at zero of order \(i+l+1\) with the coefficient at infinity of order \(-(i+l+1)\).
Partial fractions there give the sum of \(x^{i+l}P_{-\epsilon}(x)/P_\epsilon'(x)\) with a plus sign before division by \(q\).
Simplicity makes the Vandermonde matrix invertible and disjointness makes every residue nonzero.
In absolute value the two Vandermonde factors cancel the derivative product in the determinant, giving \(|\det H_\epsilon|=|\operatorname{Res}(P,Q)|/q^d=|\det K|\ge1\) by integrality, also for reducible inputs and \(q=1\).

For reversal \(J\), the lower left block of \(T_{2d}(R)\) is \(qH_+J\).
Inverting and using \(JA^{-1}J=A^{-t}\) yields \(H_-=-A^{-1}H_+A^{-t}\).
Thus the four products of [v168 (4)](../../claims/Yin_C_G0917_v168.md#tails) are
\[
 H_+=AK,\qquad H_-=-A^{-1}K^t,\qquad
 H_+^{-1}=K^{-1}A^{-1},\qquad H_-^{-1}=-(K^t)^{-1}A .
\]
The largest exterior norm over all orders including zero is \(\exp\Lambda\), by singular vector bases.
Transposition preserves the singular values and \(\Lambda(K^{-1})=\Lambda(K)-\log|\det K|\le\Lambda(K)\).
Putting \(e^{-b}\) with \(A^\rho\) and solving back with the inverse auxiliary factor bounds the absolute error in v168 (5) by \(\Lambda(K)\) for every \(b\).
The four respective comparison signs are \(+,-,-,+\).
In particular inversion changes \(\epsilon\) to \(-\epsilon\) while the threshold stays \(b\).
The identity of the two unshifted expansions of \(A^{\pm1}\) alone would not justify this step.

### Projection, damping and the constants in (1)–(5)

For each fixed pair, \(s>0\) and \(\rho=\pm1\), all damped reflected bases have modulus below one.
The logarithm of \(g\) with constant zero is analytic on a larger disk.
Hence \(L=\log|g|^2\) has mean zero and \(\widehat L(k)=-\rho e^{-sk}Z_k/k\) for \(k>0\).
The full Gram determinant of size \(d\) is \(D_{d-1}(e^L)\) up to transposition in Simon's convention.
Successive residuals are monic polynomials times \(g\).
Reversing and conjugating just the polynomial preserves its boundary modulus and gives a product with constant one, hence norm at least one.
The determinants increase weakly to the strong Szegő limit, giving (2) **before** projection, as in [C926 v12](../../claims/Yin_C_G0926_v12.md#analytic-factor).
Both \(L,e^L\) are continuous and the coefficient sum converges absolutely.
No limit with varying symbols is taken.

Projection gives \(W\succeq G>0\) and triangularity gives \(\det G=1\).
Inverting \(G^{-1/2}WG^{-1/2}\succeq I\) and conjugating back gives \(W^{-1}\preceq G^{-1}\).
Factoring out \(W,G\) and comparing the remaining determinants gives
\[
 1\le\frac{\det(I+xW)}{\det(I+xG)}\le\det W
 \qquad(0<x<\infty).
\]
This covers arbitrarily negative as well as positive \(b\) without commutation or an \(x\)-dependent loss.
For \(I+xW\) the weight is \(1+x|g|^2\).
Jensen's inequality for the squared norm of each monic residual adds \(2m(V)\ge0\) to the mean log weight in its lower bound, including boundary zeros.
The \(d\) residuals give the factor \(d/2\) after taking half the log determinant.
Since \(\log(\sqrt x\,|g|)=\rho u_s-b\), taking the positive part costs nothing in the lower estimate (4).
The projection cost is bounded by \(E_-(2s)/2\).

Each reflected factor has mean log modulus zero at both radii.
The squared distance identity gives \(v_D\ge-ds/2\) almost everywhere, so each signed positive part integrates to at most \(ds/2\).
Thus the one-sided loss on passing to \(\rho u_s\) is at most \(ds\) at **every** level, and the full \(L^1\) distance is at most \(2ds\).
Only the first cost is multiplied by \(d\) in (1).
Passing from \(\Gamma\) to \(\Lambda\) costs at most \(d\log(2)/2\) by the scalar inequality for \(\sqrt{1+y^2}/\max(1,y)\).
At order \(h\) the diagonal damping similarity has condition number \(e^{sh(d-h)}\), since the extreme index sums differ by \(h(d-h)\).
The common scalar contributes equally on both sides at that order.
Taking the maximum costs \(s\lfloor d^2/4\rfloor\).

The undamped scaled germ is \(e^{-b}(Q^\#/P^\#)^\rho=e^{-b}R^\rho(B_P/B_Q)^\rho\).
Each \(T_d(B_D)\) is contractive with determinant \(e^{-dm(D)}\), so its inverse costs \(dm(D)\) in expansion.
This proves the remaining \(dM\) allowance in the lower bound.
For the upper bound the log modulus of the reflected shifted germ is the Poisson extension of \(\rho u-b\).
The radial bound \(\sqrt r|1-w|\le |1-rw|\le2\) for \(|w|\le1\), \(1/2\le r<1\), supplies domination at boundary zeros and poles.
The [v86 multiplier](../../claims/Yin_C_G0917_v86.md#outer) with log modulus the negative Poisson extension of \((\rho u-b)_+\) makes both itself and its product with the germ contractions.
Its inverse pays \(dL_b(\rho u)\) by its constant term.
Restoring the inner factors costs at most \(dm(P_\rho)\le dM\), with \(P_+=P,\ P_-=Q\) as in v169.

Finally, right multiplication of the first \(d\) columns of \(T_{2d}(R^{-1})\) by \(A\) preserves volume and gives the stack of \(I,-qKJ\).
In [v147 (2)–(3)](../../claims/Yin_C_G0917_v147.md#statement) reflection at length \(2d\) costs \(2dM\), undoing damping of \(d\) columns costs \(sd^2\) and the one interval costs \(E_-(2s)/2\).
Here the undamped reflection factors \(D/D^\flat\) have constant one and norm bound \(e^{m(D)}\), so each multiplier and its inverse have expansion at most \(2dm(D)\).
Since \(q\ge1\), \(\Lambda(K)\le\Gamma(qK)\).
Combining the costs gives exactly \(B(s)\) for the first lower bound and at most
\[
 3dM+s(2d^2+\lfloor d^2/4\rfloor)+E_-(2s)+\tfrac d2\log2
\]
for the last absolute error in (1).
These are comparisons of sums with coefficient \(d\) on the probability mean.

### Residues and fractional deletion

The rows of \(V\) in (6) have squared norms at most \(\max(1,|x|)^{2(d-1)}\).
The diagonal Gram bound for \(I+VV^*\) gives the quoted \(\Lambda(V)\) estimate.
The partial fractions give \(V^tCV\) with ordinary transpose, and the two factors \(1/\sqrt d\) require \(d/q\) multiplying the residues in \(C\).
The determinant identity gives \(\log|\det V|=-D(P_\epsilon)/2\), allowing either sign.
In each direction of the comparison the shift stays with the middle matrix, with singular logarithms \(\kappa w_\epsilon-b\) after scaling \(C^\kappa\).
The factorization of the inverse reverses the outer factors and inverts them.
Thus the absolute cost is at most \(2\Lambda(V)+D(P_\epsilon)_+\).

For a simple list of length \(l\) the off-diagonal reflected distance at depth \(t\) is bounded below by \(e^{-t/2}|x-y|/(\max(1,|x|)\max(1,|y|))\).
This follows from the disk distance identity on the same side of the circle and equality before damping on opposite sides.
Ordered pairs contribute the full log discriminant with a minus sign, and each diagonal costs at most \(-\log(1-e^{-t})\).
At \(t=1/d,\ l=d\), using \(1-e^{-t}\ge te^{-t/2}\) gives
\[
 E_B(1/d)\le D(B)+2(d-1)m(B)+d/2\qquad (B=P,Q),
\]
with the signed discriminant difference of v169.
Using \(E_-\le2E_P+2E_Q\) at this depth and \(s=1/(2d)\) in (1), the right side of (6) can be taken to be \(5+9M+3(D(P)_++D(Q)_+)/d\).
No power relation, discriminant ordering or pairing of individual entries is required.

For (7) the removed mass is the supremum of \(\mathbb E[w y_+]\).
For \(b\ge0\), \(wy_+\le wb+(y-b)_+\), with equality for the upper level rule applied to \(y_+\).
For \(0<\theta<1\) the tail tends to zero and continuity along monotone level sets gives the two quantile inequalities, including when the infimum is zero.
An atom at the level is used in proportion \((\theta-\Pr(y_+>b))/\Pr(y_+=b)\) when its mass is positive.
A null level needs no division.
At \(\theta=1\) take \(b=0\), and at \(\theta=0\) the infimum is zero by integrability even without a finite minimizing level.
The retained sum uses the original denominator.
Each of \(L_0\) and the infimum changes by at most the uniform threshold error, giving a factor two simultaneously for all \(\theta\), also between different probability spaces.

### Prime powers, divergence and the sampling comparison

Take any shrinking sequence in v169, then any \(j=p^v\to\infty\), \(v\ge1\), \(a=j/p\), with one fixed bound \((j+a)\mu\le M_0<(\log2)/8\).
Neither \(p\to\infty\) nor \(a\to\infty\) is required.
Full power degree gives distinct conjugates paired by inversion, hence monic reciprocal minima with constant term one and measures \(a\mu,j\mu\).
Their largest moduli differ and irreducibility implies disjointness.
In [C911 v1 (3)](../../claims/Yin_C_G0911_v1.md#digits) the coefficient map for \(p\)-th powers has coordinates \(c_i^p+pG_i(c)\) with integral \(G_i\) by symmetry modulo \(p\).
It fixes integral inputs modulo \(p\) and raises congruence precision by one power of \(p\) from every positive precision.
Starting with the first congruence and iterating \(v-1\) times yields \(Q\equiv P\bmod j\), including \(v=1\) and \(p=2\).
A torsion conjugate would force the unit to be torsion, so all uncorrected samples are finite.

I checked the difference assertions of [v111 (2)–(3)](../../claims/Yin_C_G0917_v111.md#statement) for the actual uncorrected and corrected pairs.
The signed mean is \(\Delta=(j-a)\mu>0\), the absolute depth sum is \((j+a)\mu\), and each negative exterior occurrence has its \(p\)-th power in the positive list.
The torsion factors have zero depth.
In particular \(X-Y\ne0\) even if some correcting factors cancel.
Every failing subsequence has a further subsequence with \(p\to\infty\) or one fixed prime.
In the first case v111 takes \(b=j,\ \mathcal L=\{p\}\) in its own notation.
In the second \(b=a\to\infty,\ \mathcal L=\varnothing\), and the admissible correction products before taking the \(b\)-th powers are \(A_c^p B_c(z^p),B_c^p A_c(z^p)\).
Dividing the divergence by the fixed \(p\) gives the full normalization \(j\).

In both cases the integer list in v111 (7) comes from retaining the divisors prime to \(p\) in the trace difference, with \(j/b\) restoring integrality and the correction contributing its integral Euler exponents.
A surviving exterior pole forces infinitely many occupied indices.
At the \(r\)-th occupied index \(N\) the actual Euler support through \(N\) has at most \(2r\) entries.
Under a bounded difference cost divided by \(b\), [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) and [v26 (2)–(3)](../../claims/Yin_C_G0917_v26.md#reflection) give a rank-independent variation bound through \(2N\) eventually for each fixed \(r\).
The omitted harmonic cost is zero for the empty set and otherwise \(O(p^{-1/2}\sum_{i<N}|a_i|)\) in v111's list notation.
After earlier columns are removed, the pole-clearing factor in [v95 (4)](../../claims/Yin_C_G0917_v95.md#cutoff) has constant term one and the first remaining coefficient is \(a_N\).
Its bound by a constant times one plus the earlier absolute mass makes that mass bounded for each fixed rank under the contradiction hypothesis.
Thus the omitted cost tends to zero at each such rank.
The common bound in [v110 (2)](../../claims/Yin_C_G0917_v110.md#statement) can be fixed **before** choosing \(r\) above its mass bound and then taking \(b\) sufficiently large for that rank and \(2N-2AN/\log b\ge N\).
This checks the uniformity over changing corrections.
As \(m(X-Y)\le\log2+a\mu+\widetilde t\), it gives \(\widetilde t/j\to\infty\) uniformly, and \(t_R/j\to\infty\) with empty corrections, independently of (8).

At \(s=j/d\), (1) costs at most \(E/d+3j\) after division by \(d\), where \(E=E_-(2j/d)\), since \(3M_0+(\log2)/2+(9/4)j\le3j\).
Under (8) with fixed \(C\) this is at most \((C+3)j\).
For every \(n\ge c_0d/j\) prime to \(p\), fixed \(c_0>0\), [C147 v52 (2)](../../claims/Yin_C_G0147_v52.md#convex) with \(m=1\) applies to \(P,Q\).
The thresholded signed difference and absolute difference are convex with coordinate Lipschitz constants one.
The cost \(O(M+2d/n)=O_{c_0}(j)\) is uniform in \(b\), including negative levels.
The permutation \(\sigma\) gives \(jh_{j,n}=\sum_{l\ge0}p^{-l}\sigma^l u_n\).
The tail starting at \(l=1\) is \(jh_{j,n}-u_n\) and has mean absolute value at most \((2t_R-\Delta+O_{c_0}(j))/(p-1)\).
Since \(1/(p-1)\le2/p\), the Lipschitz bound and (7) give both lines of (9) in both formulations.
The bound \(D(P)_++D(Q)_+=O(dj)\) suffices for (8) by monotonicity from \(1/d\) and gives the residue variant by (6).

At \(\kappa=-1\), division of the retained positive log sum by \(d\) gives the trimmed mean for the inverse.
Both errors to the circle and the grid for sign \(-\epsilon\) are \(O(j)\), so the three smallness assertions are equivalent for the same \(\theta\to0\).
The untrimmed circle means are \(t_R,t_R-\Delta\).
For \(p\to\infty\) the second error in (9) is \(o(t_R)\), with no \(O(j)\) estimate implied by that bound alone.
With (8) and the additional \(L^2\) hypothesis the removed circle mass is at most \(\sqrt\theta\|u\|_2=o(t_R)\), which verifies both inverse asymptotics.

### Spectral alternative and sufficient tests

Drop (8) for (10)–(11).
The two Fourier signs of \(u_s\) give \(\sum_{k\ne0}|k||\widehat u_s(k)|^2=E/2\), since at \(k>0\) the coefficient is \(-e^{-sk}Z_k/(2k)\).
Writing \(t=t_R\), we have
\[
 2t-\Delta-2j\le\|u_s\|_1\le 2t+2j,\qquad
 \|u_s\|_1^2\le\|u_s\|_2^2\le\Delta^2+E/2.
\]
Thus \(E\ge(8-o(1))t^2\) and eventually \(r=\sqrt E/t\ge2,\ 2j\le t\).
For \(H=\lceil r\rceil\) the first \(2H+1\le(7/2)r\) coefficients cost at most \(9t^2\) each in the squared norm, and the rest cost at most \(E/(2H)\).
This gives \(\|u_s\|_2^2\le32t\sqrt E\).
Each removed circle mean costs at most \(2j+\sqrt{32\theta t\sqrt E}\) by \(w^2\le w\).
Adding the doubled threshold error gives the following explicit version of (10) eventually, simultaneously for all signs and all \(0\le\theta\le1\),
\[
 \left|\mathcal R_\theta(\ell(H_\epsilon^\kappa))-t\right|
 \le 2E/d+8j+\Delta+\sqrt{32\theta t\sqrt E}.
\]
Thus the absolute choice \(c_1=2^{-14}\) works in (11).
If \(E\le dt/16\), take \(\theta=c_1/r\).
The energy term is at most \(t/8\), and \(\sqrt{32c_1}<1/16\) leaves room for \(8j+\Delta=o(t)\) within another \(t/8\).
The retained mean is at least \(3t/4\).
A count at most \(\theta d\) above the strict threshold permits deleting all exceedances and filling out the weight, leaving at most \(t/2\).
This contradiction gives the claimed lower bound, including \(dt/\sqrt E\ge4\sqrt{dt}\).
The alternative holds at each sufficiently late input with one common constant, even if the energy branch changes along the sequence.

Under (8), \(E\le Cdj=o(dt)\) and the lower energy bound gives \(t\ll_C\sqrt{dj}\), whence \(j=o(d)\) by \(j/t\to0\).
The count is \(\gg_C t\sqrt{d/j}\).
For \(\theta=o(t/\sqrt{dj})\), (10) gives remaining mean \((1+o(1))t\).
For any deletion of \(o(t\sqrt{d/j})\) entries the retained sum lies between the optimally trimmed and untrimmed sums, and \(O(\sqrt{dj})\) entries are allowed because \(j/t\to0\).

For (12) one needs, for **every** shrinking family, a subsequence and admissible growing prime powers with (8) and the upper count on those same inputs.
The constants can be fixed along that subsequence and the minimizing signs can vary by input.
Eventually \(C_*j<t/2\) and the lower count divided by \(\sqrt{dj}\) is \(\gg_C t/j\to\infty\).
For (13) use the same quantifiers with \(n\asymp d/j,\ (n,p)=1\) and one sign per input.
The exceptional fraction \(O(n^{-1/2})=O(\sqrt{j/d})\) is \(o(t/\sqrt{dj})\), so (9)–(10) contradict the remaining mean at most \(C_*j\) for even one sign.

For the \(h_{j,n}\) alternative set \(y=jh_{j,n}\).
The two grid means \(L_0(\pm u_n)=t+O(j)\) imply \(\mathbb Ey=O(j)\) and
\(\mathbb E|y|\ge(2t-O(j))/(1+1/p)\ge4t/3-O(j)\).
Hence \(L_0(\rho y)\ge2t/3-O(j)\).
For every admissible \(w\), each \(\sigma^{-l}w\) has the same mean and range.
Positivity of the series gives
\[
 \mathbb E[w(\rho y)_+]\le(1-1/p)^{-1}
       \big(L_0(\rho u_n)-\mathcal R_\theta(\rho u_n)\big)=o(t)
\]
at the stated fraction, since the prefactor is at most two.
This verifies the assertion also for bounded \(p\), where the \(t/p\) error alone would be insufficient.

The [v148 reduction](../../claims/Yin_C_G0917_v148.md#criterion) supplies the required units if the unrestricted gap fails.
Remove scalar content and zero roots and take a positive-measure irreducible factor.
Below \(\log2\) both nonzero endpoint coefficients have modulus one by the root formula.
For a degree drop to \(L=\mathbb Q(\alpha^n)\) of relative index \(e>1\), the norm \(\gamma\) of the unit satisfies \(\gamma^n=\alpha^{ne}\).
The \(e\) extensions of each embedding of \(L\) give equal moduli of \(\alpha\), so \(m(\alpha)=[L:\mathbb Q(\gamma)]m(\gamma)\).
The degree strictly decreases and positive measure cannot increase.
Iterate to full degree at every positive power, then apply Smyth below the nonreciprocal gap.
Admissible growing powers alone are available, for example the largest dyadic \(j\) with \(3j\mu/2\le M_0\) for fixed \(0<M_0<(\log2)/8\).
This argument supplies none of the required simultaneous upper estimates.

### The corrected tests with and without a multiplicity bound

Keep the shrinking and power assumptions and any grids with \((n,p)=1\) and fixed comparison constants in \(n\asymp d/j\).
Neither corrected test assumes (8).
For fixed \(C_0,C_*>0\) the choices at each input range over both signs and all coprime constant-one integral cyclotomic products of total degree at most \(C_0n\), nonzero everywhere on \(\Omega_n\), including the empty products.
Order one is excluded.
For (14) first fix \(m_0\ge1\) bounding each multiplicity.
In the last section drop that bound and fix instead any \(0<\delta<1/2\).
Uniformity is over the stated choices at each input, with no uniform rate of divergence required over different shrinking families.

By [v167](../../claims/Yin_C_G0917_v167.md#correction), \(X=A_c^j B_c(z^p)^a Q\) and \(Y=B_c^j A_c(z^p)^a P\) have equal degrees \(d+j(\deg A_c+\deg B_c)=O(d)\) and measures \(j\mu,a\mu\) before cancellation.
Powering permutes the grid, so all four correcting factors are nonzero there.
The no-torsion hypothesis of C147 v52 (2) need not hold for \(X,Y\).
The [single-grid proof](../../claims/Yin_C_G0917_v167.md#grid) works because for each entry \(W\) the product of its sample moduli is a nonzero absolute integer resultant.
Over its reflected factors this bounds \(\sum_\beta\log^-|1-\beta^n|\) by \(\deg(W)\log2+nm(W)\).
In C147 v52 (1) the near-cell cost per factor is \(O((1+\log^-|1-\beta^n|)/n)\) after centering, and the far errors sum \(O(n^{-1}\sum_{l\ge1}l^{-2})\).
This controls both affine interpolation and centered averaging with multiplicities.
Convexity between endpoints and on centered cells gives the two directions for \((\rho(x-y)-b)_+\), each with error \(O(j)\) uniformly in \(b\).
The logarithms are integrable even at common zeros off the grid.

For a simple monic integral list the preceding distance estimate at \(t=2s\) gives the bound in lines 401–405 since \(|\operatorname{disc}|\ge1\) and \(1/(1-e^{-2s})\le1+1/(2s)\).
It applies to \(P,Q\) separately, giving \(E\ll d(\log(2n)+j)\).
Each nonempty squarefree layer consists of distinct cyclotomic factors of order greater than one, hence is monic reciprocal of measure zero with simple roots, including the possible linear factor \(1+z\).
At \(s=j/d\asymp1/n\) each layer costs \(O(n\log(2n))\).
Cauchy–Schwarz across at most \(2m_0\) signed layers gives the same order for \(E_U(2s)\) with the allowed dependence.
The full corrected lists can have both repetitions and common factors.
No simple-root estimate is used on them.

For \(V_k=S_k(B_c)-S_k(A_c)\), substitution of \(z^p\) inserts \(pV_k\) at \(pk\) and zero elsewhere, also when a conductor is divisible by \(p\).
The energy of this list is \(pE_U(2sp)\) because the denominator becomes \(pk\).
Combining \(Z,-jV\) and \(a\) times the substituted list by the three-term squared norm bound gives the first inequality of (15) for **all** multiplicities.
With the layer estimate, \(a^2p=j^2/p\) and monotonicity give its last bound.

The enlarged lists still give a damping cost \(O(j)\) in \(L^1\).
The circle argument of (10) uses this cost, \(\widetilde t/j\to\infty\), the two Fourier signs and the bounded constant coefficient.
Thus \(\widetilde E\ge(8-o(1))\widetilde t^2\) and the loss is \(O(j+\sqrt{\theta\widetilde t\sqrt{\widetilde E}})\).
Since \(\widetilde t/j\to\infty\), (15) forces \(n\to\infty\), already for \(U=1\).
At \(\theta=O(1/\sqrt{n\log(2n)})\) the loss is \(O(j+\sqrt{j\widetilde t})=o(\widetilde t)\).

For unbounded multiplicities, set \(H=n^2,\ T=\widetilde t/j\).
At depth \(1/H\) the simple lists alone give
\[
 \|b(u)/j\|_H^2\le eE_-(1/H)/j^2
 \ll (d\log(2H)+d^2/H)/j^2\ll n\log(2n).
\]
Here \(b(u)_k=Z_k/k\), whereas \(\|b(\widetilde u)/j\|_\infty\le 2(2\widetilde t-\Delta)/j\le4T\).
The sign convention \(U=B_c/A_c\) gives \(e_h=\sum_{h\mid m}\mu_{\rm M}(m/h)c_m\) with no scalar because all constants are one.
From \(m/\varphi(m)\le\tau_{\rm div}(m)\ll\sqrt m\) and \(\varphi(m)\le C_0n\) on the support, \(m=O(n^2)\).
Then \(\sum_{h\mid m}h\le m\tau_{\rm div}(m)\le\varphi(m)\tau_{\rm div}(m)^2\) and \(\sum_m\varphi(m)|c_m|\le C_0n\) give (17) by the divisor bound with arbitrarily small exponent.
This argument needs no claim that the support lies inside the prefix.

On that prefix \(J_*,K_*\) are inverse by the divisor sum of Möbius.
For either operator Cauchy–Schwarz costs at most \(\max_{k\le H}\tau_{\rm div}(k)\) in the squared norm, followed by \(\sum_{l\le H/i}1/l\) at coordinate \(i\) after writing \(k=il\).
The same harmonic bound controls \(K_*\) in supremum norm.
Dilation multiplies squared weighted norm by at most \(p\) and supremum norm by at most one, including when \(p>H\).
Thus \(D_p/p\) has both norms at most \(1/\sqrt2\), and the geometric series gives \((1-1/\sqrt2)^{-1}\) as a common bound for \(L\).
Here substitution acts on Fourier coefficients by \(D_p\) alone because the power sum factor \(p\) has already canceled against the frequency.
Applying \(K_*L\) to \(b(u)/j-b(\widetilde u)/j=(I-D_p/p)J_*e\) gives precisely \(e=x-y\) with \(\|x\|_H^2\le n^{1+o(1)}\) and \(\|y\|_\infty\ll T\log(2n)\).
Divisors of a prefix index stay in the prefix.
Taking the real part of its weighted pairing with \(e\) absorbs half the squared norm, leaving
\[
 \|e\|_H^2\le\|x\|_H^2+2\|y\|_\infty\sum_{h\le H}h|e_h|
 \le n^{1+o(1)}(1+T).
\]
The bound persists after \(J_*\), controlling the prefix of \(E_U(2s)\) since \(b(\log|U|)_k=V_k/k\).
Beyond \(H\) the degree bound \(|V_k|\le C_0n\) gives the stated geometric tail \(O(n e^{-c n})\) for some fixed \(c>0\).
Using only the first inequality of (15) now proves (16).
At \(\theta=O(n^{-1/2-\delta})\) the ratio \(\theta\sqrt{\widetilde E}/\widetilde t\) is \(O(n^{-\delta+o(1)}\sqrt{1+T}/T)=o(1)\).
For example, after fixing \(\delta\) use \(n^\delta\) for the subpower factor in (16), leaving \(n^{-\delta/2}\) in this ratio.
This argument gives no endpoint \(\delta=0\).

In either case (7) and the uniform single-grid estimate transfer the negligible loss and both means \(\widetilde t+O(j)\) to the grid.
With \(y=j(h_{j,n}-\log|U|)\) one has \(\widetilde u_n=(I-\sigma/p)y\).
The same positive series argument gives \(L_0(\rho y)\ge2\widetilde t/3-O(j)\) and loss \(o(\widetilde t)\) for both signs.
The count scales are \(\sqrt{n/\log(2n)}\) with bounded multiplicities and \(n^{1/2-\delta}\) with arbitrary multiplicities.
If the infimum of the count divided by its scale stayed bounded on a subsequence, one could choose signs and corrections there with bounded ratio and delete just the strict exceedances of \(C_*j\) by \(\rho y\).
The remaining mean would be at most \(C_*j\), a contradiction.
This proves divergence of the infimum in each case.
The exception counts in lines 55–56 describe what a sufficient upper estimate could tolerate.
Producing such an estimate for one sign along a subsequence of every shrinking family would prove the unrestricted gap, and the size of the exceptional values would be immaterial.

### Prior coverage, comparisons and source completeness

I checked the operative parts of v167 lines 12–102 and v168 lines 12–25 and 55–89 directly.
After forming my findings I compared [R1763](Yin_R_G1763_v1.md#finding) and [R1764](Yin_R_G1764_v1.md#finding), whose digests match the inspected candidates.
I rely only on the grid, resultant and shift arguments above.
The similarity, perturbation and example claims in those files do not enter.
The two project leads reported in the introduction are inspiration only.

I compared the following earlier findings at their actual bindings.

* [R1744](Yin_R_G1744_v1.md#finding), [R1745](Yin_R_G1745_v1.md#finding) and [R1746](Yin_R_G1746_v1.md#finding) cover the matrix, energy, residue and unit interfaces.
  The v147 and v148 proof texts through lines 281 and 266 match their reviewed digests.
  The added Cauchy attribution in v146 concerns a different inverse formula.
  I also compared [R1607](Yin_R_G1607_v1.md#finding), [R1622](Yin_R_G1622_v1.md#finding), [R1625](Yin_R_G1625_v1.md#finding), [R1626](Yin_R_G1626_v1.md#finding) and [R1642](Yin_R_G1642_v1.md#finding) for the residual, exterior, finite determinant, Poisson and distance arguments respectively.
* The v111 proof through line 283 has SHA-256 `9F207159C0D0FCF2885609EE69DA08D4621DBA2F8347F1A27D39F0EF7D2A56F1`.
  [R1693](Yin_R_G1693_v1.md#finding) covers both prime regimes and the corrections on an earlier byte image.
  Its qualification now in line 53 is justified by lines 242–257 as checked above.
  I used the underlying coverage of [R1543](Yin_R_G1543_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1648](Yin_R_G1648_v1.md#finding) and [R1692](Yin_R_G1692_v1.md#finding) for the radial, reflection, coefficient and single-measure inputs.
  The separate-measure conclusion of v110 and the finite trace cutoff of v111 are unnecessary.
* I checked the relevant bindings in [R1304](Yin_R_G1304_v1.md#finding) for both grid errors and [R1383](Yin_R_G1383_v1.md#finding) for binomial coordinates.
  The elementary divisor estimate, prefix inverse and dilation agree with the uses in [R1257](Yin_R_G1257_v1.md#finding), [R1636](Yin_R_G1636_v1.md#finding) and [R1705](Yin_R_G1705_v1.md#finding).
  Only the displayed operations and estimates verified above are needed.

The two zero-level comparisons in lines 52–53 are accurate.
In v147 the [v94 estimate](../../claims/Yin_C_G0917_v94.md#statement) with \(N=d/2,V=2d\) charges \(4+16V/N=68\) times the approximating height.
At least \(d/2\) residuals then give the coefficient \(d/136\) without energy loss, as checked in [R1647](Yin_R_G1647_v1.md#finding) and R1745.
In [v170 (1)](../../claims/Yin_C_G0917_v170.md#statement) the [v87 smooth determinant formula](../../claims/Yin_C_G0917_v87.md#smooth) with \(p=u=\log|f(e^{-r}z)|,\ q=0\) gives \(\mathcal D(F-u/2)-\mathcal D(u)/4\ge-E_-(2r)/8\), since \(\mathcal D(u)=E_-(2r)/2\).
Here \(F=\tfrac12\log(1+e^{2u})\) and the finite determinant error decreases to the pairing as in [R1628](Yin_R_G1628_v1.md#finding).
Exterior maximum modulus removes damping from the matrix and circle restoration costs at most \(dr+M\) in the mean.
Neither comparison is used to prove (1) of v169.

I accept the external mathematical inputs at statement and application depth.
[Den09, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) give the probability integral and centered root formula, removing initial monomials as needed.
[ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) supplies the disk kernel, mass and continuous reproduction.
[Bel17, pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) covers the cyclotomic factorization and degrees.
[Smy08, §5.1, (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) agrees with [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) for the descended nontorsion algebraic integer below the log of the real root greater than one of \(X^3-X-1\).
The square exterior product and diagonal Gram estimates have the KT18 Theorem 6.1 and Nay18 Theorem 1.1 locators in [v83](../../claims/Yin_C_G0917_v83.md#matrix-sums) and R1622.

I checked [Simon, Sim05b, arXiv:math/0402110v1, pp. 1–3, Theorem 1.1 (1.5)](https://arxiv.org/pdf/math/0402110#page=3) directly for (2).
For the lower determinant step of (4), the same paper gives the [Gram product, Theorem 2.1 (2.4)](https://arxiv.org/pdf/math/0402110#page=5) and [Proposition 4.2 (4.2)–(4.3)](https://arxiv.org/pdf/math/0402110#page=12) at \(n=d-1,\ w=1+x|g|^2\), with \(w,\log w\) integrable.
These latter locators identify the finite inequality also proved locally by the monic residual argument.

**Attribution follow-up for lines 183–193.**
The candidate proves (7) completely but omits the established identification of its minimization formula.
I checked R. Tyrrell Rockafellar and Stanislav Uryasev, [Conditional Value-at-Risk for General Loss Distributions](https://www.sciencedirect.com/science/article/pii/S0378426602002716), in the author PDF, [§2, Definition 3 (7)–(8)](https://sites.math.washington.edu/~rtr/papers/rtr187-CVaR2.pdf#page=6) and [§3, (27), Theorem 10 (28)–(30)](https://sites.math.washington.edu/~rtr/papers/rtr187-CVaR2.pdf#page=14).
Use the law of the integrable loss \(y_+\), one fixed decision and confidence \(1-\theta\) for \(0<\theta<1\).
Multiplying the source minimum by \(\theta\) gives the removed mass, including a split quantile atom.
Negative levels cannot improve it since there the scaled objective is \(L_0(y)-(1-\theta)b\).
The endpoints and the comparison of retained means are handled locally.
The responsible author should add this attribution and its bibliography entry, and can cite Simon's Proposition 4.2 for the finite lower bound.
These identifications concern attribution only and leave the mathematical verdict unchanged.
I did not re-audit entire external proofs, determine priority, perform proof-assistant verification or review completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v169 statement](../../claims/Yin_C_G0917_v169.md#statement) | Entire fixed candidate, hypotheses, conventions, comparisons (1)–(17), applications and limitations through line 524. |
| [Finding](#finding) | [v169 threshold](../../claims/Yin_C_G0917_v169.md#threshold) | Uniform real shifts, both signs, multiplicities, definition of the error and all three bounds of (1). |
| [Finding](#finding) | [v169 projection](../../claims/Yin_C_G0917_v169.md#projection) | Complete proof of (2)–(4), full Gram determinant, order, arbitrary scalar and monic residuals. |
| [Finding](#finding) | [v169 boundary](../../claims/Yin_C_G0917_v169.md#boundary) | Proof of (5) and completion of (1), one-sided costs, all exterior orders, both orientations and inverses. |
| [Finding](#finding) | [v169 residues](../../claims/Yin_C_G0917_v169.md#residues) | Full assertion and proof of (6), transpose, scaling, discriminant signs and smoothing depth. |
| [Finding](#finding) | [v169 trim](../../claims/Yin_C_G0917_v169.md#trim) | Definition and proof of (7), atoms, endpoints, original denominator and simultaneous transfer. |
| [Finding](#finding) | [v169 powers](../../claims/Yin_C_G0917_v169.md#powers) | Hypotheses, (8) as an assumption, proof of (9) in both forms, all allowed grids and residue alternative. |
| [Finding](#finding) | [v169 limit](../../claims/Yin_C_G0917_v169.md#limit) | Divergence, all three deletion conditions, growing primes and extra second-moment hypothesis. |
| [Finding](#finding) | [v169 rank](../../claims/Yin_C_G0917_v169.md#rank) | Whole proof of (10)–(11), energy constant, uniformity in deletion, strict counts and all consequences under (8). |
| [Finding](#finding) | [v169 criterion](../../claims/Yin_C_G0917_v169.md#criterion) | Conditional tests (12)–(13), same subsequence, varying signs, uncorrected inverse series and unrestricted reduction. |
| [Finding](#finding) | [v169 corrected](../../claims/Yin_C_G0917_v169.md#corrected) | Hypotheses and proof of (14)–(15), uniform infimum, linked correction, squarefree layers, both signs and sampling. |
| [Finding](#finding) | [v169 multiplicities](../../claims/Yin_C_G0917_v169.md#multiplicities) | Entire arbitrary-multiplicity version, (16)–(17), weighted prefix, tail, exponent loss and open existence question. |
| [Finding](#finding) | [v146 data](../../claims/Yin_C_G0917_v146.md#data) | Exact simple reciprocal integral pair, degree and modulus. |
| [Finding](#finding) | [v146 forms](../../claims/Yin_C_G0917_v146.md#forms) | Taylor and Hankel indices, signs, mixed matrix and normalization. |
| [Finding](#finding) | [v146 statement](../../claims/Yin_C_G0917_v146.md#statement) | Both single-list identities in (1), determinants, integrality and block relations in (2). |
| [Finding](#finding) | [v146 trace](../../claims/Yin_C_G0917_v146.md#trace) | Positive residue sign, divisibility and nonzero determinant. |
| [Finding](#finding) | [v146 mixed](../../claims/Yin_C_G0917_v146.md#mixed) | Reversal and lower left block of the inverse. |
| [Finding](#finding) | [v146 powers](../../claims/Yin_C_G0917_v146.md#powers) | Unrotated prime powers of full degree, disjointness and congruence. |
| [Finding](#finding) | [v147 data](../../claims/Yin_C_G0917_v147.md#data) | Graph and singular expansions, total measure and scalar loss. |
| [Finding](#finding) | [v147 energy](../../claims/Yin_C_G0917_v147.md#energy) | Reflected powers, logarithm and signed and individual energies. |
| [Finding](#finding) | [v147 statement](../../claims/Yin_C_G0917_v147.md#statement) | Mixed bound (2) and single interval of (3), with lower half of (1) for comparison. |
| [Finding](#finding) | [v147 lower](../../claims/Yin_C_G0917_v147.md#lower) | Coefficient 1/136 at zero for comparison only. |
| [Finding](#finding) | [v147 blocks](../../claims/Yin_C_G0917_v147.md#blocks) | Graph of the first block and determinant-preserving multiplication. |
| [Finding](#finding) | [v147 columns](../../claims/Yin_C_G0917_v147.md#columns) | Reflection, damping and one full Gram determinant at length twice the degree. |
| [Finding](#finding) | [v147 all](../../claims/Yin_C_G0917_v147.md#all) | Exterior similarity cost in both directions. |
| [Finding](#finding) | [v148 residues](../../claims/Yin_C_G0917_v148.md#residues) | Normalized row bound before (5) and simple-list estimate (6) for either polynomial. |
| [Finding](#finding) | [v148 criterion](../../claims/Yin_C_G0917_v148.md#criterion) | Unrestricted reduction and degree-preserving unit endpoint. |
| [Finding](#finding) | [v167 statement](../../claims/Yin_C_G0917_v167.md#statement) | Full power conventions and admissibility of a single grid. |
| [Finding](#finding) | [v167 correction](../../claims/Yin_C_G0917_v167.md#correction) | Definition of the inverse, integral products, orientation and degree budget. |
| [Finding](#finding) | [v167 grid](../../claims/Yin_C_G0917_v167.md#grid) | Inverse series, exact corrected entries, resultant and interpolation proof of (1) applied to shifted tests. |
| [Finding](#finding) | [v168 statement](../../claims/Yin_C_G0917_v168.md#statement) | General pair and matrix normalization only. |
| [Finding](#finding) | [v168 tails](../../claims/Yin_C_G0917_v168.md#tails) | Both signs in (3) and all products and shifts in (4)–(5). |
| [Finding](#finding) | [v170 statement](../../claims/Yin_C_G0917_v170.md#statement) | Comparison only with the zero-level lower bound of (1). |
| [Finding](#finding) | [v170 smooth](../../claims/Yin_C_G0917_v170.md#smooth) | Energy coefficient in the smooth determinant estimate and exterior maximum modulus only. |
| [Finding](#finding) | [v170 boundary](../../claims/Yin_C_G0917_v170.md#boundary) | Restoration costs for the zero-level comparison. |
| [Finding](#finding) | [v77 statement](../../claims/Yin_C_G0917_v77.md#statement) | Multiplication modulo the indicated length in orthonormal monomials. |
| [Finding](#finding) | [v77 corner](../../claims/Yin_C_G0917_v77.md#corner) | Weighted monic residual estimate, applied to the full Gram matrix. |
| [Finding](#finding) | [v83 matrix sums](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Positive order, augmented row bound, exterior norms and product inequality. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Inner factors, values at zero, boundary moduli and integrable singularities. |
| [Finding](#finding) | [v86 outer](../../claims/Yin_C_G0917_v86.md#outer) | Poisson extension, shifted multiplier and contraction estimate (9). |
| [Finding](#finding) | [v87 smooth](../../claims/Yin_C_G0917_v87.md#smooth) | Smooth finite determinant error and two-sided pairing for the comparison with v170. |
| [Finding](#finding) | [v94 statement](../../claims/Yin_C_G0917_v94.md#statement) | Two lengths in (2) for the comparison with v147. |
| [Finding](#finding) | [C926 v12 analytic factor](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Full Gram estimate in the proof of (8) for either damped analytic orientation. |
| [Finding](#finding) | [C926 v12 discriminant error](../../claims/Yin_C_G0926_v12.md#discriminant-error) | Signed total discriminant difference, positive part and ordered pairs. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Reflected list convention with all occurrences at positive depth. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Estimate (4) for a single simple list, including layers and reciprocal prefix depth. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Coefficient congruence (3) at the preceding prime power. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm relation, strict degree descent and all-power conclusion (17)–(19). |
| [Finding](#finding) | [v111 statement](../../claims/Yin_C_G0917_v111.md#statement) | Difference divergence in (2) and uniform infimum in (3) with the actual substitutions. |
| [Finding](#finding) | [v111 data](../../claims/Yin_C_G0917_v111.md#data) | Prime specialization of the two presentations and strict depth hypothesis. |
| [Finding](#finding) | [v111 identity](../../claims/Yin_C_G0917_v111.md#identity) | Integer list, signed depth, exterior pole and power matching in (7). |
| [Finding](#finding) | [v111 missing](../../claims/Yin_C_G0917_v111.md#missing) | First bound of (8) at fixed rank, including the empty prime set. |
| [Finding](#finding) | [v111 radial](../../claims/Yin_C_G0917_v111.md#radial) | Rank induction, order of constants, single-measure contradiction for the difference. |
| [Finding](#finding) | [v111 prime](../../claims/Yin_C_G0917_v111.md#prime) | Both prime regimes and passage from the auxiliary normalization to the full power. |
| [Finding](#finding) | [v110 statement](../../claims/Yin_C_G0917_v110.md#statement) | Single-measure estimate (2) at twice the occupied index. |
| [Finding](#finding) | [v110 powers](../../claims/Yin_C_G0917_v110.md#powers) | Prime budget and power correspondence of signed occurrences. |
| [Finding](#finding) | [v110 single](../../claims/Yin_C_G0917_v110.md#single) | Single-measure argument at the required scope with the stated prior coverage. |
| [Finding](#finding) | [v24 statement](../../claims/Yin_C_G0917_v24.md#statement) | Radial estimate (1) with integral exponents at the actual rank endpoint. |
| [Finding](#finding) | [v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | Coefficient bound (4) after deleting earlier columns in v111. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed reflected Fourier identity (2) with multiplicities and interpolation (3) in v111. |
| [Finding](#finding) | [C147 v52 interpolation](../../claims/Yin_C_G0147_v52.md#interpolation) | Both estimates in (1) for the selected grid, with possible zeros elsewhere. |
| [Finding](#finding) | [C147 v52 convex](../../claims/Yin_C_G0147_v52.md#convex) | Estimate (2) at order one for torsion-free entries and proof mechanism for the corrected pair. |
| [Finding](#finding) | [C147 v130 coordinates](../../claims/Yin_C_G0147_v130.md#coordinates) | Binomial conversion and positive Fourier identity (2) with either sign. |
| [Finding](#finding) | [C147 v7 sampling](../../claims/Yin_C_G0147_v7.md#sampling) | Elementary uniform divisor estimate for each fixed positive exponent. |
| [Finding](#finding) | [v88 notation](../../claims/Yin_C_G0917_v88.md#notation) | Inverse divisor operators on each finite prefix. |
| [Finding](#finding) | [v116 statement](../../claims/Yin_C_G0917_v116.md#statement) | Dilation by an arbitrary prime on positive indices only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic integral, natural logarithms and root formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, boundary zeros and initial monomial removal. |
| [Finding](#finding) | [ABR01 source note](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson kernel, mass and continuous reproduction. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive root sets, factorization, integrality and cyclotomic degrees. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Nonreciprocal gap (15) in total measure. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Primary statement for the descended unit and reciprocity convention. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted logarithmic gap and scope of the sufficient conditions only. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and reduction to a hypothetical shrinking family only. |
