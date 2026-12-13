---
author: Yin
---

# Independent whole-proof review of the two-class gap at effective order at least seven

<a id="finding"></a>
## Whole-proof finding on the order-seven threshold

At 2026-12-12T19:15 UTC I found the full [G0345 v906 argument](../../claims/Yin_C_G0345_v906.md#statement) mathematically valid and recommend acceptance at the scope below.
The reviewed working file has SHA256 `BA1B02FEECA32C87CD20674B1C5317AF31FDF56928E29B281C811BD1FD9609AB`.
The v905 citation correction described below preserves the argument.
I made no adoption decision.

I was the separate reviewing agent for Yin, outside development or repair of the proof.
I received the fixed candidate, review instructions and areas to check without proposer dialogue, defenses or prior verdicts.
I formed my findings from the candidate and necessary arguments before comparing [R1494](Yin_R_G1494_v1.md#finding) on v903 and [R1473](Yin_R_G1473_v1.md#finding) on the analytic denominator at their stated scopes.
After reaching my conclusions I also compared the relevant parts of [R1503](Yin_R_G1503_v1.md#finding) and [R1504](Yin_R_G1504_v1.md#finding) and checked the additional applicable source passages.
I relied on no parallel verdict for the proof or its interfaces.
The initially checked v904 and v905 files had respective SHA256 values `B91CF44F6A4589AE41B20103D0BF0F26F9C88F1B81B805B8460327550EC72C60` and `DE9761FCE779EF0C31B13B0974C50656BC03BBE01C6400D25D84ABFC4AC0FA91`.

### Exact conclusion and reduction

For each fixed \(n\ge7\), nonzero integer rows with \(A(0)=1,\ B(0)=0,\ b=\operatorname{ord}_0 B\) and \(B\ne\pm z^b A\) cannot have \(\max_{\zeta^n=1}m(A+\zeta B)\to0\), even without congruences.
The words “such a sequence” in (2) retain the signed-translate exclusion.
Dropping it would allow \(A=1,\ B=z\) with all means zero.
Each mean is a total natural logarithmic circle mean and is nonnegative by the constant term one, so for fixed \(n\) vanishing of the sum of the \(n\) means is equivalent to vanishing of their maximum.
Zero values are included in the argument.

With the two congruences modulo \(d\), rotating \(z\) by \(\omega^d=1\) gives \(A+\omega^b B\).
The image has order \(d/\gcd(d,b)=n\), so every mean equals \(m(A+B)\).
For \(n\to\infty\), [v903 (1)](../../claims/Yin_C_G0345_v903.md#statement) gives a lower bound eventually at least \(\tfrac12\log\theta>0\) outside that same exception.
For the remaining finitely many \(n\ge7\) the exclusion of sequences gives a positive infimum at each order.
Taking the minimum proves the absolute gap in (1).

I checked the growing-order input through its proof.
In the [finite test](../../claims/Yin_C_G0345_v903.md#finite) all retained coordinates lie through \(2k\).
Strict enlargement below \(\theta\) forces \(3/4<c=1/M<(\sqrt{17}-1)/4\) and unit first difference coefficient by the two-coordinate test.
In the early branch, \(t=c^2<(9-\sqrt{17})/8\) makes \(4t^2-9t+4\) and \(5-8t\) positive.
The two maximizations give \(5t/4+t/(5-8t)\le2\), impossible since the resulting quartic in \(M\) is increasing there and equals \(\theta^2(40\theta-53)<0\) at \(\theta\).
Otherwise inversion exchanges \(a_{2k}\) and \(1-a_{2k}\), allowing zero, and the three-coordinate inequalities give \(1-c^2-c^3\ge0\), also impossible.
These are the [Smy71 tests](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) and [early](../literature/Smy71/Yin_U001.md#smy71-early-coefficient-branch) and [late](../literature/Smy71/Yin_U001.md#smy71-late-coefficient-branch) calculations at finite degree.

At \(r=e^{-s}\) removing the shift costs \(r^{-b}\) after normalization and diagonal conjugation costs at most \(r^{-2k}\), hence \(H(s)\ge\log\theta-2Js\).
For a nonunit initial coefficient the first term alone suffices.
In the [annular calculation](../../claims/Yin_C_G0345_v901.md#annulus) zeros and poles of the ratio have the same absolute cost \(O((1-|a|/\rho)/s)\) after radial averaging.
At \(e^{-s/3}\le\rho\le e^{-s/4}\) both rotated polynomials have means in \([0,H(s/4)+\log2]\), by their constant terms and the row maximum.
Thus both individual Jensen sums and the integral of the absolute boundary logarithm of their ratio are \(O(1+H(s/4))\), using the two orders of the ratio for its positive and negative log parts.
With the Wronskian \(W\) and \(G=W/(bu z^b)\) of v903, \(G/A^2\) has first correction \(Ja_k/b\) at \(k\).
The [inner-factor calculation](../../claims/Yin_C_G0917_v5.md#coefficient) uses separate factors and only positive Fourier indices in the logarithmic term.
Thus unequal degrees are harmless and [subtracting](../../claims/Yin_C_G0345_v901.md#centering) \(\log J-\log b-b\log r\) preserves the coefficient, giving the factor \(J|a_k|r^J\) and the upper estimate for \(\log J-m_r(W)\).
After deletion the product is at least \((1-e^{-1})/2\) for \(|v|\le1-1/n\) and \(\gg n\) otherwise by the [nearest-point identity](../../claims/Yin_C_G0345_v902.md#fiber).
Only the deleted value needs the Wronskian estimate.
In [v903 (8)](../../claims/Yin_C_G0345_v903.md#iteration) the remainder \((C_6/n)^\ell H(0)\) vanishes for each input first, and \(s=1/(nJ)\) leaves the absolute error \(O(\log(2n)/n)\).
No sharpness example is needed for this implication.

In the exceptional case the sum equals \(A(1\pm z^b)\), so unit row gcd forces zero measure.
For the [padded minimum](../../claims/Yin_C_G0345_v903.md#consequences), all nontorsion roots of \(A\) would be exactly the roots of the irreducible minimum, with multiplicity one.
Rotation preserves this multiset and the nonzero constant fixes the scalar, forcing support differences divisible by \(d\).
Nonunit leading or nonzero nonunit constant coefficients already give at least \(\log2\).
The minimum itself need not have a two-class presentation at such an order.
For example \(Q=z^6-z^5-\cdots-z-1\) has consecutive support while \((z-1)Q=z^7-2z^6+1\) has effective order seven modulo seven.
On \(|z|=r>1\) sufficiently close to one, \(r^6(2-r)>1\), so \(z^6(z-2)+t\) has six roots inside for \(0\le t\le1\) by continuity.
At \(t=1\) the only unit-circle root is the simple root one, hence \(Q\) has just one root outside and all others strictly inside.
A proper monic integer factor missing the exterior root would have nonzero constant of modulus below one, proving irreducibility.

### First discrepancy and local mass

Write \(u=[z^b]B\).
If \(|u|\ge2\) take the zero model and \(c=u,\ J=b\).
Otherwise \(u=\pm1\), so exclusion of the translate gives a finite \(J>b\) and a nonzero integer \(c\).
Substitution of common positive powers multiplies both orders by the same integer, preserves the first discrepancy coefficient and every unit-circle mean in (2), and allows \(J\to\infty\).
In the monomial case take one subsequence with \(b/J\to\beta\in[0,1]\).

I checked [v904 (A)](../../claims/Yin_C_G0345_v904.md#area) for \(k=2\) directly.
After division by the full polynomial gcd the vector is entire with no common zero, each scalar form is nonzero as a function, and any pair among three distinct rotations has determinant of modulus at least \(2\sin(\pi/n)\).
In a violating sequence rescale the eightfold disk to the unit disk.
Choose a disk with at least half the supremum of masses over the admissible disks.
For center \(b\) and radius \((1-|b|)/4\) its mass \(M\) is at least half the target mass since the disk at zero contains the target.
The double disk has mass \(O(M)\) by a bounded cover with half-radius disks, and all three zero counts there are \(o(M)\).
Rescale the selected disk to unit radius and subtract the harmonic extension from a circle of radius \(3/2<R<2\) avoiding zeros and boundary mass.
The Green kernel is between zero and \(\log(4/|z-a|)\) on \(|z|\le4/3\), uniformly integrable there in area.
The boundary potential interchange is justified by the bounded positive logarithm and the signed circle mean \(\log\max(R,|a|)\).
After division by \(M\) the envelope is bounded in local \(L^1\), and each scalar logarithm differs from its nonpositive harmonic part by \(o(1)\) there in \(L^1\).

By the Poisson bounds the three harmonic parts have simultaneous subsequential limits, each harmonic or locally uniformly \(-\infty\).
Every pair gives the full envelope up to \(O_n(1/M)\) by norm equivalence, so no pair can have both limits \(-\infty\).
The potential errors pass through a finite maximum in \(L^1\).
Every pair therefore has the same continuous limiting maximum.
At each point a pair attains it, so some pair agrees on an open set and hence everywhere.
That pair's maximum is harmonic, contradicting mass at least one against a smooth cutoff equal to one on the unit disk by distributional convergence.
This proves the required fixed-form estimate independently of the large-prime assertion.

Apply (A) at twice the target radius and test with a cutoff supported there, equal to one on the target disk, with \(\|\Delta\chi\|_1=O(1)\).
The bounded difference of the two log norms costs \(O_n(1)\) in this test.
Restoring the gcd adds its zero measure once, already covered by the original counts on the sixteenfold disk.
This proves (5), with no coprimality assumption.

### The two bounds in (4)

The envelope is subharmonic, equals \(\log|A|\) near zero and has integrable logarithmic singularities at common zeros.
Its centered means start at zero and are nondecreasing in the radius by the [Jensen identity](../../claims/Yin_C_G0345_v904.md#height).
The [analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) applies after either real dilation.
For an interior root \(\alpha\) of a dilated polynomial the reflected factor dominates because the squared modulus difference is \((1-|\alpha|^2)(1-|z|^2)\).
Exterior roots have harmonic logarithms, and circle roots give the radial \(L^2\) log series with coefficients of size \(O(1/j)\).
The Poisson extension of the maximum thus majorizes both logarithms even with common boundary roots.
Returning to the model notation of v906, the difference \(g_B-Mg_A\) is bounded by two and vanishes to order \(J\), giving (6) by division by \((z/R_0)^J\) on increasing circles.
Then \(W\ge0\) has mean \(\log2+H_0-m_r(P_1)\le\log2+H_0\).

Once \(\mu<\log(8/7)\), (5) on a fixed cover gives bounded mass through \(3/4\).
The lower Harnack factor from \(3/4\) to \(1/2\) is \(1/5\).
For two distinct forms it bounds the difference of the means from below by \((m_c+\log2)/5-O_n(1)\), while Jensen bounds it above by the mass times \(\log(3/2)\).
Thus \(m_c=O_n(1)\), and adding \(\log(4/3)\) times the central mass to the Jensen estimate at \(3/4\) controls the weight \(\log(1/|z|)\) through \(1/2\).

On a sixteenfold enlargement the depth \(1-|z|\) is between \(0.84t\) and \(2.16t\).
Separation gives \(O(1/t)\) disks per layer and bounded overlap within and across layers.
For each counted zero \(a\), \(\log(1/|a|)\ge0.84t\), and the Jensen weight on the original layer is at most \(4t\).
Thus the zero costs cover the weighted counts and the constant in (5) on disks with such a zero.
Their total is \(O(n\mu)\).
Layers meeting the radius \(R_0\) or its interior with \(Jt\le K\) satisfy \(Jt\ge1/4\) and cost \(O_n(1+\log K)\).

For \(Jt>K\) the enlargements lie inside \(R_0\).
On disks left after charging zeros, Harnack gives a lower factor \(15/17\) on the disk and an upper factor \(9/7\) on its double.
Each bad disk therefore uses \(\gg t^2Jt\) of the available \(O(t(1+H_0))\) area integral with bounded overlap.
Multiplication of their count by \(O_n(t)\) gives (8).
On a good double disk, with \(\lambda=Jt\), one has
\[
  2|g_A|\ge |g_A+g_B|-|g_B-Mg_A|
             \ge 2e^{-\lambda/8}-2e^{1-0.98\lambda}.
\]
Thus \(g_A\) has no zeros there and \(\log^+|B/A|\le |B/A-M|\ll e^{-0.8\lambda}\) for large \(K\).
Testing the difference from the harmonic \(\log|A|\) gives the same mass bound on the original disk.
Summation costs \(O_n((1+H_0)/K+e^{-0.8K})\), so \(K\) can be fixed in terms of \(n\) to absorb the \(H_0\) term.

Now Harnack bounds \(W\) through \(5/8\) by \(11(\log2+H_0)\) for late inputs.
Equation (6) costs at most \(2e(5/8)^J\), so \(A\) is zero-free there and the Jensen integral at \(5/8\) is exponentially small by comparison with \(\log|A|\).
On \(|a|\le1/2\), \(\log((5/8)/|a|)\ge\log(5/4)\), so this also bounds the mass needed to restore the full central weight.
For fixed large \(S\), eventually \(1-e^{-S/J}\ge S/(2J)\), hence only \(Jt\ge S/4\) enter outside the center.
The resulting cost is \(O_n(\mu+1/S+e^{-0.2S})+o(1)\), proving (4) even at fixed \(n\ge3\).

### Charts and the half-plane estimates

A zero visible in the rectangle has Jensen cost at least \(1/(JL)\) and restricts \(x\) to an arc of length at most \(2L/J\) modulo \(2\pi\).
The union costs \(O(n\mu L^2)\).
One can take \(L=\min(\sqrt J,\mu^{-1/4})\) eventually with the second entry infinite at \(\mu=0\).
A value \(\xi^n=1\) of the cancelled ratio forces \(P_{\xi^{-1}}=0\), including at a common zero.
The dyadic exclusions from (7) cost at most \((\log2+H_0)S_0^{-1/2}/(1-2^{-1/2})\).
This count uses no independence.

For each fixed dyadic \(s\ge S_0>4\) the disk of radius \(3s/4\) about \(s\) is eventually in the rectangle and has real part greater than one.
The pullback of \(W\) is nonnegative harmonic there, giving the factor five on the interval \(|t-s|\le s/2\).
Those intervals overlap and cover the required ray.
For each fixed compact portion of it, the lower bound for \(|g_A+g_B|\) is \(2e^{-5\sqrt{2t}}\), against error \(2e^{1-t}\) from (6).
As on a good disk this gives (10) for large \(t\).
Montel on successively larger interiors gives a spherical subsequence, also taking \(v_x\to v\) when present.
The finite ray bounds exclude constant infinity.
Near a finite hit of a puncture, spherical convergence becomes ordinary local uniform convergence, so Hurwitz forces a constant limit there and then everywhere.
The ray asymptotic excludes such constants for the zero model and \(\beta>0\).
For \(\beta=0\) the assertion uses a compact subset of regular arcs, with the extra discarded probability in the text.
No estimate on an entire growing ray for one input is required.

I checked the following [v905 premises](../../claims/Yin_C_G0345_v905.md#test) directly, allowing poles.

* The disk covers \(X\) since its complement in the sphere has at least three points.
  The lift of the disk inclusion is injective and normalized, with the rotation and conjugation symmetries by uniqueness.
  Its increasing real radius ends at one because an interior endpoint would cover the puncture.
  A peripheral loop has infinite order by winding.
  Its cyclic quotient cannot be a finite-modulus annulus since the lifted punctured disk would extend with nonzero value and zero winding.
  Freeness excludes an elliptic element.
  In the translation quotient winding forces a simple zero, giving the logarithmic coordinate and the derivative estimate (3) of v905.
* For \(x=z^n\) the branches differ by Möbius transformations.
  The two ordinary covered points \(0,\infty\) give exponent \(q=1/n\) and the puncture gives exponent zero.
  The resulting Schwarzian is
  \[
    \frac{1-q^2}{2x^2}+\frac1{2(x-1)^2}-\frac1{2x(x-1)} .
  \]
  The possible difference has only simple poles at zero and one and decays as \(O(x^{-3})\), hence vanishes.
  The beta integral recursion gives the two solutions \(H_-,x^q H_+\) with \(P=(1-q)/x+1/(x-1)\) and \(Q=(1-2q)/(4x(x-1))\).
  Substitution in \(2Q-P'-P^2/2\) gives the displayed expression.
  Vanishing and monodromy at zero reduce the Möbius ambiguity to a scalar.
  At one the two unnormalized integrals diverge with bounded difference, so the ratio of their values at zero in minus-over-plus order gives \(\pi'(0)=R\).
  In particular \(\psi\) is the ratio of the unnormalized integrals in plus-over-minus order.
* On the upper half-plane the kernel argument has derivative \(\Im x/(2|1-tx|^2)>0\) in \(t\) and stays in \((0,\pi/2)\).
  Pairing with the increasing weight \(t^{2q}\) gives \(\Im\psi>0\), while \(0<\psi<1\) on the real interval below one.
  Thus the transform \(B\) of v905 has positive imaginary part on the upper half-plane and is analytic across that interval.
  Its disk bound follows from Schwarz applied to \(\phi\).
  The positive Poisson measure has finite mass by its central value and no support on the open zero-boundary arc.
  The real support points \(t\ge1\) contribute coefficients \((1+t^2)t^{-j-1}\), bounded by two and nonincreasing for \(j\ge1\).
  Infinity contributes only a nonnegative linear term.
  Differentiation at zero gives \(b_1=aq/(2(1-a^2)(1-q^2))\), \(a=1/R\), so every possible resonance is controlled.
* In v905 (6) the quadrant damping has real exponent before the minus sign at least \(\epsilon |w|^{3/2}\cos(3\pi/8)\).
  For \(c<\eta\) positive the ray bound is finite.
  After damping and passage to the limit, boundedness allows use of the line \(\Re w=\epsilon\), where the bound is \(e^{c\epsilon}\|H\|_\infty\).
  Letting \(\epsilon\downarrow0\) then \(c\uparrow\eta\) recovers the exact constant independently of where ray decay starts.
  This uniformity permits \(S_0\to\infty\) even at a test point \(s<S_0\).
  The bounded Poisson integral in v905 (7) applies to the whole difference.
  For \(\lambda=\eta-t>0\), the bounded harmonic extension of \(e^{\lambda(\epsilon+iy)}\) is \(e^{\lambda(2\epsilon-\bar w)}\), with value \(e^{\lambda\epsilon}e^{-\lambda(s-\epsilon)}\) at \(s\).
* The half-plane is simply connected, so the chosen lift on the terminal ray extends throughout.
  At delay one its modulus is at most \(e^{-s}\) in the zero case.
  For \(0<\beta<1\), delay \(\beta\) gives both contractions \(U,U_0\), and delay \(\eta=1-\beta\) applied to their disk transforms gives (8) of v905.
  Subtract the finite list \(jn\beta<\eta\), \(j\ge1\).
  The scaled remaining model tail is bounded by the disk series for \(\Re w\ge1\) and by boundedness on the residual strip.
  Strictly lower frequencies cost \(o(1)\) in (7), higher ones cost \(o(1)\) in the scaled tail and at most one equal frequency costs \(b_1\).
  The inverse disk transform and the covering have difference quotients tending uniformly to \(1-a^2\) and \(R\) near zero.
  Applying these to differences yields \(R(1-a^2)(1+b_1)\) uniformly for fixed \(n,\beta\), with no separate Taylor remainder of order \(e^{-2\beta s}\).
* For a regular stationary \(v\), centering the lift at \(\phi(v)\) gives the entire disk representation \(\Pi_v(\{|t|\le e^{-s}\})\) as a containing set for \(F(s)\).
  Since \(\pi'(\phi(v))\phi'(v)=1\), the modulus of \(\Pi_v'(0)\) is \((1-|\phi(v)|^2)/|\phi'(v)|=L(v)\).
  The logarithmic coordinate gives \(1-|\phi|^2\asymp_n1/\log(1/|z-\zeta|)\) in the inward sector and \(|\phi'|\asymp_n1/(|z-\zeta|\log^2(1/|z-\zeta|))\).
  Angular logarithms dominate the absolute log singularities on radii near one.
  Thus \(\int\log|\phi'|=-\log R\) by nonvanishing and the mean value identity.
  Parseval gives \(\int|\phi|^2\ge R^{-2}\), hence \(\int\log L\le\log(R-R^{-1})\) by concavity.

Duplication and the convergent log gamma series at \(\pm q,\pm2q\) cancel the linear gamma terms and give exactly the odd terms in v905.
Using \(\zeta(m)\le3/2\) for \(m\ge3\) gives
\[
  0<\log R< 2/5+8/315 <0.426
   < 2\big(27/127+(27/127)^3/3\big)<\log(1.54).
\]
Here \(\log2<0.7\) follows already from the first four terms of the exponential series at \(0.7\).
Thus \(0<C_n'<77/50-50/77+7/96<0.964\) and \(R<1.54<(1+\sqrt5)/2\).

### Returning to the coefficients

The signs in \(F_x,M_x\) reverse together and the test extends continuously through infinity with value one.
At common zeros cancellation changes no integral.
The discrepancy divided by \(z^J\) has nonzero constant \(c\), so Jensen gives numerator mean at least \(\log|c|-s\) at \(r=e^{-s/J}\).
Subtracting \(H(s/J)\) and adding \(s\) proves (11), including logarithmically integrable circle zeros.
For \(I_i(s)\) the integral on input \(i\), (4) gives
\[
  \liminf_i I_i(s)\ge h-O_n(1/s),\qquad
  h=\log2\ \text{in the zero model and }h=0\ \text{otherwise}
\]
for fixed large \(s\).

For fixed \(s,S_0\) a violation of the limiting supremum estimate passes to a violating subsequence by continuity and the chart property.
The zero and moving models therefore have upper bounds \(B_s=R+o(1)\) and \(B_s=C_n'+o(1)\) respectively for the scaled test in this limit.
With excluded fraction \(p_i\), the logarithmic upper bound is
\((1-p_i)\log(B_s+\epsilon)+p_i(s+\log2)\) eventually for any \(\epsilon>0\).
This retains the factor \(1-p_i\) even when the first logarithm is negative.
Take the input upper limit, let \(S_0\to\infty\) at fixed \(s\), remove slack, then let \(s\to\infty\).
The resulting bounds \(\log R<\log2\) and \(\log C_n'<0\) contradict the respective lower bounds.

For \(\beta=0\), \(D_s^*\) is positive and continuous on regular arcs by the nonzero derivative and joint spherical continuity on compact parameter sets.
The family \(\Pi_v\) omits three fixed values and has \(|\Pi_v(0)|=1\).
Normality gives a common smaller disk of bounded Euclidean values, since any contrary sequence blowing up at points tending to zero has a spherical subsequence finite at zero.
Cauchy's estimate there and \(d_v\le2\) elsewhere give a uniform bound on \(D_s^*\) for all \(s\ge1\).
The derivative gives pointwise convergence to \(L(v)\) since the denominator tends to one.
On a compact part of the arcs, subsequence selection gives \(e^sD_x(s)\le D_s^*(v_x)+\epsilon\) eventually on the retained angles.
Before deletion \(v_x=-u e^{ibx}\) is exactly uniform since \(b\) is a positive integer.
Replacing the restricted comparison by its full mean costs at most the deleted probability times \(s+\log2+|\log\epsilon|\) for \(0<\epsilon<1\).
Take the input upper limit, send \(S_0\) to infinity, exhaust the regular arcs, then use dominated convergence in \(s\) at fixed \(\epsilon\).
Finally subtract the logarithms from a common upper bound to apply monotone convergence as \(\epsilon\downarrow0\).
This gives the strictly negative mean above, with no assumption that the retained phases are uniform.

For \(\beta=1\) the ray bound applies to \(F\) itself.
Removing \(z^b\) preserves the disk contraction before multiplication by \(r^{-b}\le e^s\).
Radial moduli of the denominator tend to the boundary maximum away from the finite common zero set.
Thus Parseval on increasing circles and bounded convergence justify the norm calculation with boundary modulus \(r^{-b}\min(1,|F_x(s)|)\).
Here \(k=J-b>0\), and
\[
  D-uC=c r^k C(0) z^k+O(z^{k+1}).
\]
Projection of \(D(x_0+x_1z^k)\) onto degrees \(0,k\) therefore gives exactly (12).
For a unit input the squared polynomial modulus has mean one and supremum at most two, uniformly in \(k\).
The upper limit of the selected essential supremum is at most \(R+o(1)\) as \(s\to\infty\) since \(r^{-b}\to e^s\) at fixed \(s\).
The squared norm cost \(2e^{2s}p_i\) disappears only after the input upper limit and \(S_0\to\infty\) at fixed \(s\).

Conversely \(C(0)=e^{-H(s/J)}\le1\) has input lower limit at least \(e^{-O_n(1/s)}\).
The lower entry has modulus at least \(r^k C(0)-\sqrt{1-C(0)^2}\) since \(|c|\ge1\) and \(k>0\).
As \(k/J\to0\), \(r^k\to1\) at fixed \(s\).
Both absolute diagonal entries thus tend to one and the lower entry has lower limit at least one in the successive limits.
No convergence of \(c\) or fixed index is needed.
The Gram matrix has trace \(2a^2+(b')^2\) and determinant \(a^4\) for the stated absolute entries, giving the increasing norm \((b'+\sqrt{(b')^2+4a^2})/2\).
This forces the golden ratio as a lower bound, contradicting \(R<1.54\).

### Source completeness and limits

I accept the following established inputs at statement and application depth.
I checked the project deductions above directly and did not audit the original publications in full.

* I used [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure), [Hay59 Part I §1.2 (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) and [Bel17 pp. 3, 6–7](../literature/Bel17/Yin_U001.md#bel17-u001) at the recorded normalization, boundary-zero and cyclotomic scopes.
  Each polynomial to which centered Jensen is applied has nonzero constant after removing its indicated initial power.
* [CE11, arXiv:math/0607743v2, §3, Theorems 3.1–3.2](https://arxiv.org/pdf/math/0607743v2#page=5) uses \(2dd^c=\Delta/(2\pi)\) in measure notation.
  The functions are subharmonic on neighborhoods of the closed disks and have finite Riesz mass there.
  Continuity at the center permits passage to lower radius zero, and open versus closed counting disks agree after radius integration.
  Lemma 7.2 and Theorem 8.1 motivate the method only, since the latter assumes omission.
* [ABR01, second edition, 17 July 2020 copy](../../literature/pdf/ABR01.pdf), 1.15, 1.20–1.21, 3.4, 6.12, 6.15, 6.39, p. 123 and 7.3, 7.5, gives the probability disk kernel, Harnack factors in dimension two, positive measure representation, almost everywhere boundary recovery for integrable data, holomorphic Schwarz lemma and bounded Poisson reproduction on shifted half-planes.
  Nonnegative harmonic functions follow by adding a positive constant and letting it decrease to zero.
* [Zal75 §5, p. 816](https://www.math.stonybrook.edu/~bonifant/MAT402-s19/Zalcman.pdf#page=5) gives Montel for omission of three fixed spherical values and the associated Hurwitz and little Picard applications.
  [L. Ryzhik, Math 215 Complex Analysis, 25 November 2013](https://math.stanford.edu/~ryzhik/STANFORD/STANF215-13/stanf215-notes.pdf), Theorem 8.30, applies locally after translation of the finite omitted value.
  Its Lemma 6.8 is the continuous-boundary quadrant estimate for exponential growth.
  The damping argument in v905 handles boundary limsups directly.
* [C. McMullen, Advanced Complex Analysis, 2 December 2025](https://people.math.harvard.edu/~ctm/papers/home/text/class/harvard/213a/course/course.pdf), Theorems 2.1, 2.27 and 4.39, covers uniformization, Schwarz and specifically the disk cover for a spherical region missing at least three points.
  [Hat02 §1.3](../../literature/pdf/Hat02--author-electronic.pdf#page=70), Propositions 1.31, 1.33–1.34, 1.36 and 1.39–1.40, supplies the lifting and subgroup facts for the surfaces and cyclic action here.
  Local inverses make the lifts holomorphic.
* I checked Nat26, NIST DLMF [5.12.1](https://dlmf.nist.gov/5.12#E1), [5.5.1 and 5.5.5](https://dlmf.nist.gov/5.5), [5.7.3](https://dlmf.nist.gov/5.7#E3) and [5.8.2](https://dlmf.nist.gov/5.8#E2) online on 2026-12-12 UTC.
  The beta arguments are positive and \(2q<1\) permits the log expansions.

The references above supply precise locations for classical inputs named in v906 and v905.
The consuming records should retain those locations or equivalent checked references.
In the initial [v905, line 52](../../claims/Yin_C_G0345_v905.md#cover), the pages of [KRS11, arXiv:0911.0758v1](https://arxiv.org/pdf/0911.0758#page=8) are relevant but the section reference omitted §4.1.
Theorem 3.2 is on p. 8 and the Schwarzian and hypergeometric calculations include Lemmas 4.5–4.6 and (4.2)–(4.4) on pp. 10–11.
[KR14, introduction and Theorem 1.1](https://arxiv.org/pdf/1405.0383#page=1) treats analytic functions.
Neither comparison supplies the meromorphic bound.
I verified that the updated v905 with SHA256 `75EB9670C769F43195B807AB62C029E5CAC895F4B9E540AE520970169EC128DB` corrects that locator and appends its assessment without changing the mathematics.
At 2026-12-12T19:18 UTC I also compared v904 at SHA256 `B034B52DDF21B4CA55C3ED41CD2ABB2F52797A2204780CD5876D1F4281388F88`.
The added assessment and the page range correction in the unrelated example at line 931 leave both inspected passages unchanged.
These citation details leave no unresolved mathematical premise.

This finding covers v904 only at (A) for two coordinates and the Jensen formula, and v905 at the estimates and uniformity used above.
It makes no assessment selection for either dependency and requires no large-prime factorization or premise from a later version.
It gives no numerical \(\delta\), assertion for orders two through six, gap for an arbitrary factor with uncontrolled cofactor, or completion of the [unrestricted Lehmer Task](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth).
This is an independent mathematical proof review without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement and reduction](../../claims/Yin_C_G0345_v906.md#statement) | All quantifiers, (1), exclusion under (2), effective order, total measure, common factors, unit gcd, padding and uniform gap. |
| [Finding](#finding) | [Models](../../claims/Yin_C_G0345_v906.md#models) | Both alternatives in (3), powers, indices, subsequence and exact scope of (4). |
| [Finding](#finding) | [Radial mass](../../claims/Yin_C_G0345_v906.md#area) | (5)–(8), center, multiplicities, dyadic cover, absorption and decay proving (4). |
| [Finding](#finding) | [Charts](../../claims/Yin_C_G0345_v906.md#charts) | Both discarded sets, compact exhaustion, (9)–(10), poles and exceptional phases. |
| [Finding](#finding) | [Coefficient transfer](../../claims/Yin_C_G0345_v906.md#transfer) | (11), uniform upper limits, moving and stationary comparisons, integration and order of limits. |
| [Finding](#finding) | [Coalescence](../../claims/Yin_C_G0345_v906.md#coalescing) | Endpoint at one, variable index, (12), boundary norms, lower limit and contradiction. |
| [Finding](#finding) | [Growing order](../../claims/Yin_C_G0345_v903.md#statement) | Lower bound (1) with absolute error and the same exception. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0345_v903.md#finite) | Both finite coefficient branches for the lower bound. |
| [Finding](#finding) | [First scale](../../claims/Yin_C_G0345_v903.md#scale) | Integral series, dilation and bound (3). |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0345_v903.md#derivative) | Two rotation logs and the averaged derivative estimate. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0345_v903.md#wronskian) | First discrepancy, centering and the one-sided estimate. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0345_v903.md#iteration) | Deleted product, absorption and growing-order bound. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0345_v903.md#consequences) | Exception, unit row gcd and nontorsion root invariance only. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0147_v199.md#separation) | Analytic part for dilated rows, interior and boundary zeros, normalization and disk bounds. |
| [Finding](#finding) | [Local forms](../../claims/Yin_C_G0345_v904.md#area) | Proof of (A) for three fixed forms and two coordinates, with eightfold enlargement. |
| [Finding](#finding) | [Centered formula](../../claims/Yin_C_G0345_v904.md#height) | Subharmonic identity (6) only, including its application with common zeros here. |
| [Finding](#finding) | [Half-plane tests](../../claims/Yin_C_G0345_v905.md#test) | Meromorphic domains, three decay hypotheses, distance, constants and uniformity. |
| [Finding](#finding) | [Cover](../../claims/Yin_C_G0345_v905.md#cover) | Normalization, cusps, Schwarzian, beta integrals and bounds on R. |
| [Finding](#finding) | [Resonance coefficients](../../claims/Yin_C_G0345_v905.md#coefficients) | Positive measure and the uniform bound (5) for every index. |
| [Finding](#finding) | [Delays](../../claims/Yin_C_G0345_v905.md#decay) | (6) and (7), boundary growth, constants and Poisson frequencies. |
| [Finding](#finding) | [Moving lift](../../claims/Yin_C_G0345_v905.md#moving) | Zero and interior cases, contractions, all resonances and uniform restoration. |
| [Finding](#finding) | [Stationary lift](../../claims/Yin_C_G0345_v905.md#stationary) | Disk representation, uniform spherical test, derivative and integrable strict log mean. |
| [Finding](#finding) | [Centered Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Radial zero costs and first nonzero coefficient, allowing circle zeros. |
| [Finding](#finding) | [Logarithmic normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and probability arclength. |
| [Finding](#finding) | [Torsion factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic root sets and irreducibility for the padding argument. |
