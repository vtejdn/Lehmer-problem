---
author: Yin
---

# Independent whole-proof review of the stationary disk and the order-five obstruction in G0345 v911

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T20:00 UTC I found the [fixed candidate](../../claims/Yin_C_G0345_v911.md#statement) mathematically valid and recommend acceptance at its stated scope.
I checked lines 1–377, SHA-256 `5F26DD93233B4016F3AE412ADA92DD93B73560FDD2D3B2420B7B7B4A95DBD11A`.
The disk is necessary almost surely in each stabilized stationary law for every fixed integer \(n\ge3\).
The Laurent polynomial conclusion requires the stated form of \(C\).
At \(n=5\) there is no sequence satisfying (1).
I found no remaining proof gap or failed numerical inequality.
This finding makes no adoption decision.

I was a separate Codex reviewer for Yin, outside proof development and repair.
I received the fixed candidate and checking instructions without proposer discussion, defenses or prior verdicts on v911.
I formed my findings from the argument, the required mathematical premises and my own arithmetic before consulting the earlier project review findings.
I then compared the relevant bindings and source checks below.
The historical credits in v911 are the candidate's account.
I assessed the mathematical overlap from the proofs themselves.

### From the pencil to the finite expansion

The constant terms of the pencil members are one, so each logarithmic mean is finite and nonnegative, with interior zero costs counted with multiplicity.
The formal inverse of \(A\) has integer coefficients, and \(B-u z^b A\) has order \(J\) with coefficient \(u h_k\ne0\) at that index.
Thus the signed translate is already excluded.
Since \(b\ge1\) and \(b/J\to0\), we have \(J\to\infty\), \(k/J\to1\) and \(h/J\to0\) for \(h=nb\).
These are the stationary hypotheses of [v909](../../claims/Yin_C_G0345_v909.md#statement).
I checked the following chain for this endpoint, including bounded \(b\), growing \(b=o(J)\), common factors and zero measures.

* For [v904 (A)](../../claims/Yin_C_G0345_v904.md#area) take three distinct pencil forms, so each pair has determinant of modulus at least \(2\sin(\pi/n)\).
  After division by the common factor there is no base point.
  In the proof by contradiction the near-maximal disk has mass \(M\ge m_*/2\) and doubled mass \(O(M)\) by the half-radius cover.
  The rescaled Green kernel is bounded above by \(\log(4/|z-a|)\) on radius \(4/3\), uniformly integrable in area.
  The boundary log integrals are controlled by the bound on their positive parts and their signed means \(\log\max(R,|a|)\).
  Thus the normalized envelope has bounded local \(L^1\) norm and each scalar potential error is \(o(1)\) there by the zero counts.
  After simultaneous subselection the harmonic parts have finite harmonic limits or diverge negatively on compacta by Harnack and interior compactness.
  Every pair has the same finite limiting maximum by norm equivalence, so two attain it at each point.
  One pair agrees on an open set and hence everywhere, forcing a harmonic limit in contradiction to mass at least one against the cutoff.
  Applying (A) at twice the radius and transferring the bounded logarithmic difference by a cutoff yields enlargement \(16\) in [v906 (5)](../../claims/Yin_C_G0345_v906.md#area).
  Restoring the common factor adds only counted zeros.

* The [common denominator](../../claims/Yin_C_G0147_v199.md#separation) works after dilation by either radius.
  Reflection increases the squared modulus of an interior linear factor by \((1-|\alpha|^2)(1-|z|^2)\), and a circle zero has the radial \(L^2\) log limit by square summability of \(1/j\).
  The divided rows are contractions and the divided discrepancy on radius \(e^{-1/J}\) has Schwarz bound \(2e^{1-s}\) at \(e^{-s/J}\).
  For [v906 (4)](../../claims/Yin_C_G0345_v906.md#models), zeros through \(7/8\) eventually disappear by Jensen.
  Bounded mass through \(3/4\) bounds the mean difference from \(1/2\) by that mass times \(\log(3/2)\).
  The Harnack lower factor \(1/5\) for two forms then bounds the central mean.
  The enlarged layer disks have depths between \(0.84t\) and \(2.16t\) and bounded overlap, so their weighted zero costs total \(O_n(\mu)\), with \(\mu\) the maximum pencil measure.
  Layers \(1/4\le Jt\le K\) cost \(O_n(1+\log K)\).
  The nonnegative difference \(W\) of v906 (7) has circle mean at most \(\log2+H_0\) inside the initial radius.
  For \(Jt>K\) it is harmonic on each remaining zero-free enlargement.
  Each bad disk uses area integral \(\gg t^2Jt\), giving layer cost \(O_n((1+H_0)/(Jt))\).
  On a good double disk Harnack gives \(W\le Jt/8\), so the divided \(A\) has modulus at least \(e^{-Jt/8}-e^{1-0.98Jt}\).
  The log maximum differs from \(\log|A|\) by \(O(e^{-0.8Jt})\) for large \(K\), sufficient for the cutoff mass estimate.
  Dyadic summation absorbs \(O_n(H_0/K)\).
  With \(H_0\) bounded, Harnack through \(5/8\) and Schwarz give exponentially small central weighted mass by Jensen there.
  At radius \(e^{-s/J}\) the remaining layers have \(Jt\ge s/4\) eventually, giving the \(O_n(1/s)\) upper limit at fixed large \(s\).

* In [v906's charts](../../claims/Yin_C_G0345_v906.md#charts) each visible zero costs at least \(1/(JL)\) and excludes length at most \(2L/J\).
  Taking the rectangle size \(L\) slowly to infinity loses \(O_n(\mu L^2)=o(1)\).
  A hit of a root forces a zero of the inverse rotation's pencil member, also after cancellation.
  Three omissions suffice for spherical compactness on expanding interiors.
  Adjoin the finite phase torus as in [v907](../../claims/Yin_C_G0345_v907.md#laws).
  The extra dyadic loss is \(O_n(S_0^{-1/2})\) by the mean bound, plus the discarded arclength for the regular centers.
  For each tail the closure of the union of good data has limiting-law probability at least the upper limit of the good probabilities, by weak convergence.
  Intersect these decreasing closed sets.
  For each fixed large dyadic \(d\), Harnack on the disk of center \(d\) and radius \(3d/4\) bounds \(W\) by \(5\sqrt d\) on \([d/2,3d/2]\).
  On these intervals dividing out the normalized \(A\) costs \(e^{O(\sqrt s)}\).
  This gives \(F(s)=v+O(e^{-s+O(\sqrt s)})\) after taking limits on fixed intervals.
  The ray excludes constant infinity and constant punctures, and Hurwitz excludes puncture hits.
  Increasing \(S_0\) and exhausting the regular arcs gives probability one.

* The full circle laws are invariant under \(\theta\mapsto\theta-t/J\), inducing \(w\mapsto w+it\) and \(\eta_j\mapsto e^{-i\rho_jt}\eta_j\) in the limit.
  Continuous phase products retain exact identities and zero correlation for distinct original indices.
  Both \(v=-u\eta_b\) and \(x=v^n=\epsilon\eta_h\) are Haar and stationary, without any requirement of independence.
  The lift from the regular tail exists by simple connectivity even through poles, with measurable evaluations by countable branch neighborhoods and segment subdivisions.
  The centered disk estimate [v909 (3)](../../claims/Yin_C_G0345_v909.md#law) follows from the ray estimate and the delay lemma verified below.
  Centering the covers at \(v\) gives a family omitting three fixed points with modulus one at zero.
  Spherical compactness gives a common small disk of Euclidean boundedness, since a subsequential limit is finite at zero.
  Cauchy estimates then make \(Y=\bar v F\) analytic and uniformly \(1+O_n(e^{-\Re w})\) on \(\Re w>S\).

I checked the integer recovery in [v909 (6)–(8)](../../claims/Yin_C_G0345_v909.md#prefix).
For a bounded earlier prefix of length \(D_0\) the cleared numerator vanishes to order at least \(b+l\) and has divided norm at most \(1+D_0\).
Schwarz and removal of the monomial give the factor \(e^{(b+l)/J-sl/J}\) before the Harnack loss.
This proves (6) for the limit with \(\lambda=\lim l/J\).
The delay lemma applied after translation by \(S\) gives a uniform \(O(e^{-\lambda\Re w})\) error there since \(Y\) and the limiting prefix \(E\) are bounded there.

In (8) the cleared germ is \(C_i(z)(H(rz)-H_{<l}(rz))\), \(r=e^{-s/J}\).
Its lower coefficients vanish, so the tested coefficient is exactly \(C_i(0)r^l[z^l]H\).
The boundary calculation follows by \(L^2\) radial limits of the contractions, taking a common almost everywhere subsequence.
At fixed large \(s\) the cleared bound \(e^s+D_0\) and positive lower bounds on \(C_i(0)\) and \(r^l\) first bound the integer \([z^l]H\).
In an auxiliary joint limit with \(C_*\) in the closed disk, a cutoff beyond the uniformly finite limiting values of \(F(s)\) discards probability tending to zero at this fixed \(s\).
The radial mean gives \(\mathbb E|C_*-1|^2\le2(1-\mathbb E C_*)=O_n(1/s)\).
Hence replacing \(C_*\) by one against \(Y-E\) costs \(O(e^{-\lambda s}/\sqrt s)\).
Translation and analyticity give \(\mathbb E(\overline{\eta_l}Y(s))=d_l e^{-\lambda s}\), and every earlier term is orthogonal to \(\eta_l\).
Scaling by \(e^{\lambda s}\) and only then sending \(s\to\infty\) identifies \(d_l\) with the stabilized integer.
The marginal law stays fixed in this last limit.

Recovering the first \(M\) occupied positive terms successively gives \(M e^{-2L(S+2)}\le\mathbb E|Y(S+2)|^2\) by Bessel for indices through \(LJ\).
The upper bound is independent of \(M\), and at bounded count the same successive recovery excludes unbounded length.
Take \(L=3\) for the prefix and allow \(L=4\) for \(l=3J+1\) in (6).
Its limiting order is three, and all positive orders are at least one.
Finiteness permits choosing \(\delta>0\) below one and all positive gaps above two.
This proves v911 (2) even for a missing second order and with no Taylor convergence assumption out to the chart.

### The centered lift and the two frequencies

I checked [v905 through (4)](../../claims/Yin_C_G0345_v905.md#cover) in the [extended range](../../claims/Yin_C_G0345_v907.md#statement).
For \(n\ge3\) the punctured sphere has disk cover, and uniqueness gives the rotation and conjugation symmetries of the lift of the disk inclusion.
It continues across each regular arc.
A peripheral deck generator acts freely and has infinite order by winding.
A hyperbolic quotient annulus would allow extension across the puncture with nonzero value, contradicting winding one.
The parabolic quotient gives a simple zero of the extended punctured-disk map and thus the logarithmic inverse germ up to a Möbius map.
For \(q=1/n\) the root coordinates at zero and infinity and this germ at one give the Schwarzian
\[
 \frac{1-q^2}{2x^2}+\frac{1}{2(1-x)^2}+\frac{1}{2x(1-x)}.
\]
There is no remaining freedom since a difference with at most simple poles at zero and one is \(O(x^{-3})\) at infinity.
In v905's ODE, \(P=(1-q)/x-1/(1-x)\) is the coefficient of the first derivative after division by \(x(1-x)\).
Substitution in \(2Q-P'-P^2/2\) for the corresponding constant coefficient \(Q\) gives the same expression.
The series recursions give the two solutions \(H_-,x^qH_+\), with quotient \(x^qH_+/H_-\).
The Möbius change of their quotient fixes zero and commutes with the nontrivial root rotation, hence is scalar.
The beta exponents are admissible even at \(1/2-q=1/6\).
The unnormalized integrals diverge with bounded difference at \(1^-\), and the increasing real inverse tends to one by omission.
This fixes \(\phi(z)=zH_+(z^n)/(R H_-(z^n))\), with nonzero denominator off the cut by positive real part.
No numerical estimate requiring \(n\ge7\) enters.

For [v905 (6)](../../claims/Yin_C_G0345_v905.md#decay), multiplying a bounded analytic function of ray delay \(\eta\) by \(e^{cw}\), \(0<c<\eta\), leaves it bounded on the ray.
The quadrant damping has real exponent at most \(-\varepsilon |w|^{3/2}\cos(3\pi/8)\), so the maximum principle followed by removal of the damping gives boundedness on both quadrants.
Poisson reproduction from \(\Re w=d>0\) then bounds the product by \(e^{cd}\) times the original norm.
Sending \(d\downarrow0\) and \(c\uparrow\eta\) gives the exact constant.
In particular \(W\) in v911 is contractive on the entire half-plane.

At \(a_v=\phi(v)\) the linear coefficient in the centered map is \(d_v=v\phi'(v)/(1-|a_v|^2)\).
Dividing the quadratic coefficient by \(d_v\) gives \(v\phi''/(2\phi')+\bar a_v d_v=K(v)\).
The only quadratic contribution of order two is \(C^2\), since all nonconstant orders are at least one.
All remaining cross terms and the cubic remainder have order strictly above two, with a positive gap after shrinking \(\delta\).
After multiplication by \(e^w\) the subtracted terms have nonnegative delays, so the residual in (4) is bounded analytic on the full half-plane.
Its real-ray error therefore gives \(O(e^{-(1+\delta)\Re w})\) uniformly in height for this chart.
No averaging of a chart-dependent error over random centers is needed.

For (5) let \(A_T(\sigma)\) be the displayed average before taking its limit.
On the rectangle, integrating \(e^{\gamma w}W(w)\) gives
\[
 |e^{\gamma\sigma}A_T(\sigma)-e^{\gamma S}A_T(S)|
 \le (S-\sigma)\max(e^{\gamma\sigma},e^{\gamma S})/T .
\]
Equivalently this follows by integrating \(\partial_\sigma=-i\partial_y\) on the analytic integrand.
At fixed \(S\) each unmatched exponential contributes a factor \(\sin((\gamma-\tau)T)/((\gamma-\tau)T)\) for delay \(\tau\).
Hence the upper limit of the distance from \(e^{\gamma\sigma}A_T(\sigma)\) to \(w_\gamma\) is at most \(O(e^{-(1+\delta-\gamma)S})\).
This tends to zero even at \(\gamma=1\), proving existence without assuming convergence of the remainder average at fixed \(S\).
Negative frequencies vanish.

Testing multiplication between two arbitrary vectors in the span of \(1,e^{-i\alpha y}\) gives the limiting matrix in v911 since the Gram matrices tend to the identity.
The upper right entry tests \(-\alpha\), the lower left \(+\alpha\).
There is no need to separate harmonics by an integer spacing or pass to boundary values.
For every \(0<\alpha\le1\), write \(T\) for the limiting matrix after \(\sigma\downarrow0\).
Positivity of \(I-T^*T\) gives
\[
 |w_0|\le1,\qquad 0\le(1-|w_0|^2)^2-|w_\alpha|^2 .
\]
Since \(|d_v|=1/L(v)\), substituting \(\alpha=1\) and each \(\lambda-1\) proves both inequalities of (3) and the intervening bounds, including zero radius when \(|C|=L\).

Changing sheets postcomposes by a disk automorphism and leaves \(L\) unchanged.
The reflection \(z\mapsto1/\bar z\) lifts with scale \(1/|z|^2\) on the base, giving \(L(1/\bar z)=L(z)/|z|^2\).
Thus the radial derivative of \(\log L\) at unit radius is one.
Direct complex differentiation gives \(K=-v\partial_z\log L\), while \(v\partial_z=(\partial_r-i\partial_\theta)/2\) there.
Rotation equivariance and \(t=n\theta\bmod 2\pi\) give the sign and factor \(+in/2\) in (6).

### Projection and the order-five first terms

For each \(j\) in \(D\) and each fixed integer \(r\),
\[
 \mathbb E(\eta_j\overline{\eta_k}^{\,2}\bar x^r)
   =\lim_i\epsilon^r{\bf1}_{\{j-2k=rh\}}.
\]
On a common subsequence of the finite list each quotient \((j-2k)/h\) is either a fixed integer, nonintegral or an integer escaping every bounded set.
Only the first case survives, with phase \(\epsilon^m x^m\) for the fixed quotient \(m\), including negative \(m\).
Thus the finite integer Laurent polynomial in (7) represents the conditional expectation by character density.
Even \(j-2k=o(J)\) need not survive.
When \(C=\eta_k Q(x)\), multiplying inside the modulus by \(\overline{\eta_k}^2\) makes the center term exactly \(\mathcal K Q^2\) and preserves the radius.
On a compact regular arc test the inequality on any measurable subset against the conjugate unit direction of \(P+\mathcal K Q^2\), taking zero at its zeros.
This gives the integral bound for its modulus and hence (7) almost everywhere.
Haar support and continuity extend it to every regular point, including the later cube root.
This uses no conditional independence or integrability of \(K\) across the puncture.

For \(n=5\), duplication and the log-gamma series at shifts of modulus at most \(2/5\) give the positive odd series of v905.
The multipliers of \(\zeta(3),\zeta(5)\) are \(4/125,12/3125\).
The integral remainders after two terms give respective upper bounds \(5/4,67/64<21/20\), and \(2\zeta(j)/j\le1\) for \(j\ge7\) justifies the geometric majorant.
I evaluated the five rational log terms and the stated tail for each argument.
They enclose \(\log2,\log1.80,\log1.83\) respectively in
\((0.693146,0.693148),(0.587786,0.587787),(0.604315,0.604316)\).
The two comparison values for \(\log R\) are \(0.5904\) and a number in \((0.601182,0.601183)\), proving \(1.80<R<1.83\).

With the solutions in the stated order the Wronskian satisfies \(W'=-P W\) for the ODE coefficient above, with leading term \(q x^{q-1}\).
Differentiation of the ratio cancels \(q x^{q-1}\) against \(dx/dv\) on the corresponding branch, giving (9).
In [v905's positivity argument](../../claims/Yin_C_G0345_v905.md#coefficients) the increasing kernel argument and increasing weight ratio \(t^{2q}\) give \(\Im\psi>0\) by pairing the two integration variables.
Reality across \((-\infty,1)\) restricts the measure at finite boundary points to \([1,\infty)\).
The disk representation also allows a mass at infinity.
Subtracting the value at zero weights the finite-point measure by \(1+s^{-2}\) under \(s\mapsto1/s\), with the linear term giving the atom at zero.
The linear coefficients of \(H_+\) and \(H_-\) differ by \(5/48\), so the new mass is \(5/(48R)\).
For \(|x|=1,\ x\ne1\) the real part of \(x/(1-tx)\) is increasing in \(\Re x\) for \(t<1\) and constant for \(t=1\).
Its lower bound \(-1/(1+t)\) yields \(\Re\psi\ge43/(48R)\) and \(M<3666791/2635200<1.392\).

The beta mixture identity gives probability moments of \(st+(1-s)t'\in(0,1)\).
Termwise integration is valid on compact subdisks and the coefficient of \(t^l(t')^{j-l}\) follows from the beta arguments \(l+1/2,j-l+1/2\).
Hence \(a_j\) decreases to zero, with \(a_0=1,\ a_1=3/8,\ a_2=61/256\) by convolution.
The two difference series converge absolutely by telescoping and agree with the analytic boundary functions on the regular arcs.
The first vanishes at one, so \(L\to0\) there.
The first tail has absolute sum \(a_1\) from degree two, the second \(a_1+a_2\) from degree three with each term at most \(a_1\).
Parseval gives respective squared norm bounds \(49/32,127849/65536\).
Multiplying by \(1.392^2\) gives \(370881/125000<3\) and \(967689081/256000000<4\), exactly the required weights since \((1+x)(1-x)=1-x^2\).

The \(k\)-term ensures that \(\mathbb E|C|^2=\sum_{\rho_j=1}|h_j|^2\) is a positive integer.
A single term contradicts the small values of \(L\) on an arc of positive measure, so energy below three forces exactly two coefficients of modulus one.
If the second index is \(j>k\), the list \(k,j,k+h,j+h\) has four distinct entries unless \(j=k+h\).
The squared norm of \((1+x)C\) is four for distinct entries, six for reinforcement at an overlap and two for cancellation.
The strict bound forces cancellation, hence \(h_{k+h}=-\epsilon h_k\) and (11).
Any intervening original index would also have normalized order one.
For \(1<\lambda<2\), the squared radius is at most \(L^2-|C|^2\) by (3), with expectation strictly below one.
This excludes any occupied intermediate order by orthogonality and integrality.
It does not by itself exclude indices below \(2k\) with limiting order two.

### Full rational check at the cube root

The beta substitution interchanges the weights and gives the common factor \((1-x)^{-1/2}\) with \(y=x/(x-1)\).
Near \(\omega\) the principal branches agree, since \(1-x\) and \(1-sy\) have positive real parts there for \(0\le s\le1\) and their arguments add within \((-\pi,\pi)\).
Here \(y=1/2-i\sqrt3/6\), \(|y|^2=1/3\), and \(dy/dt=-ix/(x-1)^2=i/3\).
Cancellation of \(|1-x|\) in (9) holds along the arc before differentiation.
Thus (13) has the stated minus sign for both quantities, and the derivative of \(|G_\tau|^2\) is \((2/3)\Re(iG_\tau'\overline{G_\tau})\) at \(t_0\).

I evaluated both recurrences through every \(j=1,\ldots,12\) with exact rational pairs in Python 3.13.15.
I also checked each partial sum and derivative directly by expanding \(y^j\) binomially with \((i\sqrt3)^2=-3\) and substituting
\[
 p_j=\frac{\binom{2j}{j}^2 j!}{16^j\prod_{m=1}^j(m+\tau)}.
\]
All 30 floors in the six rows at degrees \(4,8,12\) agree, using floor toward negative infinity.
Using the full cells \([N,N+1]/10^6\) for each displayed floor \(N\) at degree twelve and \(1.732^2<3<1.733^2\), I obtained the following outward bounds.

| \(\tau\) | \(a^2+3b^2\) | \((2\sqrt3/3)(bc-ad)\) |
| --- | --- | --- |
| \(-1/5\) | \((1.408652,1.408656)\) | \((0.230814,0.230950)\) |
| \(1/5\) | \((1.255657,1.255660)\) | \((0.110361,0.110428)\) |

The cells have fixed signs and the second expression is affine in each variable separately, so endpoint comparisons suffice.
They also give \(|S_{12}|<1.2,\ |D_{12}|<0.7,\ p_{12}<0.051\).
The positive coefficients decrease since the denominator minus numerator in the ratio is \(j(1+\tau)-1/4>0\).
At \(r=0.58\) the majorant \(0.051r^{13}/(1-r)\) and its derivative are below \(0.00010207\) and \(0.00253073\), respectively.
With the looser errors \(e=0.00011,\ f=0.0026\), the changes in the two columns are bounded by
\[
 e(2.4+e)<0.00026402,\qquad
 (2/3)(0.7e+1.201f)<0.00213307.
\]
These verify the windows used in (13) even starting with v911's wider degree-twelve intervals.
All four endpoint expressions in its last display check by rational comparison, giving
\[
 1.83606<\mathcal L(t_0)<1.89451,\qquad
 0.34706<\mathcal L'(t_0)<0.36976 .
\]

With \(Q=c(1-x)\), division by \(\omega\) changes \(Q(\omega)^2\) to \(-3\).
The Laurent value \(P(\omega)/\omega\) belongs to \(\mathbb Z[\omega]\) since \(\omega^{-1}=\omega^2\).
Using just the coarser stated bounds, the radius is less than \(61/190<0.322\).
The center \(3\mathcal K\) has real part \(-3/2\) and imaginary part between \(51/38\) and \(95/61\), inside \((1.34,1.56)\).
A point \(m+l\omega\) on this vertical line must have odd \(l\).
The nearest possible ordinates below and above the interval are \(\sqrt3/2\) and \(3\sqrt3/2\), with gaps greater than \(0.4735\) and \(1.038\), respectively.
All other vertical lines have horizontal separation at least \(1/2\).
Thus the closed disk in (12) misses the entire lattice.
The finite checks establish the numerical inequalities, with the series errors and the preceding analytic argument supplying their application to every putative sequence.

### Scope, other arguments and source completeness

This is a distinct proof of the stationary exclusion.
It shares the covering, the stationary law, bounded prefixes and the fixed-multiple orthogonality calculation with earlier work.
It centers at the actual \(\phi(v)\) and compresses on two vertical frequencies within each chart.
The conditional projection concerns only a finite sum of phases.
It needs neither the interior boundedness argument for groups of projected derivatives in [v909](../../claims/Yin_C_G0345_v909.md#cosets) nor the ensuing full transfer of original coefficients.
The separate [v910 theorem](../../claims/Yin_C_G0345_v910.md#statement) implies the exclusion as a special case and also handles positive limiting ratios including one and \(|u|\ge2\).
For \(b/J\to0\) one has \(k/h\to\infty\), within its [late discrepancy](../../claims/Yin_C_G0345_v910.md#late) and [matrix tests](../../claims/Yin_C_G0345_v910.md#matrix).
Those tests, their certificates and v910's conclusion play no logical role in v911.
I compared the statements and methods without repeating the separate all-ratios review or its computations.

The [two-class hypotheses](../../claims/Yin_C_G0345_v906.md#statement) imply equality of the rotated measures by substitution, but (1) requires no such support.
The disk at fixed \(n=3,4\) gives a necessary condition only.
For comparison, in the [small-order examples](../../claims/Yin_C_G0345_v912.md#examples) the displayed order-three pair has \(u=-2\), and the order-four pair has \(H=-V(z^4)/U(z^4)=1-z^4+\cdots\), hence \(b/J=1/5\).
Neither tests the stationary hypothesis.
The proof gives no uniform assertion for varying \(n\), no all-ratios threshold on its own and no completion of the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

I verified that the first 272 lines of v909 and first 294 lines of v910 match the reviewed hashes in [R1510](Yin_R_G1510_v1.md#finding) and [R1511](Yin_R_G1511_v1.md#finding).
The inspected v904–v907 and G0147 v199 files match R1510's dependency hashes.
I compared [R1473](Yin_R_G1473_v1.md#finding) for the denominator, [R1503](Yin_R_G1503_v1.md#finding) for the fixed forms and centered formula, [R1504](Yin_R_G1504_v1.md#finding) for the covering, positivity and decay, [R1505](Yin_R_G1505_v1.md#finding) for the radial estimates and charts, and [R1508](Yin_R_G1508_v1.md#finding) for the smaller orders and joint limits.
The corrected KRS11 locator and the closed auxiliary disk are present.
At this endpoint the positive interior delay of v907 vanishes, and the proof uses the stationary lift instead.

I found no outstanding substantive source issue for the uses reviewed.
I accept the following established inputs at statement and applicability depth.

* [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) supplies the probability normalization and [Hay59 Part I §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) the centered formula with zero boundary weight.
  I used the source inspections in R1503–R1505 for CE11 §3, Theorems 3.1–3.2 with \(\Delta/(2\pi)=2dd^c\) on neighborhoods of the closed disks, and ABR01 1.15, 1.20–1.21, 3.4, 6.12, 6.15, 6.39, p. 123, 7.3 and 7.5 for the Poisson representations, Harnack, boundary recovery, Schwarz and shifted half-plane bounds.
  The same reports identify McMullen Theorems 2.1 and 4.39, Hat02 §1.3, Zal75 §5 and Ryzhik Theorem 8.30 for uniformization, lifting, normality and omission.
  Here the range includes infinity and the omitted finite set has at least three members.
* [Wal18 Proposition 7.2.4](../literature/Wal18/Yin_U001.md#wal18-u001) applies on the compact metric closure.
  I used R1508 and R1510's checks of Sha23 Theorem 6.31 for bounded analytic averages, Wal18 Theorem 1.2.2 and Proposition 5.3.1 for the Haar character basis, and Keh25 Theorem 3.51 and Lemmas 5.20, 5.24 and 5.27 for dominated limits, Bessel and Parseval.
  R1504–R1505's Nat26 5.5.1, 5.5.5, 5.7.3 and 5.8.2 apply since \(2q<1\).
  The Wronskian calculation agrees with [Abel's identity, Nat26 1.13.4–5](https://dlmf.nist.gov/1.13#E4) as checked in R1511, locally off zero and one.
  It requires no nonintegral exponent difference at one.
* I checked Nat26, NIST DLMF version 1.2.8 of 2026-09-15, online on 2026-12-12 UTC.
  [Euler's integral 5.12.1](https://dlmf.nist.gov/5.12#E1) applies to the positive beta arguments above.
  [15.2.1–2](https://dlmf.nist.gov/15.2#E1) and [15.6.1](https://dlmf.nist.gov/15.6#E1) give the factor \(\Gamma(c)\) between ordinary and normalized series and the integral with \(c=1+\tau>b=1/2+\tau>0\), \(|\arg(1-x)|<\pi\).
  The first equality of [15.8.1](https://dlmf.nist.gov/15.8#E1) has \(a=c-b=1/2\) and unchanged \(c\), precisely the transformation also derived locally.

I did not re-audit the original source proofs or perform proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v911 whole candidate](../../claims/Yin_C_G0345_v911.md) | Entire fixed text at the hash above, all statements, reasoning, constants and scope limits. |
| [Finding](#finding) | [v911 statement](../../claims/Yin_C_G0345_v911.md#statement) | Exact sequence (1), normalization, general necessary condition and order-five exclusion. |
| [Finding](#finding) | [v911 prefix](../../claims/Yin_C_G0345_v911.md#prefix) | Stationary phases, fixed coefficients, all normalized orders through two and the tail in (2). |
| [Finding](#finding) | [v911 disk](../../claims/Yin_C_G0345_v911.md#disk) | Entire proof of (3)–(6), including intervening orders, poles, signed frequencies, limits and the formula for the center. |
| [Finding](#finding) | [v911 projection](../../claims/Yin_C_G0345_v911.md#projection) | Conditional hypothesis on C, exact integral displacements, negative and escaping powers, and every regular point in (7). |
| [Finding](#finding) | [v911 weights](../../claims/Yin_C_G0345_v911.md#weights) | All constants, log series, Wronskian, positive measure, beta moments, Parseval and vanishing at one in the proof of (8)–(10). |
| [Finding](#finding) | [v911 first terms](../../claims/Yin_C_G0345_v911.md#first) | Original indices and both signs in (11), weighted collisions and strict intermediate-order exclusion. |
| [Finding](#finding) | [v911 lattice](../../claims/Yin_C_G0345_v911.md#lattice) | (12), rotation, exact lattice, radius, both coordinate separations and contradiction. |
| [Finding](#finding) | [v911 arithmetic](../../claims/Yin_C_G0345_v911.md#arithmetic) | Branches, normalization, derivative (13), both recurrences, every floor, interval, tail and final bound. |
| [Finding](#finding) | [v911 scope](../../claims/Yin_C_G0345_v911.md#scope) | Actual logical dependencies, comparison with the other proof and limits of the result. |
| [Finding](#finding) | [v909 statement](../../claims/Yin_C_G0345_v909.md#statement) | Stationary assumptions and first assertion for each fixed prefix range only. |
| [Finding](#finding) | [v909 law](../../claims/Yin_C_G0345_v909.md#law) | Phase law, omission, centered lift and bounds (2)–(4) for all fixed orders at least three. |
| [Finding](#finding) | [v909 prefix](../../claims/Yin_C_G0345_v909.md#prefix) | (6)–(8), integer recovery, Bessel bound, length and use at the first index past three times J. |
| [Finding](#finding) | [v907 setup](../../claims/Yin_C_G0345_v907.md#statement) | Smaller-order extension of the covering, positivity and decay, without the interior transfer conclusion. |
| [Finding](#finding) | [v907 joint laws](../../claims/Yin_C_G0345_v907.md#laws) | Compactness, invariance, orthogonality and cleared estimates as used at the stationary endpoint. |
| [Finding](#finding) | [v907 lift](../../claims/Yin_C_G0345_v907.md#lift) | Measurable continuation and averaging mechanism with a regular stationary center. |
| [Finding](#finding) | [v907 recovery](../../claims/Yin_C_G0345_v907.md#recovery) | Radial mean, boundary values, cutoff and auxiliary closed disk for one cleared denominator. |
| [Finding](#finding) | [v906 pencil](../../claims/Yin_C_G0345_v906.md#statement) | Rotation hypothesis (2), support implication and normalization. |
| [Finding](#finding) | [v906 models](../../claims/Yin_C_G0345_v906.md#models) | Monomial discrepancy in (3) and radial estimates (4) at fixed order at least three. |
| [Finding](#finding) | [v906 area](../../claims/Yin_C_G0345_v906.md#area) | (5)–(8), common factors, radial means, layer constants and absorption. |
| [Finding](#finding) | [v906 charts](../../claims/Yin_C_G0345_v906.md#charts) | Both losses, compact limits and regular arcs in (9)–(10) for zero limiting ratio. |
| [Finding](#finding) | [v905 parameters](../../claims/Yin_C_G0345_v905.md#test) | Meromorphic target and gamma ratio only. |
| [Finding](#finding) | [v905 covering](../../claims/Yin_C_G0345_v905.md#cover) | Normalization through (4), ODE, beta factors and positive log series for the smaller orders as well. |
| [Finding](#finding) | [v905 positivity](../../claims/Yin_C_G0345_v905.md#coefficients) | Upper half-plane property and Poisson representation applied directly to the quotient in v911. |
| [Finding](#finding) | [v905 delay](../../claims/Yin_C_G0345_v905.md#decay) | (6) with exact constant for the centered lift and bounded analytic residuals. |
| [Finding](#finding) | [v905 stationary maps](../../claims/Yin_C_G0345_v905.md#stationary) | Uniform Euclidean bounds near the center for the family of covers. |
| [Finding](#finding) | [v904 local mass](../../claims/Yin_C_G0345_v904.md#area) | Proof of (A) for three fixed forms in two coordinates only. |
| [Finding](#finding) | [v904 Jensen formula](../../claims/Yin_C_G0345_v904.md#height) | Centered subharmonic identity (6) only. |
| [Finding](#finding) | [G0147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization and contractions after dilation including common circle zeros. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic mean with probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen counts including multiplicity and zero boundary weight. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness of the joint laws on compact metric spaces. |
| [Finding](#finding) | [v909 groups](../../claims/Yin_C_G0345_v909.md#cosets) | Comparison only of the projection and analytic boundedness steps. |
| [Finding](#finding) | [v910 statement](../../claims/Yin_C_G0345_v910.md#statement) | Comparison only of the order-five conclusions and hypotheses. |
| [Finding](#finding) | [v910 late case](../../claims/Yin_C_G0345_v910.md#late) | Comparison only of the first terms and the stronger original-index prefix there. |
| [Finding](#finding) | [v910 tests](../../claims/Yin_C_G0345_v910.md#matrix) | Comparison only of the compression argument and its range. |
| [Finding](#finding) | [v912 examples](../../claims/Yin_C_G0345_v912.md#examples) | Comparison only of the leading term at three and ratio at four. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Comparison of domains only, without completion review. |
