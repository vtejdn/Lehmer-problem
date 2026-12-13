---
author: Yin
---

# Independent whole-proof review of the Green constant and finite coefficient volume

<a id="finding"></a>
## Finding on Yin_C_G0858_v21

At 2026-12-13T02:53 UTC I completed this independent mathematical review for Sheng Yin of [C858 v21](../../claims/Yin_C_G0858_v21.md), lines 1–386, SHA-256 `A7073883AB4421A0BE27AA193AA61E903D9A1DE33706B7F280CB1C4052CC2542`.
I worked as a separate reviewing agent with no role in developing or repairing the proof and no proposer discussion or defense.
I received the fixed candidate, review instructions and project context.
I formed my findings from the argument, the required mathematical inputs and the source passages before consulting the earlier dependency findings listed below.

**I recommend a proved assessment of the complete stated result.**
I found no unresolved implication or indispensable source gap in (1)–(5), including attainment, the character bound and the finite estimates for every row.
There is a normalization problem in a comparison in Sta75, identified below, with no logical effect on this proof.
This finding makes no adoption decision.

### Objects and quantifiers

In [C855 v9](../../claims/Yin_C_G0855_v9.md#statement) every label contributes its index minus the index at zero.
Here the labels are distinct, as required for the simple ramification used throughout.
The competitor may have holes containing points of \(F\), and its unbounded complementary component need only satisfy the stated avoidance and parity conditions.
The infimum is finite since a disk containing \(D\cup F\) works, and it is nonnegative by monotonicity and \(\operatorname{cap}D=1\).
All logarithms are natural.
For \(F=\varnothing\) the disk attains zero and \(T_N(1)=I\) gives \(J_N=2^{N/2}\).
No connected Green surface is asserted in this case.

For \(r\ge1\) the zeros \(a_i=1/b_i\) are nonzero and strictly interior, the poles \(\bar b_i\) strictly exterior, all simple.
On the circle \(|1-bt|=|b||1-\bar b^{-1}t|\), so the constant gives both the unit boundary modulus and the specified positive square root at zero.
In \(z\) the denominator points are \(\bar b^{-1}\), all inside the connected disk \(D\).
Their indices on any competing exterior curve equal the index at zero, even when \(r\) is odd.
The winding of the nonvanishing radicand therefore gives exactly the parity in the statement.
Indeed the exponential of half the integrated logarithmic derivative is independent of path precisely for even winding on every closed piecewise smooth path.
This gives both choices on the exterior, including the two germs at infinity by regularity in \(t\).

### The Green functions and the pole parameter

In lines 83–145 the change to \(Y\) removes the finite poles of the affine equation for \(w\).
At each simple root of \(S\) the parameter \(s\) with \(t=t_0+s^2\) has \(Y=sD_0(s^2)\) with \(D_0(0)\ne0\).
At infinity \(Y/t^r\) has two different nonzero limits.
These charts give a smooth finite cover of the compact sphere.
A branch circuit connects the sheets already over the open disk.
The reciprocal identity for \(B\) extends \(\kappa\) across zeros, poles, zero base coordinate and infinity in these charts.
It interchanges the two sides and fixes each boundary lift.
There is an unbranched analytic collar of the boundary, with one boundary circle for odd \(r\) and two for even \(r\) by the product of the \(r\) sheet transpositions.

A sphere triangulation with all \(2r\) branch values as vertices doubles its open faces and edges, losing one vertex lift per branch value.
On the closed connected oriented \(X\) a real top cycle has a common coefficient on consistently oriented adjacent triangles, so \(b_0=b_2=1\).
Thus \(\chi=4-2r\) gives \(b_1=2r-2\).
The \(r-1\) independent forms \(t^jdt/Y\) have orders \(r-2-j\ge0\) at either infinity and are regular at the branch points.
Zero real periods make the real primitive global harmonic, hence constant on \(X\).
The real differential of that primitive determines the holomorphic form, so the real period map is injective and has the full target dimension.
For \(r=1\) both dimensions are zero.

For finite \(a\), \(\eta_a\) has residue one on the chosen sheet and cancellation on the other, or equals \(ds/s\) at a ramified \(a\).
Its leading term at infinity is \(dt/(2t)\), giving residue \(-1/2\) at each end.
With \(u=1/t\), \(\eta_{\infty_\pm}\) has leading term \(du/(2u)\) at the indicated end and its negative at the other.
In particular when \(a=P_\pm\) the subtraction leaves residue \(+1\) at \(\kappa a\), zero at the other infinity and \(-1\) at \(a\), with no higher polar parts.
For finite \(\kappa a\) the two infinity contributions cancel separately.
After adjustment all real periods vanish since filling punctures kills only the additional small-loop classes and real residues give imaginary loop integrals.
This last assertion also follows by excising small disks from a bounding chain.
The opposite logarithms in \(H_a+H_a\circ\kappa\) cancel, since the reflected local coordinates have the same order of vanishing.
The resulting harmonic function is constant on \(X\).
Subtracting half that constant from \(H_a\) gives zero boundary values with harmonic extension across the collar.
The function tends to \(+\infty\) at the pole, so the minimum principle and connectedness give strict interior positivity off it.
The difference of two solutions is removable at the pole and zero by the maximum principle.

For distinct poles, the outward normal on each deleted coordinate circle points toward its center.
The singular derivative is \(1/\eta+O(1)\) at radius \(\eta\), while the regular derivative paired with a logarithm contributes \(O(\eta|\log\eta|)\).
The two boundary terms in Green's second identity thus give \(2\pi\) times the opposite evaluations with opposite signs.
This proves symmetry, and uniqueness gives simultaneous invariance under \(\iota\).
Since \(t\) has a simple zero at each \(P_\pm\), subtracting the two Green functions from \(-\log|t|\) removes both poles and leaves zero boundary values.
Consequently (3) has coefficient one at each pole and \(c=-G(P_-,P_+)<0\) in the actual coordinate \(t\).

In lines 146–161 the numerator \(sD_0(s^2)+vD_0(v^2)\) vanishes on \(s=-v\).
After division by \((s+v)D_0(s^2)\) the quotient is one along \(s=v\), including the origin by continuation.
The difference from one is divisible by \(s-v\), giving joint regularity after removal of \(ds/(s-v)\).
On ordinary sheets the same divided difference cancels the apparent pole at the opposite lift.
The reflected pole stays off the interior and is finite along the specified paths away from \(t=0\).
Locally the correcting periods can always be computed on a fixed basis avoiding both poles, even when a test cycle is crossed.
Changing representatives preserves their real parts.
The inverse period map is fixed for the surface, and when the poles coalesce at the boundary the unadjusted difference and its periods on such cycles tend to zero.
Thus the adjusted differential tends to zero on compact interior sets.
This suffices for the character limits, with no bound on a period matrix as the surface varies.

### Equilibrium inputs and the extremal compact set

I checked [C855 v7, (5)](../../claims/Yin_C_G0855_v7.md#energy) directly at lines 112–138.
Let \(D_m(H)\) be the maximum Vandermonde modulus on \(H^m\) raised to \(2/[m(m-1)]\), for \(m\ge2\).
For the kernel \(\log(1/|z-u|)\) the [Vandermonde expectation](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) gives \(I(\nu)\ge-\log D_m(H)\) for every finite-energy trial probability.
For a maximizing tuple the empirical energy capped at \(A>0\) is at most \(A/m-(1-1/m)\log D_m(H)\).
A subsequential weak limit on the compact set works for each fixed continuous capped kernel by weak convergence of the product probabilities.
Increasing \(A\) after a lower shift then yields the opposite bound for the minimum.
The sets tested here contain \(D\) and admit normalized area of finite energy since \(\int_0^1 h|\log h|\,dh<\infty\).

Writing \(V_0=-\log\operatorname{cap}H\), first variation against any finite-energy probability on \(H\) gives mutual energy at least \(V_0\), including the infinite case.
Normalized restrictions of the minimizer \(\omega\) inherit finite energy, so its potential equals \(V_0\) almost everywhere for \(\omega\) and is at most \(V_0\) on the support by lower semicontinuity.
For exterior approach to a support point, comparison with a nearest support point costs at most \(\log 2\) times the mass in a small neighborhood and a term tending to zero off that neighborhood.
Atomlessness and the maximum principle off the support, with decay to \(-\infty\) at infinity, give the global upper bound.
Together these prove mutual equality and absolute integrability since the kernel is bounded below on compact products.
Thus for the reversed kernel in v21 the potential is **at least** the log capacity everywhere and has exactly that integral against the indicated trials.
Neither pointwise equality on an arbitrary irregular compact set nor the signed extension (6) of v7 is needed.

For [C855 v6, AC4](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence), compactness gives convergence of maximizing products for each fixed number \(m\) of points on nested compact sets.
Each pair occurs \(m-1\) times among the \(m\)-point subtuples of \(m+1\) points, so the normalized maxima decrease with \(m\).
The limiting capacity of the supersets is bounded above by every \(D_m\) of the intersection, and below by its capacity.
This proof uses only nesting and compactness and applies to both sequences below without polygonal hypotheses.

By (3), \(U=2G(\cdot,P_+)+\log|t|\) is odd under \(\iota\) and has regular constant \(2c\) at \(P_+\).
It vanishes at every branch point and on the boundary.
Hence \(|U|\) descends continuously, extends by zero over \(D\) and is harmonic where positive.
Near infinity \(g=\log|z|+2c+O(1/|z|)\) with harmonic remainder, so \(K\) is compact.
The unique positive lift off \(K\) is locally holomorphic and selects the positive germ at infinity.
This proves admissibility by the winding calculation above.

Every superlevel domain for level \(s\ge0\) contains the full exterior of a large circle.
A bounded component contradicts the maximum principle by continuity at its frontier.
The complex derivative of the positive harmonic function has isolated zeros, so the critical values form a countable set.
For regular \(s>0\) the compact level consists of finitely many smooth curves by a finite cover by local arc charts.
The outer flux tends to \(2\pi\) since the radial derivative is \(1/R+O(R^{-2})\).
The inner normal derivative is \(-|\nabla g|\), proving that the proposed level measure is a probability.
Against \(\log|z-a|\) for \(a\in\operatorname{int}K_s\), the logarithmic terms at radius \(R\) cancel, leaving \(2\pi(2c-s)\).
The inner term has the positive sign in line 205, giving constant log-distance potential \(s-2c\).
The smooth compact level and bounded density give mass \(O_s(h)\) in a radius \(h\) disk uniformly in its center.
The truncation error is bounded by the integral of this mass bound against \(dh/h\) from zero to the cutoff.
Thus the potential is continuous, including at the level where interior points approach from below, and the level measure has finite energy.
The mutual integral with equilibrium gives \(\log\operatorname{cap}K_s=s-2c\).
Taking decreasing regular levels gives (4).

### Comparison with every admissible compact set

In lines 219–265 the new unbounded component lies in the old one.
This preserves both avoidance and trivial monodromy without requiring any continuation into holes.
For \(H_\epsilon\) the equilibrium calculation gives \(p_\epsilon\ge0\) and zero area mean on each contained disk of positive radius.
The continuous potentials obtained with \(\max\{\log|z-u|,-A\}\) decrease to the log-distance potential, proving upper semicontinuity.
The circle mean \(\log\max\{|z-u|,h\}\) at radius \(h\) gives the sub-mean inequality by integration, using the local upper bound for the kernel.
The area sub-mean inequality gives zero throughout the interior.
At a boundary point \(x\) there is a nearest point of \(H\) at distance \(\epsilon\).
For \(0<h<\epsilon\) the open disk of radius \(h/2\) centered \(h/2\) from \(x\) toward this point lies inside \(B(x,h)\cap\operatorname{int}H_\epsilon\).
A positive value \(d\) at \(x\) would therefore give \(d\le(3/4)(d+o(1))\).
This proves vanishing and, with nonnegativity, continuity on the entire thickening.
The maximum principle gives zero in bounded complementary components and strict positivity on the exterior, where the compactly supported unit charge gives the claimed harmonic expansion.

The same regular-level argument now applies to \(p_\epsilon\).
The two disjoint signed lifts include the respective poles and have smooth level boundaries away from ramification and from \(\partial W\), since \(H_\epsilon\) contains the radius \(1+\epsilon\) disk.
Extension by zero is continuous off the poles and piecewise smooth, so its energy is the sum on the two nonzero regions.
Put \(T=\log(1/\eta)\).
At the plus circle \(U=T+2c+O(\eta)\) and \(V=T-l_\epsilon-s+O(\eta)\), each with outward derivative \(1/\eta+O(1)\).
Both values and derivatives reverse sign to leading order, including the opposite regular constants, at the minus circle.
Each circle therefore contributes \(2\pi\) times the respective positive-sheet expression up to \(o(1)\).
For the mixed term one integrates \(V\partial_n U\), so there is no contribution on the level edges and no assumption of a matching normal derivative of \(V\).
The energy of \(U-V\) tends to \(4\pi(2c+l_\epsilon+s)\).
First remove the circle cutoff for fixed competitors and levels, then decrease \(s\) to zero and finally decrease \(\epsilon\) to zero using compact continuity.
This yields the lower bound \(-2c\) for every competitor, and \(K\) realizes it.
The two equalities in (1) follow with no regularity or connectivity assumption on \(H\).

### Characters and the quantitative cost

With \(dG^*=-G_y\,dx+G_x\,dy\) the polar part of \(dG^*\) is \(-d\arg s\).
Thus the exponential has a simple zero, unit monodromy about it and single-valued modulus \(e^{-G}\le1\), equal to one at the boundary.
Periods of the closed differential off the pole exponentiate to a character on \(H_1(W,\mathbb Z)\) since the small loop dies after exponentiation.

For lines 294–309 take the common twist positive and smaller than \(2\pi\) and every nonzero circular angular separation.
At a common radius the angle difference is constant, and for coincident initial angles it is nonzero modulo \(2\pi\) by distinct radii.
The slits are embedded and disjoint, including their boundary endpoints, avoid zero and meet the boundary transversely.
Near a tip the two lifts are a single smooth arc in the signed square root of the radial increment.
Each cut on the base opens a boundary-to-interior slit in a disk.
In a thin disk neighborhood of the slit meeting the boundary in one interval, opening it replaces that neighborhood by a disk with the two banks meeting at the tip, leaving its attaching arc unchanged.
The neighborhoods can be disjoint.
The unbranched interior of the opened disk is simply connected and has two copies upstairs.
Crossing a bank interchanges copies by simple branching, and on each copy the two banks join at the tip in one interval.
Thus gluing produces **one** band per branch value between the disks.
The collar permits pushing the adjoined boundary inward without changing homotopy type.

With the attachments marked as subintervals, the disks and bands admit a finite cell decomposition.
Collapsing the two contractible disk subcomplexes successively preserves homotopy type, and each strip with its two ends collapsed retracts longitudinally to an edge.
Orient the \(r\) edges from the first vertex to the second.
The integral cycle group consists of vectors with coordinate sum zero and the graph has no two-cells.
Taking edge \(r\) for the spanning tree gives the integral basis \(e_j-e_r\), with no missing boundary class.
One can join the two selected crossing points inside each disk, avoiding the finite marked points, and take short straight transverse segments through the bands away from their tips.
The resulting interior loops need not be mutually disjoint.
They meet precisely the stated arcs, while \(r=1\) requires no loop or factor.

For \(i<r\) the raw arguments in turns \(-\int_{\gamma_j}dG^*/(2\pi)\) tend to zero at both ends of \(\delta_i\).
Only \(j=i\) has a crossing.
On a straight oriented segment the singular increment of \(\arg(s-v)\) tends to opposite half-turns from the two sides, and the regular part and the remaining arc have identical limits.
A detour outside a smaller disk avoids all sufficiently nearby poles and represents the same class in the filled surface.
The small-loop calculation makes its character agree with the original away from the crossing, so it supplies the continuous value there.
The raw jump is exactly one turn up to sign, hence the continuous lift has net winding \(\pm e_i\).
Orienting the arcs independently gives \(+e_i\).

The product lift on \(\mathbb R^{r-1}\) is \(x+b(x)\) with continuous periodic \(b\), since increasing coordinate \(i\) by one adds \(e_i\).
For a lift \(y\) of any target, \(x\mapsto y-b(x)\) maps a closed ball of radius greater than \(\|y\|+\sup\|b\|\) into itself.
Brouwer applies in finite positive dimension after rescaling, with the zero-dimensional case already settled.
Only existence uses this radius.
Omit endpoint factors, whose character is trivial.
Every remaining \(a\in\delta_i\) avoids both \(P_\pm\) and costs
\[
  G(P_+,a)=G(a,P_+)\le -\log|t(a)|\le-\log\rho_i
\]
by symmetry, positivity and (3), including at a ramification point.
At most one pole is used per selected slit, giving at most \(r-1\) factors and total cost at most \(M\).
This proves (5) for every character, independent of the twist size, angular separation and conditioning of the period map.

### Row extrema and uniformity

The rows act on two coefficient vectors with the Euclidean direct sum norm.
Their representing vectors are the conjugate transposes of the rows, and the common kernel is the orthogonal complement of the earlier representing vectors.
The identity block ensures independence.
Gram–Schmidt gives precisely the product of restricted norms and the square root of the row Gram determinant.
The column Gram matrix in [C917 v77](../../claims/Yin_C_G0917_v77.md#statement), lines 26–34, is \(I+T_N(w)^*T_N(w)\) and has the same determinant by singular values.
No height or resultant estimate enters.

For the upper bound the local holomorphic representative is \(f\exp(k(G+iG^*))\) with pole parameter \(P_+\).
The power \(t^{-k}\) cancels by the imposed jets, giving squared value \(e^{2kc}|[t^k]f|^2\).
Transitions by unit phases preserve the squared modulus.
At a branch point with \(\zeta=s^2\), the sum is \(2|u(\zeta)|^2+2|\zeta||v(\zeta)|^2\).
It is continuous, subharmonic off zero and satisfies the centered sub-mean inequality at zero from the first term and positivity of the second.
It counts both lifts even there.
On the boundary the two opposite \(w\) values cancel the cross terms, giving \(2(|p|^2+|q|^2)\).
The probability arclength mean is at most two.
The other contribution over zero is nonnegative, giving \(r_k\le\sqrt 2\,e^{-kc}\).

For the lower bound choose \(\Psi\) by (5) with character inverse to that of \(\Phi_{P_+}^k\).
Then \(f=\Phi_{P_+}^k\Psi\) is single-valued, holomorphic and bounded by one.
Its order at \(P_+\) is exactly \(k\) because no correcting pole is there, and its coefficient modulus is \(e^{-kc}|\Psi(P_+)|\).
The even part descends, as does the odd part divided by \(w\), since both numerator and denominator of that quotient are odd in \(s\) and the denominator has a simple zero.
For \(\max_i\rho_i<\rho<1\) put \(m_\rho=\min_{|t|=\rho}|B(t)|>0\).
The squared norm identity at line 370 and orthogonality give for each finite \(J\)
\[
 \sum_{j=0}^{J}\bigl(|p_j|^2+m_\rho |q_j|^2\bigr)\rho^{2j}\le1.
\]
The rational \(B\) is regular through the circle and has boundary modulus one, so \(m_\rho\to1\) for the given set.
This proves an exact bound of one for every partial sum, hence also the full sum.
Taking \(J=N-1\) already suffices, since truncating either series changes the germ only in degree at least \(N\).
There is no use of a common radius or convergence rate for varying inputs.

Thus \(-kc-M\le\log r_k\le-kc+(\log 2)/2\) for every \(0\le k<N\).
The sum of the central terms is \(-cN(N-1)/2=N(N-1)L(F)/4\), giving exactly the losses in (2).
For \(N=1\), \(r_0=\sqrt{1+e^{-M}}\), consistent also with \(k=0\) in the construction.
For any fixed nonempty \(F\), \(L(F)>0\) by strict positivity, so the finite inequalities force the displayed quadratic coefficient.
The upper allowance is attained for the empty set.
The lower allowance is a bound, with no assertion of optimality.
Indeed the cost calculation omits the reference slit and \(r_0\ge1\).
The errors are uniformly linear for bounded \(M\), while for unbounded \(M\) the explicit \(NM\) remains.

### Source completeness and limits of reliance

I checked the following passages at statement, normalization and application depth, including the indicated local derivations.
I did not audit the original proofs of the external theorems or the references behind them.

- [Dim19, arXiv:1912.12545v1](https://arxiv.org/pdf/1912.12545v1#page=12), §3, pp. 12–13, in the proof of Theorem 3, confirms the compact-set normalization used by [C855 v2](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces).
  The subsequent simply connected mapping-radius statement is unnecessary.
  In [Saf10, arXiv:1010.3760v1](https://arxiv.org/pdf/1010.3760v1#page=8), pp. 172–174, Lemma 1.7, Definition 1.8, Theorems 1.9 and 1.12 and Example 1.10 give the minimum energy convention, transfinite diameter, global potential bound, quasi-everywhere equality and disk normalization.
  A finite-energy probability charges no polar Borel exceptional set, since positive mass would give a compact subset of positive mass supporting a normalized restriction of finite energy.
  Theorem 3.1 on p. 183 matches the constant-potential test, and Definition 3.4 on p. 184 matches \(p_\epsilon\) on the exterior.
  These corroborate the direct v7 and v21 arguments.
  Theorem 2.2 and Definition 2.3 with the logarithmic mean calculation on pp. 179–180 justify the local maximum and sub-mean conventions.
- For Green's identities I checked [Sha23, Princeton MAT330, 14 May 2023](../../literature/pdf/Sha23.pdf#page=47), §6.4, p. 47, for the planar circulation formula on a simply connected region.
  In a chart the form \(u(-v_y\,dx+v_x\,dy)\) has exterior derivative \((\nabla u\cdot\nabla v+u\Delta v)\,dx\wedge dy\) and boundary integral \(\int u\partial_n v\,ds\).
  The conjugate differential is conformally invariant.
  One may localize by smooth cutoffs summing to one in coordinate disks and boundary half-disks, where the fields on the integrated side extend smoothly across each regular boundary and the cutoff derivative terms sum to zero.
  Subtracting the interchanged formula gives the second identity.
  All applications remove the poles first and use smooth boundaries or separate the regular level pieces.
- [SS23, Vietnam Journal of Mathematics 51 (2023)](https://link.springer.com/article/10.1007/s10013-023-00636-0), the convention preceding Definition 2.4 and Definition 2.13 with its following remark, match compact closure with analytic borders, the positive unit logarithmic pole and zero boundary limits.
  Definition 2.13 lists the local pole and boundary conditions without separately listing harmonicity everywhere off the pole.
  V21 requires and constructs that property, as well as symmetry and the needed parameter dependence.
- [Sta75, Pacific Journal of Mathematics 59 (1975)](https://msp.org/pjm/1975/59-2/pjm-v59-n2-p26-s.pdf#page=3), §1, pp. 558–559, describes the continuation multiplier, Green exponential with negative sign and inverse-character argument, crediting Widom.
  Its discussion assumes positivity of the character extremum for the separation argument.
  Section 2, pp. 559–561, treats full finite-sheeted disk coverings and Lemma 3 concerns convergence of the branching sum, which here is a finite sum at nonzero branch values.
  On [printed p. 560](https://msp.org/pjm/1975/59-2/pjm-v59-n2-p26-s.pdf#page=5) the proof sets \(h=n^{-1}\sum_k g(p,q_k)\) and then identifies \(h\) with \(-\log|z(p)|\).
  At each of the \(n\) distinct lifts of zero the former has pole coefficient \(1/n\) in the simple-zero convention of p. 559, whereas the latter has coefficient one.
  I verified this in the page image and located no correction in a bounded title and author search for an erratum or corrigendum on 2026-12-13.
  This objection concerns that equality for \(n>1\).
  V21 uses the sum in (3) by uniqueness and proves (5) directly, so neither the printed equality nor an unspecified comparison constant nor the convergence criterion is a premise.
- I accept Brouwer's theorem from [Hat02, author electronic edition](../literature/Hat02/readme.md#edition), [Corollary 2.15, pp. 114–115](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=123), for the continuous self-map of the closed finite-dimensional ball above.
  The mapping-torus source unit does not supply that corollary.
  I also checked the topological background in that edition.
  Propositions 0.16–0.17, p. 15, and Corollary 2.11, p. 111, apply to the disk subcomplex collapses and induced homology isomorphisms.
  Proposition 1.30, p. 60, applies to paths in the unbranched covering and to the circle lifts of the arguments.
  Proposition 1A.2, pp. 84–85, and Theorem 2A.1, p. 166, agree with the spanning-tree basis and abelianization for the connected graph.
  Theorem 2.27, p. 128, and the coefficient discussion on p. 153 allow the lifted triangulation calculation over \(\mathbb R\).

After my own checks I compared [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole) and [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) only for the capacity convention, expectation and AC4 respectively, [R1530 v1](Yin_R_G1530_v1.md#finding) for (5) of C855 v7 and [R1540 v1](Yin_R_G1540_v1.md#finding) for the disk convention and equilibrium tests.
Their relevant scopes agree.
No Salem estimates, pairing theorem, arithmetic hypotheses or earlier determinant asymptotics enter the proof.
[C858 v10](../../claims/Yin_C_G0858_v10.md#statement) concerns a fixed-input square Hankel limsup, with a related [compact-surface differential](../../claims/Yin_C_G0858_v10.md#harmonic).
It supplies motivation only.
The strategy references describe provenance, and I did not investigate the development history.

At the pending uses in [C926 v10](../../claims/Yin_C_G0926_v10.md#capacity) and its [rank comparison](../../claims/Yin_C_G0926_v10.md#rank), the stated disjoint simple exterior data, \(N=d\) and \(M=3\nu\le B\) give the determinant allowance \(d\max\{B,(\log 2)/2\}\).
This checks only the interface to (2).
It does not certify the other factors, metric changes or arithmetic deductions there.
The finding covers neither a prescribed square minor nor [completion of Lehmer's problem](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C858 v21 statement](../../claims/Yin_C_G0858_v21.md#statement) | All definitions and conclusions through line 70, distinct exterior set, unrestricted admissible compact sets, attainment, (1) and (2) for the stated ranges. |
| [Finding](#finding) | [Exterior germ](../../claims/Yin_C_G0858_v21.md#exterior-germ) | Scalar, sheet labels, simple zeros, reflection and unit boundary modulus. |
| [Finding](#finding) | [Coefficient volume](../../claims/Yin_C_G0858_v21.md#coefficient-volume) | Truncation, Euclidean metrics and row versus column determinants. |
| [Finding](#finding) | [Green constant](../../claims/Yin_C_G0858_v21.md#green-constant) | Coordinate, regular part, both equalities in (1) and the minimizing set. |
| [Finding](#finding) | [Finite determinant](../../claims/Yin_C_G0858_v21.md#determinant) | Both explicit errors in (2), all lengths, varying inputs and empty case. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0858_v21.md#origin) | Mathematical comparison and limits of the motivating results only. |
| [Finding](#finding) | [Green construction](../../claims/Yin_C_G0858_v21.md#existence) | Whole construction through (3), all residues, real periods, boundary, positivity, uniqueness and symmetry. |
| [Finding](#finding) | [Moving pole](../../claims/Yin_C_G0858_v21.md#moving-pole) | Joint regular parts, local period choices, crossings and both endpoint limits away from the zero fiber. |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G0858_v21.md#capacity) | Entire identification with the disk problem, descent, expansion, monodromy and attainment. |
| [Finding](#finding) | [Level sets](../../claims/Yin_C_G0858_v21.md#levels) | Flux, potential, finite energy, continuity, regular levels and (4). |
| [Finding](#finding) | [Arbitrary competitors](../../claims/Yin_C_G0858_v21.md#comparison) | Thickening, pointwise boundary control, signed lifts, three integrals and all successive limits. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G0858_v21.md#characters) | Full correction argument including topology and (5). |
| [Finding](#finding) | [Green factors](../../claims/Yin_C_G0858_v21.md#green-factor) | Holomorphy, simple zero, unitary continuation, homology and comparison with Sta75. |
| [Finding](#finding) | [Surjectivity](../../claims/Yin_C_G0858_v21.md#surjectivity) | Slits, integral basis, crossing signs, lifts, fixed point, endpoint omissions, number of factors and total cost. |
| [Finding](#finding) | [Coefficient rows](../../claims/Yin_C_G0858_v21.md#rows) | Restricted norms, branch trace, both row estimates, descent, truncation and summation over all rows. |
| [Finding](#finding) | [Inputs and limits](../../claims/Yin_C_G0858_v21.md#inputs) | Source roles, precise reliance and boundary of the normalized estimate. |
| [Finding](#finding) | [C855 v9](../../claims/Yin_C_G0855_v9.md#statement) | Disk problem and corrected winding specialized to distinct labels only. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#energy) | Equilibrium construction and (5), finite-energy probabilities and reversal of the kernel sign. |
| [Finding](#finding) | [C855 v7 sources](../../claims/Yin_C_G0855_v7.md#sources) | Saf10 at the energy, capacity, equilibrium and potential interfaces only. |
| [Finding](#finding) | [C855 v6](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | AC4 and the ensuing decreasing-compact argument for both nested families. |
| [Finding](#finding) | [C855 v4](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Expectation inequality for the equilibrium argument only. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity equal to transfinite diameter for plane compact sets. |
| [Finding](#finding) | [C917 v77](../../claims/Yin_C_G0917_v77.md#statement) | Multiplication basis and column volume notation only. |
| [Finding](#finding) | [C858 v10 statement](../../claims/Yin_C_G0858_v10.md#statement) | Fixed-input comparison only. |
| [Finding](#finding) | [C858 v10 harmonic construction](../../claims/Yin_C_G0858_v10.md#harmonic) | Provenance of the compact period and nodal arguments only. |
| [Finding](#finding) | [Hat02 edition](../literature/Hat02/readme.md#edition) | Edition identification for the directly inspected corollary and topology statements specified above. |
| [Finding](#finding) | [C926 v10 data](../../claims/Yin_C_G0926_v10.md#statement) | Match of the stated exterior set and total logarithmic radius only. |
| [Finding](#finding) | [C926 v10 capacity application](../../claims/Yin_C_G0926_v10.md#capacity) | Substitution into (2) at length \(d\) only. |
| [Finding](#finding) | [C926 v10 rank application](../../claims/Yin_C_G0926_v10.md#rank) | Available lower side of (2) for the same unperturbed section only. |
