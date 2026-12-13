---
author: Yin
---

# Independent whole-proof review of the simultaneous real reciprocal construction in G0917 v173

<a id="finding"></a>
## Finding on the common polynomial

**The argument establishes (1), all four bounds in (2), both separation assertions and (3) on one polynomial for every sufficiently large even degree.**
I found no mathematical gap or unresolved premise at this scope.
This finding supports a separate decision to accept the fixed [statement and proof](../../claims/Yin_C_G0917_v173.md#statement).
It makes no adoption.

At 2026-12-13T13:38 UTC I reached this finding for Yin as a separate Codex reviewer with no role in the proof's development.
I verified the candidate's SHA-256 `CAC7E946AB242FC2A99B49B9DEE4FB689F5ADEFD99F803C8C95980E67ACCBEA0` and checked the whole text through the last logarithmic comparison.
I received the fixed input and scope without proposer discussion, development summaries or defenses.
I formed my findings from the mathematical arguments, definitions and source unit before consulting the earlier project findings on the premises.

The quantifiers fix sufficiently large real \(X\), hence \(s=1/X\), then \(h,H_0,r_0\) as in the statement.
The baseline chart, \(U,\gamma\), the matrix and its factorization, \(\kappa\) and the tail constants can all be fixed from these data before the degree varies.
The single products cover every \(n\ge1\).
The paired products and their separations run through \(a,b,n\le d^{100}\), and the single distances concern orders through \(d^{100}\).
The discriminant and quotient conclusions concern powers through \(X\).
The proof gives neither a degree threshold uniform in these data nor a uniform positive lower constant for the quotients.
It gives no rational approximation, integral realization, extension of the paired tests beyond their window or conclusion on the [integer-polynomial problem](../../tasks/Yin_T_G0001_v1.md#contract).

### The input from v172

I checked the numerical table and the whole construction of [v172 (2)](../../claims/Yin_C_G0917_v172.md#statement).
The unit hypotheses of v172 (1) play no role here.
The products sum over primitive rotations without averaging, count both orders of the indices and divide the double sum by \(d\) alone.
Inverting each rotation exchanges the powers, so the symmetric table applies in both orders.

Use \(H,K,Y,B,\delta\) from v172.
The binomial coefficient in [G0219 v9](../../claims/Yin_C_G0219_v9.md#selection) contains the primes in \((N,2N]\), while each prime contributes at most \(2N\) by the valuation floor differences.
The upper bound \(4^N\) and dyadic summation bound the logarithmic prime sum by \(O(y)\), hence the count by \(O(y/\log y)\) on splitting at \(\sqrt y\).
The lower bound \(4^N/(2N+1)\) gives the reverse count up to a constant.
Subtracting these estimates at a sufficiently large fixed ratio supplies the absolute interval ratio \(Q_*\) used below.

The harmonic weight of \(r\mid l\) is \(J_{\lfloor L/(mr)\rfloor}/(rJ_L)\to1/r\).
Products of prime powers therefore give all joint limits needed for the truncated valuation functions.
I checked the three ranges separately.

* For \(p\le X^{1/3}\) there are at most \(2k_p\) neighbors per row and \(|w_p|\le1+k_p\).
  The stated diagonal dominates the absolute off-diagonal row sums, giving positive semidefiniteness by \(2|x_i x_j|\le x_i^2+x_j^2\).
  Through \(X^{1/6}\) the cost is \(O(X^{1/6}\log^2 X)\), and above it bounded \(k_p\) and the prime sum give \(O(X^{1/3})\).
  With \(t=v_p(a)\le k_p\), the first \(t\) summands average to one each and the others have numerator \(p p^{t-v}-p^{t-v+1}=0\).
  Thus the retained ratio \(p^u\le H\) gives the required weight \(1+t\).
* For \(X^{1/3}<p\le Y\), the number of primes times \(\delta^2\) is bounded absolutely.
  The sign law has mass one by reversal, and expansion of the exponential gives mean \(-b_0\), zero positive even moments on distinct signs and modulus at most \(\delta^3\) from order three on.
  For a nonempty range \(b_0\ge c\delta\) with absolute \(c>0\), using \(\log\cos\delta\ge-\delta^2\) for small \(\delta\).
  Each of the six \(|g_p|\) is at most \(6\log X\), so \(C\ge72/c\) suffices for nonnegative conditional densities.
  The matching cosine gives half its coefficient in either orientation, and unequal levels involving a higher phase give zero.
  The mean single-prime entry is consequently \(-g_p\), whose geometric average telescopes to \(-A_p\).
  Conditional independence and the unit modulus bound on each phase average give zero for two differing primes and at most \(B\delta^3\) for three or more, when \(m>X^{2/3}\).
  The empty range allows \(BI\).
* For \(Y<p\le H\), the density is nonnegative eventually and only absolute frequencies zero and one survive.
  The reduced ratio \(p\) gives \(-\log p\), higher powers give zero and several differing primes cost at most \(\log^2 H/B\), with \(m>Y\).
  Taking also \(C\ge256\) makes this at most \(sY/64\) since \(\log H\le2\log X\).
  These entries are invariant under common dilation.

Both phase matrices are positive semidefinite by the expected squared norm in each class for real coefficients.
Only one range can contribute at an off-diagonal entry.
The three matrices scaled by \(1/J_L\) and the extra unscaled diagonal give a positive semidefinite \(S_0\).
The sum defining \(T\) preserves positivity, so its diagonal bound \(C_X=B_0+2B+J_{\lfloor X^8\rfloor}\asymp B_X\) bounds every absolute entry.
For fixed \(X\) a single \(L>X^8\) suffices on the finite \(K\)-square.
The additional harmonic error is \(O(K/X^8)=O(X^{-4})\).
Thus the diagonal is \(C_X-\log a+O(X^{-3})\), and off-diagonal entries there are \(O(\log X)\).
This gives a gap \(2C_X+O(\log X)\gg B_X\) for \(a<b\le X\).

Write \(z=mn\) and \(W_1=s m\varphi(n)\).
For \(z\le K\) all divisor pairs lie in that square.
The diagonal transform of the negative limiting array at \(n>1\) gives \(\sum_{v\mid n}\mu_{\rm ar}(n/v)\log v=\log\Phi_n(1)\).
At \(b=ap^u\), dependence only on \(v_p(v)\) gives zero for \(n>1\) containing any other prime.
At \(n=1\) use the initial value and at \(n=p^w\) take the consecutive difference.
The small-prime weight then gives both mixed floors unless the ratio exceeds \(H\).
For a medium prime the weight stops after \(v_p(b)+w=3\).
The crossing to four can cost another \(3\log p\) besides the missing floor, but requires \(z\ge p^4>X^{4/3}\).
For \(Y<p\le H\) any deficit requires \(p^2\mid bn\), hence \(z>H\), and primes above \(H\) already force \(m>H\).

For \(z>H\) each positive target costs at most \(2X\log z/z<1/64\) relative to \(W_1\), since it requires \(n=1\) or a prime power.
The extra crossing costs at most \(6X\log z/z=o(1)\) in its range.
Several large primes cancel at \(n>1\) and cost at most \(W_1/64\) at one.
Writing \(\tau=\tau_{\rm div}\), the prime factors give \(\tau(n)/\varphi(n)\le\tau(n)^2/n\ll n^{-9/10}\) by the [divisor estimate](../../claims/Yin_C_G0147_v7.md#sampling) at \(1/20\).
Thus the error for three or more medium primes divided by \(W_1\) is \(O(X^{-1/3}\log X)\), and the approximation costs \(O(X^{-2})\) relatively.
For \(z>K\) the global entry bound alone costs \(O(XB_X K^{-9/10})=o(1)\) relatively in the transform.
These allowances fit inside \(1/4\) with absolute choices, outside precisely \(a=b,n=1\).

### Prefix and realization of the array

The [v13 linear correction](../../claims/Yin_C_G0910_v13.md#linear) uses \(B=1\) independently of v172's \(B\).
The \(C_k\) recurrence gives \(C_k(2\cos t)=2\cos kt\), so the stated \(q_k\) are the exact fixed residuals for the sampled sum.
In v13 the inversion \(v\sum_j u_{vj}=F_0(v)\) follows by summing the Möbius function over divisors.
The primitive character formula follows by inversion of the sum over all roots of order dividing \(n\).
Its prime-power values bound the prefix cost by \(\sum_{k\le h}|q_k|\) and give the relative bound \(1/(p-1)\) when the frequency misses \(p\mid n\).
For \(n\mid W\) in that construction the exponent \(7/10>2/3\) permits \(C_1\) before the auxiliary cutoff, including the finite protected orders.
For \(n\nmid W\), the largest exponent \(3/4+1/20<19/20\) permits the \(s/64\) allowance of v13 (10).
The coprime dilations exist by the simultaneous unit and residue-one congruences, including the single class for \(H_0=1\).
Uniform projection of unit classes gives the protected average and the new frequencies exceed \(h\).
Meeting one dilation or at least two costs at most \(2\sum|u_j|/J_1\) or \(2\sum|u_j|/(P_*-1)\) relatively to \(\varphi(n)\), respectively.
Each can be made at most \(s/64\), proving the asserted \(s/32\) version for a fixed finite \(\gamma\).

Fix a finite real Gram factorization of \(S_0\).
For any fixed \(\kappa>0\), \(R/\log R\) dominates the required fixed multiple of \(2T_*\) even after losing one prime per residue class modulo \(\operatorname{lcm}(1,\ldots,H_0)\).
No particular class is prescribed.
Eventually \(R\) exceeds \(L,X,h\) and the fixed support.
The two weights after division by \(Dp\) or \(Dp'\) in the quadratic sum are \(p/(p+p')\) and \(p'/(p+p')\) times the same outer product divided by \(T_*\).
Division by the labels in the linear sum gives exact opposites, including the cosines at protected angles.
This proves (4) for every sign choice.

For \(a,b<R\) a label in \(ak\) divides \(k\), excluding the fixed support at \(bk\), and any second label must coincide since the cofactors are below \(R\).
Writing \(k=pu\) gives exactly \(\sum_u(S_0)_{au,bu}/u\) by (4).
The same grouping kills the linear sum, and the remaining quadratic error is at most \(\sum_k\gamma_k^2/D\).
For \(a\ge R\), divisibility \(a\mid ip\) forces \(p\mid a\).
Two possible labels would force one to divide \(i<R\), so there are at most \(L\) hits.
The bound \(\sqrt{DR/T_*}=O(D^{3/4})\) now gives the high linear and quadratic bounds, even if the second coefficient is fixed.

The radial identity \(|1-\rho e(t)|^2=(1-\rho)^2+\rho|1-e(t)|^2\) gives integrable domination near radius one.
The coefficient \(-1/(2|k|)\) combines with its opposite and the real moments \(\beta_k/D\) to give the negative sign and exactly one \(D^{-1}\) in \(T^{(D)}\).
Using the divisor bound above, the added linear error vanishes for \(n<R\) and costs \(O(D^{3/4}R^{-9/10})=o(1)\) relative to \(\varphi(n)\) for \(n\ge R\), eventually at most \(s/32\).
For \(mn<R\) the relative quadratic error on scale \(m\varphi(n)\) is \(O(D^{-1})\).
For \(mn\ge R\) it is \(O(D^{1/2}R^{-9/10})=o(1)\), applying the two bounds separately as \(mv\) crosses \(R\) for \(v\mid n\).
This proves (5)–(6), including the high diagonal by \(D^{1/2}=O(R^{2/3})\).
The normalized dilated integral costs at most \(D^{-1}\sum_k|\beta_{bk}|/k\ll D^{-1/4}\log D\) through degree \(LQ_*R\), also at both radial endpoints.

### One sign choice

Collect all coordinates and both labels of each pair before squaring its sign coefficient.
The finite vector norms give bounds \(A DR,A D/R\) for the two sums of squares in the mesh argument, with \(A\) independent of \(D,\kappa,t\).
For a nonzero squared sum \(V_*\), the centered sign terms have total squared interval widths \(4V_*\), giving the two-sided exponent \(y^2/(2V_*)\).
A zero sum of squares needs no tail estimate.
At the stated thresholds the exponents are at least
\[
 \frac{\log D}{512A\kappa},\qquad \frac{(C')^2\kappa\log D}{2A}.
\]
Thus \(\kappa\le1/(3584A)\) and then \(C'\ge\sqrt{14A/\kappa}\) suffice.
The mesh costs \(O(D^{-2})\) in probability and \(O(D^{-2})\) in interpolation error since there are \(O(\sqrt D)\) terms of frequency \(O(D)\) and size \(O(D^{3/4})\).
The fixed correction fits in the remaining slack.
Cosine orthogonality with the factor \(2/D\) gives the exact moments of an even probability density between \(1/2\) and \(3/2\), with potential \(O(\log D)\).

Put \(N=\binom{\lfloor X\rfloor}{2}\) and
\[
 \lambda=\min_{1\le a<b\le X}
 \frac{T_{aa}+T_{bb}-2T_{ab}}{2LQ_*\kappa}>0.
\]
Orthogonality gives a factor \(1/2\) in the squared norm.
Since \(k\le LQ_*R\) on the support, (5) for \(z\) gives \(\|Z_{ab}\|_2^2\ge\lambda\log D\) deterministically.
Each contributing denominator satisfies \(k\ge p\) for its label, so the pair coefficient is \(O(\sqrt{D/(RT_*)})\) and the squared sum is \(O(D/R)\).
Expansion gives fourth moment \(3(\sum c_i^2)^2-2\sum c_i^4\) for sign coefficients \(c_i\).
Hence some fixed \(M>0\) bounds every expected integral of the fourth power by \(M\log^2 D\).
The union bound gives probability at most \(1/4\) that any of the \(N\) integrals exceeds \(4NM\log^2 D\).
Intersecting with the mesh event is legitimate even with shared signs.
Integrating \(|Z|^{2/3}|Z|^{4/3}\) with exponents \(3/2,3\) now gives (8) with lower constant \(\lambda^{3/2}/\sqrt{4NM}\).
This dependence allows arbitrarily large fixed \(L\).
All subsequent sampling uses these fixed signs.

### Sampling and exact interpolation

I checked [v14](../../claims/Yin_C_G0910_v14.md#sample) through (12) and the estimates in its last section used here.
They apply to this density before the substitution of v13's original quadratic lower bound.
The \(D/2\) independent variables supply both signs of the angles, giving expected measure \(Dw(t)\,dt\).
The cells on the two half-circles have lengths in \([2/(3D),2/D]\).
The sum of the oscillations of a test function over them is at most its total variation.
Each paired power sum varies by \(O(k/D)\) in its cell, giving variance \(O(k^2/D)\) for the full initial sum and hence any fixed tolerance with probability tending to one.

For the centered single logarithms the phase density is bounded by \((3D/2)(1+2k/D)/k\), absolutely bounded for \(k\ge D/20\).
Below this cutoff the \(O(k)\) near cells have bounded moments after subtracting \(\log(k/D)\) by rescaling within distance \(6/D\) of a singularity.
Each further shell at distance \(j/D\) has \(O(k)\) cells of oscillation \(O(1/j)\).
Thus the summed centered absolute moments of orders two through sixteen are \(O(k)\) each.
Independence and centering leave at most eight distinct indices in the sixteenth moment, giving \(O(k^8)\).
The threshold \(C_2 k^{5/8}\) costs \(O(C_2^{-16}k^{-2})\), summable over every \(k\).
The protected shifts use \(k=1\) on a fixed finite set.
These two failures can each be kept below \(1/10\) independently of \(U\).
Divisor inversion costs at most \(C_2 n^{5/8}\tau(n)\) simultaneously, with collisions excluded almost surely.

For the reserved pairs, clearing the poles in a row relation on \(h+r\) columns gives degree at most \(h+r-1\) with \(h+r\) distinct zeros.
Evaluation at \(\eta_j\) isolates the residue times \(V'(\eta_j)\ne0\), and the derivatives \(C_k'\) have distinct degrees.
Each augmented square map with two free coordinates has a local inverse.
On a common compact chart the two-coordinate transition at fixed target has absolute Jacobian equal to the ratio of the two absolute full determinants, bounded away from zero.
Injectivity and change of variables give uniformly bounded pair densities and hence marginal densities, also in angles since \(|dy/dt|\le4\pi\).
For integer combinations integrate the joint bound using at most \(1+|j|/2\) branches and Jacobian \(1/|j|\) for a nonzero coefficient \(j\).
No independence between reserved angles is required.

Inverse pairs give \(z(z+z^{-1}-y)\), and \(V\) is integral because the distinct traces are algebraic integers forming a Galois-stable set.
The baseline evaluation has absolute value at least
\[
 e^{U-C_3}|\eta_j-2\cosh s|\prod_i|\eta_j-y_i^*|
\]
at each node, including endpoints, since evaluation of \(z^g\) has unit modulus there.
Rounding the inverse Vandermonde coordinates in the required residue classes costs at most \((r_0/2)\max_j\sum_{k<r,\ k\ge0}|\eta_j|^k\) in each value.
Large \(U\) preserves the signs and makes the logarithmic changes fit the chart together with the prefix errors.
The chart corrects precisely \(q_k\) minus the sampled sums and the differences of logarithms.
The fixed signs then give equality of values and divisibility by \(V\) over the reals, proving (1).

Conditionally on a good sample the reserved multiple bounds \(|1-e(kt)|\ge c_4 k^{-2}\) cost \(O(l c_4\sum k^{-2})<1/10\) for small fixed \(c_4\).
The reserved loss is therefore \(O(\tau(n)\log(2n))\).
The two positive roots give \(s\varphi(n)+2\sum_{v\mid n}\mu_{\rm ar}(n/v)\log(1-e^{-vs})\), with error \(O_s(\tau(n))\).
Since \(5/8+1/48=31/48<2/3\), a single \(U\) absorbs all three errors into \(U n^{2/3}\), leaving \(2+(15s/16)\varphi(n)\).
The chart, tolerances, \(c_4,C_2,C_3\) and all constants deciding \(U\) use only the fixed data and the two density bounds.
This avoids any dependence of \(U\) on the later degree threshold.

### Separations, pair sums and discriminants

There are \(O(d^{400})\) choices of powers and individual rotations and \(O(d^{402})\) distances including the single tests.
A nonzero slope gives density \(O(D)\) for the sample by preimage counting and \(O(1)\) for the additional tests conditional on the sample by the chart.
The only zero slopes have equal signs and powers on one variable, omitted at \(n=1\) and at chord distance at least \(4/n\) otherwise.
The union cost for clipping at \(-1000\log d\) is therefore \(O(d^{-597})\) or smaller.
These events exclude repeated circle roots, real circle roots and collisions in the asserted powered lists.
The two positive roots are distinct and off the circle.

For a moving row the count within radius \(v\) in turns is \(O(Dv+b)\) by the total length and component count of the preimage.
For \(m<D/40\) the motion is at most \(2m/D\), so the neighborhood of radius \(8m/D\) costs \(O(m\log d)\) and each doubling shell costs \(O((Dv+b)m/(Dv))=O(m)\).
The same bound holds for columns, with at most four doubly moving entries.
For larger \(m\) the crude \(O(D\log d)\) suffices.
With change bound \(c=Cm\log d\), the conditional exponential bound per independent cell reveal is \(\exp(t^2c^2/8)\) by endpoint interpolation.
Iteration over \(D/2\) reveals at deviation \(x=d^{3/4}m\log d\) gives total failure at most \(O(d^{400})\,2\exp(-4x^2/(Dc^2))=o(1)\).
Clipping raises the expectation, so removing it on the separation event gives the needed lower direction.
Together with the fixed failure allowances above this leaves a nonempty joint choice for every sufficiently large even \(d\).

The independent copies give \(DG_w\) after primitive summation.
For the same cell and nonzero slope the actual phase averaged over cells has density at most three, and the copy conditioned on the original has expected absolute logarithm \(O(\log d)\) from its \(O(D)\) density.
For \(m\le d^{1/4}\) splitting at \(\eta=\sqrt{m/D}\) costs \(O(\eta\log d+m/(D\eta))=o(1)\) per occurrence on average.
Above this range \(O(\log d)=o(m)\).
For zero slope and \(n>1\) the actual primitive sum is \(\log\Phi_n(1)\ge0\).
If \(m,n\le d^{1/4}\) the change per rotation is \(O(nm/D)\).
Otherwise the copy costs \(O(\tau(n)\log d)=o(m\varphi(n))\) by divisor inversion before estimation.
At \(n=1\) precisely \(D\) copies are omitted on the diagonal, each with logarithm at most \(\min(\log 2,\log(4\pi a/D))\).
This gives the gain in (9) through \(a\le d^{1/4}\) and at worst \(D\log 2=o(da)\) loss above it.

Variation of the clipped logarithm after dilation by \(b\) is \(O_E(b\log d)\), with unweighted integral error \(O(d^{-E})\) by the logarithmic tail.
Thus the sampled sum in a reserved comparison is \(O(b\log d+D^{3/4}\log D+Dd^{-1000})=o(db)\) uniformly in the shift.
The comparisons within the reserved list cost \(O(\log d)\) per rotation.
For a sampled angle \(x\) and rotation \(e(u)\), summing the positive pair in the first position gives \(as+2\log|1-e^{-as}e(bx+u)|\).
The reversed order gives \(bs+2\log|1-e^{-bs}e(ax-u)|\).
The remainders have variation \(O_s(m)\) and sampled sum \(o(dm)\) by the normalized integral estimate.
Unequal remaining radii involving a positive root have ratio of smaller to larger at most \(e^{-s}\), giving loss \(O_s(m)\) per term.
Equal radii there occur only on the same positive root at equal powers, omitted at one and otherwise giving the radial term plus \(\log\Phi_n(1)\) after primitive summation.
This verifies the factor \(D/d\), the sign and the uniform error in (9).

Off the untwisted diagonal the radial term and (6) leave at least \((D/d)(3s/4)m\varphi(n)\) beyond the scaled table, up to \(o(m\varphi(n))\).
The missing fraction of the table divided by \(m\varphi(n)\) is \(O((1-D/d)\log(mn)/(mn))\) for positive entries.
Thus \(s/2\) is available uniformly for fixed \(s>0\).
On the untwisted diagonal the table vanishes.
Above a fixed threshold \(C(1+a^{2/3})\le as\), leaving room for \(as/2\), and the gain is nonnegative wherever present and diverges on the remaining finite set.

For \(a\le X\) the powered list is simple, and the two orders give the squared differences of the discriminant.
Using \(\log d-(D/d)\log D=o(1)\) and the [v170 convention](../../claims/Yin_C_G0917_v170.md#data) gives
\[
 \frac{D_{(P_0)_{[a]}}}{d}
 \le T_{aa}+\log(4\pi a)-2as+o(1)
 =C_X+\log(4\pi)-2as+O(X^{-3})+o(1).
\]
The final \(o(1)\) can be bounded by one simultaneously on this finite range after a data-dependent threshold.
Taking positive parts therefore retains an absolute constant times \(B_X\).
For (3) the undilated clipped sample potential is \(P_w(t)+O_E(\log d+Dd^{-E})\).
It majorizes the true potential and agrees with it under the distance condition.
The reserved terms then lie between \(-E\log d\) and \(\log2\), and the positive pair stays a fixed distance from the circle.
This argument works for each \(E\ge1000\) on the same sample.

### Transfer to the positive logarithm

The signed discrepancy of the sampled counting measure against \(Dw(t)\,dt\) has zero mass and cumulative mass bounded in modulus by one since each complete cell cancels.
Integration by parts and orthogonal projection give a squared norm at most \(4\pi^2\) for the sample moment errors divided by \(k\).
The remaining \(2l+2\) reflected roots have moduli at most one, so \(\sum k^{-2}<\infty\) gives (10).
For \(\delta_j=b_j(P_0)-\beta_j\) the norm of \((\delta_{ak}/k)_k\) is at most \(a\|(\delta_j/j)_j\|_2\).
The fixed \(\gamma\) likewise costs a bounded norm on the fixed power range.

Reflection commutes with powering and sends both positive roots to \(e^{-s}\), while only the exterior one contributes \(as\) to the mean at power \(a\).
Conjugation symmetry leaves real coefficients.
For each circle factor the radial coefficients converge in square sum and the functions converge pointwise away from its zero, identifying the \(L^2\) limit.
Thus the quotient logarithm \(u_{ab}\) has mean \((b-a)s\) and \(u_{ab}+Z_{ab}\) has bounded \(L^2\) norm uniformly over the fixed pairs.
On probability length this controls the \(L^1\) error too.
Consequently
\[
 2\int (u_{ab})_+\,d\nu
 =\|u_{ab}\|_1+(b-a)s
 \ge \frac{\lambda^{3/2}}{\sqrt{4NM}}\sqrt{\log D}-O_{X,h,H_0,r_0}(1).
\]
Since \(D=d-O_{h,H_0}(1)\), this proves the final bound of (2) without another choice of signs or roots.

### Source coverage and limits

I found the source evidence sufficient at the actual uses.
The mathematical bodies of v172, G0910 v13 and v14, ending with one line feed before their assessment sections, match the candidate hashes in [R1770](Yin_R_G1770_v1.md#finding), [R1662](Yin_R_G1662_v1.md#finding) and [R1663](Yin_R_G1663_v1.md#finding), respectively.
Their independent findings agree at the interfaces checked above, as do [R1457](Yin_R_G1457_v1.md#finding) on the prime interval and [R1257](Yin_R_G1257_v1.md#finding) on the character sum and divisor bound.
The changed realization, common signs and application to the changed margins were checked here directly.

I reuse R1662's recorded checks of the integer Chinese remainder theorem and Ramanujan sum attribution.
I accept the statements checked in R1663 of TayInv, Theorem 1, p. 1 for the nonsingular \(C^1\) maps away from all poles and Hun09, §1.11, Theorem 1.38, p. 16 for the inverse transitions on open neighborhoods of the projected sets.
R1663 verifies the attribution to Zha22, §9.1, Theorem 9.1.1, p. 129 after scaling to unit changes.
I checked [Hoe63 U001](../literature/Hoe63/Yin_U001.md#independent-sum), Theorem 2, (2.6), p. 16 and the endpoint estimate (4.15)–(4.16), p. 22 at the recorded scope.
The conditional application uses the latter estimate at each reveal, without assuming independent increments.
I did not reopen the external originals or re-audit their general proofs.
The larger results on algebraic units, the older quadratic target and the energy limit of v14 are unnecessary for this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v173.md#statement) | All fixed data, signature, prefix, (1)–(3), both separations, simultaneous choice and dependence of constants. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0917_v173.md#density) | Proof from the prescribed moments through the final comparison, including the linear correction and order of choices. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0917_v173.md#frequencies) | (4)–(6), prime pairing, all label and divisor ranges, absolute and relative errors. |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0917_v173.md#signs) | Mesh and tail constants, (7)–(8), sign-independent lower bound and simultaneous fourth moments. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0917_v173.md#sample) | Changed density, all single sums, pair estimates, exact equations, separations and joint events. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0917_v173.md#products) | (9), all margins and exceptional cases, discriminant and circle bounds. |
| [Finding](#finding) | [Circle comparison](../../claims/Yin_C_G0917_v173.md#circle) | (10), reflected coefficients, boundary limits, errors and positive parts on the same polynomial. |
| [Finding](#finding) | [Numerical table](../../claims/Yin_C_G0917_v172.md#floors) | Definition, symmetry, nonzero ranges and sizes only. |
| [Finding](#finding) | [Array](../../claims/Yin_C_G0917_v172.md#statement) | Finite positive semidefinite matrix, transform and all four estimates of (2). |
| [Finding](#finding) | [Averages](../../claims/Yin_C_G0917_v172.md#average) | Joint valuation weights, prime counts and order of parameters. |
| [Finding](#finding) | [Small primes](../../claims/Yin_C_G0917_v172.md#small) | Row domination, diagonal cost and valuation weights. |
| [Finding](#finding) | [Medium primes](../../claims/Yin_C_G0917_v172.md#medium) | Sign law, conditional phases, positivity, telescoping and multiple-prime costs. |
| [Finding](#finding) | [Large primes](../../claims/Yin_C_G0917_v172.md#large) | Phase coefficients, positivity and dilation invariance. |
| [Finding](#finding) | [Diagonal](../../claims/Yin_C_G0917_v172.md#diagonal) | Finite approximation, absolute bound and pair separation. |
| [Finding](#finding) | [Primitive differences](../../claims/Yin_C_G0917_v172.md#primitive) | All ratios and conductors, missing floors, negative crossing, global tail and coefficient \(1/4\). |
| [Finding](#finding) | [Circle definitions](../../claims/Yin_C_G0910_v13.md#notation) | Kernel and moment, potential and pair normalizations. |
| [Finding](#finding) | [Transforms](../../claims/Yin_C_G0910_v13.md#identities) | Fourier and divisor formulas, exact orders and divisor bounds. |
| [Finding](#finding) | [Linear correction](../../claims/Yin_C_G0910_v13.md#linear) | Arbitrary fixed prefix, \(B=1\), protected values and \(s/32\) loss. |
| [Finding](#finding) | [Frequency argument](../../claims/Yin_C_G0910_v13.md#realization) | Adaptation of (11)–(13) to the full finite index interval and high powers. |
| [Finding](#finding) | [Two sign sums](../../claims/Yin_C_G0910_v13.md#signs) | Pair coefficients and common mesh argument. |
| [Finding](#finding) | [Uniform integral](../../claims/Yin_C_G0910_v13.md#uniform) | Re-derivation of (14) at all shifts, powers and radii. |
| [Finding](#finding) | [Product convention](../../claims/Yin_C_G0910_v14.md#products) | Primitive products, omitted indices, discriminant and trace values. |
| [Finding](#finding) | [Coordinates](../../claims/Yin_C_G0910_v14.md#coordinates) | Trace polynomials, minors, charts and projected densities. |
| [Finding](#finding) | [Cells](../../claims/Yin_C_G0910_v14.md#sample) | Cell laws, variation and prefix tolerance with the new input. |
| [Finding](#finding) | [Singles](../../claims/Yin_C_G0910_v14.md#single) | (7)–(8), moments, summable failures and protected angles. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0910_v14.md#pairs) | Clipping, distance count, bounded differences and direction of (9). |
| [Finding](#finding) | [Common cells](../../claims/Yin_C_G0910_v14.md#same-cell) | All slope cases, primitive cancellation, gain and normalization in (10). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0910_v14.md#interpolation) | Residue lattice, signs, exact values and conditional estimates. |
| [Finding](#finding) | [Restored roots](../../claims/Yin_C_G0910_v14.md#margins) | Single errors and (11)–(12) before use of the old quadratic target. |
| [Finding](#finding) | [Potential and moments](../../claims/Yin_C_G0910_v14.md#potential) | Clipped circle bounds and discrepancy through (13) only. |
| [Finding](#finding) | [Prime interval](../../claims/Yin_C_G0219_v9.md#selection) | Opening binomial estimates for all three ranges and supply of labels. |
| [Finding](#finding) | [Character sums](../../claims/Yin_C_G0147_v7.md#sampling) | Exact-order inversion and divisor estimate at \(1/20\) and \(1/48\). |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0910_v5.md#energy) | Circle Fourier normalization only. |
| [Finding](#finding) | [Counting primitive](../../claims/Yin_C_G0917_v2.md#angular) | Counting derivative and kernel coefficient only. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0917_v170.md#data) | Definition and positive part on simple powered lists. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0926_v18.md#energy) | General finite-list definition and compatibility with powers only. |
| [Finding](#finding) | [Hoeffding](../literature/Hoe63/Yin_U001.md#independent-sum) | Sign widths, two tails and conditional endpoint estimate. |
| [Finding](#finding) | [Density source checks](Yin_R_G1662_v1.md#finding) | Recorded integer congruence and primitive character source evidence. |
| [Finding](#finding) | [Sampling source checks](Yin_R_G1663_v1.md#finding) | Recorded Taylor and Hunter statements and Zhao attribution at the cited interfaces. |
