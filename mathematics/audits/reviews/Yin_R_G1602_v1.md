---
author: Yin
---

# Independent review of close pairs of opposite signs for integral roots of quotients

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v75](../../claims/Yin_C_G0917_v75.md#statement) at its stated scope.**
I found no mathematical gap in (2), the divergence implication, the reciprocal unit consequence, the transition estimate (3) or the signed lower bounds (4).
The signed lists need no powering relation.
The conclusion on limiting counts in lines 133–134 is domination as specified by (4).
The proof gives neither equality of the counting measures nor matching at the transition itself.

At 2026-12-13T01:52 UTC I completed this review for Yin as a separate Codex agent outside development and repair, with no proposer discussion or defense.
I inspected the entire fixed working text, lines 1–225, 16,800 bytes, SHA-256 `6CC700B1802CBC4D9E88724369339345742E02D5F051B698D814DFE3C2C3CC4C`.
I formed my findings from the candidate and the mathematical premises before consulting the earlier R findings, then compared their bindings and the current uses.
This is a mathematical review of the written proof.
It makes no Claim or Task decision.

### Reduced inputs and the two choices of cutoff (lines 10–83)

The constant terms make both polynomials primitive.
A primitive common divisor and the two integral quotients have constant terms of modulus one, so normalization preserves the ratio including its formal expansion.
The nontorsion divisor survives and excludes an identically zero difference.
Writing the common factor as \(D\), one removes \(m(D)\ge0\) from each measure and from the difference measure by additivity, even when the difference vanishes at zero.
For either reduced polynomial the centered Jensen sum is exactly the sum of the depths of its open-disk roots with repetition.
Circle roots have zero charge.
In particular \(v_l\le M_0\) and \(|z_l|\ge e^{-M_0}\).

Successive binomial removal from the integral series \(G\) gives integral \(e_n\), and a finite list would make \(X/Y\) a rational product of integral powers of binomials with only torsion divisors in \(\mathbb C^\times\).
In [v29 (A)](../../claims/Yin_C_G0917_v29.md#bounds) the product for the threshold list itself qualifies with \(\Lambda=e^{M_0}\).
The same deletion \(k_0\) works at each fixed \(T>k_0\).
Write \(N=N_i=n_{k_0+1}\) and \(b=b_i\) at each input.
At \(T=k_0+1\), an empty threshold list would bound the absolute exponent mass through \(N\) by \(k_0\), contradicting the presence of \(k_0+1\) nonzero integers.
Thus \(N M_0\ge(\log b)/10\), giving \(D_i\ge1/(10M_0)>1\).
At general fixed \(T\), (18) gives \(N/n_T>1-10C_TM_0/\log b\), so eventually
\[
  n_T-N\le20C_TM_0D_i,\qquad
  m_i/D_i=\sqrt{\log b_i}+O(1/D_i),\qquad m_i/N_i\le1/\sqrt{\log b_i}.
\]
The starting index can depend on \(T\).
In particular \(K_i(0)=e_N\ne0\).

In [v41 through (6)](../../claims/Yin_C_G0917_v41.md#indices) the count through \(N\) is fixed, meeting [v28 (2)](../../claims/Yin_C_G0917_v28.md#statement) eventually.
The bounded earlier absolute mass follows from v28 (3) at that fixed rank, and v28 (6) supplies one reflected measure through \(2N\) without a count hypothesis through \(2N\).
Subtracting the earlier harmonic columns costs bounded variation and leaves just \(e_n\) at \(N\le n<N+m_i<2N\), with zero entries below \(N\).
For \(L=N+m_i\) the omitted list in [v41 (7)](../../claims/Yin_C_G0917_v41.md#witness) costs at most
\[
  \frac{2}{b_iL}\sum_{D_i v_l<\alpha_0}(e^{Lv_l}-1)
     \le 2M_0 b_i^{\alpha_0(1+m_i/N)-1}=o(1)
\]
by the two Poisson modulations, for each fixed \(\alpha_0<1\) in the allowed range.
Conjugation preserves signs and the cutoff.
No angular conclusion requiring the power map is used.

For \(D_l(z)=(z-z_l)/(1-\bar z_l z)\) the logarithmic derivative multiplied by \(z\) equals
\[
 \frac z{z-z_l}+\frac{\bar z_l z}{1-\bar z_l z}.
\]
The negative of its coefficient at \(n>0\) is \(z_l^{-n}-\bar z_l^n\).
Thus the parentheses of v41 (8) vanish through order \(N-1\) and division by \(z^N\) gives \((1+j/N)e_{N+j}\) for \(0\le j<m_i\).
Since the second fraction is regular on the disk, the remaining singular terms give exactly [v70 (2)](../../claims/Yin_C_G0917_v70.md#statement) on the punctured disk.
The Blaschke product clears every occurrence, even if a repeated root contributes just a simple pole.
It has at most \(M_0D_i/\alpha_0\) factors, constant of modulus at least \(e^{-M_0}\) and boundary modulus one.
The numerator has bounded Hardy norm by the bounded convolution kernel for \(t_+\eta(t)\) and the additional cost at most \(M_0D_i/(\alpha_0 b_iN_i)\) from the Poisson kernels.
Both analytic entries have real coefficients.

At cutoff \(1/2\) take this entire retained list as the signed list for [v71](../../claims/Yin_C_G0917_v71.md#statement).
It has total depth at most \(M_0\).
Fix the original numerator bound \(H\) first, then an integer \(T\) with \(T-k_0>2(1+H)e^{26H}\).
A fixed \(C\ge1\) strictly larger than the spacing constant includes all \(T-k_0\) nonzero entries in \(0\le j<CD_i\) eventually.
This gives the strict inequality in v71 (1) without requiring any uniform threshold for growing ranks.

### One fixed pair, all scales and the unit consequence

I checked that the presentation in [v70 (3)](../../claims/Yin_C_G0917_v70.md#statement) works simultaneously for every fixed multiple.
The common analytic multiplier keeps the clearing orders and gives \(|B'_i(0)|\ge c_0=e^{-M_0}/(1+H)\) with both suprema at most one.
The coefficient collision uses \(B'_i A'_i,(B'_i)^2\) with combined squared coefficient sum at most two and threshold \(c_0^2/2\).
A first disagreement \(d_i=O(D_i)\) lies below \(m_i\), and truncation through it preserves the tested coefficient.
The shifted test of v70 uses \(1+d_i/N_i\) and the extra exponent \(d_i v_+/R_i=o(N_i/R_i)\) in the unbounded \(d_i/R_i\) case.
Thus the cleared primitive and all denominator zeros can be tested together even with collisions.
The bounded case gives divisibility directly.
On the strict chain the removable quotient has no negative-weight coefficients by the bounded holomorphic mean argument of v68.
Testing the convolution at the kernel therefore passes the identity to the next face, down to the constant.
The resulting first-disagreement formula gives leading modulus at least \(c_0^2\) at disagreement, contradicting the threshold.

Capping at \(m_i\) and dropping terms only at orders with divergent ratio to \(D_i\) leaves \(h_i/D_i\to\infty\).
The ordered group, fixed supports and common factor in [v71](../../claims/Yin_C_G0917_v71.md#extraction) specialize with all required strict comparisons eventually, so cancellation by a series of nonzero constant preserves this horizon.
The original scale is \(D_i\), with \(\lambda_0=0\) allowed.
Subsequent basis maxima are at least one, are little-oh of the preceding scale and give nonzero maps decreasing the rank.
There are finitely many stages even with a repeated initial group.

For the reduced Laurent pair the common zero locus has codimension at least two or is empty by the separating resultant.
The bounded relations of [BMZ07, Theorem 4.1](../../claims/Yin_C_G0345_v236.md#source) on its fixed components are eventually avoided.
Thus removing all cyclotomic factors from \(Q_i\) leaves \(G_i\) with nonzero integral resultant against \(P_i\).
The bound on the positive log parts including the leading factor is \(O(D_i)\) by the fixed lengths and degrees \(O(D_i)\).
It bounds both the log resultant and the sum of negative log parts separately.
A prime dividing the initial scalar \(q_0\) would give \(p\)-adic resultant norm at most \(|q_0|_p^{h_i}\).
Indeed the agreement beyond \(\deg P_i\) and integral coprimality give coefficient maximum one for \(Q_i\) and \(G_i\) at \(p\).
The small roots have product of absolute values \(|q_0|_p\), and the truncated agreement bounds \(|P_i(x)|_p\) by \(|x|_p^{h_i}\) there.
The large-root factors cancel the leading coefficient norm.
This contradicts \(h_i/D_i\to\infty\), proving \(|q_0|=1\).

At the original scale [v37 (3)](../../claims/Yin_C_G0917_v37.md#statement) uses the original Blaschke degree bound and the agreement through orders below \(h_i\), preserved by the diagonal derivative operator.
It gives \(\int |P/Q|\le H\).
For constant \(Q=\pm1\), the \(r\) nonzero integral coefficients of \(P\) have moduli at most \(H\).
The integer-frequency bound gives \(26H\ge\sum_{a=1}^r1/(a+1)\ge\log((r+2)/2)\) since the frequencies are eventually distinct and the absolute integrals converge by phase averaging.
Thus \(\ell(P_i)\le Hr\le2H(e^{26H}-1)\), contradicting v71 (1) since \(h_i>CD_i\) eventually.
This ensures positive rank and at least two terms of \(Q\).

For [v58](../../claims/Yin_C_G0917_v58.md#statement), coprimality and integrability put the torus zeros in a fixed algebraic set of codimension at least two.
A nonreciprocal factor meets its inverse there, and a reciprocal factor at a smooth zero with \(P\ne0\) would give a divergent transverse integral after the real twist.
The singular set is covered by intersection with a coprime partial derivative after a monomial shift.
Boyd's measure-one characterization would force a full cyclotomic fiber, impossible by its Zariski density in a codimension-one translate.
This proves positivity independently of the upper bound.
The first moments in v71 telescope to \(m(Q)\) since \(U_j(+\infty)=m(Q^{(j+1)})\) and the terminal face is the unit scalar.
Disjoint compact depth tests give \(m(Q)\le M_0\).
Each face then has the same upper bound and is reciprocal up to sign by the small-measure argument of v36.
Indeed its specializations have limiting upper measure at most the face measure by using the continuous majorants \(\max(\log|\cdot|,-L)\) of the singular logarithm.
Eventually their leading coefficients are units, and Smyth applies to every irreducible factor except \(z-1\), which is reciprocal up to sign.
Eventual separation of the support and its reflection lifts the identity.

The same absence of bounded relations excludes nontorsion circle roots eventually by BMZ07 on the torus-zero locus, empty in rank one.
It gives the full Lawton limit \(m(Q_i)\to m(Q)\), allowing zeros.
Apply v58 with its \(W=M_0<\log\theta\), where \(2^{1/8}<5/4<\theta\) for \(\theta^3-\theta-1=0,\ \theta>1\).
For any requested \(W>M_0\) use that number as \(W'\) there.
Eventually \(0<m(Q_i)<\min(W,\log\theta)\).
The end coefficients are units, and removal of cyclotomic factors leaves a nonempty product of monic irreducibles with no circle root.
Smyth's strict threshold gives reciprocity of each, so any survivor supplies the required nontorsion unit.
This uses arbitrarily large \(b\) to choose one sequence and extraction, with no strict eventual bound by \(M_0\) inferred from equality of the limit.

### The transition atom, including moving zeros (lines 81–125)

For a compact rectangle in \(0<\Re s<1\), choose \(\alpha_0\) strictly between its largest real part and one.
The new witness has no pole there.
It retains the same \(K_i,N_i,m_i\), hence the same agreement with the already selected \(P_i/Q_i\) below \(h_i\).
Here \(N_i/D_i=\log b_i\to\infty\), and the witness bounds may depend on this fixed rectangle.
Thus [v37, part 1](../../claims/Yin_C_G0917_v37.md#exclusion) excludes all those zeros for nonidentically zero restrictions.
At \(\Re s=0\), Haar translation and \(\int |P/Q|<\infty\) give finite integrals of the restricted absolute quotient over \([-n,n]\) for all integers \(n\ge1\) almost surely.
By [v36](../../claims/Yin_C_G0917_v36.md#coprime) the full restrictions have no common zero anywhere almost surely.
An axis zero of order \(k\ge1\) would give a nonintegrable \(|t-t_0|^{-k}\) singularity.

For a normalized factor \(H\), including \(Q\) up to sign, let \(U_H\) denote its mean on the original flow.
The [local argument of v51](../../claims/Yin_C_G0917_v51.md#moments) works for complex coefficients and every bounded real interval.
A separating integral coordinate gives bounded degree span \(d\) and a coefficient of modulus one on each circle slice.
The mean is bounded below by \(-d\log2\) by root expansion and above by the logarithm of the bounded sum of coefficient moduli.
The centered linear-factor logarithms have uniformly bounded square integrals, since for \(1/2\le r\le1\) one has \(|1-re^{it}|^2\ge2t^2/\pi^2\) for \(|t|\le\pi\), and the modulus is at least \(1/2\) for \(r\le1/2\).
This permits Fubini across the axis as well as truncation for continuity.
The logarithmic Laplacian gives \(2\pi\) times each zero order.
Averaging and translating the imaginary coordinate gives, for nonnegative smooth compactly supported \(\psi\) of integral one and Borel depth sets \(E\),
\[
 U_H''(E)=2\pi\,\mathbb E_\chi
   \sum_{\substack{H_\chi(s)=0\\\Re s\in E}}\psi(\Im s).
\]
Here zero counts include orders, ignoring identically zero restrictions on a null set.
The identity extends from smooth tests by local finiteness using smooth majorants and measurable counts by persistence on disks and monotone approximation.
Consequently \(U_0''(\{0\})=0\) and \(\omega_0((0,1))=0\).

For greatest exponent \(\tau_H\) and width \(w_H=\lambda_0(\tau_H)\), the two ordered coefficients give
\[
 \max(0,\log|b_H|-v w_H)\le U_H(v)
      \le\log\sum_\gamma |a_\gamma|+\max(0,-v w_H)
\]
for \(H=\sum a_\gamma X^\gamma\) with last coefficient \(b_H\).
These bounds and convexity give limiting slopes \(-w_H,0\), including tied weights.
The full mass of \(U_H''\) is \(w_H\), zero for width zero.
For \(Q\), reciprocity gives \(U_0(-v)=wv+U_0(v)\).
Symmetry and absence of an atom at zero give positive-half-line mass \(w/2\), so
\[
  w/2\le\int_{(0,\infty)}v\,d\omega_0
       =m(Q)-m(Q^{(1)})\le m(Q).
\]
This only uses \(m(Q^{(1)})\ge0\), without assuming equality.
No zero-face divisibility, second-moment bound or tightness hypothesis from v51 enters.

Take one normalized absolute irreducible factor of positive width with \(U_H''(\{1\})>0\).
The Borel formula gives positive probability of a zero somewhere on that line.
The imaginary part can vary with the character.
For the reflected factor
\[
 H^\#=\sum_\gamma\overline{a_\gamma}e^{-2\lambda_0(\gamma)}X^{-\gamma}
\]
the restriction is \(\overline{H_\chi(2-\bar s)}\), so there is a common zero on that event.
The complex version of v36 excludes common zeros anywhere almost surely for a coprime pair.
Its separating resultant permits complex parameters avoiding common zeros in each neighborhood, and the holomorphic product over the zeros in each isolating rational disk detects a common zero on a Haar null set there.
The countable covering is essential since the zero may move.
Reflection preserves irreducibility, so [v52's association argument](../../claims/Yin_C_G0917_v52.md#reflection) gives
\[
 H^\#=d_H X^{-\tau_H}H,\qquad d_H=\overline{b_H}e^{-2w_H},\qquad d_H b_H=1 .
\]
Thus \(\log|b_H|=w_H>0\).
Only this necessary condition is used.
Other zeros of \(H_\chi\) may have different depths, and the charge at one is bounded by the entire width regardless of their motion.

A single late order-preserving specialization separates the finitely many factor supports.
Reversing the specialized constant-one factors gives monic factors of a monic integral polynomial after normalizing the sign of \(Q\).
All factor coefficients are algebraic integers.
In a common finite normal field, uniqueness with the given normalizations permutes factors with multiplicity and preserves support.
In an orbit with a contributing factor the map to last coefficients has equal-size fibers on the distinct conjugates of \(b_H\) by transitivity.
Every factor has nonnegative measure by its initial coefficient.
Taking one occurrence per distinct conjugate and using the other extreme gives
\[
 0<\mu=m(b_H)=\sum_{x\sim b_H}\log^+|x|\le m(Q)<\log2 ,
\]
where the sum runs over the distinct conjugates.
The nonzero integer norm has modulus one, and \(b_H\) is nontorsion.

For all conjugates with \(\log|x|=w_H\), the pairs \((x,\bar x)\) have both projections injective and exact common product \(b_H\overline{b_H}>1\).
Thus [C0345 v916 (2)](../../claims/Yin_C_G0345_v916.md#statement) applies with every exponent one, including real entries, overlap, torsion quotients and neutral conjugates elsewhere.
Let \(d=\deg b_H\), let \(\ell\) be the number of these pairs and put \(D_*=\deg(b_H\overline{b_H})\).
The generated unit has maximum absolute log at most \(2\mu/\ell\) by summing the two sign masses after conjugation, and mean absolute log at most \(4\mu/d\) by averaging one pair.
The [raw quadratic floor](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) therefore gives \(D_*\ge\sqrt{d\ell}/(\sqrt{80}\mu)\).
The incidence matrix of the transported pairs scaled by \(D_*\) has entries at most one since any prescribed product image has probability \(1/D_*\) and at most one pair hits an entry per automorphism.
Each row has sum \(r=D_*\ell/d\), so averaging in a row gives \(\big|\log|x|\big|\le2\mu/\ell+\mu/r\) by charging the opposite sign at most \(\mu\).
The same floor at \(b_H\) gives \(1/10\le2t^2(2+\sqrt{80}\,t)\) for \(t=\mu\sqrt{d/\ell}\).
At \(t=1/8\) the increasing right side is \((4+\sqrt5)/64<1/10\).
Hence \(\ell/d<64\mu^2\).

Widths are constant within each orbit and add to \(w\) by uniqueness of the ordered end exponents.
The second derivatives add as positive measures.
Even counting the full width of every eligible occurrence gives
\[
 \omega_0(\{1\})\le64m(Q)^2w\le128m(Q)^3.
\]
Only this atom is lost from the sum of first moments on the strict intervals, with weight one.
The remainder is at least \((1-128M_0^2)m(Q)>0\) since \(128M_0^2<2(\log2)^2<1\).
When \(w=0\) all of this positive moment comes from later stages.

### Signed local counts above the transition (lines 127–164)

Fix a compact test rectangle in \(\Re s>\rho_j\) and a small fixed \(\xi>0\).
At \(j=0\) the residual \(q_i^2 A_i(z_i)-B_i(z_i)p_iq_i\) in [v37 (4)](../../claims/Yin_C_G0917_v37.md#residual) has expected absolute value \(O(e^{-v h_i/D_i}+D_i/N_i)\) at real part \(v>0\).
Disk averaging gives convergence to zero in expected supremum on the rectangle, hence a vanishing tolerance outside probability \(o(1)\).
Here \(p_i=P_i(z_i(s)), q_i=Q_i(z_i(s))\).
At \(j>0\) use the normalized pair of v71.
For a rectangle of imaginary length \(L\), each specialized zero has expected lift count at most \(L/(2\pi R_i)\).
The resultant bound therefore makes the expected aggregate \(\log^-|p_i|\) loss at zeros of \(q_i\) of order \(O(D_i/R_i)\).
The threshold \(\sqrt{h_iD_i}/R_i=o(h_i/R_i)\) in v71 (5) costs \(O(\sqrt{D_i/h_i})=o(1)\).

In either case excluding clearing modulus below \(\xi\) at \(s=1\) costs at most \(\log(1/c_0)/\log(1/\xi)\) by centered Jensen.
On retained sequences with converging phases the bounded clearing functions admit a locally uniform limit \(B\) on further extraction with \(|B(1)|\ge\xi\).
The denominators converge to the indicated face, since omitted exponents divided by \(R_i\) tend to positive infinity.
For a limiting zero \(s_0\) of order \(k\) in the interior, choose the radius less than \(\min(\pi/2,(\Re s_0-\rho_j)/3)\), shrinking to isolate zeros of the denominator and \(B\).
At the original stage \(p_\chi(s_0)\ne0\) almost surely in the simultaneous sense of v36, so one may also keep the numerator zero-free there.
The residual gives uniform boundary convergence \(F_i(z_i)\to p_\chi/q_\chi\) at that stage.
At later stages the normalized numerator and boundary lower bound on the clearing modulus give boundedness.

Put \(R_i=R_{i,j}\), \(t_i=N_i/R_i\) and \(\beta_i=(\log b_i)/t_i=R_i/D_i\).
Then \(t_i\to\infty\) and \(\beta_i\to\rho_j\), with \(\beta_i=1\) at the original stage and \(\beta_i\to0\) later.
Eventually all signed lifts in the rectangle come from the retained list, since \(D_i v_l>1\) at stage zero and \(D_i v_l\to\infty\) uniformly there at each later stage.
In the isolating disk about \(s_0\), comparison of the clearing functions bounds the total number of signed lifts by \(\operatorname{ord}_{s_0}B\) eventually.
The same comparison on smaller concentric disks forces all lifts in the isolating disk to tend to \(s_0\).
The derivative \(z_i'=-z_i/R_i\) preserves orders and gives, modulo a holomorphic term,
\[
 F_i(z_i)=\frac{z_i^{-N_i}}{b_i t_i}
   \left(\frac{(C_i^+)'}{C_i^+}-\frac{(C_i^-)'}{C_i^-}\right).
\]
Multiplication by \(b_i t_i z_i^{N_i}s^n\) and integration give power-sum differences \(O_n(\Delta_i)\) with
\[
 \Delta_i=t_i\exp(-t_i(v_--\beta_i))=O(e^{-\kappa t_i}),
 \qquad 0<\kappa<v_--\rho_j .
\]
The integer count difference vanishes eventually by \(n=0\).
After fixing the bounded common count \(e\), Newton's recurrence through \(e\) for the bounded roots gives \(\ell(C_i^+-C_i^-)=O(\Delta_i)\).
On the boundary \(J_i=C_i^+/C_i^--1\) and \(J_i'\) are \(O(\Delta_i)\).
Replacing \(J_i'/(1+J_i)\) by \(J_i'\) costs
\[
 O\left(t_i\exp\big(t_i(\beta_i+v_+-2v_-)\big)\right)=O(e^{-c t_i})
\]
for some \(c>0\) by the strict disk margin.
For \(L_i=b_i^{-1}z_i^{-N_i}J_i\) this linear term gives \(L_i'/t_i-L_i\) and \(C_i^-L_i\) is holomorphic.

To check \(e\ge k\), solve \(g_i+g_i'/t_i=C_i^- f\) for any fixed polynomial \(f\) by the finite alternating derivative sum.
In fact \(g_i=\sum_{a\ge0}(-1/t_i)^a(C_i^- f)^{(a)}\) telescopes, is bounded on the circle and converges to \((s-s_0)^e f\).
Integration by parts annihilates the linear term against \(g_i\) since the resulting integral is \(-\oint C_i^- f L_i\,ds=0\).

* At \(j=0\) the [v51 order calculation](../../claims/Yin_C_G0917_v51.md#multiplicity) now gives \(\oint (s-s_0)^e f p_\chi/q_\chi\,ds=0\).
  If \(e<k\), taking \(f=(s-s_0)^{k-e-1}\) gives a nonzero residue.
  The actual pole count of v37 alone would not give this signed assertion.
  The only use of the original labels in this calculation is their signed principal parts and clearing multiplicity with \(b_i\) in place of \(a_i\).
* At \(j>0\) no coprimality of the faces is needed.
  The cleared derivative residual of v71 has bounded supremum and vanishes to order \(h_i\), so on the circle the error after division is \(O(e^{-v_- h_i/R_i})\).
  Testing \((1-t_i^{-1}d/ds)(L_i+p_i/q_i)\) as above gives \(\oint C_i^- f p_i/q_i\,ds=O_f(e^{-c' h_i/R_i})\) for some \(c'>0\), since \(h_i\le m_i=o(N_i)\).
  For the monic \(T_i\) on the \(k\) local zeros of \(q_i\), both \(V_i=q_i/T_i\) and its inverse are bounded by the boundary estimates and maximum principle.
  In [v71's polynomial quotient](../../claims/Yin_C_G0917_v71.md#determinant), the divided difference of \(T_i\) has bounded coefficients and degree below \(k\) in each variable.
  Testing the first \(k\) monomials therefore gives an exponentially small remainder for \(C_i^-p_i/V_i\), including all orders at repeated zeros.
  If \(e<k\), replacing \(s^e\) by \(C_i^-\) in the domain basis has determinant one.
  Multiplication by \(p_i/V_i\) has this one exponentially small column and the other columns bounded by the contour formula.
  Its determinant is the product over the \(k\) roots with repetition by triangularity in each local power basis.
  Thus \(\prod_{T_i(x)=0}|p_i(x)|=O(e^{-c' h_i/R_i})\), contradicting the lower bound \(\exp(-\sqrt{h_iD_i}/R_i)\) on retained angles.

Both checks include \(e=0\) in the contradiction and permit arbitrary splitting.
A failing subsequence would still admit the fixed-count extraction.

### One matching at the actual centers (lines 165–179)

Take \(a_i=\exp(-\kappa t_i/(2e))\) for the now positive fixed \(e\).
A common radius in \([a_i,2a_i]\) avoids the finitely many pair tangencies and circumradii of noncollinear triples of distinct centers.
Coincident centers need just one disk, retaining all occurrences.
At each component boundary every positive lift has distance at least \(a_i\), so \(|C_i^+|\ge a_i^e\), whereas the difference there is \(O(a_i^{2e})\) by boundedness of the region.
The straight polynomial homotopy is zero-free on the whole boundary.
Even with holes the count inside is locally constant in the homotopy parameter.
Indeed at any parameter isolate all distinct roots of the monic polynomial in disjoint small disks avoiding that boundary and apply disk Rouché for nearby parameters.
These disks already account for all \(e\) roots.
This verifies the homotopy argument in line 168 without treating a whole component as a disk.
The component counts agree, and the sum exhausts both lists.
A chain of at most \(e\) disks has diameter at most \(4ea_i\), giving a bijection with that displacement bound.

On the convex original disk the exponential map has derivative of modulus at most \(1/R_i\).
Both depths are at least \(v_-/R_i\), hence the relative displacement is at most
\[
  (4e/v_-)\exp(-\kappa t_i/(2e))
        \le (4e/v_-) b_i^{-\kappa/(4e)}\le b_i^{-\delta_i}
\]
eventually because \(\delta_i\to0\).
Conversely let \(z\) be any listed point with lift \(s\) there and \(z'\) any eligible partner.
Since \(|z|\ge e^{-v_+}\), \(v_z\le v_+/R_i\) and \(b_i^{-\delta_i}\to0\), the local logarithm gives a lift
\[
 s'=s-R_i\log(z'/z),\qquad
 |s'-s|\le2R_i|z'-z|/|z|\le2e^{v_+}v_+ b_i^{-\delta_i}=o(1).
\]
It lies inside the same fixed disk since the listed lifts approach its center.
The period \(2\pi\mathrm i R_i\) prevents a second copy of any occurrence there.
Thus no eligible edge crosses the disk's set of occurrences.
Replacing a deficient internal matching by the bijection would increase the global cardinality.
Every maximum matching therefore saturates this set.
One may fix a single maximum matching per input before varying the angle, disks or stage.
Disjoint test disks count separate lifts, with periodic copies allowed in different disks exactly as in the lift average.

### Averaging, angular length and uniformity (lines 181–225)

Let \(X_f\) count limiting zeros and \(Y_{i,f}^{\pm}\) count matched lifts of a given sign with weight \(f(s)=\phi(\Re s)\psi(\Im s)\), taking both tests nonnegative and smooth with compact support and \(\int\psi=1\).
The depth support lies strictly above \(\rho_j\).
The first count is lower semicontinuous by disk persistence with value zero at identically vanishing restrictions.
The second is measurable by periodization for the fixed matching.
At \(X_f>u\ge0\), finitely many disjoint isolating disks retain a sum of orders times minimum weights greater than \(u\).
If no neighborhood and starting index worked on retained angles, shrinking neighborhoods would give a failing phase sequence converging to this character.
Extract \(B\), shrink the disks further if needed and apply the preceding counts to contradict failure.
This works for all required characters outside a Haar null set.

Each nontrivial character has eventually zero mean under the unconditioned phase law by eventual avoidance of each fixed relation.
Uniform trigonometric approximation gives weak convergence to Haar.
Use the increasing open unions of the neighborhoods by starting index, subtract the two discarded probabilities, let the starting index tend to infinity and finally send \(\xi\downarrow0\).
This gives
\[
  \Pr(X_f>u)\le\liminf_i\Pr(Y_{i,f}^{\pm}>u).
\]
No independence or Haar convergence after conditioning is assumed.
Integration and Fatou give the mean inequality.
With \(\theta\) uniform in radians a lift has imaginary part \(R_i(\theta-2\pi\theta_l+2\pi n)\).
Summing over \(n\in\mathbb Z\) and averaging gives \(1/(2\pi R_i)\) per occurrence for \(\psi\).
The \(2\pi\) in the zero identity cancels this factor, giving (4) for either sign on the same extracted sequence.

For fixed tests \(0\le\phi_j\le v\), the finitely many scaled supports give eventually disjoint original depth ranges because successive scale ratios tend to zero.
Hence the sum of the lower limits is bounded by the lower limit of the total matched depth of that sign.
Only then increase the tests to \(v\) on the strict intervals.
For every eligible pair
\[
 |v_l-v_{l'}|\le e^{M_0}|z_l-z_{l'}|
       \le e^{M_0} b_i^{-\delta_i}\min(v_l,v_{l'}),
\]
by the radial mean value bound.
The uniform relative error tends to zero and the total depth is bounded.
This proves the same lower bound \((1-128M_0^2)m(Q)\) for the lower limit of the sum of minima.

By (3) one stage has positive strict moment.
Countably many inner intervals with rational endpoints and buffers \(0<A<A'<B'<B<2A,\ A>\rho_j\) cover its strict region.
Some \((A',B')\) has positive mass.
Choose \(\phi\) positive there and supported on a compact subset of \((A,B)\), and a nonnegative \(\psi\) of integral one supported in \((-\pi A,\pi A)\).
The identity for the mean gives \(\Pr(X_f>0)>0\).
The probability inequality at \(u=0\) gives a positive lower limit for seeing at least one matched positive lift.
The compact buffer and the uniform depth ratio put its partner in \((A,B)\) in scaled depth eventually.
Thus the event lies in the union of the positive arcs from the fixed submatching with both depths in \([s,2s]\), \(s=A/R_i\), since
\[
 \|\theta/(2\pi)-\theta_l\|_{\mathbb T}<A/(2R_i)\le v_l .
\]
This is a probability bound for the union itself, valid with arbitrary overlaps.
Each positive arc has length at most \(2v_l\le4\min(v_l,v_{l'})\) on this submatching.
Both quantities in (2) consequently have positive lower limits there.

These lower limits and the local exponents can depend on the extraction.
Negating the joint existence of \(c,\delta,b_0\) for the fixed \(M_0,C_0\) allows failures for \(c=\delta=1/i\) at arbitrarily large \(b_i\) with \(\log b_i\ge i^2\).
Then \(\delta_i=1/i\to0\) but \(\delta_i\log b_i\ge i\), exactly the two conditions used in opposite directions of the local matching argument.
On the extraction both lower limits contradict these failures with the same \(s\) and matching at each index.
This proves existence of uniform constants in (2) without computing them.
The argument needs positivity for each extracted \(Q\) and derives no uniform positive lower bound on \(m(Q)\) from (3) alone.

Failure of divergence gives a subsequence with a single finite upper bound for \(m(X-Y)/b\).
Apply (2) with that bound as \(C_0\).
Thus the failure condition in line 41 concerns every bounded-cost subsequence with its applicable constants.
The sum of minima is bounded by each reduced measure, verifying the vanishing-measure example.
The power-image assumption in v41 is additional.
No converse, exclusion of such matched integral lists or resolution of [G0001](../../tasks/Yin_T_G0001_v1.md#contract) follows.

### Dependency coverage and source completeness

I found adequate support at the scopes used.
I compared the selected independent findings with the actual mathematical passages, using earlier reviews for unchanged upstream arguments and checking the general signed application, moving-zero estimate and matching here.

* [R1548](Yin_R_G1548_v1.md#finding) and [R1563](Yin_R_G1563_v1.md#finding) cover the fixed-rank bounds, reflected interpolation and witnesses.
  I reproduced the reviewed v41 digest on lines 1–240.
  The v29 derivative attribution is now present.
  I use the finite interpolation and radial inputs at the scopes checked there, including the recorded source qualifications.
* [R1599](Yin_R_G1599_v1.md#finding) and [R1600](Yin_R_G1600_v1.md#finding) cover the simultaneous presentation and full finite chain.
  The v71 text through line 291 reproduces the R1600 digest.
  Removing the added Newton locator and adjoining comma in the pre-assessment v70 text reproduces the R1599 digest.
  I checked the normalization, first-disagreement mechanism, strict-chain mean and later-scale determinant at their uses above.
* [R1558](Yin_R_G1558_v1.md#finding) and [R1559](Yin_R_G1559_v1.md#finding) cover whole-plane coprimality, the two end coefficients and the transfer at the original scale.
  The [Ronkin convention](../literature/PR04b/readme.md#ronkin) now gives PR04b, §2, p. 482, (1).
  [R1572](Yin_R_G1572_v1.md#finding) covers the order test and the Borel identity.
  In memory, omitting the definition labels and spacing at current v51 lines 28 and 78–79 and restoring the earlier sentence “Mass at zero is allowed.” in place of lines 101–103 reproduces the reviewed 47,931-byte digest.
  The change concerns the auxiliary exceptional measures, outside both passages used here.
* I checked the positive-probability implication and the coefficient argument against [R1575](Yin_R_G1575_v1.md#finding).
  I use neither the countable-line hypothesis of v52 nor its conclusion excluding neutral conjugates.
  [R1579](Yin_R_G1579_v1.md#finding) covers v916 (2), and [R1086](Yin_R_G1086_v1.md#raw-p2-whole) supplies the reviewed underlying capacity, Hankel and norm-descent proof of the raw square bound at both actual degrees.
  The descent multiplies the squared norm by \(1/f^2\le1\) in the notation of SC18.
  There is no power-stability condition on the two units used here.
* [R1582](Yin_R_G1582_v1.md#finding) covers the fixed-pair implication in v58 separately from its rotated application.
  The present references to v36's measure-one argument and Den09's Theorem 14 point to the corrected passages.
  I verified the relevant mathematical interfaces directly without assuming byte identity for every earlier revision.

For the named steps in v75 I checked [Hun74, III.6.11–14, pp. 162–164](../../literature/pdf/Hun74.pdf#page=188) in the retained printing for primitive factors over \(\mathbb Z\) and factoriality, and [Sha23, Corollary 7.26, p. 73](../../literature/pdf/Sha23.pdf#page=73), [Theorem 7.43, p. 81](../../literature/pdf/Sha23.pdf#page=81) and [Corollary 7.44, pp. 83–84](../../literature/pdf/Sha23.pdf#page=83) in the May 2023 notes for residues, orders and strict disk comparison.
These supply locators for lines 53 and 168.
The component argument above uses only the disk statement and the constant monic degree.
For Jensen I used the [Den09 polynomial convention](../literature/Den09/Yin_U001.md#mahler-measure) and [Hay59, Part I, §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) at nonzero center values.
The derivative agrees with [GMR18 v2, §7, p. 14](../literature/GMR18/Yin_U001.md#gmr18-u001), and [Mas12, Problem 7(a), p. 2](../literature/Mas12/readme.md#newton-identity-selected-attribution) gives the coefficient recurrence for repeated complex roots.
For integration I used the [passages checked in R1572](Yin_R_G1572_v1.md#sources-and-limits-of-reliance) with each variable integrated against its own measure.
For the length, geometric and specialization inputs I used [JKS24 v2, Theorem 1.1(i), pp. 3–4](../literature/JKS24/Yin_U001.md#jks24-u001), [the BMZ07 and Boy81 checks in R1600](Yin_R_G1600_v1.md#dependency-status-and-source-completeness), [Den09 v1, Theorem 14, p. 12](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) and [Smy71, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions).
I accept the established inputs at statement and applicability depth with those inspection limits.
I did not re-audit the complete external proofs or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v75 statement](../../claims/Yin_C_G0917_v75.md#statement) | All hypotheses and definitions, (1)–(2), both consequences, uniform constants, actual reduced centers and absence of a power-image assumption. |
| [Finding](#finding) | [v75 input](../../claims/Yin_C_G0917_v75.md#input) | Cancellation, ranks, adjustable witnesses, full signed application of v71, unit implication, strip and axis exclusions. |
| [Finding](#finding) | [v75 atom](../../claims/Yin_C_G0917_v75.md#atom) | Entire proof of (3), slopes, zero width, moving zeros, factor reflection, conjugate fibers, multiplicities and both numerical bounds. |
| [Finding](#finding) | [v75 local comparison](../../claims/Yin_C_G0917_v75.md#local) | Every stage, retained phases, orders, signed powers, polynomial comparison, repeated centers, relative tolerances, closure and a single maximum matching. |
| [Finding](#finding) | [v75 mass and length](../../claims/Yin_C_G0917_v75.md#mass) | Both signs in (4), probabilities, lift normalization, disjoint ranges, buffered interval, positive arc union, minima, diagonal argument, divergence and limits. |
| [Finding](#finding) | [v75 full text](../../claims/Yin_C_G0917_v75.md) | Entire fixed working candidate at the stated SHA-256, lines 1–225. |
| [Finding](#finding) | [v29 rank bound](../../claims/Yin_C_G0917_v29.md#bounds) | First inequality of (A), threshold list size, common deletion and rank-dependent onset for integral roots. |
| [Finding](#finding) | [v29 spacing](../../claims/Yin_C_G0917_v29.md#ranks) | Ratio (18) for each fixed rank with the same deletion. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Poisson mass per repeated Blaschke factor. |
| [Finding](#finding) | [v28 reflection](../../claims/Yin_C_G0917_v28.md#reflection) | Fixed occupancy for (3) and reflected measure (6) through twice the endpoint. |
| [Finding](#finding) | [v26 modulations](../../claims/Yin_C_G0917_v26.md#test) | Equation (8) for the discarded signed list at the enlarged endpoint. |
| [Finding](#finding) | [v25 kernel](../../claims/Yin_C_G0917_v25.md#interpolation) | Bounded integral of the positive derivative cutoff kernel. |
| [Finding](#finding) | [v41 hypothesis](../../claims/Yin_C_G0917_v41.md#statement) | Comparison with its additional common power-image assumption only. |
| [Finding](#finding) | [v41 indices](../../claims/Yin_C_G0917_v41.md#indices) | Euler exponents, original interpolation and spacing through (6) without the power map. |
| [Finding](#finding) | [v41 witnesses](../../claims/Yin_C_G0917_v41.md#witness) | (7)–(9) at each fixed cutoff, real coefficients, analytic norms and identical Taylor data. |
| [Finding](#finding) | [v70 statement](../../claims/Yin_C_G0917_v70.md#statement) | (1)–(3), real pair, signed residues, full clearing multiplicity and one presentation for all fixed multiples. |
| [Finding](#finding) | [v70 balance](../../claims/Yin_C_G0917_v70.md#balance) | Small-scale disks, power sums, Newton recurrence, primitive and exponential error. |
| [Finding](#finding) | [v70 normalization](../../claims/Yin_C_G0917_v70.md#collision) | Common multiplier, bounded pair, coefficient threshold and residual for v71. |
| [Finding](#finding) | [v70 polynomial test](../../claims/Yin_C_G0917_v70.md#removability) | Shifted test in the presentation and finite inverse reused at the smaller scales. |
| [Finding](#finding) | [v68 scales](../../claims/Yin_C_G0917_v68.md#statement) | Strict chain, scales and mean theorem in v70, with the additional initial stage in v71 considered separately. |
| [Finding](#finding) | [v69 residual](../../claims/Yin_C_G0917_v69.md#residual) | First-disagreement formula and radial mean input in v70 only. |
| [Finding](#finding) | [v40 normalization](../../claims/Yin_C_G0917_v40.md#entropy) | Simultaneous analytic bounds and collision before exactness. |
| [Finding](#finding) | [v40 length](../../claims/Yin_C_G0917_v40.md#length) | Integer-frequency bound with the original numerator norm for a constant denominator. |
| [Finding](#finding) | [v71 statement](../../claims/Yin_C_G0917_v71.md#statement) | All hypotheses, (1)–(3), fixed pair, faces, simultaneous scales and different sign scopes. |
| [Finding](#finding) | [v71 extraction](../../claims/Yin_C_G0917_v71.md#extraction) | Horizon, integral reduction, subgroup maps, specialization and the two resultant losses. |
| [Finding](#finding) | [v71 initial coefficient](../../claims/Yin_C_G0917_v71.md#initial) | Primitivity and the small-root product giving a unit scalar. |
| [Finding](#finding) | [v71 original comparison](../../claims/Yin_C_G0917_v71.md#original) | Integral, full-list count and exclusion of a constant denominator. |
| [Finding](#finding) | [v71 local comparison](../../claims/Yin_C_G0917_v71.md#local) | (5)–(6), retained angular sequences, normalized clearing, boundary error and negative count at later stages. |
| [Finding](#finding) | [v71 determinant](../../claims/Yin_C_G0917_v71.md#determinant) | (7), all root orders, bounded remainders and local determinant contradiction without face coprimality. |
| [Finding](#finding) | [v71 averaging](../../claims/Yin_C_G0917_v71.md#averaging) | Open neighborhoods, thresholds, first moments, scale disjointness and reciprocity. |
| [Finding](#finding) | [v58 fixed-pair theorem](../../claims/Yin_C_G0917_v58.md#statement) | Positivity, eventual torsion-only circle zeros and the two different upper bounds in (1). |
| [Finding](#finding) | [v58 torus zeros](../../claims/Yin_C_G0917_v58.md#torus) | Fixed codimension-two locus from integrability and coprimality. |
| [Finding](#finding) | [v58 specializations](../../claims/Yin_C_G0917_v58.md#specializations) | Bounded relations for all nontorsion circle roots on one tail. |
| [Finding](#finding) | [v58 units](../../claims/Yin_C_G0917_v58.md#units) | Positive measure, specialization limit, removal of cyclotomic factors and reciprocal survivors. |
| [Finding](#finding) | [v37 hypotheses](../../claims/Yin_C_G0917_v37.md#statement) | Part 1 for rectangle-specific witnesses and part 3 for the original cutoff. |
| [Finding](#finding) | [v37 phases](../../claims/Yin_C_G0917_v37.md#coprime) | Haar limit and finite-sum convergence. |
| [Finding](#finding) | [v37 residual](../../claims/Yin_C_G0917_v37.md#residual) | (4)–(5), compact suprema and Jensen loss at one. |
| [Finding](#finding) | [v37 transfer](../../claims/Yin_C_G0917_v37.md#transfer) | Convergence on circles, cancellation, retained angles and strict-threshold argument in (6). |
| [Finding](#finding) | [v37 exclusion](../../claims/Yin_C_G0917_v37.md#exclusion) | Open strip below one with unchanged limiting data. |
| [Finding](#finding) | [v37 means](../../claims/Yin_C_G0917_v37.md#means) | Square integrability and limiting face means. |
| [Finding](#finding) | [v37 lifts](../../claims/Yin_C_G0917_v37.md#lifts) | Full periodization and the factor for probability angles. |
| [Finding](#finding) | [v37 projected measure](../../claims/Yin_C_G0917_v37.md#mass) | Laplacian normalization and endpoint first-moment calculation. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Simultaneous separation on the whole plane for rational and complex pairs with arbitrary additive direction. |
| [Finding](#finding) | [v36 extreme coefficients](../../claims/Yin_C_G0917_v36.md#means) | Both ends of a normalized complex factor, also at shifted radii. |
| [Finding](#finding) | [v36 reciprocity](../../claims/Yin_C_G0917_v36.md#reciprocity) | Small-measure implication (3) without divisibility of the zero face. |
| [Finding](#finding) | [v51 multiplicity](../../claims/Yin_C_G0917_v51.md#multiplicity) | Calculation (9) through the negative order bound at the original scale with transition one. |
| [Finding](#finding) | [v51 moments](../../claims/Yin_C_G0917_v51.md#moments) | Local square estimate and Borel zero-count identity on the whole real line only. |
| [Finding](#finding) | [v52 reflection](../../claims/Yin_C_G0917_v52.md#reflection) | Positive probability on the fixed line implies association and the last-coefficient modulus. |
| [Finding](#finding) | [v52 arithmetic](../../claims/Yin_C_G0917_v52.md#arithmetic) | Integrality, conjugate factors, measure and unit calculation without the rational-class restriction. |
| [Finding](#finding) | [C0345 v916](../../claims/Yin_C_G0345_v916.md#statement) | Exact products in (2) for the single positive log modulus, with possible neutral conjugates. |
| [Finding](#finding) | [C0345 v916 degree](../../claims/Yin_C_G0345_v916.md#degree) | Generated-unit estimates in (4) with weights one. |
| [Finding](#finding) | [C0345 v916 rows](../../claims/Yin_C_G0345_v916.md#rows) | Entry bound, row estimate and strict constant 64. |
| [Finding](#finding) | [C0855 v2](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | SC17–SC20 for both nontorsion units at their actual degrees. |
| [Finding](#finding) | [C0345 v236](../../claims/Yin_C_G0345_v236.md#source) | Untwisted bounded-relation theorem on fixed geometric components for v71 and v58. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithm, probability arclength and polynomial Jensen formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, boundary zeros and the clearing loss. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparisons with multiplicity, including local constancy in the component homotopy. |
| [Finding](#finding) | [Mas12](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Coefficient recurrence through the bounded common degree. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Boundary logarithmic derivative and Poisson integral per occurrence. |
| [Finding](#finding) | [JKS24 U001](../literature/JKS24/Yin_U001.md#jks24-u001) | Integer frequencies in Theorem 1.1(i) and the one-period normalization. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for the relation-avoiding specializations, including torus zeros. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold and reciprocal minimal polynomial after excluding zero and one. |
