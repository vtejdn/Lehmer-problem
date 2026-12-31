---
author: Yin
---

# Independent review of the gap for fixed points of polynomial compositions

## Finding

At 2026-12-31T12:44 UTC I found no mathematical gap in the entire [fixed candidate](../../claims/Yin_C_G1019_v1.md#statement), including the uniform excess estimate and indecomposability after every allowed padding.
The SHA-256 of the full working file was 46E9C3DEA173A48B0F3788D45588A229DF248EAD8A663DCE6A79C3D37E7E1D87.
The positive lower bound concerns total natural logarithmic measure of the complete lift for monic integral maps of degrees at least two.
The record assertions are conditional on a sequence of strict minima tending to zero through positive values.
This finding covers an intermediate proof and makes no Claim assessment or Task completion decision.

Sheng Yin is the human author of this record.
I reviewed the proof in a fresh Codex context outside its development and repair.
The delegation supplied the fixed candidate, review questions, startup facts and background on other results, with no prior finding on this candidate or author defense.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld.
I then compared the relevant fixed decisions, review evidence and local source inspections with the actual uses below.

### Logarithmic derivatives and level estimates

For a degree \(N\) monic trace polynomial the \(N\) reciprocal quadratics give \(2N\) roots with multiplicity and constant term one.
Each quadratic has two unit roots counted with multiplicity precisely over \([-2,2]\), with a double root at each corresponding endpoint.
For every other trace, including a nonreal trace, its unique interior lift has depth \(\rho(a)\).
The centered formula gives the same total measure as the root sum with the leading coefficient retained, since each interior zero cancels its own negative logarithm in the constant term after monomial removal.
Taking differences gives the rational formula even with boundary poles.

For a polynomial \(B\) of degree \(d\le k\), each root \(\alpha\) contributes \((z+\alpha)/(z-\alpha)\) to the sum for \(2\partial B/B-d\).
On the circle this is the negative of \((1+z/\alpha)/(1-z/\alpha)\) for exterior or boundary roots, and the conjugate of \((1+\bar\alpha z)/(1-\bar\alpha z)\) for interior roots, including zero.
Each nonempty unsigned analytic sum has positive real part, and its square root has real part at least its modulus divided by \(\sqrt2\).
Averaging on smaller circles and passing by truncation bounds each half moment by the square root of twice its root count.
Subadditivity proves the normalized bound in C345 v902 (5), also for a constant.
The monomial shifts in \(D_c,f,Y_c\) contribute fixed bounded terms after division by the corresponding degree bounds \(2,2N,2N\).
Changing the denominator from \(2N\) to \(N\) costs only a constant.

Reciprocity permits using the roots themselves as the \(\beta_j\) in the factors \(1-\beta_jz\).
The sign in \(H=1-\partial F/(NF)\) follows from \(f=z^{-N}F\).
On the circle the reflection replaces the argument \(u=\beta_j z\) by \(1/\bar u\), so the summand becomes its negative conjugate and its imaginary part is unchanged.
Reality of \(f\) makes \(H\) purely imaginary there almost everywhere.
Thus \(|H|\le |G|\), while positive real part and \(G(0)=1\) give \(m(G)=0\) by the centered formula.
The same square root estimate for \(1/G\) bounds its boundary half moment by \(\sqrt2\), with bounded convergence at each truncation height away from finitely many exceptional points.
Applying \(\log(1+u)\ll u^{1/4}\) and Cauchy–Schwarz to the perturbation \((\partial D_c/D_c)/N\) gives the upper bound (1) uniformly in complex \(c\).

At a nonzero finite point the numerator \(f\partial Y_c-Y_c\partial f\) vanishes to order at least \((\operatorname{ord}Y_c-1)_+\).
Subtracting both denominator orders accounts for common zeros even after cancellation.
The annular formula follows by subtracting the two centered means, with no term at the origin because \(L_c(0)=1-1/N\ne0\).
The weight of a point on the inner circle is \(\log(1/r)\).
The total losses from \(f,D_c\) are at most \(\mu,\log(1/r)\) respectively, since \(F(0)=1\) and \(zD_c\) has at most one simple interior zero.

Reciprocity bounds every lift modulus between \(e^{-\mu}\) and \(e^\mu\), so every trace eventually has modulus at most three.
For \(|X|\ge6\), even \((|X|-3)^2>|X|\), and the root expansion of \(X(Q'+1)/(Q+X)\) has positive real part there.
Thus every repeated level root has modulus below six and each interior lift lies outside radius \(1/10\).
The interval of radii in the proof has length \(1/20>2/50\), so one can avoid the possible interior pole by \(1/50\).
On this circle the estimate for \(H-1\) is eventually below \(1/2\) and the additional term in \(L_c\) is uniformly \(O(1/N)\).
Consequently
\[
 m(L_c)\ge m_r(L_c)+E_c(Q)-\mu-\log(1/r),\qquad m_r(L_c)\ge-O(1).
\]
Together with (1) and the half moment this bounds both \(E_c(Q)\) and the integral of \(\log^-|L_c|\).
The identity for \(L_c f/Y_c\) bounds its positive logarithmic integral by the two derivative estimates, giving bounded positive logarithmic integrals first for \(f/Y_c\) and then for \(D_c/Y_c=1-f/Y_c\).
For a linear factor the difference between the upper bound \(\log 2+\log^+|\alpha|\) on its positive logarithm and its mean logarithm is \(\log 2\).
The two factors of \(zD_c\) therefore give (2) with no restriction on the moving level, even when \(\mu=0\).

### Critical values and the translated inner polynomial

In a counterexample sequence \(N=sn\) tends to infinity by the coefficient bounds at bounded degree and measure.
For a root of order \(j\) in the fiber over \(t\), the excess \((k_t+1)j-1\) is at least \(k_tj\).
Distinct critical points give disjoint fibers even at a shared critical value.
The nonnegative sums of quadratic depths therefore give (3), with no reality assumption on \(t\) and no requirement of distinct roots of \(S\).

The real argument for (4) uses only the reality of \(V\) and the coefficients of \(R=S'/s\).
Off the real zeros of \(RR'\), the decreasing direction of \(|R|\) reaches a finite endpoint by growth at infinity.
Every point of a segment on which \(|R|<1\) lies within unit distance of some complex root of the monic \(R\).
The total length on the line is at most \(2(s-1)\), even with overlaps.
Integrating \(sR\) to the endpoint gives the stated factor \(2s(s-1)\).
There are at most \(2s-3\) choices of endpoint, including the case \(s=2\) when \(R'=1\).
Each cost is controlled by (2) at \(c=S(a)\), giving (4) and hence \(J(R(V))=O(s)\).

For every critical point the centered derivative \(B_t\) has value one at zero and interior pole cost at most \(\Phi(t)\).
Its positive logarithmic integral is bounded by the half moment, so (3) bounds the negative one as well.
The common derivative cancels in \(B_t/B_{t_*}=(V-t_*)/(V-t)\).
Taking positive parts of the sum of logarithms costs \(O(s)\) since \(\sum k_t=s-1\).
Dividing by \(s-1\) is uniform for \(s\ge2\).
The resulting bound on \(J(V-t_*)\) bounds \(|\Im t_*|\) by reality of \(V\).
Translation by the nearest integer to \(\Re t_*\) leaves \(S\circ U\) unchanged and gives (5).

### Short presentations and the two degree regimes

For \(A=z^nV\) and \(1\), the joint height in C147 v199 is \(J(V)\).
I checked the current proof of its length bound directly.
The common outer denominator has value \(e^h\) at zero, and reflection of each interior root bounds the two quotients by one in the disk.
For a circle root the radial logarithm series converges in \(L^2\) by square summability of the reciprocal indices.
Parseval bounds the combined squared coefficient sum by two, and the first nonzero integer coefficient after clearing gives separation \(c=e^{-H}\) when \(h\le H\).
For a digit sum with squared weights \(v\), the second and fourth moments are at most \(M^2v\) and \(3M^4v^2\).
Rounding at \(q=c/4\) and comparing with weights \(e^{-tj^2}\) gives the two entropy bounds with \(t=M^{-2}\) and \(t=\log(1+1/v)\) respectively, since \(v\log(1+1/v)\le1\) for \(v>0\).
The zero variance case has entropy zero.
Polynomial growth of the iterated sumsets forces a step of growth at most \(3/2\) within a bound depending only on the number of large coefficients.
This permits choosing the next threshold before seeing the input.
Some intermediate band has energy at most \(\epsilon\), so the total entropy outside the enlarged shift set costs at most \(C_{q,M}|S|\epsilon\) in the notation of that proof.
Choosing \(M\) first and then \(\epsilon\) gives a collision by (5) there.
Restoring the discarded coefficients costs at most \(4M|S|t_{j+1}<c/2\) beyond \(q\), forcing the exact relation with both components nonzero and both lengths bounded independently of degree.

Removing the common initial monomial from \(B,C\) leaves \(B(0)=C(0)\ne0\).
Thus \(B-tz^nC\) has at most \(2L\) terms and supremum at least one for every complex \(t\), and \(C\) has the same lower bound.
The purely imaginary frequencies remove the exponential factor in BS13.
For \(k\ge2\) terms the sublevel probability is at most \(C_*u^{1/(k-1)}\) at height \(u\le1\), and one term has constant modulus.
Applying this at height \(Lu\) proves (6) with exponent \(1/(2L-1)\), using the trivial bound for \(Lu>1\).
The identity \(B=z^nVC\) also holds at common zeros.

C147 v198 (1) applies to \(W,1\) when \(W(0)=1\) and \(J(W)\le K\), since the required norm is \(2J(W)-m(W)\le2K\).
Every finite signed product there has logarithmic measure zero by additivity.
If \(s\) were bounded, the displayed expansion of \(C^sF\) would have at most \((s+3)L^s\) terms and integer coefficients with nonzero constant term.
Integrating the sublevel bound at \(e^{-v}\) bounds its negative logarithmic integral.
Since \(|C|\le L\), this bounds \(J(F)\) and contradicts \(F(0)=1\) and \(0<\mu\to0\).
Thus \(s\to\infty\).

When \(n\to\infty\), division in \(CA=B\) bounds each fixed initial coefficient of \(A\).
All lower powers of \(V\) in the lift start at degree at least \(n\), and \(N-1\ge n\).
Hence \(F\equiv A^s\bmod z^n\), also giving agreement of the Euler logarithmic derivatives through degree \(n-1\).
Dividing the fixed positive power sums by \(2N\) costs \(s/(2N)=1/(2n)\) times a bounded coefficient.
Every limit on the common compact annulus lies on the circle, so conjugation and qualitative trigonometric approximation identify Haar probability.

For bounded \(n\) one can fix \(n,U\) on a subsequence by integrality and the same division through \(2n\).
A degree \(d'\) irreducible factor has root height at most \(\mu/d'\), and growing degrees exclude repeated visits to any fixed finite subgroup.
Bil97 therefore applies in dimension one to the full orbits of growing degree, including torsion orbits.
For each bounded continuous test the error above a growing degree cutoff tends uniformly to zero on the tail, since a violating sequence would itself meet these hypotheses.
Finiteness at bounded degree allows diagonal limits of the degree fractions including repetitions.
Only cyclotomic factors can retain positive weight, since \(F(0)=1\) and a fixed positive measure would exceed \(\mu\) eventually.
The remaining mass is Haar by the cutoff argument.
Under the trace map even a branch point contributes two lifts counted with multiplicity.
Thus every atom of the trace limit comes from an exact fixed root with multiplicity of order \(N\) along this subsequence.

### Excluding atoms and obtaining uniform decay

The monic reversals for \(Q,Q+X\) first differ at degree \(N-1\), so the moments through \(N-2\) agree.
The fiber average of a polynomial is polynomial by the power sums for \(U-u\).
Both test degrees in the grouping identity are fixed, which permits replacing both occurrences of the measure for \(Q+X\) before passage to the limit.
For large \(|w|\) all fibers over the compact image are bounded uniformly, justifying summation of the resolvent series and the factor \(U'(w)/n\) in (7).
On \(\Im U(w)\ne0\) the two transforms are analytic, and a bounded component would give a strictly signed harmonic function with zero boundary values.
Each component therefore meets the region of equality at infinity.

At a root \(w_0\) of order \(e\) over an atom \(u_0\), the chosen ray makes \(|\Im U(w)|\) comparable to \(|w-w_0|^e\).
This bounds the ratio on the image side uniformly for real \(u\).
On the trace side the bound is \(1/|\sin\theta|\) for real \(w_0\), and the ratio tends uniformly to zero for nonreal \(w_0\).
The remaining derivative factor tends to \(e\), giving \(\lambda\{w_0\}=e\tau\{u_0\}/n\).
A nonreal point is thus impossible, and two distinct real points would both have to equal the same \(S_i(u_0)\) eventually.
A singleton fiber has order \(n\ge2\), forcing \(Q'(a)=-1\) and contradicting growing multiplicity.
This excludes all persistent weights and proves convergence in the bounded degree regime as well.

For a general equidistributed sequence as in (8), the two kernels for \(H\) and \(N^{-1}\log|F|\) are uniformly continuous on a common compact product for each \(r_1<1\) on the tail.
Their Haar means give \(H\to1\) and \(N^{-1}\log|F|\to0\) uniformly there.
For \(0<|z|\le r_1\) the lower bound \(Nr_1^{1-N}e^{-o(N)}/2\) for \(|z\partial f|\) diverges while \(|z\partial x|\le2\).
This rules out repeated roots at every level in the smaller disk.
With \(r_0<r_1\) fixed, a radius avoiding the single possible interior pole by \((r_1-r_0)/3\) gives \(L_c=1+o(1)\) there uniformly in \(c\).
The annular inequality and (1) bound the limiting supremum by \(\log(1/r_0)\) before \(r_0\) increases to one.
This proves (8) and then (9) by the separate nonnegative contributions in (3).

### Limiting potentials and exact equality

Integrating (6) at \(e^{-u}\) bounds the negative logarithmic integral uniformly in the center.
At least half the image mass lies in a fixed \([-M,M]\), giving \(\Phi_i(t)\ge\frac12\log(|t|/2)-O(1)\) for \(|t|>2M\), \(M\ge1\).
Thus (9) confines all critical points to a common disk.
Compactness gives a simultaneous subsequence, using the compactified line for \(\nu_i\).
Continuous cutoffs at twice the ball radius and half the tail threshold transfer (6) to \(\nu\), exclude mass at infinity and give nonatomicity.

Lower truncation at \(-K\) costs \(O(e^{-\eta K})\) uniformly in every complex center.
Upper truncation at \(K\) costs the same on compact center sets by the tail estimate.
For the energy the upper tail is bounded using the union of the two events where one variable exceeds \(e^u/2\) in modulus.
The doubly truncated kernel is bounded and Lipschitz in the center for fixed \(K\).
Finite nets, weak convergence and the uniform tails in the second variable give locally uniform convergence of the potentials and (10).
These bounds justify integration of both signs separately.
Nonnegativity and (9) force \(\Phi_\infty=0\) on the support of \(\sigma\).
For a nonreal center its potential strictly exceeds the finite potential at its real part, so this support is real.

If \(p(v_0)<0\) on the support of \(\nu\), even a value of \(-\infty\) admits a finite lower truncation with strictly negative integral.
On a small closed interval about \(v_0\) this truncated kernel gives a uniform upper bound for the untruncated averages against \(\sigma_i\), including complex critical points.
Monicity of \(S_i'/s_i\) gives the exponential bound on its modulus there.
The interval retains positive mass, so the negative logarithmic integral at \(c=S_i(v_0)\) grows at least as a positive constant times \(\epsilon(s_i-1)-\log(|I|s_i)\), contradicting (2).
Thus \(p\ge0\) on the support of \(\nu\).
The uniform ball bound and compact critical support give absolute integrability of the mixed kernel, whence \(\int p\,d\nu=\int\Phi_\infty\,d\sigma=0\).
On each real complementary interval the second derivative is strictly negative by differentiation away from the support.
Each interval has at most two zeros, and their countable union has zero \(\nu\)-mass.
Consequently \(\nu\) is concentrated where \(\Phi_\infty=0\), giving zero limiting energy.

For \(l\ge2\) the coefficients at \(\pm n_i l\) survive subtraction, giving \(D_{i,l}(0)=1\) and leading coefficient one.
Power invariance gives \(J(D_{i,l})\le\log2+2J(V_i)\), so a single gap from C147 v198 works for both indices.
For fixed \(i\) the relations on \((1,l)\) are multiples of \((-l,1)\).
Lawton's theorem applies to the nonzero Laurent difference with its zeros allowed, and the multiplicative limit is positive by finite logarithmic energy.
Thus each energy belongs to the same closed gap set before taking the subsequence limit in \(i\).
The energies eventually vanish exactly on that subsequence.

The image has full support on a nondegenerate interval.
Continuity and nonnegativity force the potential to vanish on the entire interval.
For length \(l_0\) the rescaled quadratic has two unit roots even at the endpoints, giving inner mean \(\log(l_0/4)\).
The bounded positive part and constant finite mean justify the interchange, so \(l_0=4\).
Monicity of \(U\) and \(C_n\) cancels the leading terms in \(U-b-C_n\), leaving degree below \(n\).
At the decreasing nodes the denominator signs are \((-1)^j\), so all contributions to the zero leading coefficient are nonpositive and must vanish.
This gives \(U=C_n+b\) with \(b\in\mathbb Z\), also after undoing the translation.

### Rotation, records and controls

For \(n\ge2\) a primitive \(\zeta\) differs from one, and \(n\mid N\) makes both \(z^N\) and \(V\) invariant under the rotation.
The coefficients of \(F(z)-F(\zeta z)\) at \(N-1,N+1\) are \(\zeta^{-1}-1,\zeta-1\), giving the stated sign and nonzero scalar.
The first two entries have equal nonzero constants and differ, and the third has positive order \(N-1\).
Every common root is among the two simple nonzero roots of \(D\), including when \(n=2\).
Each has order dividing \(2n\) as a root of unity.
Removing each common root once exhausts the gcd even if its multiplicity in one entry is larger.
The divisor has constant one and unit leading coefficient in the cyclotomic integer ring, so division preserves integrality and each first nonzero coefficient remains one.
The three distinct lines and their full relation survive division.
At every embedding the removed factors and the third quotient have measure zero, and rotation preserves the other two measures.
The maximum sum is exactly \(2\mu>0\), and the coefficients generate relative degree one over \(\mathbb Q(\mu_\infty)\).
C978 v8 (1) therefore contradicts \(2\mu\to0\) independently of both degrees and all coefficients.

Strict minima against all integer competitors force growing degree by finiteness at bounded degree.
Removing a zero root preserves measure, and a proper factorization would give a lower degree positive factor of measure at most the minimum.
The irreducible monic polynomial has no root \(0,1,-1\).
Below the strict Smyth threshold \(e^{m(P)}<\theta_0\), reciprocity gives constant one and inverse pairs of even total degree \(2N\).
The triangular basis \(1,C_1,\ldots,C_N\) gives a unique monic integral trace \(Q\).
Each root of its lift has absolute height \(m(P)/(2N)\) and growing degree, so Bil97 supplies the convergence needed for (8) on the unpadded trace.

For every allowed \(T\), including \(1\), the lift of \(QT\) is \(PT^\sharp\) with the same positive measure as \(P\).
On the tail \(W=QT+X\) is monic integral of degree at least two.
In a complex decomposition the affine normalization makes both maps monic and the inner constant zero.
At degrees \(sn-j\) for \(1\le j<n\), only \(U^s\) contributes and the new coefficient enters with multiplier \(s\).
This gives rationality by descent.
For any root \(y\) of the outer polynomial, the monic divisor \(U-y\) has algebraic integer coefficients because its roots form a sublist of those of \(W\).
The nonconstant coefficients of \(U\) are therefore integers, and successive subtraction of monic powers recovers integral outer coefficients.
The gap applies to the entire \(QT\) with one threshold independent of \(T\).
No equidistribution of the padded roots is required.

The zero example expands to \(z^{2sn}-z^{sn+1}-z^{sn-1}+1\), retaining common roots of both binomials.
For \(S=X^2-3\) the middle Laurent coefficient after squaring \(z^n+z^{-n}\) and subtracting three is \(-1\), giving the stated five terms.
The real test has value \(-1\) at zero and at \(1/n\) is at least \(2\cosh 2-2\cosh(1/2)-1>0\) for every \(n\ge2\).
This controls one exterior root approaching one while the gap controls the sum.
The comparison with C1005 v2 concerns the polynomial on its stated multiples of six.
A congruence modulo \(Q\) gives only \(m(P)+m(T^\sharp)\ge\delta\) by monic division and additivity.
The proof gives no bound forcing that cofactor cost to vanish and no unrestricted conclusion.

### Evidence and limits

I found the cited source evidence sufficient for the uses in this proof.
I checked the local passage records and their hypotheses without a new inspection of the original publications or an independent audit of their proofs.
Den09 supplies the normalization, and Hay59 supplies the centered calculation and boundary treatment.
The height division comes from Smy08.
The preliminary Tao11 nonnegative integration theorem supplies both orders on the sigma-finite products here.
Only qualitative approximation from Tao10 is used.
The statement checks for BS13, Bil97 and Lawton in Den09, the compactness argument in Wal18 and the recorded full inspection of Smy71 suffice at their indicated scopes.

I compared the selected decisions and relevant findings for the project inputs.
For C345 v902 and v952, C147 v198, C933 v35 and C978 v7 and v8, the mathematical prefixes ending with a single newline reproduce the applicable review digests.
R2671's condition on the later extraction is met by the identical mathematical prefix selected in C978 v7 and reviewed in R2670.
For C147 v199 that prefix has SHA-256 4F66D256A5C10EE64A861A1EBF380A75C87D14671735031CC169FAFAA9F34507, which differs from the digest in R1473.
R2109 also recorded this discrepancy.
The direct check above covers the present pair estimate without assuming byte identity or extending R1473 to a changed input.
I used the remaining accepted input theorems at their checked interfaces and did not repeat their entire dependency chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G1019_v1.md#origin) | I checked the change from a complete inverse image to the fixed point equation and the role of the earlier argument. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1019_v1.md#statement) | I checked the normalization, both degree restrictions, the uniform gap, every complex level and simultaneous padding. |
| [Finding](#finding) | [Circle derivatives](../../claims/Yin_C_G1019_v1.md#circle) | I checked reflection, boundary singularities, half moments and the uniform upper bound (1). |
| [Finding](#finding) | [Level counts](../../claims/Yin_C_G1019_v1.md#levels) | I checked common zeros, both branch points, the annular lower bound and both estimates in (2). |
| [Finding](#finding) | [Critical fibers](../../claims/Yin_C_G1019_v1.md#inner) | I checked disjoint fibers, complex roots, the real segment estimate and the integer translation in (3)–(5). |
| [Finding](#finding) | [Uniform tails](../../claims/Yin_C_G1019_v1.md#tails) | I checked the two bounds (6), the constant term condition and the exclusion of bounded outer degree. |
| [Finding](#finding) | [Root probabilities](../../claims/Yin_C_G1019_v1.md#moments) | I checked the fixed moments and the degree fractions for every irreducible factor with repetitions. |
| [Finding](#finding) | [Atoms](../../claims/Yin_C_G1019_v1.md#atoms) | I checked polynomial tests, analytic continuation of (7), every complex point of the fiber and the singleton contradiction. |
| [Finding](#finding) | [Uniform decay](../../claims/Yin_C_G1019_v1.md#uniform) | I checked compact convergence, exclusion of interior repeated roots and the order of the limits in (8) and (9). |
| [Finding](#finding) | [Potentials](../../claims/Yin_C_G1019_v1.md#limits) | I checked tightness, truncation errors for both signs, (10) and the real support of the limiting critical measure. |
| [Finding](#finding) | [Vanishing energy](../../claims/Yin_C_G1019_v1.md#support) | I checked the derivative bound on an interval, the mixed integral and the countable exceptional zero set. |
| [Finding](#finding) | [Image interval](../../claims/Yin_C_G1019_v1.md#interval) | I checked fixed-input specialization, the common gap, the arcsine average and interpolation. |
| [Finding](#finding) | [Cyclotomic rotation](../../claims/Yin_C_G1019_v1.md#rotation) | I checked the scalar, common multiplicities, integrality, relative degree and the sum at every embedding. |
| [Finding](#finding) | [Padded records](../../claims/Yin_C_G1019_v1.md#records) | I checked the reduction, convergence for the original lift and integral descent for arbitrary padding. |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G1019_v1.md#examples) | I checked both expansions and the sign change for every allowed inner degree. |
| [Finding](#finding) | [Cofactor](../../claims/Yin_C_G1019_v1.md#scope) | I checked the additive bound and the limit of the inference from divisibility. |
| [Finding](#finding) | [C345 v952 lift](../../claims/Yin_C_G0345_v952.md#statement) | I used the reciprocal quadratics and trace basis and checked the different hypotheses of the earlier composition theorem. |
| [Finding](#finding) | [C345 v902 derivatives](../../claims/Yin_C_G0345_v902.md#derivatives) | I verified (5) for arbitrary complex coefficients and degree bounded by the normalizing parameter. |
| [Finding](#finding) | [C147 v199 pair](../../claims/Yin_C_G0147_v199.md#height) | I checked (1)–(2) for the integral pair consisting of the translated lift and one. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the common denominator, squared coefficient bound and first nonzero integer coefficient. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the two moment bounds and the order of choices in (4)–(5). |
| [Finding](#finding) | [C147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | I checked the sumset bound and the choice of thresholds before fixing the input. |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | I checked the entropy deficit and the uniform error on restoring the discarded coefficients. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | I checked the constant-one condition and the fixed norm bound for the lift and every specialized difference. |
| [Finding](#finding) | [C345 v952 difference](../../claims/Yin_C_G0345_v952.md#difference) | I checked the two extreme coefficients and the single closed set containing all fixed-input limits. |
| [Finding](#finding) | [C345 v952 interval](../../claims/Yin_C_G0345_v952.md#interval) | I checked the length normalization, endpoint multiplicities and alternating interpolation. |
| [Finding](#finding) | [C978 v8 three polynomials](../../claims/Yin_C_G0978_v8.md#statement) | I checked every hypothesis of (1) at relative degree one and the maximum over embeddings. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all degree competitors, irreducibility, reciprocity and parity. |
| [Finding](#finding) | [C345 v952 descent](../../claims/Yin_C_G0345_v952.md#records) | I checked the descent calculation for a monic integral composite with arbitrary root multiplicities. |
| [Finding](#finding) | [C1005 v2 example](../../claims/Yin_C_G1005_v2.md#statement) | I compared the five coefficients on the specified multiples of six solely to identify the example. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the total measure convention and the unrestricted quantifiers solely to delimit this finding. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention in section 1 of the first preprint version. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from the centered formula with monomials removed and the leading coefficient retained. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, section 1.2, formula (1.2) for both radii, boundary zeros and subtraction for poles. |
| [Finding](#finding) | [Tao11 U001 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | I checked the majorants for the truncated boundary values and both ratios in the atom argument. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 on the full period with purely imaginary frequencies and measurable sublevel sets. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | I checked Proposition 7.2.4 on the annulus, the critical disk and the compactified line. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | I used only the qualitative approximation in the proof of Proposition 9. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree divisor in absolute height and the measure-one criterion with repeated factors. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked Theorem 1.1 in dimension one for growing factor degrees and for the irreducible records. |
| [Finding](#finding) | [Tao11 U001 integration](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 for the layer integrals and both orders after separating signs. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Lawton’s theorem as stated in Theorem 14 on page 12 for a fixed Laurent difference allowing zeros. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality on printed page 169 and the exclusions of zero and one. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded proof coverage on printed pages 169–175 and the endpoint qualification. |
| [Finding](#finding) | [C345 v902 decision](../../claims/Yin_C_G0345_v902.md#decision-rotation-wronskian) | I confirmed the selection of the derivative argument. |
| [Finding](#finding) | [R1493](Yin_R_G1493_v1.md#finding) | I compared the reflection signs and the half moment for constants and variable degrees. |
| [Finding](#finding) | [C345 v952 decision](../../claims/Yin_C_G0345_v952.md#decision-monic-trace-rigidity) | I checked the selection of the difference, interval and descent arguments. |
| [Finding](#finding) | [R2109](Yin_R_G2109_v1.md#finding) | I compared these three calculations and the recorded qualification on the C147 v199 digest. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | I checked the selected uniform pair estimate. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | I compared the separation and collision reasoning at the current mathematical scope subject to the digest qualification above. |
| [Finding](#finding) | [C147 v198 decision](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons) | I checked the selection of (1) with a fixed norm bound. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | I checked coverage of the qualitative comparison for constant-one pairs. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the reduction for strict minima. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the degree and reciprocity arguments for the record reduction. |
| [Finding](#finding) | [C978 v8 decision](../../claims/Yin_C_G0978_v8.md#decision-gap) | I checked the conductor-independent conclusion and the resolution of the extraction condition. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | I checked coverage of the normalized triple and the exact condition on the earlier extraction. |
| [Finding](#finding) | [C978 v7 decision](../../claims/Yin_C_G0978_v7.md#decision-increase) | I verified the selection of the matching extraction and simultaneous substitutions required by R2671. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | I checked the matching reviewed digest and coverage of rank increase and simultaneous substitutions. |
