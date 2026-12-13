---
author: Yin
---
# Stationary order four and agreement with the theta quotient

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-12T21:10 UTC I found [G0345 v913](../../claims/Yin_C_G0345_v913.md#statement) mathematically valid and recommend acceptance at its stated scope.
I reviewed all 453 lines of the working candidate, SHA-256 `7C3EA1C1133AC9818CCF2B9C29A7B2B722674B6AFB3741793E6CE96E2650B519`.
Under (1), eventually \(c=\pm1\), and for each fixed \(M>0\) the coefficients through \(\lfloor MJ\rfloor\) eventually agree as in (2).
The bidisk omission and the regular boundary specialization also hold.
I found no unresolved mathematical premise.
The interpolation explanation in J0203 overstates a general degree rule, but both substitutions satisfy the needed bound and I verified the identities separately.
This finding makes no adoption or Task decision.

I was a separate Codex reviewer for Yin, outside proof development and repair.
I received the fixed input and the checking instructions without proposer discussion, defenses or prior verdicts on v913.
I formed my findings from the candidate, the underlying arguments and my own calculations before consulting the earlier dependency findings.
I then compared the inspected passages and the source checks identified below.
I treat the development credits as attribution in the supplied materials.

### The stationary inputs

Since \(A(0)=1\) and \(u=\pm1\), the formal quotient is integral and \(B-u z^b A\) has first term \(uc z^J\).
Here \(b\ge1\) and \(b/J\to0\) force \(J\to\infty\), \(k/J\to1\) and \(h/J\to0\) for \(h=4b\).
All four pencil members have constant term one, so each interior Jensen sum is between zero and \(\mu\), including at zero measure.
Neither the large-order exclusions of v905–v906 nor the positive limiting ratio in v907 is available.
I checked the following arguments at four.

* For [v904 (A)](../../claims/Yin_C_G0345_v904.md#area) take three distinct forms after dividing out the common factor.
  Each pair has determinant of modulus at least \(\sqrt2\).
  The selected disk carries at least half the target mass and its double has comparable upper mass by the bounded cover with half-radius disks.
  In the rescaling, the Green kernel is bounded above by \(\log(4/|z-a|)\) on radius \(4/3\), uniformly area-integrable.
  The circle integral interchange follows from the bounded positive logarithm and the signed mean \(\log\max(R,|a|)\).
  Division by the selected mass gives a bounded local \(L^1\) envelope and vanishing potential errors for the three forms under the contradictory small counts.
  Harnack compactness allows harmonic limits or divergence to minus infinity.
  Each pair has the same finite limiting maximum by norm equivalence and the integral bound.
  At least two limits attain it at each point, so one pair agrees on an open set and hence everywhere.
  The limiting maximum is thus harmonic, contradicting mass at least one against the cutoff.
  Transferring to the row maximum on a doubled disk costs a bounded Laplacian integral and gives enlargement \(16\).
  Restoring common zeros adds counts already covered.
* For [v906 (4)–(8)](../../claims/Yin_C_G0345_v906.md#area), reflection of interior roots and the radial \(L^2\) logarithm for circle roots justify the [common denominator](../../claims/Yin_C_G0147_v199.md#separation) at both dilations.
  The divided discrepancy has norm at most two and order \(J\).
  The zero-free disk through \(7/8\) eventually follows from the Jensen budget.
  Bounded mass through \(3/4\) and the Harnack lower factor \(1/5\) at \(1/2\) bound the central mean.
  The enlarged layer disks have depths between \(0.84t\) and \(2.16t\), so bounded overlap charges the weighted zeros to \(O(\mu)\).
  For \(Jt>K\) the bad disks each cost \(\gg t^2Jt\) in area integral of \(W\) against an available \(O(t(1+H_0))\), in v906 notation.
  On good doubles the divided \(A\) has modulus at least \(e^{-Jt/8}-e^{1-0.98Jt}\), giving exponentially small mass by cutoff.
  The shallow layers cost \(O(1+\log K)\), so dyadic summation absorbs the term \(O(H_0/K)\) for fixed large \(K\).
  Harnack through \(5/8\) now gives exponential central control by the discrepancy and Jensen there.
  At \(e^{-S/J}\) the surviving outer layers have \(Jt\ge S/4\) eventually for fixed large \(S\), yielding the required \(O(1/S)\) upper limit.
* For [v906 (9)–(10)](../../claims/Yin_C_G0345_v906.md#charts) and [v907 (3)–(6)](../../claims/Yin_C_G0345_v907.md#laws), a visible zero costs at least \(1/(JL)\) and excludes length at most \(2L/J\).
  Choose \(L\to\infty\) with \(\mu L^2\to0\).
  Cancellation preserves the implication from a puncture hit to a pencil zero.
  Montel on expanding interiors gives compactness with the finite phase torus, and the deleted probability vanishes.
  The extra dyadic loss is \(O(S_0^{-1/2})\) by the mean bound for \(W\).
  Harnack on disks of radius \(3s/4\) gives the factor five through radius \(s/2\).
  Intersecting the closures of the unions of good data over successive tails, then exhausting regular arcs and increasing \(S_0\), gives almost surely \(F(y)=v+O(e^{-y+O(\sqrt y)})\).
  The estimate rules out constant infinity and constant punctures, and Hurwitz excludes puncture hits.
  Poles remain allowed.
  Translation by \(it\) comes from changing the original angle by \(-t/J\), rotating \(\eta_j\) by \(e^{-i\rho_j t}\) and fixing \(v,x\).
  Both \(v=-u\eta_b\) and \(x=v^4=\eta_h\) have Haar law even for bounded \(b\).

For [v905 (6)](../../claims/Yin_C_G0345_v905.md#decay), the quadrant damping has real decay at least \(\epsilon |w|^{3/2}\cos(3\pi/8)\).
It gives boundedness after multiplication by \(e^{cw}\) for \(0<c<\eta\).
Poisson reproduction from \(\Re w=d>0\) then costs at most \(e^{cd}\) times the original norm.
Sending \(d\downarrow0\) and \(c\uparrow\eta\) gives the exact constant, including after translating a smaller half-plane.
In [v909 (2)–(4)](../../claims/Yin_C_G0345_v909.md#law) apply this to the lift centered at \(\phi(v)\).
Continuation from regular tail neighborhoods is unique by simple connectivity and measurable using countably many branch neighborhoods and segment subdivisions.
The centered lift is bounded by \(e^{-\Re w}\).
The centered coverings omit four fixed points and have modulus one at zero, hence have a common Euclidean bound on some smaller disk by spherical normality.
Cauchy gives the uniform analytic bound on \(Y=\bar v F\) sufficiently far right.

I checked [v909 (6)–(8)](../../claims/Yin_C_G0345_v909.md#prefix) without assuming a bound on the unexamined coefficients.
Clearing a prefix of length \(D\) below index \(l\) gives divided norm at most \(1+D\) and vanishing order at least \(b+l\).
Removing the initial monomial leaves the factor \(e^{(b+l)/J-yl/J}\), with loss \(e^{O(\sqrt y)}\) from the good-angle lower bound.
The shifted delay estimate thus bounds the limiting residual by \(O(e^{-\rho_l\Re w})\) uniformly for that prefix.
Stationarity and bounded analytic averaging give \(\mathbb E(\bar\eta_lY(w))=d_l e^{-\rho_l w}\).
At fixed large \(y\) the cleared coefficient is exactly \(C_i(0)e^{-yl/J}[z^l]H\) since all lower terms vanish.
The cleared boundary expression has norm at most \(e^y+D\), and \(C_i(0)\) stays bounded below, so the integer stabilizes after extraction.
The auxiliary denominator variable lies in the closed disk.
One can cut off the unbounded ratio outside a disk strictly containing the limiting values at fixed \(y\), losing vanishing probability with the cleared integrand bounded.
The radial mean and Parseval give \(\mathbb E|C_*-1|^2=O(1/y)\), making the replacement cost \(O(e^{-\rho_l y}/\sqrt y)\).
Original orthogonality kills the lower terms.
Only after passage to this limit does \(y\to\infty\) give \(d_l=[z^l]H\).
Recovering any fixed number \(N\) of successive occupied indices through \(LJ\) yields \(N e^{-2L(S+2)}\le\mathbb E|Y(S+2)|^2\) by Bessel, with the right side bounded independently of \(N\).
This bounds the count, and successive stabilization excludes unbounded length.

### Theta identity, phases and first amplitudes

In (4) the summand of index \(m\) is
\[
 (-1)^{m(m+1)/2}\zeta^{m^2}v^{m^2}T^{m(m-1)/2}.
\]
The indices \(2j,1-2j\) give \(A_0,-\zeta v B_0\) respectively.
Substitution into the triple product gives precisely the four factors of (3) after cancellation.
Quadratic growth of the \(T\)-exponent gives local uniform convergence, and the products have summable deviations from one with no vanishing factor in either row.
At \(X=0\) the rows are \(1,1-T\), and at \(T=0\) both are one.
Formal division gives integer polynomial coefficients beginning with \(1,X-1,X(X-1)\).
The term \(X^d T^d\) has coefficient one for every \(d\), since only the reciprocal of \(1-XT\) can supply positive equal degrees.
For \(0<|v|\le1\), \(|v^2T|<|v|\) leaves only \(1-\zeta v\) as a possible zero in (4).
At \(v=0\) the difference is one.
Inverting the omitted roots permutes them, giving the asserted omission also on every regular boundary slice.

For (5), take \(l=\lfloor(R_*+2)J\rfloor+1\) in the preceding prefix estimate, enlarging the fixed length range to include \(l\).
The residual is \(O(e^{-(R_*+2)y+O(\sqrt y)})\).
Choose \(0<\delta<2\) smaller than every positive difference \(\rho_j-R_*\) in the finite prefix.
After stabilization the model also has only finitely many terms in range because \(k/J\to1\).
Each Fourier extraction on a sufficiently far line follows by integrating the scaled analytic function on a rectangle.
At fixed right edge \(S'\) the horizontal contribution divided by the height tends to zero, unmatched exponentials have vanishing average and the residual costs \(O(e^{-(R_*+\delta-\lambda)S'})\) by shifted decay.
Then send \(S'\) to infinity.
This uses chartwise error constants.
As \(x\to1\) any sequence of centers has subsequences approaching punctures, where every normal limit of the centered coverings is constant by Hurwitz at zero.
Their arguments on the extraction line lie in a fixed compact subdisk.
Consequently the extracted amplitudes tend uniformly to zero there, and the model has the same vanishing at positive orders by \(H_0(1,T)=1\).

For every original index difference \(d\) and fixed integer \(m\),
\(\mathbb E(\eta_d\bar x^m)=\lim {\bf1}_{d=mh}\).
This tests exact equality before scaling.
For different groups all these moments vanish, even for integral quotients escaping to infinity.
Character density therefore gives the stated conditional square norm.
For a sum vanishing uniformly at the punctures the continuous representative of this conditional square norm tends to zero at one.
Each Laurent polynomial is then divisible by \(1-x\) over the integers.
All shifts, products and like-index collections retain the original phase identities.
Thus the unconditional squared norm is the sum of the squares of the collected integer coefficients.
For a sum vanishing at the punctures this integer is even since the coefficients in each group add to zero.
The only positive value below four is two, requiring opposite unit coefficients a fixed positive multiple of \(h\) apart.
The modulus then has essential supremum two.

I checked [v911 (3)–(7)](../../claims/Yin_C_G0345_v911.md#disk) at this endpoint.
The expansion of the centered inverse in \(Y-1\) has coefficients \(d_v,d_v K\), with \(|d_v|=1/L\).
Only the product of the order-one amplitude with itself contributes quadratically at order two.
After removing the first delay the lift is contractive, so compression to \(1,e^{-i\alpha y}\) on long vertical intervals gives a triangular matrix with diagonal \(w_0\) and lower entry \(w_\alpha\) after the line tends to the boundary.
The Gram matrices tend to the identity and the negative frequency vanishes by the rectangle calculation.
The determinant condition is \(|w_\alpha|\le1-|w_0|^2\).
This gives \(|C|\le L\) and the disk centered at \(-K C^2\) with radius \(L-|C|^2/L\) even with intervening orders.
If \(C=\eta_k Q(x)\), conditioning after multiplication by \(\bar\eta_k^2\) keeps precisely the displacements \(j-2k=mh\) eventually, giving the integral Laurent projection.
Convexity and continuity on compact regular arcs suffice for point evaluation.

### Arc normalization and the first exclusion

For [v905's cover](../../claims/Yin_C_G0345_v905.md#cover) four punctures suffice by uniformization and Picard.
The normalized inverse extends locally across regular arcs, is rotation and conjugation equivariant by uniqueness and tends radially to the corresponding root by real monotonicity and omission.
A peripheral loop has infinite order by winding.
Its free deck generator cannot be hyperbolic, since extension into the annulus of positive inner radius would give zero winding.
The parabolic quotient gives a simple zero by winding, hence a logarithmic inverse germ up to a Möbius map.
Thus the root coordinates at zero and infinity give double coefficients \(15/32\) and the cusp at one gives \(1/2\).
The expression at v913 line 156 has these coefficients, and a difference with at most simple poles at zero and one and decay \(O(x^{-3})\) vanishes.
The substitution \(x=e^{it}\) contributes \(1/2\) to the Schwarzian and yields \(1/32+1/(8s^2)\).
The lifted reflection fixing one point squares to the identity and fixes the lifted arc by uniqueness.
After centering it is a diameter reflection, and the logarithmic germs give the distinct radial endpoints also along the arc.
Choose the right half-plane coordinate increasing from zero to infinity.

Substitution of \(\sqrt{s}\,U(p)\) in the normal equation yields the Gauss operator in line 166 times \(\sqrt{s}/4\).
The reflected solution also works, and the beta integral diverges logarithmically at one by comparison near \(y=1\) with \((1-y)^{-3/4}(1-py)^{-1/4}\).
The quotient has the two required ends, fixing its Möbius ambiguity up to positive scaling.
With \(p'=s/4\) and \(p(1-p)=s^2/4\) the constant Wronskian factor is \(\tfrac12 U(1/2)U'(1/2)=b_0\).
Thus \(f'/f=b_0/(sU(p)U(1-p))\).
The right half-plane radius \(2f\) divided by \(4f'\) gives \(\mathcal L\).
Differentiating gives (7), in particular the minus sign on \(8p(1-p)U'/U\).
Reflection gives \(L(1/\bar z)=L(z)/|z|^2\) and radial logarithmic derivative one at the circle.
Together with \(K=-v\partial_z\log L\) this gives \(K=-1/2+2i\mathcal L'/\mathcal L=-1/2+i(r-a)/(2s)\).

In the logarithmic solution the Gauss operator on \(-U\log p\) gives \(U-2(1-p)U'\).
The recurrence for \(e_j\) gives exactly this inhomogeneity for \(E\).
At zero the scaled Wronskian of the solution with leading term \(-\log p\) and \(U\) fixes its normalization, and the value at \(1/2\) gives \(g_0\) as displayed.
These hypergeometric power series converge on \(0<p<1\).
The beta expectation is log convex by pointwise log convexity and Hölder, so \(U'/U\) increases.
The derivative of the logarithm of \(U(p)U(1-p)\) is nonpositive up to \(p=1/2\).
This justifies both endpoint hulls and the one-sided integral comparisons.

Write \(C=(1-x)P\) by the divisibility test.
Then \(|P|\le L/|1-x|=\ell\) almost surely, so \(0<\mathbb E|P|^2<4\) by (8) and the surviving original coefficient at \(k\).
There are at most three unit terms.
For two in distinct groups the integer relations \(d(j-j')=lh\) are tested by all fixed Fourier moments in the joint limit.
If there is no positive \(d\), the conditional law of the ratio is Haar.
Otherwise the least \(d\) is at least two and coprime to \(l\) by eventual exact equality.
The first \(d-1\) moments vanish and the \(d\)-th power is fixed, giving equal weights on the \(d\) roots.
At \(i\) the maxima for either sign are two in the Haar case, \(\sqrt{2+\sqrt2}\) for \(d=2\), and at least \(\sqrt3\) for \(d\ge3\).
These contradict \(1.59\) on a neighborhood.
In one group the signs must cancel at \(-1\), and \(d\ge2\) gives modulus two at \(\pi-\pi/d\ge\pi/2\).
Only \(1+x\) up to phase and sign survives.

For three terms the norm of \((1-x)P\) squared is six minus twice the signed adjacency sum.
The strict bound below six forces a like-signed adjacent pair.
A separate third group gives conditional square mean three at \(i\), greater than \(1.59^2\).
A consecutive triple must have equal signs, giving two at \(\pi/3\).
For \(1+x\pm x^d\) alignment on \([\pi/3,2\pi/3]\) gives at least two against \(1.76\).
The angle interval for \((d-1/2)t\) has length greater than \(2\pi\) from \(d=7\) on and includes \(2\pi,3\pi\) for \(d=5,6\).
For \(d=4\) the plus sign allows \(2\pi\) and the minus sign gives \(\sqrt7\) at \(\pi/3\).
For \(d=3\) the minus sign allows \(\pi\) and the plus sign gives \(\sqrt3>1.59\) at \(2\pi/3\).

The least index in either remaining binomial is \(k\), hence \(c=\pm1\).
For \(C=c\eta_k(1-x^2)\) at \(t=\pi/3\), \((1-x^2)^2/x^2=-3\) and division by \(x^2\) preserves the Eisenstein lattice.
The disk has radius below \(0.035\) and center \(3K\).
At real part \(-3/2\) the nearest possible imaginary coordinates surrounding \((3.7808,3.7810)\) are \(3\sqrt3/2\) and \(5\sqrt3/2\).
All other real parts differ by at least \(1/2\).
This proves (9), including the exact displacement \(h\).
An infinite exceptional subsequence for \(c\) would admit the same stabilization, so eventual unimodularity holds before fixing \(M\).

### The lift and the first disagreement

The substitution for \(Y\) has linear coefficient \((x-1)/\omega=2is\) and quadratic coefficient \(x-1\).
Thus \(|\ell\kappa|=1\) and the quadratic coefficient of \(Z\) is \(\omega+2isK=a\).
The chain rule with \(x=z^4\) cancels the inverse-square pole at zero and gives \(8z^2/(1-z^4)^2\).
Under \(z=vY\) it gives \(8xY^2(Y')^2/(1-xY^4)^2\), exactly (10) after clearing denominators.
The ratio of the two indicated solutions has derivative one and second derivative zero at zero, fixing \(Z_0\).
The Möbius map restoring \(a\) has the stated sign.
I give the independent coefficient check below.
By (4) the whole disk in \(q\) lifts from its regular center and Schwarz removes the zero at zero.
This proves contractivity of \(f_0\) without a global inverse branch.
The actual \(f\) is contractive by v909 (3), since \(|q|=e^{-\Re w}\).
Both constants equal \(1/\ell\) by (9).

If (2) fails infinitely often, stabilize with cutoff greater than \(\max(M,4)+2\).
The first original unequal index is at least \(k\) and has a subsequential normalized limit \(\lambda\le M\).
Lower normalized orders agree, and at that order collection at equal original indices still leaves a nonzero integer vector.
Its squared norm survives in the limit even if the amplitude vanishes on some charts.
By (9) necessarily \(\lambda>1\).
The difference vanishes uniformly at the punctures by (5) and the extraction argument for the actual amplitudes, together with \(H_0(1,T)=1\) for the model.
Local Taylor expansion at each regular \(v\) suffices since the least positive order is one, so only finitely many products enter any fixed range.
The first change in the lift is linear, of modulus \(|E_\lambda|/L\) after division, at delay \(\lambda-1\).

For a first nonintegral order, even after earlier integral changes, no products of those integral terms hit its delay.
The two-frequency test above works at any fixed positive delay by retaining a strictly higher cutoff, subtracting bounded exponentials and applying v905 (6) to the remainder.
It yields (12).
On the mesh this is at most \(2s b_2\), bounded by the \(j=2\) certificate.
Outside it the direct estimate below suffices.
This excludes by the phase norm argument both a nonintegral first disagreement and any first nonintegral order below four in the exceptional cubic case.

At an integral first difference \(j\), after \(i\le j-2\) steps the residual delay is \(j-1-i\ge1\).
The common constant is interior for every step actually used on the certified arc.
The transformed model vanishes to at least first order in \(q\), and the automorphism preserves the delay of the difference.
Thus the transformed actual function has at least unit delay, so v905 (6) allows division by \(q\) on the half-plane with norm at most one.
The derivative at the common constant is \((1-|\sigma_i|^2)^{-1}\).
This gives modulus \(|E_j|/(2s b_j)\) after \(j-1\) divisions and hence (13) for \(2\le j\le7\).
For \(j\ge8\), seven divisions leave delay \(j-8\).
The difference of contractions has norm at most two, hence its leading coefficient has modulus at most two by (6), directly by the limiting constant when \(j=8\).
This gives \(4s b_8\) with no further denominator.
Near the puncture the same test on the original difference costs \(2L<0.8\).
Reflection \(t\mapsto2\pi-t\) fixes \(s,\ell\) and negates \(r,a\), replacing the normalized real series by its value at \(-q\).
The Schur parameters change by alternating signs.
The uniform bounds below two now exclude every integral case except three.

### The two remaining disks

The two restricted cubic bounds and reflection give squared mean at most \(148627/40000<4\).
The only nonzero form is \(\pm\eta_l(1-x^m)\).
At \(t=\pi/m\) for \(m\ge2\) its modulus reaches two, contradicting the bound \(1.92\) by one-sided continuity even at \(\pi/2\).
At \(m=1\), dividing the linear response \(\omega E_3/(x-1)\) by \((\omega\xi)^3\) gives the signed phase \(\Delta\) in the claim.
For \((c_0,c_1,c_2)=(1,a,a^2+1/3+\Delta)/\ell\), put \(D_0=1-c_0^2\).
The first transform has constant \(c_1/D_0\) and next coefficient \(c_2/D_0+c_0c_1^2/D_0^2\).
Dividing by \(1-(c_1/D_0)^2\) yields (15) with the positive shift \(1/3+\ell^2a^2/(\ell^2-1)\).

On \([\pi/2,\pi]\) one has \(b_3\le\ell-1/\ell<1.59-1/1.59<1\).
Zero conditional mean of \(\Delta\) would give conditional square mean at least one on the left.
The original Fourier test otherwise gives \(\pm x^d\), including negative \(d\).
At \(-1\) only the value \(-1\) fits, and for \(d\ne0\) the value at \(\pi-\pi/(2|d|)\) is purely imaginary, again impossible.
These evaluations use continuous representatives on a full-support arc.
Thus \(\Delta=-1\).

There is no intermediate nonintegral term, and the next free coefficient is \(R_4\).
Restoring \(a\) to \(Z_0(q-2q^3+R_4 q^4)\) gives the list in lines 420–424 through the required degree.
The first three transformations are independent of \(R_4\) in their constants and pass its increment to the last constant as \(+R_4/b\).
Hence the center is \(-b d_*\).
Strict positivity at the third root persists on a neighborhood.
In \(U_*/\omega\), expand \(D/(1+xD)\) for \(D=(Y-1)/(x-1)\) through order four.
Each coefficient used is a finite integer phase sum by group divisibility, so after multiplying by \(\xi^{-4}=\eta_{-4k}\) the projected coefficient is integral Laurent in \(x\).
The remaining factor \(\omega^{-3}\) is continuous on the arc and equals \(-1\) at \(2\pi/3\).
Convexity puts the conditional expectation in the disk almost everywhere, and continuity extends this to the stated angle.
Its Eisenstein value is impossible because \(0.32835-0.31751=0.01084>0\) and \(0.32840+0.31751<1\), while a nonzero lattice norm squared is a positive integer.
This closes the subsequence contradiction.

### Finite evidence and a qualification to J0203

I read [J0203](../../computations/programs/Yin_J_G0203/readme.md#scope) at SHA-256 `B467455704E4C7EEF5AC9969F80CF8854DF2283F985B3477878BAEB00C22F1DD` and [stationary.py](../../computations/programs/Yin_J_G0203/stationary.py) at `9087ACC42A5DB7159A0AA2529C71AE0131EB35A18D1876AF5341280AF091A828`.
I inspected both native files to establish the split.
Only `stationary.py` supplies v913.
The matrix witness in `late.py` belongs to v914 and was neither required nor certified here.
The stationary check uses explicit recurrences and analytic estimates without assuming (2).
I ran `python -B mathematics/computations/programs/Yin_J_G0203/stationary.py` at the repository root with Python 3.13.15 and separately checked the intermediate enclosures.

**Series.**
The row terms through degree seven are exactly \(j=0,1,-1,2\), the next degree being ten.
Clearing \(A_0-xB_0\) gives the displayed \(U_*\) in lines 297–298.
Lines 278–314 of the program use exact rational series division, the potential equal to half (10), and the two normal initial conditions.
There is one overstatement at [README line 111](../../computations/programs/Yin_J_G0203/readme.md#disks).
The property \(\deg_r [q^j]F\le j\) is not preserved by arbitrary composition with zero constant, as composing \(rq\) with itself shows.
For each of the two actual inner series the coefficient of \(q^j\) for \(j\ge1\) has degree at most \(j-1\) in \(r\), directly from the displayed theta expansion and the alternate polynomial.
For the theta division itself the same bound follows by multiplying its numerator by the inverse of the unit denominator.
A product of \(i\) inner terms at order \(j\) therefore costs at most \(j-i\), allowing degree \(i\) in the outer coefficient.
The outer bound follows by products, division by a series with constant one and the two integrations in the differential equation.
Thus the eight rational evaluations suffice here.
The general wording should be qualified, but the actual identity checks stand.

I also checked the identities without interpolation in \(\mathbb Q[\omega,\omega^{-1}]\) with \(2r=\omega+\omega^{-1}\).
I multiplied the claimed coordinate by \(A_0-xB_0\) and obtained \(\omega(A_0-B_0)\) through degree seven.
Writing \(N=1-2ru+u^2\) and \(D\) for the unsquared denominator of (10), I checked
\[
 \{S_0,q\}-\{U_*,q\}-8(N(U_*)/D(U_*))^2(U_*')^2=0
 \pmod {q^5}
\]
by clearing denominators and comparing every Laurent coefficient.
For \(U_*=q-2q^3\) the same test modulo \(q^2\) gave \(q-2q^3/3-4rq^4/3\) for the composed zero-quadratic germ through degree four.
With value zero, derivative one and second derivative zero the successive Schwarzian coefficients determine each next coefficient by the nonzero third-derivative multiplier.
These tests verify (11) and the alternate series independently of the interpolation wording.

**Enclosures.**
The harmonic increments are \((16j-6)/(j(4j-3)(4j-1))\), starting at \(10/3\) and bounded by \(1/(j(j-1))\) thereafter.
Thus \(0\le e_j<5u_j\), \(0<u_j\le1\).
Summing the omitted geometric series and its derivative at \(1/2\) gives the simultaneous tails \((1,56,5)2^{-26}\) for \(U,U',E\).
I checked the signed endpoint products, integer floors and ceilings, positive reciprocal guards, absolute values and scaled integer square roots at scale \(10^{14}\).
The log reduction stays in \([1,2]\) and its odd series through power 29 has tail at most \(2\cdot3^{-31}/(31(1-1/9))<10^{-14}\).
The resulting \(g_0\) interval is \([4.15887375551437,4.15888322371094]\).

The seven nested half-angle values and endpoint \(2s=2\) give the bounds in [the integral table](../../computations/programs/Yin_J_G0203/readme.md#integrals).
In particular \(p(\pi/8)<0.01,\ p(\pi/4)<0.039,\ p(\pi/2)<0.147\).
On the first interval \(p\ge(t/(2\pi))^2\), \(U\le100/99\) and \(g_0+8\log2<9.72\).
The first two log moments on \((0,1)\) are one and two for \(-\log y\), giving the factor \((9.72^2+4\cdot9.72+8)/128\) before the fourth power of \(100/99\).
Using the right chord and left \(\ell\) on the other seven intervals gives exact upper sums
\[
 \frac{1782800798411}{480298005000}<3.712,\qquad
 \frac{22124534759164009327}{3842384040000000000}<5.759 .
\]
Reflection accounts for probability normalization \(dt/\pi\) on this half.
For \(0<p\le1/1024\), \(2L\le2\sqrt p(4.16-\log p)/(1-p)^2\).
This increases since \(4.16-\log p>2\), and its endpoint is below \(0.695\).

**Disks.**
The recursion in lines 207–231 first solves \(S=S_0+aS_0S\).
With \(c=f(0)\) real at each model step it then divides \(f-c\) by \(q(1-c f)\).
The recorded radius precedes multiplication by \(1-c^2\), so data entries one through six in zero-based indexing correspond to \(j=2,\ldots,7\).
The remaining radius is \(b_8\).
I checked all 1,022 closed cells with left endpoints \(i/2048\), \(2\le i\le1023\).
Every divisor exceeded \(0.50969\).
In order (14) the upper endpoints reproduced were
\[
 (1.78889355307216,\ 2.12366027291239,\ 1.16989887149212,\ 1.36515307207560,
  \ 1.19144565407028,\ 1.59872959851867,\ 1.81194627384481).
\]
The maximizing left indices were \(392,999,893,1009,762,1010,742\).
The restricted third-order maxima were \(1.40357424061295\) and \(1.90646038190213\) at \(79,301\), including the cells straddling the cutoffs.

I independently repeated the full interval test interactively with rational arithmetic, 2,044 cells of width \(1/4096\) starting at \(1/1024\), and outward rounding to multiples of \(2^{-86}\) for products, reciprocals, roots and the scalar series bounds.
I used \(u_j=\binom{4j}{2j}\binom{2j}{j}/64^j\), the inhomogeneous recurrence in v913 line 185 for \(e_j\), degree 42 with tails \((1,88,5)2^{-42}\), and the reduced log through power 51 with tail \(2z^{53}/(53(1-z^2))\).
I used \(s^2=1-r^2\) and monotone endpoint bounds for \(\ell,U'/U\).
For a different recursion I kept a numerator and denominator \(P,Q\), initially \(S_0/q,\ell(1-aS_0)\), and replaced them by \((P-cQ)/q,Q-cP\) for \(c=P(0)/Q(0)\), retaining the denominator constant as \(Q(0)(1-c^2)\).
The seven lower bounds for the divisors, rounded down in millionths, were
\[
 10^{-6}(509693,886971,694132,974409,918177,883205,807976).
\]
Upper bounds rounded up in millionths for (14) and then the two restricted cubic tests were
\[
 10^{-6}(1786578,2122497,1165420,1364311,1184575,1597574,1798666,1399996,1902471).
\]
The same calculation verified the integral table and both specializations.
At \((2-\sqrt3)/4\) I obtained
\[
 1.74951884<L=\ell<1.74951885,\quad
 0.03476166<L-3/L<0.03476167,\quad
 3.78087310<3(r-a)/(2s)<3.78087311 .
\]
At \(1/4\) I obtained \(1.49310528<\ell<1.49310529\) and \(-0.19503265<a<-0.19503264\).
With the alternate series truncated after degree four and the free coefficient zero, the three divisors exceeded \(0.55144,0.94389,0.40853\), respectively.
The center was in \((0.32837411,0.32837412)\) and the radius in \((0.31750122,0.31750123)\).
The estimates for later orders use the analytic difference bound after seven steps.
No extrapolation of numerical Schur parameters is needed.

### Evidence, sources and limits

I matched the SHA-256 hashes of the first 272 lines of v909, 377 of v911 and 138 of v912 to those in [R1510](Yin_R_G1510_v1.md#finding), [R1513](Yin_R_G1513_v1.md#finding) and [R1512](Yin_R_G1512_v1.md#finding), respectively.
The G0345 v904–v907 and G0147 v199 files match the five dependency hashes in R1510.
I compared the applicable earlier checks in [R1473](Yin_R_G1473_v1.md#finding), [R1503](Yin_R_G1503_v1.md#finding), [R1504](Yin_R_G1504_v1.md#finding), [R1505](Yin_R_G1505_v1.md#finding) and [R1508](Yin_R_G1508_v1.md#finding).
The order-four extension uses the underlying estimates and the stationary argument, irrespective of the thresholds in the earlier theorem statements.

I accept the following established sources at statement and application depth.
For unchanged foundational uses I relied on the source inspections in the cited findings, including R1510 and R1513, at the scopes below.

* [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) fixes the probability logarithmic mean and [Hay59 Part I §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) counts interior multiplicities with zero weight on the circle.
  CE11 §3, Theorems 3.1–3.2 use \(2dd^c=\Delta/(2\pi)\) on neighborhoods of the closed disks.
  ABR01 1.15, 1.20–1.21, 3.4, 6.39, p. 123, 7.3 and 7.5 apply to the disk kernels, Harnack bounds, boundary recovery, Schwarz and bounded reproduction from shifted lines.
* McMullen Theorems 2.1 and 4.39 and Hat02 §1.3, Propositions 1.31, 1.33–1.34, 1.36 and 1.39–1.40 apply to the punctured sphere and its lifts.
  Zal75 §5 and Ryzhik Theorem 8.30 apply to meromorphic omission of three fixed values and locally to finite hits, including in the centered family as \(x\to1\).
* [Wal18 Proposition 7.2.4](../literature/Wal18/Yin_U001.md#wal18-u001) applies on the compact metric closure.
  Wal18 Theorem 1.2.2 and Proposition 5.3.1 supply character density, also for the conditional moment test.
  Sha23 Theorem 6.31 applies to the bounded analytic averages by triangle integration.
  Keh25 Theorem 3.51 and Lemmas 5.20, 5.24 and 5.27 cover dominated limits and Hilbert space estimates.

I directly checked the following additional references.

* NIST DLMF, Nat26 version 1.2.8, [17.8.1](https://dlmf.nist.gov/17.8#E1) and [17.2.4–6](https://dlmf.nist.gov/17.2#E4) give exactly the bilateral product with \(0<|Q|<1,\ Z\ne0\).
  The zero specializations above use the substituted series.
  [1.13.4–5](https://dlmf.nist.gov/1.13#E4) and [1.13.20–21](https://dlmf.nist.gov/1.13#E20) agree with the Wronskian and Schwarzian computations on regular arcs.
* [15.2.1–2](https://dlmf.nist.gov/15.2#E1), [15.10.1](https://dlmf.nist.gov/15.10#E1), [15.6.1](https://dlmf.nist.gov/15.6#E1) and [5.12.1](https://dlmf.nist.gov/5.12#E1) give the series, equation and beta integral with \(c=1>b=3/4>0\), \(a=1/4\) and \(0<p<1\).
  The normalized function coincides with the ordinary one since \(\Gamma(1)=1\).
  [15.8.10](https://dlmf.nist.gov/15.8#E10) at \(m=0,z=1-p\) has \(|1-z|<1\) and phase zero, and [5.5.2](https://dlmf.nist.gov/5.5#E2) gives the increments of \(e_j/u_j\) with the stated subtraction sign.
  The candidate derives the normalization locally.
* I checked Christoph Kehle, [Keh25, Proposition 3.57(1), p. 40](../../literature/pdf/Keh25.pdf#page=40), for Hölder on the beta probability space with reciprocal exponents \(\theta,1-\theta\), \(0<\theta<1\).
  Both integrands are bounded at fixed interior parameters.
* I checked Ming Li and Toshiyuki Sugawa, [Schur parameters and Carathéodory class, arXiv:1902.02000v1, §2, pp. 2–3](https://arxiv.org/pdf/1902.02000#page=3), dated 6 February 2019.
  The disk recursion starts at index zero and applies with the strictly interior constants above.
  The half-plane division requires the separate delay argument.
  The `LS19` entry identifies this preprint revision.
  I checked the cited preprint, without assuming the same pagination in the journal.

I found no unresolved source reliance at these uses.
I did not re-audit the original source proofs or perform proof-assistant verification.
The order-five comparison refers to v911's lattice test after its first coefficient is fixed.
I did not import its numerical bounds at four.
In [v912's example](../../claims/Yin_C_G0345_v912.md#examples) at four I checked the product by multiplication and the rotations by substitution.
The factors have all roots on the circle and unit absolute leading coefficient, but \(H=-V(z^4)/U(z^4)=1-z^4+\cdots\) gives \(b/J=1/5\).
The examples at two and three have \(|u|=2\).
They do not challenge (1)–(2).

The onset may depend on \(M\).
The proof allows a first unequal index with ratio to \(J\) tending to infinity and gives no identity on an individual polynomial input.
It neither establishes existence nor excludes all sequences in (1).
There is no conclusion here about the late witness, other limiting ratios or completion of the [unrestricted Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v913 whole candidate](../../claims/Yin_C_G0345_v913.md) | All 453 lines at the specified hash, including every argument, quantitative bound and limitation. |
| [Finding](#finding) | [v913 statement](../../claims/Yin_C_G0345_v913.md#statement) | Hypotheses (1), eventual signs, separate eventual agreement for each fixed range in (2), and omission. |
| [Finding](#finding) | [v913 theta quotient](../../claims/Yin_C_G0345_v913.md#theta) | Both series, products, convergence, integrality, initial terms, identity (4) and all boundary cases claimed. |
| [Finding](#finding) | [v913 finite phases](../../claims/Yin_C_G0345_v913.md#phases) | Subsequences, remainder and recovery in (5), uniform vanishing, exact groups, division and norm thresholds. |
| [Finding](#finding) | [v913 arc](../../claims/Yin_C_G0345_v913.md#arc) | Reflection, endpoints, Schwarzian, normalization, logarithmic solution, monotonicity and all bounds in (6)–(8). |
| [Finding](#finding) | [v913 first order](../../claims/Yin_C_G0345_v913.md#first) | Every sign and displacement case, conditional laws, sixth-root test and exact original indices in (9). |
| [Finding](#finding) | [v913 centered inverse](../../claims/Yin_C_G0345_v913.md#series) | Germs, chain rule, series to degree seven, (10)–(11) and contractive model lift. |
| [Finding](#finding) | [v913 disagreement](../../claims/Yin_C_G0345_v913.md#comparison) | First unequal order, nonintegral tests including after integral changes, Schur iteration, all constants in (12)–(14) and later orders. |
| [Finding](#finding) | [v913 cubic and fourth orders](../../claims/Yin_C_G0345_v913.md#cubic) | Restricted mean, binomial, (15), exceptional phase, fourth disk and integral Laurent projection at the third root. |
| [Finding](#finding) | [v913 limits](../../claims/Yin_C_G0345_v913.md#limits) | Exact sequential quantifiers and exclusions from the conclusion. |
| [Finding](#finding) | [v911 hypotheses](../../claims/Yin_C_G0345_v911.md#statement) | Specialization of (1) at four and context of the order-five comparison. |
| [Finding](#finding) | [v911 expansion](../../claims/Yin_C_G0345_v911.md#prefix) | Phase convention and residual with all intermediate orders through two. |
| [Finding](#finding) | [v911 disk](../../claims/Yin_C_G0345_v911.md#disk) | (3)–(6) at four, centered lift, vertical averages, two frequencies and angular derivative. |
| [Finding](#finding) | [v911 projection](../../claims/Yin_C_G0345_v911.md#projection) | Conditional hypothesis and exact Laurent displacements for (7) on regular arcs. |
| [Finding](#finding) | [v911 lattice](../../claims/Yin_C_G0345_v911.md#lattice) | Order-five comparison only, after (11). |
| [Finding](#finding) | [v909 first assertion](../../claims/Yin_C_G0345_v909.md#statement) | Stationary regime and length on each fixed range. |
| [Finding](#finding) | [v909 law](../../claims/Yin_C_G0345_v909.md#law) | (2)–(4) with regular stationary center, uniform analytic bound and translated phases. |
| [Finding](#finding) | [v909 recovery](../../claims/Yin_C_G0345_v909.md#prefix) | (6)–(8), denominator, successive stabilization, Bessel and cutoff after an arbitrary fixed range. |
| [Finding](#finding) | [v907 setup](../../claims/Yin_C_G0345_v907.md#statement) | Extension of covering and delay to four, without the positive-ratio conclusion. |
| [Finding](#finding) | [v907 laws](../../claims/Yin_C_G0345_v907.md#laws) | Compactness, invariance, exact phase products, good limits and cleared prefix estimate. |
| [Finding](#finding) | [v907 lifting](../../claims/Yin_C_G0345_v907.md#lift) | Measurability and analytic averaging mechanism at a regular stationary center. |
| [Finding](#finding) | [v907 denominator](../../claims/Yin_C_G0345_v907.md#recovery) | Radial mean, boundary extraction, closed disk and cutoff for one denominator. |
| [Finding](#finding) | [v906 pencil](../../claims/Yin_C_G0345_v906.md#statement) | Only (2) and the circle normalization. |
| [Finding](#finding) | [v906 models](../../claims/Yin_C_G0345_v906.md#models) | Monomial branch of (3) and both radial bounds in (4). |
| [Finding](#finding) | [v906 mass](../../claims/Yin_C_G0345_v906.md#area) | Fixed-order proof through (8), center, layers, common factors and absorption. |
| [Finding](#finding) | [v906 charts](../../claims/Yin_C_G0345_v906.md#charts) | Losses, Harnack bounds and (9)–(10) for zero limiting ratio on regular arcs. |
| [Finding](#finding) | [v905 inverse covering](../../claims/Yin_C_G0345_v905.md#cover) | Disk cover, regular continuation, logarithmic cusps, Schwarzian and quotient normalization at four. |
| [Finding](#finding) | [v905 delay](../../claims/Yin_C_G0345_v905.md#decay) | Exact norm in (6) for the full and shifted half-planes. |
| [Finding](#finding) | [v905 centered maps](../../claims/Yin_C_G0345_v905.md#stationary) | Uniform normal family bound and local derivative at regular centers only. |
| [Finding](#finding) | [v904 fixed forms](../../claims/Yin_C_G0345_v904.md#area) | (A) for three forms in two coordinates and the proof with normalized Riesz mass. |
| [Finding](#finding) | [v904 centered formula](../../claims/Yin_C_G0345_v904.md#height) | Only the subharmonic identity (6) and its normalization. |
| [Finding](#finding) | [G0147 v199](../../claims/Yin_C_G0147_v199.md#separation) | Poisson majorization and the divided contractions under dilation. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability normalization and unit-circle zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with multiplicity and zero boundary weight. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak compactness on the compact metric joint space. |
| [Finding](#finding) | [J0203 entrance](../../computations/programs/Yin_J_G0203/readme.md) | Stationary specification, commands, native inputs and separation from the late matrix. |
| [Finding](#finding) | [J0203 scope](../../computations/programs/Yin_J_G0203/readme.md#scope) | Stationary certificate and its analytic reduction in v913 only. |
| [Finding](#finding) | [J0203 enclosures](../../computations/programs/Yin_J_G0203/readme.md#enclosures) | Both recurrences, derivative, tails, log, directed operations and arc parameters. |
| [Finding](#finding) | [J0203 integrals](../../computations/programs/Yin_J_G0203/readme.md#integrals) | All angle bounds, small interval and exact probability sums. |
| [Finding](#finding) | [J0203 disks](../../computations/programs/Yin_J_G0203/readme.md#disks) | Both series identities, interpolation at actual inputs with the qualification above, all cells, restricted regions and divisors. |
| [Finding](#finding) | [J0203 specializations](../../computations/programs/Yin_J_G0203/readme.md#special) | Sixth and third roots, including the alternate center and radius. |
| [Finding](#finding) | [J0203 results](../../computations/programs/Yin_J_G0203/readme.md#results) | All stationary maxima and finite scope only. |
| [Finding](#finding) | [Native stationary check](../../computations/programs/Yin_J_G0203/stationary.py) | Full source inspected and run at the hash above, with independent symbolic and interval checks. |
| [Finding](#finding) | [v912 comparison](../../claims/Yin_C_G0345_v912.md#examples) | Rotation examples and the order-four ratio only. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Question and normalization for scope comparison only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers for comparison only, without completion review. |
