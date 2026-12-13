---
author: Yin
---

# Independent review of the Salem degree and Mahler measure tradeoff in C0858 v27

## Finding

**I recommend a proved assessment of both assertions of [C0858 v27](../../claims/Yin_C_G0858_v27.md#statement) with their stated quantifiers.**
I found no blocking mathematical error, loss in the exponential rate or unresolved necessary source premise.
On every stipulated subsequence and for each fixed \(\lambda\ge0\), the lower bound holds for complex fits and the limit is attained along integral fits.
The allowance is a limsup for \(N^{-1}\log(1+W)\), so a particular smaller sequence of degree caps need not suffice.

I completed this independent mathematical review for Yin, the human record author, at 2026-12-13T08:40 UTC.
As the Codex reviewer I had no role in developing or repairing the proof and received no proposer discussion, defense or earlier verdict on this candidate.
I examined the entire working file, lines 1–352, SHA-256 `7537E0E25072FD3FB7608E03066EFBF73294D40914114524981D396E9F59A9BA`.
I formed my findings from the fixed text, the original question and the required mathematical inputs before consulting the dependency findings identified below.
I checked the pertinent calculations of v26 directly on SHA-256 `BA7007CAA564CECF852EA8A72FDAAE409278F660F19571785FDABF2E7BF65F89`.
No conclusion on the rest of v26 is needed.
This review makes no adoption or Task decision and supplies no proof-assistant certificate.

### Power scales and normalization

The Salem number is an algebraic unit and its monic minimum has total logarithmic measure \(\mu\).
At any positive integer power only the exterior conjugate can map to its powered value, and Galois transitivity carries this singleton fiber to every other fiber.
Thus each full list still has \(d\) distinct entries, is torsion-free and gives an integral polynomial of constant one.
The lists at \(b,2b\) are disjoint by irreducibility and their different largest moduli.
For a constant-one polynomial each factor \(1-\gamma z\) contributes \(\log^+|\gamma|\), including zero contribution on the circle.
Consequently \(M=m(F_{2b})+m(F_b)=3b\mu\) and \(V=2d/b\le2N/c_0\).
The fit costs count both occurrences of a common factor.

Eventually \(b=2^j\ge2\) and \(u\le b\mu<2u\), so \(2u\le h<4u<1\), including the possibility \(h_0=4u\) in the limit.
[Voutier's Corollary 2](../literature/Vou96/Yin_U001.md#height) applies to the original nonzero nontorsion number of degree \(d\ge2\).
It gives \(d\to\infty\) and \(b< u\log^3(3d)\) from \(\mu>2/\log^3(3d)\).
Hence \(N\sim c_0d/b\to\infty\), \(\log d=O_{c_0}(\log N)\), \(b\to\infty\) and \(M<6u\).
No evenness or length comparable to \(d\) from the projection problem in v24 is required.

For integrality, the [powering map](../../claims/Yin_C_G0911_v1.md#digits) on coefficients is coordinatewise squaring plus an even integral polynomial correction.
Vectors congruent modulo \(2^s\), \(s\ge1\), therefore give images congruent modulo \(2^{s+1}\).
Iterating from the initial congruence modulo two and reversing gives \(F_{2b}\equiv F_b\bmod 2^{j+1}\) with full multiplicities.
Division by either constant-one unit preserves agreement with one for the ratio in either orientation.
In the [root test](../../claims/Yin_C_G0858_v4.md#root-test) the multiplier \(2^{(j+1)l}\binom{1/b}{l}\) has valuation \(l-v_2(l!)\ge1\) for \(l\ge1\).
At all odd primes the coefficient recursion divides by a unit.
This verifies the integral germ used in both constructions, including the inversion in the [full-power argument](../../claims/Yin_C_G0917_v25.md#mixed).

### Moving intervals, endpoints and the two measures

The gap weight is positive and integrable for \(2<a\le c<B_*\).
Its mean lies strictly in \((2,c)\), and \(\Lambda(c,\xi)\) is affine with strictly positive slope in \(\xi\).
At \(\xi=c\) extension by zero makes the integrand strictly increase on the previous open gap as \(c\) grows.
Its upper majorant is \(1/\sqrt{x^2-4}\), whose integral to \(B_*\) is \(\operatorname{arcosh}(B_*/2)=h\).
In particular \(0<\Lambda(a,a)<h\).
On scaling the gap to \((0,1)\), the two mean integrals have locally uniform integrable majorants away from \(c=B_*\), and for the diagonal integral the square-root ratio stays at most one even at collapse.
These facts give continuity of the inverse choice by uniqueness, with the same pair \((a,a)\) from either side at the transition.

On scaling the right interval, the two factors from the Jacobian and the endpoint square roots cancel exactly.
The remaining coefficient of \(dv/(\pi\sqrt{v(1-v)})\) is \((x-\xi)/\sqrt{x^2-4}\).
It is positive in the interior, even for \(\xi=c\).
For \(h\) tending to any fixed positive limit and a fixed rate below that limit, \(B_*-c\) and \(r-1\) stay bounded below.
The exterior inverse is continuous there and \(J\) has bounded derivative on \(I\).
An interval of radius \(\delta\) thus occupies length \(O(\delta)\) in \(v\), proving (A) by integration at either endpoint.
The rescaled densities give weak convergence of the lifted measures and convergence of their log moments by domination, also for the measure with numerator parameter \(\xi_0(c)\).
The limiting right mass of \(\sigma\) is positive, as is \(F_{h_0}(\lambda)\).
As \(\lambda\) approaches \(h\) from below with \(h\) tending to a positive limit, uniqueness forces \(c\to B_*\) in the sense \(B_*-c\to0\), with \(\xi=c\) eventually.
The numerator is then at most \(B_*-c\), so the entire mass and log moment tend to zero.
No uniform lower mass or estimate (A) through this degeneration enters the construction.

For the branch normalized at infinity the upper square roots on the left and right intervals have signs \(-i,+i\), respectively, and the gap value is negative.
For \((z-\xi)/\sqrt{\mathcal R_c(z)}\) the lower minus upper jump divided by \(2\pi i\) therefore gives exactly the positive density in v27.
Small arcs cost \(O(\sqrt\delta)\) or less and the coefficient of \(1/z\) gives total mass one.
Only the right restriction is lifted, with no doubling or renormalization.
The ball estimate for each interval bounds the log truncation error by \(O(\sqrt\delta)\), justifying continuity including the endpoints.
The real tangential differential vanishes by the boundary values on compact interior segments.
On the gap the derivative is \((\xi-x)/\sqrt{(x^2-4)(c-x)(B_*-x)}\), so \(p(c)-p(2)=\Lambda(c,\xi)=\lambda\).
When \(c>a\), this derivative is positive up to \(c\), giving the required upper inequality on the unused segment as well.

For real \(v>1\) and exterior \(y\ne v\), adding \(\mathcal G(y,v)\) to \(\log|J(y)-J(v)|\) leaves \(2\log|y-v^{-1}|+\log v-\log|y|\).
Atomlessness and logarithmic integrability justify this cancellation under the integral even on the slit.
The left interval has no preimage in the open exterior, and the total mass cancels the growth at infinity after subtracting \(\log|y|\).
After inversion the bounded singularity at zero is removable, so the zero circle values give the asserted identity, hence (10).
For \(\tau\) the gap integral vanishes at the same \(c,B_*\).
The minimum principle off the slit, using growth at infinity, gives \(\mathcal G\tau(y)\le\log|y|\) with equality on \(I_c\).
Both measures have mass at most one and no atoms.
The nonnegative symmetric kernel permits interchange in (B), and the last integral is finite by the contact identity.
The subtraction in (B) is \(\lambda\tau(I_c)\), essential when this mass is below one.

At zero the two measures coincide.
In [C0855 v7 (8)–(11)](../../claims/Yin_C_G0855_v7.md#disk) the real parameter \(h/4\) gives exactly \(r,R\).
The identity at infinity gives the log moment, and differentiation at the circle gives a swept density at most one by the exterior inequality and separation.
Adding the exterior measure to uniform circle mass and subtracting the sweep therefore gives a probability with constant potential \(-F_h(0)\) for the kernel \(\log(1/|z-w|)\) on the disk and slit.
The [energy comparison](../../claims/Yin_C_G0855_v7.md#energy) identifies \(F_h(0)=L(h,h/2)\).
This calculation uses the geometric formula for real parameters and requires no Salem number with logarithm \(h/4\).

### The lower bound for arbitrary complex fits

Fix \(0\le\lambda<h_0\) and write \(T=z(GB/A)'/(GB/A)\) to distinguish the derivative from the endpoint \(R\).
The agreement gives \(T=O(z^N)\).
In v25 (3) one disk factor at each interior pole cancels its simple denominator and bounds its unweighted term on radius \(\rho\) by \(\rho/(1-\rho)\).
Extra factors for every occurrence are contractive.
On \(\rho=e^{-1/N}\) one has \(\rho^{-N}=e\) and \(1-\rho\ge1/(2N)\).
Thus the maximum principle after division by \(z^N\) gives the coefficient \(2eN(V+W)\) for the bound on \(T\) times the disk product, with radial decay \(e^{-Nt}\) at \(|z|=e^{-t}\).
This applies throughout \(h/2<t<h\) eventually because \(h/2\ge u>1/N\).

On each such nonexceptional circle the counterclockwise integral of \(T\,dz/(2\pi iz)\) equals \(1/b\) plus an integer.
Only \(1/R\) from the powered pair is enclosed, and the model contributes integral orders even at coincidences.
This gives \(\max|T|\ge1/b\) independently of \(S\).
At fixed exterior radii the identity
\[
  e^{2\mathcal G(x,y)}=1+\frac{(|x|^2-1)(|y|^2-1)}{|x-y|^2}
\]
maximizes each charge at alignment, yielding the hyperbolic sine ratio of v26 (F).
This verifies the extension from its shorter window to all of the open Salem interval without using a sublinear measure hypothesis.

The additive log term is at most \(\log(1+W)+\log(2ebN(1+V))\le N\lambda+o(N)\) uniformly in the radius.
Even exponentially many model zeros leave only finitely many exceptional radii per input.
Integrating in \(x=e^t\) against the actual \(\tau\) discards them and both endpoints.
The charge of depth \(u_j>0\) costs at most \(\mathcal G\tau(e^{u_j})\le u_j\).
The sum of depths is \(S+3b\mu\) with all occurrences counted.
By (B), \(NF_h(\lambda)\le S+3b\mu+o(N)\), giving the liminf by continuity.
For \(\lambda\ge h_0\) each measure is nonnegative by the constant terms.

### The weighted minimizer and its zeros

Fix \(0<\lambda<h_0\).
The ceiling gives \(0\le\kappa-N<1/s=O(1)\), \(m_0=O(N)\) and \(\kappa s=m_0\) exactly.
The continuous strictly increasing distribution on the support gives unique bin boundaries and medians.
With \(\kappa\sigma\)-mass one per bin the sum of oscillations bounds the quadrature error by total variation.
Truncating \(\log|x-y|\) from below at distance \(N^{-2}\) raises the integral by at most \(2C/N\) by (A).
The truncated test has variation \(O(\log(2N))\) on the two monotone pieces, and truncation increases the node sum even at a node.
The tests for \(\log(xy-1)\) and \(\log|z-y|\) on \(|z|=1\) have uniformly bounded variation by separation.
Thus (C) and (D) have the stated errors, using \(|zy-1|=|z-y|\) on the circle.
In particular
\[
 \log(v|Q_*|)\le (N-1)\log x-\kappa\mathcal G\sigma(x)+O(\log(2N))
 \le N\lambda+O(\log(2N)).
\]
The boundedness needed here follows also from (A) by integrating down to distance zero.

Eventually \(0<p_0=1/b\le1/2\).
The objective is bounded below by \(p_0\int v|Q|\), a positive norm multiple on the polynomial space, so it is coercive on the closed monic affine space.
At a minimum the two slopes are \(1-p_0\) and \(-p_0\), with the finitely many zeros negligible under the integrable difference quotient bound \(v|P_1|\).
This proves (E).
With fewer than \(m_0\) interior changes the polynomial formed from exactly the sign changes, possibly constant, has admissible degree and can match the sign of \(\mathbf1_U-p_0\) almost everywhere.
The resulting strictly positive integral is impossible.
All roots are therefore simple and interior, exhausting the degree.

Comparison with \(Q_*\) costs at most \(b|I|\) times the trial supremum for the integral norm.
Since \(|(\log v)'|\le(N-1)/r+\sum_i y_i/(r^2-1)=O(N)\), the weight varies by a bounded factor on any subinterval of length \(1/N\).
Such an interval fits at each point eventually.
The Fourier derivative bound after cosine substitution is \(2\sum_{j=1}^{m_0}jM_1=m_0(m_0+1)M_1\).
A one-sided angular interval of length \(1/(4(1+m_0)^2)\) at a maximum retains at least half the maximum.
The minimal cosine image length is \(1-\cos t\) for angular length \(t\), and the affine scale is \(1/(2N)\).
The supremum thus costs at most another \(O(N(1+m_0)^4)\), including at either endpoint.
Both losses contribute \(O(\log(2N))\) in the logarithm.

By equality in (10), subtracting \(\kappa P_\sigma\) on \(I_c\) leaves the upper bound
\[
 (N-\kappa)\lambda+(\kappa-N+1)\log x+O(\log(2N)).
\]
Monicity and exact mass matching give a harmonic extension of \(u_Q\) at infinity with value zero.
Off \(I_c\) the only additional singularities are downward logarithmic poles at possible roots in \(I\setminus I_c\).
The boundary upper bounds and maximum principle give (F) globally.
For the reverse bound the nonnegative harmonic difference \(C_2\log(2N)-u_Q\) is used only off **all** of \(I\).
The normalized Poisson kernel at relative radius at most \(1/2\) is between \(1/3\) and \(3\).
A fixed inverted disk below \(\inf 1/R\) reaches a fixed finite negative point after inversion back.
Disks of radius \(1/2\) at steps at most \(1/4\) reach zero in a bounded number of steps while avoiding \(I\).
For a final radius \(1<q<\inf r\) the upper kernel bound on the unit circle is \((q+1)/(q-1)\).
This proves the two-sided \(O(\log(2N))\) control at zero and on the circle.
Now \(P_\sigma(0)=F_h(\lambda)\) and (D) give both claims in (G).

### Interpolation, signed powers and integralization

In (H) the interpolant is real and unique by simplicity of the \(m_0\) real nodes.
The large contour integral vanishes since the degrees of \(D,Q\) agree and \(n-N-1\le-2\).
For \(x\) distinct from the nodes the added residues sum to
\[
 -f_n(x)/Q(x)+\sum_{Q(y)=0}\frac{f_n(y)}{Q'(y)(x-y)}
   =\frac{P_n(x)-f_n(x)}{Q(x)}.
\]
Indeed multiplication of the sum over the roots by \(Q(x)\) gives a polynomial of degree below \(m_0\) taking the specified values.
The inner counterclockwise integral divided by \(2\pi i\) is the negative of this residue sum.
The pole at zero stays inside, even for \(n=1\), and continuity gives the identity at every node.
Since \(vf_n=x^{n-1}\), (E) removes the interpolant.
The error in (I) is bounded by
\[
 \frac{n}{r-1}\sup_{|z|=1}|D(z)/Q(z)|\int_I v|Q|\,dx
 \le \exp(N\lambda+O(\log(2N)))
\]
uniformly for \(1\le n<N\), using \(|z^{n-N}|=1\) there.

Each positive component with endpoints \(l,t\) contributes \(t^n-l^n\) to \(n\int_U x^{n-1}\,dx\).
Each root is used once and only \(r,R\) can be added.
The unsigned log sum is \(\log|Q(0)|+O(1)\) since \(Q\) is monic.
For \(s_n(f)=-n[z^n]\log f\), the exterior contribution to \(s_n(G)\) is \((R^n-r^n)/b\).
All remaining terms cost at most \(2(d-1)/b\) in absolute value.
The reciprocal terms from \(B_\pm^*\) cost together at most \(m_0+2\), as every \(y>1\).
These estimates concern absolute errors at each index, without any further exponential factor.

Each rational factor is regular on the closed disk with constant one and boundary modulus \(y\).
In the exponential rounding the new real parameter enters its own coefficient with slope one and leaves all earlier coefficients fixed.
Truncation preserves logs modulo \(z^N\), so the changes in the ghosts are exactly \(-na_n^\pm\) and cost at most \(n\) together.
At radius \(e^{-1/\sqrt N}\) the exponent has modulus at most \(1/(2(e^{1/\sqrt N}-1))\le\sqrt N/2\).
Coefficient extraction below \(N\) costs at most \(e^{\sqrt N}\) and summation at most \(N\).
This gives \(3\sqrt N/2+\log N\) per entry beyond its endpoint log sum.
The logarithm of the coefficient sum in absolute values bounds the mean log modulus from above, giving total measure at most \(NF_h(\lambda)+O(\sqrt N+\log(2N))\).

The integral unit \(Z=GP_-/P_+\) has ghosts \(s_n(G)+s_n(P_-)-s_n(P_+)\), with exactly the discrepancy sign required.
Let \(E_N\) be the largest absolute value of these ghosts for \(1\le n<N\).
The preceding estimates give \(E_N\le\exp(N\lambda+O(\log(2N)))\).
The [Euler recursion](../../claims/Yin_C_G0917_v22.md#euler) removes one integral binomial power at a time, taking the negative residual coefficient as its exponent.
Taking logs gives \(s_n=\sum_{j\mid n}j e_j\), so divisor inversion gives
\[
 \sum_{j<N}j|e_j(Z)|\le E_N\sum_{j<N}\#\{l:l\mid j\}
 \le \tfrac12 N(N-1)E_N .
\]
I read “cyclotomic polynomials” in line 337 as constant-one **products** of the binomials \(1-z^j\) with multiplicities, allowing the empty product.
Their irreducible factors are cyclotomic up to sign.
The positive exponents give \(C_+\) and the negative ones give the denominator \(C_-\) with absolute exponents.
Multiplication by the units clears the congruence to \(GP_-C_-\equiv P_+C_+\bmod z^N\).
Both correction products have measure zero and \(W\le2(N-1)+N(N-1)E_N/2\).
This proves the degree allowance, and the lower bound forces convergence of the normalized cost.

### Attainment at the two endpoints

For \(\lambda=0\) I checked the Salem specialization of v25 (2), (7) through the following steps.

* The joining segment equalizes the two indices.
  Conversely a free circle at any intermediate radius in the unbounded complement would have signed count of absolute value one, impossible modulo \(b\).
  Filling preserves capacity by coordinatewise maximum modulus for Vandermonde products.
  The [radial transport](../../claims/Yin_C_G0855_v8.md#radial) to the filled set preserves log radii and increases pairwise distances weakly, so it decreases Green energy weakly.
  This identifies the cut cost with \(L=L(h,h/2)\).
* For the upper volume estimate the two limiting labels stay exterior and a fixed thickening of the limiting disk and segment accommodates the moving labels.
  The reversed Taylor coefficients on the inverted contour give the minor integral with two alternants and factor \(1/k!\) by permutation.
  The geometric-series Gram determinant bounds their product, giving log bound \(n\sum\log|x_i|-2\sum_{i<j}\mathcal G(x_i,x_j)+O_\Gamma(n)\) at length \(n\).
  With masses \(2/n\) per point and kernel capped at \(P_0\), scaling by \(4/n^2\) adds back only \(4kP_0/n^2\).
  Weak convergence on the fixed exterior contour before removing the cap gives the [variational bound](../../claims/Yin_C_G0855_v9.md#variation) for arbitrary positive mass, obtained from the signed trial with the sweep subtracted.
  At most \(4^n\) squared minors cost \(O(n)\) in log volume.
  Shrinking the thickening uses [compact continuity](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence), and \(L\) converges by the calculation at zero above.
* The [reflected discriminant estimate](../../claims/Yin_C_G0147_v45.md#energy) applies separately to the two simple degree-\(d\) powers with integer discriminants of modulus at least one.
  At \(e^{-2/d}\) the diagonal costs \(O(d\log(2d))\), the measure term \(O(d)\) and the radial term \(d-1\).
  Smoothing at \(e^{-1/d}\) therefore gives centered squared norm \(O(d\log(2d))\).
  The [smoothing error](../../claims/Yin_C_G0858_v24.md#discriminant) has mean zero and lower bound \(-1/2\) per polynomial, hence absolute integral at most one.
  The boundary log norm after division by \(b\) is \(O(\sqrt{d\log(2d)}/b)=o(N)\).
  The [two contractive multipliers](../../claims/Yin_C_G0917_v86.md#outer) for the reflected quotient and its inverse give the [graph change](../../claims/Yin_C_G0858_v24.md#transfer) of \(o(N^2)\) for \(n\asymp N\).
* For \(2\le j\le2N\) the v25 (5) threshold costs \(O(\log(2N))\) since \(W\le2j-2\) and the number \(q\) of distinct interior zeros of the four polynomials is at most \(2d+2j\).
  Its regular level length bound \(8(j-1+q)\) and the factor \(100e\) in the threshold make the absolute value of each normalized period smaller than \(1/b\).
  Integrating the resulting cut inequality against the [exterior equilibrium restriction](../../claims/Yin_C_G0855_v8.md#disk) charges at most \(M+S\).
  Thus \(2\log\rho_j\ge(j-1)L-O(\log(2N))\), since the coefficient norm bounds the measures.
  The [reverse column distances](../../claims/Yin_C_G0917_v87.md#minima) multiply to \(J_n\), and truncation shows that the minima are nondecreasing in the length.
  Summing the lower estimates and using the upper estimate gives \(\log J_n=n^2L/4+o(N^2)\) for \(n\asymp N,\ n\le2N\).
  The two difference quotients at lengths \((1\pm\varepsilon)N\) rounded outwards bound \(N^{-1}\log\rho_N\) by \((2\pm\varepsilon)L/4+o(1)\) on the respective sides.
  Here the same \(L\) is used at every length before \(\varepsilon\downarrow0\).
  The real minimizing pair admits a common triangular rounding multiplier with norm loss at most \(1+(N-1)/2\) by summing shifts.
  Integrality of \(G\) makes the second truncated entry integral too.
  This gives individual degrees below \(N\) and cost \(NL+o(N)\).

For \(\lambda\ge h_0\), set \(k=N-1\).
The positive list strictly above depth \(h/2\) consists of \(R\) alone.
In v26 (A) the other bases and all proper divisors cost in total at most \((2d/b)k(k+1)e^{hk/2}\).
Relative to \(\sum_{j=1}^k R^j/b=e^{hk}(1-e^{-hk})/(b(1-e^{-h}))\) this tends to zero since \(h\ge2u\) and \(\log d=O(\log N)\).
The signed Euler products for \(G\) thus have measure zero and degree sum asymptotic to \(e^{hk}/(b(1-e^{-h}))\).
Their rate tends to \(h_0\) even if some \(h>h_0\).
This needs only the construction behind (9).
Neither its minimum-degree lower estimate nor a multi-label power inequality enters v27.
Finite initial indices can use the truncation of \(G\) at rate zero or the finite Euler product for zero measure.

### Sources, prior findings and limits

I find the sources adequate at the uses above.
I accepted the total measure and centered Jensen conventions in [Den09](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001), including integrability at boundary zeros.
I checked the retained Vou96 author edition, pp. 1 and 4, and [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution), pp. 7 and 12–15, at statement and application depth.
ABR01 1.8–1.9, 1.15–1.17 and 1.20–1.21 apply to the real harmonic functions on the indicated domains and closed subdisks after scaling.
For the contour and coefficient steps I checked [Sha23](../literature/Sha23/readme.md), pp. 46, 50, 53 and 72–73, Theorems 6.22, 6.26, 6.30, Corollary 7.25 and the simple-pole formula in Lemma 7.27.
One may cut the excised region into simple pieces and cancel opposite edges, leaving small circles with positive orientation for the residues.
The coefficient bound uses a disk strictly inside the poles.

[SS25, Lemma 4.1, Theorem 4.2 (4.6)–(4.9) and Remark 4.6](https://link.springer.com/article/10.1007/s00365-024-09702-3) match the ordered endpoints \(-2,2,c,B_*\), branch and monic numerator at zero gap integral.
The variable numerator is established locally.
I checked [LL13 v3, p. 1 (1.1)](https://arxiv.org/pdf/1205.5059#page=1) for the balanced alternating signs and [BSY12 v1, pp. 8–9, Theorem 7 and Corollary 8](https://arxiv.org/pdf/1108.4363#page=8) for the limiting poles of irreducible critical approximants and the boundary error governed by condenser capacity.
Neither comparison supplies the asymmetric optimization, the exact jet or the integral construction.
I did not audit the original external proofs in full.

After my direct checks I compared [R1654](Yin_R_G1654_v1.md#finding) for the radial argument and Euler products and [R1653](Yin_R_G1653_v1.md#finding) for the derivative, cut, determinant, arithmetic and Salem endpoint.
I also compared [R1530](Yin_R_G1530_v1.md#finding) for the interval and sweep normalizations, [R1631](Yin_R_G1631_v1.md#finding) for the powered lists and smoothing, [R1563](Yin_R_G1563_v1.md#finding) for full-power extraction and [R1522](Yin_R_G1522_v1.md#finding) for the Euler recursion.
Their relevant findings and source checks agree at these scopes.
I used the fixed mathematical sections above, including the actual v25 endpoint argument, independently of later assessment prose.
No argument requires v27 as its own premise.

This finding covers the eight v27 sections below as one proof, including both endpoint constructions.
It gives no uniform error as \(\lambda\uparrow h_0\), no vanishing-measure construction at linear degree, and no existence or exclusion of the hypothetical Salem sequence.
It leaves the [unrestricted Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) unresolved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0858 v27 statement](../../claims/Yin_C_G0858_v27.md#statement) | Lines 1–41 and the defining prescription below, both assertions, complex lower bound, integral attainment, rates, endpoints and limitations. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0858_v27.md#parameters) | Full definition of the tradeoff, choice of both parameters, transition, support, mass, continuity, collapse and (A). |
| [Finding](#finding) | [Potentials and lower bound](../../claims/Yin_C_G0858_v27.md#potential) | Both measures, jumps, endpoints, (10), (B), capacity normalization, radial extension, all occurrences and liminf. |
| [Finding](#finding) | [Quantiles](../../claims/Yin_C_G0858_v27.md#quantiles) | Equal masses, rounding, variations, truncation and the uniform estimates (C) and (D). |
| [Finding](#finding) | [Asymmetric minimum](../../claims/Yin_C_G0858_v27.md#signs) | Existence, (E), simple roots, integral and supremum costs, (F), harmonic propagation and (G). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0858_v27.md#interpolation) | (H), all orders in (I), both endpoint lists, real powers, cost and other conjugates. |
| [Finding](#finding) | [Integral correction](../../claims/Yin_C_G0858_v27.md#rounding) | Reciprocal terms, rounding, truncation, coefficient constants, residual ghosts, degree sum and exact congruence. |
| [Finding](#finding) | [Endpoints](../../claims/Yin_C_G0858_v27.md#endpoints) | Both endpoint fits, all larger rates, source comparisons and scope through line 352. |
| [Finding](#finding) | [C0858 v23](../../claims/Yin_C_G0858_v23.md#slit) | Meaning of the detached slit cost at half depth. |
| [Finding](#finding) | [C0858 v24](../../claims/Yin_C_G0858_v24.md#salem) | Salem signature, singleton fibers, power normalization and integrality only. |
| [Finding](#finding) | [C0858 v25 conventions](../../claims/Yin_C_G0858_v25.md#cuts) | Winding condition, capacity, Taylor sections, graph volume and coefficient minimum at rate zero. |
| [Finding](#finding) | [C0858 v25 inputs](../../claims/Yin_C_G0858_v25.md#powers) | Hypotheses, (2) and the precise integral minimum used at zero. |
| [Finding](#finding) | [Finite estimate](../../claims/Yin_C_G0858_v25.md#derivative) | (3) for complex entries of arbitrary degrees and repeated occurrences. |
| [Finding](#finding) | [Kernel and cut](../../claims/Yin_C_G0858_v25.md#periods) | Green normalization and (5) for the zero-rate coefficient minima. |
| [Finding](#finding) | [Minor bound](../../claims/Yin_C_G0858_v25.md#minors) | (A) for the two converging Salem labels and comparable lengths. |
| [Finding](#finding) | [Arithmetic estimates](../../claims/Yin_C_G0858_v25.md#arithmetic) | Dyadic crossing, size of the parameters, integral root, reflected log estimate and graph comparison. |
| [Finding](#finding) | [Integral minimum](../../claims/Yin_C_G0858_v25.md#integral) | Varying lengths, averaging and simultaneous integral rounding at zero. |
| [Finding](#finding) | [Salem cost](../../claims/Yin_C_G0858_v25.md#concentration) | Radial comparison and (7) for the actual pair of powers. |
| [Finding](#finding) | [C0858 v26 window](../../claims/Yin_C_G0858_v26.md#statement) | Matching input, \(H=h\), length, degree and measure conventions. |
| [Finding](#finding) | [Salem scale](../../claims/Yin_C_G0858_v26.md#degree) | Single exterior label and the attainable degree in (9) at zero measure only. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0858_v26.md#moments) | Integral recursion, inversion for the residual, Salem case of (A) and the zero-measure product. |
| [Finding](#finding) | [Radial inequality](../../claims/Yin_C_G0858_v26.md#rate) | Derivation of (F) before averaging and extension to the entire open Salem interval without a cost restriction. |
| [Finding](#finding) | [C0855 v7 intervals](../../claims/Yin_C_G0855_v7.md#intervals) | Branch, jump, mass and gap mean for the ordinary potential. |
| [Finding](#finding) | [C0855 v7 disk](../../claims/Yin_C_G0855_v7.md#disk) | Harmonic cancellation and (8)–(11) with geometric parameter \(h/4\). |
| [Finding](#finding) | [Classical attribution](../../claims/Yin_C_G0855_v7.md#sources) | SS25 at the equal-constant scope only. |
| [Finding](#finding) | [C0917 v41](../../claims/Yin_C_G0917_v41.md#applications) | Full-power integral root with \(p=2\), exponent \(b\) and trivial torsion corrections. |
| [Finding](#finding) | [C0917 v22](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral exponents and finite division in constant-one series. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original total measure and degree. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary zeros. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson kernel, mass and reproduction for the harmonic bounds. |
