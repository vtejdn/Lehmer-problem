---
author: Yin
---

# Independent review of the sharp transition for one frequency, C933 v136

## Finding

At 2026-12-26T10:27 UTC I found no mathematical gap in [C933 v136](../../claims/Yin_C_G0933_v136.md#statement).
Both assertions in (1) follow for arbitrary monic integer polynomials along any sequence with positive total natural logarithmic Mahler measure tending to zero, with no bound on exterior multiplicities.
The arithmetic consequences hold with the hypotheses specified below.
This finding gives no upper construction, Claim decision or Task verdict.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, review questions, original objective, allocation and startup facts.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v136.md`, lines 1–459, 27,200 bytes, SHA-256 `6F0CFB311043B1EB0112D16ABEE2F19C11C3A644C953EFABF7BABA62366841C0`.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs before consulting prior decisions, source inspection evidence or earlier findings and bindings.
I used no development dialogue, author defense, parallel review of this candidate or other research route.
The Task references serve only to identify the assignment.
The checks below are mathematical checks of this intermediate argument, with no formal verification.

### Pressure, zero factors and finite lengths

For \(t\ge0\), \(e^{-nt}Z_n(t)\) is the probability of zero residue for coefficients given by differences of independent Poisson variables of mean \(t/2\).
Indeed the series at each site has nonnegative coefficients of sum one and exponent \(t(\cos\psi_j-1)\).
Two zero residues concatenate to zero since the second residue is multiplied by \(X^n\).
This needs no injectivity of multiplication by \(X\).
The all-zero draws cost \(e^{-nt}\), so division into fixed blocks and a bounded remainder gives the supremum for \(p_P(t)\) and \(0\le p_P(t)\le t\).
For \(n\ge d\), the sum \(\sum_{j<n}v_jv_j^{\mathsf T}\) dominates \(I\) because the first \(d\) are the coordinate vectors.
The ellipsoid of squared Gram radius \(1/16\) projects injectively and has total cosine defect at most \(\pi^2/8\).
The Taylor rows of orders \(h\) below each multiplicity have norms at most \(n^{h+1/2}\max(1,|\beta|)^n\), including the singleton nonzero entry for a zero root.
Vanishing of all the jets forces divisibility by \(P\), hence the jet map is invertible in degrees below \(d\).
Multiplying the row bounds gives \(\log\sqrt{\det(\sum_{j<n}v_jv_j^{\mathsf T})}\le n\mu+O_P(\log(2n))\) since the determinant of the jet map is fixed.
This gives \(\Psi(P,t)\le\mu\) after the length limit at fixed \(P,t\).
Only the elementary argument of v90 enters here.

For \(P=X^sP_0\) the first \(s\) coordinates are independent of all later observations under Haar probability, by the remainder identity in v136.
Their fixed contribution at \(n>s\) disappears in the length limit, and zero roots contribute no depth.
Thus the proof can work with \(P_0(0)\ne0\) before using stationarity.
At every original \(P\), the pointwise infimum of the finite costs per site is nondecreasing and concave by the nonnegative defect and log convexity of the integrals.
Its value at zero is zero.
The chord below \(\mu\), monotonicity above \(\mu\), and equality after taking the length infimum at \(t=\mu\) give the exact identity
\[
  \inf_{n\ge1,\ t>0}\frac{t-n^{-1}\log Z_n(t)}{\min(t,\mu)}
       =\frac{\Psi(P,\mu)}{\mu}=1-\frac{p_P(\mu)}{\mu}.
\]
This covers lengths inside the deleted prefix as well.

### Fourth moments and the strength of the removal

I checked v129 with the same \(\mu\) for every sublist, even when its depth \(\sigma\) is much smaller.
For a unit past vector the entire multiplicity at \(\beta\) is needed in the Blaschke product.
The pairing of \(\Theta Q\) with the sequence \(\ell^j\beta^{-\ell}\) is its \(j\)-th Euler derivative at \(1/\bar\beta\), zero for \(j<b_\beta\).
Thus the monomial calculation gives \(|u_\ell|^2\le2(1-e^{-\sigma})\).
The measure \(\omega=|1-\Theta|^2dx/(2\mu)\) has mass at most one and density at most \(2/\mu\).
For fourth sum at least \(\kappa\mu\), the lags with \(|u_\ell|^2>\kappa\mu/2\) carry mass at least \(\kappa/4\) and number at most \(2/(\kappa\mu)\).
The normalized restriction polynomial \(Q\) then satisfies \(\int |Q|^2d\omega\ge\kappa/(8\mu)\).
Each Fourier coefficient of \(|Q|^2\) has modulus at most one and their absolute sum is bounded by the number of retained lags.
Splitting at \(\eta=\kappa^2/32\) and applying finite orthogonal projection to the density gives
\[
  \frac{\kappa}{16\mu}\le |H|\le\frac{2}{\eta^2\mu},
  \qquad H=\{k:|\widehat\omega(k)|\ge\eta\}.
\]
Aligning the phases on \(H\), Hölder with mass at most one and counting equal sums in the Haar fourth power give
\(\mathcal E(H)\ge \mu\eta^4 |H|^4/2\ge(\kappa\eta^4/32)|H|^3\).
No bound on the largest exponent or on the number of roots occurs.

Tao08 gives a dense intersection with a translate of an approximate group for the two copies of \(H\) in discrete \(\mathbb Z\).
The double sum of that intersection is contained in a translate of the approximate group's double sum, hence has size \(O_\kappa(|H|)\).
Tao10b with enlargement one gives a symmetric proper progression of bounded rank and size \(O_\kappa(|H|)\), since the finite subgroup in \(\mathbb Z\) is trivial.
Let \(W\) be the product of the fixed label counts and \(V\) the product for the diverging widths after extraction.
Even an arbitrarily large fixed \(W\) costs only a factor \(1/W\) in \(V\).
The densest slice has density at least \(|S|/(WV)\gg_\kappa1\) for the small-doubling subset \(S\).
The shifted product of Fejér kernels normalized to one at zero gives each of these tuples weight at least \(2^{-r}/V\).
All other contributions in the two-variable integral are nonnegative squared Fourier moduli, including repeated frequencies.
Taking the absolute value inside removes the shift.
Outside the simultaneous constraints the product is at most \(1/(16A^2)\), so a single translate carries mass \(\lambda>0\) with \(A,\lambda\) depending only on \(\kappa\).

I checked the transfer back to actual depths, where an estimate only for the number of angles would be insufficient.
Write \(s\) for the small arc parameter of v129.
Merging meeting arcs preserves assigned depth \(s a_J\) on disjoint arcs of length \(a_J\), with total length \(\sigma/s\).
For the analytic sum \(G\) in v129, its positive frequencies give \(\int |G|^2\le2\int(\Re G)^2\).
For \(a_J\le a_I\) the pair integral of the two real kernels is the Poisson kernel at scale \(a_I+a_J\) and center difference.
It is bounded by a constant times the scale \(a_I\) kernel evaluated anywhere in \(J\) relative to \(I\)'s center.
Integrating on disjoint \(J\) bounds the inner weighted sum, giving \(\int |G|^2\ll\sigma/s\).
Off the fourfold arcs, at distance \(d_J\ge2a_J\) from the center, the logarithmic derivative of each factor differs from the negative analytic kernel at that center by \(O(a_J/d_J^2)\) along its depth interval.
The branch starts at one for the factor and at zero for its logarithm.
Summation gives an error \(O(s\sum_J a_J^2/d_J^2)=O(s\Re G)\) in \(\log\Theta+sG\).
Since \(|1-\Theta|\le|\log\Theta|\) for this imaginary logarithm, the mass outside the enlarged arcs is \(O(s\sigma/\mu)\).
For \(h_jN_j=L\), intersecting each enlarged arc with the periodic constraint costs length at most \(8Aa_J/N_j+4A/L\).
Consequently the arcs longer than \(T_0/L\) contribute at most \(16A/(sN_j)+8A/(sT_0)\) on the translate.
Choose \(s\), then \(T_0\), then take all diverging widths late.
Mass at least \(\lambda/2\) remains, forcing selected depth at least \(s\lambda\mu/16\).
Moving a point of the translate to any assigned angle costs at most \(5T_0/(2N_v)\) after multiplication by \(h_v\).
The short disjoint arcs meeting an arc of length \(1/L\) have total length at most \((1+2T_0)/L\).
Taking the maximum of reflected multiplicities preserves the selection and at most doubles the local bound.
In particular the depth fraction is uniform at each fixed \(\kappa\), independently of \(W\).

### The remainder and the common time sets

For any symmetric remainder \(R\), \(\mathcal K(R)\le2D(R)/\mu\le2\).
The smaller real past embeds by zero extension of the polynomial coefficients even if equal occurrences were split.
In v134 a positive successive limit \(b_j\) gives a dyadic threshold in \((b_j/8,b_j/4]\).
If infinitely many \(b_j\) exceeded a fixed positive number, the corresponding thresholds would lie in a finite set and the removed fractions would have a common positive lower bound.
This contradicts summability of their limits \(\rho_a\), obtained by disjointness for each finite partial sum.
It is essential that after fixing \(q\) the remainder is \(R_m\) on the diagonal, with only the first \(q\) removals used as groups.
Taking \(R_q\) would give no reason for its fourth moment to vanish.
The \(m\) errors of at most \(m^{-2}\) in relative depth cost at most \(1/m\), and \(\mathcal K(R_m)\le b_m+1/m\).
The discarded tail can therefore cost at most \(\epsilon\mu\).
Every fixed retained width limit persists on the diagonal.
Finite stopping and stopping immediately give the same conclusion.

For the finitely many retained progressions the bounded mixed-sum relation is transitive by the representation injection in v134 (5).
In a class the half-box difference map has a fiber of size \(\gg1/\mu\), since the target loses one factor of order \(1/\mu\) compared with the domain.
Differences from a fixed tuple give distinct common times in the original proper boxes.
Lifting the labels and one translation coordinate for every member gives a discrete lattice in its span, with no nonzero vector of norm below one at time zero.
For an orthonormal basis adapted to the successive spans, the last differing coordinate \(j\) in one product cell would give a difference outside the preceding span of norm at most \(\lambda_j/2\).
The count of bounded lifts thus forces \(\prod_{j\le k}\lambda_j\ll\mu\) for the minima tending to zero, with \(k\ge1\).
The oriented vectors with widths \(\lfloor1/(4k\lambda_j)\rfloor\) give a proper box by the kernel test on differences of norm at most \(1/2\).
Containment and the count give size comparable to \(1/\mu\).
In a maximizing old coordinate the fraction of times in \([-kL,kL]\) is at most \(1/(2M_{av}+1)+kL/H_a\).
Containment of the new box gives a positive lower bound on that fraction, and \(L\) itself is in the old box.
Thus \(L\asymp H_a\) for every member.
The short vectors control both the labels and the translation errors by \(\lambda_j\), giving the zero-centered bound even for a singleton class.
Covering \(1/L\) arcs by \(1/H_a\) arcs transfers the depth bounds.
Two applications of the same injection, with the new progressions as intermediate sets, preserve divergent mixed sums by the bounded old doubling ratios.
All constants used from here on concern a fixed finite collection on one subsequence.

### Whole past norms and backward filters

On a selected past of depth \(\sigma\), complexifying the real orthonormal coordinates gives the full complex past.
Applying the factors for all other nodes isolates any one exponential polynomial, since the shift is triangular with diagonal \(\beta^{-1}\) on its polynomial powers.
Thus the dimension counts occurrences and \(|\det S|=e^{-\sigma}\).
Deletion gives \(S^*S=I-a^*a\), so \(\|a\|^2=1-e^{-2\sigma}\).
For \(D=S^M\), \(H_0=DD^*\) and \(Au=(aS^{-j}u)_{1\le j\le M}\), telescoping at the inverse shifts gives
\[
  A^*A=(D^{-1})^*D^{-1}-I=H_0^{-1}-I,\qquad
  -\tfrac12\log\det H_0=M\sigma.
\]
The translation uses \(R/\sqrt\mu\) and a filter inverse, whereas the determinant uses exactly these unscaled future rows.

I checked the uniform comparison of v128 inside each retained group.
In an orthonormal triangularization of \(e(c_J)S_J\) on an arc \(J\), the squared Hilbert–Schmidt norm of the strictly upper part is
\[
 e^{-2\sigma_J}-1+\sum_{\beta\in J}(1-e^{-2d_\beta})\le2\sigma_J^2
\]
with occurrences counted.
The diagonal error is at most \((\pi+B)/L\), giving the stated \(D_0/L\) bound with no order factor.
For the upper synthesis bound, the cutoff in v128 is at least one on \([0,1]\).
With \(M=\lceil L\rceil\) in this cutoff estimate, its supremum is at most \((9/8)^3\) and its second derivative is bounded by 20 in modulus.
The bounds \(6M\) for its sampled sum and \(120/M\) for its absolute second differences give \(32M/(1+M\|x\|_{\mathbb T})^2\) by using the former up to \(M\|x\|_{\mathbb T}=1\) and the latter divided by \(16\|x\|_{\mathbb T}^2\) above it.
Counting both directions around the circle bounds the row sums by \(32M(1+2/\rho)\).
Freezing the modulated sequences on consecutive intervals and telescoping their differences costs the factor \(1+4D_0\) in norm, since the whole difference norm is bounded by \(D_0/L\) times the input norm.

For the converse bound take the disk nodes \(1/\bar\beta\).
The divided derivative kernels span precisely the indicated polynomial multiples and annihilate the multiples of the corresponding Blaschke product.
Division of a function vanishing to those orders by that product stays in \(H^2\) since the product has modulus bounded below near the boundary at fixed input.
Writing \(K_J\) for the arc space and \(A_J\) for the complementary product, reversal of the padded numerator of degree below the total multiplicity realizes the antiunitary \(f\mapsto B_{\rm all}\overline{zf}\).
It maps \(K_J\) onto \(A_JK_J\), orthogonal to every other \(K_I\) because \(A_J\) contains the factor for \(I\).
Consequently synthesis of these complementary spaces has the same upper bound \(U\).
Its adjoint times original synthesis is block diagonal.
The derivative product rule makes the adjoint compression triangular in the divided kernels with diagonal \(\overline{A_J(1/\bar\beta)}\) once per order.
For nodes in different arcs the negative log pseudohyperbolic distance is at most \(d_\beta d_\gamma/(2\,\operatorname{dist}(I,J)^2)\).
The two endpoint orderings give \(\sum_{I\ne J}\operatorname{dist}(I,J)^{-2}\le4L^2/\rho^2\).
Thus the absolute determinant of each compression is at least \(\exp(-2B^2/\rho^2)\).
Each compression is a contraction, so its least singular value is at least that product.
This proves the inverse synthesis bound \(U\exp(2B^2/\rho^2)\) and the condition bound \(Q\) of v135.
For a reflected pair the isometric input is \((x,\bar x)/\sqrt2\) with output \(\sqrt2\Re x\).
The norms are the actual counting norms, and no independence of the recovered arc components is used.

For the random differences of v135, fix the precision and hence the positive box fraction before taking the input late.
If the modulus of a nonzero fixed Fourier mode \(\ell\) of \(U_j\theta_\beta\) is at least \(b>0\), every coordinate average is at least \(b\) in modulus.
The geometric sum gives the bound \((2b\delta N_{jv})^{-1}\) on the distance of \(\ell h_{jv}\theta_\beta\) to an integer.
Thickening the exceptional angles by \(1/L_i\) gives a union of measure at least the exceptional depth divided by \(B\), by the two adjacent arc bound.
Since \(L_j\le L_i\), both groups' constraints persist on that union with fixed enlarged constants.
The smaller mixed box of v135 has character real parts at least \(1/2\) there.
Projection of the normalized indicator bounds its distinct frequencies by four divided by the measure.
A bounded number of translates cover the full boxes, and the triangle injection through \(\ell P_j\) costs at most \((1+|\ell|)^r\).
Thus the exceptional fraction is \(O_{b,\delta,\ell}(1/(\sigma_i|P_i+P_j|))=o(1)\), with ranks and geometric constants fixed.
Letting \(b\) decrease afterwards proves (10) of v135.

Write \(R_{\rm f}\) for the Fejér order in v135 to distinguish it from the signal amplitudes.
Averaging the even kernel on the signed difference squares each Fourier modulus.
The zero mode contributes \(1/R_{\rm f}\) and all the finitely many others give \(o(1)\) after depth averaging.
The expected lost fraction is at most \(2(i-1)/R_{\rm f}+o(1)\), so loss above \(\epsilon/2\) has probability at most \(c_*/4\) eventually.
For the mean constraint I checked the separate lag calculation.
The original terminal mean is at least \(p_P(\mu)/\mu\) in the limit by integrating the last field.
Left extension preserves the old joint law before inserting the new field since multiplication by \(X\) has nonzero determinant.
Right extension increases the lag without decreasing the mean.
For a filter supported in \([0,b]\) average the phase exponential starting at \(n-1-b-T+U\) over \(U\) on \([0,T]\).
Expanding the squared modulus with a second independent \(U'\) gives, after torus integration and the length limit, the average of the difference means at lags \(b+T-\min(U,U')\).
Each is bounded above by the corresponding mean at \(b+T\), and Jensen bounds their average below by the square of the old limiting mean at \(b\).
Iterating with deterministic upper ranges, including zero differences, yields expected mean at least \(c_i\).
The probability of mean at least \(c_i/2\) is at least \(c_*/2\), so both requirements coexist and no selected step is zero.
Reversing the product multiplies it by \((-1)^{i-1}\), which disappears in the cosine.
The correct forward lag for the backward observation is \(k+m_i\) with the actual degree \(m_i\).

The reflected grid removes at most a further \(\epsilon\sigma_i/2\) in the notation of v135 by averaging.
The surviving gaps are at least \(\epsilon/(4L_i)\), independently of \(\tau\).
On any surviving arc the error in replacing \(S_J^a\) by \(e(-a\theta)\) times the identity is at most \(Ha/L_j\) on group \(j\) by telescoping contractions.
On the target this costs at most \(H\lambda\le1/(8R_{\rm f})\) per factor against a chord of at least \(1/(2R_{\rm f})\).
On an earlier group the step chosen for it gives error at most \(H\lambda\) against a chord of size at most \(2\pi B\lambda\).
Its factor has norm at most \((H+2\pi B)\lambda\) and all others have norm at most two.
Conjugating the whole product once gives the upper bounds on the inverse norm and on the earlier groups in v135 (7), with \(J_*\le Q(4R_{\rm f})^{p-1}\) available independently of \(\tau\).
All filters use the same retained spaces.
A forward power on an earlier space could have arbitrarily large norm as the lengths separate.
Every actual filtered lag uses \(F_i(S_h)\) with the contraction orientation.

To test shared occurrences, take integers \(N\ge2\) tending to infinity, \(\mu=1/N\), \(k>2N\) integral and two complete angular grids of orders \(k,k+1\), all depths \(\mu/(2k+1)\).
The rank-one steps \(k,k+1\) and widths \(N\) give mixed sum size \((2N+1)^2\) by coprimality and the width bound.
Each \(1/L_i\) arc carries at most one grid point of its group.
The two copies at angle zero coincide, so any difference would have zero chord there.
The phase test removes that occurrence from the second target.
Its own cost is the fraction \(1/(k+1)\) of the target depth, consistent with the exceptional-mass estimate.
This example tests the geometry without assuming these are roots of a shrinking sequence of integer polynomials.

### Fields, available information and total cost

For any finite list of integer characters the constant coefficient expansion gives nonnegative cosine means at nonnegative fields.
Substituting \(x+y,x-y\) in two independent copies preserves product Haar probability and expresses twice the cosine covariance as an integral of matching sine products against the expanded field exponential.
Each term is a nonnegative coefficient times a real square.
This includes the duplicate entries for \(F_1=1\).
Let \(D_{\rm f}\) be the log normalizer and \(T(x)=\nabla D_{\rm f}(h^0+sx)\).
Iteration from ones decreases to a fixed point \(m\).
For \(x\ge m\) the iterates are squeezed between \(m\) and the iterates from ones after one step.
Convexity gives an increase of at least \(s\|T(x)-x\|^2/2\) in \(D_{\rm f}(h^0+sx)-s\|x\|^2/2\).
Thus the penalized function is maximal at \(m\) among \(x\ge m\).
Its gradient at \(m\) vanishes, so its Hessian \(s^2\operatorname{Cov}(C)-sI\) is nonpositive on nonnegative directions.
The entrywise covariance sign extends the bound to real directions by absolute values.
Independent phase offsets maximize the integral at zero by the same nonnegative Fourier weights.
Conjugation of the log Hessian by the inverse field diagonal gives the sine bound since every field is at least \(s\).
Inversion of the torus gives joint sign symmetry.

The endpoint sum is at most \(\mu+(2p+1)s\le(1+\epsilon)\mu\).
Reducing the deleted fields to their original values can only decrease the log normalizer difference.
The gain for those originals increases with the prefix fields by nonnegative cross covariances.
Dropping all prefix extras therefore gives the lower bound in (7).
Uniform-field log increments increase with length by left extension and integration of the last mean, so they converge to their Cesàro limit \(p_P(\mu)\).
This justifies the limit of their last \(N\) terms at fixed \(P,N\).
For (6) only finitely many lags need their terminal limits after \(P,N\) are fixed.
The common lower bound \(c^{2^p}/4\) leaves slack even for the last filter.

For each group the real bilateral signal \(a_iS_i^{-l}J_i u\) obeys \(P\) because the forward factor at \(\beta\) lowers the polynomial order.
The initial \(d\) translations divided by \(2\pi\) therefore give the claimed changes in radians at every site by the monic integral recurrence.
Only external Gaussian coordinates are taken independent.
The addition of signals does not require their scalar sequence spaces to be orthogonal or even disjoint.

At time \(t\), the first unprocessed start for group \(h\) is \(t_h\ge t\), taking \(N\) if exhausted.
At a tie, an already processed group has advanced by its length and an unprocessed group stays at the tie.
For example, with lengths \(2m,3m\) the start at \(2m\) sees residual exponents \(l\) and \(m+l\).
Subtracting the known \(V_h\) leaves \(S_h^{t_h-t+l}J_h U_{h,k_h}\) under evaluation, with no negative power for \(l\ge0\).
Each state is standard by \(Q_h+D_hD_h^*=I\).
For the current pair the underlying variables \((W_{i,k},U_{i,k+1})\) are independent of the tuple of the original torus point, preceding innovations and other residual states.
Together with \(U_{i,k}\) this tuple determines the entire observation.
The residual \(W_{i,k}-Q_iU_{i,k}\) has zero cross covariance with the state and covariance \(Q_iD_iD_i^*\).
Orthogonal row spaces of the two linear Gaussian images give independence, which extends jointly to the tuple.
Independence of the other signals from the state alone would be insufficient, as taking one extra phase from this residual would reveal part of the innovation given the state.

At each fixed \(y\) the comparison tests integrate to one in reverse order, since none uses its own innovation or a later one as an input.
The actual density uses the inverse translate with all Gaussian variables fixed.
The expected log density ratio equals the deleted fields times their means plus the weighted prefix differences minus \(\mathcal J\) and all the gains.
It is nonnegative by \(-\log x\ge1-x\).
For a prefix endpoint \(j_0-l\) the added phase is independent of the torus point and symmetric.
Its variance bounds twice the expected cosine loss.
The variances add and the sum over all \(l\ge0\) on group \(h\) for a map \(T\) before the shift is \(\mathbb E\|TU_{h,0}\|^2\le\|T\|^2\dim E_h\).
Use \(T=F_i(S_h)J_h\), \(\|T\|\le2^p J_*\) and \(h_{ij}\le2\mu\).
This gives exactly the allowable \(C_P\) in (10), once, independently of \(n,N\).

### Recovering future rows from the other box

I checked the change from v130 to v132 directly.
At a fixed \(H\), translating the mesh by \(-(r+2)H\mathbf e_1\) preserves integrality of the labels \(N_vx_v\) and moves the time by exactly \(-(r+2)M\).
Over \(1-rM\le j\le M\) this gives lags between \(M\) and \((2r+2)M\).
The full filter needs \(l+v\), and the original angle has lag \(N-t+l\ge M\ge T_i\).
Thus the means apply and every required starting site is nonnegative for sufficiently large \(n\).
Equal times have mesh points separated by more than one in some coordinate by properness.
Packing on the time hyperplane gives \(O_r(H^{r-1})\) preimages, hence merged weight at most \(C_2\mu/H\), including rank one.

The logarithm defining \(G_J\) converges in operator norm for late inputs and \(\|G_J\|\le2D_0\).
The factors \(e(\sum_v\xi_{Jv}x_v)\) equal \(e(t(x)c_J)\) at integer labels of either sign.
Combined with \(S_J^{-j}=e(jc_J)\exp(jG_J/L)\), this gives the same real function interpolating both meshes before the translation amplitude is applied.
At \(x_j=-(j/L)\mathbf e_1\) all operator exponentials disappear.
The complex row on the external sum then has squared norm at most \(2\sum_J\sigma_J/\mu\le2\).
Composition with the bounded decomposition map gives a uniform bound for the second moment in real orthonormal coordinates since those coordinates are also a complex orthonormal basis after complexification.
Taking the real part cannot increase it.
At zero each derivative adds a bounded factor \(2\pi(C+1)+2D_0\), and the remaining exponential costs at most \(e^{2rHD_0}\) in norm.
Thus a fixed reference cutoff \(C_6\) works independently of \(H\).
The larger Taylor cutoff may depend on \(H\), with total failure bounded by summing \(4^{-|m|}\) over all multi-indices after increasing the prefactor.
Factorial denominators make the whole family compact with every derivative on both boxes and the reference segment.
This is one family for all permitted sublists and starts at fixed bounds.

A separated pair in one reference interval has future distance at least \(\delta/2\) and difference at most \(\delta/4\) somewhere on that compact segment.
This witness survives a subsequence even when \(j,L\) change.
Constancy on the past box would extend along lines to all of \(\mathbb R^r\) and contradict those inequalities.
For any sequence violating uniform integral decay, take a limit with two derivatives.
A nonzero partial derivative of the limit is nonzero as a function on almost every parallel line by the analytic zero-set argument.
Off arbitrarily short neighborhoods of its finitely many zeros on each such line, integration by parts gives decay along the subsequence by the uniform second derivative bound and the line's positive first derivative lower bound in modulus.
The normalized line integrals are bounded by one, so integration gives a contradiction.
Only after fixing \(R\) do the vanishing mesh spacings give uniform quadrature by the bounded first derivatives.

As a test of order, in rank one compare zero with \(g(x)=(\delta/2)\exp(x-H)\) at reference point zero.
For \(H\ge1\) their reference difference is at most \(\delta/4\) and their future distance is \(\delta/2\), yet the past difference on \([-3H,-2H]\) is at most \((\delta/2)e^{-3H}\).
These functions fit the Taylor majorants with prefactor at least one.
No common amplitude over growing \(H\) could force oscillation in this example.
The proof permits \(R\) to depend on \(H\), while the interval count depends only on the reference cutoff and \(\delta\).

For score threshold \(c_{\rm s}\), a net point within \(\min(\delta/4,c_{\rm s}/(8R))\) of the true curve loses at most \(c_{\rm s}/8\) in the ideal score since \(|b_{jx}|\le1\).
The second score bound loses at most another \(c_{\rm s}/8\), giving the observed threshold \(3c_{\rm s}/4\).
This use of the ideal vector avoids a bound on the magnitude of the observed vector.
Every retained exponential vector on the good event has ideal pairing of modulus at least \(5c_{\rm s}/8\).
Rotate each scalar phase to get real pairing at least \(c_{\rm s}/2\) against the same vector of norm at most one.
Within one interval the sum of \(d'\) such unit vectors has squared norm at least \((d')^2 c_{\rm s}^2/4\) and at most \(d'+d'(d'-1)c_{\rm s}^2/8\).
Hence there are at most \(8/c_{\rm s}^2\) per interval.
The cap is independent of \(H,R\) and the input.
Finite nets, fixed order and discarding an overlong list give measurable lists on all outcomes.
A passing net point is retained or within \(\delta/2\) on the future box of a retained one.
Including the two cutoff failures of probability at most \(\alpha/4\) each gives accuracy \(\delta\) with probability at least \(1-\alpha\) per start.

### Weighted coverage and the noise in the innovation

There are at least \(H/(C_2\mu)\) distinct mesh times, each giving an admissible different start hitting any specified row in \(1,\ldots,M\).
The random covering in v132 therefore leaves expected omitted weight at most \(\alpha M\sigma\) for the diagonal weights of \(\tfrac12\log(I+AA^*)\).
Fix a covering attaining that bound before seeing data.
Indeed a row is missed with probability at most \(\exp(-mH/(C_2\mu(r+1)M))\le\alpha\) for the stated number \(m\) of independent starts.
The first preimage assignment gives disjoint pieces even with repeated starts.
Injectivity on the original box gives \(\mu L\gg1\), so the ceiling in the number \(m\) of starts still permits \(m/(M\mu)\ll_\alpha 1/H\) with geometric constants fixed.
The expected additional omitted weight is at most \(\alpha M\sigma\) by summing separate failure probabilities times their assigned weights.
Multiplying approximants by \(\sqrt\mu\) gives total retained squared error at most \(\delta^2 M\mu\).
There are at most \(2^m\) fixed possible row sets across all data and \((l+1)^m\) candidate entries including omissions for list cap \(l\).

On \(F=\operatorname{ran}Q\), \(Q=I-H_0\), the normalized innovation \(Q^{-1/2}W\) has conditional mean \(Q^{1/2}U\) and conditional covariance \(H_0|_F\).
The residual is independent of the full state and the auxiliary tuple.
The component of \(U\) in \(F^\perp\) can be included with the auxiliary data since it is independent of its \(F\) component and the noise.
The map \(A\) kills \(F^\perp\) by the telescoping identity, preserving \(AA^*\) under restriction.
Transporting the density and prior on \(F\) by the same map cancels the Jacobian.

I verified v125 also for arbitrarily small nonzero singular values.
For a singular value \(s>0\) the noise multiplier in its construction is
\(s(s^2/(1+s^2))^{-1/2}(1+s^2)^{-1/2}=1\).
Independent noise on the orthogonal complement of the image therefore gives conditional law \(N(AU,I)\) and marginal law \(N(0,I+AA^*)\) before selecting any row set.
Replacing the marginal on a fixed set \(S\) by a unit-covariance Gaussian centered at the candidate normalizes each component.
The list mixture is specified using only the observation.
For \(B=P_S A\), \(C_S=I+BB^*\), \(D_S=B^*C_S^{-1}B\), the conditional calculation for a selection using the state and side information gives
\[
  \tfrac12\log\det C_S
  +\tfrac12(U^*D_SU-\operatorname{tr}D_S)
  -\tfrac12\|BU-z\|^2
\]
after Jensen for the added noise and apart from the log list cost.
The trace comes from \(|S|-\operatorname{tr} C_S^{-1}\).
Compression gives at least the retained weight by scalar concavity of log on zero-extended eigenvectors.
The centered term cannot be dropped for an adaptive set.
For each fixed set \(\operatorname{tr}D_S^2\le\log\det(I+B^*B)\le2M\sigma\).
Gaussian integration bounds the log moment generating function of \(\operatorname{tr}D_S-U^*D_SU\) at \(t>0\) by \(2M\sigma t^2\).
Taking the maximum over the fixed sets and optimizing costs at most \(\sqrt{2M\sigma m\log2}\) after the half factor.
The selected quadratic forms have finite expectation and control the negative part of the log ratio.
For the positive part, comparison to the true conditional Gaussian uses \(\log^+ x\le x\) and normalization, and the remaining Gaussian log ratio is integrable.
This proves the claimed gain after subtracting \(m\log(l+1)\) and the approximation cost.
Division by \(M\mu\) leaves the stated \(O(H^{-1/2})\) loss with no inverse eigenvalue or dimension factor.

A test for both multiplicity and normalization is \(b\) copies of the real node \(\exp(\mu/b)\) with \(b\) arbitrarily large.
Here \(\|S-I\|\le(1+\sqrt2)\mu\) by the single-arc trace estimate.
For \(u=a^*(1)/\|a\|\), \(|u_\ell|\ge\|a\|/2\) for \(0\le\ell\le1/(2(1+\sqrt2)\mu)\) by telescoping.
Since \(\|a\|^2=1-e^{-2\mu}\), the normalized fourth moment stays bounded away from zero even though each depth can be tiny.
Also \(I-S^M(S^M)^*\) is a sum of \(M\) rank-one terms and is singular if \(b>M\).
The removal and the range restriction above accommodate both phenomena.
This is a test of the exterior-space estimates only.

### Both scores under the same translation

Applying the integer filter to (9) gives exactly \(S_h^{t_h-t+l}F_i(S_h)J_h\) under evaluation.
For the target \(t_i=t\) in the ordering of v136, and \(F_i(S_i)J_i=I\).
For later groups the variance of the sum is at most \(2\cdot4^pJ_*^2\sum_{h>i}R_h^2\).
For earlier positive groups the mean absolute error is at most \(\sqrt2 J_*\tau(\sum_{1\le h<i}R_h^2)^{1/2}\).
These inequalities follow from \(\|a_h\|^2\le2\mu\), contraction and independence in the original law.
They hold for every difference of starting times.
For unequal scales it would be unsafe to replace the first estimate by a claim of decorrelation between times.

I checked the uniform lower quantile in v131.
For variance bound \(D\) and positive means at least \(c_0\), put \(a=c_0 e^{-D/2}/2\).
The weighted Gaussian phase sum has expectation at least \(2a\) and modulus at most one, so its modulus is at least \(a\) with probability at least \(a\).
Rotate two independent copies by an angle \(t\).
At \(t,t+\pi/2\) the two values are independent even for singular covariance by orthogonal invariance before applying the common linear map.
The expected fraction of \([-\pi/2,0]\) with first modulus below \(q\) and second at least \(a\) is at least \(a\) times the small-value probability.
The absolute Taylor coefficient sum at radius two has expectation at most \(4\exp(D e^4)\) by the weighted exponential estimate for the two copies.
Outside a fixed small exceptional set this gives a common coefficient bound \(M2^{-k}\).
If the second event occurs somewhere, every uniform limit on \([-\pi/2,\pi/2]\) of these qualifying paths has maximum at least \(a\) on the positive half.
A positive fraction of arbitrarily small values on the negative half would force a limit vanishing there on a set of positive measure, contradicting analyticity.
For the probability parameter \(\eta=\alpha/4\), make the exceptional probability and the small-value fraction on the qualifying paths each at most \(a\eta/8\).
The fraction identity then gives small-value probability at most \(\eta/4\), uniformly over finite lists, weights and all such covariance matrices.
For example \(Z_1=-Z_2\) with equal weights and means gives a multiple of \(\cos Z_1\), which can approach zero and precludes using a deterministic lower bound.

After merging equal times, condition only on the later positive Gaussian signals.
At the true curve the phase of \(b_{jx}\) after subtraction is exactly \(X_l+Z_l+\mathcal E_l\) modulo \(2\pi\).
With the error omitted, the conditional mean of the average is the weighted sum just considered, by joint sign symmetry and independence of the background.
The mixed sine-cosine covariances vanish.
The conditional second moment of the difference from this mean is at most \(2C_X C_{2,i}/H_i\) by the two covariance bounds on distinct times.
The earlier-group errors cost their weighted mean absolute value \(\rho_i\).
Thus the failure bound from v131 is at most
\[
  \eta/4+32C_X C_{2,i}/(H_i q_i^2)+4\rho_i/q_i,\qquad \eta=\alpha/4 .
\]
Choose \(q_i\) first, then \(H_i\) so the second term is at most \(\eta/4\) and \(C_3/\sqrt{H_i}\le\alpha\).
Here \(C_3\) uses \(c_{\rm s}=q_i/2\) and \(\delta=\alpha\).
Choose \(R_i\) for the resulting fixed boxes.
Proceed from \(p\) down to one, so the possibly very large later amplitudes are already fixed when \(q_i\) is chosen.
Afterwards one positive \(\tau<1/(p+1)\) can give \(\rho_i\le\eta q_i/16\) for every \(i\).
The geometric bounds, inverse bound and \(c_0\) used earlier were independent of this precision.
This avoids any requirement that the earlier amplitudes stay small.

For the other score, condition on the original torus point and all positive residual states, leaving the remainder state standard and independent.
Equation (12) then fixes \(b_{jx}\) and the difference in (14) is \(b_{jx}(\exp(\Lambda_{xx}/2+\mathrm iP^0_{l(x)})-1)\) with deterministic variance \(\Lambda_{xx}\).
Only the corrected vector \(z_{jx}\) is used by the test.
Integrality and the coefficient sum bound leave at most \(2^p\) common shifts with nonzero coefficients, with total usage weight at each lag at most \(2^p C_{2,i}\mu/H_i\), irrespective of their sizes.
Using the row notation of v133 for the remainder, let \(F_j=R_0a_0 S_0^j/\sqrt\mu\) and write \(V_{ij}=F_iF_j^*\).
The vector \(F_i^*1\) belongs to the real past and has squared norm \(V_{ii}\le2R_0^2\).
Consequently
\[
  \sum_{j\ge0}|V_{ij}|^2\le 2R_0^4/\mu,\qquad
  \sum_{j\ge0}|V_{ij}|^4\le 4R_0^8\mathcal K(B)/\mu .
\]
Expanding each filtered covariance with the usage weights gives
\(\sup_x\sum_y p_y|\Lambda_{xy}|^4=O(\mathcal K(B))\) for fixed parameters.
Here \(\Lambda_{xy}\) is the covariance of the two remainder phases with all shifts fixed.
The centered complex correction has conjugate covariance \(e^{\Lambda_{xy}}-1\).
Bounded entries and Hölder give second moment \(O(\mathcal K(B)^{1/4})\) for each fixed candidate score.
The exponentials of the compact family restricted to the past box have uniformly finite nets at every fixed precision.
The correction is bounded by a constant depending on \(R_0,p\), so a fixed fine net suffices for threshold \(q_i/16\) once \(R_0\) is fixed.
This proves the second score with failure \(o(1)\) per start before any conditioning on the translated point.
An empty remainder gives equality of the two vectors.
The joint failure is at most \(\alpha/2\) eventually, and the division in v132 (3) loses at most \(2\alpha\sigma_i/\mu+\alpha^2/2+\alpha\le4\alpha\).
No intersection over all starts is needed.

### The orthogonal direction and the operator error on the remainder

At a single step choose \(m\) at fixed input by summing the tails of an orthonormal basis of the whole real past.
This gives \(\Gamma=F^*F\succeq R_0^2 I/(2\mu)\) independently of both lengths.
Each positive group contributes the restriction of its past isometry composed with \(S_h^{t_h-t}J_h\) times \(R_h/\sqrt\mu\).
Adding the independent covariances gives both bounds in (16), uniformly in \(m\).
The diagonal bound alone would allow a common Gaussian on \(m\) coordinates with covariance norm proportional to \(m\).
That example would invalidate the inference of an \(O(1/\mu)\) operator bound for arbitrary truncations.

Write \(W=W^+\), \(M_d=\operatorname{diag}(\mathbb E\cos X_i)\), \(A_X=\operatorname{Cov}(\sin X)\), \(B_X=\operatorname{Cov}(\cos X)\).
Integration by parts gives cross moment \(M_dF\) for the compensated sine vector against the standard state.
In its covariance after subtracting the linear response, the two cross terms and the response square subtract \(M_d V M_d\) once.
At entries \(v=V_{ij}, w=W_{ij}\) the resulting formula is
\[
 (A_X)_{ij}\cosh(v+w)+(B_X)_{ij}\sinh(v+w)
       +(M_d)_{ii}(M_d)_{jj}\big(\sinh(v+w)-v\big).
\]
In particular the linear interference survives.
For \(v=0\) the norm is at most
\((C_X+C_0+e^{C_0}(C_0\sqrt{C_X}+C_0^2))/\mu\).
Indeed the squared row norms of \(A_X,B_X,W\) are bounded by \(C_X/\mu,C_X/\mu,C_0^2/\mu\) by positivity and the diagonal bounds.
After retaining \(A_X+M_d W M_d\), the absolute remainder is bounded entrywise by \(e^{C_0}((B_X)_{ij}|w|+w^2)\).
This estimate is independent of \(R_0\).

For the difference from \(v=0\), set \(L_{ij}=|(A_X)_{ij}|+|w|\) and \(\kappa=\mathcal K(B)\).
Taylor bounds on the fixed entry range give the three majorants of v133 (10) up to a fixed factor.
The absolute row sums of \(v^2(L_{ij}+|v|)\) are \(O(\sqrt\kappa/\mu)\) by the fourth and second row estimates.
On \(|v|\le h\), the term \(|v||w|L_{ij}\) has row sums \(O(h/\mu)\).
For \(|v|(B_X)_{ij}\) one must use the quadratic form at \(|x|\) and entrywise nonnegativity to get \(h C_X\|x\|^2/\mu\).
A positive rank-one matrix generated by \((1,m^{-1/2},\ldots,m^{-1/2})\) has bounded norm but a first row sum of order \(\sqrt m\), so a row sum argument here would fail.
On \(|v|>h\), the squared row mass of \(v\) is at most \(4R_0^8\kappa/(\mu h^2)\).
Cauchy–Schwarz against the remaining factors gives absolute row sums \(O(\sqrt\kappa/(\mu h))\).
All majorants are symmetric.
Taking \(h=\kappa^{1/4}\) proves the operator error \(O(\kappa^{1/4}/\mu)\) without a trace loss.
For a unit direction \(\eta\), the squared norm of \(M_d^{-1} F\Gamma^{-1}\eta\) is at most \(2\mu/(c_0^2 R_0^2)\).
This gives v133 (5) with its leading constant independent of \(R_0\).

For \(S=S_0\) and \(a=a_0\), the defect \(I-SS^*\) has its nonzero direction along \(Sa^*(1)\), by conjugating \(I-S^*S=a^*a\) by \(S\).
One cannot identify that direction with \(a^*(1)\) in general.
With \(h_0=e^{-2\sigma_0}\) the conditional variance on this line is \((1-h_0)h_0\).
The Gaussian square calculation subtracts precisely \((e^{2\sigma_0}-1)/2\) times the directional mean squared error from \(\sigma_0\).
This coefficient is \(\sigma_0(1+O(\mu))\) even if \(\sigma_0/\mu\to0\).
The full tuple independence already checked gives the required conditional law.
The estimator is bounded at each fixed finite input, so the log ratio is integrable.
Choose \(R_0\) for \(C'/R_0^2\le\alpha\) after all positive amplitudes.
Only then take the input late for both the operator error and the earlier compensation.
The relative loss is at most \(2\alpha\), giving (17).

### Order of limits and total loss

Take \(c\) from a hypothetical violating subsequence, then \(\epsilon<c/4\) before the decomposition.
After the subsequence and ordering, \(p\) is fixed and \(\alpha=\epsilon/(16(p+1))\).
The first discard costs at most \(\epsilon\mu\) and relative filter and arc losses together cost at most \(\epsilon\sum_i D(A_i)\le\epsilon\mu\).
The constants and order of choices above give a tail independent of the number of blocks.
If there are no positive groups use only the single-step test with \(C_0=0\).
If the remainder is empty omit its Gaussian variables while retaining the original fields.
The retained total is positive, so these two omissions cannot occur together.

At each late input choose any common multiple \(N\) and then \(n\) large enough for the finite set of lags, including the possibly long prefix used by the remainder.
Each gain is an expectation under the same joint law.
The \(N/M_i\) terms of group \(i\) cancel its block factor \(M_i\), and the remainder has \(N\) terms if present.
The total is at least \(N\mu(1-2\epsilon-4(p+1)\alpha)\).
Neither overlapping sample windows nor differing failure events require a union bound over the blocks.
With (7) and (10) this gives, first letting \(n\to\infty\),
\[
 \frac{p_P(\mu)}{\mu}
 \le 3\epsilon+4(p+1)\alpha+\frac{C_P}{N\mu}.
\]
The common multiples are unbounded at this fixed input.
Taking \(N\to\infty\) removes the cost even if \(C_P\) is unbounded on the sequence.
The remaining \(13\epsilon/4<c\) contradicts (2).
There is no claim of a uniform threshold for \(n\) or an effective rate in the degree.

### Arithmetic consequences checked separately

For the minimal polynomial of a nontorsion algebraic unit in v111, absence of unit-circle roots gives an exponentially decaying real Laurent expansion at each fixed \(P,Y\).
Equality of the two word sequences modulo one gives a finitely supported integral difference by decay.
Evaluation at a root and \(P\nmid Y\) then force equality of residues by irreducibility.
For distinct residues a centered difference uniformly below \(1/(2\|P\|_1)\) would satisfy the exact homogeneous recurrence, so its absolutely convergent Fourier series would vanish.
The tail bound \(2\lfloor an\rfloor B R^{-L}\) with \(L=\lceil2\log n/\log R\rceil\) locates separation in the length \(N=n+2L\) interval.
The translates of Gram radius \(1/N\) are disjoint eventually and have volume at least \(c_P N^{-d}e^{-\mu N}\) by the simple-root evaluation determinant.
The degree \(2\lfloor an\rfloor\) term of the nonnegative integrated exponential bounds the word collision probability with the stated factorial.
Averaging signs at each site gives the lower cosine mean \((1-D/n)^{\lfloor an\rfloor}\).
Jensen and Cauchy–Schwarz combine the packing and collision bounds, so dividing by \(n\) gives v111 (1) with both log integrals tending to pressure per site.
At \(a=\mu/2\) it yields
\[
  \mu\|Y/P\|_2^2\ge\pi^{-2}\log\frac{\mu}{2p_P(\mu)} .
\]
This bound is independent of \(Y\) after the length limit, so (1) of v136 gives the claimed divergence of the infimum.
It needs no uniform decay radius in the numerator or the polynomial.

For v113 the precise full-order hypothesis is \(\log|H_x|\ge(1-o(1))n\mu\) for the subgroup generated by all shifts of \(x\).
An additive point order meeting that bound suffices by containment.
The scale \(n\mu\) matters.
For monic irreducible inputs with nonzero constant term and positive measure there is no torsion root, so both relevant real periodic matrices are invertible even in the presence of other unit-circle roots.
Testing a character on every shift detects its triviality.
Independent Poisson differences with individual Poisson means \(\mu/4\) give the collision average \(e^{-n\mu}S_x^*/|H_x|\) and the cosine average \(n e^{-\mu D(x)/2}\).
The extra \(d\) Gram observations separate the translates since an integral difference in the periodicity equations has coordinates at most \(4/16\) in modulus.
The discriminant has modulus at least one, and averaging opposite offsets costs at most \(\pi^2\mu/128\) in the exponent.
These yield the sign of the subgroup term and the factor \(2B_{n,d}\) in v113 (1).
Under \(d\log(2n)=o(n\mu)\) one has \(d\le n\) eventually and \(B_{n,d}=o(n\mu)\).
Thus \(\mu D(x)\to\infty\), which forces divergence of \(\mu\sum_j\|x_j\|_{\mathbb T}^2\) by the upper bound on each cosine defect.

For v116 the inputs are shrinking strict degree records and primes with \(\mu\log n/(d\log(2d))\to\infty\).
The coefficient bound at measure at most \(\log2\) in v35 gives attainment at bounded degree.
Strict decreases below that ceiling give monic irreducible units after sign, since removing a zero or taking a positive-measure proper factor would contradict the decrease.
Same-degree minimality matters in v115.
For \(\beta^r=\alpha\) of relative degree \(e\) over \(K=\mathbb Q(\alpha)\), its norm \(\gamma\) satisfies \(\gamma^r=\alpha^e\) and \([K:\mathbb Q(\gamma)]m(\gamma)=(e/r)\mu\).
Thus \(e<r\) is impossible.
The irreducible \(Q=P(X^r)\) retains \(\mu\) since each conjugate gives \(r\) roots with its log modulus divided by \(r\).
The \(r\) independent residue classes of the powers at lengths divisible by \(r\) give the same pressure.

I checked why the subgroup restriction can be removed at these primes.
A nonzero constant point has order dividing \(|P(1)|\) and hence costs at least \(n/|P(1)|^2\) in squared norm, with \(|P(1)|=n^{o(1)}\).
For a nonconstant lift of energy \(E\le C/\mu\), at least half the binary words of length \(N=\lceil10d\log(2d)\rceil\) have centered image of squared norm at most \(NE/2\).
The half-open cells of C281 distinguish algebraic integers since a nonzero difference inside one cell would have absolute norm strictly below one, giving at most \((4N)^d e^{(N-1)\mu}<2^{N-1}\) residues.
The trimmed difference gives a monic multiple \(f\) with at most \(2NE=o(\log n)\) error positions.
The common multiplier from the half-open boxes is \(r=n^{o(1)}\), taking one for zero or one position.
It permutes the prime period and leaves a real interval of length \(L\ge(1-2/M)n-2\) for \(f(X^r)\) with fixed \(M>8e^{\pi^2 C}\).
Applying v113 to \(Q\) gives \(\log|H|\le(1-e^{-\pi^2 C}+o(1))n\mu\).

Extend the first \(\deg f(X^r)\) real entries by the monic recurrence of \(f(X^r)\).
The extension agrees on the real interval and reduces everywhere to the permuted periodic point \(y\) by uniqueness of the forward recurrence.
Its entries are rational by finiteness of the periodic group and the integral recursion.
The minimal monic rational recurrence \(R\) of this extension divides \(f(X^r)\), is integral and has degree \(h=n^{o(1)}\).
Its initial Hankel matrix is nonsingular by minimality, and the map modulo one from integer columns has image the initial tuples of \(H\) by monic division.
The kernel index therefore gives absolute determinant at least \(1/|H|\).
For \(t=h\lfloor L/(2h)\rfloor\) let \(V_t\) have rows the coefficients of the first \(t\) monomials reduced modulo \(R\).
With \(A\) the initial Hankel matrix, the larger one is \(V_t A V_t^{\mathsf T}\) by reduction in both indices.
Column orthogonalization and the arithmetic-geometric mean inequality give \(tE\ge h(|\det A|\det(V_t^{\mathsf T}V_t))^{2/h}\) since each sequence index occurs at most \(t\) times.
The required Gram lower bound \(e^{2(t-h)m(R)}\) follows for arbitrary monic \(R\) by the two integral kernel bases in v66 and reflection of the exterior factors in the monic residual norm.
This finite step has no small-measure requirement.
Since \(2(t-h)\ge L-4h\), taking logarithms yields \((L-4h)m(R)\le\log|H|+(h/2)\log((t/h)E)\).

If \(m(R)=0\), its nonzero constant term and Kronecker give only roots of unity.
Their orders are prime to \(n\) by the primitive degree \(n-1>h\).
Raising the common order relation to multiplicity \(h\) gives nilpotence of \(S-I\) on \(H\).
Then \(Q(1)^hH=0\) and \(0<|Q(1)|<n\), so the shift sum is \(nI\) plus a commuting nilpotent and is invertible.
This forces constancy.
If \(Q\nmid R\), the map \([A]\mapsto A(S)y\) from \(\mathbb Z[X]/(Q,R)\) onto \(H\) gives
\(\log|H|\le h\deg(Q)\log2+h\mu+\deg(Q)m(R)=n^{o(1)}\) by the product of root differences and \(m(R)\le N\log2\).
Voutier on one positive-measure factor of degree at least two, or the integer bound in degree one, makes the left side of v116 (5) at least \(n^{1-o(1)}\), a contradiction.
Thus \(Q\mid R\) and (5) forces \(\log|H|\ge(1-2/M-o(1))n\mu\), contradicting the upper bound.
This verifies divergence for every nonzero point, including the empty-minimum convention.
A failure of the gap would produce an infinite shrinking sequence of strict records by the bounded-degree minima.
An upper construction at this prime scale on a subsequence of every such sequence would contradict the divergence.
No such construction follows here.

### Evidence and limits

I checked the selected proved decisions and the relevant relationships and bindings below at the indicated interfaces.
The preassessment texts of the C933 inputs from v125 through v135 used here, and of v35, v66, v85, v90, v107, v108, v111, v113–v116, v119–v122 and v124, reproduce their respective earlier review digests with two documented textual qualifications.
For comparison only, in memory I restored the former nonnegativity clause at v66 line 171 recorded in R2011 and the former heading “Scope” recorded in v130.
This gave 27,558 bytes for R2008 and 23,712 for R2146.
Neither change affects the estimates used here.
The separate earlier checks of single groups do not prove their combination.
I checked the combination directly and used earlier findings only for their own inputs.
I did not re-audit unrelated conclusions of those materials.
The periodic reflection argument of v127 supplies no premise of v136.

I found the recorded source evidence sufficient at the scopes used.
I used the local source units and cited attribution notes without reopening private originals or auditing the external proofs.
I accept the statements of Tao08, revised preprint v3, Theorem 5.4 (i) to (iv), and Tao10b, journal p. 173, Definitions A.7 and A.9 and Theorem A.10, for the finite integer sets above.
Tao10 supplies only the finite Fejér formula, with no use of the disputed Lipschitz rate.
Tao11, preliminary edition, Theorem 1.7.15 applies to the nonnegative parts on the finite or sigma-finite products here.
The repeated integration order in Theorem 1.7.21 is immaterial.
Theorem 1.4.49 covers the bounded slice averages.
The later Mit20, RW06, FLV22 and Axl24 records address the relevant attribution questions about analytic zeros, conditioning, cosine covariance and triangularization.
The conditional covariance is positive definite on its range and all fields are nonnegative.
The finite proofs cover these specializations directly.
For the arithmetic uses I accept the indicated normalization and Kronecker statement in Smy08, the rational cyclotomic degree in Mil22 and the total logarithmic bound in Vou96, Corollary 2.
These checks concern the stated implications for hypothetical shrinking sequences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v136 Arbitrary monic inputs](../../claims/Yin_C_G0933_v136.md#statement) | Total measure, both conclusions of (1), every length and intensity, and removal of zero factors. |
| [Finding](#finding) | [v136 Partition and filters](../../claims/Yin_C_G0933_v136.md#groups) | Contradiction sequence, common normalization, fixed ordering, both losses, (3) and (4). |
| [Finding](#finding) | [v136 Adjusted fields](../../claims/Yin_C_G0933_v136.md#fields) | All endpoints, duplicate characters, lag limits, mean signs, both operator bounds and deletion in (5)–(7). |
| [Finding](#finding) | [v136 One translation](../../claims/Yin_C_G0933_v136.md#observation) | Integer block lengths, Gaussian recursion, scaling in (8) and the monic recurrence. |
| [Finding](#finding) | [v136 Ordered observations](../../claims/Yin_C_G0933_v136.md#order) | Ties, exhausted groups, measurable subtraction, all exponents in (9) and joint independence. |
| [Finding](#finding) | [v136 Total gain](../../claims/Yin_C_G0933_v136.md#comparison) | Support measures, reverse integration, entropy sign, removed fields and one prefix cost in (10). |
| [Finding](#finding) | [v136 Filtered samples](../../claims/Yin_C_G0933_v136.md#test) | Available lags, covariance restrictions, individual signals and the two measurable roles in (11)–(14). |
| [Finding](#finding) | [v136 Parameter choices](../../claims/Yin_C_G0933_v136.md#amplitudes) | Both score probabilities, order of constants, compact nets, uniform shifts and per-block gain (15). |
| [Finding](#finding) | [v136 One-step test](../../claims/Yin_C_G0933_v136.md#remainder) | Truncation, both bounds in (16), directional gain, empty cases and (17). |
| [Finding](#finding) | [v136 Summation and limits](../../claims/Yin_C_G0933_v136.md#limits) | All block counts, common law, separate length limits, dependence on the input and final contradiction. |
| [Finding](#finding) | [v136 Arithmetic implications](../../claims/Yin_C_G0933_v136.md#scope) | Hyperbolic infimum, periodic subgroup scale, large primes for strict records and the missing upper construction. |
| [Finding](#finding) | [v90 Pressure bounds](../../claims/Yin_C_G0933_v90.md#elementary) | Normalized integral, concatenation, unrestricted Taylor estimate and concavity. |
| [Finding](#finding) | [v107 Pressure convention](../../claims/Yin_C_G0933_v107.md#statement) | Natural logarithms, Haar law and the conversion from critical pressure. |
| [Finding](#finding) | [v107 Past and chord](../../claims/Yin_C_G0933_v107.md#distribution) | Real polynomial powers and the reduction to one intensity after (3), without its selection hypotheses. |
| [Finding](#finding) | [v107 Terminal means](../../claims/Yin_C_G0933_v107.md#profile) | Two-copy squares, stationarity, monotone lag limits and last-field comparison. |
| [Finding](#finding) | [v107 Past coordinates](../../claims/Yin_C_G0933_v107.md#gram) | Complexification, repeated modes, determinant and evaluation. |
| [Finding](#finding) | [v85 Recurrence translation](../../claims/Yin_C_G0933_v85.md#torus) | The first d phases and propagation at every nonnegative index, in turns before scaling. |
| [Finding](#finding) | [v66 Range of v66](../../claims/Yin_C_G0933_v66.md#statement) | Distinction between the mask assumptions and the finite determinant arguments. |
| [Finding](#finding) | [v66 Lower determinant](../../claims/Yin_C_G0933_v66.md#gram) | Integral kernel bases, monic residual norm and reflection for arbitrary monic recurrences. |
| [Finding](#finding) | [v66 Upper determinant](../../claims/Yin_C_G0933_v66.md#taylor) | All Taylor orders including repeated and zero roots, at fixed polynomial. |
| [Finding](#finding) | [v108 Fourth moment](../../claims/Yin_C_G0933_v108.md#statement) | Ambient normalization only, independently of the full-depth pressure criterion. |
| [Finding](#finding) | [v108 Concentration](../../claims/Yin_C_G0933_v108.md#fourth) | Sparse mass threshold and the unweighted evaluation bound. |
| [Finding](#finding) | [v108 Iteration](../../claims/Yin_C_G0933_v108.md#fields) | Maximal fixed point, squeezing and the convex tangent inequality. |
| [Finding](#finding) | [v119 Deletion](../../claims/Yin_C_G0933_v119.md#fields) | Monotone uniform increments and their limit before varying input. |
| [Finding](#finding) | [v119 Gaussian coordinates](../../claims/Yin_C_G0933_v119.md#gaussian) | Real orthonormal density and paired normalization. |
| [Finding](#finding) | [v119 Oscillatory integrals](../../claims/Yin_C_G0933_v119.md#curves) | One-dimensional integration by parts off the limiting critical points. |
| [Finding](#finding) | [v119 List size](../../claims/Yin_C_G0933_v119.md#lists) | Pairing estimate for a sum of unit vectors at a common threshold. |
| [Finding](#finding) | [v120 Rectangular meshes](../../claims/Yin_C_G0933_v120.md#oscillation) | Analytic slicing, uniform integral decay and discretization after amplitude choice. |
| [Finding](#finding) | [v121 Character means](../../claims/Yin_C_G0933_v121.md#means) | Arbitrary integer characters, both interval extensions, difference inequality (5) and iteration. |
| [Finding](#finding) | [v122 Gaussian phases](../../claims/Yin_C_G0933_v122.md#compensation) | Characteristic function, conjugate covariance and finite nets for common shifts. |
| [Finding](#finding) | [v122 Sine covariance](../../claims/Yin_C_G0933_v122.md#covariance) | Compensated cross moment and subtraction of the linear response. |
| [Finding](#finding) | [v122 Phase offsets](../../claims/Yin_C_G0933_v122.md#fields) | Maximum at zero and the sine Hessian with variable fields. |
| [Finding](#finding) | [v124 Augmented law](../../claims/Yin_C_G0933_v124.md#fields) | Gradient iteration, cosine bound and deletion comparison extended to a nonzero starting field on every character. |
| [Finding](#finding) | [v125 Adaptive Gaussian lists](../../claims/Yin_C_G0933_v125.md#statement) | Precise conditioning, fixed family of row sets and estimate (1). |
| [Finding](#finding) | [v125 List density](../../claims/Yin_C_G0933_v125.md#design) | Isometry of the noise, completion by independent coordinates, normalization, Jensen and log integrability. |
| [Finding](#finding) | [v125 Compression](../../claims/Yin_C_G0933_v125.md#weights) | Direction of the determinant bound from scalar log concavity. |
| [Finding](#finding) | [v125 Adaptive penalty](../../claims/Yin_C_G0933_v125.md#selection) | Quadratic moment bound, maximum over row sets, optimization and product lists. |
| [Finding](#finding) | [v126 Gaussian support](../../claims/Yin_C_G0933_v126.md#innovation) | Invertible contraction, range, real coordinates and log gain. |
| [Finding](#finding) | [v126 Independent residual](../../claims/Yin_C_G0933_v126.md#conditioning) | Conditional covariance and determinant identities (6)–(7) on the support. |
| [Finding](#finding) | [v126 Whole past](../../claims/Yin_C_G0933_v126.md#recurrence) | Real dimension, determinant, defect, both directions in time and counting identity (8)–(9). |
| [Finding](#finding) | [v126 Translation law](../../claims/Yin_C_G0933_v126.md#comparison) | Fixed-length recursion and comparison (12) extended to unequal lengths. |
| [Finding](#finding) | [v126 Side information](../../claims/Yin_C_G0933_v126.md#given-observation) | Joint independence before observation and inclusion of the other states. |
| [Finding](#finding) | [v126 Earlier sites](../../claims/Yin_C_G0933_v126.md#prehistory) | Reference density, signs in (13) and summation from lag zero. |
| [Finding](#finding) | [v126 Uniform increments](../../claims/Yin_C_G0933_v126.md#fields) | Extension to the left, last-site integration and the pressure limit. |
| [Finding](#finding) | [v128 Cluster comparison](../../claims/Yin_C_G0933_v128.md#statement) | Arc and depth hypotheses, synthesis in both directions and constants uniform in multiplicities. |
| [Finding](#finding) | [v128 Modulated shift](../../claims/Yin_C_G0933_v128.md#shift) | Triangular trace, rank-one defect and whole half-line difference bound. |
| [Finding](#finding) | [v128 Carrier estimate](../../claims/Yin_C_G0933_v128.md#sieve) | Twice differentiable cutoff, second differences, spacing and the explicit numerical bound. |
| [Finding](#finding) | [v128 Synthesis](../../claims/Yin_C_G0933_v128.md#upper) | Freezing, telescoping and summation over consecutive intervals. |
| [Finding](#finding) | [v128 Hardy convention](../../claims/Yin_C_G0933_v128.md#model) | Disk nodes, coefficient orientation and inner multipliers. |
| [Finding](#finding) | [v128 Derivative kernels](../../claims/Yin_C_G0933_v128.md#kernels) | Divided derivatives, vanishing orders and rational numerators. |
| [Finding](#finding) | [v128 Complementary spaces](../../claims/Yin_C_G0933_v128.md#reversal) | Antiunitary reversal, orthogonality and the second synthesis bound. |
| [Finding](#finding) | [v128 Diagonal blocks](../../claims/Yin_C_G0933_v128.md#compression) | Adjoint product rule and determinant exponents for every cross-arc pair. |
| [Finding](#finding) | [v128 Lower singular bound](../../claims/Yin_C_G0933_v128.md#packing) | Pseudohyperbolic distances, two-sided packing and contraction. |
| [Finding](#finding) | [v128 Inverse synthesis](../../claims/Yin_C_G0933_v128.md#duality) | Block diagonal adjoint composition and (17). |
| [Finding](#finding) | [v128 Conjugate pairs](../../claims/Yin_C_G0933_v128.md#real) | Isometric coordinates, real dimension and absolute determinant. |
| [Finding](#finding) | [v128 Signal derivatives](../../claims/Yin_C_G0933_v128.md#signals) | Operator logarithm, signs for both times and evaluation bounds. |
| [Finding](#finding) | [v128 Whole-space rows](../../claims/Yin_C_G0933_v128.md#whole-signal) | Composition with decomposition and Gaussian variance in a real basis. |
| [Finding](#finding) | [v129 Inverse theorem](../../claims/Yin_C_G0933_v129.md#statement) | Ambient threshold, retained depth fraction and permitted dependence of size constants. |
| [Finding](#finding) | [v129 Spectrum](../../claims/Yin_C_G0933_v129.md#projection) | Derivative zeros, monomial bound, normalization and sparse Fourier extraction. |
| [Finding](#finding) | [v129 Energy and progression](../../claims/Yin_C_G0933_v129.md#energy) | Ordered quadruples, both structure inputs, proper integer labels and rank. |
| [Finding](#finding) | [v129 Bounded widths](../../claims/Yin_C_G0933_v129.md#slice) | Loss in volume and cancellation in the density on a slice. |
| [Finding](#finding) | [v129 Positive mass](../../claims/Yin_C_G0933_v129.md#bohr) | Shifted Fejér expansion, repeated frequencies, tail and a single translate. |
| [Finding](#finding) | [v129 Transfer to depths](../../claims/Yin_C_G0933_v129.md#transfer) | Merged arcs, Poisson pair sum, logarithmic derivative and uniform off-arc bound. |
| [Finding](#finding) | [v129 Local depth](../../claims/Yin_C_G0933_v129.md#selection) | Long arcs, maximizing width, reflection and independence of the depth constant from fixed widths. |
| [Finding](#finding) | [v130 Geometric hypotheses](../../claims/Yin_C_G0933_v130.md#statement) | Products, properness, translations and local depth at center zero. |
| [Finding](#finding) | [v130 Mesh argument](../../claims/Yin_C_G0933_v130.md#mesh) | Time kernel and the packing principle for repetitions. |
| [Finding](#finding) | [v130 Grid and modulation](../../claims/Yin_C_G0933_v130.md#groups) | Reflected cuts, whole counting norm and exact interpolation. |
| [Finding](#finding) | [v130 Reference point](../../claims/Yin_C_G0933_v130.md#compact) | Uniform reference moment and derivative control at fixed box size. |
| [Finding](#finding) | [v130 Determinant rows](../../claims/Yin_C_G0933_v130.md#coverage) | Fixed weighted covering, assignment, ceiling and normalization in (10)–(12). |
| [Finding](#finding) | [v130 Restriction to the range](../../claims/Yin_C_G0933_v130.md#observation) | The Gaussian rescaling and inclusion of the complementary state only. |
| [Finding](#finding) | [v131 Quantile hypotheses](../../claims/Yin_C_G0933_v131.md#statement) | Uniformity over finite inputs at fixed mean, variance and failure level. |
| [Finding](#finding) | [v131 Large values](../../claims/Yin_C_G0933_v131.md#gaussian) | Positive mean and probability of modulus at least a. |
| [Finding](#finding) | [v131 Quarter turn](../../claims/Yin_C_G0933_v131.md#rotation) | Independence for singular Gaussian laws and the measure identity (2). |
| [Finding](#finding) | [v131 Uniform small values](../../claims/Yin_C_G0933_v131.md#compactness) | Coefficient tail, bounded expectation and analytic uniqueness. |
| [Finding](#finding) | [v131 True score](../../claims/Yin_C_G0933_v131.md#past) | Lemma 2 with merged indices, conditional complex variance and arbitrary first moment errors. |
| [Finding](#finding) | [v132 Recurrence assumptions](../../claims/Yin_C_G0933_v132.md#statement) | All of (1), arc gaps, whole real state, independent tuple and support. |
| [Finding](#finding) | [v132 Observed box](../../claims/Yin_C_G0933_v132.md#samples) | Integer mesh, lag bounds, maximum merged weight, measurability and joint event (2). |
| [Finding](#finding) | [v132 Block gain](../../claims/Yin_C_G0933_v132.md#gain) | All constants, admissible amplitude order, log integrability and loss (3). |
| [Finding](#finding) | [v132 Two boxes](../../claims/Yin_C_G0933_v132.md#curves) | Common extension, phase signs, reference point and compactness across sublists. |
| [Finding](#finding) | [v132 Analytic separation](../../claims/Yin_C_G0933_v132.md#continuation) | Moving reference, disjoint boxes, uniform oscillation, finite nets and both score margins. |
| [Finding](#finding) | [v132 Test construction](../../claims/Yin_C_G0933_v132.md#density) | Weighted coverage, list cap, transport to the innovation and normalized error. |
| [Finding](#finding) | [v133 Directional recovery](../../claims/Yin_C_G0933_v133.md#statement) | Conditions (1)–(3), estimator, constant and length uniformity in (5). |
| [Finding](#finding) | [v133 Past rows](../../claims/Yin_C_G0933_v133.md#rows) | Truncation and unrestricted second and fourth row bounds. |
| [Finding](#finding) | [v133 Exact residual](../../claims/Yin_C_G0933_v133.md#covariance) | Cross moments and the signs of both covariance contributions in (7). |
| [Finding](#finding) | [v133 Pure interference](../../claims/Yin_C_G0933_v133.md#interference) | Row estimates and amplitude-independent bound (9). |
| [Finding](#finding) | [v133 Mixed errors](../../claims/Yin_C_G0933_v133.md#split) | All terms of (10), threshold split, cosine sign and uniform operator error. |
| [Finding](#finding) | [v133 Directional loss](../../claims/Yin_C_G0933_v133.md#regression) | Quadratic form at the inverse Gram row without a trace factor. |
| [Finding](#finding) | [v133 Single step](../../claims/Yin_C_G0933_v133.md#innovation) | One-dimensional range, the gain formula and relative error in (12). |
| [Finding](#finding) | [v133 Conditional gain](../../claims/Yin_C_G0933_v133.md#conditioning) | Independence of the pair, residual counterexample and restriction to the correct direction. |
| [Finding](#finding) | [v133 Remainder in other scores](../../claims/Yin_C_G0933_v133.md#compensation) | Arbitrary shifted lag usage, fourth powers, complex nets and per-test conclusion (15). |
| [Finding](#finding) | [v134 Decomposition](../../claims/Yin_C_G0933_v134.md#statement) | Symmetric occurrences, positive fractions, common subsequence and conclusions (1)–(3). |
| [Finding](#finding) | [v134 Successive removals](../../claims/Yin_C_G0933_v134.md#partition) | Uniform depth at fixed threshold, diagonal remainder, finite stopping and tail loss. |
| [Finding](#finding) | [v134 Classes of progressions](../../claims/Yin_C_G0933_v134.md#classes) | Compactified limits, doubling and the representation injection. |
| [Finding](#finding) | [v134 Simultaneous times](../../claims/Yin_C_G0933_v134.md#intersection) | Half widths and the fiber argument including singleton classes. |
| [Finding](#finding) | [v134 Lattice](../../claims/Yin_C_G0933_v134.md#minima) | Translation coordinates, small time kernel, Euclidean cells and successive minima. |
| [Finding](#finding) | [v134 New labels](../../claims/Yin_C_G0933_v134.md#progression) | Orientation, rounding, kernel on differences and size. |
| [Finding](#finding) | [v134 Comparable scales](../../claims/Yin_C_G0933_v134.md#scale) | Mass in a short time interval and both comparisons within each class. |
| [Finding](#finding) | [v134 Zero center](../../claims/Yin_C_G0933_v134.md#angles) | All signs, labels and local arc bounds after merging. |
| [Finding](#finding) | [v134 Mixed sums](../../claims/Yin_C_G0933_v134.md#separation) | Preservation of divergence under both replacements. |
| [Finding](#finding) | [v135 Filters and means](../../claims/Yin_C_G0933_v135.md#statement) | Exact conditions (1)–(2), same choices for (3)–(6) and lag convention. |
| [Finding](#finding) | [v135 Operator corollary](../../claims/Yin_C_G0933_v135.md#operators) | Same sublists, losses, reflected arcs and precision-independent inverse bound (7). |
| [Finding](#finding) | [v135 Small steps](../../claims/Yin_C_G0933_v135.md#steps) | Order of constants, support, angular and radial estimates. |
| [Finding](#finding) | [v135 Exceptional mass](../../claims/Yin_C_G0933_v135.md#overlap) | Thickening, projection, finite covering, integer dilation and limits. |
| [Finding](#finding) | [v135 Target retention](../../claims/Yin_C_G0933_v135.md#choice) | Even kernel on differences, exceptional fraction and positive steps. |
| [Finding](#finding) | [v135 Backward means](../../claims/Yin_C_G0933_v135.md#means) | Random difference iteration, simultaneous choices, reversal and actual degree. |
| [Finding](#finding) | [v135 Reflected cuts](../../claims/Yin_C_G0933_v135.md#arcs) | Relative loss, including overlapping cuts and singleton components. |
| [Finding](#finding) | [v135 Operator comparison](../../claims/Yin_C_G0933_v135.md#comparison) | Numerical majorant, synthesis condition number and telescoping estimate (14). |
| [Finding](#finding) | [v135 Suppression and inversion](../../claims/Yin_C_G0933_v135.md#backward) | Per-factor bounds on target and earlier groups, product and real restriction. |
| [Finding](#finding) | [v135 Orientation limit](../../claims/Yin_C_G0933_v135.md#scope) | Why controlling all positive powers on an earlier space would be unjustified. |
| [Finding](#finding) | [v111 Hyperbolic comparison](../../claims/Yin_C_G0933_v111.md#statement) | Nontorsion units, no circle roots, natural measure and the uniform infimum after (2). |
| [Finding](#finding) | [v111 Laurent expansion](../../claims/Yin_C_G0933_v111.md#quotients) | Exponential decay at fixed input, real coefficients and circle energy. |
| [Finding](#finding) | [v111 Signed words](../../claims/Yin_C_G0933_v111.md#collision) | Poisson normalization and factorial coefficient at the two-word collision. |
| [Finding](#finding) | [v111 Distinct residues](../../claims/Yin_C_G0933_v111.md#separation) | Nondivisibility, centered differences and the logarithmic padding. |
| [Finding](#finding) | [v111 Hyperbolic packing](../../claims/Yin_C_G0933_v111.md#packing) | Disjoint translates and the determinant and volume losses. |
| [Finding](#finding) | [v111 Cosine average](../../claims/Yin_C_G0933_v111.md#averaging) | Independent draws, Jensen and collision comparison. |
| [Finding](#finding) | [v111 Numerators](../../claims/Yin_C_G0933_v111.md#limit) | Both lengths, choice of intensity parameter and infimum after the limit. |
| [Finding](#finding) | [v113 Periodic inequality](../../claims/Yin_C_G0933_v113.md#statement) | Irreducible monic inputs, subgroup order, error term in (1) and scaled energy. |
| [Finding](#finding) | [v113 Character sum](../../claims/Yin_C_G0933_v113.md#dual) | Triviality on shifts, collision identity and first moment. |
| [Finding](#finding) | [v113 Periodic packing](../../claims/Yin_C_G0933_v113.md#volume) | Extra observations, integrality, discriminant, opposite offsets and both errors. |
| [Finding](#finding) | [v113 Finite periodic group](../../claims/Yin_C_G0933_v113.md#order) | Lattice index, determinant and absence of torsion roots. |
| [Finding](#finding) | [v35 Strict degree minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decrease, same-degree competitors and eventual irreducible units. |
| [Finding](#finding) | [v116 Large prime periods](../../claims/Yin_C_G0933_v116.md#statement) | Exact prime growth hypothesis, every nonzero point, empty minimum and replacement of the pressure premise. |
| [Finding](#finding) | [v116 Sparse multiple](../../claims/Yin_C_G0933_v116.md#collision) | Constant points, good words, trimming and support on the cycle. |
| [Finding](#finding) | [v116 Changed period coordinates](../../claims/Yin_C_G0933_v116.md#transport) | Permutation of error positions, long interval and subgroup upper bound. |
| [Finding](#finding) | [v116 Real extension](../../claims/Yin_C_G0933_v116.md#minimal) | Minimal monic recurrence, initial block index and Hankel inequality. |
| [Finding](#finding) | [v116 Original factor](../../claims/Yin_C_G0933_v116.md#factor) | Torsion case, quotient onto the subgroup, height bound and final contradiction. |
| [Finding](#finding) | [v115 Substitution](../../claims/Yin_C_G0933_v115.md#substitution) | Record norm argument, irreducibility, measure and pressure for every positive exponent. |
| [Finding](#finding) | [v115 Common multiplier](../../claims/Yin_C_G0933_v115.md#permutation) | Half-open boxes for single positions and permutation at prime periods. |
| [Finding](#finding) | [v114 Initial tuple](../../claims/Yin_C_G0933_v114.md#initial) | Kernel index after nonsingularity is supplied by minimality in v116. |
| [Finding](#finding) | [v114 Hankel estimate](../../claims/Yin_C_G0933_v114.md#hankel) | Column isometry and squared-norm inequality, using the separate Gram bound in v66. |
| [Finding](#finding) | [v110 Evaluation](../../claims/Yin_C_G0933_v110.md#lags) | Single zero pairing extended to all Euler derivatives in v129. |
| [Finding](#finding) | [v110 Enlarged arcs](../../claims/Yin_C_G0933_v110.md#transfer) | Arc merging and the analytic kernel estimate around (9) only. |
| [Finding](#finding) | [v66 Earlier wording](../../claims/Yin_C_G0933_v66.md#omissions) | Line 171 for the recorded digest comparison alone. |
| [Finding](#finding) | [C147 v208 fourth power](../../claims/Yin_C_G0147_v208.md#energy) | Expansion by ordered equal sums only. |
| [Finding](#finding) | [C345 v116 counting](../../claims/Yin_C_G0345_v116.md#multiplicity) | Last differing coordinate principle only, with the Euclidean count checked in v134. |
| [Finding](#finding) | [C296 v1 multiplication](../../claims/Yin_C_G0296_v1.md#endpoint-row-hardy-closure) | Isometry of a finite inner multiplier on polynomials and by density. |
| [Finding](#finding) | [C282 v1 convention](../../claims/Yin_C_G0282_v1.md#poisson-from-thinned-fair-bits) | Poisson difference normalization in (6), with the general quotient treated directly. |
| [Finding](#finding) | [C345 v620 convention](../../claims/Yin_C_G0345_v620.md#recurrence) | Direction of the shift in the Laurent expansion. |
| [Finding](#finding) | [C281 v1 domain](../../claims/Yin_C_G0281_v1.md#statement) | Nonzero algebraic integer and all binary word lengths. |
| [Finding](#finding) | [C281 v1 cells](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Strict real and complex half-open cells and the absolute support bound in (1). |
| [Finding](#finding) | [C281 v1 selection](../../claims/Yin_C_G0281_v1.md#decision-complete-retained-proof-adoption) | Adoption of the retained norm grid with a self-reviewed finding. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | ArXiv v2, Section 1, total natural logarithm with multiplicities and Kronecker for individual irreducible factors. |
| [Finding](#finding) | [Tao11 U001 product integration](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15, pp. 200–201, reverse density integration and signs of integrable terms. |
| [Finding](#finding) | [Tao11 U001 bounded convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | Preliminary Theorem 1.4.49 and Remark 1.4.50 for normalized line integrals. |
| [Finding](#finding) | [Tao08 U001](../literature/Tao08/Yin_U001.md#energy) | Revised preprint v3, Theorem 5.4 (i) to (iv) in the counting measure setting. |
| [Finding](#finding) | [Tao10b U001 theorem](../literature/Tao10b/Yin_U001.md#proper-progression) | Journal Theorem A.10, enlargement function one and uniform rank and size. |
| [Finding](#finding) | [Tao10b U001 definitions](../literature/Tao10b/Yin_U001.md#properness) | Journal Definitions A.7 and A.9, trivial finite subgroup and injectivity before flooring. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | HTML proof of Proposition 9, normalized finite kernel formula only. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#minima) | Euclidean successive minima in the span, definition on preprint p. 1 only. |
| [Finding](#finding) | [Par88 U001](../literature/Par88/Yin_U001.md#hardy-spaces) | First-linear convention and interchange of the shift and its adjoint in v128. |
| [Finding](#finding) | [CRW08 U001](../literature/CRW08/Yin_U001.md#retained-original-check) | Published (1.2) for the rational model-space representation only. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Kea Books pp. 83–84, Lemma 5.9 and Theorem 5.10 for prime order over the rationals. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Author manuscript, Corollary 2 on one nonzero nontorsion factor of degree at least two. |
| [Finding](#finding) | [DGB16 U001](../literature/DGB16/Yin_U001.md#entropy-trajectory) | Fekete argument for subadditivity, with the actual probabilities treated locally. |
| [Finding](#finding) | [Tao08 triangle inequality](../literature/Tao08/readme.md#triangle) | Revised preprint Lemma 3.2 and the finite injections in v134 and v135. |
| [Finding](#finding) | [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson kernel and mass, with the disjoint-arc bound proved locally. |
| [Finding](#finding) | [Mit20 analytic zeros](../literature/Mit20/readme.md#zero) | Preprint Proposition 0, connected domains and nonzero derivatives or components. |
| [Finding](#finding) | [RW06 Gaussian formulas](../literature/RW06/readme.md#conditional) | Appendix A, (A.6) and (A.20), orthonormal coordinates on the range and entropy constant. |
| [Finding](#finding) | [FLV22 correlation](../literature/FLV22/readme.md#ginibre) | Preprint v4, Lemma 4.2, torus specialization with nonnegative fields. |
| [Finding](#finding) | [Axl24 triangularization](../literature/Axl24/readme.md#schur) | Theorem 6.38 and diagonal multiplicities for nonnormal complex operators. |
| [Finding](#finding) | [GR13b conjugation](../literature/GR13b/readme.md#conjugation) | Author copy (2.8), finite products with repetitions and arbitrary value at zero. |
| [Finding](#finding) | [Nay18 determinant](../literature/Nay18/readme.md#edition) | Positive definite row Gram matrix, singleton blocks and the elementary orthogonalization proof. |
| [Finding](#finding) | [EPF26 simultaneous approximation](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | Page 8 common multiplier method only, with strict cube bounds obtained directly. |
| [Finding](#finding) | [v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Selection of the fixed argument and R2039 for the interface below. |
| [Finding](#finding) | [R2039 on v90](Yin_R_G2039_v1.md#finding) | Elementary bounds without an exterior count restriction. |
| [Finding](#finding) | [v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selection of the fixed argument and R2122 for the interface below. |
| [Finding](#finding) | [R2122 on v107](Yin_R_G2122_v1.md#finding) | Pressure, lag monotonicity and the unweighted past. |
| [Finding](#finding) | [v85 decision](../../claims/Yin_C_G0933_v85.md#decision-full-trajectory-cost) | Selection of the fixed argument and R2032 for the interface below. |
| [Finding](#finding) | [R2032 on v85](Yin_R_G2032_v1.md#finding) | Propagation of real translations by the integral recurrence. |
| [Finding](#finding) | [v66 decision](../../claims/Yin_C_G0933_v66.md#decision-exponential-error-for-every-finite-mask) | Selection of the fixed argument and R2008 for the interface below. |
| [Finding](#finding) | [R2008 on v66](Yin_R_G2008_v1.md#finding) | Finite Gram lower bound and Taylor upper bound before the later attribution. |
| [Finding](#finding) | [v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selection of the fixed argument and R2123 for the interface below. |
| [Finding](#finding) | [R2123 on v108](Yin_R_G2123_v1.md#finding) | Ambient fourth moment and maximal iteration. |
| [Finding](#finding) | [v110 decision](../../claims/Yin_C_G0933_v110.md#decision-equidistribution-and-sparse-compressions) | Selection of the fixed argument and R2125 for the interface below. |
| [Finding](#finding) | [R2125 on v110](Yin_R_G2125_v1.md#finding) | Kernel pairing and merged arcs around (9) only. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | Selection of the fixed argument and R2135 for the interface below. |
| [Finding](#finding) | [R2135 on v119](Yin_R_G2135_v1.md#finding) | Increment limit, Gaussian conventions, oscillatory integrals and packing. |
| [Finding](#finding) | [v120 decision](../../claims/Yin_C_G0933_v120.md#decision-recovery-on-a-progression) | Selection of the fixed argument and R2136 for the interface below. |
| [Finding](#finding) | [R2136 on v120](Yin_R_G2136_v1.md#finding) | Uniform oscillation on refining meshes and analytic zero-set attribution. |
| [Finding](#finding) | [v121 decision](../../claims/Yin_C_G0933_v121.md#decision-separation-by-differences) | Selection of the fixed argument and R2137 for the interface below. |
| [Finding](#finding) | [R2137 on v121](Yin_R_G2137_v1.md#finding) | General integer fields and random differences at deterministic lags. |
| [Finding](#finding) | [v122 decision](../../claims/Yin_C_G0933_v122.md#decision-adding-dispersed-roots) | Selection of the fixed argument and R2138 for the interface below. |
| [Finding](#finding) | [R2138 on v122](Yin_R_G2138_v1.md#finding) | Gaussian compensation, sine covariance and phase offsets. |
| [Finding](#finding) | [v124 decision](../../claims/Yin_C_G0933_v124.md#decision-arbitrary-separated-angles) | Selection of the fixed argument and R2140 for the interface below. |
| [Finding](#finding) | [R2140 on v124](Yin_R_G2140_v1.md#finding) | Augmented law and deletion, with the larger index set checked here. |
| [Finding](#finding) | [v125 decision](../../claims/Yin_C_G0933_v125.md#decision-adaptive-row-lists) | Selection of the fixed argument and R2141 for the interface below. |
| [Finding](#finding) | [R2141 on v125](Yin_R_G2141_v1.md#finding) | Arbitrary finite lists, support, compressed log weights and selection cost. |
| [Finding](#finding) | [v126 decision](../../claims/Yin_C_G0933_v126.md#decision-whole-past-innovations) | Selection of the fixed argument and R2142 for the interface below. |
| [Finding](#finding) | [R2142 on v126](Yin_R_G2142_v1.md#finding) | Innovation law, recurrence and one density comparison, including the attribution qualifications. |
| [Finding](#finding) | [v128 decision](../../claims/Yin_C_G0933_v128.md#decision-norms-of-angular-clusters) | Selection of the fixed argument and R2144 for the interface below. |
| [Finding](#finding) | [R2144 on v128](Yin_R_G2144_v1.md#finding) | Whole-past norm estimates, complex and real coordinates and derivative rows. |
| [Finding](#finding) | [v129 decision](../../claims/Yin_C_G0933_v129.md#decision-large-fourth-moment-on-the-whole-past) | Selection of the fixed argument and R2145 for the interface below. |
| [Finding](#finding) | [R2145 on v129](Yin_R_G2145_v1.md#finding) | Uniform depth fraction, fixed widths, source hypotheses and transfer. |
| [Finding](#finding) | [v130 decision](../../claims/Yin_C_G0933_v130.md#decision-recovery-on-a-bohr-neighborhood) | Selection of the fixed argument and R2146 for the interface below. |
| [Finding](#finding) | [R2146 on v130](Yin_R_G2146_v1.md#finding) | Grid, interpolation, coverage and Gaussian restriction before the documented heading edit. |
| [Finding](#finding) | [v131 decision](../../claims/Yin_C_G0933_v131.md#decision-correlated-gaussian-phases) | Selection of the fixed argument and R2147 for the interface below. |
| [Finding](#finding) | [R2147 on v131](Yin_R_G2147_v1.md#finding) | Uniform lower quantile and merged-weight estimate. |
| [Finding](#finding) | [v132 decision](../../claims/Yin_C_G0933_v132.md#decision-predicting-from-past-samples) | Selection of the fixed argument and R2148 for the interface below. |
| [Finding](#finding) | [R2148 on v132](Yin_R_G2148_v1.md#finding) | Two boxes and conditional gain under the per-start score hypotheses. |
| [Finding](#finding) | [v133 decision](../../claims/Yin_C_G0933_v133.md#decision-one-step-recovery) | Selection of the fixed argument and R2149 for the interface below. |
| [Finding](#finding) | [R2149 on v133](Yin_R_G2149_v1.md#finding) | Full row estimates, operator error, one direction and independent compensation. |
| [Finding](#finding) | [v134 decision](../../claims/Yin_C_G0933_v134.md#decision-common-progressions-of-times) | Selection of the fixed argument and R2150 for the interface below. |
| [Finding](#finding) | [R2150 on v134](Yin_R_G2150_v1.md#finding) | Fixed fraction, diagonal remainder, mixed sums and common scales within each class. |
| [Finding](#finding) | [v135 decision](../../claims/Yin_C_G0933_v135.md#decision-backward-differences-at-ordered-scales) | Selection of the fixed argument and R2151 for the interface below. |
| [Finding](#finding) | [R2151 on v135](Yin_R_G2151_v1.md#finding) | Same choices, lag reversal, precision-independent inversion and one-sided suppression. |
| [Finding](#finding) | [v111 decision](../../claims/Yin_C_G0933_v111.md#decision-energy-and-the-cosine-integral) | Selection of the fixed argument and R2127 for the interface below. |
| [Finding](#finding) | [R2127 on v111](Yin_R_G2127_v1.md#finding) | Hyperbolic comparison and order of the infimum. |
| [Finding](#finding) | [v113 decision](../../claims/Yin_C_G0933_v113.md#decision-periodic-generators-and-pressure) | Selection of the fixed argument and R2128 for the interface below. |
| [Finding](#finding) | [R2128 on v113](Yin_R_G2128_v1.md#finding) | Exact periodic inequality and subgroup definitions. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the fixed argument and R1890 for the interface below. |
| [Finding](#finding) | [R1890 on v35](Yin_R_G1890_v1.md#finding) | Strict record definition and existence implication only. |
| [Finding](#finding) | [v114 decision](../../claims/Yin_C_G0933_v114.md#decision-real-recurrence-intervals) | Selection of the fixed argument and R2129 for the interface below. |
| [Finding](#finding) | [R2129 on v114](Yin_R_G2129_v1.md#finding) | Initial index and Hankel norm comparison only. |
| [Finding](#finding) | [v115 decision](../../claims/Yin_C_G0933_v115.md#decision-number-of-error-intervals) | Selection of the fixed argument and R2130 for the interface below. |
| [Finding](#finding) | [R2130 on v115](Yin_R_G2130_v1.md#finding) | Substitution and permutation for a strict record. |
| [Finding](#finding) | [v116 decision](../../claims/Yin_C_G0933_v116.md#decision-all-points-at-large-primes) | Selection of the fixed argument and R2131 for the interface below. |
| [Finding](#finding) | [R2131 on v116](Yin_R_G2131_v1.md#finding) | All nonzero points under the large-prime condition and the pressure hypothesis. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Earlier clause at v66 line 171 for the digest comparison only. |
| [Finding](#finding) | [R535 C281](Yin_R_G0535_v1.md#current-effective-height-one-finding) | Self-reviewed binding of the complete argument including the strict norm grid. |
| [Finding](#finding) | [R535 C282](Yin_R_G0535_v1.md#current-thinning-poisson-finding) | Self-reviewed binding of the Poisson formula in the original argument. |
| [Finding](#finding) | [R541 C296](Yin_R_G0541_v1.md#current-endpoint-limit-finding) | Self-reviewed binding for the isometric inner range. |
| [Finding](#finding) | [R548 C296](Yin_R_G0548_v1.md#f-g297) | Independent binding of the retained argument including the inner multiplier. |
| [Finding](#finding) | [R562 v116](Yin_R_G0562_v116.md#bounded-rank-descent) | Independent binding of the earlier coordinate count only. |
| [Finding](#finding) | [R562 v757](Yin_R_G0562_v757.md#finding) | Independent binding for the Fourier shift convention. |
| [Finding](#finding) | [R1516](Yin_R_G1516_v1.md#finding) | Independent binding of the fourth power counting step. |
