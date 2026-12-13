---
author: Yin
---

# Independent review of sparse rational approximation on an integral Taylor prefix

<a id="finding"></a>
## Whole-proof finding on C0917 v97

**I recommend acceptance of [v97](../../claims/Yin_C_G0917_v97.md#statement), including (1)–(6), the dyadic consequence, the gap on the original polynomial interval and the progression example.**
I found no mathematical gap or unresolved necessary premise at this scope.
The polynomial gap uses only the first conclusion of v96 (3) for one polynomial with weight one and empty main lists.
I verified that implication through v95 independently of any verdict on the rest of v96.
The finding makes no adoption or Task decision.

At 2026-12-13T04:54 UTC I reached this finding as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in development or repair and received the fixed input and scope without proposer discussion, defense or an earlier verdict on v97.
I read the claim and the necessary mathematical passages and formed my findings before consulting prior project reviews.
The existing v40 decision was visible after its argument.
I compared the prior evidence below at its actual scopes.
I established the required v96 implication before seeing its separate review.
The object is all 211 lines of `mathematics/claims/Yin_C_G0917_v97.md`, 12,105 bytes, SHA-256 `CD780B4D4E0EEE01911297DE1F6A53A8114D38ED32A9158514C32410DD5EEEE8`.

### Normalization and first discrepancy (lines 10–26 and 54–111)

Use probability arclength, natural logarithms and the total log measure, without division by degree.
Write \(u=b^{-1}\log|X/Y|\), so \(T=\|u\|_1\) and \(\int u=(m(X)-m(Y))/b\).
For a constant-one polynomial the sum of \(\log^+|\gamma|\) over all its bases is its measure.
Thus \(M\ge0\), including when a common factor occurs on both lists.
Circle zeros give integrable logarithms and values on the finite exceptional set are immaterial.
All formal logarithmic derivatives involving \(G\) require only germs at zero.

For \(|\gamma|>1\), the pole of \(D_\gamma\) is outside the closed disk and
\(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\) on the circle.
Each product has constant one and the three stated boundary moduli follow.
With the positive normalization of [v86](../../claims/Yin_C_G0917_v86.md#reflection),
\(X=e^{-m(X)}D_X X^\#\) and likewise for \(Y\).
Hence
\[
 D\,\partial\log G
 = b^{-1}(D_Y\partial D_X-D_X\partial D_Y)+D\,\partial\log O .
\]
For \(x_j=[z^j]D_X,\ y_j=[z^j]D_Y\), the first term at \(k\) is \(\sum_{j=0}^k(2j-k)x_j y_{k-j}/b\).
Its modulus is at most \(k e^M/b\) since the two full quadratic norms are the two boundary moduli.
This uses the calculation of [v5](../../claims/Yin_C_G0917_v5.md#coefficient) directly and requires no matching or equality of degrees.

The real part of the analytic logarithm of \(O\) is the Poisson extension of \(u\).
At a unit base the inequality \(\sqrt{s}|1-\gamma z|\le |1-s\gamma z|\le2\) for \(1/2\le s<1\) on the circle gives dominated convergence of the logarithms in \(L^1\).
Thus the positive analytic coefficients are \(2\widehat u(n)\), with \(\widehat u(n)=\int z^{-n}u\,d\nu\).
Writing \(d_j=[z^j]D\) gives
\[
 \frac{[z^k](D\,\partial\log O)}{k}
 =2\sum_{j=0}^{k-1}(1-j/k)d_j\widehat u(k-j)
 =2\int z^{-k}u(z)\sum_{j=0}^{k-1}(1-j/k)d_j z^j\,d\nu(z).
\]
The inner polynomial is the convolution of \(D\) with \(k^{-1}|1+z+\cdots+z^{k-1}|^2\).
Expansion gives mass one and weights \(1-|j|/k\) for \(|j|<k\), zero elsewhere.
Positivity gives supremum at most \(e^M\), including \(k=1\).
This gives the \(2k e^M T\) term of (4), and the constant is zero.
In particular no boundary value of a differentiated singular logarithm is being integrated.

Divide both entries by \(z^s\), where \(s\) is the smaller order at zero with the zero polynomial assigned order \(+\infty\).
The discrepancy coefficient is unchanged, its new index is \(j=n-s\), and the lengths are unchanged.
If \(j=0\), then \(|a|=|B(0)-A(0)|\le\ell(A)+\ell(B)\) and the latter is at least one.
This includes the one-zero-entry cases.
If \(j>0\), one constant survives and the two must agree at an integer \(q\ne0\).
The leading term of \(\partial\log(GB/A)\) is \(ja z^j/q\).
Multiplication by \(DAB\) contributes \(q^2\) at zero, giving \(jqa\), with the sign for \(GB-A\).
In the product rule the first term costs at most \(j e^M(1/b+2T)\ell(A)\ell(B)\).
In the second, a pair of monomials of orders \(s_1,s_2\) has weight \(s_2-s_1\) and can occur only for \(s_1+s_2\le j\).
Since \(|d_l|\le e^M\), the second cost is at most \(j e^M\ell(A)\ell(B)\).
Dividing by \(j|q|\) gives at most \(2 e^M(1+T)\ell(A)\ell(B)\), sufficient for (3).
Only integrality of the pair was used here.

### Complex spans, truncation and the integer prefix (lines 113–160)

The coefficient at \(n\) of \(GB-A\) is a complex linear functional of the pair.
At a nonterminal step take the smallest \(n<N\) where one current basis vector has nonzero value.
All lower functionals vanish on the entire current space, so every nonzero \(a_i\) is a first discrepancy.
It uses only \([z^j]G\) for \(0\le j\le n\), hence is integral.
A pair agreeing to higher order has \(a_i=0\) and also satisfies the required bound on this pivot value.

For pivot \(l\), the nonpivot coordinates of the proposed vectors in the old basis form \(a_l I\).
They are independent over \(\mathbb C\), lie in the kernel and have its dimension.
There is no need to generate the full lattice of integer solutions.
The given complex solution survives every step, so dimension cannot reach zero.
When the functionals all vanish, evaluation of the second constant cannot vanish on every remaining basis vector.
This supplies an integer solution even if the original solution involved arbitrary complex scalars.
The argument includes an initially terminal space and dimension one.

Put \(K=2e^M(1+T)\ge2\).
The triangle inequality and (3) give \(L_{j+1}=K L_j^3\) as an upper bound, since either summand costs at most \(K L_j^3/2\).
Thus \(\log L_j=3^j\log L+(3^j-1)\log K/2\).
Monotonicity and at most \(r-1\) steps prove (5).

Projection to degrees \(0,\ldots,N-1\) in both coordinates is linear and preserves both the congruence and the constants.
Its image has dimension \(1\le r'\le r\) and a basis chosen among the projected integer generators, with lengths at most \(L\).
This handles arbitrary dependencies created by truncation, including zero images.
The image solution need not lift with the same length.
For (1) use the coordinate pairs on the two truncated supports, counting a shared exponent once in each coordinate.
These are independent with \(L=1\).
The constants coincide and are nonzero, so support size below two is impossible.
A finite minimum exists since the Taylor polynomial with denominator one always works.

For the resulting integer pair divide by its common constant \(q\ne0\).
The normalized entries \(A,B\) have constant one and agree in the sense \(G\equiv A/B\bmod z^N\) since \(B\) is a unit at zero.
Their total degree \(W\le2(N-1)\) and
\[
 0\le\max(m(A),m(B))\le h=\int\log\max(|A|,|B|)\,d\nu
 \le\log\big((\ell(A')+\ell(B'))/|q|\big)
 \le\log(\ell(A')+\ell(B')) .
\]
The estimate allows shared zeros and \(N=1\).
The comparison with [v94's bounded integer presentations](../../claims/Yin_C_G0917_v94.md#short) is accurate.
Its entropy argument is unnecessary for (5) or (6).

### The finite height comparison and its arithmetic input (lines 158–179)

I checked [v94 (2)](../../claims/Yin_C_G0917_v94.md#statement) for the normalized pair, including its derivation.
In the notation of that proof the discrepancy \(Z=GB/A\) has weights \(1/b,-1/b,-1,1\) on \(X,Y,A,B\).
Its Euler logarithmic derivative \(R\) vanishes through order \(N-1\), possibly identically.
The distinct interior depths cost at most \(M+m(A)+m(B)\), while the sum of absolute weights over occurrences is \(V+W\).
For \(R/N\) the constant and four signed radial groups of [v79](../../claims/Yin_C_G0917_v79.md#actual) have nonnegative-real-part representatives whose constants sum to at most \((V+W)/N\).
The squared maximum with one is bounded by the product of \(|1+\sqrt5 Z_l|^2\) over the five representatives.
Jensen and concavity give the log integral bound \(5\log(1+(V+W)/(\sqrt5 N))\).
Thus \(U(0)\le U_*:=1+M+2h+5\log(1+(V+W)/N)\).

One disk factor per distinct interior point clears the simple poles of \(R/(Nz^N)\).
Poisson majorization of the resulting rational logarithm gives \(|R|\le N\exp(U-Ns)\) with \(s=\log(1/|z|)\).
The zero derivative case is immediate.
In the compact band \(1/4\le U/(Ns)\le1/2\) away from the singularities, a critical point of value \(v\) is isolated by the first nonzero harmonic term of \(U-vNs\).
That function is nonconstant by its singularity at zero.
Division by \(Ns\) preserves the nonzero leading gradient off the critical point locally.
A regular level \(\tau\) in the open band therefore gives the stated smooth component, including any holes.
For \(g=s-U/(\tau N)\), the small excised circle contributes \(-2\pi v(0)\) in Green's identity with test function \(v\).
The outer normal on every original boundary component gives the positive probability \(-\partial_{\mathbf n}g\,d\ell/(2\pi)\), reproducing harmonic functions.
Its mean of \(s\) is \(U(0)/(\tau N)\le4U_*/N\).
The real log of the discrepancy is single-valued with gradient modulus \(|R/z|\).
Testing its square and using \(g\le s,\ |R|\le N e^{-Ns/2}\) bounds the second moment by \(2N^2\int_0^1 r^{N-1}\log(1/r)\,dr=2\).

Restoring reflected factors costs \(M/b+m(A)+m(B)\) in the first absolute moment.
Indeed the original log of each interior factor differs from the reflected one by minus its Green function, whose mean is its depth.
The Poisson majorant for the reflected approximant contributes \(2h-m(A)-m(B)\).
Thus the mean of \(|\log|O||\) is at most \(\sqrt2+M/b+2h\).
Reversing each block of the last row of \([I\ T_j(O)]\) modulo earlier rows gives exactly the vectors \((D,T_j(O)D)\) with \(D(0)=1\).
Complex duality gives the same distance by restriction to the common kernel, also when \(j=1\).
On a test pair \(P,Q\) of combined squared norm at most one the quotient \(C_0=(P+OQ)/z^{j-1}\) is holomorphic by that kernel condition.
The regularization \(\tfrac12\log(|C_0|^2+\epsilon)\) has nonnegative Laplacian.
After extracting the two exponential factors from \(s\) and \(|\log|O||\), the remaining mean is at most \(\tfrac12\log(2+\epsilon)\) by Poisson majorization of the polynomial squares and concavity.
The scalar limit gives
\[
 \log\rho_j(O)\le \tfrac12\log2+\sqrt2+M/b+2h+4(j-1)U_*/N.
\]

To obtain a lower bound write \(X=H P,\ Y=H Q\) with a primitive common divisor removed and each constant one.
Integral factorization gives coprime integral \(P,Q\) with no common complex root.
Reflection is multiplicative, so cancellation leaves \(O,u,t=\int u_+\,d\nu\) unchanged.
Use [v87 (4)](../../claims/Yin_C_G0917_v87.md#energy) at both weights \(1/b\), reduced degree \(V'\le V\) and \(j=\max(1,\lceil V\rceil)\).
I checked the determinant estimate behind this step.

* At fixed positive radial smoothing, the analytic multipliers \(A_0,B_0=O_s A_0\) of v87 have squared boundary moduli summing to one and analytic inverses.
  The row times its adjoint is an invertible positive contraction whose size-\(j\) compression has determinant \(e^{-2j(\bar F_s-\bar q_s)}J_j(O_s)^2\).
  The successive determinant ratios are Schur complements in \((0,1]\).
  The identity \(A_0/B_0+\overline{B_0/A_0}=1/(\bar A_0 B_0)\) gives the full operator factorization in the stated order.
  In v87 notation the missing negative modes give \((LM-ML)_{ij}=\sum_{l\ge1}\beta_{i+l}\overline{\alpha_{j+l}}\).
  Thus the trace is \(\sum_{k>0}k\beta_k\overline{\alpha_k}\), with the plus sign coming from \(M=-T(\alpha)^*\).
  Exponential decay in the sum of the two indices gives uniform convergence in absolute entry sum for the compressions of the path derivative and the path minus identity.
  The path has uniformly bounded inverses, so the compressions extended by identity are eventually invertible with uniformly convergent inverses in operator norm.
  This justifies integration of the real log determinant derivative.
  The real part gives twice the two-sided energy pairing, and taking half the log determinant leaves that pairing as a lower bound at every finite length.
* For the smoothed logarithms the two dampings give \(e^{-2s}\) in each cross factor.
  Squaring gives \(|1-rz|\ge\sqrt r|1-z|\) for \(|z|\le1,\ 0<r\le1\).
  On the same side of the circle the reflected comparison uses \(|1-u\bar v|\ge|u-v|\), and on opposite sides the undamped normalized distance is exact.
  Thus evaluation loses at most \(s\) per pair of bases beyond the normalization by their moduli.
  In v87 (10)–(11) the \(V_P\bar q\) term cancels and the loss \(sV_PV_Q/2\) tends to zero for the fixed input.
  Coprimality ensures uniform convergence of the log Euclidean norm on the circle and the energy is lower semicontinuous by finite subsums.
  The remaining arithmetic term is \(\log|\operatorname{Res}(P,Q)|/(2b^2)\ge0\) by the actual-degree integral Sylvester determinant, including constant entries.
  Reverse column distances multiply to \(J_j\), and truncation makes the minima nondecreasing.

Consequently, with \(\theta=V'/(2j)\le1/2\),
\[
  \log\rho_j(O)\ge j^{-1}\log J_j(O)
  \ge (1-\theta)t-\theta m(Q)/b
  \ge t/2-m(Y)/(2b).
\]
The denominator loss is retained.
Doubling the upper bound and using \(j-1\le V\) and \(m(Y)\le M\) gives precisely the asserted upper estimate for \(t\) in v94 (2).
For \(V=0\) the constant entries give \(T=0\).
No resultant of the approximant, integrality of the reflected root or global integrality of \(G\) is required.

Two boundary checks distinguish the hypotheses.
For \(X=1-z^N,\ Y=1,\ b=2\), the prefix is integral and the next coefficient is \(-1/2\).
For \(X=1-z^N,\ Y=1-z^N/2,\ b=1\), the same prefix occurs but the absolute resultant is \(2^{-N}\) by evaluation at the \(N\)-th roots of unity.
The latter pair falls outside (1) and shows why a prefix cannot certify the resultant sign.

### Closing the estimate

Since \(T=2t-\int u\), the hypotheses \(M\le C,\ V/N\le C\) give \(T\le a_C+d_C h\) with, for example,
\[
 a_C=2\log2+4\sqrt2+7C+16C(1+C+5\log(C+3)),\qquad
 d_C=8+32C .
\]
Indeed \(W/N\le2\) and \(|\int u|\le M/b\).
By (5) one may bound \(h\) by \(3^{r-1}(\log L+(\log2+C+\log(1+T))/2)\).
Thus \(C_1=1+a_C+d_C(1+C+\log 2)\) suffices in line 170.
With \(x=(1+T)/(C_1 3^r)>0\) the right side after division is \(1+\log L+\log C_1+r\log3+\log x\).
The maximum of \(\log x-x/2\) is \(\log2-1<0\), so line 174 follows.
Since \(r\ge1\), this proves (6) with a constant depending only on \(C\), and (1) with \(L=1\).
The estimate does not bound the coefficient ratios of the initially given complex pair.

### The unrotated conclusion (lines 34–35 and 184–188)

Pointwise \(|X-Y|\le2|Y|\max(1,|X/Y|)\) almost everywhere.
Hence \(m(X-Y)\le\log2+m(Y)+bt\le\log2+m(Y)+bT\).
Under [v41](../../claims/Yin_C_G0917_v41.md#statement), \(b\to\infty\), \(M\le M_0<(\log2)/8\), the **whole** constant-one root is integral, the quotient has a surviving nontorsion divisor, and every negative exterior occurrence before cancellation has its common \(p\)-th power among the positive occurrences.
This last condition allows coincidences and varying \(p\ge2\).
The divergence in v41 (2) forces \(T\to\infty\), so with \(V=O(N)\) even a bounded-support subsequence is impossible.
The same reasoning in (6) excludes bounded dimension with bounded generator lengths.

I checked the passage to that divergence in v41, retaining [R1563](Yin_R_G1563_v1.md#finding) for its upstream results at the recorded scopes.

* Failure gives a subsequence with \(m(X-Y)\le C_0 b\).
  Successive [Euler division](../../claims/Yin_C_G0917_v22.md#euler) gives integral \(e_n\) at every order and exponents \(be_n\) for the quotient.
  A finite list would give a rational identity with only torsion support.
  At the \(k\)-th occupied order \(n_k\), [v24 (1)](../../claims/Yin_C_G0917_v24.md#statement) bounds the radial height divided by \(b\) by \(O(C_0+(1+M_0)(1+k)^2/b)\).
  The charge at the first discrepancy uses its nonzero integer coefficient.
  Thus at fixed rank one eventual cost suffices independently of rank.
  In [v28](../../claims/Yin_C_G0917_v28.md#reflection) the condition \(k\le b/\log(2+\log(2+b))\) holds eventually.
  The [v27 (4)](../../claims/Yin_C_G0917_v27.md#statement) height also suffices there.
  The [moving-radius correction](../../claims/Yin_C_G0917_v26.md#reflection) has total integration length at most \(2M\), and its positive exponents are at most \(1/n_k\), so the cutoff through \(2n_k\) costs a bounded factor.
  The [finite list bound](../../claims/Yin_C_G0147_v213.md#statement) applies with weights of modulus \(1/b\) and unweighted depth \(M\).
  Only bounded mass at the fixed rank and one real even measure through twice the endpoint are required.
* In [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) the retained product itself qualifies with \(\Lambda=e^{M_0}\).
  The low cutoff uses a fixed-rank quadratic bound only on the vanishing exceptional set.
  This gives the common first-quarter bound by v25 (7).
  After removing those columns only harmonics one through three remain through \(n_k\).
  The Fejér squared error is at most \(e^{2M_0}J/(d+1)\) for \(J\) retained labels since \(\sum j|D_j|^2=e^{2M_S}J\).
  Choosing the tolerance of v25 (9) first and \(d=C_kJ\) second gives a common deletion \(k_0\).
  At \(n=n_{k_0+1}\) the retained count is positive, so \(D=n/\log b\ge1/(10M_0)>1\), allowing a positive strict upper bound \(M_0\).
  Since \(J\le10M_0 n_k/\log b\), (18) yields \(0\le n_k-n\le C'_k D\) eventually for each fixed \(k>k_0\).
* With \(h_0=\lfloor\sqrt{nD}\rfloor\), one has \(h_0/D\to\infty\), \(h_0/n\to0\).
  After deleting the earlier columns, the residual through \(n+h_0-1<2n\) starts at \(n\) with no higher harmonics.
  At cutoff \(\alpha\log b\), \(0<\alpha<1\), the omitted terms cost at most \(2M_0 b^{\alpha(1+h_0/n)-1}=o(1)\) by the two Poisson modulations.
  In [v41 (8)](../../claims/Yin_C_G0917_v41.md#witness) the negative log derivative adds the exterior correction with the required sign.
  Division by \(z^n\) yields coefficients \((1+j/n)e_{n+j}\) for \(0\le j<h_0\).
  The kernel for \(t_+\eta(t)\) is bounded in \(L^1\) by two differences.
  The real Blaschke denominator clears the poles, has at most \(M_0D/\alpha\) factors and constant of modulus at least \(e^{-M_0}\).
  Each log derivative costs one in boundary norm before the factor \(1/(bn)\), and the actual pole depth is at most \(M_0\).
* Subtracting the interpolant from the harmonic columns gives bounded interpolation of the exterior list through \(n\).
  The [v34 arc estimate](../../claims/Yin_C_G0917_v34.md#statement) counts signed occurrences, even at collisions.
  On a selected contour the signed count is integral and bounded by \(O(y^2e^{-\beta y/2})<1\) for \(y=nu_j\ge(1+\varepsilon)\log b\), \(\beta=\varepsilon/(1+\varepsilon)\), outside the stated maximal exceptions.
  Powering the balancing negative occurrence increases depth by at least \(3/2\).
  The summable relative radius errors keep the aperture bounded and multiplication by \(p^k\) preserves length, giving the \(O(1/L)\) exceptional bound at threshold \(L\) for fixed cost.
  For \(1\le R=o(D)\) take \(L=v_- n/R\) on a rectangle with real parts in \([v_-,v_+]\subset(0,\infty)\).
  Then \(L/\log b\to\infty\) on every such subsequence.
  At \(R=D\) the same argument works for \(v_->1\).
  For \(v_+<1\) use replacement witnesses with \(v_+<\alpha<1\), keeping the Taylor data and lengths fixed.
* These are exactly the hypotheses of [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement), including a nonzero initial coefficient.
  Its first-disagreement argument uses v39 only through the preceding order since \(\partial Q\) has zero constant.
  In regularized binomial division first choose the radius parameter close enough to one for a uniformly small return cost, then let the index grow to make the derivative error small at that fixed parameter.
  The resulting single short presentation agrees past every fixed multiple of \(D\).
  In the limiting coprime pair the zero face of the denominator divides a finite product of binomials by [v39 (6)](../../claims/Yin_C_G0917_v39.md#zero-face).
  With that face of measure zero, [v37](../../claims/Yin_C_G0917_v37.md#statement) gives the line restriction, measure strictly below \((\log2)/8\) and finite boundary integral.
  These meet [v36 assertion 2](../../claims/Yin_C_G0917_v36.md#statement), giving denominator \(\pm1\).
  The numerator length bound \(2(1+H)e^{26H}\) uses the original \(H^1\) bound \(H\) and the integer-frequency inequality with weights \(1/(j+1)\).
  Indeed each coefficient has modulus at most \(H\), and for \(s\) surviving terms one has \(\log((s+2)/2)\le26H\) by the harmonic sum.
  This bound \(L_*\) is independent of the multiple.
  Fix \(k>k_0+L_*\) first, then a multiple larger than \(C'_k\).
  The corresponding interval contains at least \(k-k_0\) nonzero integers, contradicting v40 (4).
  No limit with growing rank is needed.

For shrinking nontorsion unit minima of degree \(d\) and measure \(\mu\), let \(b=2^k\) be the first dyadic crossing of \(0<u_0<(\log2)/48\).
Eventually \(k\ge1,\ u_0\le b\mu<2u_0,\ b\to\infty\).
Full multiplicities give integral \(F_{2b},F_b\) of degree \(d\) with measures \(2b\mu,b\mu\), hence \(M<6u_0<(\log2)/8\).
The means differ, which excludes total cancellation of the nontorsion part, and squaring supplies the required positive occurrence for each negative one.

For [v25 (16)](../../claims/Yin_C_G0917_v25.md#mixed) the companion matrix congruence applies with exponent parameter \(k+1\) and reversed coefficients.
Indeed the traces on each integral exterior power count closed walks after nonnegative reduction modulo \(2^{k+1}\).
Apart from doubled walks, the rotation orbits have full size \(2^{k+1}\).
Thus \(F_{2b}/F_b\equiv1\bmod 2^{k+1}\), also in this inverse orientation since both constants are one.
The binomial coefficient multiplied by \(2^{(k+1)l}\) in the \(b\)-th root has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\).
At odd primes the coefficient recursion divides by a unit.
This proves integrality at every order.
No degree preservation of the powered minima is required.
Before corrections \(V=2d/b\), so \(\lceil cd/b\rceil\) gives \(V/N\le 2/c\) for each fixed \(c>0\).
The test is on the unrotated \(G\) itself.
Unrestricted extra factors would require checking the degree condition anew.

### The original polynomial and the precise v96 dependency (lines 37–46 and 190–195)

Negating the gap at fixed \(\eta,r\) would give a sequence with \(0<m(P)\to0\) by choosing a positive measure below \(1/i\) for each \(i\).
For \(G=X=P,\ Y=1,\ b=1,\ N=\lceil\eta d\rceil\) the given agreement is exactly the congruence in (1).
The interval consists of orders \(0\) through \(N-1\), with polynomial coefficients zero beyond degree \(d\) if needed.
Here \(V/N=d/N\le1/\eta\), so eventually \(C=\max(1,1/\eta)\) suffices and (1) bounds \(\|\log|P|\|_1\).

I checked [v96 (3), first assertion](../../claims/Yin_C_G0917_v96.md#statement) at its actual use, from the 15,703-byte text of SHA-256 `8E4BC20DF42FFF63CAAB388E4B85CCFAC0BD6117B48D13DE1A2F3EEBBB47593D`.
Take \(X=Y=1\) there, an independent auxiliary integer \(b_*\to\infty\), one additional polynomial \(P\) of weight \(+1\), and \(Z=P\).
The main power condition is vacuous and \(M_0=0\) is allowed.
The additional unweighted depth is \(\delta=m(P)\to0\).
By the constant-one Jensen formula a positive measure gives an interior zero, necessarily nonzero and nontorsion.
The logarithmic derivative has its positive multiplicity as residue there.
All of \(Z\) is integral, regardless of how many coefficients the rational approximation matches.

Successive binomial division therefore gives an infinite integer Euler list.
Finite support would make \(P\) a finite signed binomial product as a rational identity and preclude that pole.
For all positive \(n\),
\[
 (Ja)_n=-[z^n]\log P
 =-2\widehat{\log|P|}(n)
   +\frac1n\sum_{|\gamma|>1}(\gamma^n-\bar\gamma^{-n}).
\]
Indeed each original base gives \(\gamma^n/n\), and the negative doubled Fourier coefficient gives the reflected base to power \(n\) divided by \(n\), including equality at unit bases.
Real coefficients give conjugation invariance with all multiplicities.
Thus the [v96 interpolation](../../claims/Yin_C_G0917_v96.md#boundary) uses a real even signed measure of variation \(2\|\log|P|\|_1\) simultaneously at all lengths.
On any bounded subsequence the constants in [v95 (2)](../../claims/Yin_C_G0917_v95.md#lists) are fixed.
Eventually \(\delta\le\delta_0,\ b_*\ge b_0,\ \log b_*>A\).
For each such input keep the entire list, bases and auxiliary parameter fixed and let the endpoint \(H\) grow.
Then \(H(1-A/\log b_*)\to\infty\), so its total integer mass is finite, a contradiction.
This uses no estimate on the omitted portion of a single finite prefix.

I also checked why the proof of v95 already suffices at (10) in this case.
In the next three steps \(C\) denotes the common variation bound in v95.

* Only the additional list occurs.
  Below depth \(1/m\) the symmetric Poisson modulations cost at most \(2e\delta\) through integer order \(m\).
  The retained count satisfies \(J_m/m\le\delta\).
  Clearing the log derivatives by the unsigned product leaves an analytic function of boundary norm \(O(1+C+W)\) after removing earlier columns of mass \(W\).
  Its coefficient at the next occupied order \(m\) is \(a_m\) because the product has constant one and all lower residual coefficients vanish.
  This bounds the mass through any fixed occupied rank \(k\) by \(W_k\), and the exterior list through \(N_0=n_k\) has a common interpolant of cost \(O(C+W_k)\).
* At dyadic scales \(m=N_0 2^{-j}\ge1\), the omitted bands telescope per label at cost \(O(\delta)\) in \(L^1\), and \(\sum_m J_m/m\le2\delta\).
  The positive band uses the cleared derivative only through \(m/2\).
  The bound \(O(m/(1+m\|t\|)^5)\) for its smooth multiplier loses two powers in moving the center of the derivative kernel.
  By the [Blaschke derivative formula](../literature/GMR18/Yin_U001.md#gmr18-u001) the angular variation of the product is \(2\pi e^{M_{S_m}}J_m\), so the integrated translation error before the common maximal function is \(O(J_m/m)\).
  The maximal function has a weak bound depending only on the fixed rank and the variation bound.
  Splitting where it exceeds a large constant and then sending \(\delta\) to zero proves convergence in measure of the smoothed exterior term.
  On the exceptional set Cauchy–Schwarz costs \(O(W_k)\) times the square root of its measure by the quadratic norms of the harmonic columns.
  Elsewhere the cost is at most \(1+O(C)\).
  Hence [v25 (7)](../../claims/Yin_C_G0917_v25.md#interpolation) gives a common \(K_0\) through \(\lfloor N_0/4\rfloor\), including an empty interval.
* After removing these columns the residual has mass at most \(2W_k\) in its divisor transform through \(N_0\), since only the first three harmonics enter.
  The main Fejér approximation is exactly one, of degree zero.
  The additional product satisfies \(\|D-1\|_2^2=e^{2M_{S_{N_0}}}-1\le e^{2\delta}-1\).
  At every positive order through \(N_0\) the cleared product can first be replaced by its matching Taylor product.
  Comparing the constant multiplier with \(\bar D\) then costs at most \(2W_k\|p_0\|_\infty\sqrt{e^{2\delta}-1}\) per coefficient after scaling.
  The positive-frequency projection followed by even symmetrization takes the real part without a factor two.
  The common variation bound fixes the tolerance and \(K_1\) of [v25 (9)](../../claims/Yin_C_G0917_v25.md#approximation) before choosing the rank.
  Fix \(k=K_*+1\) for an integer \(K_*\ge\max(1,K_0+K_1)\).
  Eventually the error lies within tolerance, and v95 (10) bounds the mass through \(n_k\) by \(K_*\) because \(J^I_{n_k}=0\).
  This contradicts \(k\) occupied integers.

The separate assessment of the whole of v96 creates no unresolved mathematical dependency here.
No later assertion of v96, correction theorem, degree preservation or conclusion of v97 enters that implication.
Thus the contradiction proves (2) with a uniform positive \(\delta(\eta,r)\) and without an effective value.
The remaining coefficients of \(P\) are arbitrary subject to its polynomial hypotheses.
There is no factor selection, irreducibility or monicity assumption.

### Progressions and limitations (lines 197–211)

Discard zero summands and let \(s\le J\) count the remaining progressions.
The identity for each nonzero term is \(c_i z^{h_i}(1-z^{m_i l_i})/(1-z^{l_i})\).
The common denominator is a unit at zero and expands to at most \(2^s\) monomials.
Each numerator contribution has at most \(2\cdot2^{s-1}\) terms after multiplication by the other factors.
So the sum of the two support sizes is at most \((s+1)2^s\le(J+1)2^J\), with repetitions or cancellations only reducing it.
The nonzero constant of the matched germ excludes an empty sum.
Only agreement modulo \(z^N\) is used.
This proves the stated uniformity in all progression parameters for (2) and the corresponding impossibility along the indicated shrinking unrotated families.
For the original polynomial the shrinking sequence has positive measures tending to zero.
For the unrotated germ the powered hypotheses above are essential to this deduction.
For example \(1+z^d\) has zero measure and two terms, and identical numerator and denominator may cancel every nontorsion factor.
Neither is subject to a divergence conclusion.
There is no construction of bounded-dimensional approximants on all shrinking inputs or reduction of the full [Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) to these intervals.

### Source completeness, prior evidence and limits

I found adequate identification and support at the scopes used.
I accept the classical inputs at statement and applicability depth using the cited local inspections.
I did not conduct new audits of entire external proofs, a novelty search or a proof-assistant verification.

* I checked the [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) and [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) for the means, singular factors, unit mass and reproduction used above.
  For the finite Fejér weights compare [Sil12, §6](../literature/Sil12/Yin_U001.md#sil12-u001), [v29](../../claims/Yin_C_G0917_v29.md#spacing) and the calculation in [R1162](Yin_R_G1162_v1.md#finding).
  Only the elementary squared sum is needed.
  [R1626](Yin_R_G1626_v1.md#finding) supplies the comparison for normalization and boundary logs.
* I used the current v94 proof through line 316, 17,655 bytes, SHA-256 `720D13D13B2C2AF23D5C34576E19D1B879DD55EB7057B4D8998DD555592F4576`.
  It differs in bytes from the input of [R1647](Yin_R_G1647_v1.md#finding).
  Lines 68–69 now explicitly give order **at least** \(N\) and the bound on the modulus **divided by** \(N\), agreeing with its qualifications and with the proof checked here.
  I used R1647's inspection of ABR01, printed p. 4, (1.1)–(1.2), with outward normal and a smooth excised domain, and of Hun74, III.6.11–14, for primitive factorization.
  For [actual-degree resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) and the commutator calculation I compared [R1628](Yin_R_G1628_v1.md#finding).
  The latter records the DIK13 attribution at §3 through (81).
  The limit in v87 is proved directly.
* The proof portions of v41, v24, v25 and v28 match the 13,546, 14,112, 35,016 and 10,301 byte inputs of [R1563](Yin_R_G1563_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding) and [R1553](Yin_R_G1553_v1.md#finding), respectively.
  I retain R1543's Ahlfors disk estimate with distinct preimages and area counted with multiplicity.
  I use R1563's coverage of the radial and Laurent arguments, including its source qualifications for the strict pole threshold and the [JKS24 integer-period estimate](../literature/JKS24/Yin_U001.md#jks24-u001).
  I checked the [matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) and [root extraction](../../claims/Yin_C_G0858_v4.md#root-test) locally, with the MP10 Theorem 1.1(ii) and PS24 v1 Theorem 1.1 and Proposition 1.2 identifications checked in R1628.
* I used the finite interpolation arguments of v25 at a fixed variation bound with unrestricted mean.
  Its exact test uses the one-sided frequency errors through the endpoint, and the same cutoff polynomial under both sieves.
  The full C0147 v210 and v211 digests match R1544.
  I rely on its independent coverage of the divisor sieve, period extraction and Ramanujan sums, including the [San20 v5](../literature/San20/Yin_U001.md#local-regularity) covering and spectral qualifications.
  These finite-group estimates are applied after the small-doubling extraction and before any global near-integer iteration.
  In the stability step the fixed rank exceeds the exact bound at cost \(H_0+1\).
  The bounded shifts give an even probability kernel, and the low harmonics, tail and finite-support error each cost at most \(1/10\) in the positive quadratic norm.
  Even extension therefore adds at most \(3\sqrt2/10<1\) to the variation, independent of the endpoint.
* My initial v95 input matched the digest of the 25,757-byte text inspected in [R1648](Yin_R_G1648_v1.md#finding).
  I checked the subsequent [v95 selection](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list).
  Reversing only the two locator changes at lines 84 and 340 in memory reproduces that digest.
  The current links identify [v29 (12)](../../claims/Yin_C_G0917_v29.md#endpoint) and separate the [first disagreement](../../claims/Yin_C_G0917_v40.md#error) from [division](../../claims/Yin_C_G0917_v40.md#inverse).
  They preserve the mathematics.
  After reaching my own finding I compared [R1649](Yin_R_G1649_v1.md#finding), available at 2026-12-13T04:58 UTC on the same v96 input.
  Its independent bindings include the empty main lists and the all-orders interpolation above.
  The [v96 decision](../../claims/Yin_C_G0917_v96.md#decision-vanishing-corrections) of 2026-12-13T05:00 UTC selects R1649 and the whole-list argument.
  I verified that the first 15,703 bytes still have the v96 digest above.
  My own coverage of v96 is limited to the stated specialization.

For a decision on this proof the statement and all four argument sections of v97 are needed.
The coefficient calculation adapts v5 and uses v86.
The finite comparison uses v94 (2), the powered consequence uses v41 and its arithmetic specialization, and the original polynomial consequence uses v96 (3) only as specified above.
No later version or wider Task conclusion is covered.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v97 statement](../../claims/Yin_C_G0917_v97.md#statement) | Complete fixed candidate, all hypotheses, quantitative statements (1)–(6), minimum support, intervals and consequences through line 211. |
| [Finding](#finding) | [v97 coefficient](../../claims/Yin_C_G0917_v97.md#coefficient) | Full proof of (3)–(4), reflection, Fourier sign, Fejér weights, common monomial, zero entries, constant discrepancy and both derivatives. |
| [Finding](#finding) | [v97 span](../../claims/Yin_C_G0917_v97.md#span) | Full proof of (5) over a complex span, integral generators, first pivots, nonzero evaluation, dimension drop and exact recurrence. |
| [Finding](#finding) | [v97 bound](../../claims/Yin_C_G0917_v97.md#bound) | Full proof of (6) and (1), truncation with dependencies, normalized height, degree, arithmetic interface, absorption and uniform constants. |
| [Finding](#finding) | [v97 examples](../../claims/Yin_C_G0917_v97.md#examples) | All deductions, v41 divergence and dyadic application, proof of (2), v96 specialization, progression count, cancellations, rational inputs and limitations. |
| [Finding](#finding) | [v5 coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Analytic product calculation and Fejér normalization adapted to order \(b\) and arbitrary degrees. |
| [Finding](#finding) | [v86 reduction](../../claims/Yin_C_G0917_v86.md#statement) | Primitive integral cancellation and finite multiplication. |
| [Finding](#finding) | [v86 reflection](../../claims/Yin_C_G0917_v86.md#reflection) | Positive constants, products, cancellation and boundary data. |
| [Finding](#finding) | [v86 Poisson identity](../../claims/Yin_C_G0917_v86.md#outer) | Circle factors, domination and positive coefficients of the analytic log. |
| [Finding](#finding) | [v94 statement](../../claims/Yin_C_G0917_v94.md#statement) | Conventions, normalized complex entries, heights, degrees and (1) at exponent one leading to (2). |
| [Finding](#finding) | [v94 domain](../../claims/Yin_C_G0917_v94.md#discrepancy) | Real weighted discrepancy, distinct poles, vanishing order, majorant and regular component. |
| [Finding](#finding) | [v94 real weights](../../claims/Yin_C_G0917_v94.md#real-weights) | Signed lists, unsigned distinct depths and boundary charges used in (4). |
| [Finding](#finding) | [v94 Green identity](../../claims/Yin_C_G0917_v94.md#green) | Both moments, normalization and (7) in the degree estimate. |
| [Finding](#finding) | [v94 comparison](../../claims/Yin_C_G0917_v94.md#transfer) | (8)–(9), depth multiplicities, reflection signs and cancellation of the model means. |
| [Finding](#finding) | [v94 row](../../claims/Yin_C_G0917_v94.md#row) | Dual distance over complex coefficients, regularized estimate and constants in (1). |
| [Finding](#finding) | [v94 arithmetic](../../claims/Yin_C_G0917_v94.md#arithmetic) | (2), original and reduced degrees, denominator loss, integral inputs and the uncorrected length. |
| [Finding](#finding) | [v94 short pairs](../../claims/Yin_C_G0917_v94.md#short) | Comparison with bounded integer lengths and its prefix hypothesis only. |
| [Finding](#finding) | [v79 groups](../../claims/Yin_C_G0917_v79.md#actual) | Five groups with nonnegative real parts and Jensen applied with the weights of v94. |
| [Finding](#finding) | [v87 weighted entries](../../claims/Yin_C_G0917_v87.md#weighted-entries) | Weights \(1/b\), actual degrees, coprimality, constants and the positive mean in (1). |
| [Finding](#finding) | [v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | (2) and (4) on the reduced pair at the specified length, including \(V'=0\). |
| [Finding](#finding) | [v87 smooth quotient](../../claims/Yin_C_G0917_v87.md#smooth) | Row normalization, compression, determinant and monotonicity in the lower bound. |
| [Finding](#finding) | [v87 commutator](../../claims/Yin_C_G0917_v87.md#commutator) | Sign, exponential decay, trace, limiting determinant and factors of two. |
| [Finding](#finding) | [v87 resultant](../../claims/Yin_C_G0917_v87.md#arithmetic) | Damping inequality, paired root sum, log resultant, passage at fixed length and boundary zeros. |
| [Finding](#finding) | [v87 minima](../../claims/Yin_C_G0917_v87.md#minima) | Reverse column distances and monotonicity giving the lower estimate for the minimum. |
| [Finding](#finding) | [v87 crossing](../../claims/Yin_C_G0917_v87.md#powers) | Dyadic window and degree convention for the original full lists. |
| [Finding](#finding) | [v41 statement](../../claims/Yin_C_G0917_v41.md#statement) | Complete premises for divergence (2), strict bound, signed power relation and dyadic specialization. |
| [Finding](#finding) | [v41 ranks](../../claims/Yin_C_G0917_v41.md#indices) | Infinite support, common deletion, rank spacing, mass and real interpolation on the two intervals. |
| [Finding](#finding) | [v41 witnesses](../../claims/Yin_C_G0917_v41.md#witness) | Horizon, shallow cost, derivative signs, agreement, norms, degree and actual pole mass. |
| [Finding](#finding) | [v41 exclusion](../../claims/Yin_C_G0917_v41.md#exclusion) | Smaller scales, critical rectangles, replacement witnesses and fixed-rank contradiction. |
| [Finding](#finding) | [v41 application](../../claims/Yin_C_G0917_v41.md#applications) | Uncorrected dyadic full powers with repetitions, integral orientation, surviving divisor and strict measure window. |
| [Finding](#finding) | [v96 statement](../../claims/Yin_C_G0917_v96.md#statement) | First divergence of (3) only for \(X=Y=1\), one integral \(P\) of weight one and \(0<m(P)\to0\). |
| [Finding](#finding) | [v96 data](../../claims/Yin_C_G0917_v96.md#costs) | Boundary function, Euler support, empty lists and arbitrary auxiliary parameter for this use. |
| [Finding](#finding) | [v96 interpolation](../../claims/Yin_C_G0917_v96.md#boundary) | Entire proof of the single-polynomial implication through (5) and the infinite-list conclusion, including every integrality and depth premise. |
| [Finding](#finding) | [v95 statement](../../claims/Yin_C_G0917_v95.md#statement) | Positive-index interpolation and (2) with zero main depth. |
| [Finding](#finding) | [v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Additional weights one, depth, phases, symmetry, fixed bounds and the infinite-list quantifiers. |
| [Finding](#finding) | [v95 cutoff](../../claims/Yin_C_G0917_v95.md#cutoff) | (3)–(5) for the auxiliary list alone, including pole clearing and fixed-rank mass. |
| [Finding](#finding) | [v95 smoothing](../../claims/Yin_C_G0917_v95.md#smoothing) | (6)–(8), summable errors, maximal inequality and uniform first-quarter mass with empty main list. |
| [Finding](#finding) | [v95 approximation](../../claims/Yin_C_G0917_v95.md#spacing) | (9)–(10) with degree zero, the inclusive endpoint and contradiction at the first rank beyond the common bound. |
| [Finding](#finding) | [v22 Euler division](../../claims/Yin_C_G0917_v22.md#euler) | Integer recursion and multiplication of exponents on taking powers. |
| [Finding](#finding) | [v24 radial height](../../claims/Yin_C_G0917_v24.md#statement) | (1) at fixed occupied rank, nonzero integer discrepancy and common factors. |
| [Finding](#finding) | [v25 finite proof](../../claims/Yin_C_G0917_v25.md#finite) | Finite Fourier hypotheses and applicability of the two-sieve contradiction with R1544 coverage. |
| [Finding](#finding) | [v25 interpolation](../../claims/Yin_C_G0917_v25.md#interpolation) | (7) for finite integer lists, free mean and the kernel bound for the derivative cutoff. |
| [Finding](#finding) | [v25 stability](../../claims/Yin_C_G0917_v25.md#approximation) | (9), fixed tolerance, error correction and endpoint-independent mass. |
| [Finding](#finding) | [v25 powers](../../claims/Yin_C_G0917_v25.md#mixed) | (16) at two, full multiplicities, inversion and integral root. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | (2)–(4) through twice the endpoint and reflection across the scaled circle. |
| [Finding](#finding) | [v26 modulation](../../claims/Yin_C_G0917_v26.md#test) | (8) and the omitted cost through the translated interval. |
| [Finding](#finding) | [v27 height](../../claims/Yin_C_G0917_v27.md#statement) | Fixed-rank applicability of (4) in v28. |
| [Finding](#finding) | [v28 mass](../../claims/Yin_C_G0917_v28.md#statement) | Count hypothesis and fixed-rank mass only. |
| [Finding](#finding) | [v28 reflection](../../claims/Yin_C_G0917_v28.md#reflection) | (6), signs and common real even measure through twice the endpoint. |
| [Finding](#finding) | [v29 uniformity](../../claims/Yin_C_G0917_v29.md#bounds) | First part of (A), retained product and common deletion. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Normalization, log derivative, Poisson mass and angular variation. |
| [Finding](#finding) | [v29 kernel bounds](../../claims/Yin_C_G0917_v29.md#commutator) | Weak estimate and integrated translation error used for both lists. |
| [Finding](#finding) | [v29 modulation](../../claims/Yin_C_G0917_v29.md#endpoint) | Formula (12), signs, translation and cutoff. |
| [Finding](#finding) | [v29 spacing](../../claims/Yin_C_G0917_v29.md#spacing) | Weighted Parseval, Fejér error and endpoint order in the fixed-rank bound. |
| [Finding](#finding) | [v29 ratios](../../claims/Yin_C_G0917_v29.md#ranks) | (18) and additive distance at each fixed rank. |
| [Finding](#finding) | [v34 arcs](../../claims/Yin_C_G0917_v34.md#statement) | (2), signed counts, uniformity in the common power and the threshold used by v41. |
| [Finding](#finding) | [v34 balance](../../claims/Yin_C_G0917_v34.md#balance) | Strict count, growing depths and summable aperture losses. |
| [Finding](#finding) | [v36 denominator](../../claims/Yin_C_G0917_v36.md#statement) | Application of assertion 2 to the reduced pair in v40 with R1563 coverage. |
| [Finding](#finding) | [v37 limit](../../claims/Yin_C_G0917_v37.md#statement) | Pole exclusion, mass and integral hypotheses in v40 with R1563 coverage. |
| [Finding](#finding) | [v39 inputs](../../claims/Yin_C_G0917_v39.md#statement) | Applicability of (6) and (7) at the two different horizons in v40 with R1563 coverage. |
| [Finding](#finding) | [v40 transfer](../../claims/Yin_C_G0917_v40.md#statement) | Hypotheses and uniformity of (4), original witnesses and allowed changes. |
| [Finding](#finding) | [v40 limit](../../claims/Yin_C_G0917_v40.md#limit) | Zero face, v37 and v36 interfaces at the strict mass threshold with R1563 coverage. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Bound independent of the fixed multiple and strict upper endpoint. |
| [Finding](#finding) | [C0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Harmonic column normalization, quadratic norm and inversion. |
| [Finding](#finding) | [C0147 v213](../../claims/Yin_C_G0147_v213.md#statement) | Finite weighted interpolation and mass through a fixed rank. |
| [Finding](#finding) | [C0345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Closed walks, exterior powers and congruence on the integral companion matrix. |
| [Finding](#finding) | [C0858 v4](../../claims/Yin_C_G0858_v4.md#root-test) | Witness one for dyadic extraction and integrality at the other primes. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and probability circle. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen including circle zeros. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel and reproduction for the radial limit. |
| [Finding](#finding) | [Sil12](../literature/Sil12/Yin_U001.md#sil12-u001) | Fejér weights and positivity only. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Boundary Poisson sum and derivative normalization in the variation estimate. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Actual-degree absolute resultant convention. |
| [Finding](#finding) | [JKS24](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) in the distinct integer-frequency case for v40. |
| [Finding](#finding) | [San20](../literature/San20/Yin_U001.md#local-regularity) | Finite-group scope of the two propositions used in the v25 chain, subject to the recorded qualifications. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Identification of the original objective only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full polynomial class and normalization compared with the restricted gap, without completion review. |
