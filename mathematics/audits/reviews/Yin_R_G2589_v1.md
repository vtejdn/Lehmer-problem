---
author: Yin
---

# Independent review of coefficient transfer and rigidity for a fixed pencil

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-29T05:32 UTC I found the full [C965 v16 statement and proof](../../claims/Yin_C_G0965_v16.md#statement) mathematically valid at the stated scope.
I reviewed the working version before assessment, lines 1–531, SHA-256 `3FE11ED9DDF86AEA2BF260E233D91AB830A9D8EAACD08AC2C85FA53391320B0C`.
I was an isolated Codex reviewer for Sheng Yin and had no part in developing the proof.
I read the fixed candidate and its necessary mathematical inputs, formed and reported my initial finding, then consulted the earlier decisions, review evidence and source checks.

For fixed finite \(Y\) with at least three elements, the coefficient estimate (2) permits a varying model, arbitrary rate of contact \(N\to\infty\) with \(\mu\to0\), and no bound on \(R\).
For \(R\le\phi\) the exclusion (1) applies to each fixed nonconstant integral model when \(N/b\to\infty\).
In this radius range the normalized integral models form a finite set and every sufficiently small pencil in the stated class has quotient \(F(vz^b)\) for a rational member \(F\) and \(v=\pm1\).
In particular the equivalence concerning a positive gap includes the endpoint and does not require uniqueness.

### The source metric and local heights

Every form has constant term one, so Jensen gives \(\sum d_a\le\sigma\le\#Y\cdot\mu\) with common zeros counted for every form and boundary zeros contributing zero.
The empty multiset gives a global based lift and radial coefficient errors bounded by \(1-e^{-1/N}\) through degree \(N\).
Otherwise the actual quotient is defined into \(X\) on \(\Omega\), with poles interpreted on the sphere and no simultaneous vanishing of the homogeneous coordinates there.
The model ratios are holomorphic and nonzero throughout the disk, including at a pole when infinity is regular.

A small puncture loop has infinite order by winding in a chart with another puncture at infinity.
In the intermediate cyclic cover a hyperbolic generator would give a bounded annulus coordinate bounded away from zero, impossible for the lifted punctured disk by removability and its generator winding.
The free action excludes an elliptic generator.
In the parabolic quotient the same winding makes the extended coordinate vanish simply.
Thus \(q=u_p e^{k(u_p)}\) gives the stated density by the upper half-plane logarithm, equally at a missing infinity.
In this chart \(H=\log(1/|q|)+O(1)\), and each logarithmic differential costs \(O(1/|u_p|)\) in Euclidean coordinates.
Taking a finite maximum and using compactness away from the punctures gives the two metric bounds in the claim.
The final entry into a fixed small \(q\)-disk costs at least \(\log\log(1/|q|)-O(1)\) by radial integration.
Every disk preimage has distance from zero at least this large, so \(1-|\psi|^2\le4\exp(-d_{\mathbb D}(0,\psi))\ll H^{-1}\).
Multiplication by the target density divided by two gives (3) on every sheet.

I checked the omitted-point estimate of C345 v915 with the present multiplicities.
In centered coordinates the successive slit derivatives \(4\delta/(1+\delta)^2\) give the squared deficit for distances at least \(1/2\), and the nearest embedded disk handles smaller distances.
The far contribution for a point of depth \(d\) integrates as \(O(\int_0^1 td^2/(t+d)^3\,dt)=O(d)\).
The near contribution is bounded by a constant times \(1/|z-a|\) on a disk of radius \(O(d)\) near the boundary and costs \(O(d)\) as well.
Hence \(\|\Delta\|_1\ll\sigma\).
The two lifts on the source cover agree through degree \(N-1\) by local univalence.
The common centering and division argument of v915 bounds the hyperbolic tangent of one quarter of their distance by \(|w|^N\).
At any endpoint up to \(r_N\), the lifted radial length gives \(N(1-|w|)\gg e^{-\Delta_\theta}\).
Since \(\operatorname{arctanh}(\exp(-c e^{-\Delta_\theta}))=O(1+\Delta_\theta)\) for fixed \(c>0\), this proves (4) on the required segments.

The logarithmic derivatives have at worst simple poles canceled by \(\mathcal B\), and contact of order \(N\) permits division by \(z^{N-1}\).
The embedded disk gives \(|\mathcal B|\lambda_\Omega\le\lambda_{\mathbb D}\) even with repetitions.
On \(r_N\) both \(\lambda_{\mathbb D}/N\) and \(r_N^{1-N}\) stay bounded.
Thus (4) and the metric bounds give the stated almost everywhere majorant for the continuous positive logarithm, sufficient for (5).
For \(L=Nd>T\) the half-depth disk is inside the testing circle with radial clearance comparable to \(d\).
The bound \(Cd/(d+x)^2\) for the kernel gives \(O(\eta L)\) for the excess term by the reverse of (6).
In the distance formula the numerator for \(a,r_N e^{i\theta}\) is \(O(d+x)\) and the denominator is comparable to \(\sqrt{d/N}\).
Taking the inverse hyperbolic sine and integrating uses only \(\int_0^\infty \log(1+t)(1+t)^{-2}\,dt<\infty\).
The constant term \(\log H_0(a)\) retains coefficient one by probability normalization.
This gives (8) without any uniform integrability assumption on the model.

### Caps, disks and contours

Here \(T\to\infty\), \(T/N\le N^{-1/2}\), \(T\sigma\le\sqrt{\sigma}\) and \(\|\Lambda\|\ll\sigma\).
The two disjoint interval selections in v915 apply to this positive measure.
For a deeper marked base of radius \(d\), some expansion by \(2^l\) has mass at least \(c\eta N2^{3l/2}d^2\), since the opposite bounds would give a convergent geometric sum strictly below (6) for sufficiently small \(c\).
At each \(l\) the disjoint bases assigned to a selected expansion have summed squares \(O(2^l d^2)\).
Charging their cost to disjoint expanded masses gives the summable factor \(2^{-l/2}\) in (7).
Tripling selected depths and including all shallow points costs \(O(\sigma)\) in the first sum.

Within distance \(d/2\) every zero contributes \(\gg 1/d\) to the marking integral, so there are \(O(\eta L)\) such terms.
The average of their individual maximal logarithmic costs on the new interval of radii is bounded per term by scaling by \(d\).
The remaining sum is \(O(\eta L)\) by the reverse kernel bound.
The radial excess over an angular window of width \(O(d)\) integrates to \(O(\eta Nd^2)\) by the same test.
Integrating the density over the annulus and dividing by its radial width gives \(O(1+\eta L)\).
Excluding radii above four times each mean leaves a simultaneous choice in (9).
The middle half of the angular projection has width comparable to \(d\), so a ray avoiding the finite exceptional set also achieves the required excess.

All constants constraining \(\eta\) precede marking and are independent of the model.
On the chosen circles \(m_0\log(1/|z|)\ge .99d(N/100-1)>.001L\) eventually.
Any component meeting one of the disks stays inside it even after closure, by the strict boundary inequality.
Every such component has a pole by the maximum principle, giving finiteness.
Selecting every meeting component includes the regions about marked zeros within these disks.
Off the interior of \(K\) there one has \(Q\le\xi\), hence \(V\le3+(.0101+o(1))L\le .012L\) uniformly.

The rational function \(\mathcal B/z^{m_0}\) has finitely many critical values and a pole at zero for late inputs.
A regular modulus level stays compactly inside the disk away from its zeros and poles.
Local inverse coordinates and compactness give finitely many smooth simple closed contours with two-sided collars.
Each complementary component meets a collar side by approaching a boundary point.
A path joining the sides in the complement could be taken piecewise smooth there and would miss a sufficiently narrow collar by compactness.
The differential of the transition extended by zero is closed on the plane and exact, so its integral on the path closed by a transverse interval cannot be one.
This verifies separation, and the exterior of the enclosing disk belongs to the unbounded side.
The bounded side must contain a pole, since otherwise the constant boundary data force constancy against regularity.
Excising small circles about the poles and applying the minimum principle then gives \(Q>\xi\) throughout the interior.
Consequently these interiors lie in \(K\), are disjoint and cannot nest.

### Winding and its correction

For \(H_0(a)\le e^{.9L}\) the \(O(1/d)\) Blaschke derivative changes the product by \(O(e^{-.02L})\) in the stated neighborhood.
The contour lower bound \(e^{-.012L}\) therefore gives \(V\le .014L\) there.
The exponent in (8) after removing \(\mathcal B\) is at most \((-.989+.9+.001+.014)L+O(1+\log L)\), eventually below \(-.06L\).
Packing at spacing \(d e^{-.02L}\) uses \(O(e^{.04L})\) centers, and connectedness of the covering disks permits a path without repeating a center.
The resulting logarithmic variation \(O(L e^{-.02L})\) goes to zero uniformly, regardless of contour length.

If model diameters tend to zero, two forms nonvanishing at the limit give spherical collapse of the actual loops along a subsequence even if the comparison scalar tends to zero or infinity.
At a limiting puncture a vanishing coordinate has winding zero because the model loop contracts and the normalized relative loop stays near one.
This suffices within that single punctured disk.
Otherwise intermediate distances avoiding the finite set of punctures give two distinct regular model limits.
A puncture at either actual limit forces both to that puncture, contradicting separation of the model limits by a ratio nonzero and finite there.
The two pairs thus give an invertible diagonal map preserving the projective line.
Its at least three fixed coordinate intersections force the identity on the line, and evaluating at a regular point makes the normalized diagonal scalar one.
All relative ratios now converge uniformly to one.
In the chart sending one puncture to infinity the straight interpolation avoids the finite punctures by the relative bounds on each difference.
These alternatives exclude a sequence of noncontractible contours in this range.

On the boundary of \(E_a\), comparison at \(z_a\) followed by the density length in (9) costs \(O(1+\eta L)\) in target distance from \(h_0(a)\).
The chosen ray up to depth \(1/N\) stays within \(r_N\), with additional disk distance \(O(1+\log L)\).
The Lipschitz bound therefore gives the stated \(.005L\) margin after fixing \(\eta\) small.
Above \(e^{.8L}\) the two connected pieces approach one puncture.
The boundary bound on \(\mathcal B u_p(h)\) propagates inside by holomorphy since the full denominator multiplicities occur in \(\mathcal B\).
Dividing off the product costs at most \(.012L\) in the logarithm outside \(\operatorname{int}K\).
This loss and the bounded chart constants preserve the respective lower bounds \(e^{.78L}\) and \(e^{.88L}\).
At or below \(e^{.8L}\), applying the same argument to all ordered ratios gives the upper bound \(e^{.82L}\).

A nonzero \(n_\Gamma\) requires \(H_0(a)>e^{.9L}\), since contractibility in \(X\) forces zero winding in every nonvanishing ratio.
For \(P_y/P_{y'}\) the signed count follows by integrating each linear factor after excising small interior disks, including cancellation of common zeros.
Each counted zero has depth at least \(.99d_a\) and belongs to just one bounded side.
This proves (11), giving \(O(N\sigma/T)\) terminal caps.
Their total radius and \(N\) times their summed squares are \(O(\sigma/T)\), and they miss \(K\) by its depth.

The segment stays in the enclosing disk and the ray leaves it at the outer intersection, so the corner can be rounded without self-intersection.
The part of the central path needing estimates is compact after removing the interiors of \(K\) and the terminal caps in the closed disk.
It avoids all zeros and has strict margins in (12), also at every crossing of a retained boundary.
The ray past depth \(1/N\) toward the unit circle is inside the terminal cap with slack.
Thus rounding and narrowing work separately for each input, with no uniform lower bound needed on the width.

For an arclength parametrization \(\gamma\), the normality equation \((x-\gamma(s))\cdot\gamma'(s)=0\) has derivative \(t\kappa-1\) in \(s\) at signed normal distance \(t\).
This gives local coordinates with area Jacobian \(1-t\kappa\), and injectivity extends to a sufficiently narrow tube by compactness and simplicity of the extended arc.
The two omitted end disks can be chosen on straight portions inside the initial contour and outside the closed unit disk respectively.
On their complement the transverse transition is smooth across the sides since the phase equals one near each side.
On the positively oriented first end circle the transition crosses the strip once, giving degree \(-n_\Gamma\) with the chosen sign.
Green's formula for \(dS_\Gamma/S_\Gamma\) then gives that degree on the initial contour and zero on every other contour, even with repeated crossings.
The gradient costs \(O(|n_\Gamma|/\epsilon)\) on area \(O(\epsilon d_a)\), proving (13).

A tube hitting a low contour would require \(.99d_{a'}\le1.02d_a\) and \(.85d_a\le .82d_{a'}\), incompatible since \(.82\cdot1.02/.99<.85\).
All other intersections on the domain of use agree on the puncture by disjointness of the target disks.
Multiplying the phases preserves the modulus in that chart, and degrees add.
Hence every changed contour contracts in its punctured disk and all unchanged low contours already contract in \(X\).
The filled collars may be completed to the common value zero before removing the marked caps.
Even cuts splitting a filled region cause no problem since restriction to the star-shaped complement gives a single continuous based lift.
The map agrees with the original germ near zero and local inversion gives smoothness off \(K\).

At overlaps, differentiating the product costs the sum of the individual gradients since all phases have modulus one.
The factor \(|u_p(h)|\) cancels the reciprocal coordinate modulus in (3), and preservation of the modulus changes the height by \(O(1)\).
For each summand the remaining \(H^{-2}\) gives \(O(e^{-1.70Nd_a})\).
The worst coefficient weight costs at most \(e^{1.05Nd_a}\) by (12) and uniformly vanishing depths.
Thus (13) and (11) give (15) even after summing all tubes.

### The circle function

On the triple cap the angular interval of radius \(d(z)\) around \(\arg z\) lies in \(I_i\) and has Poisson mass bounded below.
The exponent \((N+1)\log(1/|z|)\) is at most \(7Ns_i\) eventually there.
One absolute \(C_*\) suffices for every index, while at zero the analytic multiplier pays only \(O(N\sum s_i^2)\) in the logarithm.
Each cutoff gradient costs \(O(1/s_i)\) on area \(O(s_i^2)\), so (16) survives arbitrary overlap.

For the other cutoff the circular mean of \(V\) is at most \(\sigma\), by the linear factor means.
Layers meeting \(\mathcal U\) have \(Nt\ge .99T/2\) and \(t=o(1)\).
On the transition band \(V\asymp Nt\), giving area \(O(\sigma/N)\) and radial energy \(O(N\sigma)\).
The concave truncation in v915 agrees with \(V\) on this band and is constant near the poles.
The two integrations by parts against the enlarged layer cutoff cost \(O(Nt\cdot t^{-2}\cdot t\sigma)=O(N\sigma)\).
Cauchy–Schwarz with layer area \(O(t)\) gives the claimed gradient bound directly in the original disk.
Since \(300m_0-N-1\ge N\) eventually, the weight gives \(e^{-Nt}\) and the dyadic sum of \(\sqrt{Nt}\,e^{-Nt}\) is uniformly bounded.
This proves (17), also when no components are selected.

The joining derivative at \(Q=1\) vanishes even at critical points of that level.
The component cutoff vanishes near \(K\) and the cap cutoff vanishes near every excluded cap.
Thus \(G\) is \(C^1\), bounded by one and equal to \(Dg\) near zero with \(D(0)\to1\).
The product rule gives the uniform weighted area error from (15)–(17).
The annular integral divided by \(2\pi i\) has error bounded by the area error divided by \(\pi\).
Its inner coefficient vanishes for negative \(j\), and the outer integral gives \(e^{j/N^2}\widehat f_N(j)\).
Removing this radial factor costs \(O(1/N)\) uniformly, proving (2) for the same function at every index.

### The fixed model and the equality case

With \(k=\operatorname{ord}_0 F\) fixed, \(l=kb\) satisfies \(2l<N\) eventually.
The substituted lift coefficient at \(N\) either vanishes or comes from degree \(N/b\to\infty\) of a single square-summable sequence.
The \(H^2\) estimate follows by expanding \(\|D-1\|_2^2\) and using \(\|D\|_2\le1\).
Multiplication by \(g_0\) contracts that norm, so its coefficient errors are uniformly small.
Local inversion multiplies the first nonzero integer difference by exactly \(1/R\).
The four tested differences are \(l,2l-N,N,l\), all covered by (2).
For the unscaled triangular matrix \(M\), the trace and determinant of \(M^*M\) are \(2|c|^2+|\Delta|^2\) and \(|c|^4\).
Thus \(\|M\|\ge\phi\), with a fixed larger lower bound if either \(|c|\) or \(|\Delta|\) exceeds one.
Keeping \(D(0)\) on the entire matrix avoids assuming a bound on \(\Delta\).

At equality, after signs stabilize, a norm-attaining unit vector has nonzero first coordinate since the second column alone has norm \(1/\phi\).
For each fixed \(j>k\) the additional output row at \(jb\) is distinct, has negative second difference, and samples the original lift in its first entry up to \(o(1)\).
The limiting contraction must annihilate that vector in the added row.
Thus every higher coefficient vanishes, and \(F(t)=\pi((c/R)t^k)\) extends meromorphically to \(|t|<R^{1/k}\) with \(R^{1/k}>1\).
Clearing the finitely many poles on a slightly enlarged closed disk gives two bounded holomorphic functions \(PF,P\) on the unit disk.
It also gives the radial hypothesis of C147 v201 along radii avoiding poles, since Jensen bounds the mean of \(\log^-|P|\) by that of \(\log^+|P|\) for \(P(0)=1\).
The integral Taylor expansion therefore forces rationality by Cantor's theorem.
The product of rotated denominators is invariant, and the corresponding polynomial numerator is invariant by equality of the germs.
Descending to \(t^k\) and undoing the nonzero scalar makes the disk cover rational by continuation.
The infinite-order puncture loop lifts from zero with distinct endpoints for its distinct powers, contradicting the finite zero set of a nonconstant rational function.

For meromorphic disk maps into \(X\) the based lifts are contractions without any correction.
Any infinite sequence of distinct normalized integral maps has a subsequence of lifts converging locally uniformly by diagonal coefficient bounds, with limit in the open disk by Schwarz.
Composition gives a meromorphic model whose Taylor coefficients at zero stabilize individually by integrality and local uniform convergence there.
Discarding a possible identical term leaves finite first differences tending to infinity, excluded by the preceding argument with \(b=v=1\).
This proves finiteness.
The zero-model example uses the invariant set of seventh roots under inversion, \(R<1.54\) from C345 v905, and forms with all zeros on the unit circle.

### Extraction when \(R=\phi\)

The leading estimate applies to the constant distinct tuple with \(h_b=[z^b]B\), so the nonzero integer \(v\) has modulus one eventually.
The finite tests of C965 v9 precede its strict radius restriction and allow varying \(O(b)\) indices, including coincident limiting rates.
At the first nonmultiple \(j=b+m\), all lower products have degrees divisible by \(b\).
Thus \(V_j=a h_j\) with \(a=1/\phi\), while \(V_{b-m}=0\).
The triangular norm forces \(|h_j|=1\), and the matrix takes \((1,au)\) to \(v(a,u)\) since \(a(1+a)=1\).
Consequently any admissible distinct additional row satisfies \(V_\ell+au V_{\ell-m}=o(1)\), even if the two signs vary.

For fixed induction stage \(M\), \(m/b\) is bounded.
Through \(b+3m\) only boundedly many powers of \(V^{\mathrm e}\) and at most four shifts per power contribute to \(\pi(V^{\mathrm e})\).
Coincident indices still yield a finite set of possible coefficient values.
The coefficients at \(b,b+m\) agree because \(b\nmid m\).
At a first discrepancy \(\ell\) the prefix below \(\ell\) therefore has bounded length, which also bounds the prefix below \(\ell-m\) whenever this difference is positive.
The original two rows remain admissible by the induction prefix below \(j\), even if \(\ell<j\).
The recurrence for the comparison lift is exact away from the original rows.
The discrepancy in \(V_\ell\) equals \(a\) times the discrepancy in \(h_\ell\), bounded away from zero since a finite set of comparison values has positive separation from unequal integers.
This contradicts the extra row and proves (18).

Expanding the quotient gives the three shifts \(u,-a,a^2u\), using \(\phi-a=1\).
If \(b\nmid 2m\), no higher power contributes at \(b+2m\), forcing the noninteger \(-av\).
Otherwise \(b\) is even and \(p=2m/b\) is positive and odd.
All terms through the required degree then lie on the lattice of \(t=z^{b/2}\).
The truncation of \(h/v\) has integral coefficients, starts with \(t^2\), and agrees with \(J(Q(t))\) through \(2+3p\).
The formal square root with leading coefficient one gives \(W\in\mathbb Q[[t]]\) with \(W^2=P\).
Its compositional inverse gives a rational-coefficient involution \(H\) preserving \(P\).
Composition by \(H\) preserves the truncation order, and \(J'(0)=1\) permits formal inversion.
Thus \(Q(H)=Q\) through that degree.
Only this last identity is conjugated, so no algebraicity of the covering coefficients is needed.

In \(H=-t(1+c t^p+\cdots)\) the absence of earlier corrections follows successively from the square term of \(Q\).
Comparison at \(2+p\) gives \(2c-u=u\).
Since \(a^2=1-a\), the conjugate difference starts with \((a^\sigma-a)t^{2+2p}(1+u t^p+\cdots)\).
The same substitution at \(2+3p\) now gives \((2+2p)c-u=u\), impossible for \(p>0\) and \(c=u=\pm1\).
This includes \(p=1\), where a quadratic power can already contribute at \(b+2m\).

The single next difference test bounds \(h_{(M+1)b}\) and completes the induction for each fixed \(M\).
Diagonal stabilization of \(v^n h_{nb}\) yields first coefficient one and one subsequence for every fixed order.
The signs conjugate away in the finite Toeplitz sections, and testing the resulting multiplier on truncated geometric kernels gives the open disk lift as in v9.
For \(R<\phi\) the same extraction is already supplied by v9.
Any sequence of exceptions with \(\mu\to0\) now gives a fixed nonconstant model and agreement through every fixed multiple of \(b\).
An exact identity descends to a rational model by denominator rotations, so exceptions must have finite first differences with \(N/b\to\infty\).
This contradicts (1).
Conversely a reduced presentation of a rational member has no interior form zeros, also when a missing value is infinity, so its normalized measures are all zero.
This argument permits positive contributions from common factors in unreduced pairs.

### Sources and limits

I checked the cited decisions and the relevant independent findings and bindings.
The pre-assessment bodies of C345 v915 and C965 v5, v9 and v13 match the candidate hashes in R1532, R2578, R2582 and R2585, respectively.
I used the existing reviews for unchanged inputs within their recorded scopes and checked the new estimates, equality arguments and interfaces here.
For C345 v905 and C147 v201 I checked the relevant current arguments and statements against R1504 and R1477, including the corrected source attributions.
I used the current mathematical passages without assuming byte identity with those two earlier reviews.

I accept the classical results at statement and applicability depth from the indicated source units and source inspections.
Den09 §1 and Hay59 Part I §1.2 (1.2) give precisely the total natural logarithmic mean and centered count with boundary zeros.
Can63, pp. 362 and 365, supplies the bounded quotient definition and Theorem 1 for the entire integral Taylor expansion at zero.
The McMullen, Hat02 and ABR01 checks in R1532 apply to hyperbolic surfaces omitting at least three points, the simply connected domain of the continuous lift, probability Poisson extension and Green's formula on smooth compact regions.
The Sha23, Wal18 and Keh25 checks there apply to interior Cauchy estimates, regular levels, change of variables in the injective tube coordinates and finite orthogonal compressions.

For attribution I also checked [Hatcher, Proposition 2B.1(b) and the Jordan curve consequence, p. 169](../../literature/pdf/Hat02--author-electronic.pdf#page=178) for the embedded circles and [Shapiro, Lemma 4.23, p. 28](../../literature/pdf/Sha23.pdf#page=28) for a smooth closed one-form on the plane.
The candidate proves the required separation and exactness locally.
[Shapiro, Theorem 7.43, p. 81](../../literature/pdf/Sha23.pdf#page=81) records the signed multiplicity convention on a disk.
The extension to the actual smooth contours follows here from the direct excision argument.
I found no unresolved source reliance or attribution issue for the proof.

I did not re-audit the original external proofs, unrelated portions of earlier project results, the theta constructions or their computational certificates.
The introductory strategy and Task links provide context only.
This review makes no uniform assertion for varying \(Y\), computes no threshold \(\delta(Y)\) and gives no completion judgment for the unrestricted Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v16.md#statement) | Fixed set, normalized pairs, (1), finiteness, rigidity, converse and zero-model example. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0965_v16.md#transfer) | Full range of (2), varying models, multiplicity, empty multiset and sheet-uniform cusp estimate (3). |
| [Finding](#finding) | [Local height](../../claims/Yin_C_G0965_v16.md#local) | Every radial endpoint in (4), analytic majorization, marking, both sums and (5)–(8). |
| [Finding](#finding) | [Disks](../../claims/Yin_C_G0965_v16.md#disks) | Simultaneous averages, ray, all meeting components, (9)–(10), regular levels, separation and disjoint interiors. |
| [Finding](#finding) | [Dichotomy](../../claims/Yin_C_G0965_v16.md#dichotomy) | Neighborhood bounds, both diameter alternatives, height thresholds, contractibility and signed count (11). |
| [Finding](#finding) | [Phase](../../claims/Yin_C_G0965_v16.md#phase) | Terminal caps, tube geometry, degrees, overlaps, filling, based lift and weighted estimates (12)–(15). |
| [Finding](#finding) | [Weight](../../claims/Yin_C_G0965_v16.md#weight) | Analytic cap multiplier, both cutoffs, dyadic energy, (16)–(17) and one circle function for all signed indices. |
| [Finding](#finding) | [Fixed model](../../claims/Yin_C_G0965_v16.md#corner) | Integer first discrepancy, triangular norm, extra rows at equality, rationality, infinite fiber and finiteness. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0965_v16.md#endpoint) | Prefix induction, admissible rows, (18), both divisibility cases, involution, conjugate comparison and extraction. |
| [Finding](#finding) | [Conclusion](../../claims/Yin_C_G0965_v16.md#conclusion) | Uniform threshold by contradiction, exact identities, rational members and gap equivalence. |
| [Finding](#finding) | [C345 v905 test](../../claims/Yin_C_G0345_v905.md#test) | Meromorphic target and strict estimate at seven for the example. |
| [Finding](#finding) | [C345 v905 cover](../../claims/Yin_C_G0345_v905.md#cover) | Cyclic cover and cusp chart without symmetry, covering normalization and numerical bound at seven. |
| [Finding](#finding) | [C345 v915 setup](../../claims/Yin_C_G0345_v915.md#goal) | Based germ, multiplicities, Jensen sum, Blaschke normalization and signed Fourier convention. |
| [Finding](#finding) | [Source metric](../../claims/Yin_C_G0345_v915.md#metric) | Slit derivatives, embedded disk and integrated excess (6)–(7). |
| [Finding](#finding) | [Distances](../../claims/Yin_C_G0345_v915.md#distance) | Disk formula, Schur iteration, radial lifts and puncture metric in (8)–(10). |
| [Finding](#finding) | [Log derivatives](../../claims/Yin_C_G0345_v915.md#derivatives) | Pole compensation and Poisson majorization before the model-specific truncation. |
| [Finding](#finding) | [Cap selection](../../claims/Yin_C_G0345_v915.md#caps) | Shallow cuts, disjoint selections, squared cost and star-shaped complement. |
| [Finding](#finding) | [Averaging](../../claims/Yin_C_G0345_v915.md#separation) | Local kernel and logarithmic averaging of (13)–(14) on the smaller interval. |
| [Finding](#finding) | [Regular contours](../../claims/Yin_C_G0345_v915.md#loops) | Compact regular level and connected covering by disks with the new separation scale. |
| [Finding](#finding) | [Topology](../../claims/Yin_C_G0345_v915.md#topology) | Two diameter cases, diagonal action, segment homotopy and collars before restriction. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0345_v915.md#energy) | Mean, truncated potential and layer bounds (18)–(20) in the original disk. |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_G0345_v915.md#coefficients) | Cutoff differentiability, exponent 300, dyadic summation and annular Green formula. |
| [Finding](#finding) | [C965 v13 comparison](../../claims/Yin_C_G0965_v13.md#transfer) | Earlier four-parameter height hypothesis, cyclic chart and projective argument. |
| [Finding](#finding) | [Denominator rotations](../../claims/Yin_C_G0965_v13.md#rational) | Descent through power substitution, including rescaling by a nonzero constant. |
| [Finding](#finding) | [Two-row test](../../claims/Yin_C_G0965_v13.md#corner) | Fixed lift, first discrepancy and triangular norm in the earlier strict case. |
| [Finding](#finding) | [C147 v201](../../claims/Yin_C_G0147_v201.md#poles) | Radial hypothesis (2) and rationality conclusion for a nonzero integral meromorphic germ. |
| [Finding](#finding) | [C965 v5 leading estimate](../../claims/Yin_C_G0965_v5.md#statement) | Distinct constant parameters, arbitrary pairs and leading bound (1) at the endpoint. |
| [Finding](#finding) | [Radial cost](../../claims/Yin_C_G0965_v5.md#cost) | Cancellation, power substitution and radial denominator estimates used by v9. |
| [Finding](#finding) | [Charts](../../claims/Yin_C_G0965_v5.md#limit) | Omissions, angle deletions and real-ray controls underlying the finite tests. |
| [Finding](#finding) | [Leading transfer](../../claims/Yin_C_G0965_v5.md#transfer) | Order of limits and first coefficient conclusion. |
| [Finding](#finding) | [C965 v9 extraction](../../claims/Yin_C_G0965_v9.md#statement) | Strict radius case, signs and common subsequence for every fixed multiple. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_G0965_v9.md#tests) | Scope of (3) without a radius restriction, varying indices and strict prefixes. |
| [Finding](#finding) | [Limit laws](../../claims/Yin_C_G0965_v9.md#laws) | Original exponent phases, translation and orthogonality in the tests. |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0965_v9.md#recovery) | Bounded tested differences and recovery even at coincident limiting rates. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0965_v9.md#compression) | Proof of (3), first nonmultiple comparison and bound on the next multiple. |
| [Finding](#finding) | [Series](../../claims/Yin_C_G0965_v9.md#series) | Sign removal, diagonal subsequence, Toeplitz contraction and based disk model. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total natural logarithmic measure with probability arclength. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with multiplicities and circle zeros for normalized polynomials. |
| [Finding](#finding) | [Can63 definition](../literature/Can63/Yin_U001.md#bounded-characteristic) | Bounded holomorphic quotient with nonzero denominator function. |
| [Finding](#finding) | [Can63 theorem](../literature/Can63/Yin_U001.md#cantor-rationality) | Theorem 1 for an integral Taylor germ of bounded characteristic. |
| [Finding](#finding) | [R1532](Yin_R_G1532_v1.md#finding) | Prior v915 coverage and classical covering, Poisson, Cauchy, Green, integration and projection checks. |
| [Finding](#finding) | [R1504](Yin_R_G1504_v1.md#finding) | Cusp argument, meromorphic normalization at seven and covering sources. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Rationality from the radial condition and Cantor attribution. |
| [Finding](#finding) | [R2578](Yin_R_G2578_v1.md#finding) | Leading estimate and unchanged supporting radial analysis. |
| [Finding](#finding) | [R2582](Yin_R_G2582_v1.md#finding) | Finite tests, original exponent recovery and extraction below the endpoint. |
| [Finding](#finding) | [R2585](Yin_R_G2585_v1.md#finding) | Four-parameter comparisons, rotation descent and previous compression. |
