---
author: Yin
---

# Independent review of positive zero depths for one Laurent denominator

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T01:41 UTC I completed the independent review of [C0917 v71](../../claims/Yin_C_G0917_v71.md#statement), working text lines 1–291, SHA-256 `9956E6523E557524A8D27CB3D107B9D1273BD6FACDB33702166BC2FD59178CDD`.
**I found no mathematical gap in (2) or (3) under the stated hypotheses, including (1).**
I recommend acceptance for one extracted pair on one subsequence, with the full list at the original scale and negative occurrences alone at later scales.
The required independent review and adoption of v70 are in place as detailed below.
This finding records my review only and makes no Claim or Task decision.

I reviewed for Yin as a separate Codex agent outside proof development and repair.
I received the fixed candidate, review instructions, rules and necessary inputs, with no proposer discussion or defense.
I formed my findings from the proof and its mathematical premises before consulting the earlier dependency findings.
I checked the entire written argument, including the asserted applicability of v58, without proof-assistant verification.

### Signed hypotheses and the use of v70

I read [v70](../../claims/Yin_C_G0917_v70.md#statement) at SHA-256 `950413FD1F4FEECEFB8115422D076322D7B6E6A413E466C1A5A5ECEE7F71A90B`, lines 1–234 before assessment.
The hypotheses include positive integral \(N_i,m_i\), real Taylor coefficients of the holomorphic pair, the uniform lower bound at zero for \(B_i\), the Hardy bound with probability arclength and the meromorphic identity modulo holomorphic functions on the punctured disk in v70 (2).
Here \(D_i=N_i/\log b_i\ge1,\ b_i\to\infty,\ m_i/D_i\to\infty,\ m_i/N_i\to0\), and the integer series is used only through its prescribed coefficients below \(m_i\).
At a listed \(a\) the polar coefficient is \(-a^{1-N_i}\sum_{z_{i,l}=a}\epsilon_{i,l}/(b_i N_i)\).
Thus even with repetitions each actual pole is simple, the full list dominates its order, and cancellation can erase a pole.
The clearing order required of \(B_i\) is at least the **total** number of occurrences at \(a\), even in the last case.
Extra zeros and empty lists cause no change.

The two uses of v70 are its single bounded-length integral pair in (3) and its local calculation (5), including normalization and the polynomial test.
For the first I checked the following interfaces.

* The real common multiplier in [v40](../../claims/Yin_C_G0917_v40.md#entropy) comes from \(1/(1+g_r)\) with \(\Re g_r\ge |A_i(r\,\cdot)|\) by Poisson averaging.
  Compact convergence preserves both supremum bounds, real coefficients and, since the original Blaschke products have norm one, \(|B'_i(0)|\ge c_0=\inf_i|B_i(0)|/(1+H)>0\).
  The multiplier preserves the meromorphic quotient and all required lower bounds on clearing orders.
  For \(B'_i A'_i,(B'_i)^2\) the combined squared coefficient sum is at most two by circle integration.
  In [C0147 v199](../../claims/Yin_C_G0147_v199.md#entropy) use threshold \(c_0^2/2\), hence mesh \(c_0^2/8\).
  The finite retained lists have entropy below that of the digits by (4)–(6) there, and the discarded tails cost less than \(c_0^2/4\) per coefficient by (7).
  The rounding and restoration cost less than \(3c_0^2/8<c_0^2/2\), giving v70 (6) with length bounded independently of the locations.
  Removing the common monomial and using integrality at zero forces \(Q_i(0)\ne0\).
* A failure for one fixed multiple of the scale gives a first discrepancy at order \(d_i=O(D_i)\), with \(1\le d_i<m_i\) eventually.
  Truncation through \(d_i\) preserves the tested coefficient.
  With primes suppressed on the normalized pair, [v69 (2)](../../claims/Yin_C_G0917_v69.md#residual) gives the bounded \(H_i\) of v70 (7) by the product rule and division by \(z^{d_i}\).
  Its constant is \(B_i(0)Q_i(0)(1+d_i/N_i)[z^{d_i}](Q_iK_i-P_i)\).
  The radius \(\exp(-1/(i(1+d_i)))\) changes fixed character powers by \(o(1)\) since their indices are \(O_\gamma(d_i)\), and \(d_i/N_i\to0\).
  Thus \(S_i=B_iH_i\) and \(z^{-d_i}B_iE_i\) meet the circle condition of [v68](../../claims/Yin_C_G0917_v68.md#statement).
* For every local limit on its strict chain, \(B\equiv0\) gives zero numerator, and bounded \(d_i/R_i\) gives divisibility of \(H\) by \(q\) directly from (7).
  Otherwise extract \(R_i=o(d_i)\).
  At a zero of \(q\) of order \(m\), let \(a\) be the order of \(B\) and \(e\) the balanced degree below, so \(2e\le a\).
  Conjugating by \(z_i^{-d_i}\) gives the coefficient \(1+d_i/N_i\) in (8) and the extra exponent \(d_i v_+/R_i=o(N_i/R_i)\).
  The polynomial adjoint test with \(C_i^-T_i f\) annihilates the cleared primitive and rational term.
  All moments of \((s-s_0)^{e+m}H/(Bq^2)\) vanish on the isolating circle, giving \(\operatorname{ord}H\ge a+m-e\) unless \(H=0\).
  This suffices for \(BH/q\) on every specified limiting sequence since further extraction preserves the specified limit.
  The mean in v68 (2) now gives a leading term of modulus at least \(c_0^2\), contradicting v70 (6).
  No splitting assumption from v69 enters.

### One extraction and one integral resultant

Restrict first to the infinite set in (1).
Capping the first disagreement at \(m_i\), also for exact agreement, gives an order at least \(\lfloor A D_i\rfloor\) eventually for every fixed \(A>0\).
The loss on division by \(D_i\ge1\) is at most one, so this ratio diverges.
Bounded integral length fixes both ordered coefficient lists after extraction.
Take limits of all exponent ratios in \([0,\infty]\) and shorten to the first discarded order if needed.
There are finitely many discarded sequences, all with divergent ratios.
The surviving constants satisfy \(P_i(0)=Q_i(0)K_i(0)\ne0\) before reduction.

Diagonal stabilization of the countably many integral combinations gives a translation-invariant total order modulo eventual equality.
This finitely generated group is torsion-free, hence free, and evaluating representatives of a basis recovers all the retained exponent sequences eventually.
Every fixed element has image \(O_\gamma(D_i)\), and fixed finite supports and comparisons are eventually preserved.
The integral Laurent ring is factorial by polynomial factorization and localization.
Least exponents add, so normalizing the gcd to start at zero leaves both quotients starting at zero.
It specializes with nonzero constant and hence cancels in \(\mathbb Q[[z]]\) without shortening the horizon \(h_i\).
The reduced pair remains integral, of degrees \(O(D_i)\), with a new fixed bound \(L\ge2\) on each length.
It is also coprime over the rationals.

At the first stage the ratios on a basis have finite limits after extraction.
Even when \(\lambda_0=0\), the next basis maximum is \(o(D_i)\) if needed.
Each later maximum is eventually at least one, and the vector of basis images divided by this maximum has sup norm one.
The limiting map is nonzero and nondecreasing, its image is free, and its kernel splits off with smaller rank.
A basis of that kernel has images little-oh of the preceding scale.
A bounded scale forces trivial kernel by integrality and eventual nonvanishing.
This gives a single finite chain with at most one repeated group, without applying the strict-chain theorem of v68 to a repeated group.

Write \(r=\operatorname{rank}\Gamma\) and \(q_0\) for the initial scalar of the reduced \(Q\).
In positive rank, separating both supports by a primitive coordinate makes the end coefficients Laurent monomial units over the rational base.
The nonzero resultant in that coordinate persists over \(\mathbb C\), excluding any common hypersurface, including one from the base.
Rank zero or one gives no common torus zero.
In higher rank every geometric component of the common locus is defined over \(\overline{\mathbb Q}\) and has dimension at most \(r-2\).
A shared nontorsion root \(x\ne0\) would give a point \(x^{u_i}\) there, with \(u_i\) the basis images.
[BMZ07, Theorem 4.1](../../claims/Yin_C_G0345_v236.md#source) with all twists one forces \(x^{b\cdot u_i}=1\), hence \(b\cdot u_i=0\) for a nonzero integral \(b\) from a fixed finite set across all components.
Eventual strict signs exclude every such relation.
Removing every cyclotomic factor with multiplicity removes all possible common torsion roots and leaves \(G_i(0)=\pm q_0\ne0\).

Put \(d=\deg P_i,\ n=\deg G_i,\ a=\operatorname{lc}(G_i)\).
In ascending coefficient order take first the \(n\) shifts of \(P_i\), then the \(d\) shifts of \(G_i\).
Over a splitting field reduce the first columns modulo \(G_i\) by the last ones.
The high-degree block has determinant \(a^d\), and the low block is multiplication by \(P_i\) modulo \(G_i\).
On each root block of length \(b\) its diagonal is \(P_i(x)\) repeated \(b\) times.
Thus the original integer determinant is exactly the nonzero product in (4), also for a constant polynomial by the empty-block convention.
For complex roots, counting multiplicity,
\[
  0\le \log|\mathcal R_i|+\sum_x\log^-|P_i(x)|
    =d\log|a|+\sum_x\log^+|P_i(x)|
    \le n\log L+d\,m(G_i)\le(n+d)\log L .
\]
Here \(|P_i(x)|\le L\max(1,|x|)^d\), removal preserves measure, and \(m(Q_i)\le\log L\).
Both terms on the left are individually nonnegative by integrality and nonvanishing.
No length estimate for \(G_i\) is required.

### Every finite prime

Eventually \(h_i>\deg P_i\) and both supports specialize injectively.
If any prime divided all coefficients of \(Q_i\), the congruence with the integral \(K_i\) would make it divide every coefficient of \(P_i\) too.
This contradicts integral coprimality before specialization.
Thus \(Q_i\) is primitive simultaneously at every prime for all such indices.

Fix \(p\) and extend \(|p|_p=p^{-1}\) to a splitting field.
The coefficient maximum is multiplicative by scaling to nonzero reductions and multiplying over the residue field.
The removed factors are monic with unit constant, so \(G_i\) has norm one and
\[
 |a|_p\prod_{|x|_p>1}|x|_p=1,\qquad
 \prod_{|x|_p<1}|x|_p
 =\frac{|G_i(0)|_p}{|a|_p\prod_{|x|_p>1}|x|_p}=|q_0|_p.
\]
Write \(P_i-Q_i K_{i,<h_i}=z^{h_i}E\) with \(E\in\mathbb Z[z]\).
At a small root of \(G_i\), hence of \(Q_i\), this gives \(|P_i(x)|_p\le |x|_p^{h_i}\), requiring no evaluation of an infinite series.
At roots with \(|x|_p=1\) the bound is one and at larger roots it is \(|x|_p^d\).
Including the leading factor in the same determinant gives
\[
  |\mathcal R_i|_p\le
  \left(|a|_p\prod_{|x|_p>1}|x|_p\right)^d |q_0|_p^{h_i}
  = |q_0|_p^{h_i}.
\]
Thus \(v_p(\mathcal R_i)\ge h_i v_p(q_0)\), with no extension-degree multiplier.
A prime dividing the fixed \(q_0\) would imply \(\log|\mathcal R_i|\ge h_i\log p\), contradicting (4).
This covers a nonunit leading coefficient and empty root products and proves the initial scalar assertion.

### Original scale, the length constant and positivity

The congruence with \(P_i/Q_i\) survives \(1+\partial/N_i\) since it acts diagonally and \(h_i\le m_i\).
At \(R_i=D_i\) we have \(h_i/R_i\to\infty\) and \(N_i/R_i=\log b_i\to\infty\).
All hypotheses of [v37](../../claims/Yin_C_G0917_v37.md#statement) for the weighted comparison and boundary integral hold with the **original** \(A_i,B_i\).
In particular the homomorphisms eventually separate each nonzero difference, the limiting weights are nonnegative on both supports and the degree cost is \(C_1D_i\).
The residual in v37 (4) has expected size \(O(e^{-v h_i/D_i}+D_i/N_i)\) and vanishes in probability locally uniformly by disk averaging.
For the boundary integral, each original factor has mean negative logarithm at most \(v/D_i\) at radius \(e^{-v/D_i}\).
The truncation at height \(T\) in [v37](../../claims/Yin_C_G0917_v37.md#blaschke) costs at most \(TC_1v\) besides \(T\) times the expected residual.
Taking the index limit first, then \(v\downarrow0\), then \(T\uparrow\infty\) gives \(\int |P/Q|\le H\).

For the full pair [v36](../../claims/Yin_C_G0917_v36.md#coprime) gives almost sure absence of common restriction zeros even with tied weights.
Indeed the separating resultant permits arbitrarily close complex parameters without common zeros, and the product over the zeros in each isolating rational disk is holomorphic in parameters by the power sums.
Its zero set on the torus arcs is null.
In [v37 (6)](../../claims/Yin_C_G0917_v37.md#transfer) the limiting product \(Bpq\) then has order count \(\ell+k\) on a disk with \(k\) denominator zeros and \(\ell\) clearing zeros.
The approximating \(q_i^2 A_i(z_i)\) has that count, leaving \(\ell-k\) numerator zeros and at least \(k\) actual poles after cancellation.
The full list dominates them, giving the stage-zero inequality by the averaging formula below.
Only the final total-mass estimate of v37 needs \(\phi(v)\le v\).
The weighted comparison and lift equality hold for all the tests in (3).

If \(Q\) were constant it would now be \(\pm1\).
Each of the \(t\) nonzero integral coefficients of \(P\) has modulus at most \(\int |P|\le H\).
The specialized frequencies are eventually distinct, and the circle integrals of the continuous absolute values converge to the Haar integral by character averaging.
[JKS24, Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) and periodicity give
\[
     26H\ge\sum_{l=1}^t\frac{1}{l+1}\ge\log((t+2)/2).
\]
Thus \(\ell(P_i)\le Ht\le 2H(e^{26H}-1)\le 2(1+H)e^{26H}\).
Eventually \(h_i>CD_i\), also for nonintegral \(CD_i\), contradicting (1).
This excludes rank zero and gives at least two terms of \(Q\).

For [v58](../../claims/Yin_C_G0917_v58.md#torus), a nonreciprocal irreducible factor \(H\) and \(H(X^{-1})\) vanish together on its torus zeros.
For a reciprocal factor the twist makes it real locally, and a smooth zero with \(P\ne0\) would give a divergent transverse integral of \(1/|t|\).
The singular locus is covered by intersection with a coprime partial derivative after a monomial shift.
Thus all torus zeros lie in a fixed algebraic set of codimension at least two, even with repeated factors.
Jensen gives nonnegative measure, and equality would force a cyclotomic factor in a nonconstant monomial by [Boy81, §5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7).
Taking a primitive monomial coordinate and a suitable root of unity gives a compact codimension-one fiber of zeros.
By Fourier uniqueness this fiber is Zariski dense in its algebraic translate of dimension \(r-1\), a contradiction.
This proves \(m(Q)>0\) without presupposing the upper bound.

### Smaller scales and the signed local comparison

Fix one later stage and rectangle \(J_0\) with imaginary interval of length \(W\).
Now \(1\le R_i=o(D_i)\), \(h_i/R_i\to\infty\), \(t_i=N_i/R_i\to\infty\), \(\log b_i/t_i=R_i/D_i\to0\) and \(h_i=o(N_i)\).
Every lift counted in (5) comes from an interior root of \(G_i\), with nonzero numerator by (4).
Its expected number of copies in the rectangle is at most \(W/(2\pi R_i)\) by periodization.
Hence (4) bounds the expected loss by \(O_{J_0}(D_i/R_i)\).
Markov at \(\sqrt{h_i D_i}/R_i\) costs \(O_{J_0}(\sqrt{D_i/h_i})\).
The allowed loss divided by \(h_i/R_i\) also tends to zero.
Centered Jensen for \(B'_i\) at radius \(e^{-1/R_i}\) costs at most \(\log(1/c_0)/\log(1/\delta)\) for the second exclusion, including circle zeros.

With \(0<\delta<1\) fixed, any retained sequence with convergent subgroup phases admits a further extraction on which \(B'_i(z_i(s))\) converges locally uniformly to \(B\) by Cauchy estimates, with \(|B(1)|\ge\delta\).
Each omitted exponent had positive weight when first omitted, so its ratio to \(R_i\) tends to positive infinity.
Thus \(q_i\to q_{j,\chi}\) on compact sets in the half-plane.
No limit of the numerators or coprimality of truncated faces is needed.
For instance \(1+Y+X\) and \(1+Y+2X\) are coprime since their difference is the Laurent unit \(X\).
Their zero-weight faces coincide at \(1+Y\) for weights \(1,0\) on \(X,Y\).

At an interior zero \(s_0\) of order \(k\) of a nonidentically zero limit \(q\), choose the stated disk with radius \(\rho<\min(\pi/2,\Re s_0/3)\).
Then \(\alpha=2v_--v_+=\Re s_0-3\rho>0\).
The limiting boundary minima of \(q,B\) are positive.
Rouché on the disk and on smaller concentric disks gives \(k\) zeros of \(q_i\) tending to \(s_0\), and at most \(\operatorname{ord}_{s_0}B\) signed occurrences altogether, also tending to the center.
Indeed \(z_i'=-z_i/R_i\ne0\) and the period \(2\pi\mathrm i R_i\) precludes double counting one occurrence on the disk.
The normalized pair bounds \(F_i(z_i)\) on the boundary.

I checked [v70 (4)–(5)](../../claims/Yin_C_G0917_v70.md#balance) with these data.
Since \((z_i-a)'/(z_i-a)=-z_i/(R_i(z_i-a))\), the two minus signs give \(+z_i^{-N_i}/(b_i t_i)\) times the difference of the logarithmic derivatives of \(C_i^+,C_i^-\) modulo a holomorphic term.
Multiplication by \(b_i t_i z_i^{N_i}s^n\) and contour integration bound each fixed power-sum difference by \(O_n(\Delta_i)\), where \(\Delta_i=b_i t_i e^{-t_i v_-}\to0\).
At \(n=0\) integrality forces equal degrees.
Fix their bounded common value \(e\) on a subsequence.
Newton's recurrence through \(e\) gives coefficient differences \(O(\Delta_i)\), since the roots are bounded.
On the boundary \(C_i^-\to(s-s_0)^e\), so \(J_i=C_i^+/C_i^--1\) and \(J_i'\) are \(O(\Delta_i)\).
Replacing \(J_i'/(1+J_i)\) by \(J_i'\) therefore costs
\[
  O(e^{t_i v_+}\Delta_i^2/(b_i t_i))
     =O(b_i t_i e^{-\alpha t_i})=O(e^{-\alpha t_i/2}).
\]
Here \(\log(b_i t_i)=o(t_i)\).
For \(L_i=b_i^{-1}z_i^{-N_i}J_i\) and \(\eta_i=1/t_i\), differentiation gives
\(-(1-\eta_i\,d/ds)L_i=z_i^{-N_i}J_i'/(b_i t_i)\) and \(C_i^-L_i\) is holomorphic, including for \(e=0\).

The cleared residual in v71 has supremum at most \(2L^2+L^2(\deg P_i+\deg Q_i)/N_i=O(1)\).
Its order is at least \(h_i\) by the Taylor congruence and the quotient rule.
Division by \(z^{h_i}\) preserves this bound by taking circles tending to the unit circle.
On the chosen boundary division by \(B'_i(z_i)q_i^2\) now costs only a fixed factor.
Since \(\partial/N_i\) becomes \(-\eta_i\,d/ds\), combining both comparisons gives exactly the **sum** \(L_i+p_i/q_i\) in (6).
One can take \(c=\min(v_-,\alpha/2)>0\) eventually since \(h_i\le N_i\).

### The quotient including collisions

Suppose a failing subsequence has \(e<k\).
For a fixed polynomial \(f\) the finite sum \(g_i=\sum_{a\ge0}(-\eta_i)^a(C_i^-f)^{(a)}\) has bounded coefficients and telescopes to \(g_i+\eta_i g_i'=C_i^- f\).
The closed integral of the derivative of \(g_i(L_i+p_i/q_i)\) is zero.
Thus integration by parts in (6) transfers the derivative with the plus sign.
Both \(g_i U_i\) and \(f C_i^-L_i\) have zero integral by holomorphy, giving (7) with the same exponential rate.

The monic \(T_i\to(s-s_0)^k\) clears the full zero divisor in the disk.
On the circle \(U_i^*=q_i/T_i\) and its inverse are uniformly bounded, hence also inside by the maximum principle.
For the remainder in v71, Cauchy's formula gives, at interior \(y\),
\[
 V(y)-[V]_i(y)
   =\frac{T_i(y)}{2\pi\mathrm i}\oint
                  \frac{V(s)}{T_i(s)(s-y)}\,ds .
\]
The right side is a holomorphic multiple of \(T_i(y)\), so equality in the quotient includes all jets at a multiple zero.
The divided difference of \(T_i\) is a polynomial with bounded coefficients of degree at most \(k-1\) in each variable.
For \(V=C_i^-p_i/U_i^*\) the factor \(V/T_i\) equals \(C_i^-p_i/q_i\) on the contour, so the finitely many monomial tests in (7) bound every remainder coefficient by \(O(e^{-c h_i/R_i})\).

For multiplication by \([p_i/U_i^*]_i\), replacing \(s^e\) in the domain by \(C_i^-\) is triangular with diagonal one, including \(e=0\).
The corresponding column has the exponential coefficient bound.
Every other column is bounded by the contour formula with a bounded monomial multiplier since \(|p_i|\le L\).
The determinant is therefore \(O(e^{-c h_i/R_i})\) in fixed dimension \(k\).
The ideals \(((s-x)^{b_x})\) for distinct roots are pairwise comaximal.
On each local block multiplication is triangular with \(b_x\) diagonal entries \(p_i(x)/U_i^*(x)\).
This computes the same determinant without estimating a change of basis as roots coalesce.
Multiplication by the bounded product of the \(U_i^*(x)\) gives the upper bound in v71 line 247.
But (5) gives the lower bound \(\exp(-\sqrt{h_iD_i}/R_i)\) for that product of absolute numerator values, which exceeds any fixed multiple of \(e^{-c h_i/R_i}\) eventually.
This excludes every failing subsequence.
The comparison with [v62](../../claims/Yin_C_G0917_v62.md#resultant) concerns the monic basis change only.
Its distinct-root diagonalization would not suffice here.

### Averaging and the first moments

For each stage the restricted phase laws converge weakly to Haar probability since every nontrivial character has eventually zero average and finite trigonometric sums approximate continuous functions uniformly.
The identically zero restrictions are null by evaluation at zero as a Laurent polynomial in \(\chi\).
For the product test \(f=\phi\psi\) of v71, \(X_f\) with the stated zero convention is lower semicontinuous by persistence on disjoint disks, and \(Y_{i,f}\) is measurable by periodization.
At \(X_f>u\ge0\), finitely many contributing disks retain a sum of weighted minima greater than \(u\) even after shrinking for the extracted \(B\).
Failure of an eventual neighborhood for retained angles would give converging phases and a subsequence with \(Y_{i,f}\le u\), contradicting the disk counts on further extraction.
The increasing unions of these open neighborhoods by starting index cover \(\{X_f>u\}\).
Weak convergence, subtraction of the two discarded probabilities, passage to the increasing union and then \(\delta\downarrow0\) give the asserted probability inequality.
This uses no independence of the discarded sets and phases.
Integration over \(u\) and Fatou give the mean inequality.
These extractions test failures on the already fixed sequence for each rectangle and test, so the lower limits hold there simultaneously.

For a fixed face of positive rank, separate its support in one integral coordinate and shift to polynomial powers.
The term from exponent zero still supplies a coefficient of modulus one on every slice, possibly at a shifted degree.
If the degree span is \(d_0\), the slice mean lies between \(-d_0\log2\) by root expansion and \(\log L\).
The centered logarithm is a sum of at most \(d_0\) rotated or reflected terms \(\log|1-r e^{it}|\) for \(0\le r\le1\).
For \(r\ge1/2\) the squared modulus is at least \(2t^2/\pi^2\) on \([-\pi,\pi]\), and for \(r\le1/2\) the modulus is at least \(1/2\).
This gives a uniform logarithmic square integral and hence uniform integrability even at a degree drop or a unit root.
Haar translation handles imaginary shifts.
Uniform convergence of the finite sums at zero and infinity therefore gives \(U_j(0)=m(Q^{(j)})\) and \(U_j(+\infty)=m(Q^{(j+1)})\) as endpoint limits.
The smaller torus carries the induced Haar probability by restriction since the kernel splits.
A zero first map or a constant face contributes zero moment.

A zero of order \(k\) gives \(2\pi k\) times a point mass for the Laplacian of the log modulus by integrating around a shrinking circle.
The square bound permits averaging against \(\Delta f\), and \(\int\psi=1,\ \int\psi''=0\) give
\[
  \int\phi\,d\omega_j=2\pi\mathbb E X_f,\qquad
  2\pi\mathbb E Y_{i,f}
    =\frac1{R_{i,j}}\sum_{l\in I_{i,j}}\phi(R_{i,j}v_{i,l})
\]
where \(Y_{i,f}\) here counts the lifts of the entire list at stage zero and the negative list at later stages.
At stage zero use actual poles first and then enlarge to the full list.
Indeed the imaginary coordinates \(R_{i,j}(\theta-\arg z_{i,l}+2\pi n)\) for all integers \(n\) integrate with density \(1/(2\pi R_{i,j})\).
This proves the test inequality in (3) and represents the second derivative by a positive measure, locally finite by testing against smooth majorants of compact intervals.

For a smooth nondecreasing \(\sigma\) equal to zero up to one and one from two onward, take \(v\sigma(v/\epsilon)(1-\sigma(v/T))\), \(2\epsilon<T\).
The second derivatives on the two transition intervals have integrals \(+1,-1\) and uniformly bounded absolute integrals by rescaling.
The endpoint limits and monotone convergence thus give
\[
 \int_{(0,\infty)} v\,d\omega_j
      =m(Q^{(j)})-m(Q^{(j+1)}).
\]
The last face is the scalar \(\pm1\), so the sum telescopes to \(m(Q)\).
For fixed compact tests below \(v\), their depth intervals \([a_j/R_{i,j},b_j/R_{i,j}]\), \(0<a_j<b_j<\infty\), are eventually disjoint across the finite chain.
Each occurrence is charged at most its depth.
The sum of the lower limits is at most the lower limit of the sum, bounded by \(M_0\) using the full-list limsup.
Only then increase the tests to \(v\).
This proves the upper bound and gives \(m(Q^{(j)})\le m(Q)\) for every face.

Every face retains the initial scalar and the eventual order comparisons.
In [v36 (3)](../../claims/Yin_C_G0917_v36.md#reciprocity) the upper limit for specialized measures follows by weak convergence against the continuous majorants \(\max(\log|Q^{(j)}|,-T)\) and then taking \(T\to\infty\).
Since \(2^{1/8}<5/4<\theta\) for \(\theta^3-\theta-1=0,\ \theta>1\), eventually the specialized measures are below \(\log\theta<\log2\).
The root formula bounds the absolute leading coefficient by the multiplicative measure, so it is one.
Each monic irreducible then has multiplicative measure below \(\theta\) by additivity of the nonnegative logarithmic measures.
Smyth gives reciprocity for its nonzero roots other than one, with the factor \(z-1\) handled separately up to sign.
Injectivity on the support and its reflection lifts the identity, with scalar faces immediate.
This step uses no divisibility hypothesis on a zero face.

The full [v58 statement](../../claims/Yin_C_G0917_v58.md#statement) now applies with the same \(P,Q,u_i\) and \(W=M_0\).
The shortest nonzero relation tends to infinity, allowing an empty minimum in rank one.
Thus the specialization limit allows torus zeros, and the same bounded-relation argument on the codimension-two locus excludes nontorsion circle zeros eventually.
For the reciprocal twist, almost every coordinate circle misses that locus by projection, forcing even shift, constant sign almost everywhere by successive averaging and positive inversion sign.
The strict measure threshold and removal of cyclotomic factors then give the v58 factor conclusions, with no strict eventual bound by \(M_0\) inferred from equality of the limit.
If \(M_0=0\) the hypotheses are incompatible.
The proof requires no sparsity of original minimal polynomials or separation of roots.
It yields no uniform positive gap over varying \(Q\) and does not resolve [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Dependency status and source completeness

After my own checks I compared [R1599](Yin_R_G1599_v1.md#finding) with the signed input and its uses above.
The [selected v70 decision](../../claims/Yin_C_G0917_v70.md#decision-signed-principal-part-presentation) at 2026-12-13T01:37 UTC records `proved` and adopts that independent finding.
Taking lines 1–234 and undoing only the added Newton citation in line 95 in memory reproduced the 12,185-byte v70 digest above.
The added locator identifies the same recurrence.
The v70 condition is therefore discharged at the inspected scope.

I checked the required interfaces against [R1473](Yin_R_G1473_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding) for the collision, normalization and length calculation, [R1597](Yin_R_G1597_v1.md#finding) and [R1598](Yin_R_G1598_v1.md#finding) for the strict chain and residual, and [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding) and [R1582](Yin_R_G1582_v1.md#finding) for the Laurent, disk and fixed-pair results.
The earlier v68 condition in R1598 is covered by the [v68 decision](../../claims/Yin_C_G0917_v68.md#decision-successive-analytic-division).
The corrected Ronkin and v58 source locators in the present proofs agree with the inspected passages.
I use neither the pole exclusions of v40 nor the rotated construction in v51.

I found adequate source support at statement and applicability depth, without a new audit of the external proofs.
For the named calculations with no direct external locator in v71 I give the relevant identifications here.

* I checked the retained [BMZ07, §4, Theorem 4.1, pp. 20–21](../../literature/pdf/BMZ07.pdf#page=20), consistent with [R0562 v236](Yin_R_G0562_v236.md#finding), and the untwisted specialization in [ALS15, Theorem 3.1, p. 11](../../literature/pdf/ALS15--author.pdf#page=11).
  The bound depends on the component alone.
  I also checked [JKS24 v2, pp. 3–4](../../literature/pdf/JKS24.pdf#page=3) for the denominator \(l+1\) and full-period normalization, and [Boy81, §3 (12) and §5, pp. 457, 459](../../literature/pdf/Boy81--published.pdf#page=5) for the upper estimate and measure-one classification.
  I used the recorded [Den09 conventions](../literature/Den09/Yin_U001.md#mahler-measure), [Theorem 14, p. 12](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) and [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) at the scopes above.
* For freeness use [Hun74, IV.6.1 and IV.6.5](../literature/Hun74/Yin_U005.md#main-proof-chain) over \(\mathbb Z\).
  The factoriality and dimension arguments use the [algebra checks in R1582](Yin_R_G1582_v1.md#source-completeness-and-prior-coverage) and the torsion removal uses [Bel17, pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001).
  I checked [Syn26, The Sylvester matrix](../../literature/pdf/Syn26/bezout-20261010.html#UResultantThe_sylvester_matrix) for the ascending columns with \(f_0=P_i,f_1=G_i\) and [Stacks, Commutative Algebra, Lemma 15.4(1), tag 00DT](../../literature/pdf/The26b--algebra-20261002.pdf#page=30) for the pairwise comaximal powers.
  The product sign and the repeated diagonal entries were checked directly above.
  The finite extension valuation convention agrees with [DK25 v1, §3, pp. 5–6](../../literature/pdf/DK25.pdf#page=5), and the coefficient norm calculation agrees with [the Conrad Exercise 1.1.3(2) check in R1567](Yin_R_G1567_v1.md#source-completeness-and-prior-evidence).
* I used [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) on the dilated analytic entries, [Hay59, §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) at a nonzero center, [Sha23, Theorem 7.43 and Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) with strict boundary domination and [Mas12, Problem 7(a)](../literature/Mas12/readme.md#newton-identity-selected-attribution) with repeated complex roots.
  For Cauchy's formula, estimates, residues and the Laplacian convention I used the [passages identified in R1559](Yin_R_G1559_v1.md#source-accuracy-and-limits-of-reliance), checking the contour and normalization calculations here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v71 statement](../../claims/Yin_C_G0917_v71.md#statement) | All hypotheses, (1)–(3), one subsequence and pair, signs, all scales, constants, reciprocity and v58 applicability. |
| [Finding](#finding) | [v71 extraction](../../claims/Yin_C_G0917_v71.md#extraction) | Capped agreement, order and gcd, family of scales, common zeros, integral resultant and both bounds in (4). |
| [Finding](#finding) | [v71 initial coefficient](../../claims/Yin_C_G0917_v71.md#initial) | Primitivity, multiplicative norm, every finite prime including the leading factor and the contradiction for nonunit initial scalar. |
| [Finding](#finding) | [v71 original scale](../../claims/Yin_C_G0917_v71.md#original) | Taylor and Blaschke transfer, full-list domination, exact length threshold, nonconstancy and strict positivity. |
| [Finding](#finding) | [v71 local comparison](../../claims/Yin_C_G0917_v71.md#local) | All later scales, (5), exceptional probabilities, phase limits, signed multiplicities, residual, signs and error in (6). |
| [Finding](#finding) | [v71 local quotient](../../claims/Yin_C_G0917_v71.md#determinant) | Adjoint test (7), holomorphic remainders with multiplicities, basis change, determinant and contradiction without separation. |
| [Finding](#finding) | [v71 averaging](../../claims/Yin_C_G0917_v71.md#averaging) | Tail and mean inequalities, lift constants, all compact tests, face endpoints, telescoping, disjoint ranges, upper bound and limits. |
| [Finding](#finding) | [v71 complete candidate](../../claims/Yin_C_G0917_v71.md) | Whole fixed text, lines 1–291 at the specified digest. |
| [Finding](#finding) | [v70 signed input](../../claims/Yin_C_G0917_v70.md#statement) | Full hypotheses (1)–(2) and the same bounded-length pair for every fixed multiple in (3). |
| [Finding](#finding) | [v70 primitive](../../claims/Yin_C_G0917_v70.md#balance) | Disk assumptions, signs in (4)–(5), canceled and repeated lifts, degree bound, exponential error and holomorphic clearing. |
| [Finding](#finding) | [v70 normalization and residual](../../claims/Yin_C_G0917_v70.md#collision) | Bounded real pair with all clearing orders, squared denominator, first disagreement and the inputs to v68. |
| [Finding](#finding) | [v70 adjoint test](../../claims/Yin_C_G0917_v70.md#removability) | Both limit regimes for the required short presentation and the unshifted finite inverse used in v71. |
| [Finding](#finding) | [v70 conclusion](../../claims/Yin_C_G0917_v70.md#conclusion) | Mean comparison for a fixed failed multiple and simultaneous quantifier in (3). |
| [Finding](#finding) | [v68 chain and mean](../../claims/Yin_C_G0917_v68.md#statement) | Basis scales, strict rank drops and the mean theorem on the extracted v70 sequence. The extra initial stage of v71 is checked separately. |
| [Finding](#finding) | [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) | Product rule, shifted numerator and circle hypothesis at the first power only. |
| [Finding](#finding) | [v40 bounded pair](../../claims/Yin_C_G0917_v40.md#entropy) | Poisson multiplier and coefficient collision before exactness. |
| [Finding](#finding) | [v40 extraction](../../claims/Yin_C_G0917_v40.md#limit) | Truncation and reduction mechanism through line 184 only. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Integer-frequency estimate and constant for a unit denominator. |
| [Finding](#finding) | [v36 common zeros](../../claims/Yin_C_G0917_v36.md#coprime) | Scalar extension, Haar null sets and full-pair simultaneous separation for additive weights. |
| [Finding](#finding) | [v36 reciprocity](../../claims/Yin_C_G0917_v36.md#reciprocity) | Equation (3) for small integral faces with initial unit, independently of zero-face divisibility. |
| [Finding](#finding) | [C0345 v236 bounded relations](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on the finitely many fixed geometric components with trivial twists. |
| [Finding](#finding) | [v37 hypotheses](../../claims/Yin_C_G0917_v37.md#statement) | Original scale and witnesses, horizon, degrees, additive maps, boundary assertion and absence of a pole-exclusion requirement. |
| [Finding](#finding) | [v37 phase laws](../../claims/Yin_C_G0917_v37.md#coprime) | Weak Haar convergence on each subgroup and full-pair hypothesis at stage zero. |
| [Finding](#finding) | [v37 estimates](../../claims/Yin_C_G0917_v37.md#residual) | Expected residual at the original scale and (5) for normalized clearing factors at each smaller scale. |
| [Finding](#finding) | [v37 weighted counts](../../claims/Yin_C_G0917_v37.md#transfer) | Inequalities (6) after cancellation and the open-neighborhood argument reused with the signed local conclusion. |
| [Finding](#finding) | [v37 periodization](../../claims/Yin_C_G0917_v37.md#lifts) | All copies, unchanged order and angular Jacobian for each occurrence. |
| [Finding](#finding) | [v37 logarithms](../../claims/Yin_C_G0917_v37.md#means) | Uniform square bound and endpoints applied to each fixed face. |
| [Finding](#finding) | [v37 radial measure](../../claims/Yin_C_G0917_v37.md#mass) | Laplacian constant, positive measure and first moment with no endpoint derivative assumption. |
| [Finding](#finding) | [v37 boundary integral](../../claims/Yin_C_G0917_v37.md#blaschke) | Original degree cost and order of limits retaining the stated Hardy bound. |
| [Finding](#finding) | [v58 fixed pair](../../claims/Yin_C_G0917_v58.md#statement) | Unconditional positivity first, then applicability of all fixed-pair conclusions at the stated threshold. |
| [Finding](#finding) | [v58 torus zeros](../../claims/Yin_C_G0917_v58.md#torus) | Codimension and exclusion of a cyclotomic fiber by integrability and coprimality. |
| [Finding](#finding) | [v58 sign](../../claims/Yin_C_G0917_v58.md#sign) | Projection and reciprocal twist for the same pair. |
| [Finding](#finding) | [v58 powers](../../claims/Yin_C_G0917_v58.md#specializations) | Eventual avoidance of bounded relations for the extracted sequence. |
| [Finding](#finding) | [v58 positivity and factors](../../claims/Yin_C_G0917_v58.md#units) | Measure-one contradiction, specialization limit, strict threshold and scope of the eventual factor bounds. |
| [Finding](#finding) | [v62 comparison](../../claims/Yin_C_G0917_v62.md#resultant) | Monic replacement of basis vectors only. No distinct-root premise is imported. |
| [Finding](#finding) | [C0147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Entropy and restoration through line 119 as applied to the squared denominator. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), frequency ordering and probability normalization. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, one-variable roots and unit circles. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for the v58 consequence. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold used on the faces and in v58. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization and irreducibility for removal of torsion. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Disk counts with full multiplicity on zero-free boundaries. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen estimate with possible boundary zeros. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Newton recurrence through the common degree. |
