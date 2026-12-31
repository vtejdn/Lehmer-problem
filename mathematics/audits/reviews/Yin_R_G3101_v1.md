---
author: Yin
---

# Independent review of the derivative resultant and complete norms in C1016 v3

## Finding

I found no mathematical gap in (1)–(4) of [C1016 v3](../../claims/Yin_C_G1016_v3.md#statement), the example or the stated limits of the argument.
The estimate in (1) uses a largest output width and allows exponent differences of any rank or index consistent with the hypotheses.
The targets in (2) may repeat and need no arithmetic hypothesis.
The comparison in (3) concerns the complete primitive product for $1\le r\le d$.
The divergence in (4) uses support dimension at least two and the stated fixed polylogarithmic bound on $r$.
This finding gives no estimate for a chosen factor and makes no Task determination.

At 2026-12-31T10:25 UTC I reached this finding for Sheng Yin as a separate Codex reviewer with no role in proof development or repair.
The entire assigned working file had SHA-256 `C65DCC96631F97A668099B91B6B79C96AAF03F394883BB4B71046F870E260E97`.
The delegation included project context, earlier adoption identifiers and the requested points of emphasis.
I formed my initial mathematical findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the relevant decisions, source evidence and earlier input findings at the scopes below.
I received no proof-development dialogue or author defense.
The review covers the complete fixed intermediate argument, including the adaptations of v1.

### Normalization and the coefficient energy

Removing the coordinate minima excludes variable divisors, so any ordinary factorization into nonunits would survive in the Laurent ring.
A common nonconstant factor of the coefficients in $T$ would be such a factor since $r>0$.
Gauss's lemma therefore gives irreducibility over $\mathbb Q(Z)$ and gives a polynomial quotient for any proposed divisibility of $XF_X$ by $F$ there.
The coordinate degrees would make that quotient constant, contradicting the different multipliers $0,L$ at the extreme powers of $X$.
Separability gives $\Theta\ne0$ also for $r=1$, when the second formal degree is zero.
If $F(t,Z)$ vanished identically, a nonzero coefficient polynomial in $t$ would make $t$ algebraic and its minimal polynomial would divide every coefficient in the output expansion.
Positive output width excludes this factorization.

Successive circle means retain the leading coefficient in each variable and bound the negative log integral using the bounded positive part.
This gives nonnegative total measure for every nonzero integer polynomial used here.
In the determinant with first polynomial of degree $n$ and second formal degree $k$, the shifted first columns give the factor $a^k$.
Multiplication in the quotient is triangular in the basis of successive products of root factors, including repeated roots.
The formula survives loss of degree in the second slot.
The Euclidean coefficient norm is at most the sum of absolute coefficients, bounded by $|a_r|\prod_\ell(1+|\beta_\ell|)$ by multiplication.
Together with any one nonzero coefficient for the lower bound this gives $0\le h\le I+r\log 2$.
The $r$ shifted derivative columns have length at most $r e^g$, so $|a_r\Theta|\le r^r e^{2rg}$, giving both assertions about $p$ in (5).

Over $\mathbb Q(Y)[X]$ a common factor of positive $X$-degree would contradict primitivity after denominators are cleared.
A combination equal to one, a nonzero leading entry and the nonzero auxiliary polynomials exclude only finitely many $y$ after specialization.
With one output the same argument works over $\mathbb Q[X]$ and there is no exceptional slice.
For a regular slice the coefficient vector is everywhere nonzero and the reversed vector is nonzero at zero.
Thus $g$ is smooth and $G$ is bounded with gradient $O_y(|X|^{-2})$ near infinity.

For the complex Gaussian combination, unitary invariance gives the shift $\kappa$ in the expected log modulus and the finite absolute log moment by polar integration.
On compact sets the norm has a positive minimum and the absolute moments allow testing against a smooth Laplacian and averaging.
Integration off a radius $\epsilon$ about a scalar zero gives the mass $2\pi$ per occurrence, with the log boundary error tending to zero.
Hence the expected root measure $\rho$ is $(2\pi)^{-1}\Delta g\,dA$.
The leading vector ensures full degree almost surely and disjoint comparison circles preserve multiplicities locally, giving measurable root counts.
The scalar root formula gives mass $L$ and log moment $h_y-g_\infty$ for $\log^+|X|$.
These facts justify integrating $g$ against $\rho$ even at infinity.
The inner radial derivative of $G$ exceeds the outer one by $L$ on the unit circle.
Integration by parts therefore gives
$$
 E_y=Lh_y-\int G\,d\rho
     =2Lh_y-Lg_\infty-\int g\,d\rho .
$$

At the finitely many roots of a full first combination, vanishing of the second combination excludes only proper linear subspaces.
The resultant $S$ is consequently a nonzero integer polynomial homogeneous of degree $L$ in each Gaussian vector.
Conditioning on their positive moduli, successive leading terms in the phases and $Y$ retain a fixed coefficient of modulus at least one.
After averaging the moduli the lower bound is $2L\kappa$ since each modulus contributes its exponent times $\kappa$.
Polynomial growth controls the positive part, so this lower bound controls the negative part as well.
Conditioning on the first combination and evaluating at its roots gives $Lg_\infty+\int g\,d\rho+2L\kappa$ after averaging at fixed $y$.
This verifies (8) and the sign and factor $2$ in (6) after averaging in $y$.

### The shifted grid and the projected volume

For $L\ge2r$ one has $2\le q=\lfloor L/r\rfloor\le L$ and $n=L+q\le2L$.
There are $2rL$ columns from $H$, $rn$ from $J$ and $2rn$ target coordinates.
Reduction by $X^n-\tau$ preserves integral entries.
In the pairing at degree $n-1$, a wrapped term would require degree at least $2n-1$, exceeding the product bound $2n-2$.
The resulting perfect pairing reverses the basis and is compatible with quotient multiplication.
An annihilator of the $H$ columns has each $w_j$ supported in degrees $0,\ldots,q-1$.
Testing all $n$ shifts of each of the $r$ monomials in $T$ from $J$ now gives (10) in the quotient.
Each sum has degree at most $L+q-1=n-1$, so these are polynomial identities.

Adjoining the indeterminate $\tau$ preserves irreducibility by clearing primitive factors and comparing their degrees in $\tau$.
Since $a_r\ne0$, the recurrence determines the last $r$ entries from the first $r$.
A nonzero annihilator therefore induces a nonzero functional on the field $K_0(X)[T]/(F)$ whose moments agree through index $2r-1$.
Multiplication by every nonzero field element is onto, so the first $r$ columns of the moment matrix in (10) form an invertible block.
The signed maximal minors consequently give a nonzero kernel vector proportional to $\mathbf a$.
Applying the combination equal to one to this vector makes the multiplier a polynomial in $X$.
The degree of the vector is at most $r(q-1)<L$, contradicting the entry of $\mathbf a$ of degree $L$.
This proves row independence.

At the $n$ distinct roots of $X^n=\tau$ over an extension of $K_0$, the same combination excludes a zero polynomial in $T$ at every node.
A kernel element for the $J$ columns would vanish at every node coefficient by coefficient and hence vanish by its degree bound.
All $rn$ of these columns can thus be completed by $rn$ of the $2rL$ available $H$ columns to one fixed nonzero minor.
In particular $r=1$ allows $n=2L$ and uses every $H$ column.

For a unit shift the evaluation matrix divided by $\sqrt n$ is unitary.
The whole target and the whole $J$ block can be transformed without changing the absolute minor.
The normalization on the input and output of multiplication cancels, leaving the unscaled polynomial at each node.
Each node contributes $r$ independent shifted products in dimension $2r$ even if its degree falls, so $\dim{\cal K}=rn$.
In coordinates adapted to the product range, the determinant is the product of its column volume and the absolute minor of the projected $H$ map.
The former is at most $\exp(r\sum_\nu g(x_\nu,y))$.
Expanding $\det_{\cal K}(U_0U_0^*)$ sums the squares of all projected maximal minors in modulus, so the latter is at most $V$.
The truncated unitary and projection give $V\le1$.
The Gram inverse for the product columns gives measurable projections and the identity on the complementary subspace permits an ambient determinant.
Thus
$$
 0\le-\log V\le r\sum_\nu g(x_\nu,y)-\log|M_0| .
$$
Averaging a shifted grid partitions the circle, and $m(M_0)\ge0$ gives (11) upon joint integration.
On each remaining slice the nonzero minor in $\tau$ has integrable logarithm, so $W(y)$ is finite there.

### Frequency concentration and estimates on segments

The omitted fraction $\delta=q/n$ is between $1/(4r)$ and $1/2$.
The modulation in (12) centers the polynomial at the midpoint of the $q$ omitted frequencies.
Even the nearest retained frequency is at angular distance $\pi(q+1)/n$, and cyclic wrap changes no sampled integer frequency.
Writing $p_0=\lfloor k/2\rfloor$ for the exponent in this step, the polynomial degree is at most $p_0+\lfloor k/B^5\rfloor-1<k\le n$.
Multiplication is injective, so the dimension is exactly $\lfloor k/B^5\rfloor$.
The cosine bound and orthogonality on all $n$ samples give the numerator bound $e^{-p_0\delta^2}\|C_1\|_2$.

For a root of modulus between $1/2$ and $2$, distance is bounded below by a constant times angular separation.
The relative length with separation below $\ell e^{-t}$ is at most $\min(1,2e^{-t})$.
Integrating proves (13), with the other moduli handled by radial separation.
On the small arc of length $\delta/5$ the cosine costs at most $p_0\delta^2/100$ in the negative logarithm.
Applying (13) to the factors of $C_1$ and comparing its coefficient norm with $2^{\deg C_1}e^{m(C_1)}$ gives the denominator estimate including the square root of the arc probability.
The log ratio divided by $k$ is bounded above by $-c/r^2+O(B^{-5}\log(Cr))$ since $k\ge B^{10}/4$.
One sufficiently large absolute $K$ gives (12) uniformly.

For (14) the closed radius-six disk about $z_0$ lies inside $\mathbb D_8$ and every zero in $\mathbb D_4$ costs at least $\log(6/5)$ in the centered formula.
The removed factors have unit boundary modulus and division cannot decrease the center modulus.
The zero-free remainder gives a nonnegative harmonic deficit on $\mathbb D_4$.
Comparing the radius-three Poisson kernels at $z_0$ and at any point in the closed radius-two disk costs at most $25$.
The remaining negative logarithms are bounded per factor by $\log(6/|z-a|)$.
Using horizontal separation for the line integral and vertical separation before taking the supremum gives the two integrable bounds, even when a line meets a zero.

### The two local tests and continuation of a root

The exponential chart is injective because $64s<2\pi$, and the Jacobian cancels the squared derivative in the Dirichlet integral.
Restoring $w(-v)_+$ costs $O(w^2)$ in squared gradient.
In the mean deviation estimate, changing the first endpoint on the first half of a segment or the second endpoint on the other half has Jacobian at least $1/4$.
This yields the area bound by Cauchy–Schwarz.
Disk means of the log norm dominate its central value by a norm-attaining scalar functional, giving the interior upper bound.
Averaging vertical segments of length at most one gives the trace estimate in (16).
The radius-one Fourier coefficient bounds the derivative in coefficient norm.
Since $X'=isX$ and $w=Ls$, the two formal degrees give precisely $i^r e^{-2rb}L^{-r}R$.
Thus the upper bound $B^3w$ on the log modulus and the second test in (15) permit (14) with $A_2=B^{30}w$.
Together with the trace bound this yields (17).

If only the energy test passes and the integral of $p$ is at most $w$, averaging $2r|g-b|+p$ gives the required lower bound at one real point for $\log|A\Theta_f|$.
The exponent $2r$ comes from one leading coefficient and a resultant of total degree $2r-1$.
The second estimate in (14) and the separate upper bounds exclude less than $1/8$ of length at threshold $B^6w/2$, giving (19).
Simple roots continue along these lines by overlapping local disks, with derivative $-wQ/f_T$ by the divided difference.

The estimate $|At_j|\le |A|+\max_{\ell<r}|[T^\ell]f|$ follows by bounding a geometric sum for $|t_j|>1$.
Consequently $A^rQ(z,t_j)$ stays bounded by $\exp(B^3w)$ even near degree loss.
The smoothing $\psi$ is convex, nondecreasing and twice continuously differentiable, and its composition vanishes near each zero of this holomorphic expression.
Off the finite puncture set each $v_j$ is nonnegative and subharmonic.
Permutation invariance makes the two sums single-valued and differentiation gives $\Delta S_0\ge2S_1$.
On each transition annulus the absolute Laplacian integral of the logarithmic cutoff is $O(1/\log(1/\epsilon))$ and its gradient integral is $O(\epsilon/\log(1/\epsilon))$.
For fixed input the annuli are eventually disjoint and the total extra cost tends to zero.
Twice integrating by parts against the product cutoff uses only $S_0\le4rM^2$.
Exhausting the punctured disk then gives (20) with a constant independent of the number and spacing of punctures.

A second exceptional set of length less than $1/8$ suffices for the line energy bound, leaving a height satisfying both requirements in an interval of length $1/2$.
Cauchy–Schwarz over the labels and the unit segment bounds total variation by $O(rM)$.
Some piece among $\lceil B^3\rceil$ has variation at most $M/4$.
Its initial point lies in the unit disk, where the failed second test and the identity $\prod_j H_j=A^{r^2-r}\mathcal R$ give log product below $-rM$.
One label starts with $v_j=0$ and that same label satisfies $\log|H_j|\le-2M/3$ on the piece.
The lower bound for $A$ controls every root modulus, and dividing the lower bound for $|\Theta_f|$ by the upper bounds for $|A|^{r-1}$ and the other derivative factors gives $|f_T(z,t_j)|\ge e^{-B^{10}w}$.
Hence $|t'_j|\le w\exp(-2M/3+rB^6w+B^{10}w)\le e^{-M/2}$.
Subtracting the powers at the initial and current root costs at most $r^2\exp(Bw+2rB^6w)$.
The normalized evaluation at the fixed initial root thus has log modulus at most $-M/3$ on this piece and at most $B^3w$ throughout $\mathbb D_8$.
Failure of (18) would bound its negative log integral on the line by $O(B^{15}w)$, impossible since the piece contributes at least $M/(3\lceil B^3\rceil)$ with $M=B^{25}w$.

### Surviving dimensions and the cost of a failed scale

An arc of angular length $2s$ contains $ns/\pi$ nodes up to an error of one.
Thus $w/4\le k\le w$ and $k\ge B^{10}/4$.
The trace estimate bounds the expected exceptional count by $O(ns/B^9)$.
Using the fixed threshold $w/(16B^5)\le k/(4B^5)$ gives success probability at least $1/2$ after excluding the finite singular shifts.
At a good node the product of chordal distances is bounded above by $2^{r/2}\exp(-(B^{15}-B^9)w)$ by the coefficient norm estimate.
Taking an $r$th root gives the stated $e^{-B^{12}w}$ bound for one root.

The normalized evaluation vector of that root annihilates the shifted products.
Reciprocation reverses its entries up to phase and preserves chordal distance.
In the chart with initial modulus at most one, the other modulus is below two since the separation to modulus two or more is at least $1/\sqrt{10}$.
Subtracting powers and normalizing costs at most $2\sqrt{10}C^r$ times the chordal distance, absorbed by the change from $B^{12}$ to $B^{11}$.
The reciprocal chart is needed only for initial modulus above one, when a root this close cannot be zero.

Vanishing at the exceptional nodes costs at most one dimension each, leaving at least $\lfloor k/B^5\rfloor-k/(4B^5)\ge k/(2B^5)$.
Multiplication at the surviving coordinates by fixed phase-adjusted unit vectors is an isometry.
Replacing them by the common evaluation vector has error at most $e^{-B^{11}w}$ in operator norm by disjoint coordinates.
The ambient contraction $P_L^*\otimes\mathrm{Id}$ restricts to $U_0^*$ on $\mathcal K$ and acts on the replacement by (12).
This gives the norm bound $2e^{-k/B^3}$ on each such image.
For a given shift the successful disjoint arcs supply orthogonal domain subspaces.
The product of lengths on an extended orthonormal basis bounds the volume even if the images under the adjoint overlap.
Each success therefore contributes at least $k^2/(4B^8)$ to $-\log V$.
Taking expectations separately gives at least $w^2/(128B^8)$ per arc, sufficient for (21).
Only the counts and the volume require measurability here.

### Selecting scales and estimating the exceptional set

If $Ls_0<B^{10}$, integrality of $R$ gives the required bound immediately from $r\log L\le rL$.
Otherwise the dyadic sequence is finite, nonempty and in the grid range.
For disjoint disks of radii $32s$ on the cylinder, failed energy tests consume disjoint parts of $E_y$.
With that test passed, an integral of $p$ above $w$ consumes more than $w^2/(2\pi L)$ on the corresponding arc in probability measure.
Every remaining failure satisfies (18) and the disjoint arcs qualify for (21).
This proves (22) with the same $A(y)$ for every finite selection.
Equations (5), (6) and (11) then give $\mathbb E_y A(y)\ll B^{12}L(1+h)$.

For fixed regular $y$ a decreasing-radius maximal selection terminates because disjoint base intervals have a positive minimum length.
Every omitted center is within $64s$ of a selected center of scale $s$ at least as large as its own.
On scales $s\ge s_0/128$ the sum of these lengths is bounded by an absolute multiple of $\sum w^2/L^2$.
This gives (24).
For a center outside $E$ with a failure, take its largest failed scale before making the selection.
Then $s<s_0/128$ and the scale $128s$ is in the sequence seven steps earlier and passes both tests at the selected center.
Its arc covers all omitted centers assigned there.
The factor $s$ from changing variables and $w$ in (17) both increase by $128$, giving cost $O(B^{31}w^2/L)$ per arc.
No disjointness of enlarged arcs is needed for this upper bound.
For centers passing every test, the smallest scale satisfies $B^{10}\le Ls_*<2B^{10}$.
At most $O(1/s_*)$ disjoint half-radius arcs suffice after enlargement, giving cost $O(B^{41})$.
The tests depend continuously on regular parameters since the norm stays positive locally on compact charts and the derivative jump is on a fixed null line.
Their failure sets are measurable and the coarse failure set is open.
Only the slice bounds in terms of $A(y)$ and constants are integrated, yielding (25) without selecting disks measurably across slices.

For an arc the log distance has bounded gap between supremum and mean by (13) when the minimum distance is below its length, and by a ratio at most two otherwise.
Factoring on slices and changing one coordinate at a time bounds mean deviation by a constant times the sum of the two degrees.
Averaging the scalar Gaussian logarithms gives this estimate for $g$ by the absolute moment bounds.
Each output degree of $R$ is at most $2rL$ because $X$ has largest width.
Taking the positive part costs at most a factor two in mean deviation, proving (26).

If $|E|>1/2$, (24) already bounds $L$ sufficiently.
Otherwise maximal dyadic cubes with strict majority in $E$ are proper and cover it up to null sets by openness.
Keeping only maximal distinct parents still covers these cubes and leaves disjoint parents with at least half their mass outside $E$.
One selected child per retained parent bounds the sum of parent measures by $2^{b_0'+1}|E|$.
Averaging the parent mean against its complement of $E$ now costs at most twice the exterior integral plus $O(rL)$ times the parent measure by (26).
Hence (24) and (25) give $\int u\ll B^{43}(1+h)$ in this case.
Since $h\ge0$, this controls $r\log L-m(R)$.
The estimate $h\le I+r\log2$ and $B=K(r+1)$ leave room in $r^{50}(1+I)$ in every case.

### Contact with arbitrary targets

For any finite list, the product of the evaluations at its entries is a nonzero polynomial by the initial reduction.
Removing its zeros together with the other exceptional fibers costs zero measure.
For either real projection, reflection in the corresponding level line produces a second polynomial of $X$-degree at most $L$ after clearing $X^{-1}$.
At one fixed regular point on the slice a common root would force $2u=\beta_j+\bar\beta_k$ or $2iu=\beta_j-\bar\beta_k$.
This excludes all but finitely many levels from making the reflected resultant identically zero.
Its degree at most $2rL$ and at most $r$ roots per node give $2r^2L$ visits for almost every level.

The projection weight dominates the original normalized weight because projected distances can only decrease and the projected modulus is at most the root modulus.
Each translated singularity costs at most four within distance one and four outside it.
Substitution on intervals of nonzero projected derivative and the two visit bounds therefore give the upper bound $64Nr^2L$ in the candidate.
The original weighted derivative is zero on the remaining set for that projection.
The full speed product follows by dividing $|R|/|a_r|^r$ by $|a_r|^{2-r}|\Delta_T|$ and by the factors $\max(1,|\beta_\ell|)^2$.
It is positive almost everywhere and its logarithm is integrable.
Thus the arithmetic mean inequality controls the negative log part of $V_1$ by the negative log part of the speed product divided by $r$.
Its positive log part is integrable by the weighted speed estimate.
This proves integrability of $M$ and allows the concavity step in (27).
The Vandermonde estimate gives the first line of (27) by integration, including $\Delta_T=1$ for $r=1$.
The only remaining width term is $2(r\log L-m(R))$, controlled by (1).
The chordal conversion costs at most $r\log4+2\sum_\ell\log^+|\beta_\ell|$ beyond $M$, with mean at most $r\log4+2I$.
This proves (2), including the smallest distance over both lists by nonnegativity of each summand.

### Complete product, content and growth

Strict minimality against all lower degrees and nonnegativity on integer factors force irreducibility of $P$.
It is separable, and its monicity and constant term one give units.
The monic resultant is precisely $D$, which retains all multiplicities.
For one full first fiber in v1, the independent second output can avoid the zero sets of its leading coefficient and of the finitely many nonzero evaluations at the first roots.
For the two-copy resultant, reflecting each root $b$ to $b/\max(1,|b|)^2$ gives equality in the normalized distance comparison on opposite sides of the circle.
For roots on the same side the normalized distance is $|w-v|$ for the reflected points $w,v$, so $|1-w\bar v|^2-|w-v|^2=(1-|w|^2)(1-|v|^2)$ gives the inequality.
Regularization at $0<q<1$ costs $-(r^2/2)\log q$.
Independence gives squared moments with nonnegative weights in the absolutely convergent series, so letting $q$ increase to one bounds the log content by $2rI$.

For each prime $p$, the roots of unity of order dividing a chosen grid size coprime to $p$ have distinct reductions.
After normalization the product of the listed polynomials remains nonzero and has degree below the grid size in each coordinate.
This realizes all coefficient minima simultaneously, including the translated coefficients in both copies.
The least minimizing index in each factor gives a unique minimizing pair at their sum, proving additivity for every weighted minimum.
Right derivatives therefore give equal counts in the strict disks for the two copies.
The negative depths against a unit cancel the leading coefficient by (7) of v1.
Writing $n,b$ for the original count and either copy count in a disk, the depth integrals of $nb$ and $n(n-1)$ give $\log c$ and $\log|\operatorname{disc}P|$.
The cross pairs counted by $b^2$ lie about a unit and contribute at least their counted depths to the normalized resultant valuation.
All other normalized pair contributions are nonnegative by the valuation inequality.
Using $b\le b^2$, $n\le1+\sqrt{n(n-1)}$ and Cauchy–Schwarz gives precisely the content bound used in (3).

For the signed circle measures of v1 the total masses vanish and their potentials decay at infinity.
Integrating each potential gradient against the gradient of a circle potential in polar coordinates and dividing by $2\pi$ gives the mean on that circle and hence the nonnegative Dirichlet form after summing.
This justifies Cauchy–Schwarz with the indicated sign.
Smoothing the original list at $1/d$ bounds the ordered close-pair excess by $O(B_P)$ using the monic discriminant.
For the adaptive radii, assigning each original root to a nearest moving root spends at most one $M_\ell$ per group for its closest member.
Each other member is within twice its own target distance of that representative and uses one distinct ordered pair.
This gives (13) of v1 without multiplying $M$ by $d$.
Opposite radii sum to at most half the center distance, so their mutual energy is exactly the negative log distance.
The changes in the means of $\log^+|z|$ are bounded by the radii, giving total mixed error at most $r/2$ with center term $d\,m_T F+r\mu-\log|D|$.

The original self energy has mean $O(B_P+\mathbb E M)$.
In the moving self energy, the discriminant contributes $(2r-2)\log|a_r|$ and the mean against the unit circle contributes $-2r\log|a_r|$ after substitution.
Only upon integration can one discard $-2m(a_r)-m(\Delta_T)$.
With (28) for $N=d$ and $r^2/d\le r$, the moving mean is $O(U)$.
The two applications of Cauchy–Schwarz give error $O(r+\sqrt{(B_P+U)U})$ for the full product.
Since $\log|\operatorname{disc}P|\le d\log d+(2d-2)\mu$ and $rI\le U$, subtracting $\log c$ costs $O(U+\sqrt{B_P U})$.
This proves (3) without invoking the uniform circle hypothesis in (2) of v1.

For (4) the normalized geometric factors form one orbit of multiplicity one since any orbit product descends to a rational divisor.
Their supports agree and initial forms multiply, giving each the original support dimension and integral width $r/s$ for orbit size $s$.
Additivity of absolute height, including the finite coefficient minima, and primitivity give height $I/s$.
Restriction to the difference lattice preserves Haar probability and the coefficients, and any factorization there would persist in the ambient lattice.
Thus the integral functional induced by the $T$ exponent has positive width as required by C954 v4 even for a nonsaturated lattice.
For dimension at least two the ceiling in its bound is $O(\log(2r))$, giving $I\gg1/\log(2r)$.
With fixed $C_0,a$, both $U/(dI)$ and $B_PU/(d^2I^2)$ are bounded by fixed powers of $\log(2d)$ divided by $d$ up to constants, using $\mu\to0$.
Also $r\mu/(dI)\to0$ and $dI\to\infty$.
If $\lambda^dD$ is integral, a linear combination of the coefficients of $D_0$ equal to one shows that $\lambda^dc$ is a nonzero integer.
Its log modulus can only increase the measure.

### Equality example and scope

In the example $X$ divides every coefficient below the monic term and the constant coefficient reduces to the nonzero class $XB_0$ modulo $X^2$.
The unit differences in $T,Y$ and the difference of $T^r$ and $X$ generate the full lattice.
Both widths are $L$ and the six terms bound the torus modulus by six.
Evaluation at $-B_0-LX^{L-1}$ gives the bracket with correction $-(L-1)X^L$ and the outside factor $(-X)^r$.
On the unit circle $(L-3)^r>L-1$ already at the lower endpoints and throughout the range.
The comparison polynomial has $r(L-1)>L$ zeros inside counting multiplicities, and the leading modulus stays $L^r$.
The circle mean is therefore $r\log L$ for every $Y$ on the circle.

In the split example of v1 the bilinear determinant is $-P(T)$ and the coefficient one excludes a parameter factor.
At each conjugate the specialization equals $-(X-\alpha_i)(Y-\alpha_i)/\alpha_i$.
The primitive product has measure $2\mu$ at $r=d-1$, outside the growth regime.
The argument supplies no construction satisfying the transverse disk condition.

### Source evidence and prior input coverage

I found adequate evidence for the source uses at their stated scopes.
I checked the retained source inspections and the local deductions without a new audit of the original publications.
Den09 supplies the Haar and natural logarithm convention.
The root sum follows from Hay59, Part I, §1.2, (1.2), after removing zero roots, with integrable boundary zeros.
The zero-free Poisson calculation on page 2 and the centered corollary avoid the defective general display.
Tao11, Theorem 1.7.15, applies to the nonnegative parts on the finite or sigma-finite Borel products, independently of the duplicated order printed in Theorem 1.7.21.
The Hun74 content and Eisenstein statements apply over the indicated polynomial unique factorization domains.
Sha23, Corollary 7.44, preserves multiplicities in the zero counts on the small disks and in the example under the strict boundary comparisons.
The valuation normalization is $v(p)=1$, and only finite splitting extensions are needed in v1.
R2441 records Mah64, Theorem 1, for degree at least two.
The local Vandermonde row estimate also gives the degree-one identity directly.

I checked the selected input decisions and the relevant coverage in R3092, R2440, R2437, R1890 and R2441.
For C1016 v1, C954 v4, C954 v1, C933 v35 and C955 v1 respectively, the bytes through the last mathematical line with one final newline match the corresponding reviewed SHA-256 values.
I used C954 v4 at its reviewed directional bound and descent and checked the substitution here.
The earlier angular derivative, Wronskian and one-point arguments provide method comparisons.
The width estimate for the new derivative resultant and the arbitrary-list adaptation were checked directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1016 v3 statement](../../claims/Yin_C_G1016_v3.md#statement) | I checked the full hypotheses, quantifiers, normalizations and conclusions of (1)–(4). |
| [Finding](#finding) | [Method and scope](../../claims/Yin_C_G1016_v3.md#origin) | I distinguished the earlier comparisons from the complete product input. |
| [Finding](#finding) | [Polynomial identities](../../claims/Yin_C_G1016_v3.md#inputs) | I checked the formal degrees, integrability, nonvanishing, primitivity and (5). |
| [Finding](#finding) | [Coefficient variation](../../claims/Yin_C_G1016_v3.md#energy) | I checked the Gaussian root measure, the boundary term, the phase average and (6)–(8). |
| [Finding](#finding) | [Shifted linear map](../../claims/Yin_C_G1016_v3.md#grid) | I checked both ranks, the degree contradiction and selection of the integral minor in (9)–(10). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1016_v3.md#volume) | I checked the unitary change, dimensions, determinant inequality and averaging in (11). |
| [Finding](#finding) | [Consecutive nodes](../../claims/Yin_C_G1016_v3.md#frequencies) | I checked aliasing, block dimension, modulation, the small arc and (12)–(13). |
| [Finding](#finding) | [Segment integrals](../../claims/Yin_C_G1016_v3.md#lines) | I checked the zero count and both uniform logarithmic estimates in (14). |
| [Finding](#finding) | [Phase tests](../../claims/Yin_C_G1016_v3.md#scales) | I checked the conformal change, trace estimate and normalized derivative in (15)–(17). |
| [Finding](#finding) | [Simple root continuation](../../claims/Yin_C_G1016_v3.md#branches) | I checked (18)–(20), including punctures, the single label and propagation to the real arc. |
| [Finding](#finding) | [Volume loss](../../claims/Yin_C_G1016_v3.md#intervals) | I checked the exceptional counts, chordal estimates, independent directions and averaging in (21). |
| [Finding](#finding) | [Choice of scales](../../claims/Yin_C_G1016_v3.md#cover) | I checked disjoint selection, the largest failure, both endpoint cases and (22)–(25). |
| [Finding](#finding) | [Exceptional phases](../../claims/Yin_C_G1016_v3.md#oscillation) | I checked (26), the parent cubes and the absolute power of the parameter degree in (1). |
| [Finding](#finding) | [Arbitrary lists](../../claims/Yin_C_G1016_v3.md#contacts) | I checked both projections, the speed product, integrability, cancellation in (27)–(28) and (2). |
| [Finding](#finding) | [Complete product](../../claims/Yin_C_G1016_v3.md#norm) | I checked the substitutions in v1, the finite correction, the growth estimates and scalar integrality. |
| [Finding](#finding) | [Equal widths](../../claims/Yin_C_G1016_v3.md#example) | I checked irreducibility, the lattice, the resultant and its exact measure. |
| [Finding](#finding) | [Limits of the estimate](../../claims/Yin_C_G1016_v3.md#limits) | I checked the distinction between the whole norm and a factor and the high-degree example. |
| [Finding](#finding) | [C1016 v1 hypotheses](../../claims/Yin_C_G1016_v1.md#statement) | The record, family, content and full product have the same normalizations. |
| [Finding](#finding) | [C1016 v1 identities](../../claims/Yin_C_G1016_v1.md#inputs) | I checked nonzero specialization, the monic product, formal degrees and discriminant estimate (5). |
| [Finding](#finding) | [C1016 v1 independent copies](../../claims/Yin_C_G1016_v1.md#copies) | I checked reflection, independent moments and the resultant bound (6) used at finite places. |
| [Finding](#finding) | [C1016 v1 finite places](../../claims/Yin_C_G1016_v1.md#finite) | I checked simultaneous minima, common disk counts and (7)–(8) giving the content estimate. |
| [Finding](#finding) | [C1016 v1 contact](../../claims/Yin_C_G1016_v1.md#contact) | I checked precisely (9)–(11) and the extension of the two level counts to an arbitrary target list. |
| [Finding](#finding) | [C1016 v1 signed measures](../../claims/Yin_C_G1016_v1.md#energy) | I checked (12)–(15) with the improved mean in place of the earlier estimate containing the width. |
| [Finding](#finding) | [C1016 v1 directional width](../../claims/Yin_C_G1016_v1.md#width) | I checked the hypotheses and lower bound (16) for the parent family. |
| [Finding](#finding) | [C1016 v1 split product](../../claims/Yin_C_G1016_v1.md#split) | I checked the determinant and orbit factorization at parameter degree one below the record degree. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I used strict minimality in (9) over all integer competitors and checked irreducibility. |
| [Finding](#finding) | [C954 v1](../../claims/Yin_C_G0954_v1.md#comparison) | The quotient determinant supplies the leading power and evaluations with multiplicities. |
| [Finding](#finding) | [C954 v4 bound](../../claims/Yin_C_G0954_v4.md#statement) | I used (1) at absolute height and positive integral width in rank at least two. |
| [Finding](#finding) | [C954 v4 descent](../../claims/Yin_C_G0954_v4.md#lattice) | I checked the orbit, common support, height, integral functional and difference lattice. |
| [Finding](#finding) | [C955 v1 discriminant](../../claims/Yin_C_G0955_v1.md#finite) | I checked the polynomial identity and degree-one convention used through v1. |
| [Finding](#finding) | [C955 v1 estimate](../../claims/Yin_C_G0955_v1.md#infinite) | I checked the Vandermonde proof of (5) with the leading coefficient restored. |
| [Finding](#finding) | [C345 v331](../../claims/Yin_C_G0345_v331.md#energy) | I checked the reflected pairs and independent moments underlying the two-copy estimate. |
| [Finding](#finding) | [C345 v172](../../claims/Yin_C_G0345_v172.md#disk) | I checked the sign and zero-mass convention for the circle energy proved directly in v1. |
| [Finding](#finding) | [C345 v919 coefficient minima](../../claims/Yin_C_G0345_v919.md#content) | I checked the unweighted coefficient comparison underlying the weighted calculation in v1. |
| [Finding](#finding) | [C345 v919 comparison](../../claims/Yin_C_G0345_v919.md#wronskian) | I identified the earlier scale from the first nonzero determinants as context. |
| [Finding](#finding) | [C345 v352](../../claims/Yin_C_G0345_v352.md#resultant) | I checked the comparison with the earlier angular derivative resultant. |
| [Finding](#finding) | [C345 v353](../../claims/Yin_C_G0345_v353.md#decision-cyclic-angular-derivative-reviewed) | I verified the historical selection of the v352 argument for that comparison. |
| [Finding](#finding) | [C904 v290 scale](../../claims/Yin_C_G0904_v290.md#wronskian) | I checked the comparison with the initial terms on smaller circles. |
| [Finding](#finding) | [C904 v290 point](../../claims/Yin_C_G0904_v290.md#energy) | I checked the one-point interpretation of the signed circle comparison. |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | The v1 preprint uses probability Haar measure and natural logarithms. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | The audit derives the leading-coefficient formula from centered Jensen. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula, boundary contributions and zero-free Poisson calculation. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 supplies both integration orders for the separate nonnegative parts. |
| [Finding](#finding) | [Hun74 contents](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 applies after clearing denominators over the polynomial domains. |
| [Finding](#finding) | [Hun74 irreducibility](../literature/Hun74/readme.md#eisenstein) | Theorem III.6.15 applies at the prime variable in the example. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 counts multiplicities under the strict boundary inequalities used here. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | The valuation divided by the ramification index restricts to the ordinary rational valuation. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | Proposition 2.7 permits a finite field extension for the finitely many grid specializations. |
| [Finding](#finding) | [Mah64](../literature/Mah64/readme.md#mahler-on-the-discriminant) | The reprint identifies the source for degree at least two as inspected in R2441. |
| [Finding](#finding) | [R3092](Yin_R_G3092_v1.md#finding) | I checked the independent coverage of the v1 product, contacts, finite places, energy and width. |
| [Finding](#finding) | [R2440](Yin_R_G2440_v1.md#finding) | I checked coverage of the directional height estimate and geometric descent used in (4). |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | I checked coverage of the quotient calculation for repeated roots. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the scope of the strict-record definition and deduction. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | I checked the recorded inspection of Mahler’s Theorem 1 and the degree-one qualification. |
| [Finding](#finding) | [S80 question](../../strategies/Yin_S_G0080.md#test) | I checked the scope of the width question as context only. |
| [Finding](#finding) | [S80 mechanism](../../strategies/Yin_S_G0080.md#mechanism) | The disk construction is an additional objective beyond the complete product estimate. |
