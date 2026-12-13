---
author: Yin
---

# Independent review of the Frobenius carry and Gaussian cancellation ratios

<a id="finding"></a>
## Whole-proof finding for G0926 v25

At 2026-12-13T08:55 UTC I reached this finding for Yin on the [fixed candidate](../../claims/Yin_C_G0926_v25.md#statement), lines 1–239, SHA-256 `D86F9E0F1E95B74A0B9ACB632BD03A9DC73368D0F5E8F016E46278B08C236E5E`.
I was the independent reviewing agent and took no part in proof development.
I received the fixed text and review instructions without proposer discussion, defense or a development account.
I worked through the statements, proofs, required dependency arguments and source passages before comparing the project review findings on those inputs.

**I recommend acceptance of the entire argument at its stated scope.**
I found no mathematical gap, circular dependence or incorrect constant in (10), (11), the separate upper bound, the collision estimates or the two sufficient implications.
The derivation holds exactly when \(c\mid m\), and the Gaussian comparison holds for every divisor.
Neither polynomial lower bound is established.
This finding makes no adoption decision and covers neither a later revision nor completion of the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract).

### One order and two precisions

For the monic minimum of \(\alpha\), the map on coefficients induced by squaring the full root list has entries \(z_i^2+2H_i(z)\) with integral \(H_i\), by elementary symmetric functions modulo two.
It fixes integral vectors modulo two.
If two vectors agree modulo \(2^u\) for \(u\ge1\), their corresponding entries have even sum, so the squares agree modulo \(2^{u+1}\), as do the terms \(2H_i\).
The initial digit and \(k-1\) successive gains give [G0911 v1, (3)](../../claims/Yin_C_G0911_v1.md#digits) at \(p=2,\ a=2^{k-1}\), including \(k=1\) and repeated residue roots.
All-power degree preservation makes the two full lists the conjugate lists of \(\beta,\beta^2\).
Their minima \(Q,R\) have total logarithmic measures \(\nu,2\nu\), so they are distinct and coprime over \(\mathbb Q\).
For positivity, the [Kronecker argument](../literature/Smy08/Yin_U001.md#smy08-height-normalization) applies since conjugates of modulus at most one would give bounded integral coefficients for every full powered list and hence only finitely many powers, contradicting nontorsion.

Since \(Q(\beta^2)\equiv R(\beta^2)=0\bmod qO\), the presentation by \(Q\) gives substitution on \(O/qO\).
It fixes integer scalars and descends compatibly to all divisors.
Reducing the modulus leaves the generator \(\beta\) and the order unchanged.
At precision \(q\ge4\), substitution fixes \(2\) while squaring sends it to the distinct class \(4\).
Each \(G_l\) is a subring, and reflection identifies \(G_q\) with the kernel for the sum in v9.

The additive difference \(y-F_q(x)\) on \(G_m\) lands in \(mO/qO\).
Multiplication by \(m\) identifies \(O/cO\) with that group since \(O\) is torsion-free and \(q=mc\).
This proves lift independence and additivity, with kernel \(G_q\) and surjectivity witnessed by \((0,mz)\).
For lifts \(A,A'\) and differences \(mz,mz'\), the lift \(AA'\) is admissible for the product.
The quotient of \((A+mz)(A'+mz')-AA'\) by \(m\) is \(Az'+A'z+mzz'\).
Reduction modulo \(cO\) gives the two module terms via the ring map \(f\) and the additional term exactly as stated.
Testing \(w=w'=(0,m)\) makes the extra term \(m\bmod cO\), which vanishes exactly when \(c\mid m\) by the power basis.
Under that condition induction from \(j=1\) gives the power rule, and setting \(j=c\) kills the result in \(O/cO\).
This justifies \(\kappa(w^c)=0\) in the test window.
For \(m=1,\ c=q\), the element \((0,1)\) instead has carry one at every positive power.
At \(m=q\) the target is the zero ring and the carry vanishes identically.

### Graph slopes and the Gaussian input

The two copies admit the required common metric by using orthogonal real and complex embedding blocks and rescaling volume.
For every allowed metric the map \(y-F_l(x)\) is onto \(O/lO\) by varying \(y\).
Thus the rank is \(2d\), the volume is \(l^d\), the dual volume is \(l^{-d}\) and the mean slope is \(s_l=\tfrac12\log l\).
Substitution gives \(F_lT=T^2F_l\), and \(\beta^{-1}\in O\) gives the same intertwining for their inverses.
The normal automorphism on the graph has expansion \(M\) by summing positive log moduli on the two full eigenvalue lists.
The rational span is the whole product.
The coprime minima give both coordinate projectors as rational polynomials in the automorphism, and each summand is simple.

Inversion has no fixed conjugate, so \(d\) is even.
The \(d/2\) even powers through \(\beta^{d-2}\) are part of the free power basis modulo \(l>1\).
Consequently the first primitive axis intersection has index \(\lvert\operatorname{im} F_l\rvert\ge l^{d/2}\), and the second is \(lO\) of index \(l^d\).
At \(l=1\) both indices are one.
Neither axis can be a proper vertex since the average rise to such a vertex is strictly below \(s_l\).
This extends the [v9 axis argument](../../claims/Yin_C_G0926_v9.md#scaled-lattice) directly to the reduced maps on this same order, without inverting them.

I checked the simultaneous crossing estimate in [v1](../../claims/Yin_C_G0926_v1.md#crossings).
Bounded integral wedges and saturation give attained rank minima, and projection followed by saturation gives submodularity of log volume.
Minimizers after subtracting a slope times rank give the nested vertices, and lifting sublattices proves semistability on each segment.
In the common basis for the two flags the positive increases of permutation positions count each cut with multiplicity \(r_i\).
Selecting precisely those positions in one exterior power uniquely maximizes the increase.
Triangular factors cannot raise weight, so only their diagonal blocks act on this component.
Its decomposable factors have a nonzero integral scalar in primitive generators by integrality of the minors.
Passing to orthogonal lifts preserves the component, whose norm is at least the exponential of the weighted sum of jumps by the primal and dual segment bounds.
Thus each proper cut here has \(r_i\ge1\) and the range is at most \(M\), also for a single segment.
The least slope is at least \(s_l-M\), and every rank-\(r\) orthogonal quotient by a primitive kernel has log volume at most \(r(s_l+M)\) by the terminal polygon bound.
A primitive rank-\(r\) dual sublattice is the dual of the quotient by its annihilator, so its log volume is at least \(-r(s_l+M)\).
Saturation can only lower volume, giving the asserted dual least slope for all sublattices.

I accept [LRR26, arXiv:2610.29238v2, Corollary 4.4, (4.6)](https://arxiv.org/pdf/2610.29238v2#page=19) as an external input.
I checked the conventions on pp. 1–2 and the statement and proof passage on pp. 19–20.
The weak stability condition is on the lattice being summed, with every sublattice volume measured in its own span.
The torus in the comparison is formed using its dual.
At time \(1/(4\pi r^2)\) the eigenvalues \(4\pi^2\|v\|^2\) give the prescribed Gaussian weights, and the Gaussian spectrum with spacing \(2\pi/e\) gives the exponent \(1/(2er^2)\).
The estimate holds for every \(r>0\).
The standing dimension convention is \(h\ge2\), met in both applications since \(h=2d\ge4\).
Even the rank-one reading of lines 114–115 follows by applying (4.6) to two orthogonal copies of the rescaled rank-one lattice, whose spacing is at least one, and taking square roots.
I did not re-audit the full proof of Theorem 1.1 or Milman's comparison.

A least slope at least \(\log\gamma\) gives volume at least \(\gamma^j\) in every rank \(j\), so division by \(\gamma\) gives weak stability in the span.
At \(r=t/\gamma\) the logarithmic bound is \(h\psi(\gamma^2/(2et^2))\).
For \(G_q\), taking \(t=\sqrt N\tau\) and \(\gamma=\sqrt q\,e^{-M}\) gives the exponent \(qe^{-2M}/(2eN\tau^2)\) and prefactor \(2\) after division by \(d\).

### Projection, duality and constants in (11)

The product law has common denominator \(\Theta_\tau(G_m)^N\).
By the additive kernel identity the two events have masses proportional to \(\Theta_\tau(\mathcal M)\) and \(\Theta_\tau(\mathcal K)\).
The all-zero tuple gives positive probability, and inclusion gives \(R_N\ge1\).
At \(N=1\) the denominator lattice is zero and \(R_1=\Theta_\tau(G_q)\).

Write \(L=G_m\) and \(n=2d\).
For \(N\ge2\) the first \(N-1\) entries parametrize \(\mathcal K\) in the basis of differences \(e_i-e_N\) tensored with \(L\).
Thus its span is \(E\), and its kernel description gives primitivity in \(\mathcal M\).
The diagonal isometry has adjoint \(w\mapsto\sum_iw_i/\sqrt N\), whose image on \(\mathcal M\) is \(D=G_q/\sqrt N\) by using just one nonzero entry.
The difference basis has Gram matrix \(I+\mathbf1\mathbf1^t\) of determinant \(N\), and \(\mathcal M\) has index \(c^d\) in \(L^N\).
These give independent volume checks
\[
 \operatorname{vol}\mathcal K=N^d m^{d(N-1)},\qquad
 \operatorname{vol}D=q^d N^{-d},\qquad
 \operatorname{vol}\mathcal M=m^{dN}c^d
   =\operatorname{vol}\mathcal K\,\operatorname{vol}D.
\]
The dual covolumes in their respective spans are the reciprocals, in particular \(\operatorname{vol}\mathcal K^*=N^{-d}m^{-d(N-1)}\) and \(\operatorname{vol}D^*=N^d q^{-d}\).

In rank \(b\), unfolding the Gaussian on a fundamental cell gives Fourier coefficients \(s^b e^{-\pi s^2\|y\|^2}/\operatorname{vol}J\) at \(y\in J^*\).
Polynomial counting growth and Gaussian decay justify absolute convergence.
Positivity gives the centered maximum on translates and the zero shift gives duality.
I checked [v5](../../claims/Yin_C_G0926_v5.md#duality) against the [one-dimensional transform](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) at parameter \(s^{-2}\) and [periodization](../../claims/Yin_C_G0914_v26.md#uniform).
For attribution I also checked [Tao09, §3, Exercises 41 and 54](../../literature/pdf/Tao09/fourier-transform-20090406.html), with a lattice basis change for the integer-lattice formula.
The rank-zero mass is one.

Each fibre over \(D\) has parallel coordinates in a translate of \(\mathcal K\), so the centered maximum gives the [v8 projection inequality](../../claims/Yin_C_G0926_v8.md#graded) and \(R_N\le\Theta_\tau(D)\).
In the other direction the rank difference \(n\) gives the duality prefactor \(\tau^n/\operatorname{vol}D\).
An element of \(E^\perp\) pairs integrally with \(\mathcal M\) exactly when its diagonal coordinate pairs integrally with \(D\).
Retaining this part of \(\mathcal M^*\) gives the factor \(\Theta_{1/\tau}(D^*)\), where \(D^*=\sqrt N\,G_q^*\).
Duality on \(D\) absorbs the prefactor and gives
\[
 \frac{\Theta_{\sqrt N\tau}(G_q)}{\Theta_{1/\tau}(\mathcal K^*)}
 \le R_N\le\Theta_{\sqrt N\tau}(G_q).
\]
No independence of orthogonal coordinates within a lattice fibre is assumed.

Projection of \((L^*)^N\) into \(E\) pairs integrally with \(\mathcal K\).
Conversely, testing \(z\in\mathcal K^*\) on the differences above gives \(z_i-z_N\in L^*\).
Projecting the tuple of these differences with last entry zero recovers \(z\).
The first \(i\) projected coordinate vectors have Gram determinant \((N-i)/N\) by the single exceptional eigenvalue.
The successive lengths are therefore \(b_i=\sqrt{(N-i)/(N-i+1)}\), with minimum \(1/\sqrt2\) and product \(1/\sqrt N\), consistent with the dual volume.
Unique \(L^*\)-coordinates make each initial sum primitive.
Its new orthogonal quotient is \(b_iL^*\) because projection acts only in the coordinate factor.
Iterating the fibre bound gives \(N-1\) factors, each bounded by \(\Theta_{\sqrt2/\tau}(L^*)\) by monotonicity.
With \(\gamma=e^{-M}/\sqrt m\) the exponent is \(\gamma^2/(2e(\sqrt2/\tau)^2)=\tau^2 e^{-2M}/(4em)\).
The rank factor is \(2(N-1)\) after normalization, proving (11) together with the separate bound above.
The multiplicative identity plays no role here.

### Collision entropy and the two sufficient implications

For either \(W_1\) or its additive image, symmetry turns the probability of zero sum of two independent copies into the sum of squared atom masses.
These probabilities are positive and at most one, so the logarithm of the ratio is exactly the displayed difference of collision entropies in nats.
At \(\tau=2\sqrt m\), the zero dual term gives \(\Theta_\tau(G_m)\ge\tau^{2d}/m^d=4^d\).
The collision probability is at most the largest atom \(1/\Theta_\tau(G_m)\), giving \(H_2(W_1)\ge d\log4\).

Only the maximal dyadic choice of \(q\) and the associated power and measure bounds come from [v9](../../claims/Yin_C_G0926_v9.md#dyadic-window).
The width here is \(2\sqrt m\), distinct from \(q^{1/4}\) there.
Eventually \(q\ge4\) and \(q\le\mu^{-1/2}<2q\), so \(q\to\infty\), \(1/(4q^2)<\mu\le1/q^2\) and \(2M=3q\mu\le3/q\).
For even and odd \(k\) respectively, \(m=\sqrt q\) and \(m=\sqrt{2q}\), with \(c\mid m\) in both cases.
Eventually \(e^{-2M}\ge1/2\).
At \(N=2\) the exponent is \(qe^{-2M}/(16em)\ge\sqrt q/(32e\sqrt2)\).
For \(x\ge\log2\), \(2\psi(x)\le 2e^{-x}/(1-e^{-x})\le4e^{-x}\), giving the asserted \(c_0\) and multiplier.
For \(1\le N\le q^{1/2-\epsilon}\) the exponent is \(qe^{-2M}/(8emN)\ge q^\epsilon/(16e\sqrt2)\).
These bounds are uniform over degree and allowed metric.
For fixed \(A>0\) and fixed \(0<\epsilon<1/2\), \(q^\epsilon/\log q\to\infty\), so even a lower bound \(q^{-A}\) on the specified subsequence is incompatible with the corresponding upper bound.

Failure of the full gap supplies integer polynomials \(P_i\) with \(0<m(P_i)\to0\).
Discard zero roots and factor each polynomial with multiplicities and content retained.
Below multiplicative measure two, content and the absolute leading and nonzero constant coefficients of each remaining primitive factor are one.
Some irreducible unit factor has positive total logarithm no larger than the original.
If a power drops the degree, take the norm to the power field.
All extensions of each embedding of that field give the same modulus on the unit.
Grouping them shows the new total logarithm is the old one divided by the degree of the power field over the field generated by the norm.
It stays positive, the norm stays a unit and the degree strictly drops.
Thus [G0231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) supplies the required all-power endpoint.
I checked and accept [Smy71, theorem, p. 169](../../literature/pdf/Smy71.pdf#page=1) at statement and applicability depth, as recorded in [Smy08, §5.1, (15)](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number).
Eventually the endpoint is different from zero and one and has multiplicative measure below the real root greater than one of \(X^3-X-1\), hence is reciprocal.
This uses no preservation of reciprocity by the norm and no degree normalization.
I did not re-audit Smyth's original proof.
The universal quantifier over shrinking sequences therefore suffices even though the subsequence, metric and permitted \(N\) can be selected on that sequence.

The right side of (11) at this width is \(2(N-1)\psi(e^{-2M}/e)\), bounded below by \(2\psi(1/e)>0\) for \(N\ge2\).
This concerns the error **bound**.
The actual normalized difference on the left is at most \(d^{-1}\log\Theta_{\sqrt N\tau}(G_q)\), which itself tends to zero in the test range.
The test uses the upper bound on \(R_N\) alone.
The power identity locates elements of the kernel without bounding their sampling weights or representation counts.
Indeed even the scalar pairs \((r,r)\) for integers \(r\) occur in the support and have unbounded multiplication norms.
No step uses the power-sum estimates of v24 or derives the missing entropy loss.

### Source completeness and prior findings

I found no unresolved source premise or attribution issue for these uses.
For the locally proved filtration and common basis steps I checked the [Gra84 conventions and finite fibres](../literature/Gra84/Yin_U001.md#gra84-u001) and [Tay92, April 2021 edition, pp. 28–30, Theorem 5.2](../../literature/pdf/Tay92--april2021.pdf#page=36).
The latter supplies a common apartment after refining the rational flags.
The quantitative crossing estimate is the project deduction in v1.
The collision calculation is a direct identity for independent copies.

After my own checks I compared [R1491](Yin_R_G1491_v1.md#finding) and its [source correction](Yin_R_G1491_v1.md#source-recheck), [R1584](Yin_R_G1584_v1.md#finding), [R1605](Yin_R_G1605_v1.md#finding) and [R1606](Yin_R_G1606_v1.md#finding) on the slope, Gaussian, projection and one-order arguments respectively.
I also compared [R1126](Yin_R_G1126_v1.md#finding), [R0562 v1967](Yin_R_G0562_v1967.md#finding) and the [R0515 self-review](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) on reduction, digits and descent, and [R0786](Yin_R_G0786_v1.md#primitive-model-current-independent) and [R1462](Yin_R_G1462_v1.md#finding) on the Fourier inputs.
They agree at the inspected interfaces.
I rely on no earlier finding for the new carry, dual lattice or window calculations.
This is a mathematical review of the fixed text, with no proof-assistant verification or new verdict on unrelated parts of its inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Full statement](../../claims/Yin_C_G0926_v25.md#statement) | Entire fixed text, all hypotheses, definitions, conclusions, constants, implications and limits. |
| [Finding](#finding) | [Carry](../../claims/Yin_C_G0926_v25.md#carry) | Ring sign, reflection, lift independence, exact additive quotient, all divisors and endpoints. |
| [Finding](#finding) | [Derivation](../../claims/Yin_C_G0926_v25.md#derivation) | Module action, (10), correction term and power rule with their divisibility scopes. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0926_v25.md#comparison) | Both sides of (11) and separate upper estimate for every allowed metric, divisor, sample count and width. |
| [Finding](#finding) | [Graph slopes](../../claims/Yin_C_G0926_v25.md#slopes) | Graph and axis indices, invariant cuts, dual quotients and scaled Gaussian estimates. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0926_v25.md#sum) | Exact event ratio, rank-zero case, primitivity, covolumes, diagonal dual and both directions. |
| [Finding](#finding) | [Zero-sum dual](../../claims/Yin_C_G0926_v25.md#dual) | Projected dual, Gram determinants, successive quotients, widths and normalized error constant. |
| [Finding](#finding) | [Collision test](../../claims/Yin_C_G0926_v25.md#test) | Entropy identity and floor, dyadic window, both exponential rates, reduction and subsequence quantifiers. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0926_v25.md#limits) | Error bound versus actual difference, carry of powers in the window and missing lower bounds. |
| [Finding](#finding) | [G0911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) at the dyadic powers and reduction from small positive total measure only. |
| [Finding](#finding) | [G0904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Coefficient contraction at two with arbitrary residue multiplicity. |
| [Finding](#finding) | [G0231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Unit norm descent, degree drop and exact measure change. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-u002) | Nonreciprocal threshold only, with the primary statement checked. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on p. 169 and applicability to the descended unit. |
| [Finding](#finding) | [G0926 v1 definitions](../../claims/Yin_C_G0926_v1.md#statement) | Normality, total expansion, polygon slopes and crossing ranks. |
| [Finding](#finding) | [v1 filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Vertex and quotient bounds, saturation and duality. |
| [Finding](#finding) | [v1 crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous estimate (1) with all proper cuts noninvariant. |
| [Finding](#finding) | [v5 Gaussian law](../../claims/Yin_C_G0926_v5.md#gaussians) | Weights, support, real spans and rank zero. |
| [Finding](#finding) | [v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | Fourier coefficients, centered maximum, exact dual mass and zero frequency. |
| [Finding](#finding) | [v8 projection](../../claims/Yin_C_G0926_v8.md#graded) | Primitive fibre inequality at arbitrary positive scale only. |
| [Finding](#finding) | [v9 experiment](../../claims/Yin_C_G0926_v9.md#statement) | Same powered order with exponent index \(k-1\). |
| [Finding](#finding) | [v9 substitution](../../claims/Yin_C_G0926_v9.md#substitution) | Ring map, intertwining, singularity and free image coordinates. |
| [Finding](#finding) | [v9 graphs](../../claims/Yin_C_G0926_v9.md#frobenius-lattices) | Unit-scale graph and reflected additive kernel. |
| [Finding](#finding) | [v9 axes](../../claims/Yin_C_G0926_v9.md#scaled-lattice) | Axis argument and applicability after reduction on the same order. |
| [Finding](#finding) | [v9 weak stability](../../claims/Yin_C_G0926_v9.md#weak-stability) | Sublattice volume convention and full rank in the span. |
| [Finding](#finding) | [v9 external input](../../claims/Yin_C_G0926_v9.md#external) | LRR26 v2, Corollary 4.4 (4.6), hypotheses, all widths, normalization and new scalings. |
| [Finding](#finding) | [v9 window](../../claims/Yin_C_G0926_v9.md#dyadic-window) | Dyadic precision, powered measure and endpoints only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and scope of the sufficient implications only, with no completion review. |
