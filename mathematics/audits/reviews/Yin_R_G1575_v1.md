---
author: Yin
---

# Exceptional depths in rational classes for the rotated determinant

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T00:07 UTC I found **no mathematical gap in (14) or the auxiliary arithmetic bound** of [C0917 v52](../../claims/Yin_C_G0917_v52.md#statement).
I recommend acceptance for the stated fixed \(r\), strict window and hypotheses on the exceptional measures, including the first dyadic crossing.
The qualification about zero below concerns the interpretation of the hypothesis.
This finding makes no adoption or Task decision.

I reviewed as a separate Codex agent for Yin, the human record author, with no role in proposing, developing or repairing the proof and no proposer discussion or defense.
I received the fixed candidate and checking scope, reconstructed the argument and checked its necessary mathematical inputs before comparing the earlier project findings cited below.
The target is the complete 14,049-byte working text, lines 1–221, SHA-256 `0161FA63E6F404D70825BBF06E3FE2EE8EADD867B1F7CAEDC7096BE883AC425F`.
I checked the required [v51 tightness assertion](../../claims/Yin_C_G0917_v51.md#tightness) directly in the 47,931-byte text, SHA-256 `F270877ED24413B6DA24412A440A14AC624713CF4538481A46CCB93F48D8F1BF`.
After writing my finding I compared [R1572](Yin_R_G1572_v1.md#finding) at its matching closing digest.
Its review of (8), the Borel identity and (12) agrees with the direct checks below, including the qualification at zero.

### The sequence and the quantifiers in (14)

The conjugates of a positive power are exactly the distinct images of the full conjugate list under that power.
The degree drops precisely when two images coincide.
Thus degree preservation excludes opposite bases at \(2a\) by testing \(4a\).
For house \(H>1\) the bases of modulus \(H^{2a}\) survive in the quotient, since neither the bases at \(a\) nor the cyclotomic corrections can have that modulus.
This also excludes an identically zero difference for any allowed independent \(A,B\).
The infimum is finite by taking both equal to one, and nonnegative by integrality.
Failure of divergence gives a subsequence bounded above after division by \(a_i\), and choosing within one of each infimum gives \(m(X-Y)\le C_0 a_i\) for a fixed finite \(C_0\) there.
No minimizing pair, degree bound on the corrections or compatibility between them is needed.

Mahler measures use natural logarithms without division by degree.
The total exceptional mass satisfies
\[
  \|\eta_i\|\le\sum_{|\beta|>1}u_\beta=2a_i\mu_i\le M_0/3.
\]
Bounded positive measures on the compactification have a weakly convergent subsequence, for instance by extracting the masses and using compactness of the normalized probabilities when the limiting mass is positive.
Condition (8) passes to subsequences and excludes mass at infinity by continuous tail cutoffs.
In line 40, “unrestricted” means that no additional test at zero is imposed.
In fact \(\eta_i([0,t])\le k_i(t/k_i)=t\) for \(t>0\), since \(k_i\ge1\) and each label is counted at most once.
A continuous cutoff equal to one at zero and supported in \([0,t]\) gives \(\eta(\{0\})\le t\), hence zero.
The proof never needs a positive atom there.

The chosen limit on the bounded-cost subsequence gets its own list of at most \(r\) representatives.
Every further extraction retains that limit.
The starting index for inclusion of \(E_i(\delta)\) can depend on each fixed \(\delta>0\), and \(a_i^{-\delta}\log a_i\to0\) verifies the proposed example.
The fixed window is admissible for v51 since \(1/\sqrt{10}<1/2<\log 2\).
At the first dyadic crossing of \(u>0\) on a shrinking sequence, eventually \(a_i>1\), \(a_i\to\infty\) and \(u\le a_i\mu_i<2u\).
Thus \(M_0=12u\) works after discarding finitely many indices exactly in the stated sufficient range \(0<u<1/(96\sqrt{10}(r+1)^2)\).
The same degree and exceptional-measure hypotheses still apply.

### The arithmetic estimate in lines 61–116

Reciprocity and the absence of circle conjugates pair all roots across the circle.
A largest class among the \(d/2\) exterior roots has \(l\ge d/(2s)\) members, including the case of one member.
Writing their positive logarithms as rational multiples of one of them, clearing denominators and dividing the integers by their gcd gives the stated \(h,w_j\).
For integers \(t_j\) with \(\sum_j t_jw_j=1\),
\[
             \kappa=\prod_j(x_j\bar x_j)^{t_j}=e^{2h}>1.
\]
Negative powers are allowed because every factor is a unit.
Thus \(\kappa\) is a nontorsion unit in the splitting field.
Each embedding of its field extends to an automorphism of that splitting field by successively extending over algebraic generators and using normality.

Write \(W=\sum_j w_j\), \(V=\sum_j1/w_j\) and \(D=[\mathbb Q(\kappa):\mathbb Q]\).
For a fixed image \(b\), each of the two columns of the \(l\) ordered pairs is injective because complex conjugation and the chosen automorphism are bijections on the original roots.
The columns may overlap, and a row may be a diagonal pair.
The sum of their log moduli is \(W\log|b|\).
Using positive parts for a nonnegative sum and absolute negative parts otherwise bounds \(W|\log|b||\) by \(2m(\alpha)\), since the unit norm makes the two full-orbit sums equal.
This uses \(\sigma_b(\bar x_j)\) without moving conjugation past \(\sigma_b\).

For a fixed ordered pair let its product be \(y=b^w\).
The orbit of \(y\) consists of all \(w\)-th powers of images of \(\kappa\), allowing repetitions before taking the set.
Hence \(\operatorname{house}(y)=\operatorname{house}(\kappa)^w\), which determines \(w\) even if the power lowers degree.
There are at most \(w\) distinct roots of \(T^w-y\), and each chosen \(b\) contributes that pair at most once.
Assigning weight \(1/w\) per occurrence therefore gives this pair total weight at most one.
Counting all \(d^2\) ordered pairs therefore gives \(DV\le d^2\).

I checked [C0855 v2, part A](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) at the actual degree of \(\kappa\).
For a degree drop with relative degree \(e\) and residual degree \(f\) as in (SC18), each fiber has \(e\) equal moduli, the norm multiplies their common logarithm by \(e\), and each resulting embedding is counted \(f\) times.
The sum of squares is multiplied by \(e/f\) and the degree by \(1/(ef)\), so the raw norm is multiplied by \(1/f\), possibly one.
Strict degree descent preserves nontorsion and the unit property.
At a reciprocal stable endpoint the mod-four congruence gives the integral square root in (SC9), and simplicity and disjointness of the two powers give nonrationality.
The shifted leading Hankel criterion gives infinitely many nonzero integer determinants.
The common-disk Green comparison charges \(2\log\cosh(v/2)\) for each slit of logarithmic length \(v\), and the squared Vandermonde in (SC6) gives the capacity upper bound at order \(h^2\).
For endpoint degree \(d_*\), let \(E_2\) be the sum of squares of the positive log moduli there.
Pairing the two signs at powers two and four yields \(0\le -t+d_*t^2/2+10E_2\) for \(t\ge0\).
Taking \(t=1/d_*\) gives \(d_*E_2\ge1/20\) and the squared raw norm is \(2d_*E_2\).
At a nonreciprocal endpoint the raw norm is at least twice the logarithmic measure, hence at least \(2\log\theta>2/5\) by Smyth, where \(\theta>5/4\) solves \(\theta^3-\theta-1=0\).
These are the unconditional unit cases of (SC20), with the capacity and Hankel inputs at [R1086's checked scope](Yin_R_G1086_v1.md#raw-p2-whole).
Neither the optional valuation hypotheses nor the restricted operator identity enter.

Consequently, counting both embeddings at every complex place,
\[
 \frac1{\sqrt{10}}
 \le \sqrt{D\sum_b\log^2|b|}
 \le D\max_b|\log|b||
 \le \frac{2d^2m(\alpha)}{WV}
 \le \frac{2d^2m(\alpha)}{l^2}
 \le 8s^2m(\alpha).
\]
Here \(WV\ge l^2\) by Cauchy–Schwarz.
This proves the claimed total-measure floor without a bound on the exponents or a torsion-quotient exclusion for this auxiliary unit.

### Why the v51 construction works with (8) alone

I checked the following chain for the very subsequence and limit chosen above.
The squared-mass test (7) and the large-index conclusions (A) and (B) of v51 are unnecessary.

**Orders and analytic witnesses.**
In [v25's rotated products](../../claims/Yin_C_G0917_v25.md#dyadic), the [dyadic congruence and root](../../claims/Yin_C_G0917_v22.md#power) give \(F_a/F_{2a}=G_a^a\) over the integral formal series.
Indeed the full-power congruence has modulus \(2a\), the binomial expansion is integral at two by \(v_2(n!)\le n\), and coefficient recursion divides by a unit at every odd prime.
Thus the root for the rotated quotient is \((A/B)G_a(-z)/G_a(z)\).
Successive binomial removal gives integral Euler exponents with infinite support by the surviving divisor.
There are \(4k\) signed exterior occurrences of total depth \(6a\mu\), with \(Z,-W\) positive and \(-Z,W\) negative.

At fixed rank \(T>k_0\) the [first bound in v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) leaves at most \(k_0\) occupied entries before the final \(C_TJ_T\) positions.
The retained count at \(N=n_{k_0+1}\) is nonzero, giving \(D=N/\log a\ge1/(10M_0)>1\).
By [v29 (18)](../../claims/Yin_C_G0917_v29.md#ranks), \(n_T\le2N\) eventually, so \(J_T\le\min(4k,20M_0D)\).
Thus \(n_T-N=O_T(R)\) for \(R=\min(D,k)\).
The deletion is independent of \(T\), while the starting index may depend on \(T\).
For \(h=\lfloor\sqrt{ND}\rfloor\) we have \(h/R\to\infty\) and \(h/N\to0\), including bounded \(R\).

The fixed count through \(N\) meets [v28 (2)](../../claims/Yin_C_G0917_v28.md#statement) eventually.
Its [reflection formula](../../claims/Yin_C_G0917_v28.md#reflection) gives one bounded measure through \(2N\) and bounded earlier exponent mass.
The harmonic columns through \(N\) interpolate the full exterior correction after subtraction of that measure.
For the translated list only columns strictly below \(N\) are removed.
No second harmonic survives in \([N,N+h)\), and [the two Poisson modulations](../../claims/Yin_C_G0917_v26.md#test) cost at most \(2M_0a^{\alpha_0(1+h/N)-1}=o(1)\) for omitted terms at each fixed \(0<\alpha_0<1\).
The sign of \(-zD_l'/D_l\) gives the coefficient \(\gamma_l^n-\bar\gamma_l^{-n}\).
As in [v41 (7)–(9)](../../claims/Yin_C_G0917_v41.md#witness), the shift therefore produces exactly \((1+\partial/N)K\bmod z^h\).
The smoothed kernel has bounded absolute integral and each logarithmic derivative on the circle has integral one in modulus.
There are at most \(\min(4k,M_0D/\alpha_0)=O_{\alpha_0}(R)\) retained factors.
These facts give (2) with the original normalization, real coefficients and mass bound \(M_0\).
The distinct witness \(\mathcal W\) subtracts the interpolation through \(N\) at cutoff \(1/2\).
I used [v34's meromorphic construction](../../claims/Yin_C_G0917_v34.md#meromorphic) and [local estimates](../../claims/Yin_C_G0917_v34.md#contour) through (8).
A negative base of maximal modulus \(H^{2a}\) has every power of order at least two beyond all positive moduli, so the powering hypothesis of v41 fails.

**Simultaneous matching.**
The exceptional length for the good doubling angles is \(O(\sum_j A_j^{-1})=O(1/A)\).
Only retained occurrences contribute to the local count \(O(A_j)\), since each nearby center has comparable depth and its angular atom is in an arc of length \(O(u)\).
Adjacent centers have comparable depths by the lower radial distance bound.
A simple path up to a first exit would travel only \(O(A_jr_ju)=o(u)\) uniformly, so the component and its boundary length satisfy the claimed bounds.
The boundary avoids every retained center by at least \(r_jv_l\), including centers in holes.
The near factors cost \(O(A_j\log(2/r_j))\) in negative log modulus, and the far ones cost \(O(A_j)\) by the Poisson estimate for \(\sum_l(1-|D_l|^2)\).
The orientation around holes gives zero winding there, so the residue count uses precisely this component.

With \(y=Nu\), the term \(\log a-y\) is at most \(-\kappa y\) for the positive \(\kappa\) of v51 (4).
The two losses divided by \(y\) are bounded by constants times \(Aa^{-2\delta}(3/8)^j\) and \(A(3/4)^j(\delta+(1+j)/\log a)\).
Fix the aperture, \(\epsilon,A\), then choose \(\delta>0\) small and \(a\) large.
The remaining exponential decay beats \(A_j^2y\) uniformly since \(A_j\le Ay/\log a\).
The signed integer count vanishes.
One bijection per component and step makes continuation injective, including when paths from different starts enter the same component.
A partner \(-Z_{\beta'}\) forces the current label into \(E_i(\delta)\) with \(\beta'\ne\beta\).
A partner \(W_{\beta'}\) squares to \(Z_{\beta'}\).
The summed relative errors are \(O_A(a^{-2\delta})\), preserving both aperture and depth margin by the product in v51 (5).
Depth is bounded above, hence every path stops.
The terminal map is injective at each fixed stopping step, which suffices for the geometric sums even with reuse across steps.

**Smaller scales and the denominator.**
For any subsequence and \(1\le S'=o(R)\), both \(D/S'\) and \(k/S'\) tend to infinity.
A lift in a fixed right-half-plane rectangle of minimum depth \(v_->0\) yields an eligible start seen from \(x,x+1/2\) or \(2x\), except at cost \(O(1/A)\).
All three maps preserve probability.
The arc sum and (5)–(6) with exponent one charge only terminal depths at least \(v_-/(2S')\).
Their scaled lower bound tends to infinity, so (8) makes the sum tend to zero for fixed \(A,\delta\), before \(A\to\infty\).
This gives \(\mathcal P(R)\), vacuous on bounded subsequences.

Use [v40 (2)](../../claims/Yin_C_G0917_v40.md#statement) with \((D_i,m_i,N_i)=(R_i,h_i,N_i)\).
The real normalized pair admits the entropy collision with bounded lengths.
In the first-discrepancy argument the horizon \(j_i\le C R_i\) inherits \(\mathcal P(j)\), and agreement only below \(j_i\) suffices in [v39 (7)](../../claims/Yin_C_G0917_v39.md#finite) since \(\partial Q_i\) has zero constant.
The derivative error is \(O(j_i/N_i)\) in quadratic norm and regularized binomial division recovers the nonzero integer discrepancy, contradicting the small collision.
Thus the length bound is independent of the fixed multiple.
Diagonal selection and deletion of orders diverging relative to \(R_i\) preserve agreement to some \(l_i\le h_i\) with \(l_i/R_i\to\infty\).

Pass further so that \(R_i/D_i\to\rho\) and \(R_i/k_i\to\tau\), both in \([0,1]\), retaining the prescribed weak limit.
Stabilized signs of all integral combinations give a totally ordered free abelian group of finite rank, actual homomorphisms \(\nu_i\) and a nondecreasing limit \(\lambda=\lim_i\nu_i/R_i\).
Removing the integral gcd including content preserves agreement because its specialization has nonzero constant.
Here \(R_i=o(l_i)\), \(l_i/N_i\to0\).
The [zero-face conclusion of v39](../../claims/Yin_C_G0917_v39.md#zero-face) uses smaller-scale exclusion only.
In its proof each fixed normalized coefficient is tested on a horizon comparable to \(R_i\) in the unbounded case, with kernel shifts \(o(R_i)\).
For bounded \(R_i\) the kernel is trivial and the single coefficient is integral.
The [v38 localization criterion](../../claims/Yin_C_G0917_v38.md#statement) uses all those coefficients and coprimality including integer contents.
This yields initial scalar \(\pm1\) and a zero face dividing a finite product of binomials \(1-X^\beta\) with \(0<\beta\in\ker\lambda\), hence of measure zero.

Returning to the original witnesses, [v37](../../claims/Yin_C_G0917_v37.md#statement) applies since both \(l_i/R_i,N_i/R_i\to\infty\), the reduced supports specialize in degrees \(O(R_i)\), and \(B_{*,i}\) has \(O(R_i)\) factors.
The Taylor residual has expected compact supremum tending to zero by the bounds \(O(e^{-v l_i/R_i}+R_i/N_i)\) away from zero and disk averaging.
The pole mass and boundary conclusions give \(m(Q')\le M_0\) and \(\int|P'/Q'|\le H\).
For \(v_+<\rho=\lim R_i/D_i\) choose a fixed cutoff \(v_+/\rho<\alpha_0<1\).
It preserves the Taylor data and excludes all retained points in that rectangle.
Thus almost surely there are no zeros of \(q_\chi\) at positive depths below \(\rho\).

If \(Q'\) were constant it would be a sign.
Haar convergence follows since each nontrivial character eventually has zero mean.
For the \(t\) nonzero integer terms of \(P'\), the specialized frequencies are eventually distinct, so [JKS24, Theorem 1.1(i)](../literature/JKS24/Yin_U001.md#jks24-u001) gives \(26H\ge\sum_{j=1}^t1/(j+1)\ge\log((t+2)/2)\).
Each coefficient is bounded by \(H\), yielding length at most \(2(1+H)e^{26H}\).
Taking one fixed \(T\) exceeding \(k_0\) plus this bound contradicts \(n_T-N=O_T(R)\) and agreement through \(l_i-1\).
This use of [v40's length estimate](../../claims/Yin_C_G0917_v40.md#length) assumes no one-line pole hypothesis.

The [specialization proof in v36](../../claims/Yin_C_G0917_v36.md#reciprocity) applies by truncating the logarithm from below for the upper limit of the specialized measures.
The strict Smyth threshold gives reciprocity up to sign, which lifts by separation of the support and its reflection.
Coprimality on almost every restriction and Haar translation of the finite absolute integral along bounded imaginary intervals exclude any pole there, hence any imaginary-axis zero of \(q_\chi\).
A normalized zero-width irreducible would divide the zero face and therefore a binomial.
In a primitive monomial coordinate it would force a circle pole on almost every fiber by complex coprimality, contradicting the same integral.
Every nonconstant factor thus has strictly positive width.

**Multiplicity and transfer above \(\rho\).**
On a disk about a limiting pole with \(v_->\rho\) and \(v_+-2v_-+\rho<0\), the residual gives uniform quotient convergence on the boundary when the limiting Blaschke function and \(q_\chi\) have no boundary zeros.
Rouché fixes the total number of retained lifts, and \(z_i'(s)=-z_i(s)/R_i\) preserves their orders.
The prefactor in v51 (9) is \(e^{t_i s-\mathrm iN_i\theta}/(a_it_i)\), since \(t_i=N_i/R_i\) and \(z\,d/dz=-R_i\,d/ds\).
Multiplying by its inverse and powers of \(s\) gives signed power sums \(O_n(\Delta_i)\) with \(\Delta_i=a_it_i e^{-t_i v_-}\to0\), using \(\log a_i/t_i\to\rho\).
The zeroth sum is integral, so both signs have the same eventual count \(m\).
Newton's identities then bound the coefficient differences through degree \(m\) by \(O(\Delta_i)\).
For \(H_i=C_i^+/C_i^- -1\), replacing \(H_i'/(1+H_i)\) by \(H_i'\) costs \(O(a_it_i e^{t_i(v_+-2v_-)})=o(1)\) after restoring the prefactor.
The linear term is \(L_i'/t_i-L_i\) in v51's notation.
Integration by parts with \(g_i+g_i'/t_i=C_i^- f\) annihilates it because \(C_i^- L_i\) is holomorphic.
Testing all polynomial \(f\) eliminates every residual principal coefficient after multiplication by \((s-s_0)^m\).
Thus the negative lifts alone cover the pole order, strictly above the transition.

For each compact test rectangle there, choose \(0<\epsilon\le1\) so \(v_->(1+\epsilon)R_i/D_i\) eventually.
The starting set \(I_i\) uses existence of a good observing angle for each label and is fixed before averaging over all angles.
Discard bad angles, large residuals and \(|b_i^*(1)|<\xi\) at probability \(O(1/A)+o(1)+M_0/\log(1/\xi)\).
The last estimate is centered Jensen.
Any converging retained phase sequence admits a further locally uniform Blaschke limit nonzero at 1.
Disjoint disks around the finitely many positively weighted zeros and the preceding order bound force each strict count threshold eventually on that extraction.
A sequence violating the threshold in shrinking phase neighborhoods would contradict this.
The increasing unions of neighborhoods with bounded starting index and weak convergence therefore give the required lower bound on lift probabilities.
Letting \(\xi\downarrow0\) and integrating the thresholds only through \(L\) leaves loss \(O(L/A)\).
There is no uniform integrability assumption on discarded counts.

All periodic lifts of one occurrence contribute mean \(1/(2\pi R_i)\) against an imaginary test of integral one.
Thus the two negative lists give \(g(v)=\phi(v)+\phi(v/2)\) with factor \(1/R_i\) after multiplication by \(2\pi\).
For fixed stopping step \(j\), injectivity and the relative error in (5) permit replacement by the endpoint test \(g(2^{-j}R_i u_\beta)\) with total normalized error \(o(1)\).
A contributing endpoint costs at least a constant times \(2^j/R_i\) in depth.
The uniform total-depth bound thus gives a summable \(O_g(2^{-j})\) tail over stopping steps.
Writing \(\tau_i=R_i/k_i\), the endpoint bound integrates \(g(2^{-j}\tau_i x)/(\tau_i x)\) against \(\eta_i\).
For \(\tau=\lim\tau_i>0\) these test functions converge uniformly for fixed \(j\) on the compactification, extending by zero at both ends.
For \(\tau=0\) they are uniformly bounded and escape to infinity, where (8) applies.
The resulting bound is independent of \(A\), so \(A\to\infty\) precedes \(L\to\infty\).
The sum of dilates in (12) is locally finite by its summable first moments in \(v\).
Consequently domination holds on Borel sets by regularity.

**Zero counting and the transition.**
Write \(U(v)=\int_{\mathbb K}\log|q_\chi(v)|\,d\chi\) and \(\omega=U''|_{(0,\infty)}\) as in v51.
The fixed separating circle coordinate in [v37's logarithm estimate](../../claims/Yin_C_G0917_v37.md#means) gives bounded degree and retains a coefficient of modulus one.
The coefficient sum stays bounded on each bounded real interval, including across zero.
The uniform squared-log bound therefore permits Fubini in the local identity \(\Delta\log|q_\chi|=2\pi\sum\operatorname{ord}_s(q_\chi)\delta_s\).
Haar translation removes the imaginary derivative of the test after integration.
Persistence on disks gives measurable counts first for open depth sets, then for Borel sets by a monotone class argument on compact intervals with finite mean from smooth majorants.
For every such depth set \(B\subset(0,\infty)\) and each nonnegative smooth compactly supported \(\psi\) of integral one, we have
\[
  \omega(B)=2\pi\int_{\mathbb K}
       \sum_{\substack{q_\chi(s)=0\\\Re s\in B}}
           \operatorname{ord}_s(q_\chi)\,\psi(\Im s)\,d\chi ,
\]
discarding the null set of identically zero restrictions.
This normalization cancels the \(2\pi\) from the lift calculation.

For the positivity of \(\tau\) asserted in v51, the absence of an atom of \(U''\) at zero, reciprocity \(U(-v)=wv+U(v)\) and \(U(+\infty)=0\) give \(b_0=w/2>0\) and the two moments in (10) by integration of the derivative tail.
Positive mass gives a right-half-plane zero persisting for nearby phases and normalized exponents, so late specializations have a noncyclotomic factor.
Their two unit end coefficients make its roots units.
For \(f_i(v)\) in v51, truncating below gives \(\limsup f_i(v)\le U(v)\).
The fixed binomial divisibility of the zero face bounds its inverse \(p\)-moment uniformly by Hölder for \(p<1/(1+m_0)\), \(p>0\), since each exponent is a positive integer and \(pm_0<1\).
The face itself has radial mean logarithm zero, and positive weights give exponentially small remaining terms.
Hence \(0\le f_i(v)\le C e^{-cpv}\) for some \(c>0\), allowing reverse Fatou.
Radial Jensen and reciprocal pairing now give
\[
  \frac1{10}\le 4(d_i/R_i)\int_0^\infty f_i(v)\,dv,\qquad
  \frac1{40}\le b_0\int v^2\,d\omega(v)
\]
by (SC20), \(d_i/R_i\to w\) and \(2\int_0^\infty U=\int v^2\,d\omega\).
If \(\tau=0\), (12) leaves only the transition, impossible for \(\rho=0\) and otherwise giving \(b_0\int v^2\,d\omega=m(Q')^2\le M_0^2<1/40\).
This establishes the required positive dilation without passing to a limit of first moments of \(\eta_i\).

### From Borel carriage to reflection in lines 121–183

On \((0,\infty)\) the measure \(\sigma\) in (12) is the pushforward of \(\eta\) by \(T_\tau\) weighted by \(1/v\).
It gives zero mass to the complement of \(\bigcup_j(\tau b_j)\mathbb Q_{>0}\).
The two families of dilations \(2^{-j},2^{-j-1}\) preserve each rational class.
Below \(\rho\) there is no positive mass, and at \(\rho>0\) the extra class \(\rho\mathbb Q_{>0}\) covers everything left uncontrolled by (12).
For \(\rho=0\) there is no extra positive depth.
Thus the complement of the stated countable \(S\) has zero \(\omega\)-measure in \((0,\infty)\), even if \(S\) is dense.

Take \(B=[1/n,n]\setminus S\) and a normalized smooth weight strictly positive on \([-n,n]\).
The nonnegative sum in the identity above vanishes almost surely.
Intersection over positive integers \(n\) excludes every forbidden zero in the right half-plane simultaneously.
The axis has already been excluded, and the conjugate reciprocity identity reflects the same character's zeros to the left half-plane.
This proves the almost-everywhere assertion with \(S\cup(-S)\) itself.
Replacing \(S\) by its closure could lose countability, and this step gives no assertion about every character.

Each normalized absolute factor \(H\) has width \(w_H>0\), and both extreme weight sums are nonzero Laurent polynomials, even when several terms have equal weight.
Their zero sets on the torus are null by successive one-variable uniqueness and Fubini.
If a remaining restriction were zero-free, its entire logarithm \(g=\sum d_k s^k\) would satisfy \(\Re g\le C+w_H|s|\).
The \(k\)-th Fourier coefficient of the nonnegative deficit on the circle of radius \(R\) gives \(|d_k|R^k/2\le C+w_H R-\Re g(0)\) for \(k>0\).
Thus \(g\) is affine, impossible since the slopes of the log modulus at the two real ends are \(0,-w_H\).

Each line event is measurable by the compact-segment minimum and a countable union.
The almost sure existence of a zero contradicts empty \(S\), including the case \(r=\rho=0\).
Otherwise countability gives a single fixed \(c\in S\cup(-S)\) of positive probability for this factor.
It can differ between factors.
The reflected polynomial is irreducible since coefficient conjugation, inversion and scaling by a character preserve products and are invertible.
Its restriction is \(\overline{H_\chi(2c-\bar s)}\), so on that event a zero is common.

I checked the [whole-plane coprimality lemma](../../claims/Yin_C_G0917_v36.md#coprime) for complex coefficients and arbitrary real additive \(\lambda\).
A separating primitive coordinate gives unit end coefficients and a nonzero resultant for a coprime pair.
For generic complex base parameters the resultant along the flow is nonzero at zero, leaving countably many possible common-zero times and only finitely many last coordinates at each.
On a disk with zero-free denominator boundary, contour power sums and Newton's identities give a holomorphic product detecting a common zero inside.
The preceding parameter choice prevents identical vanishing on any product neighborhood.
Circle uniqueness and a countable disk and neighborhood cover give the Haar null set for common zeros anywhere.
The rational version follows by the same nonzero resultant after scalar extension.
Thus positive probability forces association for the fixed irreducible pair.
The unique ordered extreme exponents force shift \(-\gamma_H\) and the coefficients give
\[
     d_H=\overline{b_H}e^{-2cw_H},\qquad d_Hb_H=1,\qquad
     \log|b_H|=cw_H .
\]
This inference requires neither isolation of the line nor an open set of characters with a zero on it.

### Conjugate coefficients and the final contradiction

A single late \(\nu_i\) separates and orders all the finitely many supports, including that of \(Q'\).
Least exponents add, so the normalized factors have constant one and multiply to \(\varepsilon Q'\).
Their degrees add upon specialization, so their reversals are monic factors of a monic integral polynomial.
Their roots and all coefficients are algebraic integers.
In a finite normal closure, unique factorization permutes the factors with multiplicity because normalization removes scalar and monomial units.
Every image of \(b_H\) occurs with the same support and width.
Applying reflection separately to those factors gives log moduli in \(w_H(S\cup(-S))\), none zero.
There is no field action on the real widths or absolute values in this argument.

The nonzero integral norm forces at least one expanding conjugate \(\alpha\).
Select one occurrence per distinct conjugate of \(\alpha\), necessarily distinct occurrences.
Jensen in a primitive separating coordinate, also after reversal, gives \(m(H_j)\ge\max(0,\log|b_{H_j}|)\) for each occurrence, including the unused ones.
Integrability and additivity then give \(0<m(f)\le m(Q')\le M_0\) for the separable monic minimum \(f\).
Since \(\log|f(0)|\le m(f)<\log 2\), the nonzero integer constant is a unit.
Also \(M_0<1/8<1/5<\log(5/4)<\log\theta\).
The [Smy71 theorem on printed p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) applies to \(\alpha\ne0,1\) with \(M(f)=e^{m(f)}<\theta\), giving reciprocity.
There are no circle conjugates, and common multiplication by \(w_H>0\) preserves the number of rational classes.
Taking \(s=r+1\ge1\) in the arithmetic estimate contradicts the strict upper bound on \(M_0\).
The contradiction applies to every putative bounded-cost subsequence, proving divergence on the original sequence.

### Evidence, source completeness and limits

I found adequate identification and support for the mathematical inputs used here.
I used the local source inspections and the cited fixed reviews at statement and applicability depth for established external results.
I did not re-audit the original external proofs or use a proof assistant.

* For the Euler and radial inputs I compared [R1522](Yin_R_G1522_v1.md#finding), [R1543](Yin_R_G1543_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1545](Yin_R_G1545_v1.md#finding), [R1547](Yin_R_G1547_v1.md#finding) and [R1553](Yin_R_G1553_v1.md#finding).
  I reused the proved finite interpolation and stability estimates of v25 at the scope of R1544, including its source qualifications on the finite Fourier argument.
  The fixed-rank use only needs bounded earlier mass and the single reflected measure through \(2N\).
* I compared [R1548](Yin_R_G1548_v1.md#finding), [R1557](Yin_R_G1557_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding) for the rank estimate, retained-list estimates and analytic witnesses.
  The current derivative attribution [GMR18, §7, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) includes the harmless constant scaling.
  The component construction and the signed multiplicity bound above require separate arguments from the unrotated case.
* I compared [R1558](Yin_R_G1558_v1.md#finding), [R1559](Yin_R_G1559_v1.md#finding), [R1560](Yin_R_G1560_v1.md#finding), [R1561](Yin_R_G1561_v1.md#finding) and [R1562](Yin_R_G1562_v1.md#finding) for the torus, ordered-ring and derivative arguments.
  The current [Ronkin reference](../literature/PR04b/readme.md#ronkin) gives §2, p. 482, (1), and v38 distinguishes the local Bézout proof from the one-variable comparison.
  The [Riesz normalization](Yin_R_G1523_v1.md#source-completeness-and-limits-of-reliance) agrees with the local logarithmic singularity of order \(k\) contributing \(2\pi k\).
* The extraction in [C0345 v63](../../claims/Yin_C_G0345_v63.md#reflection) and the counting in [C0345 v587](../../claims/Yin_C_G0345_v587.md#degree) agree with the method references, as also checked against [R0562 v63](Yin_R_G0562_v63.md#radial-reflections) and [R0562 v724](Yin_R_G0562_v724.md#finding).
  [DS01, Lemma 8.1 and proof, pp. 12–13](../literature/DS01/Yin_U001.md#power) allows a power in its two-circle setting.
  None of those classifications or their extra hypotheses supplies the variable-exponent count in v52.

The number \(r\) is uniform over the weak limits of the sequence under consideration.
The representatives, the denominator and the chosen lines need no uniformity across different limits.
Individual finite lists with varying class counts give no uniform constant by this argument.
The proof gives no endpoint assertion at equality, no general tightness or class bound, and no competing determinant upper estimate.
It does not settle [Yin's G0001 question](../../tasks/Yin_T_G0001_v1.md#contract) or the [common unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v52 statement](../../claims/Yin_C_G0917_v52.md#statement) | Entire criterion (14), independent corrections, all sequence and limit hypotheses, example, strict constant and first crossing. |
| [Finding](#finding) | [v52 product estimate](../../claims/Yin_C_G0917_v52.md#products) | Complete auxiliary assertion and proof for arbitrary reciprocal units without circle roots, including variable exponents, degree drops and all constants. |
| [Finding](#finding) | [v52 allowed lines](../../claims/Yin_C_G0917_v52.md#lines) | Bounded subsequence, same prescribed limit, tightness, dilation, transition and simultaneous Borel zero exclusion. |
| [Finding](#finding) | [v52 reflection](../../claims/Yin_C_G0917_v52.md#reflection) | Every positive-width factor, zero existence, measurable events, positive probability, association and both coefficient equations. |
| [Finding](#finding) | [v52 arithmetic](../../claims/Yin_C_G0917_v52.md#arithmetic) | Specialization, integrality, conjugate occurrences, total measure, unit and reciprocal conclusions and contradiction with the product estimate. |
| [Finding](#finding) | [v52 limits](../../claims/Yin_C_G0917_v52.md#scope) | Uniform number of classes over limits, no size or ratio bound required, and limits of the implication. |
| [Finding](#finding) | [v51 data](../../claims/Yin_C_G0917_v51.md#statement) | Full powers, signs, cost, degree preservation, window and exceptional upper labels. |
| [Finding](#finding) | [v51 tightness](../../claims/Yin_C_G0917_v51.md#tightness) | Intermediate assertion used in v52 under (8) alone for any prescribed weak limit on a bounded-cost subsequence. |
| [Finding](#finding) | [v51 orders](../../claims/Yin_C_G0917_v51.md#scales) | Integral root, survival, fixed ranks, two scales and both horizon limits. |
| [Finding](#finding) | [v51 witnesses](../../claims/Yin_C_G0917_v51.md#witness) | Separate interpolations, normalization, exact derivative, analytic estimates and cutoff changes. |
| [Finding](#finding) | [v51 components](../../claims/Yin_C_G0917_v51.md#matching) | Contours, holes, signed multiplicities and uniform vanishing of the integer in (4). |
| [Finding](#finding) | [v51 endpoints](../../claims/Yin_C_G0917_v51.md#iteration) | Common bijections, angular and depth errors, terminal inclusion and injectivity at each step. |
| [Finding](#finding) | [v51 smaller scales](../../claims/Yin_C_G0917_v51.md#smaller) | All compact boxes and all smaller scales on subsequences using first-power tails. |
| [Finding](#finding) | [v51 denominator](../../claims/Yin_C_G0917_v51.md#denominator) | Ordered group, reduced integral pair, nonconstancy, absolute integral, measure, reciprocity, axis, widths and exclusion below the transition. |
| [Finding](#finding) | [v51 pole order](../../claims/Yin_C_G0917_v51.md#multiplicity) | Normalization in (9), balanced counts and principal parts charged to negative lifts strictly above the transition. |
| [Finding](#finding) | [v51 zero measure](../../claims/Yin_C_G0917_v51.md#moments) | Borel identity, multiplicities, absence of an axis atom and (10)–(11) for positivity of the scaling limit. |
| [Finding](#finding) | [v51 domination](../../claims/Yin_C_G0917_v51.md#transfer) | Both dilations in (12), domain, weighting and Borel inequality. |
| [Finding](#finding) | [v51 probability](../../claims/Yin_C_G0917_v51.md#probability) | Retained angles, compact extraction, thresholds and truncation before removing exceptional sets. |
| [Finding](#finding) | [v51 charges](../../claims/Yin_C_G0917_v51.md#charges) | Full lift normalization, uniform geometric tail, compactified tests and both possible scaling limits. |
| [Finding](#finding) | [v51 transition](../../claims/Yin_C_G0917_v51.md#conclusion) | Exclusion of zero dilation in lines 725–728 only. |
| [Finding](#finding) | [R1572](Yin_R_G1572_v1.md#finding) | Subsequent comparison at the closing v51 digest for (8), the zero counts, transition and Borel domination. |
| [Finding](#finding) | [v36 common zeros](../../claims/Yin_C_G0917_v36.md#coprime) | Null sets and whole-plane assertion for rational and complex pairs with arbitrary additive real weights. |
| [Finding](#finding) | [v36 means](../../claims/Yin_C_G0917_v36.md#means) | Jensen estimate (1) with both ordered extreme coefficients, integrability and additivity. |
| [Finding](#finding) | [v36 reciprocity](../../claims/Yin_C_G0917_v36.md#reciprocity) | Specialization upper bound and lifting (3). |
| [Finding](#finding) | [v36 axis](../../claims/Yin_C_G0917_v36.md#poles) | Same-character symmetry and integrability excluding imaginary-axis poles. |
| [Finding](#finding) | [v36 factors](../../claims/Yin_C_G0917_v36.md#factors) | Normalization and exclusion of width zero by zero-face divisibility. |
| [Finding](#finding) | [v36 reflection](../../claims/Yin_C_G0917_v36.md#reflection) | Entire logarithm and reflection calculation only. |
| [Finding](#finding) | [v36 coefficients](../../claims/Yin_C_G0917_v36.md#arithmetic) | Reversal, Galois action and additive estimate through (6), without the two-circle conclusion. |
| [Finding](#finding) | [C0855 v2 statement](../../claims/Yin_C_G0855_v2.md#statement) | Part A for nontorsion algebraic units with all original embeddings. |
| [Finding](#finding) | [C0855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | Unconditional reciprocal endpoint through (SC15) at the reviewed capacity and shifted Hankel inputs. |
| [Finding](#finding) | [C0855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | (SC17)–(SC20) at actual degree for the extracted unit and the specialization factor. |
| [Finding](#finding) | [C0345 v63](../../claims/Yin_C_G0345_v63.md#reflection) | Method attribution for Bézout extraction only. |
| [Finding](#finding) | [C0345 v587](../../claims/Yin_C_G0345_v587.md#degree) | Method attribution for counting ordered pairs only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure and polynomial Jensen normalization. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-house) | Definition of house only in the exponent comparison. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict product threshold, excluded inputs and reciprocity of the monic minimum. |
| [Finding](#finding) | [DS01 U001](../literature/DS01/Yin_U001.md#power) | Two-circle method and power qualification in Lemma 8.1, for attribution. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness of probabilities on a compact metric space, after normalizing bounded masses. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen with possible boundary zeros. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison on zero-free disk boundaries with multiplicities. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) at distinct integer frequencies and the single-period formula. |
