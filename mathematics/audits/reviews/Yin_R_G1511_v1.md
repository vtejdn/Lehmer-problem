---
author: Yin
---

# Independent whole-proof review of the order-five threshold in G0345 v910

<a id="finding"></a>
## Whole-proof finding

At 2026-12-12T19:53 UTC I found [G0345 v910](../../claims/Yin_C_G0345_v910.md#statement) mathematically valid and recommend acceptance of (1) and the qualified uniform two-class consequence.
I found no unresolved proof obligation or failed certificate inequality.
This finding makes no adoption decision.

I was a separate Codex reviewer for Yin, outside proof development and repair, with the fixed candidate, checking instructions and no proposer discussion or defenses.
I checked the statement, argument, programs and necessary mathematical premises, including the stationary and interior transfers, before consulting the prior R findings.
The v909 file as read already included its assessment and review pointer.
I formed my own conclusions from the proofs and calculations before comparing the findings identified below.
I reviewed lines 1–294 of v910 and the following working files, at the scopes in the bindings.

| Input | SHA-256 |
| --- | --- |
| G0345 v910 | `1F716B1B8605896F90266E26EB799E5039A3B67DFCFCB72873AA44C0FE2F23E1` |
| J0202 order_five.py | `CBD7471B1276B60A58D6DD8750705171491DBFB57CE28A833017D2FBFEAA7925` |
| J0202 order_six.py | `682422B2F778F76F0D062710CEA2C5CD0E9922E7E0D8E1625CC55750C1DE49AC` |
| J0202 readme.md | `1B5D69C1D669FF1D3FA94595E975D15A1C85C76B209D7DF2762E432A19CEB88C` |
| G0345 v909 | `B1EBD687C3C3562CDE0A02CC7727AF02F8032F70C39050F936F76B92AE8074B4` |
| G0345 v908 | `7EAC670FD6AC292BB4F43B342AB121ACA71319E73B7A0407745AFB0ECCDA4831` |
| G0345 v907 | `0466F19C2D320515C982340EE8D64713EA69B95BC98A67546851AE373420DDD5` |
| G0345 v906 | `D98C0ED061FE8C38856882842A00B4DA52EE6AC03381C729F3DB25DF889A178C` |
| G0345 v905 | `75EB9670C769F43195B807AB62C029E5CAC895F4B9E540AE520970169EC128DB` |
| G0345 v904 | `2CCBBB837CC9BF1C70A279AC076F02F0BB5CB661949BAA501613A33A1EBCFF30` |
| G0345 v903 | `09506C9C26D14DBBD7455840AE87129A7C34AFE0E4A47906E36678A53D71D8C6` |
| G0147 v199 | `560FADFB4EB326DFCCCF87FC25F4312BFC6F3F95BCBB0CB4D25E9C06F3B6495A` |

### Reduction and analytic estimates

Every pencil member has constant term one, so centered Jensen makes each total mean nonnegative, including when there are circle zeros.
Failure of (1) therefore gives a sequence outside both signed translates with all five means tending to zero.
Substitution of common positive powers preserves the means by Haar invariance, preserves nonidentity and scales every order by the same factor.
For the zero model take \(J=b\), also tending to infinity after substitution.
For \(u=\pm1\), inversion of \(A\) is integral at zero, and the coefficient of \(B-u z^b A\) at \(J=b+k\) is \(uc\) in v910 notation.
Here \(\epsilon=(-u)^5=-u\).
The proof of (1) uses no support congruences, relative primality, degree bounds or a strictly positive mean.

I checked the radial inputs to [v906](../../claims/Yin_C_G0345_v906.md#models) at five.
In [v904 (A)](../../claims/Yin_C_G0345_v904.md#area) take three forms in two coordinates after removing the common factor.
Each pair has determinant of modulus at least \(2\sin(\pi/5)\), and no scalar polynomial vanishes identically.
In the mass contradiction the selected disk has mass \(M\) at least half the target mass, and the half-radius cover bounds the doubled mass by \(O(M)\).
Division by \(M\) bounds the envelope after harmonic subtraction in local \(L^1\) by the uniform area integral of \(\log(4/|z-a|)\).
The scalar potential errors tend to zero in that norm by the zero counts.
Harnack compactness and pairwise norm equivalence give the same finite limiting maximum for each pair of harmonic limits, allowing individual limits \(-\infty\).
At every point at least two must attain the maximum, so one pair agrees on an open set and hence throughout.
Its common function is the maximum by the pair property, contradicting the unit lower mass tested by the cutoff.
Application at twice the radius, transfer by a smooth cutoff of bounded Laplacian integral and restoration of common zeros give the enlargement \(16\) in v906 (5).

The log modulus of the [Poisson denominator](../../claims/Yin_C_G0147_v199.md#separation) majorizes each log modulus after real dilation.
For an interior zero \(\alpha\), reflection increases the squared modulus by \((1-|\alpha|^2)(1-|z|^2)\).
Exterior logarithms are harmonic and circle logarithms have the radial \(L^2\) limit from their \(1/j\) coefficients.
This permits common boundary zeros.
At \(R_0=e^{-1/J}\) the divided discrepancy is bounded by two and vanishes to order \(J\), giving v906 (6).
The mean of \(W=\log(2|O|/|A+B|)\ge0\) is at most \(\log2+H_0\) by Jensen, where \(H_0\) is the mean log maximum at \(R_0\).

* A zero through \(7/8\) costs at least \(\log(8/7)\), so a fixed cover bounds mass through \(3/4\) eventually.
  The mean difference down to \(1/2\) is bounded by that mass times \(\log(3/2)\).
  Harnack from \(3/4\) to \(1/2\) gives the lower factor \(1/5\) for two harmonic deficits, bounding the central mean after inversion of the pair.
* On layers of depth \(t\) to \(2t\), enlarged disks have depths between \(0.84t\) and \(2.16t\).
  Bounded overlap and Jensen charge their weighted zero counts and associated constants to \(O_5(\mu)\), with \(\mu\) the maximum mean.
  The remaining layers meeting the disk with \(Jt\le K\) have \(Jt\ge1/4\) and cost \(O_5(1+\log K)\).
  Deeper bad disks consume \(\gg t^2 Jt\) each from a layer integral \(O(t(1+H_0))\), leaving weighted cost \(O_5((1+H_0)/(Jt))\).
  On good doubles Harnack gives \(W\le Jt/8\), whereas the divided error is at most \(2e^{1-.98Jt}\).
  Thus the divided \(A\) has modulus at least \(e^{-Jt/8}-e^{1-.98Jt}\).
  The log maximum differs from the harmonic \(\log|A|\) exponentially little there, which gives the same small mass by cutoff.
* Dyadic summation absorbs the term \(O_5(H_0/K)\) for fixed large \(K\).
  Now Harnack through \(5/8\) and the error \(2e(5/8)^J\) give exponentially small central weighted mass by Jensen at \(5/8\).
  At \(r=e^{-s/J}\) only layers with \(Jt\ge s/4\) contribute outside the center eventually for fixed large \(s\).
  This proves both estimates in v906 (4), in particular the \(O_5(1/s)\) upper limit for the mean log maximum.

In the [charts](../../claims/Yin_C_G0345_v906.md#charts) each zero seen in the rectangle costs \(1/(JL)\) or more and excludes angle length at most \(2L/J\).
Taking \(L\) slowly increasing gives loss \(O_5(\mu L^2)=o(1)\), also for zero means.
A hit of a fifth root forces the inverse-indexed pencil to vanish, including after cancellation.
The other discarded set costs \(O_5(S_0^{-1/2})\) from the sum of dyadic mean bounds for \(W\).
On each fixed sufficiently far interval, Harnack on the disks of radius \(3s/4\) gives \(W\le5\sqrt s\) within distance \(s/2\) of each dyadic center \(s\).
Consequently on the ray at \(t\) the divided \(A\) has modulus at least \(e^{-5\sqrt{2t}}-e^{1-t}\) eventually.
This proves (10) of v906 with error \(O(e^{-t+O(\sqrt t)})\).
Spherical compactness and Hurwitz give omission, since the ray excludes constant infinity and constant punctures after restricting the stationary phase to compact regular arcs and exhausting them.

### Covering, delays and the two positive measures

The order restriction in [v905](../../claims/Yin_C_G0345_v905.md#test) matters for its final numerical comparisons.
I checked the ingredients used here directly at \(q=1/5\).
Three omissions suffice for disk uniformization and normality.
Lifting the inclusion, uniqueness and normalization give an injective real-symmetric, rotation-equivariant inverse \(\phi\) with continuation across regular arcs.
It increases to one along the real radius by local univalence and omission.
A peripheral generator has infinite order by winding, acts freely, and cannot yield an annulus of positive inner radius since the induced punctured-disk map would extend with nonzero value and zero winding.
The parabolic quotient gives a simple zero by winding, hence the logarithmic inverse up to a Möbius map.

The Schwarzian in \(x=z^5\) has double coefficients \((1-q^2)/2,1/2,(1-q^2)/2\) at zero, one and infinity by the two root coordinates and this logarithmic form.
Single-valuedness and the absence of an \(x^{-1}\) term at infinity determine it as
\[
 \frac{1-q^2}{2x^2}+\frac1{2(1-x)^2}+\frac1{2x(1-x)} .
\]
Substitution of the beta coefficients gives the two solutions \(H_-,x^qH_+\) and the same Schwarzian for their quotient \(x^qH_+/H_-\).
The remaining Möbius change fixes zero and commutes with the root rotation, hence is scalar.
The unnormalized integrals diverge together at \(1^-\) with bounded difference.
The beta integrals at zero have ratio \(R\) in the order minus over plus, giving \(\psi=aH_+/H_-\), \(a=1/R\), and \(\pi'(0)=R\) for the covering \(\pi\).
All beta arguments are positive, and Schwarz gives \(|\psi|\le1\) on the disk.

For [v905 (6)](../../claims/Yin_C_G0345_v905.md#decay), multiplying by \(e^{cw}\) for \(0<c<\eta\) gives boundedness on the positive ray.
The quadrant damping has real part in the decaying direction at least \(\delta |w|^{3/2}\cos(3\pi/8)\), so the maximum principle gives boundedness throughout after removal of the damping.
Poisson reproduction from \(\Re w=d>0\) bounds the product by \(e^{cd}\) times the original norm.
Let \(d\downarrow0\) and \(c\uparrow\eta\).
For (7) the shifted lower frequency \(p=\eta-t>0\) extends from that line by \(e^{p(2d-\bar w)}\), giving cost \(e^{-ps}\) in the limit.
These estimates have the required uniform norm constants even with a chart-dependent onset of decay.

For the first measure in (3) the kernel phase has derivative \(\Im x/(2|1-tx|^2)>0\) in \(t\) when \(\Im x>0\).
Pairing the two integration variables gives the sign of \(\Im(H_+\overline{H_-})\) from the product of the difference of \(t^{2q}\) and the sine of the phase difference.
The real fractional linear map has determinant \(1-a^2>0\), and on \(x<1\) the unnormalized ratio \(\psi\) lies strictly between zero and one.
Thus \(\Phi(x,1)\) maps the upper half-plane into itself and is real analytic across that interval.

For the second measure the monic first derivative coefficient is \(P=(1-q)/x-1/(1-x)\).
With the indicated order of solutions, differentiation gives \(W'=-PW\) and \(W\sim q x^{q-1}\) at zero.
Thus \(W=q x^{q-1}/(1-x)\), with a positive sign.
Differentiating \(a x^qH_+/H_-\) in \(z\) cancels \(5q z^4x^{q-1}=1\) on the chosen branch.
Since \(\partial_y(y\psi(xy^5))|_{y=1}=\phi'(z)\), this proves (5) with numerator \(a(1-a^2)\).
The normalized weight ratio is \(R t^{2q}\).
Hence \(H_--a^2 H_+\) has multiplier \(1-a t^{2q}>0\) against the minus weight.
Its argument is strictly between zero and \(\pi/2\) in the upper half-plane, so the **negative** of its reciprocal square has positive imaginary part.
The denominator is positive on the real interval \(x<1\).

For each function the disk Poisson representation of its imaginary part has finite mass and zero mass on compact arcs corresponding to \(x<1\).
The finite points \(t\ge1\) give coefficient \((1+t^2)t^{-j-1}\) for \(j\ge1\).
Push forward by \(t\mapsto1/t\) with mass factor \(1+t^{-2}\le2\), and put the linear coefficient from infinity at zero.
This includes both endpoints and proves (3) for \(B_j,-e_j\), giving nonnegativity and weak decrease starting at one.
In particular \(e_0=\tau>0\) lies outside the asserted range for \(-e_j\).

### The zero model and coalescence

For the zero model and for \(\beta=1\) every chart limit has delay one.
Lifting near zero and using v905 (6) gives \(|g(w)|\le e^{-\Re w}\) for the lift, hence \(e^s|F(s)|\le R+o(1)\) uniformly by expansion of \(\pi\).
For \(M=0\), Jensen after removing \(z^b\) gives the lower bound \(\log|u|-H(s/J)\) in v906 (11).
At fixed \(s\) compactness gives the same uniform upper estimate on the selected angles in upper limit.
The discarded angles cost at most \(s+\log2\) each in the upper bound.
Taking the upper limit along the sequence, then \(S_0\to\infty\), then \(s\to\infty\), forces \(\log2\le\log R\), impossible by (2).

At \(\beta=1\) the boundary modulus of the shifted \(D\) in [v906](../../claims/Yin_C_G0345_v906.md#coalescing) is \(r^{-b}\min(1,|F_x(s)|)\) almost everywhere.
It is at most \(e^s\), and \(r^{-b}\to e^s\) for fixed \(s\).
A unit input on \(j\) distinct monomials has squared modulus at most \(j\) by Cauchy–Schwarz.
Using its full unit integral on the good set as an upper bound and charging \(j e^{2s}\) times the discarded probability gives the required norm bound \(R+o(1)\) in that order of limits, including one input for \(\|D\|_2\).
Also \(C(0)=e^{-H(s/J)}\) tends to one and every other coefficient is bounded by \(\sqrt{1-C(0)^2}\).
Here \(H(s/J)\) denotes the radial mean of v906.

Since \(k=o(J)\), \(r^l\to1\) uniformly for \(l\le8k\) at fixed \(s\).
At the first four occupied positions or an earlier violation, the formula for \(D/u=C H(rz)\) in v910 successively bounds each integer by taking one fixed large \(s\) with \(C(0)\) bounded below.
The stabilized previous terms then give vanishing errors at the later tested positions in the iterated limits.
Four occupied positions or one coefficient of modulus at least two require squared norm at least four.
With at most three unit terms all the specified zero comparisons follow from the same finite convolution.
If there is no further term by \(4k\), the retained output before division by \(\sqrt5\) is \((1,2c,2,2c,2)\).
Otherwise at \(k<l\le4k\) the term \(d z^l\) gives \((1,c,2d,cd,1)\) before division by \(\sqrt2\) at the five listed distinct positions, including when \(l=2k\) or \(4k\).
The largest is \(2l\le8k\).
The squared norms are \(17/5\) and \(4\), and \(R^2<3.304\) excludes both.

### Simultaneous tests and the two transfers

For \(\beta<1\) I checked the [interior proof](../../claims/Yin_C_G0345_v907.md#laws) and the [stationary proof](../../claims/Yin_C_G0345_v909.md#law) at the actual order five.
In both proofs the expanding rectangles give compact closure by diagonal selection, since each fixed input after cancellation has a compact family of meromorphic translates.
Adjoin all test phases, differences and required finite sums before taking the weak limit.
The closure of the union over each tail of good data has probability at least the upper limit of the good probabilities, by continuous approximation of its indicator from above.
The intersection over all such tails, followed by arbitrarily small losses, gives the ray properties almost surely.
Translation by \(it\) acts by \(x\mapsto x-t/J\), rotating \(\eta_j\) by \(e^{-i\rho_j t}\), \(\rho_j=\lim j/J\).
Original equalities of phases persist and distinct indices remain orthogonal even at identical rates.

One can choose the lift measurably by selecting a closed branch neighborhood from a countable cover and testing the ray after an integer on rational points.
Continuation along fixed segments uses finite subdivisions in evenly covered neighborhoods.
Simple connectivity handles uniqueness, including over poles.
The lift translates on the chosen sheet by the decay estimates below for each fixed shift.
Thus for the corresponding analytic contraction \(Z\), the bounded analytic average \(\mathbb E(\overline{\eta_l}Z(w))\) equals \(C_l e^{-\rho_l w}\).
Indeed integration on triangles gives analyticity, and multiplication by \(e^{\rho_l w}\) makes the average invariant under imaginary translations.
Negative rates force zero.

For either transfer, a bounded prefix \(H_{<l}\) has finitely many integer terms of bounded size.
Clearing \(B-u z^b H_{<l}A\) by the common denominator at \(R_0\) gives norm at most one plus the prefix length and order at least \(b+l\).
Removing the initial monomial from the Schwarz estimate gives the factor \(e^{(b+l)/J-sl/J}\).
Division by the good-angle lower bound above gives \(Y(s)-E_l(s)=O(e^{-\lambda s+O(\sqrt s)})\), with \(\lambda=\lim l/J\), \(E_l\) the limiting prefix and \(Y=\bar v e^{\beta w}F\), \(v=-u\eta_b\).

**Interior.**
For \(0<\beta<1\), the normalized lift \(U=\bar v e^{\beta w}g(w)\) is contractive by delay \(\beta\).
The rotation of \(v\) cancels the phase of the exponential under translation.
Applying the disk automorphism gives \(Z=(U-a)/(1-aU)\), which decays at rate \(\theta=\min(5\beta,1-\beta)>0\) by the ray expansion and v905 (6).
Applying delay one to \(g-\phi(v e^{-\beta w})\) and using the bounded derivative of \(\pi\) near zero gives \(Y(s)-1=O(e^{-(1-\beta)s})\) uniformly.
In particular \(C_l=0\) for every zero rate.
For an actual nonzero difference \(o(J)\) the formal coefficient is also zero, by the negative-index convention or \(\operatorname{ord} V\ge\min(5b,k)\).
This justifies v910's extension beyond the literal list of differences in v907 (2).

For a positive rate use a Taylor polynomial \(\Pi\) of total degree \(p\) with \(p\theta>\lambda\).
All omitted terms have order above \(l\) eventually, and the lower part \(Q=V_{<l}\) has bounded length.
The uniform Taylor error on the ray is \(O(e^{-(p+1)\theta s})\).
Inserting \(E_l\) instead of \(Y\) costs \(O(e^{-\lambda s+O(\sqrt s)})\) on each chart and all terms outside the limiting lower prefix have rate at least \(\lambda\).
The bounded analytic difference \(Z-Q_\infty\) therefore has uniform bound \(O(e^{-\lambda s})\) by v905 (6), also when some strictly lower indices have rate \(\lambda\).

At the original radius multiply \(\Pi-Q\), with the arguments of v907 (12), by \(C_i^p\), where \(C_i=A(rz)/O_i\).
This clears every denominator since \(B(rz)/(z^b O_i)\) is contractive and \(r^{-b}\le e^s\).
All lower coefficients cancel before multiplication, leaving exactly \(r^l V_l C_i(0)^p\).
At fixed large \(s\) this bounds \(V_l\) and then \([z^l]H\) since its multiplier is \(\tau>0\).
The integer and all relevant exact frequency coincidences can be fixed along a common subsequence.

The auxiliary variable \(C_*\) lies in the closed disk.
A spherical cutoff beyond the uniformly finite limiting values loses probability tending to zero, harmless by the fixed-\(s\) cleared bound.
The radial estimate gives \(C_i(0)^p=1+O_p(1/s)\) in upper limit of errors and \(\mathbb E|C_*^p-1|^2=O_p(1/s)\) by the constant coefficient and contractivity.
Removing this factor costs \(O(e^{-\lambda s}/\sqrt s)\) by the uniform residual bound.
The entire lower prefix has zero correlation with \(\eta_l\) by original orthogonality.
After scaling by \(e^{\lambda s}\) and sending \(s\to\infty\), this proves \(C_l=V_l\) for the stabilized coefficient.
The marginal law is fixed before each auxiliary extraction.

**Stationary endpoint.**
Here \(k/J\to1\), while \(v\) and \(\xi=v^5=\epsilon\eta_h\) are uniform and invariant under the limiting shifts, also for bounded \(b>0\).
The deleted phases have zero probability.
Apply delay one to the lift centered by the disk automorphism at \(\phi(v)\).
The centered meromorphic coverings omit five fixed points and have modulus one at zero, so spherical normality gives a common smaller disk of Euclidean boundedness.
Cauchy estimates there give analyticity and \(|Y-1|\le C e^{-\Re w}\) for \(\Re w>S\), uniformly even near the ends of the regular arcs.
The centered lift tends to zero after each shift, proving equivariance.
The full contraction uses \(U=\bar v g\) and \(Z=(U-a)/(1-aU)\), so \(Z(s)=\Phi(\xi,Y(s))\) eventually on each regular chart.

On the smaller half-plane apply the delay bound to \(Y-E_l\) after translation by \(S\).
For \(k\le l\le LJ\) this gives a uniform \(O(e^{-\lambda s})\) error for the specified bounded prefix.
In v909 (8) the difference is \(C_i(H(rz)-H_{<l}(rz))\) as germs.
The one cleared denominator gives the fixed-\(s\) bound \(e^s+\ell(H_{<l})\), and \(r^l\ge e^{-Ls}\).
This bounds the integer first.
The same cutoff, \(L^2\) replacement and orthogonality as above identify it with the exponential coefficient of \(\mathbb E(\overline{\eta_l}Y)\).
Recovering the first \(M\) occupied nonconstant positions successively and applying Bessel at \(s_0=S+2\) gives \(M e^{-2Ls_0}\le(1+C e^{-s_0})^2\), independently of earlier prefix lengths.
Thus the count is bounded and successive recovery at fixed count also bounds total length.

For the matrix take \(T>1\) above all limiting absolute rates of differences.
Through \(\lfloor(T+2)J\rfloor\) stabilize the prefix and collect original sums and all test differences, classifying each pair by divisibility by \(h\) and fixed or escaping quotient.
Taylor expansion through \(\lceil T\rceil+1\) in \(Y-1\) suffices since the first positive rate is at least one.
It is pointwise on regular charts, with no Taylor bound assumed at the puncture.
In v909 (9) the coefficient at zero has modulus at most one.
After subtracting all earlier orders, v905 (6) bounds the scaled residual uniformly by one plus their number.
Its (7) bounds the limiting coefficient by one because the strictly lower frequencies contribute exponentially little.
This induction applies to whole grouped coefficients.
Translation kills their cross expectations at different rates and the uniform scaled bound justifies dominated convergence in (11), also at missing rates.

Within a rate, a group with smallest original index \(j_0\) has the form \(\eta_{j_0}Q(\xi)\) since \(\eta_{j_0+mh}=\eta_{j_0}\epsilon^m\xi^m\) for fixed \(m\ge0\).
Against any fixed power of \(\xi\), the phase of a different group divided by \(\eta_{j_0}\) has expectation zero by original orthogonality, even for an escaping integral quotient.
Density gives the conditional projection onto \(\xi\).
Restrict first to closed regular arcs where each summand is bounded.
Projection of the whole bounded coefficient, exhaustion and continuity then give \(|Q|\le1\) on the regular arcs.
In the disk \(\Re H_-\ge1/2\), \(|1-x|\le2|1-tx|\) and \(|1-a\psi|\ge1-a\).
Differentiation of the integrals thus gives at most polynomial growth at one.
The multiplier in v909 has modulus at most \(e^{-\delta/\sqrt{2|1-x|}}\), so the maximum principle followed by \(\delta\downarrow0\) gives the unit bound throughout.
Radial dominated convergence identifies the Fourier coefficients and square summability forces their positive tail to zero.

The original truncation is exact at \(l\ge0\) since \(l/J<T\) with room to spare, \(k/J\to1\), and the \(x\)-series has no negative powers.
Each group gives \(z^{j_0}Q(\epsilon z^h)\).
Only a fixed nonnegative integer \(m=(l-j_0)/h\) can leave a nonzero limiting term, precisely \(\epsilon^m[x^m]Q\).
Nonintegral or negative quotients give zero and escaping positive ones vanish even from a lower rate.
At rate zero positive fixed multiples of \(h\) can survive, while zero and negative indices vanish.
This distinction from the interior case is essential.

In both transfers the input and output phases are separately orthonormal, including when the lists overlap.
Compressed multiplication by \(Z(s)\) gives entries \(C_{t_i-m_j}e^{-\rho_{t_i-m_j}s}\).
Letting \(s\downarrow0\) in that finite matrix proves the norm bound, and one input at zero gives the squared coefficient bound.
All selections work simultaneously for finitely many tests, including repeated differences and unequal indices with equal limiting rate.
A subsequence violating any claimed upper limit would retain that violation under the selections.

### Integer tests through the third and fourth multiples

Every tested positive discrepancy position from \(k\) through \(4k\) is comparable to \(J\) when \(\beta<1\).
At \(k\) the only correction to \(\tau c\) is \(B_k^*\).
For \(|c|\ge2\) the modulus exceeds \(1.578-.083=1.495\).
Thus eventually \(|c|=1\) and \(|V_k|>.789-.083=.706\).
I used strict margins against the upper limits, with cases and bounded integers stabilized where needed.

If \(k<h\), at the first new term below \(2k\) only its linear response and the model are possible.
The squared sum with \(V_k\) exceeds \(.789^2+.706^2=1.120957\).
Test \(2k\) next to bound \(d\).
Below \(3k\) the sole possible additional position is \(k+h\), which can itself be bounded before any later first forbidden term.
Indeed \(2k+h>3k\) and \(k+2h>3k\), so that position, if strictly intermediate, cannot enter a mixed product up through \(3k\).
The same squared sum excludes each first forbidden position.
This verifies the strict-prefix hypothesis without any bound on the untested tail.

At \(2k\) the pure correction is \(\tau(d+g c^2)\).
At \(3k\) it is \(\tau([z^{3k}]H+2g c d+g^2c^3)\).
After multiplying the \(jk\)-th coefficient by \(c^j\), a row and column sign change, \(h=2k\) adds \(\epsilon B_1,\epsilon D_1\) respectively.
The other possibilities are \(h=3k\) adding \(c\epsilon B_1\), or \(2h=3k\) adding \(c B_2\), at the third position only.
These coincidences are mutually exclusive.
This gives every sign in (6), including the even model power.
With \(V_0=0\) the successive leading compressions are lower triangular.

For \(k=h\) each first off-grid term has modulus of its response at least \(\tau\), since all earlier terms and the model lie on the grid.
The same \(1.120957\) bound excludes it through \(4k\), testing intervening grid terms in order to bound the required shorter prefixes.
Writing \(x=\epsilon z^k\) changes the successive integers by the signs \(\epsilon^j\), a bijection preserving the first nonzero condition and the matrix norm.
This gives (7).

I obtained the following full search for (6).
In each row both \(-1,0\) were candidates for \(d\), with just the indicated one passing the two-position test.
All listed \(e\) failed the three-position test.

| \(s\) | \(t\) | Surviving \(d\) | Tested \(e\) |
| --- | --- | --- | --- |
| 0 | 0 | 0 | \(-1,0,1\) |
| 1 | 0 | \(-1\) | \(-1,0,1\) |
| \(-1\) | 0 | 0 | \(0,1\) |
| 0 | 1 | 0 | \(-1,0\) |
| 0 | \(-1\) | 0 | \(-1,0,1\) |
| 0 | 2 | 0 | \(-1,0,1\) |
| 0 | \(-2\) | 0 | \(-1,0,1\) |

For (7) there were \(2,6,4,2\) determinant tests at successive depths.
Omitting the initial one, the surviving lists were \((-1),(1)\), then \((-1,0),(1,-1)\), then only \((-1,0,-1)\), then none.
The last integers tested were \(0,1\), with determinants below \(-.0200,-.01168\) respectively in my independent enclosures.
In the native calculation every rejected determinant had upper endpoint below \(-.01357\) in (6) and below \(-.01167\) in (7).
No sufficiency of a determinant test is assumed.

### Later discrepancy and the signed compression

For \(k>h\) any model correction at \(k\) has index at least two, giving \(|V_k|>.747\).
A first new term before \(k+h<2k\) would give squared sum above \(.747^2+.706^2=1.056445\).
At \(k+h\) the prefix is now bounded.
For the real matrix in v910 write \(a',b',d'\) as there.
Multiplication of \(\det(I-T^tT)\) by \(1-d'^2\) gives
\[
 (1-d'^2-a'^2)^2-\big((1-d'^2)b'+d'a'^2\big)^2 .
\]
For a contraction the second column gives \(1-d'^2-a'^2\ge0\).
The triangle inequality and \(|d'|<1\) thus yield \(|b'|\le1-a'^2/(1+|d'|)\).
The smaller difference \(k-h\) carries only model terms, bounded by \(B_1\).
Thus the limiting upper bound on \(|V_{k+h}|\) is \(1-.747^2/1.083=174997/361000<.486\).
The coefficient is the sum of an integer times \(\tau\), \(\epsilon cD_1\) and a model term of modulus at most \(B_3\).
If the integer is zero or has the same sign as \(\epsilon c\), the modulus is at least \(.564-.028=.536\).
For the opposite sign and magnitude at least two the modulus is at least \(1.578-.565-.028=.985\).
Only \(-\epsilon c\) remains.

A first term after this and below \(2k\) has possible linear correction \(c\epsilon^j e_j\) with \(j\ge2\), because the two established terms give the multiplier \(1-\epsilon z^h\).
The model index, if present, is at least three since \(k+h>2h\).
The two corrections can occur together, yet the squared sum exceeds
\(.747^2+(.789-.028-.067)^2=1.039645\).
At \(2k\) the only quadratic term is \(\tau g c^2\), and the free integer contributes \(\tau d\).
This gives (8) even with simultaneous linear and model terms at that index.
The known terms at \(2k\) are uniformly bounded by (2)–(4), so testing this coefficient bounds \(d\).
In particular when \(b/J\to0\) we may stabilize the integer without assuming that a model coefficient of growing index is constant.
All uses of the coefficient tests thus precede any need for a longer prefix.

In the original order of the four coordinates the full array of differences is
\[
 \begin{pmatrix}
 2k&2k-h&k+h&k\\
 2k-h&2k-2h&k&k-h\\
 k+h&k&2h&h\\
 k&k-h&h&0
 \end{pmatrix}.
\]
All are nonnegative and at most \(2k\).
The only coordinate collision is \(h=k-h\).
At that collision both lists are compressed on the distinct indices, with the two weights added.
For every \(m=k/h>1\) the \(d\) term occurs just once, with multiplier \(s\,73^2\tau\) in the signed difference, so \(d=0,-1\) are the respective minima for \(s=1,-1\).

For nonintegral \(2m\), (8) gives the upper triangle in row order as
\[
 (\tau(g+d),0,c\epsilon e_1,c\tau),\quad
 (0,c\tau,0),\quad(B_2,\epsilon B_1),\quad(0).
\]
In particular \(2h\) has no linear correction in this case even if \(2h>k\).
Conjugating by \(1,\epsilon,c\epsilon,c\) yields precisely \(T_0,X_0\).
The signed margin is
\[
 s\big(5329\tau(g+d)+1089B_2-3564B_1\big)
       -4818 e_1+9600\tau-10010 .
\]
My lower bounds are \(224.125\) for \(s=1\) and \(1273.561\) for \(s=-1\).

For integral \(2m\) the top left model block adds to the **unsigned** form
\(\epsilon^{2m}(5329 B_{2m}-3796 B_{2m-1}+676 B_{2m-2})\).
This equals the moment in v910, including exponent zero when \(2m=3\).
For odd \(2m\) no other entries change and the cost is at most \(47^2 B_1<181.560\).
For integral \(m\ge5\) the extra linear block gives
\(c\epsilon^m(5329e_m-3796e_{m-1}+676e_{m-2})\).
The two off-diagonal blocks add
\(2sc\epsilon^m(-2409 B_{m+1}+4800 B_m-1404 B_{m-1})\).
The first expression uses **minus** the \(\lambda\)-integral, and the second uses \((73t-26)(54-33t)\) against \(t^{m-2}d\rho\).
The lower right block has no further terms here.
Bounding the factors by \(47,54\) and the minimum exponents by \(7,2,3\) for the three corrections gives
\[
 47^2(B_8-e_3)+2\cdot47\cdot54 B_4<200.873<205 .
\]
Multiplication by the outer sign does not increase these absolute costs.
This leaves a fixed positive margin for arbitrarily large integral ratios.
Proximity to an integer, a half-integer or the collision affects no entry unless the equality is exact.

At integral \(m\), conjugating by \(\epsilon^{i/h}\) uses the even output offset \(2m\).
It sends \(c\) to \(c'=c\epsilon^m\) in both the coefficients and the vector, fixes \(d\), and respects the duplicate coordinate.
With \(\epsilon\) absorbed, at rank \(r'=2m-i/h-j/h\) the entry is
\[
 B_{r'}+\mathbf1_{r'\ge m}c'e_{r'-m}
             +\mathbf1_{r'=2m}\tau(g+d),
\]
where the middle term is used only when its index is nonnegative.
This retains the extra linear term at \(2h\) for \(m=2\).
I obtained these strict lower bounds using both original signs of \(\epsilon\) and grouping coincident coordinates before taking the norm.

| \(m\) | \(s=-1,c'=-1\) | \(s=-1,c'=1\) | \(s=1,c'=-1\) | \(s=1,c'=1\) |
| --- | --- | --- | --- | --- |
| 2 | 1381.687 | 1103.810 | 40.822 | 469.053 |
| 3 | 1109.481 | 1393.846 | 292.484 | 199.562 |
| 4 | 1181.087 | 1332.312 | 237.580 | 244.393 |

The closest case has combined vector \((73,7,-54)\) after normalization and squared norm \(8294\).
The native lower endpoint there exceeds \(40.629\).
Using the four uncombined squares would give the wrong norm.
With the actual norm the limiting contraction contradicts every one of these inequalities since \(|X^t T X|\le\|T\|\|X\|^2\) and the combined norms are uniformly bounded.

### Computations and independent checks

I read both programs and the complete [J0202 description](../../computations/programs/Yin_J_G0202/readme.md), including [order five](../../computations/programs/Yin_J_G0202/readme.md#five) and [all tests](../../computations/programs/Yin_J_G0202/readme.md#five-tests).
I ran the following from the repository root with Python 3.13.15.
Both exited zero.

~~~text
python -B mathematics/computations/programs/Yin_J_G0202/order_five.py
order 5: radius, coefficients and all three comparisons passed
surviving resonant prefixes at orders 1 through 4: [2, 2, 1, 0]

python -B mathematics/computations/programs/Yin_J_G0202/order_six.py
1.62596 < R < 1.62597
stationary logarithmic mean < -1/5000
tau, g, linear term, three model and two resonance bounds verified
~~~

I verified the loaded sibling module and the four imports.
The explicit `check` raises on false conditions.
The routine `product` checks equal lengths and convolves through the last common degree.
The ratio used by `hypergeometric` is \((j-1/2)(j-1/2\pm q)/(j(j\pm q))\) for the corresponding sign.
I compared both signs with direct products through degree nine at five and fourteen at six.
For `logarithm` every actual argument is rational in \((1,2]\).
With \(t=(x-1)/(x+1)\), the positive odd series through 23 has remainder bounded by \(2t^{25}/(25(1-t^2))\).
I also compared all five log brackets with the series through 79 and its geometric remainder, and tested failure on invalid log input, unequal product lengths, reversed bounds, a zero lower divisor and a false check.

The gamma duplication and log expansions give the initial \(4q\log2\) and odd weights \(2(2^j-2)q^j/j\).
All weights are positive.
For \(3\le j\le21\) odd the sum includes 512 and the tail is at most \(512^{1-j}/(j-1)\) by integration.
For \(j\ge23\), \(2\zeta(j)/j\le1\) gives the upper tail \((2q)^{23}/(1-4q^2)\).
The two log comparisons have slacks above \(1.9766\cdot10^{-6}\) and \(3.4633\cdot10^{-6}\) at order five.
The rational intervals include endpoints, reverse on negation and positive reciprocation, and take all four corners for products.
All decimal inputs are strings converted to fractions, with no numerical tolerances.

Writing \(f=H_+/H_-\), division by the unit series \(H_-\) is checked by multiplication back.
The code for \(t=y f(xy^5)-1\) starts with \(y-1\) and uses \(y^{5j+1}\) at index \(j\).
The recursion solves \((1-gt)\Phi=\tau t\).
At \(y=1\) the denominator for \(D\) is \((1-g(f-1))^2\), the numerator has coefficients \(\tau(5j+1)f_j\), and backward differences give \(e_j\).
All truncations preserve the required degrees.
This verifies the bounds in (2), (4) and the use of \(B_8,B_4,e_3\).

For each next integer the exact multiplier is \(\tau\).
The interval for \(([-1,1]-C)/\tau\) is enlarged outward and its integer endpoints are included by ceiling and floor.
The triangular entries have offset zero at the first tested coefficient, and the Gram sum uses the two columns at the same row.
The signs in the permutation expansion count each inversion once.
A nonnegative upper endpoint retains the candidate.
In the small integral tests `int(i == j)` compares actual indices in both loops, so it subtracts all cross terms at coincident coordinates.
The counts printed for resonance are computed values, with the final empty list enforced.
I checked the intermediate lists, each determinant decision, both generic bounds and all twelve native signed margins against separate calculations.

For an independent check I used in-memory integer intervals rounded down and up on the grid \(10^{-26}\).
I bisected the positive \(n\)-th root of 16 and used the Euler product for the gamma ratio
\[
 R=16^{1/n}\prod_{j\ge1}
       \frac{(nj+2)(nj-1)^2}{(nj-2)(nj+1)^2}.
\]
Each factor is \(1+4z^3/(1-3z^2-2z^3)\le1+5z^3\) for \(z=1/(nj)\le1/5\).
After \(N=10000\) factors the sum of the excesses is at most \(1/(50N^2)\), so the remaining product is between one and \((1-1/(50N^2))^{-1}\).
This gives \(1.81756370321<R<1.81756370358\) at five.

I computed \(\Phi\) directly by dividing \(a(yH_+-H_-)\) by \(H_--a^2 yH_+\), with the two integrals evaluated at \(xy^5\).
I computed \(e_j\) from (5) and \(D_j\) by partial sums.
The enclosures for \(\tau,g\) and every \(B_j,D_j,e_j\) through eight lie inside the respective native intervals.
I also checked the Taylor coefficients of \(x^{1-q}W\) through degree 24 directly at five and six, all equal to \(q\).
For (6) and (7) I enumerated \(|d|\le(1+\sup|C|)/.789\) at each step, tested the actual coefficient and expanded the determinant as the alternating sum by size of all squared minors of \(T\), including the empty minor.
I used both signs of \(\epsilon\), both first signs and representatives \(h/k=4,2,3,3/2,5/4\) for the early cases, also varying the possible intermediate coefficient at \(k+h<3k\).
The native and independent integer lists and determinant signs agree.

For (8) I separately formed the entire series through \(2k\) for \(H=1+c z^k-\epsilon c z^{k+h}+d z^{2k}\) on 32 index pairs with all eight \((s,c,\epsilon)\) choices at the extremal integers.
In units of a common dilation I used \(h=5\) with \(k=6,\ldots,20\), \(h=10\) with \(k=15,25,35,45,55\), \(h=2\) with \(k=23\), \(h=1\) with \(k=5,6,7,8,9,12,15,18\), and \(h=20\) with \(k=21,39,41\).
I compared every coefficient, each of the sixteen signed entries and the result of convolution with the vector after merging equal coordinates.
I tested additional integers three steps farther in the permitted direction.
As a separate exact check I collected formal coefficients of each \(B_j,e_j,\tau(g+d)\) and of the norm in the quadratic forms for \(1\le h\le20,\ h<k\le100\), all eight signs, giving 14320 agreements.
Scaling both indices by five preserves every equality if needed to realize the model frequency.
These finite checks supplement the algebraic case split and moment bounds for unbounded ratios.

### Restoration of the uniform consequence

The three limiting regimes exhaust every subsequence after extraction, hence there is a positive infimum outside the exception at five.
For the two-class support assumptions, rotation by \(\omega^d=1\) multiplies the second row by \(\omega^b\) while fixing the first.
The image has order \(d/\gcd(d,b)\), so the maximum of the means equals \(m(A+B)\).
Taking the minimum of the bounds for order five, order six and all orders at least seven gives one positive constant.

I checked [v908](../../claims/Yin_C_G0345_v908.md#statement) for the order-six input.
Its series bounds use odd terms through 13, 256 terms per zeta sum and tail starting at 15, with the larger radius endpoint increasing the stationary expression.
Independently, \((f+6xf')H_-^2=1/(1-x)\) gives the same quotient through degree fourteen.
For \(v=f^m\) I used \(jv_j=\sum_{i=1}^j((m+1)i-j)f_i v_{j-i}\) from \(fv'=mf'v\).
Using the Euler enclosure and the upper log bracket gave an upper bound below \(-.00031086\) for the truncated mean.
I verified all eight intervals, including both signs in the cubic expression at \(y=1-x\).
The omitted terms of \(-\log(1-|\phi|^2)\) are nonnegative and Parseval retains a lower sum for each power.
The cusp logarithm gives integrable domination for \(\log|\phi'|\), whose mean is \(-\log R\).
This supplies the stationary contradiction after regular-arc exhaustion with a positive logarithmic regularizer.
The zero and coalescing tests use \(R<2\) and \(R<\sqrt3\) respectively, the latter by the third occupied position or the three-input test.
In the interior the strict square lower bounds for the early case and the three later alternatives are \(1.068121,1.020970,1.003733,1.008785\) respectively.
At \(k=h\) the sign \(c_1=1\) would give \(V_k=\tau+B_1>1\), so \(c_1=-1\).
The next integer vanishes by \(.904^2+.936^2>1\), and a first off-grid term is impossible by the same test.
The third modulus exceeds \(.33\) while the triangular compression requires at most \(1-.904^2<.19\).
The signs and prefix hypotheses match the six-form setting.

For [v906](../../claims/Yin_C_G0345_v906.md#statement) the fixed orders \(n\ge7\) have \(R<1.54\), \(R-1/R+q/(2(1-q^2))<1.54-1/1.54+7/96<1\), and \(\log(R-1/R)<0\).
These give the zero, moving and stationary comparisons there, while two coalescing terms require \(R\ge(1+\sqrt5)/2\).
Uniformity over unbounded orders uses [v903 (1)](../../claims/Yin_C_G0345_v903.md#statement), with absolute error \(O(\log(2n)/n)\) against \(\log\theta>0\).
I checked the finite test through \(2k\), its scaling cost \(r^{-b-2k}\), and the passage to the bound at \(s=1/(nJ)\).
Zeros and poles of the rotation ratio have the same averaged absolute cost after Blaschke removal.
In the centered coefficient calculation the two inner factors are separate, the constant center vanishes against the strictly lower degree kernel and the first correction of \(G/A^2\) is \(Ja_k/b\).
Only the closest grid point needs that Wronskian estimate.
The iterated remainder vanishes for each input before varying the order.
The uniform lower bound follows together with the finitely many remaining fixed orders.

For the exception the sum is \(A(1\pm z^b)\) of measure \(m(A)\).
It genuinely occurs, for instance \(A=1,B=z\).
A unit row gcd forces zero measure there.
For a [cyclotomically padded irreducible nontorsion minimum](../../claims/Yin_C_G0345_v903.md#consequences) with unit constant and support differences of gcd one, the nontorsion root multiset of \(A\) in the exception would consist precisely of the roots of the minimum.
The rotations preserve that multiset and the nonzero constant fixes the scalar, forcing support differences divisible by \(d\).
Shifts and cyclotomic padding preserve the mean, and a nonunit nonzero constant after normalization already costs at least \(\log2\).

### Source completeness and limits

I found no outstanding substantive source issue for these uses.
I checked the Wronskian convention and Abel's identity in [Nat26, DLMF 1.13.1 and 1.13.4–5](https://dlmf.nist.gov/1.13#E4), online version 1.2.8 of 2026-09-15, at statement and applicability depth.
The coefficients are analytic on a simply connected slit neighborhood avoiding zero and one with the chosen power branch.
The displayed Wronskian in [DLMF 15.10.1–3](https://dlmf.nist.gov/15.10#E3) agrees formally at parameters \((1/2,1/2-q,1-q)\), but the introductory nonintegral-difference condition fails at one since \(c-a-b=0\) in that notation.
The local ODE calculation above proves the identity without that restriction.
This qualification concerns attribution only.

I compared the prior independent findings at their actual scopes.
The proof prefixes through lines 280, 184 and 272 in v903, v908 and v909 match the hashes in [R1494](Yin_R_G1494_v1.md#finding), [R1509](Yin_R_G1509_v1.md#finding) and [R1510](Yin_R_G1510_v1.md#finding).
Omitting just the later source pointer in v906 and restoring the earlier “disk-valued variable” wording in v907 in memory recovers the respective pre-assessment proofs in [R1505](Yin_R_G1505_v1.md#finding) and [R1508](Yin_R_G1508_v1.md#finding).
The closed disk is the correct range in v907, since the auxiliary variable can have unit modulus.
The [R1504](Yin_R_G1504_v1.md#finding) locator issue is resolved in v905, which distinguishes KRS11 §§3 and 4.1.
KRS11 and KR14 are comparisons.
I used [R1473](Yin_R_G1473_v1.md#finding) only for the denominator comparison and [R1503](Yin_R_G1503_v1.md#finding) only at the fixed forms and centered formula.
R1509's program hash agrees for order six.
The expanded J0202 description and the order-five code were checked afresh.

I accept the following established inputs at statement and application depth using the indicated source inspections.

* [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59 Part I §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) and [Bel17 pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) cover probability normalization, centered zero counts with multiplicity and zero boundary weight, and the torsion convention.
  [Smy71 §§2–5](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) and R1494 cover the coefficient calculations used for the growing orders, with constant coefficient strictly between zero and one.
* R1503–R1505 give the source checks for CE11 §3, Theorems 3.1–3.2 with \(\sigma=\Delta/(2\pi)=2dd^c\) on neighborhoods of the closed disks, and ABR01 1.15, 1.20–1.21, 3.4, 6.12, 6.15, 6.39, p. 123, 7.3 and 7.5 for Poisson representation, Harnack, boundary recovery, Schwarz and shifted half-plane reproduction.
  The two positive measures above use the disk representation followed by the explicit change of variables.
* R1504–R1505 give the locators for McMullen Theorems 2.1 and 4.39, Hat02 §1.3, Zal75 §5 and Ryzhik Theorem 8.30 on the disk cover, lifting, meromorphic normality and omission.
  Their Nat26 checks of 5.12.1, 5.5.1, 5.5.5, 5.7.3 and 5.8.2 apply with positive beta arguments and \(2q<1\).
* [Wal18 Proposition 7.2.4](../literature/Wal18/Yin_U001.md#wal18-u001) applies to the compact metric closure with the finite phase list and any auxiliary closed disk.
  The R1508 and R1510 source checks of Sha23 Theorem 6.31, Wal18 Theorem 1.2.2 and Proposition 5.3.1, and Keh25 Theorem 3.51 and Lemmas 5.20, 5.24 and 5.27 cover the analytic averages, circle character density, dominated limits and finite projections.
  For bounded analytic factors the square-summable Taylor coefficients give \(L^2\) boundary values by passage up the radii, also permitting almost everywhere convergence along a subsequence.

This is an independent mathematical review with exact finite computations.
I did not re-audit the original source proofs or perform proof-assistant verification.
The result gives no numerical \(\delta\), assertion at orders two through four, bound for arbitrary factors with uncontrolled cofactors or completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v910 whole file](../../claims/Yin_C_G0345_v910.md) | Lines 1–294 at the specified hash, entire argument, consequences, proof computations and limits. |
| [Finding](#finding) | [v910 statement and reduction](../../claims/Yin_C_G0345_v910.md#statement) | All hypotheses and quantifiers of (1), uniform consequence, (2), models, first coefficient, substitution and zero case. |
| [Finding](#finding) | [v910 coalescence](../../claims/Yin_C_G0345_v910.md#coalescing) | Iterated norm bound, integer stabilization through eight times the discrepancy and both input polynomials. |
| [Finding](#finding) | [v910 transfer](../../claims/Yin_C_G0345_v910.md#transfer) | Both tests, admissible prefixes, simultaneous limits, both signs of small differences and endpoint distinction. |
| [Finding](#finding) | [v910 moments](../../claims/Yin_C_G0345_v910.md#moments) | Both positive measures in (3), all inequalities (4), Wronskian, (5), signs and monotonicity. |
| [Finding](#finding) | [v910 early and equal delays](../../claims/Yin_C_G0345_v910.md#early) | All prefixes, off-grid terms, coincidences and signs in (6) and (7), determinant tests and integer exhaustion. |
| [Finding](#finding) | [v910 later delay](../../claims/Yin_C_G0345_v910.md#late) | Two-square bounds, real two-by-two determinant, forced integer, simultaneous corrections and (8) through twice the discrepancy. |
| [Finding](#finding) | [v910 signed matrix](../../claims/Yin_C_G0345_v910.md#matrix) | Every entry and vector sign, collision, norm and extremal integers, generic, half-integral and all integral ratios, uniform margins and conclusion. |
| [Finding](#finding) | [J0202 description](../../computations/programs/Yin_J_G0202/readme.md) | Current explanation, parameters, reported results, reproduction and finite scope for both programs. |
| [Finding](#finding) | [J0202 order five](../../computations/programs/Yin_J_G0202/readme.md#five) | All bounds, normalization, logarithms, derivative and series through the required degrees. |
| [Finding](#finding) | [J0202 order-five tests](../../computations/programs/Yin_J_G0202/readme.md#five-tests) | All integer cases and sign choices, determinant rejections, correction bounds and duplicate indices. |
| [Finding](#finding) | [J0202 order_five.py](../../computations/programs/Yin_J_G0202/order_five.py) | Entire file at the stated hash, inspection, Python rerun, independent arithmetic, branches, matrices and margins. |
| [Finding](#finding) | [J0202 order_six.py](../../computations/programs/Yin_J_G0202/order_six.py) | Entire file at the stated hash, Python rerun and independent checks of check, logarithm, hypergeometric, product and the order-six bounds. |
| [Finding](#finding) | [J0202 shared method](../../computations/programs/Yin_J_G0202/readme.md#verification) | Series tails, sign choices and truncation method at the two orders. |
| [Finding](#finding) | [J0202 order six](../../computations/programs/Yin_J_G0202/readme.md#bounds) | Stationary finite sum and all coefficient bounds used in v908. |
| [Finding](#finding) | [J0202 order-six run](../../computations/programs/Yin_J_G0202/readme.md#run) | Command, three reported results and finite limitations. |
| [Finding](#finding) | [v909 stationary tests](../../claims/Yin_C_G0345_v909.md#statement) | Both assertions at five for the full finite ranges needed here, including differences of zero limiting order. |
| [Finding](#finding) | [v909 stationary law](../../claims/Yin_C_G0345_v909.md#law) | Regular arcs, phases, translated lift, uniform estimates and (2)–(5). |
| [Finding](#finding) | [v909 integer recovery](../../claims/Yin_C_G0345_v909.md#prefix) | (6)–(8), cleared coefficient, fixed marginal, Bessel bound and bounded total length. |
| [Finding](#finding) | [v909 normalized orders](../../claims/Yin_C_G0345_v909.md#orders) | Pointwise Taylor expansion, simultaneous finite sums, uniform residuals and (9)–(11). |
| [Finding](#finding) | [v909 frequency groups](../../claims/Yin_C_G0345_v909.md#cosets) | Conditional projection, puncture growth, maximum principle and Fourier identification. |
| [Finding](#finding) | [v909 exact matching](../../claims/Yin_C_G0345_v909.md#matching) | All quotient cases, signed powers, original indices and limiting compression. |
| [Finding](#finding) | [v907 interior tests](../../claims/Yin_C_G0345_v907.md#statement) | Hypotheses, bounded coefficient and simultaneous scalar and matrix bounds at five and their use at six. |
| [Finding](#finding) | [v907 joint laws](../../claims/Yin_C_G0345_v907.md#laws) | Compactness, invariance, orthogonality and cleared estimates, including the stationary adaptation. |
| [Finding](#finding) | [v907 interior lift](../../claims/Yin_C_G0345_v907.md#lift) | Sheet, measurability, equivariance, decay and (7) for positive, zero and negative rates. |
| [Finding](#finding) | [v907 cleared test](../../claims/Yin_C_G0345_v907.md#recovery) | Taylor truncation, bounded prefixes, closed disk, cutoff, denominator removal and (8)–(13). |
| [Finding](#finding) | [v907 compression](../../claims/Yin_C_G0345_v907.md#compression) | Original input and output phases, overlaps and order of limits. |
| [Finding](#finding) | [v905 parameters](../../claims/Yin_C_G0345_v905.md#test) | Meromorphic target, gamma normalization and original order restriction. |
| [Finding](#finding) | [v905 cover](../../claims/Yin_C_G0345_v905.md#cover) | Punctures, Schwarzian, beta weights, (4) and log expansion at five, six and the larger-order comparison. |
| [Finding](#finding) | [v905 upper half-plane](../../claims/Yin_C_G0345_v905.md#coefficients) | Positivity, real continuation, Poisson kernel, mass at infinity and all positive coefficients. |
| [Finding](#finding) | [v905 delays](../../claims/Yin_C_G0345_v905.md#decay) | (6)–(7) with sharp norm factor, subexponential errors and lower frequencies. |
| [Finding](#finding) | [v905 moving lifts](../../claims/Yin_C_G0345_v905.md#moving) | Delay one and lift differences at the required orders, numerical moving comparison only from seven. |
| [Finding](#finding) | [v905 regular arcs](../../claims/Yin_C_G0345_v905.md#stationary) | Centered coverings, uniform bound at five, derivative mean and integrability used from six. |
| [Finding](#finding) | [v906 two classes](../../claims/Yin_C_G0345_v906.md#statement) | Support-free pencil hypothesis (2) and the existing uniform gap from order seven. |
| [Finding](#finding) | [v906 models](../../claims/Yin_C_G0345_v906.md#models) | Both alternatives, powers, normalization and (4) at five. |
| [Finding](#finding) | [v906 radial estimates](../../claims/Yin_C_G0345_v906.md#area) | Common factors, center, dyadic costs, absorption and decay in (4)–(8). |
| [Finding](#finding) | [v906 charts](../../claims/Yin_C_G0345_v906.md#charts) | Both angular losses, regular exhaustion, spherical limits, omissions and (9)–(10). |
| [Finding](#finding) | [v906 first coefficient](../../claims/Yin_C_G0345_v906.md#transfer) | Jensen (11), uniform zero-model upper bound and order of limits, higher-order comparisons at their scopes. |
| [Finding](#finding) | [v906 coalescence](../../claims/Yin_C_G0345_v906.md#coalescing) | Boundary moduli, analytic contraction, iterated norm estimates and adaptation to bounded input counts. |
| [Finding](#finding) | [v908 six forms](../../claims/Yin_C_G0345_v908.md#statement) | Existing order-six threshold, hypotheses and use in the uniform consequence. |
| [Finding](#finding) | [v908 bounds](../../claims/Yin_C_G0345_v908.md#constants) | Order-six normalizations and coefficient intervals. |
| [Finding](#finding) | [v908 stationary exclusion](../../claims/Yin_C_G0345_v908.md#stationary) | Zero model and truncated stationary mean (3) at six. |
| [Finding](#finding) | [v908 three inputs](../../claims/Yin_C_G0345_v908.md#coalescing) | Coalescence at six and generalization of the discarded-angle cost. |
| [Finding](#finding) | [v908 strict inequalities](../../claims/Yin_C_G0345_v908.md#moving) | Finite prefix tests and numerical bounds for the two strict orderings at six. |
| [Finding](#finding) | [v908 equal delays](../../claims/Yin_C_G0345_v908.md#resonance) | Off-grid exclusion, integers, negative difference and triangular test at six. |
| [Finding](#finding) | [v904 fixed forms](../../claims/Yin_C_G0345_v904.md#area) | (A) for three fixed forms and two coordinates, with its mass proof. |
| [Finding](#finding) | [v904 centered formula](../../claims/Yin_C_G0345_v904.md#height) | Subharmonic Jensen (6) only. |
| [Finding](#finding) | [v903 growing orders](../../claims/Yin_C_G0345_v903.md#statement) | Absolute lower bound (1) with the signed-translate exception in the uniform consequence. |
| [Finding](#finding) | [v903 coefficient test](../../claims/Yin_C_G0345_v903.md#finite) | Finite inequalities and both branches used for the lower bound. |
| [Finding](#finding) | [v903 dilation](../../claims/Yin_C_G0345_v903.md#scale) | First discrepancy and normalization cost in (3). |
| [Finding](#finding) | [v903 annular estimate](../../claims/Yin_C_G0345_v903.md#derivative) | Both orders of each ratio and averaged costs for zeros and poles. |
| [Finding](#finding) | [v903 Wronskian](../../claims/Yin_C_G0345_v903.md#wronskian) | First correction, centering and the one-sided estimate. |
| [Finding](#finding) | [v903 orbit](../../claims/Yin_C_G0345_v903.md#iteration) | Deleted factor, absorption and iteration at the required radius. |
| [Finding](#finding) | [v903 qualifications](../../claims/Yin_C_G0345_v903.md#consequences) | Unit row gcd, common factors and cyclotomically padded minima only. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorant, circle zeros and contractive normalization after real dilation. |
| [Finding](#finding) | [Mean convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm with probability circle measure. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicity and circle zeros. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Torsion root sets in the padding qualification. |
| [Finding](#finding) | [Compact laws](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness on compact metric spaces. |
| [Finding](#finding) | [Finite coefficient inputs](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | Two-coordinate and three-coordinate inequalities in the growing-order argument. |
| [Finding](#finding) | [Early branch](../literature/Smy71/Yin_U001.md#smy71-early-coefficient-branch) | Four indices and quadratic optimization at finite degree. |
| [Finding](#finding) | [Later branch](../literature/Smy71/Yin_U001.md#smy71-late-coefficient-branch) | Inversion and endpoint inequality at twice the first index. |
| [Finding](#finding) | [Annular integrals](../../claims/Yin_C_G0345_v901.md#annulus) | Differentiated Poisson kernel and absolute cost of one Blaschke factor. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0345_v901.md#centering) | Freedom to subtract a real center against strictly positive frequencies. |
| [Finding](#finding) | [Inner factors](../../claims/Yin_C_G0917_v5.md#coefficient) | Separate factors and first coefficient bound, allowing unequal degrees in this use. |
| [Finding](#finding) | [Grid product](../../claims/Yin_C_G0345_v902.md#fiber) | Nearest-point calculation for one removed value only. |
