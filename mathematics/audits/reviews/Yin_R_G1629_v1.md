---
author: Yin
---

# Independent whole-proof review of the signed cyclic coefficient volume

<a id="finding"></a>
## Finding on Yin_C_G0858_v22

**I recommend a proved assessment of the complete statement at the specified input.**
Both bounds in (1a) hold separately for every row, and (1), the absolute error and both specializations follow with the stated constants.
I found no unresolved mathematical premise or source issue affecting this conclusion.
This finding makes no adoption decision.

At 2026-12-13T04:08 UTC I completed this review for Sheng Yin of [C858 v22](../../claims/Yin_C_G0858_v22.md), lines 1–287, SHA-256 `B6D6F332F8ADCAFAFF5F0FDF003C51AF2497B9E1C93BF4292BFFDD026EF75881`.
I was a separate reviewing agent with no part in developing or repairing the proof and no proposer discussion.
I received the fixed candidate, the requested checks and the repository context.
I formed my findings from the mathematics, including the premises of the two-sheet identification and the relevant source statements, before opening prior review findings.
I then compared the applicable findings and checked additional references for the classical formulas.

### The cover and the differential

Write \(\omega=e^{2\pi i/b}\) and \(\alpha=1-1/b\).
Each factor has value \(|a|\) at zero, modulus one on the circle, a simple zero at \(a\) and a simple pole at \(1/\bar a\).
Inversion exchanges the last two roles.
Disjointness, distinctness and \(0<|a|<1\) prevent all cancellations, so the numerator and denominator both have degree \(r\).
The positive germ has \(w_0=\exp((M_--M_+)/b)\).
Multiplying it by \(\omega^i\) multiplies block \(j\) by \(\omega^{ij}\), preserving the Gram matrix.
These characters describe the dependence on the choice of germ, even when all blocks at the selected empty product are identical.

For \(r>0\), near a point of order \(\sigma=\pm1\) of \(B\) take a holomorphic \(b\)-th root \(d\) of the nonvanishing factor.
With \(t-a=s^b\) one has \(w=s^\sigma d(s^b)\).
Changing the root just rotates \(s\), and a positive circuit acts on \(w\) by \(\omega^\sigma\), transitive even for composite \(b\).
There is one point of index \(b\) above each branch value, with simple local coordinate \(w\) or \(1/w\).
This gives connectedness already inside the disk.
The remaining local sheets include \(b\) distinct lifts at each of zero and infinity.
These charts complete a finite cover of the compact sphere, unbranched on an annulus about the circle.
The factor identity under reciprocal conjugation extends across the exchanged zeros and poles in the stated charts.
Thus \(\kappa\) fixes every boundary lift and carries \(P_i\) to the infinity with \(w=\omega^i/\bar w_0\).
No connectedness of the boundary is needed.

In a refined sphere triangulation with the \(2r\) branch values as vertices only the vertex count loses lifts, exactly \(2r(b-1)\).
The consistently oriented faces have the same coefficient in any top cycle by cancellation on each common edge and connectedness.
Thus \(b_0=b_2=1\) and \(b_1=2-(2b-2r(b-1))=2(r-1)(b-1)\).
The orders of \(t^jw^\ell dt/A\) are
\[
  \ell+(b-1)-b=\ell-1,\qquad b-1-\ell,\qquad r-j-2
\]
at a zero, a pole and an infinity, respectively.
All are nonnegative in the indicated ranges.
On each ordinary finite fiber away from zero, Fourier separation in the sheet index forces each polynomial coefficient of a vanishing combination to vanish there, hence identically.
A holomorphic form with zero real periods has a global harmonic real primitive on \(X\).
Its constancy kills both components of the form by the Cauchy–Riemann equations.
The resulting injective real period map has equal source and target dimensions \(b_1\), including dimension zero for \(r=1\).

