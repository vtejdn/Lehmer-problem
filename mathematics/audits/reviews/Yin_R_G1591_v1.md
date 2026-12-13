---
author: Yin
---

# Independent whole-proof review of sector resultants and the joint discriminant bound in C0917 v62

<a id="finding"></a>
## Whole-proof finding

**I found no mathematical gap in [C0917 v62](../../claims/Yin_C_G0917_v62.md#statement) at its stated scope.**
I recommend acceptance of (1), (2) and the moving-order consequences with their separate hypotheses and constants.
The dependency on [v61 through (13)](../../claims/Yin_C_G0917_v61.md#selection) for (1) and its substitution into (2) is resolved by the [selected v61 decision](../../claims/Yin_C_G0917_v61.md#decision-simultaneous-dyadic-polygons) using [R1590](Yin_R_G1590_v1.md#finding).
The upper bound (2) itself is independent of that input.
The required input includes the construction and estimates on every lifted boundary of the selected components.
The three numerical inequalities in (13) alone would be insufficient.
This finding makes no Claim or Task decision.

I completed this review at 2026-12-13T01:20 UTC as a separate Codex reviewer for Yin, the human record author.
I took no part in developing or repairing the proof.
I received the fixed candidate and the review instructions without proposer discussion, defense or a prior verdict on v62.
I checked the statement, argument and necessary mathematical passages of the dependencies and formed my findings before consulting the earlier project review findings.
I then compared the applicable findings and checked the source passages indicated below.

The reviewed text is the complete 17,953-byte working revision of Yin_C_G0917_v62.md, lines 1–338, SHA-256 `DC732F03B61B80868C958617F1C92634F57F08964D537CAA7F04F0113B8AC876`.
I checked Yin_C_G0917_v61.md, 28,908 bytes, SHA-256 `8A7BB561E0EE31B25E6EC3212C06BF3676B6260A4E8A4FE240F112E2D5C00B93`, for the premises used in v62.
After forming my findings I compared R1590 with these premises and checked the subsequent selection of its finding in v61.
The v61 revision with that decision has SHA-256 `1CCAA7C6D4ACCAAEBDCCD90B6CBCBADFF2662CFBD2861C8F40FFEBA6ED2FCB16`.
Taking its first 451 lines and restoring the heading on line 445 to `## Scope` in memory reproduced the reviewed digest.
All required passages are unchanged.
The v61 decision links v51 at its matching section for several uses.
For the present argument the relevant inputs are specifically [the scales](../../claims/Yin_C_G0917_v51.md#scales) and [the two witnesses](../../claims/Yin_C_G0917_v51.md#witness) identified in the v61 proof.
My v61 inspection stops at the selection used here and gives no verdict on the subsequent tightness argument, its removal or the square-sum constant in v61 (3).

### Hypotheses, orders and analytic inputs (v62 lines 10–46 and v61 lines 10–124)

For (1), \(Q\) is fixed, \(a\to\infty\) through powers of two, \(6Qa\mu\le M_0<(\log 2)/8\), and all finitely many levels have bounded normalized cost on the same sequence.
The degree hypothesis means the images of distinct conjugates under each positive integral power are distinct.
Indeed those images exhaust the conjugates of the power.
This also excludes opposite images by squaring.
Every argument of \(G\) in the two ordered sums lies in the open disk, the denominators are nonzero and the displayed difference of squared moduli gives \(G\ge0\).

At \(b=pa\), \(p\mid Q\), use the two corrected terms of v61 with \(m(X-Y)\le C_0 b\).
The greatest modulus among \(2b\)-powers exceeds every modulus at power \(b\) and exceeds one.
Negation cannot cancel those maximal bases and the corrections have only torsion zeros.
Thus the quotient has a nontorsion divisor and the difference is nonzero.
The choices within one of each infimum supply a common \(C_0\).
The proof uses only this bound for the chosen corrections, so it also works for any one sequence obeying it with the rank chosen for that bound.
The corrections need no compatibility across levels.

I checked the [dyadic extraction](../../claims/Yin_C_G0917_v25.md#dyadic) including the orientation.
For \(b=2^u\) the [companion matrix congruence](../../claims/Yin_C_G0345_v206.md#congruence) gives \(F_b/F_{2b}=1+2bzD_0\) with \(D_0\) integral as a formal series.
For the constant-one root \(G_b\), the scaled binomial coefficients are integral at two by \(v_2(k!)\le k\), and the root recursion divides by a unit at every odd prime.
Consequently \(X/Y\) has integral formal \(b\)-th root \((A/B)G_b(-z)/G_b(z)\).
Successive cancellation of the first remaining coefficient gives integral Euler exponents, infinitely many nonzero since a finite product would have only torsion divisors away from zero.
For an upper center \(Z\) and its lower center \(W\) the positive points are \(Z^p,-W^p\), the negative points \(-Z^p,W^p\).
Counting occurrences gives mass \(6b\mu\) and count \(4k\) for \(k\) exterior labels.

The first estimate in [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) applies with its own product \(B_S\) and \(\Lambda=e^{M_0}\).
This gives a single \(k_0\) before choosing any fixed \(T>k_0\).
Writing \(N=N_p\), the shortened interval through \(n_T-C_T J_T\) cannot contain \(N\), since that would contribute at least \(k_0+1\) units of absolute mass.
Here \(J_T\le\min(4k,10M_0 n_T/\log b)\).
Taking \(T=k_0+1\) gives \(N/\log b\ge1/(10M_0)>1\), and for each fixed \(T\) we get \(n_T\le2N\) eventually and \(n_T-N\ll_T\min(k,N/\log b)\).
This is v61 (4), with thresholds allowed to depend on \(T\).

I distinguished the two functions of [v51](../../claims/Yin_C_G0917_v51.md#witness).
The fixed count through \(N\) meets v28 (2) eventually.
Its (3) and (6) give bounded exponent mass through \(N\) and a bounded real even interpolation of the logarithmic coefficients less the exterior contribution through \(2N\).
Subtracting that measure from the weighted sum of all harmonic columns through \(N\) interpolates the exterior contribution through \(N\).
For the translated list one removes only columns strictly below \(N\).
With \(m_*=\lfloor N/\sqrt{\log b}\rfloor\), no higher harmonics of the remaining indices occur below \(N+m_*\le2N\).
For any fixed cutoff \(0<\alpha<1\), the omitted terms cost at most \(2M_0 b^{\alpha(1+m_*/N)-1}=o(1)\) by the two modulations in [v26 (8)](../../claims/Yin_C_G0917_v26.md#test).
Division by \(z^N\) after differentiation with multiplier \(n/N\) gives precisely \(1+j/N\) on the translated coefficient of index \(j<m_*\).

The signed list and the cutoff respect conjugation.
Its Blaschke product has at most \(\min(4k,M_0N/(\alpha\log b))\) factors, boundary modulus one and modulus at zero at least \(e^{-M_0}\).
It clears the poles, whose actual total depth is at most \(M_0\).
The smoothed interpolation costs \(O(1)\) in boundary integral by the second-difference kernel bound in [v25](../../claims/Yin_C_G0917_v25.md#interpolation).
Each logarithmic derivative multiplied by \(z\) costs one before division by \(bN\).
Thus the analytic numerator has bounded \(H^1\) norm and both analytic lists are real.
For the contour function \(\mathcal W_p\) one subtracts the interpolation through \(N\) at cutoff \(1/2\), with shallow cost at most \(2M_0/\sqrt b\).
This gives the bounded boundary norm of \(B_p\mathcal W_p\) and the weak maximal estimate of [v34](../../claims/Yin_C_G0917_v34.md#contour).
Only these local constructions enter here.
The extra signed powering hypothesis used for the global conclusion in v34 or v41 is unavailable in general for this rotated list.

### Why one selection works for every level (v61 lines 126–355)

I checked the existence of starting arcs independently of the component argument.
Failure of v61 (12) allows successive inputs with \(\varepsilon=1/j,\ B=j,\ c_1=1/j\), so the supremal coverage tends to zero for every fixed positive margin and finite aperture.
Pass to a constant minimizer \(h\) of \(D_p=pN_p/\log b_p\).
For \(D'=D/h\) the translated horizon at \(h\) divided by \(D'\) tends to infinity and divided by \(N_h\) tends to zero.
Its constant coefficient is a nonzero integer.

A pole in a rectangle of real range \([v_-,v_+]\subset(0,\infty)\) and imaginary range \([-T,T]\) at scale \(R\) requires a point of depth in \([v_-/R,v_+/R]\) within \(T/(2\pi R)\) turns.
For the two upper signs use \(x,x+1/2\) at level \(h\).
For both lower signs square, using \(2x\) and doubling depth and angular error.
Hence the relevant upper depths are in that range divided by \(h\) or twice that range divided by \(h\).
Each uses a fixed aperture, and multiplication of base angles by \(h\) increases union length by at most \(h\).
Translations and the preimage under doubling preserve probability.
At \(1\le R=o(D')\) on any subsequence the required \(Dv_\beta\) diverges uniformly.
At \(R=D'\) and \(v_->1\) it exceeds one by a fixed margin.
A bounded number of intervals of endpoint ratio two therefore gives vanishing pole probability in both cases.
For \(R=D'\), \(v_+<1\), choose the translated witness with \(\alpha>v_+\).
No pole is possible there and the same Taylor data are preserved.

This verifies the [v39 pole condition](../../claims/Yin_C_G0917_v39.md#statement) and every additional premise of [v40 (4)](../../claims/Yin_C_G0917_v40.md#statement), including real coefficients, the strict pole mass bound and the allowance of replacements only for individual critical rectangles.
The smaller-scale condition is vacuous on bounded subsequences of \(D'\).
The resulting absolute coefficient bound \(L_*\) precedes the choice of a fixed \(T'>k_0+L_*\).
Then (4) of v61 places at least \(T'-k_0\) occupied indices in the translated range \(0\le j<CD'\) for one sufficiently large fixed \(C\).
This contradiction verifies the coverage input without using tightness or v62.

For the partition, the good-angle tests cost \(O_Q(\sum_j1/A_j)=O_Q(1/A)\) in probability since each map preserves probability.
At a reached upper center of depth \(v\) satisfying v61 (7), \(Lv\le2M_0/3\).
A sufficiently small neighborhood of projected radius \(c_0Lv\) admits all \(L\) branches and keeps depths above \(v/2\).
Every center there thus contributes an atom of comparable mass at level one, since \(D_1\ge D\).
The \(L\) tested angles and their \(O_{Q,B}(v)\) arcs count \(O_{Q,B}(A_j)\) occurrences.
For intersecting disks, the inequality for \(L|v-v'|\) in v61 forces adjacent depths to have ratio \(1+O(a^{-2\lambda})\).
A simple chain before first exit, including its exit link, has total displacement \(O(A_j Lv r(v))\).
Since \(Dv\ge(1+\varepsilon/2)2^j\), one has \(A_j r(v)\ll_A a^{-2\lambda}(3/8)^j\).
There can be no exit.
Summing circumferences bounds the entire boundary length, including holes, by the same order as the diameter.
The resulting component lies in the prescribed disk about \(Y_C\), with bounded inverse derivatives and relative depth and angle errors \(O(A_jr(v))\).

At level \(p\) all centers of this component pass the cutoff \(D_p v'\ge1/2\) at their respective base depths \(v'\).
Conversely an occurrence near a lift has \(v'\) close enough to \(v\) to satisfy \(Dv'\ge1/2\), so its projection has its own disk in the common partition.
An occurrence projecting inside belongs to this very component.
Any boundary point is outside every open disk, even on a hole.
Since \(L/p\) is even, both signs project to the same point.
The bound \(L/p\) on the derivative of \(w^{L/p}\) gives distance \(\gg_Q pv r(v)\) from the lifted boundary to every nearby occurrence.
This works on every one of the \(L/p\) branches, including branches with no center of their own.

On each lifted boundary the depth is \(pv+O(A_jpv r(v))\) and the angle is within \(O_{Q,B}(pv)\) of a tested angle.
At that tested angle \(\xi\), summing the kernel majorant \(pv/((pv)^2+\|\xi-y\|^2)\) over doubled arcs against the maximal-function measure gives the Poisson bounds.
These bounds control both \(|B_p\mathcal W_p|\) and the sum of the deficits \(1-|D_l(w)|^2\) for the Blaschke factors \(D_l\).
Only retained near factors are counted, each with depth comparable to \(pv\), giving \(O(A_j)\) of them with modulus \(\gg r(v)\).
The remaining factors have modulus bounded below and total negative logarithm \(O(A_j)\).
This proves v61 (8).
Length \(O(A_jpv r(v))\), the bound away from zero and the factor \(|w|^{N_p}\) give (9) there, even after dropping a factor \(r(v)\) from the prefactor.

For \(y_0=pN_p v\) the margin gives \(\log b_p-y_0\le-\varepsilon y_0/(2+\varepsilon)\).
The displacement loss divided by \(y_0\) is \(O(A_jr(v))\).
The logarithmic loss divided by \(y_0\) is \(O(A(3/4)^j(\lambda+(1+j)/\log a))\) by monotonicity of \(\log(1+t)/t\).
Both vanish uniformly for \(\lambda=1/\sqrt{\log a}\), and \(A_j\ll_A y_0/\log a\) controls the prefactor.
The integer counts vanish.
At \(p=1\) this equates opposite surpluses and at each subsequent \(p\) the two sums of \(p\) already equal entries extend invariance to order \(2p\).
Thus the component is eligible.

The fixed within-sector match followed by squaring gives next depth \(2v(1+O(e_j))\) with \(e_j\ll_A a^{-2\lambda}(3/8)^j\).
The error bound for one plus the relative angular distance is multiplicative by at most \(1/(1-e_j)\), taking the implicit constant in \(e_j\) large enough.
The summable errors preserve (7) of v61, and growing depths force a marked stop.
Injectivity holds within each stopping step because the original match is injective and each lower occurrence maps to its own upper label.
Total starting depth at a given endpoint is at most \((2+o(1))v_{\rm end}\), summing \(2^{-j}\) over the possible steps.
The tail after \(J\) costs at most \((1+o(1))2^{-J}\sum_\beta v_\beta\), with \(\sum_\beta v_\beta=2a\mu\) bounded.

After discarding bad angles, coverage at least \(c_1/2\) gives starting weight at least \(c_1/(4B)\).
Fixing \(J\) large retains at least \(c_1/(8B)\) by step \(J\).
The reached terminal components have positive surplus, \(O(1)\) centers and representatives in \([t/2,2^{J+2}t]\) with \(Dv_C\ge1+\varepsilon/3\) eventually.
The bounded partition by ratios at most \(3/2\) retains positive weight in whole components of one bin.
All marked depths there agree relatively with their representative up to \(o(1)\), giving \(\sum_C Ld_Cv_C\gg1\).
In particular these are reached components with \(j\le J\), which supplies the uniform contour control needed below.

### Signed moments at all locations (v62 lines 98–152)

Fix a selected component and write \(f(w)=((w^{L/p}-Y_C)/(Lv_C))^m\).
This is a polynomial for each required integer \(m\ge0\), with \(f=1\) for \(m=0\).
On every branch the normalized projection is \(O(A_jr(v))=o(1)\) throughout the closure, including all boundary curves.
The same coordinate is used on the two signs and on different levels.
There is no derivative of \(f\) or change-of-variable Jacobian in this residue calculation.

Indeed, with \(V\) the interpolation polynomial of v34, the integrand before division by \(2\pi i\) is
\[
 -b_pN_p w^{N_p-1}\mathcal W_p(w) f(w)
 = f(w)\left(\sum_{l\in S_p}\epsilon_l
     \left(\frac1{w-w_l}+\frac{\bar w_l}{1-\bar w_lw}\right)
                          + b_pN_p V(w)/w\right).
\]
Here \(V(0)=0\), the reflected poles are outside the disk and each occurrence at \(w_l\) contributes \(\epsilon_l f(w_l)\), including any cancellation of residues.
The radii avoid tangencies and triple intersections and the branches are univalent on the containing disk.
The positive outer curve and negative hole curves give total index one inside the lifted component and zero outside, including in holes containing other components.
The separation above excludes boundary poles.

Write \(H(p)\) for the subgroup generated by \(L/p\) in \(\mathbb Z/L\mathbb Z\).
The branch indexed by \(t\bmod L/p\) receives unnegated upper and lower occurrences from \(t+H(p)\), with signs \(+,-\).
It receives negated upper and lower occurrences from \(t+L/(2p)+H(p)\), with signs \(-,+\).
Each contributes its own projected power, including when several occurrences share a coordinate.
These two disjoint cosets partition \(t+H(2p)\).
Their difference of sums is exactly \(2p(A_p-A_{2p})M(m)\) at \(t\), also for \(p=Q\) with \(A_L\) the full mean.

The bound of v61 (9) applies with the additional factor \(\sup|f|\le1\) eventually.
Now \(j\le J\), \(v/v_C=1+o(1)\), and \(r(v)/r(v_C)=1+o(1)\) uniformly since \((1+Dv)/(1+Dv_C)=1+o(1)\).
For \(y=pN_p v_C\) the error from changing depth is \(o(y)\).
The remaining losses beyond \(\log a-y\) are
\[
 O(1+\log y+\sqrt{\log a}+\log(1+Dv_C))+o(y)=o(y)
\]
because \(y\ge Dv_C\log b_p\ge(1+\varepsilon/3)\log a\) and \(Dv_C\le y/\log b_p\).
This proves (3) uniformly for all sectors, selected components and each bounded range of orders.

The chain of successive powers of two from \(1\) through \(2q\) gives \(I-A_{2q}=\sum_{p\mid q}(A_p-A_{2p})\).
An offset of order \(2q\) lies in \(H(2q)\), so the two means at \(t,t'\) cancel.
With one common relative error \(\eta_i\to0\), the resulting difference is at most
\[
  2\,\#\{p:p\mid q\}\exp\{\log a-(1-\eta_i)H_qv_C\}.
\]
This proves (4) and uniform decay, even for unbounded ratios of the \(pN_p\).
The same reasoning covers \(q=1\) and \(Q=1\).

### The determinant and the full ordered product (lines 154–206)

Set \(u=\deg P_t\), \(l=\deg R_t\).
The two mixed lists have common size \(n=u+\deg R_{t'}=\deg P_{t'}+l\) by equal surplus.
It is bounded by the total component count, so (4) is available through \(m=n\).
The difference of their \(m\)-th power sums is \(M_t(m)-M_{t'}(m)\).
Logarithmic differentiation of \(\prod(1+sx)\) gives the alternating recurrence in lines 160–162.
All power sums and symmetric functions are bounded, so subtraction and induction through \(n\) cost \(O(\Delta_{q,C})\) in each coefficient, proving (5).

Let \(\pi\) be reduction modulo \(P_t\) and \(D_*=P_tR_{t'}-P_{t'}R_t\).
For \(0\le i<d_C=u-l\),
\[
 \pi(P_{t'}s^iR_t)=-\pi(s^i D_*),
\]
since \(\pi(s^iP_tR_{t'})=0\).
The input vectors \(1,\ldots,s^{l-1}\) and \(s^iR_t\) have successive leading degrees \(0,\ldots,u-1\) and leading coefficients one.
This includes the empty first block when \(l=0\).
Using monomial output coordinates hence preserves the determinant.
Reducing a bounded-degree monomial uses only boundedly many applications of the monic relation for \(s^u\) with bounded coefficients.
The last \(d_C\) columns are therefore \(O(\Delta_{q,C})\) and the other \(l\) are \(O(1)\).
Expansion yields the power \(d_C\) in (6) without any need to separate lower roots from one another or from upper roots.

Upper projections are distinct globally by full degree at \(2aL\).
Evaluation at the \(u\) roots is consequently an isomorphism on the quotient and conjugates multiplication to the diagonal with entries \(P_{t'}(x)\).
This identifies the determinant with the monic resultant and its absolute value with the full cross product.
No bound on the inverse evaluation matrix and no division by lower-root distances enter.

At a common \(Y\) the two branches to the \(q\)-th powers differ by sign.
On the containing disk their derivative moduli are \((q/L)|Y|^{q/L-1}\ll_Q q/L\).
Since the distance in \(Y\) is \(Lv_C|x-y|\), the denominator of \(G\) is at most \(O_Q(qv_C|x-y|)\).
The numerator is at least \(1-e^{-q(v_\beta+v_\gamma)}\gg_Q qv_C\) by comparable depths and \(qv_\beta\le2Qa\mu\).
Taking negative logarithms of (6) therefore gives at least
\[
 d_C(H_qv_C-\log a)-o(H_qv_C)-O(1)
\]
per ordered sector pair, with bounded pair count.
Since \(H_qv_C-\log a\ge\varepsilon H_qv_C/(3+\varepsilon)\) and \(d_C\ge1\), this loss is uniformly relatively negligible before summing.

There are exactly \(q\) offsets of order \(2q\), the odd multiples of \(L/(2q)\) modulo \(L\).
Thus the factor is \(Lq\), and \(\sum_{q\mid Q}Lq=L(L-1)\).
Each ordered label pair used has distinct sectors, a unique ordered sector pair and a unique component.
Sharing one endpoint causes no repetition of an ordered pair.
Dropping all unused nonnegative terms and using \(\sum_C Ld_Cv_C\gg1\) proves both estimates of (1) on the same components.

### The single powered discriminant (lines 48–96 and 208–268)

For (2) I take \(a,Q,p\) to be powers of two, \(1\le p\le4Q\), with \(q\) ranging over positive divisors of \(Q\).
Under reciprocity and degree preservation the upper bound holds for every such \(a,Q\) with no cost or small-measure assumption.
For the application of (1), \(\mu\to0\) and Smyth gives reciprocity eventually, as detailed below.

For distinct exterior labels at level \(2aq\), the points are neither equal nor opposite.
Factoring numerator and denominator of the squared disk ratio gives \(E_q=\mathcal E(4aq)-\mathcal E(2aq)\) without a diagonal term.
The full sum telescopes from \(2a\) to \(4aQ\).
For \(p\ge4\) the earlier sum ends at \(q=p/4\) and equals \(\mathcal E(ap)-\mathcal E(2a)\).
For \(p=1,2\) it is empty.
This verifies (7), with a nonnegative remainder in every case.

At any positive integer \(j\) the \(\alpha_l=\beta_l^j\) are distinct and the monic polynomial on them has integral coefficients by symmetry.
Reversal preserves the absolute discriminant since \(\prod_l|\alpha_l|=1\) and each inverted distance is divided by \(|\alpha_l\alpha_t|\).
Thus \(|\operatorname{disc}F_j|\) is a positive integer.
Folding commutes with powering, so \(w_l=(\beta_l^\flat)^j\).
With \(M_l=\max(1,|\alpha_l|)\), dividing a distance by \(M_lM_t\) gives \(|w_l-w_t|\) on a strict common side and \(|1-w_l\bar w_t|\) on opposite sides or with a boundary point.
The latter equality follows by division by the exterior modulus or by using the unit modulus of the boundary point.
In particular coincidences of folded points across sides are harmless.
The same-side interior list consists precisely of the inverses of the exterior powers by reciprocity.
The exterior folded list is its conjugate, so the two ordered losses are equal, each \(\mathcal E(j)\).
Taking logarithms therefore gives the exact identity
\[
 \sum_{l\ne t}\log|1-w_l\bar w_t|
 =\log|\operatorname{disc} F_j|-2(d-1)j\mu+2\mathcal E(j).
\]
Here each \(\log M_l\) occurs \(2(d-1)\) times and \(\sum_l\log M_l=j\mu\).

The product on the left before taking logs is a constant times a squared polynomial modulus in each variable separately.
Successive boundary maximization reduces it to a squared Vandermonde modulus, bounded by \(d^d\) since all \(d\) row norms are \(\sqrt d\).
This gives (8) directly from the disk argument of [C0345 v401](../../claims/Yin_C_G0345_v401.md#collision), without any slope or pole assumptions.

For real \(R\ge d\), \(0<\rho=e^{-1/R}<1\) ensures absolute convergence even on the unit circle.
Taking real parts in the logarithmic series and summing the full list gives \(\sum_{n\ge1}\rho^n|s_{jn}|^2/n\).
There are \(d\) diagonal costs at most \(-\log(1-\rho)\).
Off the diagonal the squared comparison in line 260 gives at most \(1/(2R)-\log|1-w_l\bar w_t|\) per term.
The exact identity above therefore puts \(2\mathcal E(j)\) on the left with the series, leaving exactly \(B_j(R)\) on the right, including \(d(d-1)/(2R)\).
Since \(\rho^n\ge e^{-1}\) for integral \(1\le n\le R\), (9) holds with the stated constant.
The smoothing argument in [v32](../../claims/Yin_C_G0917_v32.md#energy) permits this retention of the same-side losses.

### Primitive tests and the joint constant (lines 55–96 and 270–302)

The full lists \(t,s\) are real by conjugation and \(t_j-s_j\) has only exterior terms.
For \(F_1\) successive removal of binomials gives integral Euler exponents \(u=K((t_j/j)_{j\ge1})\) by formal logarithms and the divisor sum of \(\mu_{\rm M}\).
Since \(aq\) is a power of two and \(m\) is odd, pairing squarefree divisors \(l,2l\) gives
\[
 4u_{2aqm}=\frac{2}{aqm}\sum_{l\mid m}\mu_{\rm M}(l)
                   (t_{2aqm/l}-t_{aqm/l})=(Kx_q)_m+(Kr_q)_m .
\]
This checks [v32 (7)](../../claims/Yin_C_G0917_v32.md#layer) at \(aq\), including \(a=q=m=1\).
It uses the original orbit regardless of any corrections used to determine \(N_p\).
Testing this element of \(4\mathbb Z\) and applying Cauchy–Schwarz to \(\mu_{\rm M}(l)/\sqrt l\) and \(x_{q,m/l}/\sqrt l\) gives (10).
The first squared norm is exactly \(V(m)>0\) by squarefree expansion, with \(V(1)=1\).

After weighting (10) by \(q\), enlarge the right side from divisors to all odd \(n\le m_q\).
For \(q\ge p\) put \(r=qn/p\).
Then \(qn=pr\) and, with \(c_l=s_{apl}/\sqrt l\),
\[
 qn|x_{q,n}|^2
   =\frac{4}{a^2p}\left|\sqrt2\,c_{2r}-c_r\right|^2 .
\]
The exact power of two dividing \(r\) is \(q/p\), so \(r\) determines the pair \((q,n)\).
Doubling also gives an injective list.
Both lists lie in \([1,R]\) by the stipulated cutoff.
Their images can intersect, for example at \(2\) for the adjacent levels \(p,2p\) with \(n=1\).
Each vector separately has norm at most \((\sum_{l\le R}|c_l|^2)^{1/2}\).
The triangle inequality on the common index set therefore costs exactly the allowed factor \((1+\sqrt2)^2\) after squaring.

Multiplication by \(a^2p/(4e(1+\sqrt2)^2)\) now charges the primitive sum at most \(e^{-1}\sum_{l\le R}|s_{apl}|^2/l\).
Adding twice the earlier increments uses at most \(2\mathcal E(ap)\) by (7), so a single application of (9) at \(j=ap\) gives (2).
At \(p=1\) all primitive levels occur, at \(p>Q\) none occur, and \(p=4Q\) charges all increments.
The proof also covers \(Q=1\), nonintegral cutoffs and \(R=d\) whenever admissible.
With (1) available, its simultaneous lower estimates may replace the earlier terms since they have positive coefficients.

### Moving orders and the remaining scope (lines 304–338)

Subtracting the earlier charges in (2) gives \(B^*\ge0\).
Keeping just one nonnegative summand and dividing by its coefficient gives exactly (11), including the factor \(V(m_q)/(pqm_q)\).
At \(p=1\), with all other orders one, \(R=\max(d,2qm,2Q)\) is admissible and \(R\le2Q\max(d,m)\).
We have \(1-e^{-1/R}\ge1/(2R)\), \(d(d-1)/(2R)\le d/2\), and \(-\log|\operatorname{disc}F_a|\le0\).
Hence for fixed \(Q\) and bounded \(a\mu\), (12) makes the right side of (11) tend to zero.
No bound on the growth of \(m\) independent of (12) entered.

Every finite limit at a fixed array position lies in the closed lattice \(4\mathbb Z\).
In particular \(c/4\) is a nonzero integer, and the next limit gives rational \(\alpha\).
If \(\alpha=u/v\) in lowest terms with \(v>0\), then \(v^l\) divides \(c/4\) for every \(l\), forcing \(v=1\), including the case \(\alpha=0\).
Even without the full geometric array an absolute limit strictly between four and eight is impossible.
These are pointwise conclusions in \(l\).
The degree term in lines 334–335 is the explicit cost in \(B_{ap}(R)\), with the discriminant of the powered polynomial subtracted logarithmically.
There is no uniform verification of (12), lower bound for the primitive deviations on genuine minima, or contradiction to bounded simultaneous cost.
The estimates do not settle [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [unrestricted common contract](../../tasks/Yin_T_G0002_v1.md#contract).

### Source completeness and limits of reliance

I found adequate support at the scopes used.
I accept the established source statements below at statement and applicability depth.
I did not re-audit entire external proofs, determine priority or perform proof-assistant verification.

* I checked [Den09 v1, §1, p. 1](../../literature/pdf/Den09.pdf#page=1) for the Haar probability convention and used [Hay59, Part I, §1.2, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for centered Jensen with boundary zeros allowed.
  The total logarithm has no division by degree.
  I checked [Smy71, printed p. 169](../../literature/pdf/Smy71.pdf#page=1) against [the source unit](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions).
  A nontorsion unit excludes zero and one, and eventually \(\exp\mu<\theta\) for the real root \(\theta>1\) of \(x^3-x-1\).
  The conclusion is equality with the reciprocal polynomial.
* I checked [MP10, Theorem 1.1(ii), p. 184](../../literature/pdf/MP10.pdf#page=2) at prime two and exponent \(u+1\), followed by reversal.
  For the angular bounds I used the recorded [GMR18 v2, §7, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) with unchanged logarithmic derivative under constant scaling and [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) for the two harmonic components of the analytic product, continuous on the closed disk.
* In Sha23, 14 May 2023, I checked [Corollary 7.26 and (7.6), p. 73](../../literature/pdf/Sha23.pdf#page=73) for finite residues applied curve by curve, and [Corollary 7.52, p. 88](../../literature/pdf/Sha23.pdf#page=88) for each nonconstant polynomial in the disk maximization.
  A constant polynomial permits the same boundary choice.
  I checked [Mas12, Problem 7(a), p. 2](../../literature/pdf/Mas12.pdf#page=2) for the general Newton recurrence through the common degree before its modular application.
  The resultant uses the [monic product convention](../literature/Lou97/Yin_U001.md#lou97-u001) only.
  The determinant identification here follows by evaluation.
  I checked [Mah64, Lemma 1, p. 257 and (3), p. 258](../../literature/pdf/Mah64--reprint.pdf#page=2) for the complex determinant bound and its Vandermonde use, transposing for rows.
  These passages supply attribution for the elementary steps above.
* I inspected [Escorcielo and Perrucci, arXiv:1606.06572v1, Theorem 3, p. 2](https://arxiv.org/pdf/1606.06572#page=2).
  It gives a lower bound for the product of ordinary edge lengths on a simple undirected graph on a subset of the distinct roots, with Mahler measure, subdiscriminant and size factors.
  This confirms the comparison at lines 204–206 only.
  Neither the signed moment estimate nor the reflected discriminant calculation uses that theorem.

For the accepted inputs to v61 I used [R1572](Yin_R_G1572_v1.md#finding) at the fixed ranks and two witnesses of v51, [R1557](Yin_R_G1557_v1.md#finding) at the retained-list contour estimates, [R1563](Yin_R_G1563_v1.md#finding) at the adjustable translated witness and [R1562](Yin_R_G1562_v1.md#finding) for the full v40 (4) with the pole definition from [v39](../../claims/Yin_C_G0917_v39.md#statement).
I also compared the root, rank and interpolation arguments with [R1522](Yin_R_G1522_v1.md#finding), [R1544](Yin_R_G1544_v1.md#finding), [R1548](Yin_R_G1548_v1.md#finding) and [R1553](Yin_R_G1553_v1.md#finding).
I rely on those reviewed upstream estimates within their hypotheses, without repeating the full finite interpolation, Laurent or entropy proofs.
The pre-assessment proofs of v25, v28, v39, v40 and v41 match the corresponding review digests.
For v51 the closing digest of R1572 is reproduced in memory by omitting the definition labels and extra blank line at 28 and 78–79 and restoring the earlier sentence at 101–103 on mass at zero.
These changes leave the two passages used here intact.
For v34 the current restriction to \(S\) in line 155 is precisely the restriction required in R1557.

I checked the operative formulas of v29 and v32 in the current files directly, without assuming byte identity with the earlier review inputs.
In particular the v32 pre-assessment text differs from R1551's digest.
I compared [R1551](Yin_R_G1551_v1.md#finding) for the primitive layer and smoothing, [R1483](Yin_R_G1483_v1.md#finding) for the divisor convention and [R0562 v476](Yin_R_G0562_v476.md#finding) for the disk product and two ordered losses.
The calculations above check the changed uses at \(aq\) and \(ap\) directly.
No earlier verdict is extended to the simultaneous selection or to the joint estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v62 statement](../../claims/Yin_C_G0917_v62.md#statement) | Entire fixed statement, common hypotheses, powers and corrections, (1) with the v61 condition, and the separate range of (2). |
| [Finding](#finding) | [Whole fixed v62](../../claims/Yin_C_G0917_v62.md) | All 338 lines at the specified digest, including all hypotheses, arguments, dependencies at their actual uses and limitations. |
| [Finding](#finding) | [Energies](../../claims/Yin_C_G0917_v62.md#energies) | Open disk, distinct ordered labels, all \(H_q\), simultaneous selection, both inequalities in (1) and uniformity. |
| [Finding](#finding) | [Budget](../../claims/Yin_C_G0917_v62.md#budget) | Full statement of (2), reciprocity, uncorrected lists, divisor weights, all choices of test orders, cutoff and empty sums. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0917_v62.md#moments) | Entire derivation of (3)–(4) on every lifted boundary, signs, all necessary orders, exact averages and uniform errors. |
| [Finding](#finding) | [Resultants](../../claims/Yin_C_G0917_v62.md#resultant) | (5)–(6), mixed multiplicities, quotient determinant, inverse branches, all ordered products, summation of (1) and EP17 comparison. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v62.md#reflection) | (7)–(9), all increments, powered discriminant, reciprocal losses, circle cases, logarithmic series and constants. |
| [Finding](#finding) | [Primitive sums](../../claims/Yin_C_G0917_v62.md#primitive) | Integral Euler list, modulus four, (10), both frequency lists, overlaps and complete proof of (2). |
| [Finding](#finding) | [Moving orders](../../claims/Yin_C_G0917_v62.md#moving) | (11)–(12), sufficient condition, fixed-position limits, rationality, integrality and two absolute values. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0917_v62.md#scope) | Degree cost, powered discriminant and missing general lower test. |
| [Finding](#finding) | [C0917 v61 hypotheses](../../claims/Yin_C_G0917_v61.md#statement) | Bounded simultaneous rotated costs, fixed \(Q\), upper bound on mass and degree preservation for v62. |
| [Finding](#finding) | [v61 labels](../../claims/Yin_C_G0917_v61.md#polygons) | Base powers, depths, lifts and angle convention only. |
| [Finding](#finding) | [v61 orders](../../claims/Yin_C_G0917_v61.md#orders) | Ranks, common transition, both analytic functions, cutoffs and tested contour identity (4)–(5). |
| [Finding](#finding) | [v61 components](../../claims/Yin_C_G0917_v61.md#components) | Projected disks, radii, branches, eligibility, marking and matching. |
| [Finding](#finding) | [v61 contours](../../claims/Yin_C_G0917_v61.md#contours) | (7)–(9) for the vanishing exponent, every branch, separation, oriented holes and retained atoms. |
| [Finding](#finding) | [v61 sectors](../../claims/Yin_C_G0917_v61.md#sectors) | (10), sign classes, equal surplus, path induction, injectivity and the first-moment tail of (11). |
| [Finding](#finding) | [v61 coverage](../../claims/Yin_C_G0917_v61.md#coverage) | (12) via the two types of angular images and all pole scales required by v40. |
| [Finding](#finding) | [v61 selection](../../claims/Yin_C_G0917_v61.md#selection) | Whole reached components through (13), bounded stopping steps, positive weight, margin, bounded counts and uniform contour control. |
| [Finding](#finding) | [Selected v61 decision](../../claims/Yin_C_G0917_v61.md#decision-simultaneous-dyadic-polygons) | Confirmed selection of the independent finding and unchanged inputs through (13). |
| [Finding](#finding) | [R1590](Yin_R_G1590_v1.md#finding) | Compared after the independent checks, for the matching v61 input and coverage through selection only. |
| [Finding](#finding) | [v51 scales](../../claims/Yin_C_G0917_v51.md#scales) | Fixed-rank spacing at each corrected level. |
| [Finding](#finding) | [v51 witnesses](../../claims/Yin_C_G0917_v51.md#witness) | Both analytic constructions, signs and bounds before the v51 matching argument. |
| [Finding](#finding) | [v22 root](../../claims/Yin_C_G0917_v22.md#power) | Dyadic congruence, integral extraction and rotated orientation. |
| [Finding](#finding) | [v22 Euler list](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion, support and formal logarithm. |
| [Finding](#finding) | [v25 dyadic powers](../../claims/Yin_C_G0917_v25.md#dyadic) | Integral root and maximal-modulus survival only. |
| [Finding](#finding) | [v28 reflection](../../claims/Yin_C_G0917_v28.md#reflection) | Bounded earlier mass and the single measure through twice the fixed-rank endpoint. |
| [Finding](#finding) | [v29 bounds](../../claims/Yin_C_G0917_v29.md#bounds) | First part of (A), common deletion, cutoff and fixed-rank quantifiers. |
| [Finding](#finding) | [v29 ranks](../../claims/Yin_C_G0917_v29.md#ranks) | (18) and the conversion to additive spacing in v61. |
| [Finding](#finding) | [v34 meromorphic function](../../claims/Yin_C_G0917_v34.md#meromorphic) | Shallow subtraction, (3)–(4), sign and residue normalization. |
| [Finding](#finding) | [v34 contour](../../claims/Yin_C_G0917_v34.md#contour) | (5), local geometry and (8) for the retained factors and analytic product. |
| [Finding](#finding) | [v41 translated function](../../claims/Yin_C_G0917_v41.md#witness) | (7)–(9), fixed Taylor data, real coefficients, adjustable cutoff, degree and pole bounds. |
| [Finding](#finding) | [v39 pole probability](../../claims/Yin_C_G0917_v39.md#statement) | Definition (2)–(3) with all subsequences. |
| [Finding](#finding) | [v40 coefficient bound](../../claims/Yin_C_G0917_v40.md#statement) | Every premise of (4), permitted replacement witnesses, bounded scales and order of quantifiers. |
| [Finding](#finding) | [C0345 v401 disk product](../../claims/Yin_C_G0345_v401.md#collision) | Folded distances, boundary maximum and ordered discriminant factors only. |
| [Finding](#finding) | [C0909 v7 divisor operator](../../claims/Yin_C_G0909_v7.md#coefficients) | Reflected convention and divisor weights only. |
| [Finding](#finding) | [C0917 v32 coordinates](../../claims/Yin_C_G0917_v32.md#statement) | (1) at \(aq\), real folded and exterior lists. |
| [Finding](#finding) | [v32 layer](../../claims/Yin_C_G0917_v32.md#layer) | Odd indices of (7) for all three lists and original Euler integrality. |
| [Finding](#finding) | [v32 smoothing](../../claims/Yin_C_G0917_v32.md#energy) | Ordered pairs and variable smoothing radius in the argument for (8), retaining the two losses in v62. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, total logarithm and root normalization. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published theorem on p. 169 at the strict threshold for the eventual joint application. |
