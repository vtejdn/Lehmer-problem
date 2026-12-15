---
author: Yin
---

# Independent review of the local sign count for the integral trace quotient

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-15T14:55 UTC I found the full [statement of C345 v948](../../claims/Yin_C_G0345_v948.md#statement) supported, including the alternating case, the strict gain and both iterated lower limits in (2).
The comparison of the signs of \(R(u)\) and \(\lambda_u\) in the introduction applies to **interior** roots.
The proof uses it precisely there.
Both exterior roots enter the moments and neither needs a sign restriction.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue or a proposer defense.
I received the Task context, fixed path and digest, requested checks and writing scope.
Before inspecting v948 I verified its 19,902-byte working revision against SHA-256 `070EB284ADC24E92D1002A6019888BF6D2A3EC1DE386B9CE389372A4FDFC10BD`.
This finding covers that mathematical text before any decision append.
I read the applicable rules and Task materials, checked the candidate and the necessary arguments in v938, v940, v941 and v944, and formed my first findings before consulting prior verdicts.
I then checked the source evidence, the selected predecessor decisions and the corresponding independent findings and bindings.
The four pre-assessment texts match the digests in R1881, R1883, R1885 and R1889 respectively.
There was no local mathematics erratum file.

### The common integer input and the available moments

For the same \(A,H\), the strict circle comparison for \(A\) and the winding count for \(H\) give \(2d\) interior roots of \(R\) and at least \(3d-2\) of \(RU\).
The negative values of \(H\) at both ends of the diameter, \(R(0)>0\) and monicity locate the other two roots of \(RU\) in \((0,a)\) and \((b,\infty)\).
Degree forces simplicity and disjointness.
The radial error \(2/(3d-2)\) makes both outliers converge to their respective endpoints.
At an interior root of \(U\), the argument derivative of \(H\) at the crossing is \(R(u)U'(u)/(2V(u))>0\), giving the asserted sign.
At \(x_\sigma\), \(R>0\) and the residue sign is governed by \(t_\sigma-\eta_\sigma\) in v944 (15).

The last left mismatch in v941 is \(\ell=p-1\), possibly \(-1\).
The two nonzero coefficients bounding the central zero interval in v940 are at \(\ell+k,h-k\), including \(h=d\).
The fixed neighborhood separates both from the center.
Each limiting pair therefore has \(\lambda=0\) and \(2/3<\nu\le1\).
I checked the use of the two-end bound with the minimum at \(r\) on the left and the limiting infimum \(\log 2\) when \(\nu=1\).
In v941 the distinct images \(X(\zeta)\) and separated interpolation nodes give the bound on each active frequency even when rates coincide.
At \(\lambda=0\), \(D_4^2=5<b<D_5^2=4+\sqrt5\) in the order notation of v941.
Conjugacy excludes all higher orders, balance excludes order one and an order-three summand cannot coexist with independent variation modulo four in a sign word.
Order three alone cannot be balanced.
This confirms \(k\in\{2,4\}\).
The bound \(\Phi(\nu)\le\log(1+r)\) and \(16\cdot32^{15}70^{16}>15^{15}169^{16}\) exclude \(\nu\le15/16\) on the decreasing branch.
Compactness gives the strict lower limit, hence \(p+2k<h\) eventually.

Evaluating the reconstruction at \(rz=2/s\) gives \((s-rz)V(X)/U(X)=A(rz)-H(rz)/U(X)\) in v944 (9).
Since \(U(X)\) starts with \(r^dz^{-d}\) at \(s=r/z\), partial fractions over all \(d\) simple roots give the coefficients \(r^jb_j\) through \(j=d-1\), including \(b_0\).
For \(j>0\) the product \(D_kD_j\) has sum frequency \(k+j< h\le d\) in the range of (1).
The other term is \(D_{|k-j|}\) for \(j\ne k\) and \(2D_0\) for \(j=k\).
Thus the difference contribution divided by \(r^j\) is \(-2^{k-j}b_{k-j}\) for \(j<k\), \(-2b_0\) at equality and \(-b_{j-k}\) for \(j>k\).
The three signs agree for \(j>k,\ p+k\le j<h-k\).
When \(p=0\) this cancellation does not include \(j=k\), which (1) retains.
For alternation the three moments are \(b_0,rb_0,-2b_0\), giving \(Q(b)=(r-1)b_0\) and that same sign on a fixed neighborhood by continuity.

The constant moment \(m_0=(1+2^k)b_0-2^k b_k\) is odd.
For the normalized circle measure the squared norm is one for \(D_0\) and two for every \(D_j\) with \(j>0\).
This proves (3), including all omitted zero moments, and verifies determination of \(Q\) from the indicated prefix for the given \(p,k\).
The coefficient at the highest Laurent frequency has modulus at least \(1/2\), also when \(Q\) is constant.
The bounded integers \(m_j/r^j\) give \(\log^+\|Q\|_\infty=o(d)\) since \(p+k=o(d)\).
The ordinary polynomial after the monomial shift has logarithmic circle mean at least \(-\log2\), including in the presence of circle zeros.
This proves (5).

For complex coefficients the identity off the circle is
\[
  2E_f(3+r(z+z^{-1}))
  =f(z)\bar f(z^{-1})+f(z^{-1})\bar f(z),
\]
where the bar conjugates coefficients only.
The expression is invariant under inversion and has real Laurent coefficients in frequencies from \(-\deg f\) to \(\deg f\).
On the circle the two terms integrate equally against \(Q^2\) by reflection.
This gives (4) with the actual degree of \(f\).
Off the circle the two inverse images of \(x_\sigma\) are \(\sigma e^{\pm t_\sigma}\).
Vanishing of \(f\) at all four points kills both products for both signs by complex linear conditions.

### Uniform loss in the derivatives and the two residue bounds

The potential in v938 (10) holds at both endpoints as well as in the interior.
I checked the equal weighting of the two reciprocal branches, the integrable circle means in the paired product, and the discriminant and zero-mass cosine argument for weak convergence.
The root product is one and all roots eventually stay in a compact positive interval.
For any moving root tending to \(u_0\), the truncated kernel is uniformly continuous there for fixed \(M\).
Adding back \(M/d\) accounts for deletion of its diagonal.
Taking the degree limit and then increasing \(M\) gives the upper rate \(\tfrac12\log u_0\).
A sequence maximizing the excess has a convergent subsequence, so the upper error is uniform, including the outliers.

For \(e_u=d^{-1}\log|U'(u)|-\tfrac12\log u\), the mean is \(d^{-2}\log|\operatorname{disc}U|\ge0\) by simplicity and integrality.
Hence the mean of \(|e_u|\) is at most twice the mean of \(e_u^+\), which tends to zero.
The square-root threshold gives uniform two-sided control off \(o(d)\) nodes, with no exceptions needed at zero mean absolute deviation.
The additional sine cutoff costs \(o(d)\) by first enclosing the discarded nodes in fixed endpoint neighborhoods and then shrinking those neighborhoods using nonatomicity.

In v940 (6) the fixed outer radius tends to \(r\) after the degree limit.
At radius \(r\) the resulting bounds for \(H\) and \(AU\) both have base \(2\sqrt{x}\).
In v941 (7) the error is uniform over \(1\le j\le d\), the left correction costs at most a subexponential factor since \(\ell=o(d)\), and the right tail uses a fixed radius below one even for \(\nu=1\).
Equation (8) there uses only finitely many unit arguments strictly inside radius \(r\).
The bound for \(\max_j |p_{d-j}|r^{-j}\) with base \(1+r\) holds on the full sequence since any violating subsequence would have a further one with \(h/d\) convergent.
Both reflected powers in the reconstruction have modulus \(r^{-j}\).
Summing and dividing by \(2r\sin\theta_u\) costs only polynomial factors on the retained nodes.
Division by \(|U'(u)|\) now gives the minimum in (6) on a common set, using \((1+r)^2=b\).

### The logarithmic gain

Here \(0<v_0<1\).
Below \(v_0\) the relative subtraction in \(P_n\) is at most \(\min(v,1/4)\).
Above \(v_0\), \(4(1-cv)\in(0,1]\) and \(4c>1\), giving the upper bound \(4^{-n}\) and strict positivity.
At equality the correction vanishes.
This proves (7) for every integer \(n\ge2\).
After clearing the actual Laurent order, choosing the exterior member of each reciprocal pair preserves conjugation symmetry and multiplicities.
Positivity excludes boundary zeros and the real normalization at one fixes the factor.

For each fixed \(n\), the logarithm real at one is analytic on a larger disk and has real Taylor coefficients \(a_j\) with \(\sum j|a_j|<\infty\).
Indeed the zeros of the real factor lie strictly outside the closed disk and the factor is positive on \([0,1]\).
Subtracting the real part from its value at one gives \(\sum_{j\ge1}a_j(1-\cos j\theta)\).
The integral of each quotient by \(1-\cos\theta\) is \(j\) by finite orthogonality, giving absolute integrability of the series term by term and the derivative in (8).
Near zero both \(-\log(1-cv)\) and the extra logarithmic cost of the relative subtraction are \(O(v)\), while \(1-\cos\theta=2v\).
Away from zero \(1-cv\ge a^2>0\) bounds the scaled logarithms.
For \(v>v_0\) the fixed positive correction coefficient gives the limiting rate \(-\log4\), also attained at the transition.
Thus the passage to the integral has an integrable bound independent of \(n\).

The uncut factor \((r+z)/(1+r)\) has squared modulus \(x/b\).
On the positive half-circle the discarded region has \(0<t<T\) and \(d\theta/(1-\cos\theta)=-dt\) for \(t=\cot(\theta/2)\).
Evenness and the half-logarithm give the factor \(1/(2\pi)\).
The boundary term vanishes at \(T\) since \(1+T^2=4(T^2+a^2)\), and at zero by \(a>0\).
The resulting gain is exactly \(I\) with the sign in (8).
I checked the displayed rational bounds on \(a,T,a/T\) by squaring and both alternating-series estimates.
In particular \(0.494-0.172(11/7-0.30+0.30^3/3)>22/84\), giving \(I>1/12>1/16\).

### Interpolation, localization and limits

Fix \(\xi\) and then \(n\) as in the claim.
The \(L-\deg C\) zeros at zero and the inverted roots give degree \(L\) without cancellation, since \(\deg C\le nm\le d/2\).
The phase derivative counts each zero with multiplicity.
It is bounded below by \(L-\deg C\) and above by \(O_n(d)\).
Equation (9) divided by \(d\) converges uniformly for this fixed \(n\).
Its limit at zero is \(15/16-\xi-A_n'(1)/n\ge\beta-2\xi\).
Continuity then gives the lower bound with \(3\xi\) on every sufficiently small fixed arc.
Positive winding gives \(L\) distinct preimages per phase and the phase increase on the two-sided inner arc gives the stated count with bounded endpoint loss.

By (5) the quantities \(\rho_d=d^{-1}\int\log^-|Q|\,d\omega\) tend to zero.
Taking \(t_d\downarrow0\) above \(\sqrt{\rho_d}\) bounds the measure of the discarded set by \(\rho_d/t_d=o(1)\).
Averaging the number of bad preimages on the whole circle gives the integral of \(\psi'\) over this set against normalized measure.
This bounds the discarded count in the inner arc on average by \(o(d)\), sufficient for one common phase.
Cancellation yields \(\deg(CK_j)\le L-1\) and the cardinal values.
The shorter-arc estimate and \(|\mathcal B'(\zeta_j)|=\psi'(\arg\zeta_j)\) give a uniform bound for all the \(K_j\) at fixed \(n\).

The localizing factors equal one at their own nodes, and \(C\) never vanishes there.
Thus the complex dimension is \(|\mathcal J|\).
The degree plus \(\deg Q\) is at most \(L-1+q(J-1)+o(d)\le(15/16-\xi/2)d+o(d)<h-k\) eventually.
Outside the outer arc the circular distance from every retained node is at least \(g\), including across the angle cut.
The geometric average has modulus at most \(\pi/(Jg)\le1/4\), so its \(q\)-th power has squared modulus at most \(4^{-2q}\).
Since \(2q\ge\xi d/J-2\) and \(J\le(4\pi+1)/g\), the saving in (12) can use \(c=\log4/(4\pi+1)\).
The sum over at most \(L\) terms and the rounding error in \(2nm\) contribute \(e^{o(d)}\).

At a node with \(|c_j|=1\) after normalization, the squared modulus of \(f\) is \(P_n^m\).
Smoothness and evenness at zero bound its logarithm below by \(-C_n\delta^2d\) independently of \(\delta\) near zero.
The retained value of \(Q\) costs \(e^{-o(d)}\).
The Laurent polynomial \(Q(x)f\) has at most \(\deg f+2\deg Q+1=O(d)\) frequencies.
Cauchy–Schwarz against the unit phases and orthogonality therefore give (13) uniformly over the normalized solutions.

The four exterior constraints and at most \(2M_d(\delta)+o(d)\) interior constraints do not require independence.
If their number were below the dimension, a nonzero solution would leave only nonpositive summands inside the arc since \(D>0\), \(E_f\ge0\) there and \(RQ\le0\).
Outside, (12) applies at both angles, so (6) cancels the entire weight cost and the remaining sum is bounded by \(\exp(-c\xi\sigma\delta d+o(d))\).
For fixed \(\xi,n,\sigma\) and each sufficiently small fixed \(\delta\) with \(C_n\delta<c\xi\sigma\), this contradicts (13) for large \(d\).
The dimension bound gives \(2\pi M_d(\delta)/(d\delta)\ge(1-\sigma)(\beta-3\xi)-o(1)\) with \(\delta\) fixed.

The angular density from v938 is continuous and positive, so \(N_d(\delta)>0\) eventually and its limiting mass divided by \(\delta\) tends to \((b+1)/(2\pi b)=\lambda_*/\pi\).
Taking the degree lower limit before the angular lower limit and only then removing \(\xi,\sigma\) proves both estimates, including \(\beta/(2\lambda_*)>1/2\).
There is no uniform assertion for arcs shrinking with \(d\).

### Sources and limits of the finding

I found the source evidence adequate at the checked uses.
I accepted the circle formula for nonzero complex polynomials and the standard inputs below at statement and applicability depth.
The scalar root choice and the phase derivative agree with DR10 and GMR18 at the recorded editions.
I directly checked the 38-page GR13b author copy, pp. 8–10 through (2.19).
Here \(\mathcal B(0)=0\), and for \(\alpha=e^{i\omega_0}\) its boundary kernel at \(\zeta_j\) equals \(\zeta_j\bar\alpha\,\mathcal B'(\zeta_j)K_j\).
The proof uses no basis or disintegration theorem.
The earlier reviews supply only the matching predecessor scopes below, including the compact-annulus qualification for v940.
No source proof audit or proof-assistant verification is claimed.

The construction uses the full integral quotient through its roots, derivative product, reconstruction and both crossing requirements on the original input.
Only the first crossing sign enters the local count directly.
The short prefix determines the multiplier \(Q\) once \(p,k\) are specified.
It supplies no test that recovers the full quotient.
The count leaves open the phase question at frequency \(2d\) and the regime of positive limiting \(p/d\).
To negate the supply in v938 would require some \(\varepsilon_0>0,D_0\) such that every admissible pair at even \(d\ge20\) above \(D_0\) has \(\max(\eta_+,\eta_-)\ge\varepsilon_0\).
That would exclude this construction alone.
The present necessity establishes neither supply nor its negation and decides neither alternative of the unrestricted Lehmer problem.
I make no Claim assessment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v948 statement](../../claims/Yin_C_G0345_v948.md#statement) | Full hypotheses, definitions (1), both limits in (2), strict gain, alternating case and quantifiers. |
| [Finding](#finding) | [v948 moments](../../claims/Yin_C_G0345_v948.md#moments) | Sign at interior nodes, endpoint margin, all moments, both exterior evaluations, (3)–(5) and the prefix range. |
| [Finding](#finding) | [v948 weights](../../claims/Yin_C_G0345_v948.md#weights) | Uniform truncation, mean loss, exceptional nodes, both bases and their simultaneous use in (6). |
| [Finding](#finding) | [v948 factor](../../claims/Yin_C_G0345_v948.md#factor) | Positivity, scalar root selection, (7)–(8), domination, exact cutoff integral and rational inequalities. |
| [Finding](#finding) | [v948 nodes](../../claims/Yin_C_G0345_v948.md#nodes) | Multiplicity at zero, (9), all phase levels, counting on two sides, averaging, (10) and the cardinal functions. |
| [Finding](#finding) | [v948 localization](../../claims/Yin_C_G0345_v948.md#localization) | Degree, dimension, (11)–(13), linear conditions, sign contradiction, constants, limit order and denominator. |
| [Finding](#finding) | [v948 scope](../../claims/Yin_C_G0345_v948.md#scope) | Attributions, dependence on the cutoff, remaining phase and prefix questions and limits for the integer construction. |
| [Finding](#finding) | [v938 statement](../../claims/Yin_C_G0345_v938.md#statement) | Conditional construction and its separation from existence. |
| [Finding](#finding) | [v938 transform](../../claims/Yin_C_G0345_v938.md#transform) | Reflected sum, radius, interval and total measure convention. |
| [Finding](#finding) | [v938 inputs](../../claims/Yin_C_G0345_v938.md#inputs) | Simultaneous integral data, divisibility, value at zero, simple roots and (2) for both signs. |
| [Finding](#finding) | [v938 proof](../../claims/Yin_C_G0345_v938.md#proof) | Disk comparison, winding levels, degree exhaustion, positive roots and coprimality. |
| [Finding](#finding) | [v938 radial](../../claims/Yin_C_G0345_v938.md#radial) | Both orders of each exterior pair of parameters and the uniform absolute error. |
| [Finding](#finding) | [v938 measure](../../claims/Yin_C_G0345_v938.md#measure) | Positive total measure and convergence for the unit quotient as the two outliers shrink, for context. |
| [Finding](#finding) | [v938 reconstruction](../../claims/Yin_C_G0345_v938.md#reconstruction) | The same \(U,V,H\), degrees, negative coefficients, reflected powers and (7)–(8). |
| [Finding](#finding) | [v938 crossings](../../claims/Yin_C_G0345_v938.md#crossings) | Necessity of both inequalities in (9) and the first orientation at every interior quotient node. |
| [Finding](#finding) | [v938 limits](../../claims/Yin_C_G0345_v938.md#limits) | Normalized root law, fixed compact sets in (5) and the fixed intervals in (6) used in v941. |
| [Finding](#finding) | [v938 law](../../claims/Yin_C_G0345_v938.md#law) | Paired factors, support potential (10) through the endpoints, discriminant truncation and uniqueness. |
| [Finding](#finding) | [v938 oscillation](../../claims/Yin_C_G0345_v938.md#oscillation) | Reciprocal branch weights, angular density, absence of atoms and separated intervals for zeros of \(V\). |
| [Finding](#finding) | [v938 scope](../../claims/Yin_C_G0345_v938.md#scope) | Simultaneous unbounded-degree supply, its negation and consequences for the unrestricted question. |
| [Finding](#finding) | [v940 statement](../../claims/Yin_C_G0345_v940.md#statement) | Shrinking hypotheses, normalization and endpoint rate function only. |
| [Finding](#finding) | [v940 ends](../../claims/Yin_C_G0345_v940.md#ends) | The multiplier, zero extension and the two-end bound for an already given central period. |
| [Finding](#finding) | [v940 bounds](../../claims/Yin_C_G0345_v940.md#bounds) | Uniform disk estimates (6), reflected exterior comparison, order of limits and decay near \(-r\). |
| [Finding](#finding) | [v940 rates](../../claims/Yin_C_G0345_v940.md#rates) | Annular propagation, stationary-radius interpolation and the radial scope of signed projections. |
| [Finding](#finding) | [v940 split](../../claims/Yin_C_G0345_v940.md#split) | Two pieces of the Laurent polynomial, correction at the cutoff and equality on the open ranges in (11). |
| [Finding](#finding) | [v940 comparison](../../claims/Yin_C_G0345_v940.md#comparison) | Boundary minimum for \(\lambda=0\), upper minimum including \(\nu=1\) and fixed interpolation. |
| [Finding](#finding) | [v940 large end](../../claims/Yin_C_G0345_v940.md#large-end) | Exclusion of a greater upper rate, including a lower minimum at \(r\). |
| [Finding](#finding) | [v940 small end](../../claims/Yin_C_G0345_v940.md#small-end) | Resulting endpoint inequality at the stated left limit, without any interior minimum assumption there. |
| [Finding](#finding) | [v941 statement](../../claims/Yin_C_G0345_v941.md#statement) | Fixed sign word and shrinking input conventions in (1), including the coefficients \(p_m\). |
| [Finding](#finding) | [v941 endpoints](../../claims/Yin_C_G0345_v941.md#endpoints) | Zero extension, \(\ell=p-1\), every subsequential limit in (3), frequency bound and period at zero. |
| [Finding](#finding) | [v941 proof](../../claims/Yin_C_G0345_v941.md#proof) | Both index shifts and (5), including the empty left or right correction. |
| [Finding](#finding) | [v941 coefficients](../../claims/Yin_C_G0345_v941.md#coefficients) | All three contributions to (7), uniformity up to \(j=d\), \(\nu=1\) and \(h=d\). |
| [Finding](#finding) | [v941 separation](../../claims/Yin_C_G0345_v941.md#separation) | Fixed unit arguments in (8) and separation of active frequencies in (9) by interpolation. |
| [Finding](#finding) | [v941 orders](../../claims/Yin_C_G0345_v941.md#orders) | Cyclotomic conjugacy, balance, least common multiple and the monotonicity of the order test. |
| [Finding](#finding) | [v941 classification](../../claims/Yin_C_G0345_v941.md#classification) | Restriction of the least-period table to the zero left limit. |
| [Finding](#finding) | [v941 coordinates](../../claims/Yin_C_G0345_v941.md#coordinates) | Exclusion of independent additive variation in the order-three and order-four coordinates. |
| [Finding](#finding) | [v941 thresholds](../../claims/Yin_C_G0345_v941.md#thresholds) | The fourth and fifth order comparisons and the resulting periods two and four. |
| [Finding](#finding) | [v944 statement](../../claims/Yin_C_G0345_v944.md#statement) | Normalization, reflected evaluation, polynomial degrees and simple disjoint roots. |
| [Finding](#finding) | [v944 forms](../../claims/Yin_C_G0345_v944.md#forms) | Definition of the residues including the two outliers. |
| [Finding](#finding) | [v944 proof](../../claims/Yin_C_G0345_v944.md#proof) | All partial fractions, scaling by \(r\), formal expansion and exact moments (8)–(9) through \(d-1\). |
| [Finding](#finding) | [v944 exterior](../../claims/Yin_C_G0345_v944.md#exterior) | Sign of the exterior residues in (15) only to delimit the introductory sign comparison. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle formula with multiplicities, integrable logarithms at circle zeros and the constant case. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=1) | Preprint v2, printed p. 322, (1)–(2) and the linear factor identity for complex polynomials. |
| [Finding](#finding) | [DR10 U001](../literature/DR10/Yin_U001.md#dr10-u001) | Scalar nonzero case, degree and reciprocal-conjugate choice of roots. |
| [Finding](#finding) | [DR10](../../literature/pdf/DR10--author-survey.pdf#page=2) | Author survey, §1, scalar statement and root pairing for attribution. |
| [Finding](#finding) | [GMR18 U001](../literature/GMR18/Yin_U001.md#gmr18-u001) | Normalization of the finite Blaschke logarithmic derivative with multiplicities. |
| [Finding](#finding) | [GMR18](../../literature/pdf/GMR18.pdf#page=14) | Preprint v2, (7.2)–(7.4), positivity and Corollary 7.6 for comparison with the direct count. |
| [Finding](#finding) | [GR13b](../../literature/pdf/GR13b--author.pdf#page=8) | Author copy, pp. 8–10, boundary kernel with both conjugates, finite level sets and normalization through (2.19). |
| [Finding](#finding) | [GR13b finite case](../../literature/pdf/GR13b--author.pdf#page=10) | Zero at the origin and the distinction between the normalization in (2.19) and cardinal values. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Kea Books edition and printed page correspondence. |
| [Finding](#finding) | [Mil22](../../literature/pdf/Mil22.pdf#page=82) | Printed pp. 72–73, Propositions 4.35(b) and 4.36 on the monic product and discriminant for \(U\). |
| [Finding](#finding) | [Keh25 limits](../../literature/pdf/Keh25.pdf#page=36) | May 2025 notes, Theorem 3.45 on increasing nonnegative differences from an upper bound. |
| [Finding](#finding) | [Keh25 domination](../../literature/pdf/Keh25.pdf#page=38) | Theorem 3.51 for a constant integrable majorant on the probability circle in (8). |
| [Finding](#finding) | [Keh25 inequality](../../literature/pdf/Keh25.pdf#page=49) | Proposition 5.3 for finite complex coefficient vectors in (13). |
| [Finding](#finding) | [TV07 U001](../literature/TV07/Yin_U001.md#tv07-u001) | Local finite coefficient norm comparison only, without using the source's monic supremum bound. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparison with multiplicity for the monomial and sign perturbation in v938. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized logarithmic integral in the potential calculation. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2) for the paired linear factors, including boundary zeros. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | Sequential compactness on the common compact positive interval in v938. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive orbits and irreducibility over the rationals at statement depth in v941. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF §3.3(i), distinct nodes and evaluation at the fixed images in v941. |
| [Finding](#finding) | [Nat26 series](../../literature/pdf/Nat26/section-18-12-20261103.html#E7) | DLMF (18.12.7), constant and factor two on the interval in v944, with exterior expansion verified algebraically. |
| [Finding](#finding) | [v938 selection](../../claims/Yin_C_G0345_v938.md#decision-two-exterior-roots) | Selection of the fixed construction and R1881 for the stated inputs. |
| [Finding](#finding) | [R1881](Yin_R_G1881_v1.md#finding) | Independent root count, reconstruction, crossings, limiting law and angular density, with the two source qualifications. |
| [Finding](#finding) | [v940 selection](../../claims/Yin_C_G0345_v940.md#decision-two-end-rates) | Selection of the disk estimates and linked ends with R1883. |
| [Finding](#finding) | [R1883](Yin_R_G1883_v1.md#finding) | Independent disk and endpoint estimates, with fixed exponents crossing the cutoff controlled on compact annuli. |
| [Finding](#finding) | [v941 selection](../../claims/Yin_C_G0345_v941.md#decision-fourteen-periods) | Selection of the fixed-word assertion and estimates (7)–(8) with R1885. |
| [Finding](#finding) | [R1885](Yin_R_G1885_v1.md#finding) | Independent checks of the endpoints, coefficient uniformity, frequency separation and zero-limit period restriction. |
| [Finding](#finding) | [v944 selection](../../claims/Yin_C_G0345_v944.md#decision-orientation-and-residues) | Selection of the argument giving the original moments and exterior signs with R1889. |
| [Finding](#finding) | [R1889](Yin_R_G1889_v1.md#finding) | Independent review of the residue normalization, reflected sign, all moments in (8) and the separate exterior formula. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual objective, for scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selection of the unrestricted joint contract. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives for total logarithmic measure, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 instruction on full arithmetic data and the simultaneous crossing conditions. |
| [Finding](#finding) | [S19](../../strategies/Yin_S_G0019.md#prescribed-factor) | The prescribed factor and genuine integer supply as context. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Domain and seed hypotheses of the rank comparison only. |
| [Finding](#finding) | [Linear observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank as context, with no transfer of the perturbation theorem. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier distinction between deficient input rank and low output dimension only. |