The extra scalar numerators in \(\eta\) cannot lower the finite branch orders, since \(t\) is a unit there.
At zero the \(t^r\) term vanishes, and at infinity \(A_r t^r/A(t)\to1\) while \(A(0)/A(t)\to0\).
At both ends the bracket is regular with value \(\sum_{\ell=0}^{b-1}\omega^{i\ell}=b\,\mathbf 1_{i=0}\).
Multiplying by the bracket value \(b\) leaves principal parts \(-dt/t\) at \(P\) and \(+du/u\) at \(\kappa P\) in \(u=1/t\), with residues \(-1,+1\), respectively.
The other apparent poles are removable.

Choosing a holomorphic correction with the opposite real periods removes the real parts on a basis represented away from the poles.
Filling the punctures attaches two disks, so the only further generators needed are their boundary loops, whose integrals are \(\pm2\pi i\).
The real primitive is therefore single-valued.
Its singular terms \(-\log|t|\) and \(+\log|u|\) cancel in the reflected sum, leaving a harmonic constant on \(X\).
Subtracting half that constant gives zero on every border.
The minimum principle outside a shrinking disk and strong minimum principle give strict interior positivity off the pole.
The maximum principle on a removable difference gives uniqueness and hence the deck translates.

There is one simple zero of \(t\) at each \(P_i\).
Subtracting all the translated Green functions from \(-\log|t|\) gives a harmonic function with zero boundary data, hence zero.
This gives regular term \(-C_b\) at \(P\), with \(C_b>0\) for \(r>0\).
At either sign of ramification, \(\phi_a\circ t\) instead has one zero of order \(b\) and no pole on the bordered surface.
Its negative log modulus divided by \(b\) has unit pole and zero boundary values.
In particular the sum of the values at \(P\) over \(\mathcal A_\pm\) is \(M_\pm/b\).

### The trace and both row estimates

Near its pole a weight \(e^{2mG}\) contributes \(|s|^{-2m}\) times the squared modulus of a nonvanishing analytic function, for integer \(m\).
Thus the order checks below suffice across the exceptional points without a global conjugate.
At a branch point group the series of the resulting holomorphic representative by powers modulo \(b\).
For \(x=t-a\) the trace is \(b\sum_{\ell=0}^{b-1}|x|^{2\ell/b}|f_\ell(x)|^2\) by summing over \(s,\omega s,\ldots,\omega^{b-1}s\).
Its limiting value \(b|f_0(0)|^2\) counts multiplicity and satisfies the centered submean inequality from the constant class alone.
Elsewhere local sheets give the inequality directly.
For a continuous trace these local inequalities imply comparison with the harmonic extension of its boundary values by the maximum principle.
In particular its boundary mean bounds the trace at zero, which dominates the single nonnegative contribution at \(P\).
On each boundary fiber either common sign of the exponents gives the orthogonal characters \(\omega^{\pm ij}\) times unit phases.
The sum over the fiber gives a factor \(b\), and probability arclength then gives exactly the squared coefficient norm for each polynomial or Laurent polynomial.

Put \(a_{j,m}=[t^m]w^j\) in the chosen germ, zero for negative \(m\).
Row \(k\) has entries \(a_{j,k-n}\) for \(0\le n<N\).
The block \(j=0\) gives independent rows, and the Gram determinant is the product of squared successive distances.
The common kernel of the earlier functionals is the orthogonal complement of their adjoint vectors, so the restricted norm is \(r_k\).
Membership in that kernel means exactly that the first \(k\) coefficients of \(f=\sum_jp_j w^j\) vanish at \(P\).
The factor \(e^{2kG(p,P)}\) cancels against that vanishing, and the only possible poles of \(f\) are at negative branches, of order at most \(b-1\).
The displayed weight in lines 210–214 thus gives
\[
 |[t^k]f|^2 e^{-2kC_b-2\alpha M_-}
 \le b\sum_j\|p_j\|_2^2\le b .
\]
This proves the upper estimate even if the order exceeds \(k\).

