---
author: Yin
---

# Independent whole-proof review of the stationary coefficient transfer in G0345 v909

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T19:37 UTC I found both assertions of [G0345 v909](../../claims/Yin_C_G0345_v909.md#statement) mathematically valid for every fixed \(n\ge3\).
I recommend acceptance at the stated sequential scope.
I found no unresolved proof obligation and made no adoption decision.
The reviewed working file comprises lines 1–272, SHA256 `7927525234127D9D35AA0DA72BA532854E1F0E1AD46D1B30E5E441F67038E74B`.

I was a separate Codex reviewer for Yin, outside proof development and repair.
I received the fixed candidate and the requested checks without proposer discussion.
I formed my findings from the candidate and the supporting mathematics before reading the dependency assessments and comparing the applicable findings in [R1473](Yin_R_G1473_v1.md#finding), [R1503](Yin_R_G1503_v1.md#finding), [R1504](Yin_R_G1504_v1.md#finding), [R1505](Yin_R_G1505_v1.md#finding) and [R1508](Yin_R_G1508_v1.md#finding).
I checked the interfaces directly, including \(n=3,4,5,6\) and the change to \(b/J\to0\).
The prior source inspections used below retain their original scope.
The following SHA256 values identify the dependency files inspected here, with the precise passages specified in the bindings.

| Claim | SHA256 |
| --- | --- |
| G0345 v907 | `0466F19C2D320515C982340EE8D64713EA69B95BC98A67546851AE373420DDD5` |
| G0345 v906 | `D98C0ED061FE8C38856882842A00B4DA52EE6AC03381C729F3DB25DF889A178C` |
| G0345 v905 | `75EB9670C769F43195B807AB62C029E5CAC895F4B9E540AE520970169EC128DB` |
| G0345 v904 | `2CCBBB837CC9BF1C70A279AC076F02F0BB5CB661949BAA501613A33A1EBCFF30` |
| G0147 v199 | `560FADFB4EB326DFCCCF87FC25F4312BFC6F3F95BCBB0CB4D25E9C06F3B6495A` |

### Hypotheses and the smaller orders

The [v907 notation](../../claims/Yin_C_G0345_v907.md#statement) supplies integer polynomials, \(A(0)=1\), \(b=\operatorname{ord}_0B>0\), \(u=[z^b]B=\pm1\), and a finite first discrepancy \(k>0\).
Thus \(H\) is integral as a formal series and \(B-u z^b A\) has order \(J=b+k\) with coefficient \(u[z^k]H\).
Here \(k/J\to1\), \(h=nb>0\) and \(h/J\to0\).
Each \(P_\zeta=A+\zeta B\) has constant term one, so its interior Jensen sum is at most \(\mu=\max_{\zeta^n=1}m(P_\zeta)\), also when \(\mu=0\).
No support congruences, coprimality or degree bounds enter.

For the [v905 covering](../../claims/Yin_C_G0345_v905.md#cover), three punctures suffice for a disk cover.
The sphere is excluded by compactness and the plane by sending one puncture to infinity and applying Picard to the remaining omissions.
Lifting the disk inclusion gives an injective branch fixing zero with positive derivative, equivariant by uniqueness under conjugation and the root rotations.
It extends locally through the regular arcs and increases to one on the real radius by local univalence and omission.
A peripheral loop has infinite order by winding.
Its deck generator acts freely and cannot give a round annulus of positive inner radius, since the map of the punctured neighborhood into that annulus would extend with nonzero value and zero winding.
The parabolic quotient gives a simple zero by winding, hence the logarithmic inverse germ up to a Möbius map.

For \(q=1/n\) the root coordinates over zero and infinity and this logarithmic germ at one give the Schwarzian of \(\phi(x^q)\),
\[
 \frac{1-q^2}{2x^2}+\frac1{2(1-x)^2}+\frac1{2x(1-x)} .
\]
Indeed the difference from this expression has at most simple poles at zero and one and is \(O(x^{-3})\) at infinity.
In v905's differential equation the coefficient ratio at step \(j\ge1\) for exponent \(d=0,q\) is
\((j+d-1/2)(j+d-1/2-q)/((j+d)(j+d-q))\).
This gives \(H_-,x^qH_+\) and substitution gives the same Schwarzian for their quotient in the order \(x^qH_+/H_-\).
The remaining Möbius map fixes zero and commutes with the root rotation, hence is scalar.
The unnormalized integrals \(I_\pm\) converge at zero since \(1/2-q\ge1/6\).
At \(1^-\) their difference stays bounded while both diverge.
Thus \(\psi=I_+/I_-\) and \(a=I_+(0)/I_-(0)=1/R\) by the beta factors, strictly between zero and one by the weight \(t^{2q}\).
Schwarz gives \(|\psi|\le1\) in the disk.
The cusp derivative in v905 (3) rules out polynomial \(\phi\), so the unbounded range \(k/h\to\infty\) precludes a fixed truncation in \(x\) on degree grounds alone.

For [v905 (6)](../../claims/Yin_C_G0345_v905.md#decay), multiplying by \(e^{cw}\) for \(0<c<\eta\) gives a bounded function on the positive ray.
The quadrant damping has real part before negation at least \(\delta |w|^{3/2}\cos(3\pi/8)\), which dominates the growth on distant arcs.
Removing it gives boundedness, then Poisson reproduction from \(\Re w=d>0\) gives the bound \(e^{cd}\|H\|_\infty\) for the multiplied function in that lemma.
Letting \(d\downarrow0\) and \(c\uparrow\eta\) gives the exact constant.
In (7) the bounded harmonic extension of the shifted lower term of frequency \(p=\eta-t>0\) from that line is \(e^{p(2d-\bar w)}\).
Its cost tends to \(e^{-ps}\) at \(s\), while the contraction costs at most \(e^{\eta d}\).
Both estimates allow chart-dependent onset of the ray bound.

### Radial loss and the weak limit

I checked [v904 (A)](../../claims/Yin_C_G0345_v904.md#area) for three forms in two coordinates.
After removing the common factor each pair is invertible with determinant of modulus at least \(2\sin(\pi/n)\) and none of the forms vanishes identically.
In the contradiction proof the selected mass \(M\) is at least half the target mass and the doubled mass is \(O(M)\) by the half-radius cover.
On the rescaled disk the Green kernel is dominated on radius \(4/3\) by \(\log(4/|z-a|)\) with uniformly bounded area integral.
The circle interchange uses the bounded positive logarithm and signed mean \(\log\max(R,|a|)\) for \(3/2<R<2\).
After division by \(M\) the envelope is bounded in local \(L^1\) and the three potential errors are \(o(1)\) there by the zero counts.
The nonpositive harmonic parts have subsequential limits harmonic or locally uniformly \(-\infty\) by Harnack and interior compactness.
Every pair has the same finite limiting maximum by norm equivalence and the integral bound.
At least two functions attain it at each point, so one pair agrees on an open set and hence throughout.
This forces a harmonic limit, contradicting mass at least one against the cutoff.
Applying (A) at twice the radius and transferring the bounded logarithmic difference by a scaled cutoff gives enlargement \(16\) in [v906 (5)](../../claims/Yin_C_G0345_v906.md#area).
Restoring the common factor adds zeros already counted.

The [common denominator](../../claims/Yin_C_G0147_v199.md#separation) applies after either real dilation.
For interior roots reflection increases the squared modulus by \((1-|\alpha|^2)(1-|z|^2)\), exterior logarithms are harmonic and circle logarithms have the radial \(L^2\) limit by square summability of \(1/j\).
This proves majorization even for common boundary zeros.
At \(R_0=e^{-1/J}\) the divided discrepancy has norm at most two and order \(J\), giving v906 (6).
The mean of \(W\) in (7) is at most \(\log2+H_0\) by Jensen.

I get both [v906 radial estimates (4)](../../claims/Yin_C_G0345_v906.md#models) with constants depending only on fixed \(n\).

* Eventually there are no pencil zeros through \(7/8\), each costing at least \(\log(8/7)\).
  The finite cover bounds mass through \(3/4\), so the mean difference from \(1/2\) to \(3/4\) is bounded by that mass times \(\log(3/2)\).
  The two Harnack lower factors \(1/5\) and inversion of the pair bound the central mean \(m_c\).
* Enlarged disks have depths between \(0.84t\) and \(2.16t\) and bounded overlap, so the weighted zero costs including the associated constants are \(O_n(\mu)\).
  The shallow contributing layers \(1/4\le Jt\le K\) cost \(O_n(1+\log K)\).
  On deeper zero-free enlargements the Harnack factors are \(15/17\) below on the disk and \(9/7\) above on its double.
  Each bad disk consumes \(\gg t^2Jt\) from area integral \(O(t(1+H_0))\), giving weighted cost \(O_n((1+H_0)/(Jt))\).
  On the doubles of good disks \(|g_A|\ge e^{-Jt/8}-e^{1-0.98Jt}\), so even \(c_0=0.8\) works for large \(K\).
  Summing dyadically permits absorption of \(O_n(H_0/K)\).
* Now Harnack through \(5/8\) costs at most \(11(\log2+H_0)\), and the discrepancy costs at most \(2e(5/8)^J\).
  Hence \(A\) is zero-free there eventually and Jensen at \(5/8\) controls the central weighted mass exponentially, since the weight through \(1/2\) is at least \(\log(5/4)\).
  At \(e^{-s/J}\) the remaining layers have \(Jt\ge s/4\) eventually for each fixed large \(s\), yielding the required \(O_n(1/s)\) upper limit.

In the [v906 rectangles](../../claims/Yin_C_G0345_v906.md#charts) each visible zero costs at least \(1/(JL)\) and excludes angular length at most \(2L/J\).
Taking \(L=\min(\sqrt J,\mu^{-1/4})\), with the second entry infinite at zero, gives loss \(O_n(\mu L^2)=o(1)\).
A hit of a root \(\zeta\) forces \(P_{\zeta^{-1}}=0\) even after cancellation.
Montel on the expanding interiors gives spherical compactness by diagonal extraction, with compact continuously parametrized families for bounded sequence indices.
Adjoin the finite phase torus and take a weak limit of the normalized restrictions on the compact metric closure.
Restoring the discarded mass changes bounded tests by \(o(1)\).

For fixed dyadic \(S_0>4\) the extra loss is at most \((\log2+H_0)S_0^{-1/2}/(1-2^{-1/2})\), plus the omitted arclength when restricting \(v_x\) to compact regular arcs.
For each tail take the closure of the union of its good data in the joint space.
Approximating the indicator of this closed set from above by continuous functions shows that its probability in the limit law is at least the upper limit of the good probabilities.
Intersecting over tails gives actual limits of good sequences with at least this probability.
For each fixed dyadic \(d\ge S_0\) the disk about \(d\) of radius \(3d/4\) is eventually admissible.
Harnack gives \(W\le5\sqrt d\) on \([d/2,3d/2]\), hence
\[
 |g_A(e^{ix-s/J})|\ge e^{-5\sqrt{2s}}-e^{1-s}
\]
on each fixed sufficiently far real interval eventually.
The error \(2e^{1-s}\) divided by this bound proves (2) as \(b/J\to0\).
It excludes constant infinity and constant punctures, and Hurwitz excludes puncture hits by nonconstant limits.
Let \(S_0\) increase and exhaust the regular arcs to obtain probability one.

As in [v907 (3)–(4)](../../claims/Yin_C_G0345_v907.md#laws), \(x\mapsto x-t/J\) translates the function by \(it\) and rotates each phase by \(e^{-ijt/J}\).
Translation is continuous, the rotations converge uniformly, and the original full laws give invariance for each fixed \(t\).
Continuous products preserve exact phase identities and orthogonality for eventually distinct indices, irrespective of equality of their scaled limits.
The marginal \(v=-u\eta_b\) is uniform since \(b>0\), as is \(\xi=v^n=\epsilon\eta_h\).
Both are invariant under these shifts.
No independence between coordinates is required.

### The lift and the integer prefix

Closed neighborhoods inside countably many regular branch charts and rational evaluations determine a measurable choice of chart and starting integer for the tail.
Continuing along segments with rational subdivisions and countably many evenly covered sets and inverse sheets gives measurable evaluations as in [v907](../../claims/Yin_C_G0345_v907.md#lift).
Simple connectivity gives uniqueness, including over poles.
Applying v905 (6) at delay one to the automorphism centered at \(\phi(v)\) gives (3).
Thus the translated lift tends to \(\phi(v)\) on the ray and selects the same sheet for each fixed shift.

The [centered coverings](../../claims/Yin_C_G0345_v905.md#stationary) omit three fixed values and have modulus one at zero.
Failure of a common Euclidean bound \(M_n\) on some disk of radius \(r_n>0\) would give points tending to zero with values tending to infinity, contrary to a spherical subsequential limit finite at zero.
Taking \(e^{-S}<r_n/2\), Cauchy's estimates give (4) with \(C_n=2M_n/r_n\) throughout \(\Re w>S\).
The full half-plane contraction \(Z\) translates with the lift.
Along each regular tail, \(\bar v\phi(vY)=Y\psi(\xi Y^n)\) gives (5).
For \(Y\) on its smaller half-plane and \(Z\) on the full one, the bounded averages against \(\overline{\eta_l}\) are analytic by integration on triangles.
They transform under \(w\mapsto w+it\) by \(e^{-i\rho_l t}\), hence equal a constant times \(e^{-\rho_l w}\).

For \(\ell(H_{<l})\le D\), integrality permits fixing the finite support size and coefficients on a subsequence.
The cleared numerator in (6) has divided norm at most \(1+D\) on the \(R_0\) disk and order at least \(b+l\).
Schwarz followed by removal of \(z^b\) gives the exponential factor \(e^{(b+l)/J-sl/J}\).
The preceding lower bound for \(|g_A|\) costs \(e^{O(\sqrt s)}\), proving (6) on the same good limits.
Applying v905 (6) after translation by \(S\) gives (7) with constant at most \((1+C_n e^{-S}+D)e^{\lambda S}\).

At fixed large \(s\) the parentheses in (8) equal \(C_i(z)(H(rz)-H_{<l}(rz))\) as germs.
All coefficients below \(l\) vanish before multiplication, so only \(C_i(0)\) enters the \(l\)-th coefficient.
The cleared expression is analytic with norm at most \(e^s+D\) since \(D_i/z^b\) is contractive.
The contractions have \(L^2\) boundary values by square summability on increasing radii, with almost everywhere convergence along a common radial subsequence.
This gives the Fourier identity, also with boundary zeros.
Now \(r^l\ge e^{-Ls}\) and \(C_i(0)=e^{-H_i^*(s)}\) stays bounded below eventually, where \(H_i^*(s)\) is the mean in [v907 (11)](../../claims/Yin_C_G0345_v907.md#recovery).
This bounds the integer coefficient before stabilization.

Fix its value \(c_l\) and the marginal law before adjoining \(C_i\) in the closed disk at each \(s\).
The identity \(H(rz)=\overline{v_x}e^{bs/J}F_x(s)\) gives the asserted joint limit away from infinity.
A continuous cutoff outside a disk strictly containing all limiting values removes probability \(o_i(1)\), harmless by the fixed-\(s\) cleared bound.
Along the auxiliary extraction,
\[
 \mathbb E C_*=\lim_i C_i(0)=1+O_n(1/s),\qquad
 \mathbb E|C_*-1|^2\le2(1-\mathbb E C_*)=O_n(1/s).
\]
Cauchy–Schwarz and (7) therefore cost \(O(e^{-\lambda s}/\sqrt s)\) on replacing \(C_*\) by one.
Every original index below \(l\) is orthogonal to \(\eta_l\), even at the same normalized order.
After multiplying by \(e^{\lambda s}\), (8) gives \(|d_l-c_l|\ll s^{-1/2}+|c_l|/s\), uniformly over auxiliary limits.
Sending \(s\to\infty\) proves equality.

For fixed \(M\), consider any subsequence with at least \(M\) occupied nonconstant indices through \(LJ\).
Recover the first \(M\) in order, starting with the constant prefix and retaining the preceding phases at each extraction.
At \(s_0=S+2\) Bessel gives
\[
 M e^{-2Ls_0}\le
 \sum_{j=1}^M |c_{l_j}|^2 e^{-2\rho_{l_j}s_0}
 \le \mathbb E|Y(s_0)|^2\le(1+C_ne^{-s_0})^2 .
\]
The right side is independent of \(M\) and of the earlier prefix bounds.
This rules out unbounded counts.
A subsequence with length tending to infinity could then have its count fixed and every coefficient successively stabilized by (8), a contradiction.
This includes \(L=1\).

### Orders, projection and the boundary point

Include every test difference \(l=t_i-m_j\) in the finite list, as in v907.
After selecting normalized limits choose \(T>1\) strictly above all their absolute values.
For the prefix through \(D_J=\lfloor(T+2)J\rfloor\) and its sums through \(\lceil T\rceil+2\) terms, all coincidences and comparisons can be fixed.
For each pair one can first fix divisibility of the difference by \(h\) and in the divisible case take a constant quotient or one tending to \(+\infty\) or \(-\infty\).
There are finitely many pairs.
This works for bounded \(b\) and for growing \(b=o(J)\).

Use (6) at \(D_J+1\), allowed for example with \(L=T+3\).
Its error is \(o(e^{-Ts})\).
Every nonconstant prefix term has limiting order at least one.
For regular \(\xi\), \(\Phi\) is holomorphic near \((\xi,1)\) since \(|a\psi(\xi)|<1\).
The Taylor remainder in \(y-1\) after \(N=\lceil T\rceil+1\) has size \(O_\xi(e^{-(N+1)s})\) by (4).
Thus (9) follows from (10) by collecting exact original degrees first, multiplying their phases and then grouping equal limiting orders.
The finitely many \(p_j\) are fixed functions along this subsequence.
This expansion is pointwise on regular charts.

Order zero is \(P_0(\xi)\), bounded by the ray limit of \(Z\).
Inductively, after subtracting the terms of orders \(\nu<\lambda\), the residual on the half-plane has norm at most one plus their number and ray size \(O(e^{-\lambda s})\) for each chart.
For \(\lambda>0\), v905 (6) bounds the residual multiplied by \(e^{\lambda w}\) uniformly by that same norm bound.
By v905 (7) its modulus at \(s\) is at most
\[
 1+\sum_{\nu<\lambda}|Z_\nu|e^{-(\lambda-\nu)s}.
\]
The ray limit gives \(|Z_\lambda|\le1\).
The whole bounded coefficient transforms by \(e^{-i\lambda t}\) because \(\xi\) is fixed.
Thus its correlation with \(\eta_l\) vanishes for \(\lambda\ne\rho_l\).
Subtracting the earlier terms and using the uniform scaled bound justifies dominated convergence in (11).
For a missing positive order the residual is \(o(e^{-\rho_l s})\) and the same delay bound applies.
At zero ordinary bounded convergence suffices, and for \(\rho_l<0\) boundedness as \(s\to\infty\) forces \(C_l=0\).

Within one order, eventual difference by a fixed integral multiple of \(h\) is an equivalence relation.
Taking the smallest representative gives precisely (12), since \(\eta_{j_0+mh}=\eta_{j_0}\epsilon^m\xi^m\) and \(m\ge0\).
For a different group and each fixed \(r\in\mathbb Z\),
\[
 \mathbb E(\overline{\eta_{j_0}}\eta_j\bar\xi^{\,r})
 =\lim_i\epsilon^r\mathbf1_{\{j-j_0=rh\}}=0.
\]
This covers divisible differences whose quotient escapes to infinity even when the normalized locations coincide.
Since \(\xi\) is uniform, the vanishing extends by \(L^2\) density to every bounded measurable test of \(\xi\).
On a closed regular subarc \(K\) the coefficients multiplying those phases are bounded, so testing against functions supported there gives
\[
 \mathbb E\big(\mathbf1_K(\xi)\overline{\eta_{j_0}}Z_\lambda\mid \xi\big)
       =\mathbf1_K(\xi)Q(\xi).
\]
Testing on a measurable subset of \(K\) against \(\overline Q/|Q|\), set to zero at zeros of \(Q\), bounds the integral of \(|Q|\) there by its measure.
Exhaustion and continuity give \(|Q|\le1\) everywhere on the regular arcs.
This calculation needs no conditional integrability of an individual summand across the missing point.

For \(|x|\le1,\ x\ne1\) the real part of \((1-tx)^{-1/2}\) is at least \(1/2\), from the argument bound \(\pi/4\) and \(|1-tx|\le2\).
Thus the normalized denominator \(H_-\) stays bounded away from zero.
Also \(|1-x|\le |1-tx|+(1-t)|x|\le2|1-tx|\).
With the integrable beta weights, derivative \(d\) of each integral is \(O_{n,d}(|1-x|^{-d-1/2})\) near one.
Quotient and chain rules and \(|1-a\psi(x)|\ge1-a\) give polynomial growth of every fixed \(P_m\) and \(Q\).
The multiplier in v909 has modulus at most \(\exp(-\delta/\sqrt{2|1-x|})\), so the product extends continuously by zero at one and has boundary norm at most one.
The maximum principle and then \(\delta\downarrow0\) give \(\|Q\|_\infty\le1\).
This controls the possible singularity for coefficient recovery without claiming holomorphic extension across one.
Dominated convergence on radii identifies the nonnegative Fourier coefficients with the Taylor coefficients and kills all negative ones.
Their squared sum is at most one.

### Actual coefficients and the compression

For \(0\le\rho_l<T\) the same orthogonality leaves at most one group in (11), the one with \(l-j_0=mh\) eventually for fixed \(m\in\mathbb Z\).
Its contribution is \(\epsilon^m\int\bar\xi^{\,m}Q(\xi)\,d\nu(\xi)\), including when \(l\) is absent from (10).
This is zero for \(m<0\) and \(\epsilon^m[x^m]Q\) otherwise.

For \(l\ge0\), eventually \(l<D_J+1\) and \(l<(N+1)k\).
Since \(1-a^2>0\) and \(h>0\), the formal expansion at \((0,1)\) allows substitution into (10) and the omitted powers and prefix tail cannot affect this coefficient.
Degrees of limiting order above \(T\) exceed \(l\) eventually.
Each retained group contributes the series \(z^{j_0}Q(\epsilon z^h)\), using \(\epsilon^2=1\).
Its contribution at \(l\) is zero unless \(m_i=(l-j_0)/h\) is a nonnegative integer.
A fixed such quotient gives exactly the preceding Fourier answer and forces \(\rho_l=\rho_{j_0}\) since \(h/J\to0\).
For \(m_i\to+\infty\) the coefficients of the **fixed** \(Q\) tend to zero by square summability, also for groups strictly below the test order.
The other cases vanish.
In particular at normalized order zero only \(j_0=0\) is possible.
Positive fixed multiples of \(h\) can contribute modes of \(P_0\), the zero index gives \(P_0(0)=0\), and negative indices always give zero.
This proves the claimed convergence to \(C_l\) for every sign and scale, including the already vanishing case \(\rho_l<0\).

On the same probability space both lists of phases are separately orthonormal, allowing overlaps between lists and repeated differences.
Multiplication by \(Z(s)\) is contractive, so the matrix with entries
\[
 \mathbb E(\overline{\eta_{t_i}}\eta_{m_j} Z(s))
       = C_{t_i-m_j}e^{-\rho_{t_i-m_j}s}
\]
has Euclidean operator norm at most one.
Let \(s\downarrow0\) in this finite matrix.
Entrywise convergence of the original coefficients gives the same limiting matrix along the selected subsequence.
Every violating subsequence would retain a violation after fixing sizes and making these selections.
This proves (1), and the column with input zero gives the stated sum of squares.

### Source completeness and limits

I found adequate sources for the substantive inputs, with the following precise locations supplementing the names in the candidate.
I checked the following passages directly and accept them at statement and applicability depth.

* In Walkden, *Ergodic Theory*, 4 January 2018, [Theorem 1.2.2](../../literature/pdf/Wal18.pdf#page=10), printed p. 9, applies to the span of the circle characters, a unital conjugation-closed algebra separating points.
  The \(L^2\) basis statement and [(5.3.4), Proposition 5.3.1](../../literature/pdf/Wal18.pdf#page=48), printed pp. 46–47, give the density and Fourier convention used in the projection with \(\xi=e^{2\pi ix}\) for a uniform circle coordinate \(x\).
  [Proposition 7.2.4](../../literature/pdf/Wal18.pdf#page=65), printed pp. 64–65, applies to the compact metric closure also after adjoining the closed disk, consistently with [Wal18-U001](../literature/Wal18/Yin_U001.md#wal18-u001).
* In Kehle, *Introduction to Functional Analysis*, May 2025, [Theorem 3.51](../../literature/pdf/Keh25.pdf#page=38) applies with the uniform scaled bounds or the unit bound on radii.
  [Lemma 5.20 and its finite projection argument](../../literature/pdf/Keh25.pdf#page=54) and [Lemmas 5.24 and 5.27](../../literature/pdf/Keh25.pdf#page=55) give Bessel for orthonormal sets and Parseval for a basis.
  Here the coefficient against \(e\) is \(\mathbb E(\bar e f)\).

I used [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) for probability arclength and [Hay59 §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) for the centered Jensen formula including circle zeros.
I accept the precise source checks in [R1503](Yin_R_G1503_v1.md#finding), [R1504](Yin_R_G1504_v1.md#finding), [R1505](Yin_R_G1505_v1.md#finding) and [R1508](Yin_R_G1508_v1.md#finding) at the following unchanged uses.
CE11 §3, Theorems 3.1–3.2 give the Riesz and Jensen formulas with \(\sigma=2dd^c\) for the subharmonic envelopes on neighborhoods of the closed disks.
ABR01 1.15, 1.20–1.21, 3.4, 6.39, p. 123 and 7.3, 7.5 cover the probability Poisson formulas, Harnack, boundary recovery, Schwarz and bounded reproduction on shifted half-planes.
Zal75 §5 and Ryzhik Theorem 8.30 apply to three omitted spherical values and locally at finite hits respectively.
McMullen Theorems 2.1 and 4.39 and Hat02 §1.3, Propositions 1.31, 1.33–1.34, 1.36 and 1.39–1.40 supply the covering and lifting facts.
Nat26 5.12.1 gives the beta factors at positive arguments, and Sha23 Theorem 6.31 applies to the continuous averages with vanishing triangle integrals.
KRS11 and KR14 are comparisons.
I did not re-audit the original source proofs or perform proof-assistant verification.

The numerical exclusions at order at least seven and the positive interior delay of v907 play no role here.
The conclusions concern bounded prefix length for each fixed \(L\) and bounded numbers of indices of size \(O(J)\) under the stationary hypotheses.
They give no full-series bound, assertion for growing matrix sizes, exclusion of such sequences, or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v909.md#statement) | Both sequential conclusions for each fixed order at least three, all allowed scales and signs, and the sum of squares. |
| [Finding](#finding) | [Law](../../claims/Yin_C_G0345_v909.md#law) | Joint limits, stationary phases, regular arcs, measurable lift, uniform estimates and (2)–(5). |
| [Finding](#finding) | [Prefix](../../claims/Yin_C_G0345_v909.md#prefix) | (6)–(8), integer recovery, order of limits, Bessel bound and bounded total length. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0345_v909.md#orders) | Finite stabilization, Taylor cutoff, grouped delays, uniform scaled residuals and (9)–(11) including missing orders. |
| [Finding](#finding) | [Groups](../../claims/Yin_C_G0345_v909.md#cosets) | (12), conditional projection, boundary growth, interior unit bound and Fourier coefficients. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0345_v909.md#matching) | Exact formal truncation, every quotient case, coincident scales, matrix limit and operator norm at most one. |
| [Finding](#finding) | [v907 setup](../../claims/Yin_C_G0345_v907.md#statement) | Polynomial hypotheses, coefficient length, formal series and signs with the limiting ratio replaced by zero. |
| [Finding](#finding) | [v907 laws](../../claims/Yin_C_G0345_v907.md#laws) | Compactness, shifts, phase identities, tail closures and cleared prefix estimate at the stationary endpoint. |
| [Finding](#finding) | [v907 lift](../../claims/Yin_C_G0345_v907.md#lift) | Measurable continuation and averaged analytic coefficients with the branch selected at a regular point. |
| [Finding](#finding) | [v907 recovery](../../claims/Yin_C_G0345_v907.md#recovery) | One denominator for the integer coefficient, closed disk, cutoff, radial mean and iterated limits. |
| [Finding](#finding) | [v907 compression](../../claims/Yin_C_G0345_v907.md#compression) | Original phase spaces and compression only, with zero normalized differences treated anew. |
| [Finding](#finding) | [v906 pencil](../../claims/Yin_C_G0345_v906.md#statement) | Hypothesis (2) and logarithmic normalization. |
| [Finding](#finding) | [v906 model](../../claims/Yin_C_G0345_v906.md#models) | Monomial discrepancy (3) and both parts of (4) for fixed order at least three. |
| [Finding](#finding) | [v906 radial proof](../../claims/Yin_C_G0345_v906.md#area) | (5)–(8), center, common factors, annular bounds and absorption. |
| [Finding](#finding) | [v906 charts](../../claims/Yin_C_G0345_v906.md#charts) | Both losses and (9)–(10) with stationary phase, regular exhaustion and omitted values. |
| [Finding](#finding) | [v905 parameters](../../claims/Yin_C_G0345_v905.md#test) | Meromorphic target and normalization of the covering only. |
| [Finding](#finding) | [v905 cover](../../claims/Yin_C_G0345_v905.md#cover) | Covering through (4), beta weights and regular continuation for each fixed order at least three. |
| [Finding](#finding) | [v905 delays](../../claims/Yin_C_G0345_v905.md#decay) | (6) and (7) with exact constants and finitely many strictly lower frequencies. |
| [Finding](#finding) | [v905 stationary lift](../../claims/Yin_C_G0345_v905.md#stationary) | Centered coverings and uniform local Euclidean control for all regular centers. |
| [Finding](#finding) | [v904 fixed forms](../../claims/Yin_C_G0345_v904.md#area) | (A) for three forms in two coordinates and its proof. |
| [Finding](#finding) | [v904 mean](../../claims/Yin_C_G0345_v904.md#height) | Centered subharmonic formula (6) only. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization and normalized contractions after real dilation including boundary zeros. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Probability logarithmic mean only. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered count with multiplicity and zero boundary weight. |
| [Finding](#finding) | [Compact laws](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness for probabilities on compact metric spaces. |
