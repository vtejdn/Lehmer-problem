---
author: Yin
---

# Independent review of the power bound for integral moments and its applications

## Finding

At 2026-12-28T14:49 UTC I found the full argument of [C147 v295](../../claims/Yin_C_G0147_v295.md#origin) valid, including (1)–(10), the comparisons and the final translate estimate.
I reviewed this intermediate Claim for Sheng Yin as an isolated Codex agent outside proof development.
The candidate before assessment had SHA-256 `29FD6070596C71CD96111EAED168DAB2E71BDA20349DF2A5C285223E071F11F0`.
I received no prior verdict on it, development discussion or author defense.
I formed and reported my initial findings from the candidate, the mathematical portions of its Claim inputs and the source notes on the two indices and the expansive class.
I then checked the selected decisions, the relevant portions and bindings of the prior independent findings below and the source evidence.

### From the order of a single root to the selected support

A nonempty selection contains a nonzero nontorsion root and has positive logarithmic measure by Kronecker's criterion.
The order vector is constant on each rational conjugacy orbit, and the budget restricts the selection to a finite set even when it uses orders from all the rows.
For a row with order \(s\ge1\) at such a root, the indicator of order at least \(s\) is admissible on that row alone.
Its primitive polynomial \(Q\) is nonconstant, and \(Q^s\) divides the row over the integers by the content formula after shifting to ordinary polynomials.
Specialization can only reduce the coefficient length, so \(s\,m(Q)\le H_0\).
In particular \(H_0=0\) cannot give such a root.
The old estimate with \(\ell=1\) and \(\log S=n\log(2R+1)\) has \(Z\ll n^3 B_0\), hence \(m(Q)\gg(n^3 B_0)^{-3}\).
Taking the logarithm of the resulting bound on \(s\) proves (2), uniformly over all rows and specializations.

At the last exceptional level of v289, the order \(r\) on the larger torus satisfies \(0\le r<s\) where \(s\) is the order in one original specialization.
The direction from the smaller torus still separates the two surviving characters, so differentiating \(r\) times removes the chosen divisor while leaving order at least \(s-r\) on the smaller one.
For \(r=0\) the original equation suffices.
Only the coefficient bound changes in the two intersections.
Each derivative costs a factor at most \(nR\lambda^j\) in length and does not enlarge the support.
The bound with the actual \(r\) covers both equations, and neither the nontorsion condition nor the lower height bound, including the point case, uses \(S\).

Writing \(x=\log\lambda\), we have \(H'\le H_0+r(\log(nR)+nx)\).
By (2) its logarithmic cost is \(O(B_0+\log(1+B_0+x))\).
The inner logarithm in v289 (3) is \(O(n(1+B_0+x))\), leaving \(x\le C B_0+C n\log(1+B_0+x)\).
Here \(n\log(1+B_0)\le n\log n+1+B_0\) and \(Cn\log(1+x/(1+B_0))\le x/2+O_C(n)\).
This gives \(\log D_j\ll nB_0\), also immediate for \(j=0\), which includes \(n=1\).
At that nonexceptional level the selected divisor specializes to the prescribed multiplicities up to a monomial, scalar and cyclotomic product.
For the support \(E\) of the resulting integral product \(C_wP_w\), every sum of \(t\) exponents comes from the same character lattice, giving \(\#(tE)\le D_j(2t\ell nR+1)^{n-j}\).
Taking \(t=1\) bounds \(\log(2\# E)\) by \(O(n(B_0+\log\ell))\).
Then \(t=\lceil(A\# E)^{20}\rceil\) gives \(\log(2\#(tE))\ll Z_0\).
The whole product has measure \(m(P_w)>0\), so C345 v196 proves (1) with absolute constants.

### Poles and integral moments

The two integral rows of v293 satisfy \((CA_i)/(CP)=A_i/P=aF+b\) with \(a\ne0\).
The common rational multiplier cancels even at its own zeros and poles.
Thus a pole selector extended by zero at order zero acts on \((e_1-e_2)_+\le e_1\) for the ordered rows \(CP,CA_i\).
A common shift preserves these orders, one lift per exponent preserves lengths, and nonconstancy forces a nonzero direction.
The bounds on the box and \(m(P)\le1\) give \(B_0\ll(1+H)e^{4H}\) and \(Z_0\le K(1+H)e^{12H}\) for an absolute \(K\ge1\).
At this upper endpoint the decreasing function \(\log(2+x)/x\) is \(\gg e^{-12H}\), since \(H\ge0\).
Cubing proves (3).
The centered change has determinant one and contributes exactly \(m(P)+\tfrac12\log T+\int\log^+(|F-c|/T)\), with integrable logarithms even at common zeros.
The bounded denominator term only costs an absolute factor in (4).

For \(0<\mu\le1\) the transform in v201 has a genuine simple pole at every reciprocal exterior point by local normal convergence of the other terms and nonzero weights.
Rationality forces finiteness, and the coprime denominator with constant term one has total logarithmic measure \(\mu\) by Jensen's formula.
Selecting all nonzero nontorsion poles removes only cyclotomic factors and retains every disk pole.
The rational function has radial limits almost everywhere, so Fatou's lemma preserves the stated square root bound even with boundary poles.
The inequality \(\log^+ y\le2\log(1+\sqrt y)\) and concavity give an absolute bound on the integral in (4) at \(T=1+B\).
This gives (5) for arbitrary exterior directions and complex weights, and reducing the absolute constant covers \(\mu>1\), including infinity.

### Separating the atomic weight vectors

The minimal polynomial of each exterior point divides the monic reversal of the reduced denominator, so its measure is positive and at most \(\mu\).
Its number of terms is at most its degree plus one, hence C345 v196 forces degree \(\gg\mu^{-1/3}\).
This exceeds \(N-1\) uniformly for small \(\mu\), and \(|z|^i\le e^{N\mu}\le e\) on the whole support.
The difference of any two distinct subset polynomials is nonzero of degree below \(N\).
It preserves every exterior node and produces integer moments by finite integer combinations of the old moments.
Consequently (5) gives the same lower bound \(b\mu^{-1/18}\) for each new variation after decreasing the threshold.

The population variance is at most \(e^2\), and the factor \(m(N-m)/(N-1)\) is at most \(m\).
The two Markov bounds discard at most half the subsets in total, with a zero variation constraint automatic.
The choice of \(a\) leaves separation at least \(b\mu^{-1/18}/2\) on the selected atoms, regardless of which exterior nodes were selected.
The radius divided by this separation is at most \(8e\sqrt a\,W/(b(1+V))\).
Disjoint half-separation balls in real dimension \(2s\) therefore give the claimed upper bound on the count.
The hypothesis on \(c_0\) makes the floor at least half the unrounded value of \(m\), and \(m<N\) uniformly for small \(\mu\).
Since \(N/m\gg\mu^{-5/36}\), the term \(\log 2\) lost from the count is absorbed into \(m\log(N/m)\), proving (6).
For bounded exterior count and disk variation the earlier comparison uses \(\log(1/g)=\log(1/\mu)+O_s(1)\), so the new bound exceeds the previous logarithmic square in order.
The bilateral integer shift changes the two magnitudes by reciprocal factors and preserves circle variation.
At a nearest integer each magnitude is at most \(e^{\mu/2}\sqrt{|AB_1|}\), giving (7) for bounded \(V\) without any cancellation requirement.

### The two indices and the reflecting mirrors

For finite admissible \(B\), each integer coordinate is in a fixed finite interval at its index by the principal minor bound.
A diagonal subsequence stabilizes the prefixes and lets \(c\) converge in \([1,B]\), preserving every closed matrix inequality.
The circle densities are nonnegative by the quadratic form, with mass \(u_0-c\) and moment \((1-j/(N+1))(u_j-cx^j)\) for \(0\le j\le N\).
A weak limit followed by the exterior atom therefore has variation \(u_0\le B\), including the case of zero circle mass.
Applying (5) and taking the infimum proves the first part of (8) for all real \(x>1\) with small \(\log x\), trivially also for an empty feasible set.

Every admissible expansive polynomial for a Salem number certifies membership in \(A_q\) with the sign determined by its constant term.
We have \(q\ge2\) since a constant monic polynomial cannot satisfy the relation and all roots of an expansive polynomial lie strictly outside the disk.
The realization in C904 v75 allows arbitrary stabilization and supplies a witness for some index.
The norm-minus-one vector gives split square \(-t\le-1\) and compact mass \(t-1\).
In the second difference each exponential acquires weight \(t(\cosh\mu-1)>0\) and the circle multiplier is nonnegative.
The total mass is \(2b_0-2b_1=2(q-1)\).
Equation (5) applies with just one exterior point, giving the second part of (8) for every feasible \(q\) and hence its minimum.

For a general vector the two real weights are \(d/(2g)\) and the nonnegative compact mass is \((a-d)/g\), including the contributions from real unit eigenvalues.
Their supports are disjoint, giving exactly the first variation in (9).
For \(d<0\) and every nonzero integer \(j\), the difference with shifts \(\pm j\) has real weights \(-d(\cosh(j\mu)-1)/g>0\) and circle multiplier \(2-z^j-z^{-j}\ge0\).
Its mass is \(2(c_0-c_j)\), and (5) uses the unchanged exterior node, so the smallness threshold is independent of \(j\).

When \(a>0\), minimizing \(|(p,v_E)|/\sqrt a\) over future unit timelike vectors in the axis plane gives zero for \(d>0\) and \(\sqrt{-d/a}\) for \(d<0\).
This part of the distance calculation needs no restriction on the dimension of the positive complement.
Thus \(a-d+|d|=a\cosh(2r)\), proving (10).
For an active rational normal the conjugate split projections cannot vanish singly, so activity excludes \(d=0\).
Primitivity and integrality of reflection allow \(g=a/2\), hence \(c_0=2\).
A crossing is then excluded for sufficiently small \(\mu\), and subtracting the fixed two from the second lower bound in (9) gives the claimed bound on \(-c_j\) uniformly.

### Sources and limits

I checked the rendered pages 167–168 of Ringer's Hexagon 2612.06106v1 against the recorded edition and digest.
Section VIII.1.6 gives the expansive index immediately before Theorem VIII.1.8, whose positive kernel test allows different data at every depth.
Its logarithmic estimate for the expansive index is weaker in order than (8) as \(\mu\) tends to zero.
I used this source for definitions and comparison only.
I also checked the two signs on printed page 775 of the Guichard and Verger-Gaugry journal article and the recorded Bertin–Boyd certificate underlying C904 v75.
I used the recorded measure, Kronecker and content conventions and found no unresolved source issue affecting this argument.
The attribution requested in R1477 for denominator normalization is present in v201.
I checked the cited interfaces and relied on the earlier reviewed results within their stated scopes.
I did not re-audit all upstream proofs or original publications, verify priority or inspect strategy and development history.
The estimates do not supply bounded representations or nearby active mirrors along a hypothetical shrinking sequence.
I did not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C147 v295 origin](../../claims/Yin_C_G0147_v295.md#origin) | Purpose of both uses of the order estimate and the scope of the applications and comparisons. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0147_v295.md#orders) | All admissible lists and nonempty selectors, every single-row order in (2), and uniform (1). |
| [Finding](#finding) | [Centered estimate](../../claims/Yin_C_G0147_v295.md#balance) | All determinant-one complex changes and pole rules under the denominator bound in (3), every center and \(T\ge1\) in (4). |
| [Finding](#finding) | [Integral moments](../../claims/Yin_C_G0147_v295.md#moments) | Complex disk measures and nonempty finite or countable lists, boundary estimate and (5). |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0147_v295.md#packing) | Any finite nonempty choice of atoms, uniform thresholds in (6), fixed-count comparison and bilateral (7). |
| [Finding](#finding) | [Indices](../../claims/Yin_C_G0147_v295.md#indices) | Both bounds in (8), allowing varying finite witnesses for real \(x>1\) and both signs and arbitrary degrees for Salem numbers. |
| [Finding](#finding) | [Mirrors](../../claims/Yin_C_G0147_v295.md#mirrors) | Every indicated \(g\) and \(d\ne0\) in (9), \(a>0\) in (10), and all nonzero shifts of active primitive reflection normals. |
| [Finding](#finding) | [C147 v290 selection](../../claims/Yin_C_G0147_v290.md#selection) | Data, multiplicity budget and old estimate with the box term count on one row. |
| [Finding](#finding) | [C147 v290 sumsets](../../claims/Yin_C_G0147_v290.md#sumsets) | One lattice index for all dilates, prescribed summand count and monotonicity. |
| [Finding](#finding) | [C147 v289 selection](../../claims/Yin_C_G0147_v289.md#selection) | List conventions, conjugacy and primitive normalization. |
| [Finding](#finding) | [C147 v289 flag](../../claims/Yin_C_G0147_v289.md#flag) | Choice independent of the selector and absence of an exceptional terminal level. |
| [Finding](#finding) | [C147 v289 derivative](../../claims/Yin_C_G0147_v289.md#derivative) | Strict order inequality, case of zero order and directions in the smaller torus. |
| [Finding](#finding) | [C147 v289 height](../../claims/Yin_C_G0147_v289.md#height) | Two components, cost of each differentiation, (3) and absorption with the new length bound. |
| [Finding](#finding) | [C147 v289 count](../../claims/Yin_C_G0147_v289.md#count) | Divisor product, cyclotomic correction, degree index and translated support. |
| [Finding](#finding) | [C147 v288 height](../../claims/Yin_C_G0147_v288.md#height) | Dependence of both intersection estimates on the actual length and degree. |
| [Finding](#finding) | [C147 v287 lower bound](../../claims/Yin_C_G0147_v287.md#lower) | Nontorsion rational orbit estimate, including dimension one. |
| [Finding](#finding) | [C147 v287 minima](../../claims/Yin_C_G0147_v287.md#constants) | Degree ratio and upper bound for the preceding degree. |
| [Finding](#finding) | [C345 v196 statement](../../claims/Yin_C_G0345_v196.md#statement) | Whole-polynomial sumset bound and inverse cubic consequence in the actual number of terms. |
| [Finding](#finding) | [C345 v196 collision](../../claims/Yin_C_G0345_v196.md#collision) | Univariate support and residue width bound. |
| [Finding](#finding) | [C345 v196 descent](../../claims/Yin_C_G0345_v196.md#descent) | Uniform choice of the absolute constant and preservation of the sumset bound. |
| [Finding](#finding) | [C147 v293 costs](../../claims/Yin_C_G0147_v293.md#cost) | Common box definition with a possible translation and noninjective generators. |
| [Finding](#finding) | [C147 v293 upper bound](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegative height, complex change and sizes in (4)–(5). |
| [Finding](#finding) | [C147 v293 digits](../../claims/Yin_C_G0147_v293.md#digits) | Unimodular basis and measure of the chosen row. |
| [Finding](#finding) | [C147 v293 rows](../../claims/Yin_C_G0147_v293.md#rows) | Common rational multiplier and integral products. |
| [Finding](#finding) | [C147 v293 recovery](../../claims/Yin_C_G0147_v293.md#recover) | Individual coefficient cost for the denominator. |
| [Finding](#finding) | [C147 v293 poles](../../claims/Yin_C_G0147_v293.md#sharp) | Difference of orders and length of the two rows independent of numerator measure. |
| [Finding](#finding) | [C147 v201 moments](../../claims/Yin_C_G0147_v201.md#moments) | Finite expansion implies a finite algebraic integer list. |
| [Finding](#finding) | [C147 v201 poles](../../claims/Yin_C_G0147_v201.md#poles) | Integral reduced presentation, denominator at zero and interior pole mass. |
| [Finding](#finding) | [C147 v201 transform](../../claims/Yin_C_G0147_v201.md#transform) | Normal convergence, genuine simple poles and square root bound at admissible radii. |
| [Finding](#finding) | [C147 v187 filter](../../claims/Yin_C_G0147_v187.md#filter) | Sampling without replacement as a method, recomputed for the larger support. |
| [Finding](#finding) | [C147 v187 tradeoff](../../claims/Yin_C_G0147_v187.md#tradeoff) | Bilateral data, integer shifts and invariant product. |
| [Finding](#finding) | [C147 v188 bound](../../claims/Yin_C_G0147_v188.md#bound) | Comparison only for bounded exterior count and disk variation. |
| [Finding](#finding) | [C904 v75 statement](../../claims/Yin_C_G0904_v75.md#statement) | Expansive class to norm-minus-one point for every admissible index. |
| [Finding](#finding) | [C904 v75 certificate](../../claims/Yin_C_G0904_v75.md#certificate) | Both reciprocal parities and the weak endpoint condition. |
| [Finding](#finding) | [C904 v75 realization](../../claims/Yin_C_G0904_v75.md#isometry) | Integral symmetric moments, optional fixed line and existence at some index. |
| [Finding](#finding) | [C904 v78 conventions](../../claims/Yin_C_G0904_v78.md#statement) | Hyperbolic cosine normalization. |
| [Finding](#finding) | [C904 v78 moments](../../claims/Yin_C_G0904_v78.md#moments) | Geometric moments and the positive Toeplitz compactness argument. |
| [Finding](#finding) | [C904 v197 distance](../../claims/Yin_C_G0904_v197.md#distance) | Hyperbolic projection calculation alone. |
| [Finding](#finding) | [C904 v198 statement](../../claims/Yin_C_G0904_v198.md#statement) | Active mirror definition and earlier comparison. |
| [Finding](#finding) | [C904 v198 moments](../../claims/Yin_C_G0904_v198.md#moments) | Split visibility, integrality for primitive normals and positive compact spectrum. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, boundary zeros and Laurent shifts. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Gauss's lemma for the primitive power dividing an integral row. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Positivity for every nonempty nontorsion selection. |
| [Finding](#finding) | [Rin26 edition](../literature/Rin26/readme.md#edition) | Version and digest of the preprint examined. |
| [Finding](#finding) | [Rin26 indices](../literature/Rin26/readme.md#positive) | Definitions and logarithmic comparison in Section VIII.1.6 only. |
| [Finding](#finding) | [GV15 signs](../literature/GV15/Yin_U001.md#expansive-class) | Signed reciprocal relation for the two possible constant terms. |
| [Finding](#finding) | [GV15 certificate](../literature/GV15/Yin_U001.md#interlacing) | Recorded interlacing criterion used by C904 v75. |
| [Finding](#finding) | [BB95](../literature/BB95/readme.md#theorem-a) | Recorded sign and endpoint conventions in Theorem A. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Independent coverage of the old selector and sumset argument. |
| [Finding](#finding) | [R2495](Yin_R_G2495_v1.md#finding) | Independent coverage of the flag, derivative, degree and divisor selection. |
| [Finding](#finding) | [R562 v196](Yin_R_G0562_v196.md#iterated-sumset-gap) | Independent coverage of the univariate bound and cubic consequence. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Independent coverage of the box and pole rows for complex changes. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent coverage of rationality, normalization, exact poles and transform. |
| [Finding](#finding) | [R1456](Yin_R_G1456_v1.md#finding) | Prior coverage of the sampling method and bilateral setting. |
| [Finding](#finding) | [R1458](Yin_R_G1458_v1.md#finding) | Prior coverage of the fixed-count comparison. |
| [Finding](#finding) | [R562 v1716](Yin_R_G0562_v1716.md#finding) | Independent coverage of the signed class realization. |
| [Finding](#finding) | [R562 v1720](Yin_R_G0562_v1720.md#finding) | Independent coverage of the split moments and finite-prefix argument. |
| [Finding](#finding) | [R562 v1906](Yin_R_G0562_v1906.md#finding) | Earlier projection calculation in the exact-degree setting. |
| [Finding](#finding) | [R562 v1907](Yin_R_G0562_v1907.md#finding) | Independent coverage of projection and activity under stabilization. |
