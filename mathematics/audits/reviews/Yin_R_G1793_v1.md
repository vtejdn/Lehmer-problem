---
author: Yin
---

# Finite translate counts and recovery of integer jumps in C0927 v8

<a id="finding"></a>
## Independent whole-proof finding

**I support adoption of (1)–(6) and the intervening assertions at the stated scopes.**
I found no blocking mathematical defect or unresolved proof input.
The bounds are for fixed algebraic input and fixed resolution, with the window length tending to infinity first.
The exceptional probabilities in (3) and (6) average over both Haar points.
The scalar conclusion uses the stated kernel estimate, and the full-class conclusion uses the full response in the smaller volume cell.
This review makes no Claim or Task decision.

At 2026-12-13T13:49 UTC I reviewed the [complete v8 working file](../../claims/Yin_C_G0927_v8.md#statement) for Sheng Yin as a separate Codex agent outside proof development.
Its SHA-256 was `B69FDABBC4FC7DFE71C45ED24C73C5374D4EC5F54215FC03E4892866CEEA1064`.
I received the fixed candidate and review assignment without proposer discussion or defense.
I formed my findings from the statement, proof through the final limitations, relevant dependency arguments and source interfaces before comparing the earlier project reviews listed below.
The candidate and the Banaszczyk source unit already included the qualification about the printed sign.
This is a mathematical review of those bytes, without proof-assistant verification.

### Inputs, minimizers and observations

The [v5 setting](../../claims/Yin_C_G0927_v5.md#statement) requires a unit of positive total logarithmic measure \(\mu\), degree \(d\) at every positive power, nonempty finite \(A\) and positive \(b\notin A\).
After any further positive power \(n\), each conjugate list is simple and the minima have distinct measures \(na'\mu\) for \(a'\in A\cup\{b\}\), separate from zero for the root one.
Hence the factors are coprime, \(H,P,Q\) are squarefree with unit endpoints and \(m(Q)=\sigma+\nu\).
The initial coordinates parametrize each bilateral torus, with Haar law the uniform law there.
In particular the squarefree cover in v1 applies to \(H\) without the small-measure restriction on the adjacent zero estimate.
In real root coordinates radii proportional to \(q^{-1}\max(1,|\beta|)^{-N}\) give volume at least \(c_H q^{-D}e^{-\sigma N}\) at half the covering radius, counting a complex pair twice.
Disjoint translates give the asserted finite cover, and taking its first qualifying center is measurable.

For \(N>D\), the real lifts of a corrected window are exactly the \(z\) with \(T(z-\widetilde y)\) integral, by extension using the unit endpoints.
Any centered lift of an optimum minimizes the real norm over this set, since any better real lift would improve the circle cost.
For a prescribed integer vector \(n=T(z-\widetilde y)\), least squares gives \(z=T^tG^{-1}(T\widetilde y+n)\).
The last \(N-D\) columns of \(T\) form a triangular unimodular matrix, so \(T^tu\) is integral exactly for integral \(u\).
Consequently \(n\mapsto T^tG^{-1}n\bmod1\) has kernel \(G\mathbb Z^{N-D}\).
Changing a lift by \(u\in\mathbb Z^N\) subtracts \(Tu\) from \(n\).
The separate lifts combined as \(\widetilde Y+i\widetilde Z\) cancel in second differences, giving \(T\Delta^2 z_i=a_i\) and \(w_i=\iota_N(C_i)\) on the window.
Thus \(\mathbf a\) has finite range at each length since its entries are bounded by \(2|H|_1\), and \(\mathbf a\) determines \(\mathbf C\), which determines \(\mathcal W\).
This does not require bounded sections for the original lifts.

### Improvement at a prescribed constant

I checked [v1's density argument](../../claims/Yin_C_G0927_v1.md#density) for \(F\) itself.
The contracting factor is real with determinant modulus \(e^{-\sigma}\) for multiplication by \(X\).
If the contracting factor has degree \(s_0\), sum the squares of the coefficients of \(X^{s_0-1}\) in the successive remainders along the orbit.
This form is finite by contraction and positive definite because the first shift reaching degree \(s_0-1\) detects every nonzero representative.
Subtracting the shifted form gives a rank-one defect, so the singular values are one except for \(e^{-\sigma}\).
In the resulting coordinates \(B_0B_0^t\le I\) for the multiplication matrix \(B_0\).
The independent digit tail scales by \(B_0^n\), hence convolution subadditivity bounds the telescoped gain by the entropy of the first \(n\) digits' vector sum.
At step \(i\) keeping the digit at \(i-1\) and undoing \(B_0^{i-1}\) gives the lower bound \(f(e^\sigma t_0)-f(t_0)\) along the contracting left singular direction, with \(f\) as in v3.
For \(\sigma\ge1\) this is at least the positive dyadic gain \(\gamma=f(2t_0)-f(t_0)\) there.
Such a gain exists by strict concavity for the two Gaussian translates and the variance bound \(f(t_0)-h(G_1)\le\frac12\log(1+t_0^2/4)\) at zero.

The vector sum factors through binary residues, so at least \(e^{\gamma n}\) distinct sums occur.
A shattered set of the least representatives is dissociated, since replacing a larger equal-sum pattern would improve a representative.
Union and intersection of the two bit sections give the shattering bound by induction.
The binary entropy cutoff \(2^{-j}\) of v3 therefore suffices.
For \(\sigma<1\) the least dyadic multiplier \(l\) with \(l\sigma\ge1\) satisfies \(l<2/\sigma\).
Dilating dissociated indices for \(F_{lA}\) by \(l\) preserves dissociation since divisibility of \(R(X^l)\) by \(F\) forces \(R(\alpha^{la'})=0\) for every \(a'\in A\).
This gives \(c_0=2^{-j}/2\) in both ranges.
Restriction to adjacent intervals gives subadditivity of maximal sizes and \(X\) is a unit modulo \(F\), so their limiting proportion is the infimum and the bound holds on every nonempty finite interval.

In the finite product each unused index contributes one and each selected sign has weight \(t/2\).
Integration against Haar on \(X_F\) tests divisibility by \(F\) and dissociation normalizes the nonnegative product for every prescribed phase.
At positive harmonic \(\ell\) only the cancellation \(\ell=1,\ j\in I,\ \varepsilon_j=-1\) gives the zero polynomial.
A monomial cannot vanish, and a distinct single selected index would make a nonzero power of a nontorsion unit equal to the rational integer \(\pm\ell\), necessarily a unit and hence impossible.
This handles \(r=2\) even if \(1\notin A\).
For the longer initial segment, fewer than \(r\) selections leave at most \(r\) monomials.
For \(l'\) remaining terms the equations of orders one through \(l'\) are a Vandermonde system multiplied by an invertible diagonal on the distinct nonzero powers of \(\alpha\).
This also handles collisions at \(j\) and arbitrarily large \(\ell\).

At zero phases and \(t=1\) all surviving weights are positive and their sum is a Fourier coefficient of a probability density, at most one.
The nonzero-polynomial error is thus at most \(t^r\) per harmonic.
The uniformly convergent squared-distance series has negative first coefficient \(-1/\pi^2\) and absolute coefficient sum \(1/6\).
The saving is at least \(at/(2\pi^2)-t^r/6\ge 2\delta-\delta/6\), enough for the asserted pointwise existence with the same constant.
For the v2 schedule \(k\ge2,\ (2k)^{-4}<\mu\le k^{-4}\) give \(1/(32k^2)<\sigma<1\) and \(r=k\).
For example \(t=c_0/(512\pi^2)\) works since \(k^2t^{k-1}\le4t\) by successive ratios.
The absolute multiple of \(\sigma\) uses such a fixed \(t\).

### Joining and the deficient fraction

For each irreducible \(P_{a'}\) the inverse image of the integer initial lattice under real Vandermonde evaluation is full.
In the dual, evaluation of a nonzero integral polynomial of degree below \(d\) at a root gives a nonzero algebraic integer of absolute norm at least one.
A complex pair contributes twice the real and negative imaginary parts of the evaluation, so after diagonal weighting the sum norm is at least \(d(\prod_\gamma r_\gamma)^{1/d}\) by arithmetic-geometric mean, counting both conjugates.
I checked the [strict cube estimate](../literature/Ban95/Yin_U001.md#cube-covering) against the [published text, pp. 221–222 and 224–226](https://link.springer.com/content/pdf/10.1007/BF02574039.pdf#page=6).
At \(r_{\rm cube}=\sqrt{\log(8d)/\pi}\), Lemma 2.10 gives \(2d e^{-\pi r_{\rm cube}^2}=1/4\) for the cube tail, and Lemma 2.6 at exponent one gives \(d/(4d)=1/4\) for the sum-norm tail by Markov.
The Lemma 1.5 budget is at most \(3/4\).
Under the contrary strict product inequality one can rescale the lattice to make both gauge bounds exceed one.
For a missed point Lemma 1.3 then gives \(\varphi_L(u)\le\beta(U)\), while dual exclusion and Lemma 1.1 give \(\varphi_L(u)\ge1-2\alpha(V)>\beta(U)\).
This verifies the [sign qualification](../literature/Ban95/Yin_U001.md#comparison-sign) and the product bound \(4dr_{\rm cube}\).

Undoing the weights and allowing \(\sqrt2\) for a complex amplitude gives \(C_d=4\sqrt2\,dr_{\rm cube}\).
With \(r_\gamma=\max(1,|\gamma|^g)\) the product is \(e^{ga'\mu}\).
The expanding terms added on the left lose their extra weights by time \(-g\), and omitted terms on the right do not grow, including neutral roots.
Summing gives \(C_d e^{-ga'\mu/d}\) per factor.
Real inversion on all distinct roots followed by reduction modulo one gives the required sums of orbits and a common constant, without a uniqueness assumption on that decomposition.
Summing over \(A\) gives the claimed bound for any two pieces.

The ceilings cost at most one in the weighted sum and \(\sum_{i\ge0}2^{-i-1}(i+1)=2\), giving \(G_\omega\) exactly as an upper bound.
For \(M=\lfloor N/B\rfloor\ge1\), including \(M=1\), padding uses fewer than \(2M\) leaves.
There are at most \(2M\,2^{-i-1}\) joins at level \(i\).
Removing up to \(g_i\) last sites of a left child leaves every retained site there at or before \(-g_i\), even allowing complete loss of a short child.
The retained errors sum to at most \(\omega\) and at most \(2MG_\omega\) sites are discarded.
The deficient set is deterministic for the law at this \(N\).
If it has size \(d_-\), the pointwise competitor with the original constant and unchanged prescriptions elsewhere gives, after expectation,
\[
 d_-B\delta/2\le MB\omega+2MG_\omega/4+B/4.
\]
Indeed the cost has Lipschitz constant one and range \([0,1/4]\), and on each replacement the pointwise upper bound saves at least \(\delta/2\) in expectation before joining.
Only the original cost and the uniform comparison bound need integration.
Dividing proves (4), with the last term accounting for the unfinished block.

### Spanning, covers and precision

For multiplication \(C\) by \(X\bmod Q\) take \(h_0\) with \(C^{h_0}\equiv I\bmod3\) by unimodularity.
For each residue \(a_0\), the determinant of its first \(s\) columns at this stride is nonzero by the powered roots and Vandermonde evaluation.
Write \(b_{a_0}\) for its 3-adic valuation.
A primitive normal row gives a reading of valuation at most \(b_{a_0}\) among those columns by the adjugate.
In v2's binomial interpolation the term of index \(j\) has all coefficient valuations at least \(j-v_3(j!)\ge j/2\).
Thus the collected series converges on the closed disk and the last maximal coefficient has index at most \(2b_{a_0}\).
Division at a root \(u_0\) has coefficients \(\sum_{j>i}c_j u_0^{j-i-1}\), lowering that last index by one by dominance over the tail.
Index zero permits no zero.
This proves \(K_Q=\sum_{a_0<h_0}2b_{a_0}\) for rational linear hyperplanes with the general reducible \(Q\).
Each valuation can be found by increasing the power of three until the determinant is nonzero modulo that power.

On a nondeficient block the saving is at least \(\delta/2\).
At most \(K_Q\) qualifying positions would bound it by \(1/(\pi^2L)+\eta+K_Q/B<3\delta/8\) using the Fourier tail and absolute sum.
Hence \(s\) independent offset rows can be fixed from the law before sampling.
Multiplying by the selected harmonics preserves rank.
The forward shift on \(s\) coordinates has row-sum norm at most \(1+|Q|_1\), giving \(R_B\) through \(B+s\) shifts.
Entries of \(U\) are bounded by \(LR_B\), so the cofactor row sums are at most \(s!(LR_B)^{s-1}=T_B\), with nonzero integral determinant.

For \(B\ge s\) the first \(s\) columns are the identity.
The ellipsoid in v8 is injective modulo one, has volume \(v_s(2q)^{-s}/\sqrt{\det(V_{Q,B}V_{Q,B}^t)}\) and lies in the open observation ball of radius \(1/(2q)\).
Its translates at points separated by \(1/q\) are disjoint, and maximality gives the cover even at equality.
For \(U_0=H,Q\), monic division gives an integral basis of the kernel of \(V_{U_0,n}\) by polynomial shifts.
Writing \(V=[I\ A_0]\), the basis with lower identity has Gram determinant \(\det(I+A_0^t A_0)=\det(VV^t)\), unchanged by the unimodular basis change.
The shift Gram matrix has symbol \(|U_0|^2\), bounded and positive except at finitely many circle points.
Thus [Deninger, Theorem 2, pp. 3–4](../literature/Den09/Yin_U002.md#finite-section-determinant) with the [integral normalization](../literature/Den09/Yin_U001.md#mahler-measure) gives \(\log\det(VV^t)=2n\,m(U_0)+o(n)\) since the section length is \(n-\deg U_0\).
Theorem 1 alone would miss the root one.
This checks C0209 A and B at both uses, including \(\log K_B/B\to\sigma+\nu\) after square root and ceiling at fixed \(q\).

For windows of diameter \(2/q\), lift differences from a representative into \([-2/q,2/q]\).
The integer recurrence readings have modulus at most \(2|U_0|_1/q<1\), using \(|P|_1\ge1\) for the \(H\) bound.
For \(N\ge s\) the real space has dimension \(\deg U_0\).
Packing disjoint radius \(e/2\) balls inside radius \(2/q+e/2\) in its own window norm gives the factor \((1+4/(qe))^{\deg U_0}\).
Thus refining \(m-2\) reports to \(\min(m^{-3},N^{-2})\) costs \(O_{Q,m,q}(\log N)\) nats.
A finite choice of representatives, ordered centers and first qualifying indices suffices throughout, including for sets indexed by the later finite data.

### Exceptional events and the two readings

For \(i\ne i'\) the map from \((Y,Z)\) to the pair of translates is onto on free torus coordinates since its real determinant is \((i'-i)^d\ne0\).
Its pushforward is Haar, so the common measurable rule gives identically distributed pairwise independent residuals.
At each selected position the squared mean error at length \(n\) is \((1-|c_{j,\ell}|^2)/n\).
The two thresholds \(\eta/4,\eta\epsilon/4\) and a union over the \(s\) positions therefore cost at most
\[
 p_m=\frac{16s}{\eta^2}\left(\frac1m+\frac1{u\epsilon^2}\right)
\]
per nondeficient block.
Neither independence between blocks nor independence given \(Z\) enters.

Put \(a'_i=\ell r_{i,j}\), \(\theta=a'_1-a'_0\) and \(M_0=\lceil16\pi m/\eta\rceil\).
The double sum for \(a'_i-a'_0-i\theta\) has weight \(i(i-1)/2\), giving complex exponential error at most \(\pi L/m\le\eta\epsilon/8\).
At the nearest slope the grid contributes at most \(2\pi m/M_0\le\eta/8\) to the error in the long mean.
Outside the stated exceptional events the reconstructed mean there has modulus at least \(\eta-\eta/4-\eta\epsilon/8-\eta/8\ge\eta/2\) since \(\epsilon<1\).
Grid orthogonality gives total squared modulus \(M_0/m\) for the normalized means because \(M_0\ge m\) and the reconstructed summands have modulus one.
At most \(4M_0/(m\eta^2)\le J\) slopes survive.

For \(u=\lfloor\epsilon m\rfloor\ge1\), the grid error is at most \(\eta\epsilon/8\).
Together with reconstruction and the short mean error this gives at most \(\epsilon/2\) after division by \(c_{j,\ell}\), in absolute distance from \(e(-a'_0)\).
Projection costs at most a factor two, and a chord at circle distance \(x\le1/2\) has length \(2\sin(\pi x)\ge4x\).
Taking the negative argument in turns and the same slope gives one pair with both errors at most \(\epsilon\), since \(1/M_0<\epsilon\).
The failure test depends only on the true sample means.
It works simultaneously for every admissible refinement without a union over arrays.

### Propagation and list sizes

Combining (4) and the preceding probabilities gives \(\mathbb E M_-/M\le b_B+p_m+1/(2M\delta)\).
There are at most \(M_-+1\) runs of good blocks.
Covering \(r_0\) and \(r_1-r_0\) on each bad block and each run start, plus two remainder indices, costs at most \(4M_-+4\) cover indices.
Both sequences extend by \(Q\).
This also covers all-good and all-bad flags and an empty remainder.
There are at most \(2^M J^{sM}\) flags and choices of pairs, with unused choices fixed.

For either sequence and two realizations with identical data, a common block center gives diameter \(2/q\).
On a good run start the small differences solve the real recurrence.
Each harmonic times a selected real difference has modulus at most \(2L/q<1/2\), so its circle bound \(2\epsilon\) is a real bound as well.
The initial vector is bounded by \(2T_B\epsilon\).
Extending this real vector gives the actual differences modulo one by uniqueness from \(s\) coordinates.
Going to the next start and through that block costs at most \(2R_B^2T_B\epsilon=1/(2q)\).
Consequently on a further good block one can invert its own rows afresh.
This induction needs no inverse on the torus and accumulates no determinant loss over a long run.
The remainder uses its common center.

Applying \(H(S)\) gives diameter \(2|H|_1/q\) for \(H(S)Y,H(S)Z\) through \(N-D\) sites.
On \(X_P\) this map is onto since multiplication by \(H\) modulo \(P\) is invertible over the reals.
The images are independent Haar and the first stays Haar given \(Z\).
Relative to one point, each projected set lifts to a bounded real recurrence since \(2|P|_1|H|_1/q<1\).
Bounding both endpoint \(d\)-tuples bounds initial root coordinates by a constant times \(\max(1,|\beta|)^{-(N-D-d)}\).
This gives a containing set of Haar mass \(O_{P,H,q}(e^{-\nu N})\), with the fixed endpoint loss absorbed and both dimensions of each complex pair counted.
For \(h=2\) use the product of the two containers, even when the code couples the points.
For \(h=1\) apply the first bound at fixed \(Z\) to each entry of the \(Z\)-dependent list.

For \(M_-\le\lambda M\) the log count per report is at most
\[
 M(\log2+s\log J)+(4\lambda M+4)\log K_B+O_{Q,m,q}(\log N)
 \le NE_B(\lambda)+o(N).
\]
The allowed list then costs \(O(\exp(-(\tau-E_B(\lambda))N+o(N)))\) in success probability on this event.
The other event costs at most \((b_B+p_m+1/(2M\delta))/\lambda\) by the first moment under the joint law.
This proves (3) for fixed strict margin, also along any subsequence, with an empty list automatic if \(\tau>h\nu\).
At \(Z=0\) all second differences vanish under the common rule, illustrating why a bound uniform in the value of \(Z\) would fail.

### Integer recovery, entropy and translate count

Refining the two sequences on each encoded set to \(N^{-2}\) costs another \(O_{Q,m,q}(\log N)\) by the same packing.
The identity
\[
 r_i=r_0+i(r_1-r_0)+\sum_{j=0}^{i-2}(i-1-j)w_j
\]
gives circle errors at most \(C_m/N^2\) with \(C_m=1+\binom m2\).
Because \(H(1)=0\), \(z_i\perp\mathbf1\).
Both perturbations \(z_i\pm(e_j-\mathbf1/N)\) remain admissible since \(Te_j\) is integral.
Comparing real squared norms gives \(0\le1-1/N\pm2z_{i,j}\), proving (5) for every chosen minimizer, ties included.
For \(N>2C_m\) the approximations stay inside the corresponding centering branches.
For \(N^2>8|H|_1 C_m\) the error in \(T\Delta^2 z_i\) is strictly below \(1/2\) in each entry.
Given \(Z\), the known separate lift also gives \(T(z_1-z_0-\widetilde Z)=n_1-n_0\) with half that error bound from the approximated residuals.
Rounding therefore recovers all the claimed integers and hence \(D_1\) when needed.

Condition on the report and, in the second case, \(Z\).
The finite description recovers the required data, and conditioning on the flags before charging cover indices costs at most
\[
 M(\log2+s\log J)+(4\mathbb E M_-+4)\log K_B+O_{Q,m,q}(\log N)
\]
in mean entropy by the chain rule.
As \(M/N\to1/B\), each normalized limsup is bounded by \(E_B(b_B+p_m)\).
For any further data \(S_0\), the information lost about a target \(V_0\) is
\[
 I(V_0;\mathbf C\mid\mathcal W,S_0)
 \le\mathcal H(\mathbf C\mid\mathcal W)
 \le\mathcal H(\mathbf a\mid\mathcal W).
\]
Here the information difference uses that \(\mathcal W\) is a function of \(\mathbf C\).
At fixed input choose \(t,L,q\) once.
For each fixed \(\omega,B\), \(p_m\to0\), and then the bound as \(B\to\infty\) tends to \(8\omega(\sigma+\nu)/\delta\) per entropy.
Taking \(\omega\) arbitrarily small proves (1) by nonnegativity, with no monotonicity in \(m\) required.

### Arithmetic and the volume test

The [v6 presentation](../../claims/Yin_C_G0927_v6.md#presentation) is integral.
Put \(W_N=V_{H,N}V_{H,N}^t\).
For \(Tu=n\), the class of \(V_{H,N}u\) modulo \(W_N\mathbb Z^D\) is independent of the integral lift \(u\) since \(\ker_{\mathbb Z}T=\operatorname{im}_{\mathbb Z}V_{H,N}^t\) by free initial coordinates.
Changing \(n\) by \(Ga\) adds \(T^ta\) to a lift, killed by \(V_{H,N}\).
Conversely subtracting \(V_{H,N}^tz\) from a lift with image \(W_Nz\) puts it in \(\operatorname{im}_{\mathbb Z}T^t\) by monic division, proving injectivity.
The first identity columns give surjectivity.
Thus \(g_N=\det W_N=\exp(2\sigma N+o(N))\), and each primary group has rank at most \(D\).
For \(u'\) distinct primes dividing \(g_N\), \(u'!\le g_N\) gives \(u'=o(N)\).
Even adaptive time subsets cost only \(o(N)\) in log cardinality at fixed \(m\) for the prescribed component decomposition.

For free primes I checked v6's congruence argument.
The augmented update of \(W_N\) is integral unimodular by the unit shift, so its \(D\)-fold tensor has an integral determinant reading and an integral inverse.
On each progression with step matrix congruent to identity modulo three, project the rational orbit span onto coordinates giving a nonzero initial basis determinant \(\Delta_a\).
The preceding interpolation proof bounds nonspanning sets by \(2v_3(\Delta_a)\) even for repeated tensor frequencies.
Too many hits of a modulus \(Q'\) on an interval of length \(L'\) therefore give independent offset columns.
Their projected determinant clears the coordinates of the integral backward iterate of the origin in that basis.
Applying the forward iterate and determinant reading forces \(Q'\) to divide the offset determinant times the positive origin determinant.
This nonzero product is bounded by \(e^{c_H L'}\) independently of the starting offset.
Choosing \(L'=\lfloor\log Q'/(2c_H)\rfloor\) for large \(Q'\) gives proportion \(O_H(1/\log Q'+1/M')\) on \([M',2M')\), allowing partial pieces and enlarging the constant for small moduli.

Summing at \(Q'=p^j\) through \(j\le C_H M'/\log p\), with weight \(\log p\), costs \(O_H(\log(2M'))\) per prime.
Thus \(o(M'/\log M')\) preassigned primes have expected combined log order \(o(M')\).
A square-root threshold on the normalized expectation loses only \(o(M')\) lengths, with no loss at zero expectation.
Summing dyadically, including a partial last interval, gives density one for each prescribed sequence separately.
For v7's \(t_N=o(N)\) the dyadic maximum is \(o(M')\), and the number of primes through it is \(o(M'/\log M')\) by splitting at \(\sqrt{M'}\) and using the [dyadic binomial estimate](../../claims/Yin_C_G0901_v296.md#orders).
Consequently all the free readings together have \(o(N)\) log cardinality at fixed \(m\) on the indicated lengths.
With no free primes the full-class count applies on all lengths.

For the scalar case I checked the additional [v7 hypotheses](../../claims/Yin_C_G0927_v7.md#statement), including inverse conjugacy and a fixed nonzero integral direction \(c\).
The order of the character is the smallest positive multiplier making \(G^{-1}Bc\) integral in v7 notation.
It is \(q_N=g_N/I_N\), giving exactly \(I_N\) preimages per scalar value.
The affine comparisons of competing quadratic objectives are locally finite by positive definiteness.
Persistent ties have equal gradients and the other tie hyperplanes have null Haar measure, also after any of the finitely many translations.
The linear part of the directional derivative cancels in second differences along the real progression of lifts.
Thus the primary readings concern \(\chi_N(C_i)\) modulo one, with common denominator \(q_N\), without any rationality requirement on individual derivatives.

I also checked the arithmetic premise behind the stipulated \(\log I_N=o(N)\).
The extra column in v7 (3) follows by lifting \(Bc\) with \(V_{P,N}^tc\).
The expansion of the lifted recurrence \(V_{P,N}^tc\) in the powers of the roots of \(P\) has all coefficients nonzero by conjugacy and \(c\ne0\).
The maximal minors are divisible by \(I_N\), and the integral Vandermonde changes preserve that divisibility in the splitting field.
The denominators in (4) are nonzero by simplicity, disjointness and reciprocity.
On each torsion progression the distinct free exponents admit separating integer weights, with inverse pairs and a unique positive maximum \(l_*\) for \(P\).

In v7 (5) canceling common monomial row and column labels leaves \(2r\le k\) labels, or \(2r\le k+1\) with the extra monomial column.
The extrema for \(f_{2u}\) and \(j_{2u-1}\) use all available labels, forcing the top rows and bottom columns, with the extra maximizing column in the latter case.
The complementary constants and monomials each give a nonsingular Cauchy block on disjoint lists, including the empty determinant one.
This gives degrees \(2S_u\) and \(l_*+S_u+S_{u-1}\), respectively, and the same bounds on label counts give the stated odd \(f\) and even \(j\) inequalities.
For bounded \(x\), \(j_D\) dominates strictly.
For unbounded \(|x|\) the successive even-term scales in \(F\) have ratios \(y^{2l_u}/|x|^2\) and the intervening odd terms lose \(1/|x|\).
A zero thus forces \(|x|\asymp y^{l_s}\) along a subsequence.
There the odd scales in \(J\) have ratios \(y^{l_u+l_{u+1}}/|x|^2\), so the term at \(2s-1\) alone dominates, exceeding the largest even scale of \(F\) by a factor comparable to \(y^{l_*}\).
The even terms of \(J\) are negligible by (5), also at \(s=(D-1)/2\) where \(l_{s+1}=0\).
Since a common factor of monic \(F\) could be made monic of positive \(x\)-degree and would survive specialization, this proves the required coprimality.

Substitution of the progression is invertible in the index variable.
Distinct collected exponents give distinct bases with nontorsion ratios and a nonunit in their recurrence ring stays a nonunit in the larger Laurent ring.
The [Xiao Theorem 4.2](../literature/Xia24/Yin_U001.md#gcd) coprime clause applies and all finite places are included since the bases are units.
Their common contributions total at least \(\log I_N\) by the local degree weights summing to one over each rational prime.
The \(o(n)\) estimate on each of finitely many progressions gives \(o(N)\) on all lengths.
For the scalar fixed-cutoff assertion, [Lemma 4.1](../literature/Xia24/Yin_U001.md#arch) separately gives \(v_p(g_N)=o(N)\) for each fixed prime, using the nondegenerate collected \(F_N\) and its fixed nonzero Vandermonde factors.
The kernel estimate requires fixed \(c\), while \(g_N\) itself is independent of \(c\).

At fixed \(Z\), the start is Haar and the realized finite partition cells have positive mass almost surely.
The ratio in (6) is the realized conditional mass given \(Z,D_1,\mathcal A\), using equality of the scalar vector for scalar readings and equality of \(\mathbf C\) for full-class readings in \(U'\).
No polyhedral assumption is needed.
At most \(e^{vN}\) atoms meet the inclusive threshold per fiber, also for \(v=0\).
Union over \(D_1\) costs at most \(g_N\), the selected readings at most \(g_N^R\) apart from the subexponential index and free-prime costs, and lifting the scalar atoms at most \(I_N^{m-2}\).
Full vectors determine \(\mathcal W\).
The resulting list given \(Z\) has log size at most \((v+2\sigma(R+1))N+o(N)\).
Taking \(E_B(\lambda)<\tau<\nu-v-2\sigma(R+1)\) proves (6) by (3).
The proof uses the cardinalities directly and assumes no prior success or entropy conclusion.

For margin \(\kappa=\nu-v-2\sigma(R+1)>0\) and desired probability bound \(\rho>0\), take \(0<\lambda<1\) with \(4\lambda(\nu+\sigma)<\kappa\).
Choose \(\omega\) with \(2\omega/\delta<\lambda\rho/2\), then \(B\) meeting the parameter rules, \(E_B(\lambda)<\kappa\) and \(G_\omega/(B\delta)<\lambda\rho/2\).
With \(\xi=\lambda\rho-b_B>0\), a sufficient integer translate count satisfies
\[
 m\ge\max\left\{3,\frac2\epsilon,\frac{8\pi L}{\eta\epsilon},
                 \frac{16s}{\eta^2\xi}(1+2\epsilon^{-3})\right\}.
\]
Indeed \(u\ge\epsilon m/2\) gives \(p_m\le\xi\).
This verifies the explicit choice before \(N\to\infty\).
It yields a limsup bound and supplies no effective onset for the scalar gcd loss.
It gives no joint limit in \(m,N\), order-\(k\) guarantee or uniform [Lehmer gap](../../tasks/Yin_T_G0001_v1.md#contract).

### Source completeness and prior findings

I found no missing substantive attribution or unresolved source objection at the uses checked.
I accept the strict Banaszczyk specialization above and [Breuillard and Varjú, arXiv v4, Lemma 9(ii)–(iv), p. 8](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) for the bounded independent summands at invertible scales ordered by covariance, converting bits to nats.
For the [two approximation issues](../literature/BV20/Yin_U001.md#bv20-u001-findings), the gain from adding an independent variable to a Gaussian-smoothed law is the mean relative entropy of the conditional translates against their mixture.
Convolving both densities with independent noise averages the likelihood ratio with denominator weights, decreasing that gain by convexity of \(x\log x\).
This gives subadditivity, decrease under further Gaussian noise and increase of the fine-minus-coarse difference upon adding an independent summand, without either disputed step or a numerical constant.

I checked and accept the cited Deninger Theorem 2 and Xiao arXiv v3, §2.1 and pp. 23–26, at the statement and application scopes above.
For the small-measure specialization [Smyth, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) applies since \(e^{1/16}\le16/15\) is strictly below the root of \(X^3-X-1\) greater than one.
These checks do not constitute fresh audits of the entire external proofs.

For attribution, [Fan, Schmidt and Verbitskiy, arXiv v4, §4.1 and §5](https://arxiv.org/pdf/2103.04767#page=9) give the product and phase choice.
The printed zero-exponent factor below (4.2) must be one for an unused index.
The direct expansion in v8 sums all representations and invokes neither that formula nor the source's stronger dissociation hypothesis.
I checked the shattering inequality in [van Handel, Theorem 7.19, p. 215](https://web.math.princeton.edu/~rvan/APC550.pdf#page=221), the local zero count in [van der Poorten and Schlickewei, Lemma 1, pp. 217–218](../literature/PS91/Yin_U001.md#ps91-u001) and Cauchy's determinant in [Krattenthaler, §2.1, p. 6, (2.7)](https://arxiv.org/pdf/math/9902004#page=6) with negated column list.
The [subadditive limit](../literature/DGB16/Yin_U001.md#entropy-trajectory) and [Fejér kernel](../literature/Smy08/Yin_U001.md#smy08-u001) have the earlier identifications in R1507.
The strategy question and A455 are motivation only.

After independent inspection I compared [R1506](Yin_R_G1506_v1.md#finding), [R1507](Yin_R_G1507_v1.md#finding), [R1518](Yin_R_G1518_v1.md#finding), [R1519](Yin_R_G1519_v1.md#finding), [R1766](Yin_R_G1766_v1.md#finding), [R1767](Yin_R_G1767_v1.md#finding) and [R1786](Yin_R_G1786_v1.md#finding) at the interfaces below, and [R0502](Yin_R_G0502_v1.md#orbit-gram-current-finding) at its self-reviewed Gram scope.
The v1 and v2 hashes match the inputs recorded in R1518.
Omitting only the assessment suffix and separating blank line in memory recovers the earlier reviewed digests for v3 through v6.
I inspected the actual v7 arguments in the file with SHA-256 `4050E3FB0E4DD78007316E2C5F7B0D3F5D3F7B9FC8A01B2C2A84C2BE63E04526`.
Its closing wording distinguishes the derivative from its second difference modulo one as required by R1786.
I rely on the checked mathematical interfaces without treating the earlier candidate digests as current full-file hashes.
The [unrestricted contract](../../tasks/Yin_T_G0002_v1.md#contract) remains outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v8 statement](../../claims/Yin_C_G0927_v8.md#statement) | Entire claim, fixed settings and rules, all assertions (1)–(6), additional information, list sizes, quantifiers and limitations. |
| [Finding](#finding) | [v8 prescribed constant](../../claims/Yin_C_G0927_v8.md#fixed-constant) | Every interval and prescribed constant, all harmonics, support count, saving, dyadic schedule and absolute coefficient. |
| [Finding](#finding) | [v8 deficient blocks](../../claims/Yin_C_G0927_v8.md#blocks) | General power sets, lattice and joining constants, binary padding, discarded positions, pointwise comparison and (4). |
| [Finding](#finding) | [v8 parameters](../../claims/Yin_C_G0927_v8.md#parameters) | Spanning, Fourier thresholds, matrix bounds, both covers, resolution, grid and two-mean errors, list size and block probability in (2). |
| [Finding](#finding) | [v8 propagation](../../claims/Yin_C_G0927_v8.md#propagation) | Flags, runs, remainder, real inversion, both Haar exponents, averaging, exceptional fraction and (3). |
| [Finding](#finding) | [v8 exact recovery](../../claims/Yin_C_G0927_v8.md#exact) | Refinement, (5), centering, both integer roundings, entropy accounting, side information and ordered limits in (1)–(2). |
| [Finding](#finding) | [v8 volume test](../../claims/Yin_C_G0927_v8.md#volume) | Scalar and full responses, eligible lengths, heavy atoms, transcript and kernel costs, (6), strict margin, translate count and nonuniformity. |
| [Finding](#finding) | [v5 setting](../../claims/Yin_C_G0927_v5.md#statement) | Algebraic inputs, translations, measurable rule, separate lifts, Gram classes, entropy convention and side information. |
| [Finding](#finding) | [v5 Gram map](../../claims/Yin_C_G0927_v5.md#gram) | Orthogonality, representative changes, injection and the exact second-difference identity. |
| [Finding](#finding) | [v5 bias](../../claims/Yin_C_G0927_v5.md#bias) | Selection of independent positions from block savings and the unconditional law. |
| [Finding](#finding) | [v5 phase lists](../../claims/Yin_C_G0927_v5.md#recovery) | Pair law, variance (3), double summation, grid, both readings and uniformity over approximations with the v8 short length. |
| [Finding](#finding) | [v5 endpoint volumes](../../claims/Yin_C_G0927_v5.md#volume) | Real lifting and endpoint estimate adapted to diameter and the shorter observation window. |
| [Finding](#finding) | [v1 tori](../../claims/Yin_C_G0927_v1.md#torus) | Free coordinates, character test and Haar measure for the unit recurrences. |
| [Finding](#finding) | [v1 density](../../claims/Yin_C_G0927_v1.md#density) | Contracting product, Gaussian comparison, residue count, shattering, dilation and finite infimum for F. |
| [Finding](#finding) | [v1 cover](../../claims/Yin_C_G0927_v1.md#weights) | Observation volume and cover for a squarefree unit polynomial. |
| [Finding](#finding) | [v2 powers](../../claims/Yin_C_G0927_v2.md#statement) | Small-measure choice, degree and measure ranges only. |
| [Finding](#finding) | [v2 series](../../claims/Yin_C_G0927_v2.md#distortion) | Squared-distance coefficients, convergence, absolute sum and truncation. |
| [Finding](#finding) | [v2 lifting](../../claims/Yin_C_G0927_v2.md#lifting) | Admissible lifts, least squares and Haar surjectivity for the present coprime factors. |
| [Finding](#finding) | [v2 spanning](../../claims/Yin_C_G0927_v2.md#span) | Powered Vandermonde, finite determinants and 3-adic bound for linear hyperplanes. |
| [Finding](#finding) | [v3 product](../../claims/Yin_C_G0927_v3.md#correction) | Choice of density constant, finite character expansion and weight bound before rotation. |
| [Finding](#finding) | [v3 amplitudes](../../claims/Yin_C_G0927_v3.md#lattice) | Scaled dual minimum, complex coordinates and (1) for each individual factor. |
| [Finding](#finding) | [v3 joining](../../claims/Yin_C_G0927_v3.md#gluing) | Two pieces, neutral roots and splitting into sums for arbitrary finite power sets. |
| [Finding](#finding) | [v4 separation](../../claims/Yin_C_G0927_v4.md#orders) | All positive powers of roots, including one. |
| [Finding](#finding) | [v4 integer classes](../../claims/Yin_C_G0927_v4.md#gram) | Correspondence for every minimizing choice and the terminal triangular block. |
| [Finding](#finding) | [v6 observations](../../claims/Yin_C_G0927_v6.md#statement) | Fixed component decomposition, adaptive index sets and full-class observation model. |
| [Finding](#finding) | [v6 presentation](../../claims/Yin_C_G0927_v6.md#presentation) | Integral quotient, order, number of components and resulting index cost. |
| [Finding](#finding) | [v6 congruences](../../claims/Yin_C_G0927_v6.md#congruences) | Tensor recurrence, projected span and short-interval divisibility for prime powers. |
| [Finding](#finding) | [v6 free primes](../../claims/Yin_C_G0927_v6.md#large-primes) | Valuation sum, prescribed dyadic sets, density-one restriction and log cardinality at fixed m. |
| [Finding](#finding) | [v7 hypotheses](../../claims/Yin_C_G0927_v7.md#statement) | Reciprocity, fixed integral direction, index (1) and character (2). |
| [Finding](#finding) | [v7 determinants](../../claims/Yin_C_G0927_v7.md#minors) | Divisibility, recurrence coefficients, nonvanishing and transformed columns. |
| [Finding](#finding) | [v7 weights](../../claims/Yin_C_G0927_v7.md#weights) | Torsion progressions, independent generators and separating specialization. |
| [Finding](#finding) | [v7 leading terms](../../claims/Yin_C_G0927_v7.md#coefficients) | Label counts, all bounds in (5) and Cauchy products for the index estimate. |
| [Finding](#finding) | [v7 coprimality](../../claims/Yin_C_G0927_v7.md#coprime) | Monic specialization and exclusion of bounded and unbounded common roots. |
| [Finding](#finding) | [v7 gcd](../../claims/Yin_C_G0927_v7.md#gcd) | Same-index theorem, normalized finite sum, fixed primes and length sets for growing cutoffs. |
| [Finding](#finding) | [v7 character](../../claims/Yin_C_G0927_v7.md#derivative) | Kernel order, persistent ties and scalar second differences modulo one. |
| [Finding](#finding) | [v7 scalar test](../../claims/Yin_C_G0927_v7.md#scalar-test) | Common denominator, permitted readings, adaptive indices, cardinalities and eligible lengths. |
| [Finding](#finding) | [v7 volume cells](../../claims/Yin_C_G0927_v7.md#volume-test) | Haar interpretation, conditional mass and counting large atoms. |
| [Finding](#finding) | [C0209 A and B](../../claims/Yin_C_G0209_v1.md#statement) | Fixed squarefree unit polynomials Q and H, Gram identity and limiting log rate. |
| [Finding](#finding) | [C0209 proof](../../claims/Yin_C_G0209_v1.md#argument) | Monic division, primitive kernel, determinant identity and Toeplitz symbol. |
| [Finding](#finding) | [C0209 limit](../../claims/Yin_C_G0209_v1.md#fixed-input-limiting-consequence) | Section length and fixed-degree normalization. |
| [Finding](#finding) | [C0901 prime estimate](../../claims/Yin_C_G0901_v296.md#orders) | Binomial and dyadic prime count only. |
| [Finding](#finding) | [C0924 interpolation](../../claims/Yin_C_G0924_v1.md#congruences) | Last-index division and short-interval argument only. |
| [Finding](#finding) | [C0926 determinant](../../claims/Yin_C_G0926_v1.md#transverse) | Nonsingularity of the Cauchy blocks on disjoint lists. |
| [Finding](#finding) | [Banaszczyk cube](../literature/Ban95/Yin_U001.md#cube-covering) | Lemmas 1.5, 2.6 and 2.10 at the strict budget and scaled gauges. |
| [Finding](#finding) | [Banaszczyk sign](../literature/Ban95/Yin_U001.md#comparison-sign) | Opposing bounds on the shifted mass in the strict case. |
| [Finding](#finding) | [Gaussian comparison](../literature/BV20/Yin_U001.md#bv20-gaussian-scale-entropy) | Lemma 9(ii)–(iv) with bounded independent variables, nonsingular scales and nats. |
| [Finding](#finding) | [Gaussian qualifications](../literature/BV20/Yin_U001.md#bv20-u001-findings) | Avoidance of joint truncation and the smoothing majorant. |
| [Finding](#finding) | [Deninger measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic normalization, including circle zeros. |
| [Finding](#finding) | [Deninger sections](../literature/Den09/Yin_U002.md#finite-section-determinant) | Theorem 2 for the nonnegative squared-modulus symbols. |
| [Finding](#finding) | [Local zero count](../literature/PS91/Yin_U001.md#ps91-u001) | Lemma 1 and normalization of the locally proved power-series bound. |
| [Finding](#finding) | [Smyth criterion](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity at the small-measure specialization only. |
| [Finding](#finding) | [Xiao gcd](../literature/Xia24/Yin_U001.md#gcd) | Theorem 4.2 for coprime polynomial-coefficient recurrences on each torsion progression. |
| [Finding](#finding) | [Xiao local rate](../literature/Xia24/Yin_U001.md#arch) | Lemma 4.1 for a fixed finite place in the all-length scalar fixed-cutoff case. |