For the distance from below,
\[
 [t^{-n}]Q_j=a_{j,k-n}+\sum_{\ell<k}c_\ell a_{j,\ell-n}.
\]
These are exactly the entries of the row combination, including column zero, with no tail at \(n>k\).
The infimum uses arbitrary complex coefficients, so the row formulation introduces no conjugation of the Taylor coefficients.
Write \(H w^j=Q_j+tR_j\) with \(R_j\) holomorphic at zero in the chosen germ.
Near \(P_i\) the ratio of the two analytic roots is constantly \(\omega^i\), since its \(b\)-th power is one and both roots are units.
Consequently
\[
 V_0=b\,\mathbf 1_{i=0}H-t\sum_j R_j(\omega^i w)^{-j}
\]
there, with \(w\) on the right denoting the chosen germ.
Retaining the constant term gives a zero at every other lift, allowing division by one local parameter at each.
At \(P\) the leading coefficient is \(b\) even for \(k=0\).
Away from this fiber only the positive branches can give a pole, of order at most \(b-1\), since the Laurent polynomials are regular there and the powers of \(w\) are now inverted.

At \(P\), the three exponential factors in lines 251–253 contribute respectively \(|t|^{2k}e^{2kC_b+o(1)}\), \(e^{2C_b+o(1)}\) and \(e^{-2\alpha M_++o(1)}\).
At the other lifts and the positive branches the orders just checked cancel all singularities.
The trace estimate yields
\[
 b^2e^{2(k+1)C_b-2\alpha M_+}\le b\sum_j\|Q_j\|_2^2
\]
for each choice of the \(c_\ell\).
Taking the infimum and square root leaves \(\sqrt b\) on the lower side of (1a).
In particular no lower bound for a single chosen minor is used.

Summing \(k\) and \(k+1\) gives \(N(N-1)/2\) and \(N(N+1)/2\).
After removing the common terms, the lower endpoint is \(NC_b-N\alpha M_+\) and the upper endpoint is \(N\alpha M_-\).
Since \(C_b\ge0\), even \(N\alpha\max(M_+,M_-)\) bounds the absolute error.
For \(N=1\) the exact squared distance is \(\sum_{j=0}^{b-1} w_0^{2j}\), and both arguments apply with no earlier rows.
For \(r=0\), the Gram matrix is \(bI_N\) and both endpoints are attained.
All calculations are finite for each input, with no separation, period conditioning or growth restriction on \(r,b,N\).

As a further sign check, exchanging the two sets identifies the covers by \(w\mapsto1/w\) over the same \(t\), preserving \(P\) and \(C_b\) and permuting the other lifts.
The new block row is the reversed old block row multiplied on the left by \(T_N(w^{-(b-1)})\).
Its log volume changes by \(-N(b-1)\log w_0=N\alpha(M_+-M_-)\) by triangularity.
This shifts both endpoints exactly as required.

### The two specializations

