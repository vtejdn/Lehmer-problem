---
author: Yin
---

# Independent review of the height estimates and the full window of powers

<a id="finding"></a>
## Whole proof of C0858 v16

At 2026-12-12T22:07 UTC I completed this mathematical review for Yin, the human record author, of [C0858 v16](../../claims/Yin_C_G0858_v16.md#statement), lines 1–374, SHA-256 `78114A2CCA4759DE12F3934B13EF43E5ACB2CE5158CA7403D6AAC8988CA058C9`.
I was the Codex reviewer in a separate context and took no part in development or repair.
I received the fixed input and the review assignment without proposer discussion, defense or an earlier verdict on this candidate.
I examined the statements, proofs, necessary source evidence and dependency arguments and formed my findings before opening prior project review findings.
Some dependency texts contain their own status or provenance references.

**I recommend a proved assessment of (1), (2), (4), (11) and the accompanying assertions at their stated scopes.**
I found no blocking mathematical defect or unresolved source premise.
In particular the converse in (11) recovers one simultaneous partial pairing even if every powered pairing changes.
The estimates concern heights on varying Jacobians and use determinant limits taken separately on each input.
This finding makes no adoption and gives no completion judgment for [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or the [unrestricted Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract).

### The powered inputs and the single theta divisor

The degree is even and at least two, since odd reciprocal degree forces a root at \(-1\), excluded here by irreducibility and \(\mu>0\).
The conjugates are units and inversion permutes them.
For every positive \(j\), their \(j\)-th powers form a simple orbit of size \(d\), still stable under inversion, with product one.
Thus the constant-one reversal \(P_j\) is the monic integral minimum and has measure \(j\mu\) in the logarithmic convention.
Two different positive indices cannot share even one root, since that would identify minima of different measures.
The input \(P_e\) satisfies the original hypothesis for every subsequent power since the combined index is a positive integer.
In particular \(F_e=F_1^{[e]}\) has distinct labels, is nonempty, and has total and largest logarithmic radii \(6e\mu\) and \(4e\rho\).
The corresponding full product has \(2d\) simple roots, including the interior and any neutral conjugates.
Reversal preserves it, so the branch locations in \(z=1/x\) are precisely the powers used in (13).

I checked [C0858 v9](../../claims/Yin_C_G0858_v9.md#statement) with \(A=P_{2e}, B=P_{4e}\), and the branch \(f=y/B\) with \(f(0)=1\) at \(Q_+\).
The dyadic congruence \(B\equiv A\bmod4\) holds on this full input.
Indeed the coefficient map for squaring sends a polynomial \(U(x)\) to the polynomial in \(x^2\) given by \(U(x)U(-x)\).
Each new coefficient is a signed square plus twice an integral expression in the old coefficients, so the first iteration preserves residues modulo two and the next comparison gains another factor two.
Consequently \(\sqrt{AB}\) and \(f=\sqrt{AB}/B\) have integral series by the scaled binomial expansion and \(B(0)=1\).
Simple branching excludes rationality, also over \(\mathbb Q_p\).
For \(a_i=[x^i]f\) the leading determinant of index \(m-1\) for \((f-1)/x\) is exactly \(\Delta_m=\det(a_{i+j+1})_{0\le i,j<m}\).
The field criterion gives infinitely many nonzero indices.

For \(p\nmid2\operatorname{disc}(AB)\) the two charts of the finite flat cover give a smooth pointed curve with integral geometric fibres, also over the good discrete valuation ring.
The direct images for the structure sheaf and for \(\mathcal O(D_B)\) are respectively \(\mathcal O\oplus\mathcal O(-d)\) and \(\mathcal O^{\oplus2}\), the latter with basis \(1,y/B\) since \(y/B=A/y\) near \(D_B\).
Thus \(g=d-1\) and \(L_0=\mathcal O(D_B-H)\) has degree \(g-1\) and no sections, including after good reduction.
The divisors of \(B,x,dx/y\) in characteristic zero give
\[
  2D_B-dH,\qquad Q_++Q_--H,\qquad (d-2)H
\]
respectively.
Hence \(L_0^{\otimes2}\) is canonical, duality makes the translate symmetric, and the effective locus is a translate of the reduced irreducible ample \(W_{g-1}\), a point when \(g=1\).
In particular zero avoids it, with no restriction on \(Z_e\).

The jet map on \(\deg U,\deg V<m\) sends \((U,V)\) to \(U+fV\bmod x^{2m}\).
Expansion along the \(U\) columns and reversal of the others give the sign \((-1)^{m(m-1)/2}\) times \(\Delta_m\).
Its kernel is the space of sections of \(L_0+mZ_e\) by the divisor of \(x\), also modulo each good \(p^s\).
For the fixed restriction in v9 the twist by \((g+1)Q_+\) gives degree \(2g\), vanishing \(H^1\) and rank \(g+1\) on both sides.
The two affine charts give flat Čech terms with finite cokernel, zero by the fibre calculation, and a finite flat kernel commuting with base change.
A twist from the parameter base cancels in the determinant.

The multiplicity test uses \(E=D_B-P_0\) for one branch in \(D_B\).
Only the constant section survives removal of \(P_0\), and its zero divisor in \(\mathcal O(E)\) is the reduced divisor \(E\) of degree \(g\ge1\).
Moving a point of \(E\) to first order in the family \(\mathcal O(E-U)\) prevents lifting its nonzero kernel section even after scalar adjustment.
Corank one then gives a nonzero first derivative of the determinant, forcing coefficient one on the irreducible support.
Nonvanishing at the special origin excludes a vertical component.
At \(mZ_e\) the dimension of each kernel's image under reduction from depth \(s\) to depth one counts exactly the Smith exponents at least \(s\), regardless of the two matrix sizes.
Hence the intersection valuation is \(v_p(\Delta_m)\) when \(\Delta_m\ne0\).

The abelian scheme at a good prime has connected special fibre and is the Néron model.
With the common duplication function scaled to one at zero, \(\lambda_v(0)=0\), fixing the intersection constant there.
Over \(\mathbb Q\) the weights are \(1\) at infinity and \(\log p\) at \(p\) for \(|p|_p=\exp(-1)\).
The good sum is therefore \(m^2h_e\) less the finitely many omitted local terms at that same index.
At each fixed place the off-divisor orbit for torsion is finite.
Otherwise the multiples are distinct and the ample approximation theorem bounds the local term above by \(\epsilon m^2 h_e\) eventually for every \(\epsilon>0\), while effectivity bounds it below.
This uses de Jong–Müller Theorem 4.1 on the multiples themselves, so the starting-point restriction of Theorem 4.2 causes no gap.
The good sum divided by \(m^2\) tends to \(h_e\) through all nonzero indices, with one copy of theta and no genus factor.

### The two determinant comparisons in (12)

I checked the passage from [v10](../../claims/Yin_C_G0858_v10.md#statement) and [v11](../../claims/Yin_C_G0858_v11.md#statement) to (12) on that same sequence.
In v10 the differential defining the odd harmonic function has residues \(-1,+1\) at \(Q_+,Q_-\).
The real periods of the \(g\) holomorphic terms can be prescribed since their real period map has dimension \(2g\) on both sides and zero kernel by constancy of a harmonic primitive on the compact surface.
Every branch is on the zero set and the positive sheet gives the exterior continuation.
The projected absolute value has expansion \(\log|z|+c+o(1)\).
Its Riesz measure of mass one has log-distance potential equal to that function minus \(c\), so the constant log capacity is \(-c\).

With excess \(k=d\) in v10, the line bundle of degree \(g-1+2k\) has \(2k\) independent sections by Riemann–Roch.
The adjacent evaluations have a common kernel in the meromorphic realization.
Their contractions of the exterior vectors differ by a factor \(\pm2\) from the two constant terms \(1,-1\).
The dual evaluation norms are comparable to \(\exp(-mc)\) and \(\exp(mc)\) respectively.
Indeed the normalized local sections have subsequential limits with unit transition phases and remain independent by determinant maximization.
Common vanishing at a marked point would leave \(2k\) independent meromorphic quotients with pole bound of degree \(g-2+2k\), allowing only \(2k-1\) by Riemann–Roch.
Inside fixed pole neighborhoods the maximum principle bounds each norm by a fixed multiple of its restriction to the outside, where the ratio of the two weights is bounded above and below.
This gives uniform equivalence on the common kernel, and contraction changes the top norm by the dual norm up to a dimension constant.
Thus the norm ratio has exponential factor \(\exp(-(2m+1)c)\), giving \(-cm^2+O_{P_e}(m+1)\) in the logarithm.
The two infinity jet blocks have determinant factor of modulus \(2^k\) and their metric constants cancel.
Returning all phases to one along a subsequence makes the limiting restriction invertible since \(H^0(L_0)=0\).
This gives the lower limsup for the very same minor.
For any admissible compact cut, the first \(2m\) Taylor rows for \(1,f\) leave the shifted Hankel matrix, with two Vandermonde factors giving coefficient one after division by \(m^2\).
Filling and decreasing polygonal approximation preserve the bound even for disconnected cuts.
This identifies the limsup with the attained minimum \(C_e\).

At a fixed prime, rigidification at \(\infty_+\) away from \(Q_\pm\) identifies the consecutive kernels by translation by \(Z_e\).
In frames on clopen pieces of the compact group the two fibre valuation increments are locally constant and periodic along the orbit, since one sufficiently close return to zero preserves both functions everywhere.
Write \(\bar u_\pm\) for the corresponding period averages.
With generators \(x^m,x^{-m}\) at \(Q_+,Q_-\), the transported contractions compare the next minus valuation with the current plus valuation.
Their difference contributes \(m(\bar u_+-\bar u_-)+O_{P_e,p}(1)\) to the change of determinant valuation, including the bounded cost of two.
Summation gives \(\gamma_p=(\bar u_+-\bar u_-)/2\) as quadratic coefficient without division by a square minor.
Restriction to \(kH\) leaves \(D_B+(k-1)H-kH=D_B-H\) as the fixed part of the kernel divisor, so the same multiplicity test applies.
A local equation contributes \(\lambda_p(mZ_e)+O_{P_e,p}(1)\), and transport of the entire jet determinant costs \(O_{P_e,p}(m+1)\) by bounded increments, including the fixed \(2^k\) change.
The fixed-place limit above gives convergence to \(\gamma_p\) after division by \(m^2\) on the nonzero indices.

Write \(n=2d,\ D_*=|\operatorname{disc}(AB)|,\ D_p=v_p(D_*)\).
The relevant [v5 bound](../../claims/Yin_C_G0858_v5.md#scalar) is the square **liminf** at a fixed prime.
All \(n\) roots are local units and the residues \(c_i\) of \(2f'/f\) are \(\pm1\).
On disjoint smaller disks the logarithmic derivative defect has a nonzero odd Laurent coefficient \(2k_i-c_i\) of order \(-1\), also at \(p=2\), where \(k_i\) is the local zero count minus pole count of the rational approximant.
Averaging the truncated distance valuations uses diagonal nearest valuations at most the corresponding row sums of off-diagonal valuations.
Thus uniform weights give energy at most \(2D_p/n^2\), and minimizing weights have constant potential on their support.
The ultrametric inequality at a closest support site bounds the average increment from each polynomial root by that energy.
For a primitive relation in \(r+1\) columns the two polynomial degrees sum to at most \(2r\).
With \(h\ge r+n\) rows the defect degree is at most \(2r+n-1<h+r\), so the tested precision controls the whole defect.
The span of the last \(m-r\) Smith input directions meets the first \(r+1\) coordinate directions nontrivially by dimension.
Scaling a vector in this intersection to be primitive gives the bound \(4rD_p/n^2+O_{P_e,p}(\log(2r+2))\) for the \((r+1)\)-st Smith valuation.
Summing for \(0\le r<m\) gives quadratic coefficient \(2D_p/n^2\) in the upper bound for the valuation of the rectangular gcd \(G_m\).

The step back to the square uses [v4 (4)](../../claims/Yin_C_G0858_v4.md#hankel).
At each depth \(s\) the approximation rank \(r_s\) bounds the number of rectangular Smith valuations below that depth.
Thus \(\sum_{s\ge1}(m-r_s)_+\le v_p(G_m)\).
At a finite rank \(k=r_s\), the first \(k\) shifts generate the shift module and its first \(k\) coordinates detect each element by the monic recurrence.
This gives equality for the square valuation budget at each attained rank.
If all ranks are finite they are unbounded by nonrationality, and the budget divided by \(m^2\) has its minimum between successive ranks at an endpoint.
If a first infinite rank occurs at depth \(s>1\), the nonrational residual modulo \(p\) after applying the previous annihilator twice and dividing by \(p^{s-1}\) gives arbitrarily large nonsingular residual blocks.
The cross terms have depth at least \(s-1\) and the old inverse costs at most \(s-2\), so the correction vanishes modulo \(p^s\).
At \(s=1\) use the field criterion directly.
This proves
\[
 \liminf_m\frac{v_p(\Delta_m)}{m^2}
 =\liminf_m\frac{\sum_{s\ge1}(m-r_s)_+}{m^2}
 \le\limsup_m\frac{v_p(G_m)}{m^2}\le\frac{2D_p}{n^2}.
\]
Divisibility by the gcd alone would give a lower bound for the valuation of a chosen minor.

Integrality gives \(\gamma_p\ge0\), and assigning infinite valuation to zero minors makes this liminf the limit just obtained on nonzero indices.
Only the finite set of primes dividing \(2D_*\) remains after the good sum.
Consequently
\[
  0\le C_e-h_e=\sum_{p\mid2D_*}\gamma_p\log p
  \le \frac{2\log D_*}{n^2}
  \le \frac{2\log n}{n}+\frac{24e\mu}{n}
  =\frac{\log(2d)+12e\mu}{d}.
\]
Here Hadamard on the full Vandermonde gives \(\log D_*\le n\log n+2(n-1)6e\mu\).
Neither an infinite prime sum of individual limits nor an existential strict discrepancy is needed.

For the other estimates I checked [C0855 v2, SC1–SC7 and SC9–SC15](../../claims/Yin_C_G0855_v2.md#argument) in the unrotated case.
A disk of radius \(\exp(-t)\) with one slit of logarithmic length \(v\) has capacity \(\exp(-t)\cosh^2(v/2)\) by the Joukowski interval of scaled length \(4\cosh^2(v/2)\).
The common disk permits addition of the log increments by the Green comparison on the common exterior, including infinity as an interior point after cancellation of the poles.
For \(t=0\) the inverse quotient is admissible on this exterior, and \(2\log\cosh u\le u^2\) gives \(C_e\le(1+4)e^2E_2\).
For (14) use the original integral nonrational product radical \(\sqrt{P_2P_4}\).
Its infinitely many nonzero integer minors force the slit upper bound to be nonnegative for each \(t\), with all contracting and neutral endpoints included when outside the smaller disk.
Pairing opposite logarithms yields \(0\le -t+dt^2/2+10E_2\).
At \(t=1/d\) this gives \(E_2\ge1/(20d)\).
Summing \((\log^+|\alpha|)^2\le\rho\log^+|\alpha|\) gives
\[
 (20d)^{-1}\le E_2\le\rho\mu\le\mu^2,\qquad
 1/\rho\le20d\mu,\qquad d\ge1/(20\mu^2).
\]
No convergence constant from a determinant argument occurs in these inequalities.

### Branch separation and adjoining the disk

For any compact cut the closed dyadic square neighborhoods decrease to it.
Each filling, its boundary and the original square union have the same capacity by the polynomial maximum principle in each Vandermonde coordinate.
All branch points lie in the filling.
A component containing just one would have an exterior polygonal boundary chain of odd total monodromy, obtained by covering that component alone by a sufficiently fine grid.
The filled polygonal components are path connected, including at vertex contacts.
From **any** chosen branch a path therefore reaches another.
Orthogonal projection covers an interval of length at least \(s_*\), and lifting the arcsine probability cannot increase reciprocal-distance log energy.
This gives capacity at least \(s_*/4\).
For every fixed tuple size compactness gives convergence of the maxima to those on the intersection of the decreasing square unions.
Taking their infimum proves decreasing continuity of capacity.
This proves the extension of [C0858 v13](../../claims/Yin_C_G0858_v13.md#arch) used in (13).
The disk of radius \(\exp R_e\) supplies the other side by exterior continuation.
The [fixed-input slope](../../claims/Yin_C_G0858_v13.md#statement) assumes two multiplicatively independent quotients in every matching of all \(2d\) branches.
Neither that assumption nor a uniform version of its common-divisor estimate enters (13).

For [DC5](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) the nearest-neighbor graph has indegree at most six by angular separation, degree at most seven after forgetting orientations, and a greedy coloring with at most thirteen matchings.
An edge occurs at most twice.
For a monic squarefree integral polynomial of degree \(n\) and log measure \(u\), replacing one row for each matched short edge by a divided difference and using the integer discriminant bounds each matching loss by \(n\log n+2nu\).
Thus the total is at most \(26n\log n+52nu\), including ties.

In [C0855 v8](../../claims/Yin_C_G0855_v8.md#trial) use \(n=2d,\ u=6e\mu\).
For the average \(\nu\) of the path measures on the approximating graphs, the radii \(\min(1,s_i)/(8n)\) use each nearest distance \(s_i\).
The self-energies contribute at most \((\log(32n)+26\log n+52u)/n\).
The ordered root cross sum before smoothing is \(-\log D_*\le0\), and the smoothing adds at most \(1/(2n)\) after averaging.
Twice the positive log moment adds at most \(2u/n+1/(4n)\).
The signed trial \(\nu+\omega-\lambda\), where \(\omega\) is the equilibrium after adjoining the disk and \(\lambda\) is normalized arclength, therefore bounds the log capacity increment by
\[
 \frac{\log(32n)+26\log n+54u+3/4}{n}.
\]
Indeed the subtracted charge is the positive circle sweep, and the positive terms are carried by the graph.
The same estimates pass through filling and decreasing approximation after adjoining the disk.
For a cut containing the disk, every interior or neutral root has the index at zero and the total degree is even.
Thus the exterior winding test with that index subtracted from each term is exactly the square-root condition.
Taking infima gives the \(L_e-C_e\) bound in (12).
Adding the preceding \(C_e-h_e\) loss gives \(26+2=28\), \(54\cdot6+24=348\) and the unchanged \(3/4\) over \(2d\), exactly \(E_d(e\mu)\).

### Uniform estimates in (1) and (2)

Choose a largest \(\beta_i\) in the original two orbits.
Every other ratio \(\xi=\beta_j/\beta_i\) satisfies \(0<|\xi|\le1\) and \(\xi^e\ne1\) for every positive \(e\).
The field generated by the two original conjugates has degree at most \(d^2\), so \(D=[\mathbb Q(\xi):\mathbb Q]\le d^2\).
In a common field the positive log of a product is subadditive at each place.
Inversion permutes the original orbit, so \(h_{\rm abs}(\xi)\le(4+4)\mu/d\), with no extra field factor.

I checked [Wüstholz, §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5) against [Wus02 U001](../literature/Wus02/Yin_U001.md#logarithmic-form).
The field for the two logarithms is \(\mathbb Q(\xi)\).
Choose \(u\) nearest to \(e\arg(\xi)/(2\pi)\), so the linear form is \(e\log\xi-2u\log(-1)\) with principal determinations.
The arguments exclude zero and one, and the theorem permits \(-1\) and a zero coefficient.
With \(u\) as in v16 the coefficients \(e,-2u\) have absolute values at most \(e+1\le2e\).
The exponential of the form is \(\xi^e\ne1\).
The constant and modified height bounds are
\[
 18\cdot3!\cdot2^3(32D)^4\log(4D),\qquad
 h'(L)\le\max(\log(2e),1/D),\qquad
 h'(\xi)\le8\mu/d+\pi/D,\qquad h'(-1)=\pi/D .
\]
The coefficient gcd can only decrease the height.
The absolute value of the real part of \(\log\xi\) is at most \(D h_{\rm abs}(\xi)\) by using the inverse as well.
Inside \(|1-\xi^e|<1/2\) the chosen imaginary part in \([-\pi,\pi]\) gives the principal logarithm with modulus at most twice the distance.
Ties on the negative axis are in the complementary case, where a loss \(\log2\) suffices.
This covers arbitrarily slow radial contraction as well as equality of radii.

Put \(\ell=\log(2d)\) and assume \(0<\mu\le1\) for both ranges.
The loss is \(O((d^5\mu+d^4)\ell\log(2e))\) since \(D^3/d\le d^5\) and \(D^2\le d^4\).
It is a maximum over partners, with no sum over \(d\).
Using \(s_*=\exp(R_e)\min_{j\ne i}|1-(\beta_j/\beta_i)^e|\), (12)–(14) give the nonnegative relative deficit bounded up to an absolute factor by
\[
 (d^6\mu^2+d^5\mu)\ell\,\frac{\log(2e)}e
    +\frac{\mu\ell}{e}+\mu^2 .
\]
At \(Y=d^6\ell^2>2\), \(\log(2Y)=O(\ell)\), and \(\log(2e)/e\) decreases thereafter.
The first two terms are \(O(\mu^2+\mu/d)\), with \(\mu/d\le20\mu^3\le20\mu^2\) even at the smallest allowed measures.
This proves (1) with no upper cutoff.

For \(X=d\ell^2/\rho\) and \(e\in[X,2X]\), the \(P_2\) ratios and those from fourth powers with original log radius at most \(\rho/2\) have distance from one after powering at least \(1-\exp(-2d\ell^2)>1/2\).
The remaining partners are among at most \(2\mu/\rho\) original roots, counting the chosen one in this allowance.
DC5 for \(P_4\) uses \(n=d,\ u=4\mu\).
Every pair distance dominates the nearest distance at its first endpoint, giving \(|1-\xi|\ge\delta_*=\exp(-26d\log d-208d\mu-4\rho)\) after division by \(|\beta_i|\).

For distinct primes \(e,f\) in the interval choose \(1\le u<f\) with \(ue\equiv1\bmod f\), and \(v=(ue-1)/f\) satisfies \(0\le v<e\).
If both powered distances to one were below \(\delta_*/(8X)\) for this ratio, telescoping with \(|\xi|\le1\) and \(u+v<4X\) would give
\[
 |\xi|^{vf}|1-\xi|\le (u+v)\delta_*/(8X)\le\delta_*/2,\qquad
 |\xi|^{vf}\ge1-v\delta_*/(8X)\ge3/4 .
\]
This contradicts \(|1-\xi|\ge\delta_*>0\) and uses no division by a small power.
Each partner therefore excludes at most one prime, giving at most \(2\mu/\rho\) in total.
Equality at the threshold is harmless.
Off the union of exceptions (13) costs \(\log(32X)-\log\delta_*\).
Since \(d\ell^2\le X\le20d^2\ell^2\), the cost is \(O(d\ell)\) uniformly for \(0<\mu\le1\).
Dividing by \(R_e\ge4d\ell^2\) and adding \(\ell/(4de\rho)+3\mu/(d\rho)\le1/(4d^2\ell)+60\mu^2\) proves (2).

[Kedlaya, spring 2007, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) permits \(N=1,\ a=1,\ A=2,\ \epsilon=1\).
Subtraction at \(2X,X\) gives \(X/\log X+O(X/\log^2 X)\), allowing one extra endpoint.
Thus the proportion is \(O(\mu\log X/(\rho X))=O(\mu/(d\ell))\), since \(X\to\infty\) uniformly as \(d\to\infty\).
No numerical prime threshold is inferred.
By (14) both relative errors tend to zero in the specified ranges when \(\mu\to0\).

### The geometric input C0855 v9

I checked [C0855 v9](../../claims/Yin_C_G0855_v9.md#statement) directly through line 285, SHA-256 `5CC43EE64ED6D23FA4E0484A6DB937B2303E4A2DBA570D211DF52DC9C7D279F1`, for the power inequality and both pairing bounds used here.
I formed this assessment without relying on any decision or concurrent review of that candidate.

For a compact \(H\supset D\), write \(l=\log\operatorname{cap}H\) and use the reciprocal-distance logarithm for ordinary energy.
The sign in the v7 signed trial follows from positivity of zero-mass energy and \(U^\omega\le-l\) everywhere, with equality in integration against finite-energy probabilities carried by \(H\).
In particular the negative charge of a trial can be off the smaller compact set in the v8 comparison.
The zero-mass sign follows by integrating the positive Gaussian forms after canceling the constant, with truncations dominated by the absolute log kernel.
The equilibrium potential is constant in the open disk by the area test and super-mean inequality, so circular averages give zero mass there.
Its nonconstant interior harmonic moments vanish.
The Poisson sweep of the exterior part \(\sigma\) therefore satisfies \(\omega|_D+\beta\sigma=\lambda\) by the circle Fourier coefficients.
The potential of a point minus its sweep is \(G(z,w)-\log|w|\), with \(G=0\) on the disk.

For a finite positive exterior \(\tau\) first separated from the circle, the trial \(\lambda+\tau-\beta\tau\) has mass one and energy \(I_G(\tau)-2M(\tau)\).
For finite Green energy the logarithmic integrals here are absolute by separation and the bounded swept density.
Removing the separation by monotone convergence of the two nonnegative integrals gives the upper bound in v9 (5).
Infinite Green energy cannot increase the supremum.
For \(\sigma\), domination by \(\omega\) and \(\beta\sigma\le\lambda\) ensure absolute integrability also at contact.
Hence \(M(\sigma)=l=I(\omega-\lambda)=I_G(\sigma)\).
This gives equality in (5) and \(M(\tau)^2\le l I_G(\tau)\) by scaling, including zero energy by taking arbitrary positive multiples.

For the angular comparison take \(a,b\) to be the positive log radii, \(2v\) the angle difference and \(X=\sin^2v,\ Y=\sin^2(kv)\) as in [v9 (6)](../../claims/Yin_C_G0855_v9.md#kernel).
Factoring \(\exp(2ku)-1\), squaring moduli and normalizing at zero gives all \(k-1\) reciprocal factors of \(q\), including repeated ones.
Thus \(q'\le0,\ q''\ge0,\ q'(0)=-(k^2-1)/3\).
For \(X>0\) the derivative test for \(B\) is hardest at zero since the derivative of \(q-(t+X)q'\) is \(-(t+X)q''\).
For \(Y>0\) it reduces to
\[
  k^2\csc^2(kv)-\csc^2v\ge(k^2-1)/3 .
\]
Subtracting a nearest multiple of \(\pi/k\) from \(v\) leaves \(Y\) unchanged and cannot increase \(X\).
At the reduced argument the left side is the sum of the \(k-1\) shifted cosecant squares by two log derivatives of the sine product.
The sum is even and convex on the reduced interval, with the indicated value at zero by expansion.
The product identity also agrees with [DLMF (4.21.35)](https://dlmf.nist.gov/4.21.E35) as identified in [R1540](Yin_R_G1540_v1.md#finding).
For \(Y=0\) the derivative numerator is \(X\).

With \(f(u)=\log(\sinh(ku)/(k\sinh u))\) extended evenly through zero, the log ratio of the two \(B\) values contributes nonnegatively to the kernel difference.
For \(X=0\) it is absent.
When \(a=b\) and \(Y>0\), \(B(0)=Y/(k^2X)\) is positive and tends to one as \(v\to0\).
At an actual powered collision the left kernel is infinite, so no subtraction of infinities is needed.
The remaining difference \(f((a+b)/2)-f((a-b)/2)\) is separately concave since \(f''\) is even and decreasing on the positive half-line.
Indeed the test for \(f'''<0\) uses the decrease of \(u^3\cosh u/\sinh^3u\), for which the required difference has derivative \(4\sinh u(u\cosh u-\sinh u)>0\) and value zero at zero.
The two chords from the axes to radius \(R\) give \(ab f(R)/R^2\).
This handles all integers \(k\ge2\) and every \(R>0\).
The positive coefficient \(A_k(R)\) has expansion \((k^2-1)/6+O_k(R^2)\).

To apply this with a radius bound only on the labels, fill dyadic neighborhoods of an admissible compact set.
Each component away from the disk has even label count by the winding test applied to its fine exterior grid boundary.
Projection to the closed disk of radius \(\exp R\) is distance nonincreasing and fixes all labels and \(D\).
Each component image remains connected under this projection and then powering, so indices on it are constant and parity survives merging or repeated labels.
The capacity before powering has not increased under projection.
For \(H\) the projected compact set and \(l'\) the log capacity of its power image, lift the latter equilibrium probability to \(H\) by finite atomic approximation and compactness.
Its exterior restriction \(\tau\) maps onto precisely the exterior part, whence
\[
 M(\tau)=l'/k,\qquad
 I_G(\tau)+A_k(R)(l'/k)^2\le l'.
\]
Combining with the scaled inequality gives \(l'(1+A_k(R)l(H))\le k^2l(H)\) for \(l'>0\), also valid for \(l'=0\).
Continuity from above, monotonicity of the right-hand comparison function and infimization prove v9 (3).

For v9 (10), set \(s=\min(1,\delta)/4\) when \(\delta>0\), and write \(B\) for the total log radius bound there.
If every component away from the disk vertex in the distance-\(s\) graph were even, processing spanning trees from the leaves would pair unmatched siblings within \(2s\) or one remaining child with its parent.
The disk root absorbs all its unmatched children at cost at most \(s\).
This contradicts \(2s<\delta\), including when labels repeat.
For an odd component with location set \(U\), the distance to \(U\) on any filling covers \([0,s/2]\).
A missing level gives a missing interval, hence a regular boundary of a union of equal disks surrounding just those labels and missing the filling, contradicting parity.
Lift the interval arcsine law on the part with distance at most \(s/2\).
Its log moment is at least \(\log(1+s/2)\ge s/4\), and its Green energy is at most \(\log(8(1+(\exp B+1)^2)/s)\) by the distance contraction.
Thus \(c_B=1/256,\ C_B=32(1+(\exp B+1)^2)\) suffice for the lower bound.

In the opposite direction the segments of a minimizing partial pairing and the disk are admissible.
For \(\delta=0\) only finitely many isolated points can be added, of zero equilibrium mass.
For \(0<\delta\le1/4\) the contribution to \(M(\sigma)\) within radius \(1+\sqrt\delta\) is at most \(\sqrt\delta\).
On one assigned outer segment the numerator of the Green ratio is at least \(2\sqrt\delta\) and the denominator at most \(\delta\).
If \(w_j\) are the disjointly assigned masses, positivity of the cross terms gives \(\sum w_j^2\le 2l/\log(1/\delta)\).
The segment maxima of log radius sum to at most \(B\), so
\[
 l\le\sqrt\delta+B\sqrt{2l/\log(1/\delta)}
 \le\sqrt\delta+l/2+B^2/\log(1/\delta).
\]
These estimates are independent of label count and separation.

### Divisibility, the deficit and the Salem comparison

Use \(R=R_e>0\) in (3) of v9 and \(F_{ke}=F_e^{[k]}\).
Since the nonempty list has distinct exterior locations, every partial pairing has positive maximum charge and there are only finitely many pairings.
Thus \(\delta_e>0\), and v9 (10) with \(B=6e\mu\) gives \(L_e>0\) even if \(h_e=0\).
By (12), \(h_{ke}\le L_{ke}\) and \(L_e\le h_e+E_d(e\mu)\).
The function \(x/(1+Ax)\) for \(A=A_k(R_e)>0\) has derivative in \((0,1]\) on \(x\ge0\), proving (4).
Taking reciprocals at the level of \(L\) gives
\[
 \frac{R_{ke}^2}{L_{ke}}-\frac{R_e^2}{L_e}
 \ge R_e^2 A
 =\log\frac{\sinh(kR_e)}{kR_e}-\log\frac{\sinh R_e}{R_e}.
\]
This is the asserted monotonicity for divisibility, with equality for the identity step.

The derivative bound also yields
\[
 k^2 h_e-h_{ke}\ge k^2\left(\frac{A h_e^2}{1+A h_e}-E_d(e\mu)\right).
\]
For fixed \(k\), \(R_e\to0\) forces \(h_e\to0\) by (12)–(13).
With \(h_e>0\) and \(E_d(e\mu)=o(h_e^2)\), division by \(h_e^2\) gives a lower limit at least \(k^2(k^2-1)/6\).

For [C0858 v12 (3)](../../claims/Yin_C_G0858_v12.md#statement) the unique largest Salem conjugate ensures full power degrees by Galois transitivity.
The exterior points give the positive ray interval with endpoints \(\exp(2t),\exp(4t)\) for \(t=e\mu\).
I checked the [v7 expansion](../../claims/Yin_C_G0855_v7.md#expansion) with modulus \(1/2\).
In the scaled variable \(v\) the gap weight is proportional to \(1/\sqrt{v(4-v)(16-v)}\) on \((0,4)\).
Its mean \(q=16(1-\mathbf E(1/2)/\mathbf K(1/2))\) lies in \((2,4)\).
The divided differences give the common weight \(1-t^2(v+10)/12+O(t^4)\) uniformly up to the endpoints and the gap mean in the original coordinate is \(2+t^2q+t^4q^2/12+O(t^6)\).
The outer arcsine weight has mass \(\pi\) and mean ten, giving \(c=(10-q)/2\) and fourth coefficient \(-(10-q)^2/24=-c^2/6\).

For \(t\to0\) also \(\mu\to0\) and \(d\to\infty\).
[Dobrowolski, Theorem 1 and the first sentence on p. 392](../../literature/pdf/Dob79--published.pdf#page=1) for the original nontorsion algebraic integer gives \(\mu\ge(\log\log d/\log d)^3/2400\) for \(d\ge55\) by \(\log(1+x)\ge x/2\) on \([0,1]\).
Thus \(E_d(kt)/t^6\ll_k(\log d)^{19}/d=o(1)\) for \(t\le1\), even for growing \(e\).
At \(t,kt\) the quadratic terms cancel and the difference is \(c^2k^2(k^2-1)t^4/6+O_k(t^6)\), as claimed.
Here \(h_e^2\sim c^2t^4\), verifying the comparison hypotheses in this specialization.

Quadraticity gives \(k^2h_e\) at \(kZ_e\) on the Jacobian of \(X_e\), whereas \(h_{ke}\) uses the powered branch data.
In [D19, CZ1 and CZ3](../../drafts/Yin_D_G0019.md#characteristic-zero-power-interface), lines 171–219 and 256–286 of the inspected draft, the sign pairs \((s,t)\) map to \(st\).
The two square classes are independent because a coincidence after a sign change would give a powered collision on squaring.
The quotient by simultaneous sign reversal followed by \(X\mapsto X^2\) has degree four.
The coefficients of each individual sign sum to zero over each product sign, and the pushforward uses residue degree one.
The ramification factor two is on pullback.
Inverting the normalized germ leaves the characters unchanged.
Only this comparison is used, with no transfer of canonical heights by those maps.

### One pairing from the whole window

If \(e\mu\le B\), use \(6B\) for the v9 budget and \(0\le L_e-h_e\le E_d(B)=O_B(\log(2d)/d)\).
For any fixed positive lower bound on \(\delta_e\), the lower estimate of v9 (10) gives a positive lower bound on \(L_e\).
Its upper estimate tends to zero with \(\delta_e\).
This proves the first equivalence for arbitrary choices of \(e\) on changing inputs as \(d\to\infty\), without assuming \(\mu\to0\) in this assertion.

Now take \(\mu\to0\) and fixed \(0<a<b\).
For a minimizing pairing at exponent one, factor \(z^e-w^e\) to bound every powered distance by \(e\exp(4(e-1)\rho)|z-w|\).
The same bound with a point on the circle controls each singleton.
Since \(\rho\le\mu\), the maximum charge for \(1\le e\le b/\mu\) is at most \(b\exp(4b)\delta_1/\mu\).
If \(\delta_1=o(\mu)\), the upper estimate with budget \(6b\) proves the vanishing maximum of heights, hence the vanishing mean.

Conversely, on a subsequence with mean tending to zero and \(\delta_1\ge c_0\mu>0\), put \(T=1/\mu\).
There are \((b-a)T+O(1)\) integers in the window, which is eventually nonempty.
The mean of \(L_e\) is \(o(1)\) by the **uniform additive** error above and (14).
Discarding those above the square root of that mean removes \(o(T)\) integers by nonnegativity.
A zero mean would require no removal.
On the retained set v9 (10) gives a single bound \(\eta_T\to0\) for \(\delta_e\).
Use a minimizing partial pairing at each such exponent.

For fixed \(0<\epsilon<\min(1,c_0/3)\) the labels of \(F_1\) at log radius at least \(\epsilon\mu/2\) number at most \(12/\epsilon\).
Their number can be fixed along a subsequence and they can be numbered anew on each input.
At every retained exponent, a label of log radius at least \(\epsilon\mu\) has disk distance at least \(\exp(a\epsilon)-1\).
Its radius exceeds that of any omitted powered point by a factor at least \(\exp(a\epsilon/2)\), giving an absolute separation at least \(\exp(a\epsilon/2)-1\).
Thus all such labels must be paired within the list for all sufficiently late inputs.
If there are no such labels the singleton bound below already contradicts the choice of subsequence.

Use all ordered pairs of distinct listed labels, whether paired often, rarely or never.
A paired ratio \(\xi\) satisfies \(|\xi^e-1|\le\eta_T\) since the denominator has modulus above one.
For \(\eta_T<1/2\), the principal logarithm has modulus at most \(2\eta_T\).
For an argument \(\theta_T\) of \(\xi\) in turns the real and imaginary parts give (15) directly,
\[
 |\log|\xi||\le \frac{2\eta_T}{e}\le\frac{2\eta_T}{aT},\qquad
 \|e\theta_T\|_{\mathbb R/\mathbb Z}\le \eta_T/\pi\le2\eta_T .
\]
Take a common subsequence of bounded lifts \(\theta_T\) with limits \(\theta\) and, for rational limits, limits of \(T|\theta_T-\theta|\) in the extended nonnegative line.
The least common multiple \(Q\) of the rational denominators is then fixed, however large, with \(Q=1\) if there are none.

* For irrational \(\theta\) and each fixed integer \(J\ge2\), eventually the first \(J-1\) positive multiples of \(\theta_T\) stay more than \(4\eta_T\) from integers.
  Two angular hits in any block of \(J\) consecutive integers would violate this by subtraction.
  The count on the whole window is at most \((b-a)T/J+O(1)\) eventually for each \(J\).
  Sending \(J\) to infinity after taking the upper limit gives \(o(T)\), also on the progression.
* For rational \(\theta\) restrict to \(e\equiv1\bmod Q\).
  Then \(e\theta\equiv\theta\bmod1\).
  If \(\gamma_T=\theta_T-\theta\) satisfies \(T|\gamma_T|\to0\), the deviation is uniformly \(o(1)\), excluding every nonintegral limit.
  This includes exact rational phases.
* For either a positive finite scaled limit or an infinite one, \(T|\gamma_T|\) stays bounded below.
  There are \(O_{a,b}(1+T|\gamma_T|)\) nearest integers to test for \(\theta+e\gamma_T\) on the full interval.
  Each gives at most \(1+4\eta_T/|\gamma_T|\) integers \(e\), regardless of the sign of the drift.
  Dividing the product by \(T\) gives
  \[
   O_{a,b}\big(T^{-1}+|\gamma_T|+\eta_T/(T|\gamma_T|)+\eta_T\big)=o(1).
  \]
  This includes near resonances with drift of order \(1/T\), even at a window endpoint.

The finite union of these exceptions and the discarded indices still costs \(o(T)\).
The progression supplies \((b-a)T/Q+O(1)\) choices, so **one** retained exponent works simultaneously for the whole list on each sufficiently late input.
At that exponent every pair in the chosen pairing involving a label of original log radius at least \(\epsilon\mu\) has integer limiting phase with \(T|\gamma_T|\to0\).
Together with \(|\log|\xi||\le2\eta_T/(aT)\) this gives \(\xi=1+o(1/T)\) uniformly over those pairs.
The original radii are bounded by \(\exp(4\mu)\), so pulling these disjoint pairs back costs \(o(\mu)\).
Every remaining singleton costs at most \(\exp(\epsilon\mu)-1\le2\epsilon\mu<c_0\mu\) eventually.
This contradicts the assumed bottleneck, proving (11).
The argument fixes \(\epsilon\) before selecting the subsequence and never requires a bound on \(Q\) uniform in \(\epsilon\).
The conclusion \(\delta_1=o(\mu)\) is independent of \(a,b\), hence gives the vanishing maximum for every fixed positive upper endpoint.
No conclusion for an arbitrary sparse sample or an interval of shrinking relative length follows from this count.

### Limiting lists and arithmetic scope

For each \(N\ge0\), \(U_N\) has total log radius \(4(1-2^{-(N+1)})\log r\), and the labelled union \(V_N\) has three times that sum.
The two top squares coincide at \(-r^2\).
Every subsequent square coincides with the preceding original of its sign.
The indicated disjoint pairs leave exactly the two bottom originals, of charge \(r^{2^{-N}}-1\).
For \(ir\) in \(U_N\), the disk, the other top label and all lower levels are at distance at least \(r-\sqrt r>0\).
The two conclusions for \(L\) follow from v9 (10) with a fixed budget.
In the infinite union every exterior location has even multiplicity and compact subsets of the open exterior meet only finitely many levels.
This is a statement of local cancellation, requiring no infinite-list version of the capacity theorem.

Avoiding the countable rational span of previous positive log radii is possible in every prescribed open perturbation interval.
Independence excludes equalities among any two of the new logs and their doubles, also after a common positive integer scaling.
The derivative bounds for the radius and its square on logs at most \(\log r+1\) change any charge by \(O_r(2^{-2N})\).
The total perturbation of the log budget is \(O((N+1)2^{-2N})\).
Consequently both limiting conclusions persist.
The two lists test the difference between pairing the combined orbits and pairing just one, without asserting arithmetic realizability, conjugation invariance of the perturbation or a shrinking integral example.

For fixed \(b\), (14) gives \(e\le b\sqrt{20d}\) if \(e\mu\le b\).
Both \(d^6\log^2(2d)\) and \(X\ge d\log^2(2d)\) eventually exceed this bound in the small-measure range.
At all powers,
\[
  0\le\frac{h_e}{4e\rho}\le\frac{5eE_2}{4\rho}\le\frac54 e\mu .
\]
Thus vanishing relative height for \(e\mu\to0\) is consistent with (1)–(2).
Neither those estimates nor the additive allowance assert a relative asymptotic throughout the intervening range.

In [C0910 v6](../../claims/Yin_C_G0910_v6.md#range) a negative valuation in the trace polynomial gives a genuine denominator at \(q\) by triangular recovery from the reciprocal polynomial.
Clearing it adds at least \(\log q\) to the log measure.
The integral radical estimate and the unit floor cannot be invoked at the small archimedean measure.
In [C0147 v125](../../claims/Yin_C_G0147_v125.md#tests), each odd \(U_i\) is prime to 2 and 4, so both powers permute its full primitive orbit.
The prescribed within-power distinctness for \(1\le a\le H\) is consistent with this cross-power collision even for \(H\ge4\).
The added factors destroy irreducibility and make the branch product nonsimple.
Neither comparison refutes an assertion on the stipulated minima.

### Source completeness and prior evidence

I accept the established inputs at statement and applicability depth.
I checked the following primary passages or specified presentations directly in addition to the Wüstholz, Kedlaya and Dobrowolski passages above.

* [Smyth, arXiv:math/0701397v2, pp. 322–324](../../literature/pdf/Smy08.pdf#page=1), (1)–(6), gives the total measure, absolute height and house conventions.
  I checked (11) on p. 326 separately against Dobrowolski.
  The survey's discussion of a minimal-polynomial resultant is unnecessary.
* [Dimitrov, arXiv:1912.12545v1, Lemma 2.1 and Proposition 2.2](../../literature/pdf/Dim19.pdf#page=3) and [§3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) give the congruence, integral square root and capacity convention.
  [Bell–Nguyen–Zannier, §2.2, Corollary 2.3](../../literature/pdf/BNZ22.pdf#page=6) applies over a field with the indicated shift.
* [Milne, pp. 16, 21, 24 and 27–28](../../literature/pdf/Mil86--jacobians.pdf#page=16) supplies the effective locus, polarization and pointed smooth family, and [Bosch–Lütkebohmert–Raynaud, §1.4, Proposition 2](../../literature/pdf/BLR90--scan.pdf#page=26) applies to the smooth proper extension at good primes.
  [De Jong–Müller, §§3–4, pp. 4–6](../../literature/pdf/dJM14--arxiv-v1.pdf#page=4) gives the common duplication normalization, Propositions 3.2–3.3 and the approximation statement.
  Use the same symmetric divisor for both support notations in Proposition 3.3.
  I checked [Silverman, 2024, Theorem 5.4(a)–(b)](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=25) for quadraticity and positivity and [Theorem 7.1(a)–(d)](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=38) for continuous local comparisons up to constants after rescaling.
* [Saff, arXiv:1010.3760v1, pp. 7–10 of the PDF](../../literature/pdf/Saf10--arxiv-v1.pdf#page=7) covers compactness of probabilities on plane compacta, the transfinite diameter, interval law and Frostman inequality.
  The finite-energy criterion in Theorem 3.1 and disk sweep in Example 3.8 agree with the conventions checked above.

After my own checks I compared [R1497](Yin_R_G1497_v1.md#finding), [R1498](Yin_R_G1498_v1.md#finding) and [R1521](Yin_R_G1521_v1.md#finding) on the radical, leading minors, valuation estimates and jets.
I compared [R1524](Yin_R_G1524_v1.md#finding), [R1525](Yin_R_G1525_v1.md#finding) and [R1528](Yin_R_G1528_v1.md#finding) on the height, complex minimum and fixed-prime arguments.
I reuse their source evidence for the affine Čech comparison, duality, Riesz normalization and norm extension at these unchanged uses.
The [v11 decision](../../claims/Yin_C_G0858_v11.md#decision-prime-limits) excludes the separate existence issue in R1528.

I compared R1086 [v1](Yin_R_G1086_v1.md#raw-p2-whole) and [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole) for the floor and DC5–DC8, [R1530](Yin_R_G1530_v1.md#finding) and [R1533](Yin_R_G1533_v1.md#finding) for signed energy, sweep, disk loss and their classical references, [R1534](Yin_R_G1534_v1.md#finding) for the Salem expansion and [R1535](Yin_R_G1535_v1.md#finding) for the branch path.
After completing my checks of C0855 v9 and its uses I compared [R1540](Yin_R_G1540_v1.md#finding), which binds the same v9 hash.
Its qualification on the original v9 line 284 concerns necessity of a budget for the lower bound alone.
I also checked the [subsequent v9 selection](../../claims/Yin_C_G0855_v9.md#decision-exterior-powers-and-pairs).
Removing the appended assessment and restoring the original scope sentence in place of the two new lines 284–285 reproduces the initial hash.
The statements and arguments used here are unchanged.
The power inequality uses only a maximum radius, and v16 supplies a common total budget wherever it uses the two-sided convergence criterion.
I used [R1241](Yin_R_G1241_v1.md#finding) and [R1378](Yin_R_G1378_v1.md#finding) only at the two arithmetic comparisons.
These scopes agree with the present checks.
I found no missing attribution affecting the argument and no circular use of a later comparison or of the proposed height lower bound.

This is an independent agent proof review.
I did not re-audit the original external proofs, including Baker–Wüstholz (1993), Faltings or the prime number theorem, or certify development history, priority, a later revision or proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0858 v16](../../claims/Yin_C_G0858_v16.md#statement) | All hypotheses, normalizations, ranges, constants, exceptional sets, divisibility and sequence quantifiers in (1), (2), (4) and (11), including the bounded-measure equivalence. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0858_v16.md#origin) | Comparison with the fixed-input slope, geometric inputs and relation to the unrestricted question. |
| [Finding](#finding) | [Powered inputs](../../claims/Yin_C_G0858_v16.md#interfaces) | All orbits, both determinant comparisons, the disk error, arbitrary branch choice and (12)–(14). |
| [Finding](#finding) | [All large powers](../../claims/Yin_C_G0858_v16.md#large) | Degrees, absolute and modified heights, both distance cases, all losses and uniformity for every exponent in (1). |
| [Finding](#finding) | [Primes](../../claims/Yin_C_G0858_v16.md#primes) | Radial exclusions, DC5, two-prime contradiction, union, endpoints, absolute errors and exceptional proportion in (2). |
| [Finding](#finding) | [Divisibility and deficit](../../claims/Yin_C_G0858_v16.md#comparison) | Entire proof of (4), positivity, reciprocal monotonicity, small-radius deficit, Salem coefficient, quadraticity and sign comparison. |
| [Finding](#finding) | [Window](../../claims/Yin_C_G0858_v16.md#window) | Both directions for bounded powered measure and all of (11), (15), variable partners, every scaled phase limit, simultaneous selection and pullback. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0858_v16.md#chains) | Both finite lists, limiting multiplicities, perturbation, separation, budget and geometric scope. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G0858_v16.md#limits) | Scale separation, small initial relative height, denominator and cyclotomic obstructions and scope of the open question. |
| [Finding](#finding) | [Theta height](../../claims/Yin_C_G0858_v9.md#statement) | Powered curve, genus, single translate, point, good primes, same nonzero indices and good-part limit. |
| [Finding](#finding) | [Theta class](../../claims/Yin_C_G0858_v9.md#translate) | Divisors, symmetry, ampleness, exclusion of the origin and class at the multiples. |
| [Finding](#finding) | [Relative restriction](../../claims/Yin_C_G0858_v9.md#family) | Pointed family, base twists, ranks, base change and vertical support. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0858_v9.md#simple) | Moving simple zero, dual numbers, genus one and transfer to the infinity jets. |
| [Finding](#finding) | [Local intersection](../../claims/Yin_C_G0858_v9.md#local) | Common normalization and compatible reduction images of both matrices at every good depth. |
| [Finding](#finding) | [Good sum](../../claims/Yin_C_G0858_v9.md#limit) | Global weights and quadraticity, finite omitted places and approximation on all off-support multiples. |
| [Finding](#finding) | [Complex minimum](../../claims/Yin_C_G0858_v10.md#statement) | Exterior coordinate, admissible domain, attained minimum and limsup of the same shifted square. |
| [Finding](#finding) | [Exterior vector](../../claims/Yin_C_G0858_v10.md#spaces) | Complementary minor, common kernel and adjacent contraction. |
| [Finding](#finding) | [Returning jets](../../claims/Yin_C_G0858_v10.md#return) | Trivial limiting phases, nonzero limiting determinant and comparison with all cuts. |
| [Finding](#finding) | [Fixed-prime theorem](../../claims/Yin_C_G0858_v11.md#statement) | Individual limits and (2) for each full powered input, excluding a separate existence claim. |
| [Finding](#finding) | [Quadratic term](../../claims/Yin_C_G0858_v11.md#volume) | Translation, periodic valuations and determinant contraction through zero indices. |
| [Finding](#finding) | [Local determinant](../../claims/Yin_C_G0858_v11.md#theta) | Restriction to both infinity thickenings and local height and frame errors. |
| [Finding](#finding) | [Prime sum](../../claims/Yin_C_G0858_v11.md#bounds) | Square liminf, fixed finite set, complex limsup, discriminant loss and radial upper estimate. |
| [Finding](#finding) | [Square window](../../claims/Yin_C_G0858_v8.md#statement) | Full input, integral branch, shifted square and common index set. |
| [Finding](#finding) | [Model](../../claims/Yin_C_G0858_v8.md#model) | Good charts, genus, direct images and divisors. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0858_v8.md#lifting) | Kernel of the jet map, sign, Smith exponents and reduction images at good primes. |
| [Finding](#finding) | [Radial upper bound](../../claims/Yin_C_G0858_v8.md#test) | Inverse contour and coefficient five in (4) only. |
| [Finding](#finding) | [Dyadic levels](../../claims/Yin_C_G0858_v4.md#construction) | Congruence, product and quotient roots, distinct full orbits at levels one and two. |
| [Finding](#finding) | [Shift modules](../../claims/Yin_C_G0858_v4.md#rank-proof) | Field criterion, Smith counts, attained ranks and both liminf cases in (4). |
| [Finding](#finding) | [Discriminant bound](../../claims/Yin_C_G0858_v5.md#scalar) | Fixed-prime square part of (1) with denominator two and discriminant part of (2). |
| [Finding](#finding) | [Local disks](../../claims/Yin_C_G0858_v5.md#local) | Residues, weighted distance estimate and degree costs at all sites. |
| [Finding](#finding) | [Rectangular bound](../../claims/Yin_C_G0858_v5.md#smith) | Finite defect and invariant factor sum through the square liminf only. |
| [Finding](#finding) | [Contour](../../claims/Yin_C_G0858_v6.md#contour) | Two singleton groups and the first 2m Taylor rows, with coefficient one on the square scale. |
| [Finding](#finding) | [Radial floor](../../claims/Yin_C_G0855_v2.md#statement) | Part D on the given reciprocal full-degree unit inputs. |
| [Finding](#finding) | [Slits and reciprocal pairs](../../claims/Yin_C_G0855_v2.md#argument) | SC1–SC7 and SC9–SC15 for the product and the corresponding inverse quotient contour at radius one. |
| [Finding](#finding) | [Nearest distances](../../claims/Yin_C_G0855_v4.md#a-discriminant-bound-for-all-nearest-separations) | DC5 at the full product and at the fourth powers alone. |
| [Finding](#finding) | [Paths](../../claims/Yin_C_G0855_v4.md#local-measures-on-an-actual-cut) | DC6–DC8 and interval lifts for the all-root error and branch bound. |
| [Finding](#finding) | [Filling](../../claims/Yin_C_G0855_v5.md#argument) | Vandermonde maximum principle, polygonal components and paths for simple branching. |
| [Finding](#finding) | [Continuity](../../claims/Yin_C_G0855_v6.md#argument) | Decreasing square unions and finite transfinite diameters. |
| [Finding](#finding) | [Signed trials](../../claims/Yin_C_G0855_v7.md#energy) | Zero-mass sign and general equilibrium and signed inequalities. |
| [Finding](#finding) | [Circle sweep](../../claims/Yin_C_G0855_v7.md#disk) | Green identity, constant and sweep convention. |
| [Finding](#finding) | [Elliptic coefficient](../../claims/Yin_C_G0855_v7.md#expansion) | Scaled gap, divided differences, outer weight and expansion through order four for the Salem comparison. |
| [Finding](#finding) | [Disk loss](../../claims/Yin_C_G0855_v8.md#statement) | Equivalence of exterior winding with simple branching, (1)–(2) and the one-ray case. |
| [Finding](#finding) | [Disk equilibrium](../../claims/Yin_C_G0855_v8.md#disk) | Circle mass, moments and domination at contact. |
| [Finding](#finding) | [All-root trial](../../claims/Yin_C_G0855_v8.md#trial) | Signed estimate, all constants, arbitrary compact cuts and parity. |
| [Finding](#finding) | [Powered disk problem](../../claims/Yin_C_G0855_v8.md#powers) | Degree twice the original degree, measure six times the powered measure and exact cut convention. |
| [Finding](#finding) | [Geometric comparison](../../claims/Yin_C_G0855_v9.md#statement) | Definitions, all integer powers in (3), expansion, (10) with bounded total log radius and endpoint cases. |
| [Finding](#finding) | [Green variational formula](../../claims/Yin_C_G0855_v9.md#variation) | (5), cutoff, absolute integrability, equality and scaling at the uses in (3) and (10). |
| [Finding](#finding) | [Angular minimum](../../claims/Yin_C_G0855_v9.md#kernel) | (6), both products, derivative tests, collisions and separate concavity. |
| [Finding](#finding) | [Power map](../../claims/Yin_C_G0855_v9.md#power) | Measure lift, inequality, projection, winding with multiplicities, filling and infimum. |
| [Finding](#finding) | [Lower estimate](../../claims/Yin_C_G0855_v9.md#pairing) | Odd component, distance interval and lifted energy uniform in label count. |
| [Finding](#finding) | [Upper estimate](../../claims/Yin_C_G0855_v9.md#segments) | Zero cost, admissible segments, outer masses, full constants and common budget. |
| [Finding](#finding) | [Geometric scope](../../claims/Yin_C_G0855_v9.md#scope) | Role of the budget and the clarification of the uniform upper estimate. |
| [Finding](#finding) | [Geometric selection](../../claims/Yin_C_G0855_v9.md#decision-exterior-powers-and-pairs) | Applicability of the original evidence after clarification of the scope of the common budget. |
| [Finding](#finding) | [Fixed-input slope](../../claims/Yin_C_G0858_v13.md#statement) | Matching hypothesis and order of limits for comparison only. |
| [Finding](#finding) | [Branch estimate](../../claims/Yin_C_G0858_v13.md#arch) | Path argument for any branch and containing disk only, with the fixed-input slope excluded. |
| [Finding](#finding) | [Salem comparison](../../claims/Yin_C_G0858_v12.md#statement) | (3) at both indicated exponents with fixed multiplier and powered measure tending to zero. |
| [Finding](#finding) | [Uniform Salem error](../../claims/Yin_C_G0858_v12.md#uniform) | Small-parameter expansion and absorption of degree errors for growing exponents. |
| [Finding](#finding) | [Denominator example](../../claims/Yin_C_G0910_v6.md#range) | Genuine denominator and difference between archimedean and integral total measures only. |
| [Finding](#finding) | [Cyclotomic example](../../claims/Yin_C_G0147_v125.md#tests) | Within-power distinctness, primitive odd conductors and intersection of the second and fourth orbits. |
| [Finding](#finding) | [Sign characters](../../drafts/Yin_D_G0019.md#characteristic-zero-power-interface) | CZ1 and CZ3 as used for direct pushforward at doubling, comparison only. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | All embedding weights and logarithmic measure versus absolute height. |
| [Finding](#finding) | [House](../literature/Smy08/Yin_U001.md#smy08-house) | Largest modulus and positive logarithm. |
| [Finding](#finding) | [Baker–Wüstholz](../literature/Wus02/Yin_U001.md#logarithmic-form) | Two logarithms, integer coefficients, field, modified heights, nonvanishing and constant. |
| [Finding](#finding) | [Power distance](../literature/Wus02/Yin_U001.md#unit-circle) | Argument choice and distance conversion on and inside the circle. |
| [Finding](#finding) | [Prime counting](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for modulus one at both endpoints. |
| [Finding](#finding) | [Height normalization](../literature/dJM14/Yin_U001.md#normalization) | Propositions 3.2 and 3.3, divisor, local valuation and global weights. |
| [Finding](#finding) | [Approximation and quadraticity](../literature/dJM14/Yin_U001.md#approximation) | Theorem 4.1 on distinct off-support multiples and quadraticity on a fixed Jacobian. |
| [Finding](#finding) | [Task boundary](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison to the unrestricted question only. |
