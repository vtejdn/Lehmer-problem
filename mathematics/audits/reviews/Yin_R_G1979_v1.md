---
author: Yin
---

# Independent review of isolated poles and sampling on a single grid

<a id="finding"></a>
## Finding on C147 v222

At 2026-12-15T21:22 UTC I found [all three assertions](../../claims/Yin_C_G0147_v222.md#statement), their proofs and the examples supported at the stated scopes.
In particular II allows arbitrary rotations and \(o(W)\) omissions on both samples.
The primitive conclusion in III uses an unrotated orbit, no omissions and bounded \(A_n\).
The estimate on a single complete grid in III needs no hypothesis on degrees of powers.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development notes or author defenses.
The assignment identified the pending v221 review and the selection of C917 v229 after R1975.
It supplied no prior verdict on v222.
Before inspecting v222 I verified the working file of 29,238 bytes with SHA-256 `93F9B93EF71491C1C47CD60011DB33C69D9849805860E7820FDEFA2DF6C7403C`.
This finding covers that text through the scope paragraph, before any assessment append.
I read the applicable rules and Task scope, then the candidate, mathematical inputs and source evidence.
I formed my first findings, including the needed estimates in v221, before consulting the dependency assessments, review findings and bindings.
I then compared those records with the uses below and checked supplementary source locators.
I found no local `mathematics/erratum.md` or applicable outstanding objection.

### The short presentations and the marked factor

The circle conjugate gives a common zero of \(P\) and its reversal.
Irreducibility and the exclusion of \(1\) give the positive reciprocal sign and \(P(0)=1\).
Kronecker gives \(m(P)>0\).
Every root is simple and nontorsion, and none is a zero of the shifted \(Q\).
The monomial shift preserves circle moduli and absolute residues, while the complex disk comparison uses the shifted numerator.

I checked the forward pair estimate of v199 for nonzero integral pairs, including nonprimitive ones.
Reflection and the circle logarithm series give the disk majorants from the common Poisson extension.
Orthogonality on increasing radii gives combined squared coefficient sum at most two.
The first surviving integer coefficient gives separation \(e^{-H}\).
With the digit range \(M\) and mesh \(q\) of v199, the second and fourth moment estimates give a rounding entropy at most \(\log M+O_q(1)\) per central coordinate and a cost proportional to the squared weights elsewhere.
The sumset growth bound and the intermediate band keep these contributions below the input entropy, first choosing the digit range and then the band energy.
For a collision the mesh costs at most a quarter of the separation and restoring the discarded coefficients costs less than half.
This forces an exact relation with both members nonzero and lengths independent of degree.

In the cross-product each connected component gives a separate identity with both sides nonempty.
Successive left endpoints in it differ by at most \(D\), so translation gives span \(O(D)\).
The stabilized exact relations on the finite lists form a saturated lattice.
Its generators vanish simultaneously on a tail, and basis representatives in the free quotient preserve the exponent bound.
Each fixed finite support then specializes without collisions eventually, including that of a removed Laurent gcd.
A common geometric factor would give a rational one by multiplying its distinct normalized conjugates.
These arguments also apply to simultaneous lists with negative exponents.

For (6) only a fixed auxiliary polynomial at a time is needed.
In rank at least two each component of the proper intersection has dimension at most \(s-2\) over \(\overline{\mathbb Q}\).
With all twists one, BMZ07 gives a nonzero character from a finite set over these components.
Infinite order of \(\xi\) forces \(b\cdot u=0\), excluded eventually by (5).
Rank one uses disjoint zero sets, and a pole excludes rank zero.
Consequently \(U,V/G\) are nonzero at late marked points, since the surviving pole is simple.
Reversal preserves irreducibility and vanishes on the same marked points.
The associate unit has scalar of modulus one by double reversal, and a local square root of the unit makes \(G\) real on the torus.

### Transversality, disks and the counting bound

Over a fixed field \(K\) of coefficients the shifted specialization of \(G\) has degree at least \([K(\xi):K]\ge d/[K:\mathbb Q]\).
Thus the width of its support along \(v\) is positive.
If \(G\) divided \(D_vG\), additivity of coordinate widths would make the multiplier a monomial, and inclusion of the finite supports would force zero shift.
A scalar is impossible because the directional weights differ.
In the decomposition over \(\overline{\mathbb Q}\) some \(H_j\) is therefore not divisible by \(G\).
At the algebraic marked points its eventual nonvanishing and independence of the scalars give \(D_vG(y)\ne0\), even for a nonalgebraic \(v\).

One fixed late point suffices.
At this zero the phase derivative contributes nothing, and the real angular derivative along \(v\) is nonzero.
Continuity preserves the signed crossing, derivative bound and nonvanishing of both cofactors on nearby short segments.
For each fixed nonconstant character the arclength average vanishes eventually by (5).
Unit mass and concentration of the finite product kernels give uniform approximation for continuous tests, hence a positive proportion of starting angles in the open set.
For direction \(u/d\) the resulting zeros are within \(\tau/d\) of those starts.
Each zero accounts for at most \(O(1/d)\) arclength, so there are \(\gg d\) distinct poles with \(|V_u'|\gg d\) and \(|U_u|\gg1\).

Exponents of either sign of size \(O(d)\) give the asserted derivative bounds on the annulus.
The quadratic error \(O(d^2|z-\xi|^2)\) is dominated by the linear term in a sufficiently small disk, and the numerator varies by \(O(d|z-\xi|)\).
Every other root of \(P\) would also force a denominator zero.
Shrinking the radii by three separates the closed disks, and taking the punctured limit gives the residue bounds.
All constants can be fixed along the extracted subsequence, contradicting successive failures with \(c=1/j,\ C=j\), also for bounded degrees.

The one-sided arcs fit inside these disks.
Deleting the first \(k_i\) terms is worst for the decreasing harmonic lower bounds.
The half-open endpoint convention gives at least \(J\) points, and the logarithmic lower bound remains valid when \(k_i\ge J\).
Concavity gives the combined logarithm \(\log((J+1)/(1+k/L))\) with prefactor \(cL/(2\pi d)\).
Since \(cd\le L\le d\), the logarithm is at least \(\log(n/(d+k))-O_{A,B}(1)\), with nonnegativity of the mean covering the bounded range.
A retained pole gives infinite mean.
For fixed \(P\), avoiding angular distance \(1/(dn)\) costs at most \(1/\pi\) of all rotations in total.
For \(Q=1\) summation on both sides of each simple pole then gives the matching logarithmic order.

### Removing the large exponents in the auxiliary denominator

For II a failure of divergence gives a subsequence of bounded retained means.
The reduced numerator of \(P/Q\) has primitive monic representative \(P\).
In v154 a common nontorsion zero after specialization gives a bounded relation as above.
Restricting both original forms lowers rank with finite branching until the specialized common factors away from zero are cyclotomic.
This gives a short multiple of \(P\) including the actual common multiplicities.
In v126 the nonzero bordered minors test membership in the span of the torsion rows.
Minimal signed blocks describe their torsion zeros by boundedly many translated root groups.
For normalized ratio order \(r\), the relative cyclotomic degrees \(p\) for \(p^2\mid r\) and \(p-1\) for \(p\Vert r\) respectively exclude repeated prime factors of \(r\) and force every residue class to occur in the squarefree case.
This includes \(p=2\) and repeated root values.
Euler derivatives and the Vandermonde bound recover the multiplicity layers.
Inclusion–exclusion gives a bounded signed binomial count for the full torsion divisor.
Each log modulus has the same finite absolute integral by rotation and power invariance.
This verifies the implication to bounded \(J(P)\) in v199.
Also \(J(Q)\le H+J(P)-m(P)\).

For \(P/1\), compression and Laurent cancellation at scale \(d\) leave a denominator with only torsion zeros away from zero.
Any nontorsion zero would have to cancel after specialization, contrary to the intersection argument.
The common shift and division by its constant coefficient give the integral completion in C917 v227 with both lengths bounded.
For \(Q/1\) at positive width the same exclusion applies at scale \(l\).
On any noncyclotomic rational irreducible Laurent factor a realized minimal-block pattern needs two independent differences.
Otherwise all blocks vanish along a torsion translate in one primitive direction, forcing a cyclotomic factor by rational conjugacy.
Evertse gives finitely many ratio patterns.
For specialized width \(w\), a gcd comparable to \(w\) for two independent differences would fix a reduced pair of integers on a subsequence and violate (5).
Thus the torsion roots count \(o(w)\) even with multiplicity by the Vandermonde bound, hence eventually none for bounded positive \(w\).
Such a factor would have a nontorsion zero, a contradiction.

The least exponents coincide because \(Q(0)\ne0\).
After normalization the binomials occur in complete groups for the same cyclotomic polynomial, including after exponent reversal.
Dividing out each factor with \(j/W\) tending to a positive limit costs only \(O(1)\) terms of the geometric inverse at degree \(O(W)\).
There are boundedly many such divisions.
Removing complete groups preserves final integrality, and the remaining degree is \(o(W)\).
For \(l=0\) the bound on \(J(Q)\) bounds its constant modulus and no multiplier is needed.
Thus (8) holds with the strict width margin, and \(P\nmid B_0 C\) since all auxiliary factors are cyclotomic.

### Conditioned samples and the singular integral

Diagonal selection stabilizes both the divisibility and scaled difference tests in (9).
Addition uses the lcm of two denominators dividing \(n\), and \(d=o(n)\) gives uniqueness of the rational part.
At least one class is nonzero at \(\xi\).
Relative to its least exponent the rational offsets are nonnegative.
For the fixed \(t\mid n\), (8) gives \(a\le(1-\delta)\varphi(t)\) in the limit since \(\varphi(n)/n\le\varphi(t)/t\).
Thus the integer \(a\) is strictly below \(\varphi(t)\).
The complete grid has only \(a=0\).
After adjoining the slow offsets to the exponent lists, (10) gives a nonzero coefficient at the marked point.
The simple zero of \(A=PB_0\) and (6) give the real regular factor there even if other factors divide \(\mathcal B\).

Reduction of units modulo \(n\) onto units modulo \(t\) is surjective by lifting at each prime power and combining the lifts.
Each primitive phase therefore has proportion \(1/\varphi(t)\), including \(t=1\).
At frequency \(k\) the unconditioned primitive mean is \(\mu_{\rm M}(q)/\varphi(q)\), \(q=n/\gcd(n,k)\), by uniformity of the powers and inversion of the complete root sum.
It tends to zero as \(q\to\infty\).
The finite shifts by \(j n/t\) in the condition preserve divergence of the orders.
Bounded order on a subsequence for an outside term would fix a bounded rational \(k/n\) after extraction and put the term in the chosen class.
Nonzero slow frequencies have magnitude \(o(n)\) and hence diverging orders.
For complete grids the strict width margin excludes every nonzero multiple of \(n\), and separation excludes zero for outside terms.
Rotation changes only the phases, leaving the indicated limit \((\chi\eta)^a\) in the chosen class.

The integrands in the finite averages of (12) are uniformly bounded for each fixed test, so omissions cost \(o(1)\) after conditioning.
No smallness of the omitted quotient values is assumed.
For (13) the retained mean in any one condition is bounded by \(\varphi(t)\) times the original bound, and \(D_0\) has bounded coefficient length.
A zero of \(B_0\) causes no division since \(U=A D_0 Q/P\) there and a retained pole is excluded.
Uniform approximation extends (13) to continuous tests.
The nonzero polynomial at \(y\) has degree less than the number of distinct \(\chi\eta\), so some \(B_\eta(y)\ne0\).
The cutoff test has \(\|\mathcal A L\|_\infty\le1\) and bounds the integral on every compact set avoiding the zeros by the same \(C_3\).
On a smaller rectangle strict monotonicity gives a continuous zero graph with a common positive interval on one side.
The integrand is bounded below there by a positive constant divided by the distance in that coordinate.
Tonelli on the truncated strips gives logarithmic divergence, with the direct interval calculation in dimension one.
This proves II without any restriction on prime factors.
At width \(n\), \(X^n-1\) vanishes on the complete unrotated grid and has modulus at most two on the circle, verifying the stated boundary example.

### Transfer from the actual samples in III

I independently checked the following estimates of v221 with \(b=1\).
In the padded pencil determinant the top term takes the linear part in all \(2D\) rows.
Reduction modulo the monic \(X^{D-d}P\) gives multiplication by \(Q\), with determinant of modulus \(|Q(0)|^{D-d}R=e^{L_1}\) even when \(l<D\).
The reversed resultant therefore has nonzero center value and Jensen gives (9).
Outside finitely many phases the pencil has full degree, nonzero constant coefficient and no common zero with its reversal.
After removing the larger circle modulus, the remaining log modulus has mean zero and absolute integral at most \(2\log 2\).
This justifies both integration orders.

Dividing the reflected product by \(\exp(2D\,m(K))\) leaves diagonal \(1-\rho_i^2\) and mixed terms bounded by \(|1-w_i\bar w_j|\) by the disk inequality.
Damping the ordered off-diagonal factors costs \(D(D-1)/(2n)\).
The damped log product is \(-E_K(r)\), with diagonal correction \(\sum_i\log F_i\) for \(F_i=(1-\rho_i^2)/(1-r\rho_i^2)\le1\).
This yields \(\int E_K(r)\le B_1\).
The full grid factor for each root is at least \(1-\rho_i^n\ge F_i/8\), since \(F_i\le\min(1,4n(1-\rho_i))\).
For a subset the full actual-to-damped ratio is at least \(F_i/16\) and each omitted ratio costs at most \(1/(2n)\) in logarithm.
The retained damped correlation is bounded by \(\sqrt{E_K(r)E_S}\).
Keeping the positive energy in the lower bound gives \(E_K(r)-\sqrt{E_K(r)E_S}\ge-E_S/4\).
The upper bound uses the averaged energy and the pointwise ratio bound.

For \(k\) omissions, the singleton upper bound at order \(D\) costs at most \(H+1/2+\sqrt{\log(2D)(2DH+D/2)}\) per point.
For \(P\) alone the ordered off-diagonal distances give the absolute discriminant, at least one.
At radius \(e^{-1/d}\) the reflected energy is \(O_M(d\log(2d))\), hence the smoothed logarithm differs from \(m(P)\) by \(O_M(\sqrt d\log(2d))\) by Cauchy–Schwarz.
Damping adds at most \(1/2\) to the pointwise upper bound for \(\log|P|\), and the complete smoothed sum is at most \(nm(P)+d\log2\).
Thus the omitted denominator values need no lower bound, even if they vanish.
Subtracting the singleton costs from the full lower bound and using \(\log(1+x)\le x\) on the retained sample gives
\[
 (1-2D/n-k/n)H\ll_{M,C_2,V}1+\sqrt H
\]
for a bounded retained mean \(V\), since \((k/n)\sqrt D\log(2D)\le C_2\).
For \(D\to\infty\) the coefficient stays positive uniformly by the margin \(\varepsilon\).
For bounded \(D\) it tends to one by \(k=o(n)\).
This bounds the actual pair in both cases.
The finite-degree replacement by \(Q=1\) allowed for the different conclusion of v221 would not suffice here.

For the primitive orbit the damped sample product and \(\log\Delta_S=W(\log n-A_n)\) give \(E_S\le W(\log 2+1/2+A_n)\).
Imposing \(\Phi_n=0\) on the cokernel of multiplication by \(Q\) modulo the monic \(P\) gives the common ideal quotient of order \(N_n\mid R\).
The finite contribution to \(Wh_n\) is \(-\log N_n\), covered by \(L_1\ge\log R\) in the lower estimate even if the second coordinate vanishes.
The nonzero integral resultants on the complementary primitive orbits have nonnegative logarithms.
Consequently \(h_n\) is bounded above by \((nm(P)+d\log 2)/W+V\), uniformly since \(\log(n/W)\le A_n/\log 2\).
In (6) of v221 the normalized lower estimate has bounded additive losses and coefficient \(1-2D/W\ge\varepsilon/(2+\varepsilon)\) eventually.
Hence \(H\) is bounded here too.
Part II now contradicts bounded means on either subsequence.
Unbounded admissible \(n/d\) at fixed budget would give just such a sequence, and a budget increase by one handles an unattained infimum.

### Linear lengths and scope for Lehmer's problem

I checked the C917 v229 seed hypotheses, in particular the coprime pair \(F,F^*\) for \(F=X^2-X-1\).
For either sign the strict disk comparison before the endpoint and persistence in small exterior disks leave at most one exterior root.
The sign change near \(\theta>1\) supplies it and gives convergence.
The inverse pair stays in one monic factor by the unit constant terms, and Kronecker accounts for all other factors.
If two terms of a minimal torsion block come from the same interval, the ratio bound and the nonzero exponent difference of size at most \(\deg F\) bound the torsion order.
Otherwise the pairs give powers equal to signs, and two different offsets bound the order by \(4\deg F\).
A common offset must be zero and would force proportionality.
The derivative in (6) of v229 is bounded below in modulus by a positive multiple of \(N\) on the circle zeros for large \(N\).
Thus \(W_N\) ranges over a finite list and \(d=N+O_F(1)\).
The unique exterior conjugate also forces degree preservation under positive powers.

For each fixed \(k\), coprimality makes the difference of powers nonzero and its bounded degree eventually excludes divisibility by \(P_N\).
At \(z^{kN}=1\) the first power can be written \((z^NF(z))^k\).
Factoring the difference gives the displayed bounded quotient even at a zero of \(W_N\), since \(P_N\) has no torsion zero.
This realizes \(n/d\to k\) with a budget depending on the construction and \(m(P_N)\to\log\theta>0\).

The argument uses the entire integral pair, including the identity \(PB_0=A\), the actual evaluations and the full resultant.
It claims no recovery of coefficients from a scalar mean in the deficient-rank observation model.
For fixed \(M,\varepsilon\) and no omissions the excluded complete-grid mechanism would give some finite \(V\) and admissible choices with mean at most \(V\) for arbitrarily large \(n/d\).
Its negation bounds \(n/d\) for every such \(V\), uniformly over all permitted numerators and rotations.
For a proposed uniform selection on a given family, failure means that for every finite budget some input admits no permitted choice within it.
Divergence of the mean modulus on these long grids alone does not establish that failure for the mean of \(\log(1+|Q/P|)\) in v221 or for grids of bounded relative length.
Neither a uniform gap for positive total logarithmic Mahler measures of all integer polynomials nor a sequence of such measures tending to zero follows.
This is an independent mathematical review without proof-assistant verification, adoption or Task completion.

### Source completeness and prior evidence

I found the source evidence adequate at the uses below.
I checked the published BMZ07 Theorem 4.1 on pp. 20–21, including the algebraic field of definition, and Hun74 III.2.25 on p. 131 for pairwise comaximal prime-power ideals in the unital ring of integers.
I checked Hun74 III.6.14 for polynomial factorization and EW99 Corollary B.4 and Example B.5(4) for uniform density on a torus of fixed finite dimension.
The finite product calculation in C934 v7 applies to complex continuous tests by uniform continuity.
The Ramanujan calculation is local, with TH11 used for identification via C934 v17 and R1957.
Mann's attribution is through Evertse on p. 3, with a local proof of the rational order bound.
Tao11 Theorem 1.7.15 supplies both orders on nonnegative parts despite the repeated order in the preliminary Theorem 1.7.21(iii).
I reused the other source inspections at statement and applicability depth and did not re-audit the external proofs.

The pre-assessment texts of v221 and C917 v227 and v229 match the digests in R1977, R1969 and R1975 respectively.
The v221 decision appeared after my direct check of its estimates.
For v217 removing only the repeated simple-pole qualification in the opening sentence of the pre-assessment text in memory recovers the digest in R1962.
The current full v199 matches the digest in R1938.
I checked its pair argument and criterion directly and used R1473 for its reasoning without assuming byte identity with that earlier candidate.
The prior reviews below concern only the specified inputs and comparisons.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C147 v222 statement](../../claims/Yin_C_G0147_v222.md#statement) | All hypotheses, normalization, Laurent shift, poles and conclusions I–III. |
| [Finding](#finding) | [Linear width](../../claims/Yin_C_G0147_v222.md#poles) | Uniform count, isolation, two-sided disk and residue estimates, arbitrary omissions and logarithmic order. |
| [Finding](#finding) | [Sample size margin](../../claims/Yin_C_G0147_v222.md#wide) | Both rotated samples, variable numerator, strict width margin, vanishing fraction omitted and endpoint example. |
| [Finding](#finding) | [Measure bound](../../claims/Yin_C_G0147_v222.md#chosen) | Both cases of III, deletion budgets, prime weights, uniform linear bound and infimum. |
| [Finding](#finding) | [Geometric factor](../../claims/Yin_C_G0147_v222.md#laurent) | Short presentations, simultaneous slots, (4)–(6), cancellation, simple zeros and real phase. |
| [Finding](#finding) | [Transverse derivative](../../claims/Yin_C_G0147_v222.md#direction) | Field degree, widths, algebraic points, limiting direction, open crossing, Haar limit and count. |
| [Finding](#finding) | [Complex disks](../../claims/Yin_C_G0147_v222.md#disks) | Annulus bounds, Taylor errors, separation, residue limit and subsequence uniformity. |
| [Finding](#finding) | [Arc sums](../../claims/Yin_C_G0147_v222.md#harmonic) | Endpoints, worst deletions, logarithmic bound (2) and rotations attaining its order. |
| [Finding](#finding) | [Short products](../../claims/Yin_C_G0147_v222.md#completion) | Both estimates for positive log integrals, (7), torsion count, normalization and division of large binomials. |
| [Finding](#finding) | [Exponent classes](../../claims/Yin_C_G0147_v222.md#classes) | Identity (8), stabilization, rational offsets, lcm, (9)–(11) and the marked regular zero. |
| [Finding](#finding) | [Conditional averages](../../claims/Yin_C_G0147_v222.md#projection) | Lifted units, rotations, omissions, all character limits, (12)–(13), phase selection and divergence on compact strips. |
| [Finding](#finding) | [Sample to pair height](../../claims/Yin_C_G0147_v222.md#sample) | Complete and primitive transfers, bounded and growing degrees, contradiction and uniform bound. |
| [Finding](#finding) | [Linear examples](../../claims/Yin_C_G0147_v222.md#limits) | Seed, numerator, difference of powers, torsion values, degree, budget and positive limiting measure. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v222.md#origin) | Source roles, comparisons, full arithmetic observation and remaining witness question. |
| [Finding](#finding) | [C917 v227 inputs](../../claims/Yin_C_G0917_v227.md#statement) | Mixed irreducible units, reciprocal sign, constant term and positive total measure. |
| [Finding](#finding) | [C147 v199 pair](../../claims/Yin_C_G0147_v199.md#height) | Integral (1) and forward (2) for arbitrary nonzero integral pairs in either order. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Disk majorants, energy and first surviving integer coefficient. |
| [Finding](#finding) | [Digit estimates](../../claims/Yin_C_G0147_v199.md#entropy) | Both moment and rounding costs and order of choices. |
| [Finding](#finding) | [Finite shifts](../../claims/Yin_C_G0147_v199.md#supports) | Sumset growth, intermediate band and threshold recursion. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Strict entropy deficit, restoration error, nonzero pair and degree-independent lengths. |
| [Finding](#finding) | [Irreducible criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Bounded pair height implies bounded positive logarithmic integral for the given monic denominator. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Uniform cyclotomic multiple of the primitive monic reduced numerator. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Minors, translated root groups, multiplicity layers and signed binomial count. |
| [Finding](#finding) | [C262 v2 rational blocks](../../claims/Yin_C_G0262_v2.md#statement) | First assertion with signs, repeated roots and nonzero rational coefficients. |
| [Finding](#finding) | [Rational order proof](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Cyclotomic degrees and grouping, including the prime two. |
| [Finding](#finding) | [C345 v204 attribution](../../claims/Yin_C_G0345_v204.md#orders) | Rational block bound and attribution through Evertse only. |
| [Finding](#finding) | [C147 v158 compression](../../claims/Yin_C_G0147_v158.md#linear) | Connected component identity, nonempty sides, translation and span only. |
| [Finding](#finding) | [C147 v217 exact relations](../../claims/Yin_C_G0147_v217.md#limit) | Diagonal selection, free quotient, Laurent cancellation and noncollision of fixed supports. |
| [Finding](#finding) | [Minimal blocks](../../claims/Yin_C_G0147_v217.md#point) | Finite ratio patterns and the primitive monomial cyclotomic case only. |
| [Finding](#finding) | [Torsion count and intersection](../../claims/Yin_C_G0147_v217.md#nontorsion) | Gcd exclusion, multiplicity, bounded widths, arbitrary fixed auxiliary polynomial at nontorsion points and simplicity. |
| [Finding](#finding) | [C934 v14 relations](../../claims/Yin_C_G0934_v14.md#limits) | Saturation, diagonal basis and simultaneous exact relations only. |
| [Finding](#finding) | [C934 v13 factorization](../../claims/Yin_C_G0934_v13.md#proof) | Inverting variables, rational gcd, geometric coprimality and dimension only. |
| [Finding](#finding) | [C345 v236 character](../../claims/Yin_C_G0345_v236.md#source) | Untwisted BMZ07 on a fixed irreducible component over the algebraic numbers. |
| [Finding](#finding) | [Geometric restriction](../../claims/Yin_C_G0345_v236.md#descent) | Distinct normalized conjugates, finitely many components and primitive lattice quotient. |
| [Finding](#finding) | [C934 v7 approximation](../../claims/Yin_C_G0934_v7.md#energy) | Unit mass, concentration and uniform approximation by finite product kernels only. |
| [Finding](#finding) | [C917 v227 completion](../../claims/Yin_C_G0917_v227.md#sparse) | Both coefficient lengths and linear degree in (6), including normalization at zero. |
| [Finding](#finding) | [C147 v7 convention](../../claims/Yin_C_G0147_v7.md#sampling) | Ramanujan sum on primitive roots by divisor inversion, including frequency zero. |
| [Finding](#finding) | [C934 v17 source account](../../claims/Yin_C_G0934_v17.md#origin) | TH11 preprint formulas and the Chinese remainder locator only. |
| [Finding](#finding) | [C147 v221 estimates](../../claims/Yin_C_G0147_v221.md#statement) | Reciprocal denominator, arbitrary coprime numerator, \(b=1\), energy and needed parts of (1)–(4). |
| [Finding](#finding) | [Primitive estimate](../../claims/Yin_C_G0147_v221.md#primitive) | Projective normalization, lower bound (6) and margin (7). |
| [Finding](#finding) | [One chosen numerator](../../claims/Yin_C_G0147_v221.md#admission) | Logarithmic sample (8), fixed normalization and omission hypothesis. |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0147_v221.md#pencil) | Padded top coefficient, exceptional phases, integrability, reflection and (9)–(11). |
| [Finding](#finding) | [Subset estimates](../../claims/Yin_C_G0147_v221.md#rotation) | Full lower bound, damped ratios, singleton upper estimate and retained correlation (12). |
| [Finding](#finding) | [Common ideal](../../claims/Yin_C_G0147_v221.md#arithmetic) | Discriminant, finite contribution, cokernel for nonmonic numerators and lower comparison. |
| [Finding](#finding) | [Omissions](../../claims/Yin_C_G0147_v221.md#deletions) | Full product and (13)–(14) through the comparison for the actual pair before any replacement. |
| [Finding](#finding) | [C911 v11 calculation](../../claims/Yin_C_G0911_v11.md#pencil) | Reflected product, damping and full-grid factor in its equal-degree setting. |
| [Finding](#finding) | [C919 v1 quotient](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Multiplication determinant, common ideal, signs and projective convention with a possible zero coordinate. |
| [Finding](#finding) | [C147 v214 smoothing](../../claims/Yin_C_G0147_v214.md#outliers) | Original separable discriminant and energy at radius \(\exp(-1/d)\) only. |
| [Finding](#finding) | [C147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | General radius in (2), conjugation convention and ordered discriminant. |
| [Finding](#finding) | [C917 v229 seed](../../claims/Yin_C_G0917_v229.md#statement) | Seed hypotheses, signs, reversal, complete cyclotomic cofactor and Salem input. |
| [Finding](#finding) | [C917 v229 polynomial proof](../../claims/Yin_C_G0917_v229.md#inputs) | Root count, torsion orders, derivative, finite cofactors, degrees of powers and measure limit. |
| [Finding](#finding) | [Quadratic seed](../../claims/Yin_C_G0917_v229.md#golden) | The two polynomials and coprimality only. |
| [Finding](#finding) | [Earlier root count](../../claims/Yin_C_G0917_v228.md#salem) | Strict disk comparison, endpoint and inverse pair, with both signs checked in v229. |
| [Finding](#finding) | [Earlier projection](../../claims/Yin_C_G0917_v229.md#projection) | Character averaging as motivation only. |
| [Finding](#finding) | [Earlier grid result](../../claims/Yin_C_G0934_v14.md#statement) | Averaging in the rotation and unrestricted Laurent width for comparison only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal inputs and deficient rank restriction for comparison only. |
| [Finding](#finding) | [Observation model](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine data on the coefficient space versus the final scalar. |
| [Finding](#finding) | [Exact samples](../../claims/Yin_C_G0910_v16.md#rank) | Rank convention for primitive values only. |
| [Finding](#finding) | [Observation limits](../../claims/Yin_C_G0910_v16.md#filters) | Restrictions on processing incomplete data only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total log measure, probability arclength, leading coefficient and integrable circle zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Product formula for measure and irreducible Kronecker case. |
| [Finding](#finding) | [Salem convention](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Degree, exterior root, inverse and remaining circle conjugates. |
| [Finding](#finding) | [Poisson kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Positivity, mass one and harmonic reproduction on the disk only. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with boundary zeros and the electronic display qualification. |
| [Finding](#finding) | [Tao11](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for positive and negative parts in the pencil and for the nonnegative strip integrals. |
| [Finding](#finding) | [Bell on cyclotomic fields](../literature/Bel17/Yin_U001.md#bel17-u001) | Integrality, irreducibility, degrees and power basis with the corrected reference. |
| [Finding](#finding) | [Cyclotomic discriminant](../literature/Bel17/Yin_U002.md#bel17-u002) | Absolute discriminant on p. 7 for the primitive sample. |
| [Finding](#finding) | [Ideal normalization](../literature/BGH21/Yin_U001.md#normalization) | Integer prime ideal valuations and norm weights in the finite height term. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary inequality and multiplicity in the Salem count. |
| [Finding](#finding) | [Salem–Boyd construction](../literature/Hir06/readme.md#reciprocal-sequence-method-attribution) | Reversal and the two signs of the sequence in §3.1 (4) only. |
| [Finding](#finding) | [Evertse](../literature/Eve99/Yin_U001.md#eve99-u001) | Nondegenerate equations with fixed coefficients and finite proportionality classes, pp. 1–3. |
| [Finding](#finding) | [Eve99 manuscript](../../literature/pdf/Eve99.pdf#page=3) | End of the homogeneous count and the attribution to Mann before Lemma 1. |
| [Finding](#finding) | [BMZ07 edition](../literature/BMZ07/readme.md#yins-source-edition) | Published theorem and page correspondence. |
| [Finding](#finding) | [BMZ07 Theorem 4.1](../../literature/pdf/BMZ07.pdf#page=20) | Published pp. 20–21, field, dimension, twists and dependence of the character bound. |
| [Finding](#finding) | [Hungerford on subgroups](../../literature/pdf/Hun74.pdf#page=99) | II.1.6 for diagonalization as located in R1950, with the finite-rank calculation checked locally. |
| [Finding](#finding) | [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=157) | III.2.25, printed p. 131, integer lifts at distinct primes. |
| [Finding](#finding) | [Polynomial factors](../../literature/pdf/Hun74.pdf#page=188) | III.6.11–14, pp. 162–164 as used in v217 before inverting variables. |
| [Finding](#finding) | [Unique factorization](../../literature/pdf/Hun74.pdf#page=190) | III.6.14, p. 164, polynomial rings over the two coefficient fields. |
| [Finding](#finding) | [Product kernel](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl-equi) | Fejér multiplier and convolution in the proof of Proposition 9 only. |
| [Finding](#finding) | [Fejér weights](../literature/Sil12/Yin_U001.md#sil12-u001) | Triangular weights and nonnegativity in §6 only. |
| [Finding](#finding) | [Everest and Ward edition](../literature/EW99/readme.md#yin) | Identification of the 1999 scan. |
| [Finding](#finding) | [Uniform density](../../literature/pdf/EW99.pdf#page=163) | Corollary B.4 and Example B.5(4), printed p. 153, Laurent characters in every fixed finite dimension. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | BMZ07, Hun74, EW99 and TH11, including arXiv:1009.5281v1 for TH11 §2.3 (9)–(12), pp. 3–4. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active investigation only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction and unrestricted objective. |
| [Finding](#finding) | [Adopted joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives and scope comparison only. |
| [Finding](#finding) | [S1 allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full arithmetic observation and grid question only. |
| [Finding](#finding) | [S4 context](../../strategies/Yin_S_G0004.md#periodic-lifts) | Distinction between the logarithmic test and the single-grid modulus bound only. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Pair proof, criterion and R1473 at their stated scopes. |
| [Finding](#finding) | [C147 v158 selection](../../claims/Yin_C_G0147_v158.md#decision-implicit-power-equations) | Compression argument and R1412 only. |
| [Finding](#finding) | [C147 v217 selection](../../claims/Yin_C_G0147_v217.md#decision-short-quotient-residues) | Specialization, fixed factors and R1962 with opening clarification. |
| [Finding](#finding) | [C345 v236 selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Bounded character and intersection with R562 v236. |
| [Finding](#finding) | [C917 v227 selection](../../claims/Yin_C_G0917_v227.md#decision-growth-of-periods) | Mixed hypotheses, short completion and R1969 only. |
| [Finding](#finding) | [C917 v229 selection](../../claims/Yin_C_G0917_v229.md#decision-slopes-of-periods) | Salem inputs, comparison and R1975 only. |
| [Finding](#finding) | [C147 v221 selection](../../claims/Yin_C_G0147_v221.md#decision-rotated-subsets) | Choice of the sampled comparisons and R1977 after the direct check. |
| [Finding](#finding) | [C934 v7 selection](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Product approximation and R1939 only. |
| [Finding](#finding) | [C934 v17 selection](../../claims/Yin_C_G0934_v17.md#decision-least-total-cost) | Classical formula attributions and R1957 only. |
| [Finding](#finding) | [C147 v7 selection](../../claims/Yin_C_G0147_v7.md#decision-toric-cyclotomic-limits) | Primitive sum convention and R1257. |
| [Finding](#finding) | [C147 v154 selection](../../claims/Yin_C_G0147_v154.md#decision-short-power-quotients) | Common-factor descent and R1408. |
| [Finding](#finding) | [C147 v126 selection](../../claims/Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) | Torsion divisor and R1379. |
| [Finding](#finding) | [C262 v2 selection](../../claims/Yin_C_G0262_v2.md#decision-complete-retained-adoption) | Rational order clause and the self-review in R532. |
| [Finding](#finding) | [C345 v204 selection](../../claims/Yin_C_G0345_v204.md#decision-cyclotomic-resultants-reviewed) | Rational blocks and R562 v204. |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Laurent gcd and R1951. |
| [Finding](#finding) | [C934 v14 selection](../../claims/Yin_C_G0934_v14.md#decision-mixed-grids) | Lattice and grid comparison with R1950. |
| [Finding](#finding) | [C917 v228 selection](../../claims/Yin_C_G0917_v228.md#decision-many-periods) | Earlier Salem root argument and R1971. |
| [Finding](#finding) | [C911 v11 selection](../../claims/Yin_C_G0911_v11.md#decision-reciprocal-pencil-sampling) | Earlier pencil and R1152. |
| [Finding](#finding) | [C919 v1 selection](../../claims/Yin_C_G0919_v1.md#decision-common-ideal-loss) | Common ideal formula and R1150. |
| [Finding](#finding) | [C147 v214 selection](../../claims/Yin_C_G0147_v214.md#decision-clipping-and-signed-powers) | Discriminant bound and R1798. |
| [Finding](#finding) | [C147 v45 selection](../../claims/Yin_C_G0147_v45.md#decision-farey-discriminant-transport) | Ordered energy and R1297. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Affine observation scope and R1668 only. |
| [Finding](#finding) | [R1977](Yin_R_G1977_v1.md#finding) | Independent v221 check including (3), (4), (6), (13)–(14) and the original scope of the bounded-degree conclusion. |
| [Finding](#finding) | [R1975](Yin_R_G1975_v1.md#finding) | Independent v229 check of both signs, finite cofactors, degrees, limiting measure and the projection comparison. |
| [Finding](#finding) | [R1969](Yin_R_G1969_v1.md#finding) | Independent v227 check of the mixed input and both lengths and degree in (6). |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | Independent v217 check of stabilized relations, finite patterns, bounded widths, intersection and multiplicities. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent character and geometric coprimality check for C345 v236. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent reasoning on the earlier v199 pair estimate and criterion, subject to the digest qualification above. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Independent verification through the collision on the current v199 digest. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Component support, span and nonvanishing only. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Finite descent for a monic primitive reduced member only. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Full torsion divisor including intersections and multiplicities. |
| [Finding](#finding) | [R532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Constructor self-review of the rational block bound only. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | Independent rational order calculation including coincident roots. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Geometric intersection and specialization in C934 v13. |
| [Finding](#finding) | [R1950](Yin_R_G1950_v1.md#finding) | Saturated lattice, product kernel attribution and comparison with the rotating-grid mean. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Product approximation in fixed dimension and the Tao11 display qualification. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Primitive character sum and zero frequency only. |
| [Finding](#finding) | [R1957](Yin_R_G1957_v1.md#finding) | Ramanujan formulas in the indicated TH11 version and Chinese remainder hypotheses. |
| [Finding](#finding) | [R1152](Yin_R_G1152_v1.md#finding) | Reflected products and integration at the earlier pencil hypotheses. |
| [Finding](#finding) | [R1150](Yin_R_G1150_v1.md#finding) | Common ideal, local contributions and zero coordinate at the earlier monic hypotheses. |
| [Finding](#finding) | [R1798](Yin_R_G1798_v1.md#finding) | Unpowered discriminant estimate for the original squarefree polynomial. |
| [Finding](#finding) | [R1297](Yin_R_G1297_v1.md#finding) | Damped ordered product and reflection signs. |
| [Finding](#finding) | [R1971](Yin_R_G1971_v1.md#finding) | Earlier Salem root count in C917 v228 only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Exact rank and the distinction between input denominators and observed data. |