For \(r=1\) the rotation \(t=e^{i\theta}T\) for branch value \(e^{i\theta}a\), \(a=e^{-h}\), gives \(\phi_{e^{i\theta}a}(t)=\phi_a(T)\) without a phase at zero.
It preserves the modulus of the pole coordinate.
Taking \(u=w\) or \(1/w\) according to sign gives \(u^b=\phi_a(T)\).
Since \(\phi_a\) is a disk involution, \(u\) parametrizes the disk including the branch, and \(P\) corresponds to \(u_0=e^{-h/b}\).
The disk Green function has regular term \(\log(1-u_0^2)\) in \(u-u_0\), since the disk automorphism with zero at \(u_0\) has derivative of modulus \(1/(1-u_0^2)\) there.
Differentiating \(T=(a-u^b)/(1-au^b)\) gives \(|T'(u_0)|=b u_0^{b-1}/(1-a^2)\).
Adding \(\log|T'(u_0)|\) to the regular term therefore gives
\[
 -C_b=\log\frac{b u_0^{b-1}(1-u_0^2)}{1-a^2}
     =\log\frac{b\sinh(h/b)}{\sinh h}.
\]
The even smooth extension of \(g(x)=\log(\sinh x/x)\) has \(g(0)=0\), \(g''(0)=1/3\).
For \(0<h\le1\) the fourth-order remainder in \(g(h)-g(h/b)\) is bounded by \(h^4\max_{[0,1]}|g^{(4)}|/12\).
The quadratic coefficient lies in \([1/8,1/6)\) and tends to \(1/6\).

The last sentence of v22 concerns transferring the full lower bound to the two blocks \(I,T_N(w)\).
Indeed, with one negative branch and \(N=1\), the bound \(\sqrt b\,e^{C_b}\) grows as \(b^{-1/2}e^{(1-1/b)h}\) for fixed \(b\) as \(h\to\infty\).
The two-block volume is \(\sqrt{1+e^{2h/b}}\), strictly smaller for large \(h\) if \(b>2\).
This leaves estimates by other arguments open.

For \(b=2\), \(v=B_-w\) has square \(B_+B_-\) and \(v(0)=e^{-(M_++M_-)/2}\).
At a negative branch the orders add to \(2-1=1\), so \(v\) and \(1/w=B_-/v\) are both local coordinates.
Away from the negative branches \(B_-\) is a unit.
Thus this is a bordered isomorphism preserving \(t\) and the distinguished lift, and the regular term \(c\) of v21 equals \(-C_2\).
Only the Green constant is transferred by this substitution.
The coefficient blocks for \(v\) and \(w\) need not coincide.

### Dependency check for \(L(F)=-2c\)

I checked [v21, (1)](../../claims/Yin_C_G0858_v21.md#green-constant) through the comparison in line 265.
The all-positive square of the germ agrees factor by factor since \(\phi_{1/\beta}(t)=|\beta|^{-1}(1-\beta t)/(1-t/\bar\beta)\).
The construction above at \(b=2\) supplies the required Green functions and their sum.
In v21's coordinates \(dt/Y\) is regular at finite branches.
The numerator \(Y+Y(P_\pm)\) selects just \(P_\pm\) over zero for the residue \(+1\) of \(\eta_{P_\pm}\), and the leading \(dt/(2t)\) gives \(-1/2\) at each infinity.
For \(\eta_{\kappa P_\pm}\), substituting \(Y/t^r\to\pm A\) and \(dt/t=-du/u\) gives \(+1/2\) at the designated infinity and \(-1/2\) at the other.
Their difference \(\eta_{\kappa P_\pm}-\eta_{P_\pm}\) thus has residues \(-1,+1\) at just the chosen pair.
The deck involution exchanges the two lifts, so \(G(P_-,P_+)=G(P_+,P_-)\).

For the energy input in [C855 v7, (5)](../../claims/Yin_C_G0855_v7.md#energy) the kernel is \(\log(1/|z-u|)\).
The expected log Vandermonde of \(m\) independent samples gives \(I(\nu)\ge-\log D_m\) with exponent \(2/[m(m-1)]\) in \(D_m\).
For a maximizing tuple the empirical energy capped from above at \(A>0\) is at most \(A/m-(1-1/m)\log D_m\).
Weak convergence along a subsequence on the compact set applies to each continuous capped kernel on the product.
Increasing \(A\) after shifting by a lower bound proves minimum energy \(V=-\log\operatorname{cap}H\).
All sets used here contain the disk and support finite-energy area probabilities.

First variation gives mutual energy at least \(V\) against every finite-energy trial on \(H\).
Applying this to normalized restrictions of the minimizer gives equality almost everywhere for its own measure.
Lower semicontinuity then bounds the potential above by \(V\) on the support.
For \(z\) tending to a support point and \(y\) nearest to \(z\) on the support, the ratio \(|y-u|/|z-u|\le2\) bounds the upper error near that point by \(\log 2\) times the local mass.
This tends to zero by atomlessness, and away from the point the log ratio tends uniformly to zero.
The maximum principle off the support gives the bound everywhere, hence mutual equality.
Reversing the kernel gives a global **lower** bound of log capacity and equality on integration against the trials.
The kernel's one-sided bound on compact products gives absolute integrability in these finite mutual integrals.
For [C855 v6, AC4](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence), compactness gives convergence of maximizing products at fixed \(m\) on nested compact sets.
Omitting one node at a time counts each pair \(m-1\) times among the \(m\)-subtuples of \(m+1\) nodes, proving \(D_{m+1}\le D_m\).
The decreasing limit of capacities is bounded by every \(D_m\) of the intersection, hence equals its capacity by monotonicity.
Both applications below require only nesting and compactness.

The odd difference \(U=G(\cdot,P_+)-G(\cdot,P_-)\) has constant term \(2c\) at \(P_+\) and vanishes at each ramification point.
Its absolute value descends to a continuous \(g\) in the \(z=1/t\) plane after extension by zero on the disk.
It is harmonic where positive and equals \(\log|z|+2c+O(1/|z|)\) at infinity with harmonic remainder.
The positive lift off its compact zero set \(K\) chooses a square root.
Each denominator point \(1/\bar\beta\) has index equal to that at zero on every exterior curve.
Thus the square root gives precisely the corrected even winding of [C855 v9](../../claims/Yin_C_G0855_v9.md#statement), including odd cardinality.
Conversely that winding makes continuation independent of path on any admissible unbounded component by integrating half the logarithmic derivative.

A bounded superlevel component contradicts the maximum principle, and the exterior of a large circle belongs to the superlevel domain.
The isolated critical points there permit positive regular levels \(s\downarrow0\) with compact smooth level curves.
At such a level the outer flux is \(2\pi\) in the limit, making \(|\nabla g|\,|dz|/(2\pi)\) a probability.
In Green's second identity with \(\log|z-a|\) for \(a\) inside \(K_s=\{g\le s\}\), the outer term tends to \(2\pi(2c-s)\) and the inner term has positive log-distance sign.
The level probability hence has potential \(s-2c\) on the interior.
Smooth compact curves give disk mass \(O_s(h)\) at radius \(h\), so integrating this bound against \(dh/h\) gives continuity across the level and finite energy.
The mutual integral gives \(\log\operatorname{cap}K_s=s-2c\), whence \(\log\operatorname{cap}K=-2c\).

For every competitor, thickening preserves the exterior winding restriction by inclusion.
The reversed equilibrium potential minus \(l_\epsilon\) is nonnegative, upper semicontinuous and subharmonic, with zero mean on interior disks, hence zero inside.
At a boundary point the tangent interior disk occupies at least a quarter of every sufficiently small centered disk by inclusion of a disk of half the radius.
A positive boundary value \(d\) would give \(d\le3(d+o(1))/4\).
This gives continuity there and vanishing in bounded holes.
The same regular-level argument applies on the exterior.
At fixed \(\epsilon,s>0\) the two signed lifts defining \(V\) are disjoint, vanish on their level boundaries and avoid the border and branches.

On the two deleted circles the normal points towards the poles.
Writing \(T=\log(1/\eta)\), the positive-sheet values are \(T+2c+O(\eta)\) and \(T-l_\epsilon-s+O(\eta)\), with derivatives \(1/\eta+O(1)\).
Both signs reverse on the other sheet.
The mixed integral puts the derivative on \(U\), so \(V\) kills all level boundary terms.
The three integrals in v21 thus have respective main terms \(4\pi(T+2c)\), \(4\pi(T-l_\epsilon-s)\) and \(4\pi(T-l_\epsilon-s)\), with errors tending to zero.
Nonnegativity for \(U-V\) yields \(2c+l_\epsilon+s\ge0\).
Letting \(s\) and then \(\epsilon\) decrease to zero proves the lower bound for arbitrary competitors.
Together with \(K\) this gives \(L(F_+\cup F_-)=-2c=2C_2\).
For the empty union the unit disk has capacity one and both sides vanish.

### Source completeness and limits

I checked the following sources at statement, normalization and applicability depth, including the indicated calculations.
I did not conduct whole-proof audits of the external works.

- I accept [Hat02, author electronic edition](../literature/Hat02/readme.md#edition), Theorem 2.27 on p. 128 and the coefficient extension on p. 153, for computing real homology with the finite lifted triangulation.
  The mapping-torus example is unrelated.
  The vertex count is the special case of Riemann–Hurwitz in [Henry Wilton, *Riemann Surfaces*, Michaelmas 2020, Theorem 11.9 and proof sketch, pp. 55–56](https://www.dpmms.cam.ac.uk/~hjrw2/RS%20lectures.pdf#page=55) for a nonconstant degree \(b\) map of compact surfaces with \(2r\) points of multiplicity \(b\).
  This identifies the formula derived in v22.
- [SS23](https://link.springer.com/article/10.1007/s10013-023-00636-0), before Definition 2.4 and at Definition 2.13 and the following existence remark, matches the analytic borders, compact closure, unit negative logarithm and zero boundary limits.
  Harmonicity away from the pole is explicitly required and proved in v22, although the two listed conditions of Definition 2.13 omit it.
  The opposite singularities on the compact double also agree with Definition 2.14 up to additive normalization.
- [Sta75, §1, pp. 558–559](https://msp.org/pjm/1975/59-2/pjm-v59-n2-p26-s.pdf#page=3) describes the inverse continuation character method under Widom's condition.
  The comparison in the proof of Lemma 3 on p. 560 would give pole coefficient \(1/b\) for the average over \(b\) distinct lifts, incompatible with the coefficient one of \(-\log|t|\) for \(b>1\).
  V22 uses the sum by uniqueness.
  Neither that comparison nor a multiplier theorem, the moving-pole argument or Brouwer's theorem from v21 enters the estimates.
- [Dim19, arXiv v1, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) and [Saf10, arXiv v1, pp. 172–174](../../literature/pdf/Saf10--arxiv-v1.pdf#page=8), Lemma 1.7, Definition 1.8, Theorems 1.9 and 1.12 and Example 1.10, confirm the compact capacity convention, disk value and Frostman signs.
  The equilibrium proof above uses no pointwise equality on an irregular compact set.
  Saf10, Theorem 2.2, Definition 2.3 and the potential calculation on pp. 179–180 agree with the local maximum and mean inequalities, and Theorem 3.1 and Definition 3.4 on pp. 183–184 match the level and exterior tests.
  For Green's identities I checked the planar formula in [Sha23, 14 May 2023, p. 47](../../literature/pdf/Sha23.pdf#page=47).
  In oriented charts the differential of \(u(-v_y\,dx+v_x\,dy)\) gives \((\nabla u\cdot\nabla v+u\Delta v)\,dx\wedge dy\).
  The boundary form gives \(u\partial_n v\,ds\), invariant under conformal coordinate changes.
  Localizing to disks and boundary half-disks with smooth cutoffs summing to one cancels the cutoff derivatives and gives the identities on each smooth piece used above.

After reaching my initial conclusions I compared [R1619](Yin_R_G1619_v1.md#finding) and its [source notes](Yin_R_G1619_v1.md#source-completeness-and-limits-of-reliance) with the [v21 decision](../../claims/Yin_C_G0858_v21.md#decision-green-capacity-and-rows).
The SHA-256 of lines 1–386 of v21 agrees with R1619's fixed input and its independent bindings cover the Green and capacity passages used here.
I also compared the relevant findings and bindings in [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole), [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole), [R1530](Yin_R_G1530_v1.md#finding) and [R1540](Yin_R_G1540_v1.md#finding) for the normalization, expectation, compact continuity, equilibrium and winding definition respectively.
They agree at these scopes.
No determinant estimate from v21, arithmetic restriction or later version is a premise.

This is a mathematical review of v22 alone.
It covers distinct simple signed data and the stated coefficient metric, with no assertion for repeated divisors, a prescribed minor, a uniform positive quadratic rate independent of the exterior data or [completion of G0001](../../tasks/Yin_T_G0001_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C858 v22 statement](../../claims/Yin_C_G0858_v22.md#statement) | All definitions and conclusions, lines 1–69, both signs, all integers \(b\ge2,\ N\ge1\), (1), absolute error, empty case and both specializations. |
| [Finding](#finding) | [Signed cover](../../claims/Yin_C_G0858_v22.md#cover) | Factors, chosen germ, lifts, ramification, Green convention and \(C_b\). |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0858_v22.md#volume) | Monomial metric, all character blocks, Gram determinant and both error endpoints. |
| [Finding](#finding) | [Relation to v21](../../claims/Yin_C_G0858_v22.md#origin) | Mathematical comparison, Fourier cancellation and source roles only. |
| [Finding](#finding) | [Green construction](../../claims/Yin_C_G0858_v22.md#green) | Entire compact construction, topology, differential orders, real periods, residues, reflection, positivity, uniqueness and both Green identities. |
| [Finding](#finding) | [Sheet sum](../../claims/Yin_C_G0858_v22.md#mean) | Local representatives, multiplicity, submean comparison and boundary orthogonality for either sign. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0858_v22.md#rows) | Complete derivation of (1a) and (1), restricted norm, upper estimate, distance, product and all endpoint cases. |
| [Finding](#finding) | [Dual rows](../../claims/Yin_C_G0858_v22.md#dual) | Every row combination, retained zero power, all lifts and branch orders, lower estimate, infimum and summation. |
| [Finding](#finding) | [Specializations](../../claims/Yin_C_G0858_v22.md#specializations) | Signed two-sheet change, v21 interface, one-branch disk formula and uniform expansion, two-block limitation. |
| [Finding](#finding) | [C858 v21 statement](../../claims/Yin_C_G0858_v21.md#statement) | Disk problem, (1) and empty convention only. |
| [Finding](#finding) | [Exterior germ](../../claims/Yin_C_G0858_v21.md#exterior-germ) | Match of the normalized factors and positive lift. |
| [Finding](#finding) | [Coefficient convention](../../claims/Yin_C_G0858_v21.md#coefficient-volume) | Truncation, metric and two-block row volume. |
| [Finding](#finding) | [Green constant](../../claims/Yin_C_G0858_v21.md#green-constant) | Sign of the regular term and both equalities in (1). |
| [Finding](#finding) | [Double cover](../../claims/Yin_C_G0858_v21.md#existence) | Green functions at the two lifts of zero, their construction, symmetry and (3). |
| [Finding](#finding) | [Capacity](../../claims/Yin_C_G0858_v21.md#capacity) | Odd difference, admissible zero set and identification of the infimum. |
| [Finding](#finding) | [Levels](../../claims/Yin_C_G0858_v21.md#levels) | Flux, potential, finite energy and decreasing levels in (4). |
| [Finding](#finding) | [Competitors](../../claims/Yin_C_G0858_v21.md#comparison) | Arbitrary compact sets, thickenings, signed lifts, Dirichlet comparison and limits. |
| [Finding](#finding) | [Character comparison](../../claims/Yin_C_G0858_v21.md#characters) | Green exponential and continuation convention for comparison only. |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_G0858_v21.md#rows) | Row extremum and upper trace method only. |
| [Finding](#finding) | [C855 v9](../../claims/Yin_C_G0855_v9.md#statement) | Corrected exterior winding and disk infimum on distinct labels. |
| [Finding](#finding) | [C855 v7](../../claims/Yin_C_G0855_v7.md#energy) | Equilibrium argument through (5), sign reversal and finite mutual energies. |
| [Finding](#finding) | [C855 v7 sources](../../claims/Yin_C_G0855_v7.md#sources) | Saf10 at the specified capacity and equilibrium interfaces. |
| [Finding](#finding) | [C855 v6](../../claims/Yin_C_G0855_v6.md#continuity-for-this-decreasing-compact-sequence) | AC4 and the ensuing capacity limit for nested compacts. |
| [Finding](#finding) | [C855 v4](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Vandermonde expectation for finite-energy probabilities. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Compact capacity equal to transfinite diameter. |
| [Finding](#finding) | [Hat02 edition](../literature/Hat02/readme.md#edition) | Edition for Theorem 2.27 and real coefficients, pp. 128 and 153. |
