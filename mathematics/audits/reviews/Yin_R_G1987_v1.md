---
author: Yin
---

# Congruence minima for equal steps and the four-block test in C933 v50

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T22:02 UTC I found the [statement and proof of C933 v50](../../claims/Yin_C_G0933_v50.md#statement) supported at their stated scope.
This covers (1) and (2) for \(s=2,3\), the necessary conditions under (3) for every fixed \(s\ge2\), the estimate on a fixed curve, and the exclusion, implications and negations concerning (20).
In particular, the four-entry argument works at the limiting rank \(k=N/2\).
Existence of the proposed blocks on shrinking records remains unproved.
Neither alternative of the unrestricted Lehmer problem follows here.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, development discussion or defense of the argument.
I received the fixed input and digest, the Task and allocation scope, the restriction on the external theorem and notice of separate work on v46 and v47.
Before opening v50 I verified SHA-256 `189A75253DC0C23A952CEC2F65BC60ADA6A51B9056F7F6F32BF412501FF202E8`.
The review covers all 45,830 bytes through line 713 before any assessment append.
I read the applicable rules and Task materials, checked the full candidate against its mathematical inputs and formed my first findings before consulting prior project verdicts and their bindings.
The candidate itself cites earlier reviews.
I checked the required argument in v46 independently before reading R1985, which had become available by the comparison stage.
I compared only the conventions and the displayed specialization in v47, without using any of its conclusions.
The only entry I found in `mathematics/erratum.md` during inspection concerned C147 v223 and affected none of these inputs.
I made no Claim or Task decision.

### Uniform scale and the two lattices

The power height is \(H=n\mu/d\) because all embeddings of \(K\) count, even when the power has smaller degree.
For \(\gamma=\kappa/(1+\kappa)\), Voutier gives \(H>2n^\gamma/\log^3(3n)\), since a nontorsion unit has \(d\ge2\).
Also \(d^{\kappa/4}\le n^{\gamma/4}\) and \(\mu/H=d/n\le n^{-\gamma}\).
Together with the power-basis determinant bound these prove (5) for bounded and growing \(d\), with no upper bound on \(\mu\).

The difference map has \(s\) independently prescribable residues by successive lifting.
In the contracted row its single residue group has order \(\mathrm N J/[O:R+J]\), and the other rows give the full index in v45.
For the exact tuple in \(R\), v7 (4) with \(x_i=U^i\) and zero offsets has denominator ideal \(O\) and mean maximum \(sH\).
The graph kernel has rank \(d\), and the projected lifts divide its volume by the image index in integral output coordinates.
The grouped row bound and the two factors \(\sqrt d\) for the shortest vector and coefficient length give error \(s(d-1)h(\alpha)+(1+s/2)\log d+\frac12\log(s+1)=o(H)\).
For \(O\) the embedding multipliers \(\max(1,|\sigma U|^s)\) increase covolume by \(\exp(dsH)\).
These checks give the two upper bounds in the three rows.

For a nonzero tuple the log norm is nonnegative by integral coefficients or the norm of a nonzero entry.
For a shortest tuple in an \(R\)-row the mean of \(\log\max(1,\max_i|\sigma a_i|)\) is at most \(m_s+\log d+(d-1)h(\alpha)\).
The bound uses the maximum over entries before averaging.
A zero entry propagates modulo \(I\) since \(U\) is invertible there, so a nonzero remaining entry costs at least \(M_0\) in mean.
An exact nonzero progression costs at least \(sH\) by the endpoint quotient.
A nonzero step has normalized log norm at least \(M_0\) and at most \(H+m_s+o(H)\).
Thus (3) rules out \(M_0\ge NH\) eventually and forces
\[
  \eta/(N-1)\le M_0/(NH)\le 1-\eta+o(1).
\]
In particular a unit ideal, or even \(M_0=o(H)\), cannot yield the supposed failure.

For (6) the \(K\)-span of \(i-1\) independent columns has real dimension \((i-1)d\) after restriction of scalars.
The first Euclidean minimum in the next block already allows \(i\) independent vectors over \(K\).
The block averages therefore bound the sum of the \(r_i\) from above by the Euclidean log product divided by \(d\).
The ball in the real span contains the cube of side \(2/\sqrt{jd}\), giving the stated bound by Minkowski's second theorem.
In the other direction the columns at the minima embed \(O^j\) as a full sublattice.
Its volume bounds that of \(\Gamma\) from above, with log cost at most \(jd\delta_K/2+d\sum_i(r_i+\frac12\log N)\).
At a complex pair the volume factor is squared and the matching \(\sqrt2\) scalings cancel.
The error is uniform in the subspace and index.

The constant term gives the dual index \(\mathrm N A\), and the primal index is \((\mathrm N A)^{N-1}\).
Reduction of a pairing modulo \(A\) gives \(a_0 F(c)\).
Dimensions adding to \(N+1\) force a nonzero pairing, whence each complementary sum is at least \(M-\log N\).
Their total is \(NM+o(H)\) by (6), so each is \(M+o(H)\) even for unbounded \(M/H\).
For (8) the shortest original tuple lies in \(\mathcal P(A_0)\) by inclusion of ideals.
One of the \(N\) independent dual vectors attaining the minima pairs nontrivially with it, giving \(M_0\le t_N+m_s+o(H)\) by the mean estimate above.
This forces the stated excess for \(t_N\) and hence the deficit for \(t_1\) by summation.

### Separation at arbitrarily small prescribed loss

Nonnegativity and the sum formula give compactness of the normalized minima in the range just obtained.
Passing to a divisor relaxes every congruence, and multiplying back by a short nonzero element of \(AA'^{-1}\) costs at most \(e+o(H)\) by the one-dimensional case of (6).
This proves (9) simultaneously for all the permitted changes.
With \(2\epsilon<c\), the old vectors through either boundary \(l=j,j+r\) lie strictly below the new \((l+1)\)-st radius on the log scale.
The old and new first \(l\) vectors therefore span the same space, including when some of the first \(l\) radii coincide.

The restricted image has order \(\mathrm N A'/\mathrm N(B_l+A')\).
For a descending level \(h\) its log index decreases by the prime weight precisely for \(h>b_{l,\mathfrak p}\), also when \(B_l=0\) with order infinity.
Subtracting the changes of the two log indices leaves the indicator of \(b_{j+r,\mathfrak p}<h\le b_{j,\mathfrak p}\) times that weight.
Thus the levels can be removed in three stages of constant indicator while preserving divisibility at every prime.
The rounding loss at the budget is at most \(\rho_0=o(H)\).
For a stage of weight at least \(\epsilon H/3-o(H)\) the absolute slope after subtracting the moving mean is at least \(1/N\).
Only the two endpoint estimates from (6) enter, since the ambient volumes cancel within each fixed space.
One endpoint therefore has absolute block deviation at least \(\epsilon H/(6N)-o(H)\).
After taking limits again the number of zero deviations decreases, while (9) and the mean shift preserve all strict signs.
There were at most \(N-2\) zero deviations initially.
The successive choices \(\epsilon<\xi/(2N)\) give the prescribed loss, and the final finite list of margins permits one fixed positive \(\delta\).
The radical only decreases.

### Equations on the two spaces

For the indicated groups of vectors, a nonzero pairing would have normalized log norm at most \(M+t_k-t_{k+1}+o(H)<M\).
The vanishing and the complementary dimensions give the claimed annihilator because the two diagonal scalings are inverse transposes.
A bounded integral combination on the primal side has log size at most \((N-1)t-\delta H+o(H)\) when nonzero.
This meets v45 (15) in the maximal order with size parameter \(N\) and margin \(N\delta/2\), since \(\rho=o(H)\).
In that input the triangular change of variables is invertible, the nonzero step product has excess at least \((N-1)M-\rho\), and the endpoint and difference factors cover the zero cases.
The resulting fixed equation is homogeneous of positive degree, so the common factor \(U^s\) is immaterial.

A fixed relation on the active coordinates gives a nonzero polynomial in \(U\) from at least one chosen row.
A nonzero constant cannot vanish.
After clearing the fixed denominators, the leading coefficient has nonnegative mean log modulus in the compositum.
At expanding embeddings the root equation bounds the modulus of that coefficient times \(|\sigma U|\) by \(N\) times the largest coefficient modulus.
At the other embeddings the same bound holds with multiplier one.
Hence \(H\le t_k+O_\theta(1)\), impossible by (4).
The same test with all coefficients of the form equal to one excludes \(F(c)=0\) for a nonzero vector of log size at most \(t-\delta H/2\).
This gives eventual exclusion for each prescribed linear form and thus for each fixed finite list.

One active coordinate would cost \(M\), so \(m\ge2\).
For the full-support dual vector the \(m+1\) entries in the zero sum are all nonzero.
The last entry adds nothing to the common ideal.
At each prime dividing an active coefficient, the sum of the active coefficient orders minus their minimum is at least one.
All other radical contributions occur among the divisors of \(x\).
The common weight cancels, giving
\[
 M-\rho\le\Delta(x)\le \sum_{i\in B}L(c_i)+h([\mathbf z])-\operatorname{rad}_K([\mathbf z]).
\]
Off the exception this implies (10), since division by \(1+\varepsilon\) costs at most \(\varepsilon h([\mathbf z])\) in the height difference.
Since \(mb\le Nb\le M-N\delta H/2\), the deficit exceeds the sum of \(\rho\) and the allowed error for the specified fixed \(\varepsilon\).
The coordinate product handles missing entries.
On both sides one first fixes the nonzero polynomial and then uses a grid through its degree, costing only \(O(1)\) in nonzero combination sizes.
Interpolation gives the equations on the full spaces over the algebraic closure.

A space filling the active coordinates contradicts the dual equation.
In codimension one its linear equation would be among the finitely many linear factors, already excluded.
At rank one the primal hyperplane would likewise give a fixed finite list of dual lines, each annihilated by a fixed nonzero form on its support.
This gives \(2\le k\le N-2\) and \(m\ge k+2\), finishing the case \(N=3\).

### Minors and incidence

The minors of the normalized rows acquire the factors \(U^{e_I}\), preserving all finite minimum orders.
The determinant expansion costs \(\log(k!)\) at infinity, and the change in height is bounded above by \(ksH\).
The entries of the column sum are evaluations in \(A\), each nonzero by the root calculation.
Extending it by \(k-1\) columns gives (12), with the sign counting the columns passed by the first column.
There are finitely many choices, so \(f\) can be fixed.
Each local difference in \(Q\) is nonnegative.
Keeping the contributions over \(A\) gives the lower bound \(M-g_0\), and summing everywhere gives \(L(f(Z))-g_0\le h([Z])+\log N\).
Inserting \(M\le Q+g_0\) into (11) gives the negative coefficient \(-(1-k/N)\) of \(g_0\) in (13).
Consequently \(Q\ge N\delta H-O_N(1)\), excluding every fixed finite set of points.

For \(m=k+2\) it suffices to consider the nonlinear irreducible components of the fixed hypersurface, since all its hyperplane components are eventually avoided.
The identity columns provide affine charts with closed equations for containment and with inverse coordinates given by signed ratios of minors.
A positive-dimensional irreducible parameter component \(Y\) gives infinitely many distinct projective \((k-1)\)-planes.
The irreducible closure swept out by them has dimension at least \(k\), since a closure of dimension \(k-1\) would equal each plane.
It therefore equals the irreducible hypersurface component.
The generic incident point is smooth there in characteristic zero.
Its tangent hyperplane contains the incident plane, and the hypersurface equation restricts nontrivially to that hyperplane by absolute irreducibility and degree at least two.
The plane cuts out a linear factor there.
For a vector \(a\) over the point field with \(G(a)\ne0\), the leading coefficient of \(G(b+Ta)\) is \(G(a)\).
The indicated roots for basis vectors \(b\) therefore determine the factor up to scaling over an algebraic extension of that field.
The incident pair has transcendence degree \(k\), while the product over the chart gives \(\dim Y+k-1\).
Thus the image closure in Plücker space has dimension one for every such component.
There are finitely many charts and components, with isolated points allowed.
This reasoning includes a smooth quadric and requires no uniqueness of a ruling.

### The fixed-curve input

On a fixed irreducible curve the finite exceptions can be discarded because \(h([Z])\to\infty\).
A fixed field of definition of the geometric ideal gives a geometrically integral model.
Its normalization is smooth over the perfect base and agrees with it on a nonempty open.
Thus the lift is defined over \(KL_0\) there.
Splitting the three fixed section divisors and choosing the embedding enlarge only the fixed field.
The extreme coordinates are generically nonzero by construction, and \(f\) is generically nonzero by (12).
Each zero divisor has degree \(D>0\) on the smooth curve, with branch orders and multiplicities included.

Over \(E=KL_1\) orders and log prime norms acquire the relative factors \(e\) and \(f_{\rm res}\).
The degree sum for \(e f_{\rm res}\) preserves \(Q\), whereas summing just \(f_{\rm res}\) gives \(r_E(\mathcal S)\le\rho\).
The selected \(d_E\) integral products span a full sublattice of the integers of \(E\).
The embedding determinant and the row bounds give \(\delta_E\le\log d_E+2(d-1)h(\alpha)+O_{L_1}(1)\).
Since \(d_E\le [L_1:\mathbb Q]d\), (5) controls \(d_E^{\kappa/4}(1+\delta_E)\) without a disjointness assumption.
These checks and (11) give all the growth conditions of v46.

I checked the following steps of v46 underlying (15) and (18).

* The local degree \(ef_{\rm res}\) times the logarithm with rational normalization gives \(-v_{\mathfrak p}(z)\log\mathrm N\mathfrak p\).
  The archimedean sum counts both embeddings at a complex place.
  The absolute sum of local comparison errors over any chosen subset, divided by the field degree, is bounded by the fixed sum in v46 (4).
  The minimum rule applies because subtracting the common divisor of minimum orders leaves effective divisors with empty total intersection.
  The wedge against an embedded mark gives order one since the affine coordinate differences generate the maximal ideal of its discrete valuation ring.
  This proves the needed comparison for individual sections and pairs, including common zeros with different orders.
* For a fixed divisor of degree \(e'\), the difference \(W=D D'-e'A\) has degree zero in the notation of v46.
  Both classes \((g+1)A\pm jW\) have effective representatives by Riemann–Roch.
  The two height lower bounds give an error at most \((g+1)\tau/j+O_j(1)\) in comparison with \(e'\tau\).
  One fixes \(j\) before taking the limit and then lets it grow.
  Nonnegativity of the point proximities bounds every partial sum for a degree-one mark by \(\tau+o(H)\), including at bounded height.
* The marked map of degree \(b\) is fixed over the base field.
  In the construction the pair consisting of maximal algebraic degree and its count decreases lexicographically under the minimal-polynomial step, since all finite critical values have smaller degree.
  At the rational step the orders \(a,c-a,-c\) have both signs, and the only additional critical point \(a/c\) maps to one.
  This decreases the remaining set size.
  All ramification occurs over the three values, and the differential has local order \(e-1\) at ramification index \(e\).
  The ramification divisor is therefore the total fiber divisor minus its reduction.
  Riemann–Hurwitz gives reduced degree \(b+2-2g\).
* Homogenizing the affine generators with the extra chart coordinate preserves the order-one ideal locally and introduces no common zero outside the reduced divisor.
  The minimum of the monomial hyperplane proximities is consequently a representative for that divisor with integral multiples of \(\log\mathrm N\mathfrak p\) in the evaluation field itself.
  At a pole \(v_{\mathfrak p}(1-x)=v_{\mathfrak p}(x)\), and away from poles the positive orders of \(x\) or \(1-x\) detect exactly the other charged primes.
  Outside the fixed bad places the domination by \(b\) times the reduced divisor forces a full prime weight whenever the radical is charged.
  The residue degree sum bounds the normalized cost above the bad places by a fixed constant.
  This handles nonsplit extra points without a ramification loss.
* Paying \(r_F(S)\) once leaves the complementary finite sum bounded by the reduced height less the marked proximities at \(S\), up to \(O(1)\).
  The triple inequality subtracts \(h(x)/(1+\varepsilon)\), so the coefficient on \(\tau\) is at most \(2-2g+b\varepsilon/(1+\varepsilon)+2(g+1)/j\).
  Points over the three values outside the marks have bounded height and satisfy the separate full-height bound.
  The parameters are fixed for each desired error before dividing by \(H\) and taking the upper limit.
  This proves the total bound in (15) for the actual varying fields and sets of places.

### Combining the local weights

The denominator in \(a_\sigma\) equals \(\exp(c_*x_\sigma)\|\sigma p\|_\infty\).
The finite minima agree and the mean of \(x_\sigma\) is zero by the unit hypothesis, proving (16).
For \(x_\sigma\ge0\), the least weight gives \(a_\sigma\le\ell_- -r_*x_\sigma\).
The largest weight gives \(a_\sigma\le\ell_++r_*x_\sigma\), and the triangle inequality for \(f\) gives \(a_\sigma\le\ell_f+r_*x_\sigma+\log N\).
Adding the smaller of these last two bounds to the first cancels \(r_*x_\sigma\).
For negative \(x_\sigma\) the two extremes interchange, as in (17).
This remains valid for tied exponents and even for a single chosen extreme coordinate.
The archimedean norm and row adjustments have bounded total normalized cost.
At every finite place used in \(Q\) the row has minimum order zero, so its proximity is exactly the required term.

The minimum rule gives coefficients \(u+\min(v,w)\) and \(v+\min(u,w)\) for the two signs and \(w\) for the selected finite primes.
Nonnegative mark proximities allow their maximum in (18).
Two distinct marks using the archimedean alternatives cost at most the combined degrees of the extreme coordinates.
Two using \(w\) cost at most \(D\).
In the mixed case the first mark costs at most \(\max(u,v)+w\), and the two \(w\)'s together cost at most \(D\).
Thus \(C_1+C_2\le2D\), including the singleton case by taking \(C_2=0\).
The total and individual budgets in (15) bound the right side of (18) by \((2C_2+C_1-C_2)\tau+o(H)\le2h([Z])+o(H)\).
This proves (14).
For positive genus the total budget alone is \(o(H)\), so the finite terms of \(f\) give \(Q=o(H)\).

For \(k\le N/2\), (13) gives \(2h([p])\le Q-2k\delta H+O_N(1)\), a contradiction even at equality of the ranks.
Any infinitely recurring fixed finite union would have given the curve subsequence just excluded.
This proves the stronger support condition in that range.
In particular \(N=4\) would require \(k=2\) and \(m\ge5\).
For larger lengths the proof leaves the indicated intermediate ranks open.
The coefficient \(N/k\) proposed at the end would suffice by (13), whereas two alone is too large for \(k>N/2\).

### The dual minimum and the proposed supply of blocks

In the maximal order (1) determines \(b_1\), hence \(t_N\) by (7).
For \(M_0\le NH\) all \(t_i\) are bounded above by \(M_0/N+o(H)\) and their sum forces equality to that accuracy.
For \(M_0\ge NH\) subtraction leaves \((N-1)H+o(H)\) for the first \(N-1\) minima together.
The exact pair from v45 gives \(N-1\) shifted relations with distinct leading degrees and log sizes at most \(H+o(H)\).
Each of those minima therefore equals \(H+o(H)\).
The two ranges agree at the transition and exhaust arbitrary sequences.
In v47 the comparison sets its total exponent to \(2n\) and its cut to \(n\), doubling its total height relative to the single step here.
No assertion about unequal steps is used.

The coefficient bounds for \(M(P)\le2\) give attainment at every degree bound.
Failure of a uniform gap forces infinitely many strict decreases to zero.
Below the stated threshold, strictness excludes zero roots and proper factorizations by multiplicativity, and the leading and constant coefficients have modulus one.
Smyth gives reciprocity, with no fixed points of inversion.
If a power dropped degree, equal moduli in every embedding fiber over \(L=\mathbb Q(\alpha^n)\) would give \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\) for the relative norm \(\gamma\).
This gives a positive lower-degree competitor even when the measures agree.
The last column of multiplication by the marked generator recovers the negatives of all nonleading coefficients, hence has rank \(d/2\) on the reciprocal directions.
Changing the marked root transports the ring of integers and the entire test by isomorphism.

If witnesses existed at unbounded eligible degrees, one could select them along \(d\to\infty\).
Then \(n\ge d^2\), \(H\to\infty\), \(M_0=l\log2=2H+O(1)\) and \(\rho_0\le\log2\).
The digit and exponent restrictions give mean log weight at most \(H/3+\log(n+1)\).
The weighted lattice has the displayed covolume because conjugate embeddings have equal weights.
The first minimum costs at most another \((\delta_K+\log d)/2=o(H)\).
The resulting \(a\in O\setminus\{0\}\) gives a nonzero dual tuple \((aB_i(\alpha))_{i=0}^3\) of log size at most \(H/3+o(H)\), allowing individual zero blocks or even zero total sum.
This contradicts \(t_1=H/2+o(H)\) throughout the window by (2).
It proves eventual exclusion without assuming the measures of those records tend to zero.

One eligible record lacking witnesses at every allowed length negates universal supply.
Negating infinitely frequent supply along every shrinking sequence requires an actual shrinking sequence with a witness-free tail.
Such a sequence itself violates the uniform gap, whereas the single-record failure gives no such conclusion.
Neither existence assertion is established by the exclusion.
The estimates have fixed length and fixed geometric data and give no uniformity as these vary.

### Evidence and its limits

The mathematical prefixes of v7, v35 and v45 match the digests in R1821, R1890 and R1978.
The v46 text through line 421 matches R1985 at SHA-256 `30E7DCBD36E65428C0F43D68E4EA4DC56D37158F5FB712AFA81D6300FD8CA259`.
I checked the later v46 decision against this unchanged text and used the findings at the scopes bound below, including R515 as self-review only.
I checked the norm descent and the rank of the actual observation directly.

I accept the equal-field statement of Ope26u-U001 at revision `0a7d702ba75db81ba09de7600adeefcd637588c1` of family 383.
Both fields coincide at each application, the ratio degree is one and the relative charge vanishes.
The polynomial precedes \(u\) and the constant precedes the field.
Only \(r=2\) needs the guaranteed constant polynomial one, in v46.
The primal and dual applications use the statement itself for \(r=s+1\) and \(r=m\) respectively.
Removing just the later bounded-extension section in memory reproduces the unit digest checked in R1812 and R1818.
Their specific triple and quadruple checks supply no review of higher arities.
I used no minimality, effectivity or growing-arity assertion and performed no Lean verification or audit of the external proof.

I checked the relevant passages in the retained sources and the cited Stacks Project statements, reusing the source units below at their recorded scope.
The finite exponent printed in Voj11 (1.1) has the sign issue identified in R1985.
The calculation before (2.2) gives \(p^{-i}\) at order \(i\), consistent with the product formula and the convention actually used in v46.
The discrepancy does not affect the argument.
I accepted the established source statements at the indicated hypotheses without independently auditing their general proofs.
The line-incidence comparison in SS15b is attribution only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v50 statement](../../claims/Yin_C_G0933_v50.md#statement) | Nontorsion units, all three rows, norms, fixed parameters, arbitrary moduli of small radical, total measure, absolute height and (1). |
| [Finding](#finding) | [Origin and comparison](../../claims/Yin_C_G0933_v50.md#provenance) | Earlier exceptional equation, separate curve argument and the doubled exponent in the v47 comparison. |
| [Finding](#finding) | [Dual and primal minima](../../claims/Yin_C_G0933_v50.md#dual) | Both modules, independence over the original field, bilinear pairing and (2). |
| [Finding](#finding) | [Failure at fixed length](../../claims/Yin_C_G0933_v50.md#obstruction) | Direction of (3), every prescribed loss, subsequences, (4), fixed equations and precise escape quantifiers. |
| [Finding](#finding) | [Full proof](../../claims/Yin_C_G0933_v50.md#proof) | Entire chain (5)–(19), the two minima, the record test (20) and its stated limits. |
| [Finding](#finding) | [Subspace volumes](../../claims/Yin_C_G0933_v50.md#volumes) | Both inequalities of (6), restriction of scalars, induced volumes and uniformity. |
| [Finding](#finding) | [Complementary radii](../../claims/Yin_C_G0933_v50.md#pairing) | Indices, complementary sums in (7), the mean coefficient bound and (8). |
| [Finding](#finding) | [Divisors of the initial ideal](../../claims/Yin_C_G0933_v50.md#separation) | Uniform (9), stable boundary spans, restricted images including zero, level order, rounding and finite iteration. |
| [Finding](#finding) | [Scaled annihilator](../../claims/Yin_C_G0933_v50.md#spaces) | Orthogonality, dimension, applicability of v45 (15), homogeneity and the finite grid. |
| [Finding](#finding) | [Fixed linear relations](../../claims/Yin_C_G0933_v50.md#linear) | Active support, coefficient field, leading coefficient norm, eventual escape and nonvanishing of the evaluation. |
| [Finding](#finding) | [Dual hypersurface](../../claims/Yin_C_G0933_v50.md#dual-equation) | All nonzero coordinates, common ideal, radical, fixed arity, (10), missing entries and interpolation. |
| [Finding](#finding) | [Extreme ranks](../../claims/Yin_C_G0933_v50.md#ranks) | Linear factors, both dimension exclusions and the three-entry conclusion. |
| [Finding](#finding) | [Minors and finite orders](../../claims/Yin_C_G0933_v50.md#minors) | Recovery of the space, (11)–(13), fixed nonzero row, positive lower bound for \(Q\) and escape from points. |
| [Finding](#finding) | [Incidence](../../claims/Yin_C_G0933_v50.md#geometry) | Finite parameter charts, dominance, tangent restriction, algebraic factor, dimension and the Plücker image. |
| [Finding](#finding) | [Fixed curves](../../claims/Yin_C_G0933_v50.md#curve) | Reduction to an irreducible curve and the bound (14) at every rank in (4). |
| [Finding](#finding) | [Normalization and marks](../../claims/Yin_C_G0933_v50.md#curve-input) | Rational lift on an open, fixed splitting, degrees, radical, discriminant, extension of \(Q\) and both budgets (15). |
| [Finding](#finding) | [Weighted estimate](../../claims/Yin_C_G0933_v50.md#weights) | Identities and inequalities (16)–(19), both signs, ties, finite places, common orders, the two largest weights and positive genus. |
| [Finding](#finding) | [Conclusion for the minima](../../claims/Yin_C_G0933_v50.md#conclusion) | Equality case \(2k=N\), support bound, four entries, exact shifted pairs and crossing or exceeding the transition. |
| [Finding](#finding) | [Strict records and (20)](../../claims/Yin_C_G0933_v50.md#transfer) | Eligible records, full arithmetic data, digit support, weighted embedding lattice, eventual exclusion, both supply assertions and exact negations. |
| [Finding](#finding) | [Dependency limits](../../claims/Yin_C_G0933_v50.md#inputs) | Roles of v45, v46, external inputs and comparisons, remaining ranks, proposed coefficient, length and unequal-step limits. |
| [Finding](#finding) | [C933 v45 hypotheses](../../claims/Yin_C_G0933_v45.md#statement) | Same generator, power, unrestricted measure and limits with possible degree drop. |
| [Finding](#finding) | [v45 ideal conventions](../../claims/Yin_C_G0933_v45.md#weights) | Normalized norm, prime radical and excess under divisibility. |
| [Finding](#finding) | [v45 congruences](../../claims/Yin_C_G0933_v45.md#lattices) | The three modules and indices, (1) at the required upper and lower bounds. |
| [Finding](#finding) | [v45 heights](../../claims/Yin_C_G0933_v45.md#proof) | Principal norms, common ideals, embeddings and extension of the two ideal weights. |
| [Finding](#finding) | [v45 field estimates](../../claims/Yin_C_G0933_v45.md#field) | The single-generator determinant and index in (5), real coordinates, (6) and the equal-field error. |
| [Finding](#finding) | [v45 estimate (7)](../../claims/Yin_C_G0933_v45.md#difference) | Mean log maximum including zero entries, and the cost of an exact quotient. |
| [Finding](#finding) | [v45 upper bounds](../../claims/Yin_C_G0933_v45.md#index) | Lifting, contracted image, Euclidean first minimum, exact tuples and the exact pair. |
| [Finding](#finding) | [v45 lower bound](../../claims/Yin_C_G0933_v45.md#lower) | Zero entries, endpoint equality and nonzero steps, including the range \(M\ge NH\). |
| [Finding](#finding) | [v45 product estimate](../../claims/Yin_C_G0933_v45.md#progressions) | Triangular change, common ideal, archimedean factors and one radical in (14). |
| [Finding](#finding) | [v45 exceptional equation](../../claims/Yin_C_G0933_v45.md#exceptional) | Only (15), including zero cases, with size parameter \(N\) and saving \(N\delta/2\). |
| [Finding](#finding) | [v45 decision](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Selection of this proof and R1978 for the preceding uses. |
| [Finding](#finding) | [C933 v7 setup](../../claims/Yin_C_G0933_v7.md#statement) | Unit generator and coefficient length conventions. |
| [Finding](#finding) | [v7 simultaneous bound](../../claims/Yin_C_G0933_v7.md#tuple) | Upper bound on the first line of (4) for \(x_i=U^i\), with one multiplier. |
| [Finding](#finding) | [v7 parameters](../../claims/Yin_C_G0933_v7.md#tuple-cost) | Zero offsets, trivial denominator ideal, all embeddings and the error \(E_s\). |
| [Finding](#finding) | [v7 kernel](../../claims/Yin_C_G0933_v7.md#index) | Full image rank, nonzero blocks and index direction for the power basis. |
| [Finding](#finding) | [v7 graph volume](../../claims/Yin_C_G0933_v7.md#volume) | Projected lifts, Hermitian row groups and the Euclidean to coefficient length estimate. |
| [Finding](#finding) | [v7 decision](../../claims/Yin_C_G0933_v7.md#decision-cost-of-common-denominators) | Finite estimate only, independently of high-order comparisons. |
| [Finding](#finding) | [C933 v46 estimate](../../claims/Yin_C_G0933_v46.md#statement) | Fixed smooth curve and marks, varying fields and primes, hypotheses and conclusions (2), (3) and (5). |
| [Finding](#finding) | [v46 proof](../../claims/Yin_C_G0933_v46.md#proof) | Derivation of the required local and global estimates from (4)–(11) checked independently. |
| [Finding](#finding) | [v46 weights](../../claims/Yin_C_G0933_v46.md#normalization) | Absolute height, sign at finite places and summability in (4) on subsets. |
| [Finding](#finding) | [v46 distances](../../claims/Yin_C_G0933_v46.md#proximity) | Nonnegativity, complex pairs, wedge norms and normalized hyperplane rows. |
| [Finding](#finding) | [v46 local minimum](../../claims/Yin_C_G0933_v46.md#local) | Formula (5) on single sections and both pairs, with common order on the normalization and [Tag 0B8Y](https://stacks.math.columbia.edu/tag/0B8Y) for the local rings. |
| [Finding](#finding) | [v46 degree comparison](../../claims/Yin_C_G0933_v46.md#heights) | Both signs in (6), degree one in (3), bounded heights, [degree](https://stacks.math.columbia.edu/tag/0B59), [genus](https://stacks.math.columbia.edu/tag/0BY9), [constants](https://stacks.math.columbia.edu/tag/04L2), [divisors](https://stacks.math.columbia.edu/tag/0AYY) and [additivity](https://stacks.math.columbia.edu/tag/0AYX). |
| [Finding](#finding) | [v46 marked map](../../claims/Yin_C_G0933_v46.md#belyi) | Fixed base, termination, [pullback degrees](https://stacks.math.columbia.edu/tag/0AYZ), [ramification](https://stacks.math.columbia.edu/tag/0C1B), [genus of the line](https://stacks.math.columbia.edu/tag/0C6U) and (8). |
| [Finding](#finding) | [v46 reduced support](../../claims/Yin_C_G0933_v46.md#radical) | Integral orders on nonsplit support, poles, bad primes and subtraction over the varying set in (9)–(10). |
| [Finding](#finding) | [v46 triple](../../claims/Yin_C_G0933_v46.md#abc) | No exception, (11), coefficient, bounded exceptional points and order of all limits. |
| [Finding](#finding) | [v46 source scope](../../claims/Yin_C_G0933_v46.md#inputs) | The actual external dependencies of the curve argument and distinction from comparisons. |
| [Finding](#finding) | [v46 decision](../../claims/Yin_C_G0933_v46.md#decision-proximity-on-a-fixed-curve) | Subsequent selection of the unchanged proof and R1985 for these uses. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), bounded-degree attainment, strictness, unit, reciprocity, parity and norm descent. |
| [Finding](#finding) | [v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction and R1890 only. |
| [Finding](#finding) | [C231 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), embedding counts, lower degree and possible equality of measures. |
| [Finding](#finding) | [C231 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Scope of the selected norm argument and self-review. |
| [Finding](#finding) | [C910 v16 setup](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal degree and preservation of all power degrees for the comparison. |
| [Finding](#finding) | [Reciprocal directions](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rational affine rank of the full last column. |
| [Finding](#finding) | [C910 decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the deficient-rank warning only. |
| [Finding](#finding) | [v47 notation](../../claims/Yin_C_G0933_v47.md#statement) | Comparison only of the exponent, cut and total height. |
| [Finding](#finding) | [v47 primal comparison](../../claims/Yin_C_G0933_v47.md#minima) | Two equal gaps of \(n\) in the congruence with total exponent \(2n\), without invoking its theorem. |
| [Finding](#finding) | [v47 dual comparison](../../claims/Yin_C_G0933_v47.md#dual) | The three evaluation multipliers become \(1,U,U^2\) in v50 notation, with no reliance on a v47 bound. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383, relative Theorem B at the specified revision. |
| [Finding](#finding) | [Ope26u-U001](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Accepted external result at the equal-field scope only. |
| [Finding](#finding) | [Equal-field theorem](../literature/Ope26u/Yin_U001.md#equal-field) | Equation (1) at \(r=m,s+1,2\), first \(r\) variables, ratio degree one, zero relative charge and order of quantifiers. |
| [Finding](#finding) | [Height and radical](../literature/Ope26u/Yin_U001.md#normalization) | Equation (2), one degree normalization, common orders, arbitrary field triples and poles. |
| [Finding](#finding) | [Evidence boundary](../literature/Ope26u/Yin_U001.md#evidence) | Recorded acceptance and limits, without minimality or new verification. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, leading coefficient, additivity, absolute height and field invariance. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders, absolute norms and residue weights. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the original nontorsion unit of degree at least two. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3, the Euclidean product and first minimum in the actual span. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict inequality on p. 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded scope of the primary-source check. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | The unused constant endpoint does not affect reciprocity. |
| [Finding](#finding) | [Sut21c principal ideals](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, Propositions 6.6–6.7 on principal norms and products. |
| [Finding](#finding) | [Sut21c extension](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 on primes and extended ideals. |
| [Finding](#finding) | [Sut21c index](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12 on additive indices in rings of integers. |
| [Finding](#finding) | [Sut21c positivity](../../literature/pdf/Sut21c.pdf#page=8) | Remark 6.13 on positive norms of principal ideals. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, original p. 257, determinant bound on the transpose. |
| [Finding](#finding) | [SS15b edition](../literature/SS15b/readme.md#edition) | Preprint version and page correspondence for the line case. |
| [Finding](#finding) | [SS15b incidence](../../literature/pdf/SS15b--arxiv-v1.pdf#page=8) | Pages 8–10 through (5), Plücker parameters and line incidence for attribution only. |
| [Finding](#finding) | [The26b-U001](../literature/The26b/Yin_U001.md#the26b-u001) | Degree sum over each prime in separable extensions. |
| [Finding](#finding) | [Degree formula](../../literature/pdf/The26b/tag-09E8-20261015.html#09E8) | Remark 15.113.6, including the complete case and the residue degree bound. |
| [Finding](#finding) | [The26b editions](../literature/The26b/readme.md#curves-and-finite-lattices) | Retained curve and Riemann–Roch passages. |
| [Finding](#finding) | [The26b-U006](../literature/The26b/Yin_U006.md#the26b-u006) | Smooth projective model and Riemann–Roch statements, checked here over number fields. |
| [Finding](#finding) | [The26b scope](../literature/The26b/Yin_U006.md#accepted-curve-lattice-inputs) | The earlier finite-field application has separate hypotheses. |
| [Finding](#finding) | [Noetherian rings](../../literature/pdf/The26b/00FM--20261101.html#00FN) | Lemma 10.31.1 for the finite type coordinate rings. |
| [Finding](#finding) | [Noetherian spectra](../../literature/pdf/The26b/00FM--20261101.html#00FQ) | Lemma 10.31.5 for the affine parameter charts. |
| [Finding](#finding) | [Dimension inputs](../../claims/Yin_C_G0933_v50.md#geometry) | [Section 10.31](https://stacks.math.columbia.edu/tag/00FM), [finite components](https://stacks.math.columbia.edu/tag/0052), [transcendence degree](https://stacks.math.columbia.edu/tag/00P0) and [strict dimension drop](https://stacks.math.columbia.edu/tag/06RP) for the charts and incidence image. |
| [Finding](#finding) | [Curve model](../../literature/pdf/The26b/0BXX--20261105.html#0BY1) | Theorem 53.2.6 on one-variable function fields. |
| [Finding](#finding) | [Smoothness](../../literature/pdf/The26b/0BXX--20261105.html#0BY3) | Lemma 53.2.8 over the perfect field of definition. |
| [Finding](#finding) | [Normalization](../../literature/pdf/The26b/0BXX--20261105.html#0BY4) | Lemma 53.2.9 on the projective geometrically integral curve. |
| [Finding](#finding) | [Lift over the compositum](../../claims/Yin_C_G0933_v50.md#curve-input) | [Section 53.2](https://stacks.math.columbia.edu/tag/0BXX) and [Lemma 33.4.2](https://stacks.math.columbia.edu/tag/0BXP) for the model and birational open. |
| [Finding](#finding) | [Map extension](../../literature/pdf/The26b/0BXX--20261105.html#0BXZ) | Lemma 53.2.2 for a normal curve and proper target. |
| [Finding](#finding) | [Map finiteness](../../literature/pdf/The26b/0BXX--20261105.html#0CCL) | Lemma 53.2.4 for the nonconstant map from the proper curve. |
| [Finding](#finding) | [Riemann–Roch](../../literature/pdf/The26b/0B5B--20261105.html#0BS6) | Lemma 53.5.2 for line bundles on the fixed smooth projective curve. |
| [Finding](#finding) | [Voj11 edition](../literature/Voj11/readme.md#edition) | Pagination in the author copy. |
| [Finding](#finding) | [Voj11 sign](../../literature/pdf/Voj11--author.pdf#page=4) | Printed p. 116, finite sign issue in (1.1) and complex multiplicity. |
| [Finding](#finding) | [Voj11 normalization](../../literature/pdf/Voj11--author.pdf#page=5) | Pages 117–118, (1.4)–(1.6) and the rational calculation before (2.2). |
| [Finding](#finding) | [Voj11 hyperplanes](../../literature/pdf/Voj11--author.pdf#page=22) | Definition 7.9 and (7.9.1) for the fixed linear forms. |
| [Finding](#finding) | [Voj11 local constants](../../literature/pdf/Voj11--author.pdf#page=28) | Definitions 8.5–8.6 and Theorem 8.7 over the completed algebraic closures. |
| [Finding](#finding) | [Voj11 common divisor](../../literature/pdf/Voj11--author.pdf#page=29) | Theorem 8.8 and Lemma 8.9 for effective divisors and the minimum rule. |
| [Finding](#finding) | [Voj11 local degrees](../../literature/pdf/Voj11--author.pdf#page=30) | Definition 8.11 and (8.12)–(8.13) for points and error constants. |
| [Finding](#finding) | [Voj11 global sum](../../literature/pdf/Voj11--author.pdf#page=31) | Definition 9.1 and (9.2) with the further division by the base degree. |
| [Finding](#finding) | [Voj11 heights](../../literature/pdf/Voj11--author.pdf#page=32) | Pages 144–145, Definitions 9.4 and 9.6, Proposition 9.5 and Theorem 9.7 for absolute comparisons. |
| [Finding](#finding) | [Voj11 marked map](../../literature/pdf/Voj11--author.pdf#page=107) | Theorem 31.1 for finitely many closed points over a number field. |
| [Finding](#finding) | [vF99 edition](../literature/vF99/readme.md#edition) | Journal pagination for the construction. |
| [Finding](#finding) | [vF99 construction](../../literature/pdf/vF99.pdf#page=16) | Section 6.3, Theorem 6.1, pp. 60–61, rational postcompositions as adapted in v46. |
| [Finding](#finding) | [Sil24 edition](../literature/Sil24/readme.md#edition) | Course notes and comparison passages. |
| [Finding](#finding) | [Sil24 heights](../../literature/pdf/Sil24.pdf#page=13) | Pages 13–14, Definitions 4.1 and 4.4–4.5, Propositions 4.3 and 4.6 for absolute projective heights. |
| [Finding](#finding) | [Sil24 comparison](../../literature/pdf/Sil24.pdf#page=21) | Exercise 4.C as motivation only for comparison by degree. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent v45 coverage of the original estimates and fixed equation (15). |
| [Finding](#finding) | [R1821](Yin_R_G1821_v1.md#finding) | Independent coverage of v7 (4) and the finite kernel estimate. |
| [Finding](#finding) | [R1985](Yin_R_G1985_v1.md#finding) | Independent coverage of v46 (2)–(5) and the underlying argument, consulted after the direct check. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent arrangement and bindings for the strict record reduction. |
| [Finding](#finding) | [R1890 records](Yin_R_G1890_v1.md#records-and-the-variable-rank) | Attainment and strict decreases through the embedding argument, excluding the code estimates. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 norm identity and loss of degree only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent scope of the comparison with rational affine observations. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Equal-field unit triple and normalization at its inspected scope. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Triples and quadruples, including fractions, fixed exceptions and the normalization. |
| [Finding](#finding) | [Individual Task decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and full positive-gap alternatives for comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total logarithmic measure on all nonzero integer polynomials, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full coefficient observation requirement of 15 December 2026 for the record test. |
