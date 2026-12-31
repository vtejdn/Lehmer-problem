---
author: Yin
---

# Independent review of the Mahler measure gap for fixed points of compositions

## Finding

At 2026-12-31T12:43 UTC I found no mathematical gap in the full argument of [C1019 v1](../../claims/Yin_C_G1019_v1.md#statement) for Sheng Yin.
The reviewed working file has SHA-256 `46E9C3DEA173A48B0F3788D45588A229DF248EAD8A663DCE6A79C3D37E7E1D87`.
For monic integral maps of any degrees \(s,n\ge2\), the complete lift has logarithmic measure in \(\{0\}\cup[\delta,\infty)\) for a single absolute \(\delta>0\).
For any shrinking sequence of strict records the excess tends to zero uniformly in the complex level, and on a single tail the asserted indecomposability holds for every allowed padding polynomial.

I worked in a separate Codex context outside proof development.
The assignment supplied the fixed candidate, the questions to check and project context including earlier adoptions on other claims.
I received no previous finding on this candidate or discussion of its development.
I formed my initial finding from the proof and the relevant mathematical texts with assessment histories withheld.
I then compared the selected input decisions, review evidence and cited source accounts at the interfaces used below.

### Logarithmic derivatives and coincident roots

For real monic \(Q\) of degree \(N\to\infty\) with \(\mu=m(Q^\sharp)\to0\), the circle estimates also allow \(\mu=0\).
For each trace root the reciprocal quadratic contributes exactly the depth of its open disk root, with contribution zero when both lifts lie on the circle.
This accounts for multiplicity, including the doubled lift at either branch point.
The product is reciprocal with constant one, so inversion permutes the roots used as the parameters in the factors of \(F\).
On the circle reflection sends a changed summand of \(H\) to its negative conjugate and preserves its imaginary part.
Reality of \(f\) there makes \(H\) purely imaginary off a finite set, giving \(|H|\le |G|\).
Positive real part and \(G(0)=1\) give \(m(G)=0\) by centered Jensen applied to numerator and denominator.
Boundary zeros and poles have integrable logarithms.
The analytic square root of \(1/G\) lies in the sector of half angle \(\pi/4\), so its real part controls its modulus with factor \(\sqrt 2\).
Averaging at smaller radii and passing first with a fixed truncation gives the required inverse half moment.
In C345 v902 the two reflected sums have center values equal to their root counts, whose sum is at most the degree bound.
This gives the absolute half moment also for \(zD_c,F,z^NY_c\), with the monomial shifts adding bounded normalized constants.
Cauchy–Schwarz on the two quarter powers therefore costs \(O(N^{-1/4})\) in (1), uniformly in \(c\).

At a nonzero interior point put \(h=\operatorname{ord}Y_c\).
Both terms of \(f\partial Y_c-Y_c\partial f\) vanish to order at least \((h-1)_+\).
Division costs at most the sum of the orders of \(D_c\) and \(f\), even at a common zero of all three functions.
The center contributes nothing since \(L_c(0)=1-1/N\ne0\).
Subtracting the two Jensen formulas caps each interior depth at \(\log(1/r)\), including equality at the inner radius.
The loss from \(f\) is at most \(\mu\) by \(F(0)=1\).
The reciprocal quadratic \(zD_c\) has at most one open disk root and it is simple, giving loss at most \(\log(1/r)\).

Reciprocity bounds every lift modulus between \(e^{-\mu}\) and \(e^\mu\), so eventually all trace roots have modulus at most three.
For \(|X|\ge6\) the product bound \((|X|-3)^N>|X|\) excludes zeros of \(Q+X\), and the positive real part of its scaled logarithmic derivative excludes zeros of \(Q'+1\).
This controls repeated roots at every level and puts their interior lifts beyond \(1/10\).
One endpoint of \([1/20,1/10]\) is at least \(1/40\) from the possible exceptional modulus.
There \(H\) stays within \(1/2\) of one and \(\partial D_c/D_c\) is uniformly bounded.
Consequently \(m(L_c)-m_r(L_c)\ge E_c(Q)-\mu-\log(1/r)\).
Combining (1) with the lower bound on \(m_r(L_c)\) gives both \(E_c=O(1)\) and \(m(L_c)\ge-O(1)\).
The half moment now bounds the negative logarithmic integral of \(L_c\) by subtraction.
The difference \(\partial D_c/D_c-\partial Y_c/Y_c\) equals \(N(f/Y_c)L_c\), so after division by \(N\) it controls the positive logarithm of \(f/Y_c\) in the integral.
Passing to \(1-f/Y_c\) costs at most \(\log 2\), and the two linear factors of \(zD_c\) cost at most \(2\log 2\) in negative logarithm by their individual means.
This proves both uniform estimates in (2).

### Critical values and bounds independent of the two degrees

A sequence contradicting the gap has \(N=sn\to\infty\) by the integer coefficient bounds at bounded degree and measure.
For a root of order \(j\) in \(U-t\) the excess above \(S(t)\) is \((k_t+1)j-1\ge k_tj\).
Distinct critical points give disjoint fibers even at a shared critical value, and nonreal points have the same multiplicity calculation.
Thus (3) bounds each nonnegative \(\Phi(t)\) and gives \(m(R(V))=O(s)\) for the monic \(R=S'/s\).

For real \(v\) with \(0<|R(v)|<1\), the direction of decrease on a component cut out by \(RR'\) ends at a finite endpoint \(a\) because \(|R|\) grows at infinity.
A point already at an endpoint needs no motion.
The segment lies in the unit disks about the complex roots of \(R\), so its length is at most \(2(s-1)\).
Integration gives \(|S(v)-S(a)|\le 2s(s-1)|R(v)|\).
Taking negative logarithms permits a single additive \(\log(2s^2)\) and a sum over at most \(2s-3\) fixed real endpoints, each controlled by (2).
This includes \(s=2\), when \(R'\) is constant.
Hence (4) and \(J(R(V))=O(s)\) hold without a separation hypothesis.

The disk poles of \(B_t\) cost at most \(\Phi(t)\) and \(B_t(0)=1\), so \(m(B_t)\ge-\Phi(t)\).
The half moment controls the positive logarithm and hence both logarithmic parts have bounded integrals at every critical point.
The ratio \(B_t/B_{t_*}=(V-t_*)/(V-t)\) has the stated orientation.
Summing with weights \(k_t\) and dividing by \(s-1\) costs only a bounded factor since \(s/(s-1)\le2\).
Reality gives \(\log^+|\Im t_*|\le J(V-t_*)\), and subtracting the nearest integer to the real part preserves the composition and gives (5).

### Short presentations and the two uses of a positive lower bound

The pair \(A=z^nV,1\) has height \(J(V)\) in C147 v199.
With a single final LF, the 10,880 bytes before the assessment of that input give SHA-256 `4F66D256A5C10EE64A861A1EBF380A75C87D14671735031CC169FAFAA9F34507`, which differs from the digest in R1473.
I verified the current proof of (2) there directly and compared the relevant checks in R1473 and R2109.
For height at most \(H\), division by the common analytic denominator separates a surviving integral coefficient by \(c=e^{-H}\), and the disk bounds give total squared coefficient weight at most two.
The fourth moment bound \(3M^4v^2\) makes the rounding entropy \(O_{q,M}(v)\) at small weights since \(v\log(1+1/v)\le1\).
The threshold band of weight at most \(\epsilon\) therefore costs at most \(C_{q,M}|S|\epsilon\) outside the enlarged shift set.
Inside it at most \(3|S|/2\) coordinates each cost at most \(\log M+C_q\).
Choosing \(M\) then \(\epsilon\) forces a collision by (5) there.
The polynomial growth bound on iterated sumsets fixes the shift size bound before the next threshold is chosen.
The restored error is at most \(q+4M|S|t_{j+1}<c\), so the relation is exact with two nonzero components of uniformly bounded length.
This verifies the needed implication independently of the earlier byte discrepancy.

Removing common initial powers gives \(B(0)=C(0)\ne0\).
The test \(B-tz^nC\) has at most \(2L\) terms and supremum at least one from its constant coefficient, for every complex \(t\).
On the small-value set its modulus is at most \(Lu\), and on the large-value set \(|C|\le Lu\).
The measurable-set bound in BS13 has exponential factor one for all these frequencies.
The one-term case has constant modulus and \(Lu>1\) only enlarges the implied constant in (6).

For every integer polynomial \(W\) with \(W(0)=1\) and \(J(W)\le K\), the pair \(W,1\) meets the norm bound \(2K\) of C147 v198 since the norm equals \(2J(W)-m(W)\).
Below its strict measure threshold the finite signed binomial product has mean logarithm zero by additivity, including after cancellation.
Equality at the threshold is allowed in the closed upper interval.
If \(s\) were bounded, the displayed expansion of \(C^sF\) would have a bounded number of terms regardless of the sizes of the outer coefficients.
Its integral coefficients and nonvanishing give supremum at least one, so integration of the sublevel bound gives a bounded negative logarithmic integral.
Since \(s\log^+|C|\le s\log L\), this bounds \(J(F)\) and contradicts \(0<\mu\to0\).
Thus \(s\to\infty\).

### Varying root distributions and the atom test

On the compact annulus the limiting probabilities are supported on the circle.
For \(n\to\infty\), division by \(C\) with \(|C(0)|\ge1\) bounds each fixed initial coefficient of \(A\).
The terms of \(F-A^s\) start in degree at least \(n\), including the correction of order \(sn-1\).
Euler differentiation and division by series with constant one preserve this congruence.
Each fixed positive root moment after normalization is \(O_{j,L}(s/(2N))=O_{j,L}(1/n)\).
Conjugation on the limiting circle and qualitative trigonometric approximation identify Haar probability.

For bounded \(n\) the same coefficient bounds and integrality allow fixed \(n,U\) on a subsequence.
Every irreducible monic factor of degree \(d'\) has root height at most \(\mu/d'\).
Growing degrees ensure strictness in the one-dimensional torus, even for torsion points of growing order.
For a fixed bounded continuous test a failure of uniform approximation by Haar among growing degrees would select a sequence contradicting Bil97.
Bounded degrees leave only finitely many factors at each cutoff.
Diagonal limits of their degree fractions have sum at most one, and replacing the larger degrees by Haar then sending the cutoff to infinity gives the claimed mixture.
A positive fixed fraction forces zero measure and hence a cyclotomic factor since \(F(0)=1\).
The Haar image under \(x\) has no atoms.
Each atom of the trace limit therefore requires an exact fixed root of \(Q\) with multiplicity bounded below by a positive multiple of \(N\) on this same subsequence, including at the branch points.

The reversed polynomials for \(Q,Q+X\) agree modulo \(z^{N-1}\), giving equality of polynomial moments through degree \(N-2\).
Both \(B_0\) and \(M_{B_0}\circ U\) have fixed degree by the monic fiber power sums.
Thus the fiber identity passes to \(\lambda\) without any assumption of weak convergence for the roots of \(Q+X\).
The fibers above \(U([-2,2])\) are uniformly bounded, so the Cauchy series at infinity sums termwise with the factor \(1/n\) in (7).
A bounded component of \(\Im U\ne0\) would contradict the maximum principle with zero boundary data.
Each component consequently meets the exterior region of convergence, and both sides are analytic there and throughout that component.

For \(u_0=U(a)\) at an atom, a ray at any order-\(e\) preimage \(w_0\) can avoid the finitely many forbidden angles.
Along it \(|\Im U(w)|\) is bounded below by a positive multiple of \(|w-w_0|^e\).
The right-hand ratio in the proof is uniformly bounded for all real \(u\), and the logarithmic derivative contributes exactly \(e\).
The left-hand ratio is bounded by \(1/|\sin\theta|\) at a real preimage and tends uniformly to zero at a nonreal one.
Bounded convergence thus forces \(\lambda\{w_0\}=e\tau\{u_0\}/n>0\), excluding nonreal preimages.
Two distinct real preimages would both have to equal the same \(S_i(u_0)\) eventually.
A singleton fiber has order \(n\ge2\), giving \(Q_i'(a)=-1\) and excluding growing multiplicity.
This eliminates every fixed positive fraction and completes the subsequence argument.

### Uniform excess and the limit of the logarithmic energies

On \(|z|\le r_1<1\) the kernels for \(H\) and \(\log|F|/N\) are continuous on a common compact product on the tail.
A finite net and their Haar means give \(H\to1\) and \(\log|F|/N\to0\) uniformly.
Thus \(|z\partial f|\ge Nr_1^{1-N}\exp(-o(N))/2\) for \(0<|z|\le r_1\), excluding cancellation with \(|z\partial x|\le2\) at any repeated root of \(Y_c\).
Choosing the radius away from the single possible interior pole for each \(c\) in the same fixed interval \([r_0,r_1]\) gives \(m_r(L_c)=o(1)\) uniformly.
Every contributing lift now has its full depth in the annular sum.
The remaining upper bound in the limit is \(\log(1/r_0)\), which can be made arbitrarily small after fixing the radii and taking the limit in \(N\).
This proves (8) and hence (9) by (3).

Integrating (6) at \(u=e^{-v}\) bounds \(\int\log^-|y-t|\,d\nu_i(y)\) uniformly in \(i,t\).
A common interval \([-M,M]\) carries at least half the mass, so the positive part for \(|t|>2M\) contributes at least \(\tfrac12\log(|t|/2)\).
Together with (9) this confines every critical point to one disk.
Compactness gives simultaneous subsequential limits there and on the compactified line.
Continuous cutoffs transfer both bounds in (6), exclude mass at infinity and leave \(\nu\) nonatomic.
For bounded continuous tests on the line, truncating the tails gives ordinary weak convergence.
The lower logarithmic truncation error is \(O(e^{-\eta K})\) uniformly in the center, and the same upper error holds on compact sets of centers.
For the double integral the upper error follows by the union bound at \(e^u/2\) in either variable.
With fixed truncations a finite net in the center gives compact uniform convergence and tightness controls the remaining outer tails.
These bounds justify both orders of integration and (10) with both laws varying.

Continuity and (9) put the support of \(\sigma\) in the zero set of \(\Phi_\infty\).
Strict increase over the real projection at every nonreal point forces that support to be real.
If \(p(v_0)<0\) on the support of \(\nu\), even at value \(-\infty\), a fixed lower truncation still has strictly negative integral there.
Uniform convergence of this truncated potential on a small interval gives \(|S_i'|\le s_i e^{-\epsilon(s_i-1)}\) throughout it, allowing complex critical points before the limit.
The interval retains positive mass bounded away from zero.
At \(c_i=S_i(v_0)\) the integral in (2) is at least \(\nu_i(I)[\epsilon(s_i-1)-\log(s_i|I|)]\), a contradiction.
This proves \(p\ge0\) on the image support.
The mixed logarithm is absolutely integrable by (6) and compact critical support, so \(\int p\,d\nu=\int\Phi_\infty\,d\sigma=0\).
On each complementary real interval of the critical support, \(p''<0\) permits at most two zeros.
Countability and absence of atoms concentrate \(\nu\) on the critical support, giving \(\mathcal E(\nu)=0\).

### From the closed gap to the rotation identity

For every \(l\ge2\) the extreme coefficients of \(D_{i,l}\) survive and equal one.
The bound \(J(D_{i,l})\le\log2+2J(V_i)\) permits a single threshold from C147 v198 for all \(i,l\) on the tail.
For fixed \(i\) the Laurent difference is nonzero and has finite logarithmic integral by the energy estimates.
The relations of \((1,l)\) are multiples of \((-l,1)\), so Lawton's theorem including zeros gives a positive multiplicative limit with logarithm \(\mathcal E(\nu_i)\).
The closed set \(\{0\}\cup[\delta_*,\infty)\) contains each such limit in logarithmic units.
Only then does (10) force exact zero eventually on the subsequence.

Full support and nonnegativity give \(\Phi_i=0\) everywhere on the closed image interval.
For its length \(l_0\) and midpoint \(b\), the inner arcsine average equals \(\log(l_0/4)\) by the scaled reciprocal quadratic, also at both endpoints.
The bounded positive part and constant finite mean give absolute integrability, so averaging in the other order forces \(l_0=4\).
The decreasing interpolation nodes give denominator signs \((-1)^j\).
Every interpolation summand for the coefficient of \(X^n\) in \(U-b-C_n\) is nonpositive.
Monicity makes their sum zero, forcing all \(n+1\) values to vanish.
Comparison of coefficients and reversal of the integer translation preserve \(U=C_n+b\) with integral \(b\).
These steps of C345 v952 use the estimates established here and require no restriction on the number of distinct roots of \(S\).

Since \(n\mid N\), the difference \(F(z)-F(\zeta z)\) is exactly \((\zeta^{-1}-1)z^{N-1}(1-\zeta z^2)\).
The scalar is nonzero even for \(n=2\).
The first two entries have equal constant one and are distinct, while the third has positive order and initial coefficient one.
For the third entry \(D=z^{N-1}(1-\zeta z^2)\), the only possible common zeros satisfy \(\xi^2=\zeta^{-1}\) and are simple in the third entry.
Removing one factor \(1-z/\xi\) for each actual common zero therefore removes the entire gcd, including when a shared zero is multiple in the first two entries.
The divisor has constant one and unit leading coefficient over the integers of \(\mathbb Q(\mu_{2n})\).
Division preserves integrality, all three initial coefficients, nonproportionality and the relation with three nonzero scalars.
Every embedding preserves the zero measures of the divisor and third entry and gives measures \(\mu,\mu\) for the other two by rotation.
The maximum of the sums for the quotients is exactly \(2\mu>0\).
Their joint relative degree over the field of all roots of unity is one, so C978 v8 gives \(2\mu\ge\epsilon_1\) independently of the conductor.
This contradicts the assumed sequence.

### Records, arbitrary padding and examples

The minimum through each degree is attained by coefficient finiteness at the ceiling \(\log 2\).
A shrinking sequence of strict records must have degrees tending to infinity.
A zero root could be removed and a proper factorization would yield a positive lower-degree competitor by additivity.
Below \(\log\theta_0\) the monic irreducible polynomial meets Smyth's strict hypothesis at a root distinct from zero and one.
Reciprocity gives constant one and inverse pairs without fixed points, since neither sign of one can be a root.
The basis \(1,C_1,\ldots,C_N\) gives the unique monic integral trace of degree \(N=d/2\).
Its lift has the full orbit law of an algebraic integer of height \(m(P)/(2N)\), so Bil97 gives the hypothesis of (8) directly for the unpadded trace.

For \(W=QT+X\) the degree is \(N+\deg T\) on this tail and the leading coefficient is one, including for \(T=1\).
Normalizing a complex decomposition fixes the inner constant at zero and both leading coefficients at one.
For \(1\le j<n\), the degree \(sn-j\) exceeds \((s-1)n\), and the only new coefficient in \(U^s\) has multiplier \(s\).
The resulting induction gives rational coefficients.
For any outer root \(y\), the monic factor \(U-y\) has algebraic integer coefficients because its roots, with multiplicities, come from \(W\).
All nonconstant coefficients of \(U\) are therefore integers, and descending subtraction of monic powers recovers integral \(S\).
The lift of \(S\circ U-X=QT\) is \(PT^\sharp\) with positive measure \(m(P)\).
Once \(m(P)<\delta\), this excludes every such decomposition simultaneously, with no bound on the degree or multiplicities of \(T\) and no equidistribution requirement on the padded roots.

The Chebyshev composition gives exactly \((z^{sn-1}-1)(z^{sn+1}-1)\), retaining common roots.
For \(S=X^2-3\) the five terms agree with C1005 v2 on its specified indices.
For all \(n\ge2\) the real test has value \(-1\) at zero and value at least \(2\cosh 2-2\cosh(1/2)-1>0\) at \(1/n\).
One exterior root tending to one is consistent with the total gap.
Divisibility alone gives only \(m(T^\sharp)\ge\delta-m(P)\) for the resulting cofactor.
The proof gives no construction with small cofactor and no verdict on the unrestricted Task.

### Evidence and limits

I checked the cited project results at their selected versions and the applicable findings listed below.
R2671 made its conclusion for C978 v8 conditional on the extraction in C978 v7.
The mathematical prefix of v7 through its last sentence with one final LF reproduces the same SHA-256 in R2670 and R2671.
The selected decision in v7 adopts R2670 for the strict rank increase, generation and simultaneous substitutions, discharging that condition in v8.
I relied on the reviewed input theorems at these scopes without a new review of their entire transitive proofs.

I found the recorded sources sufficient for the uses here.
I used the cited local inspections without rereading the external originals or independently auditing their proofs.
The root sum follows from the real centered formula in Hay59 with the measure convention of Den09.
Tao11 supplies both orders for nonnegative parts and bounded convergence on probabilities.
The duplicated order in the preliminary signed display and the disputed approximation rate in Tao10 are unnecessary.
The specialization input is the full statement recorded in Den09, including polynomials with zeros.
This is an intermediate proof review and supplies no formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proof setting](../../claims/Yin_C_G1019_v1.md#origin) | I checked the distinction between a complete inverse image and a fixed point equation. |
| [Finding](#finding) | [C1019 v1 statement](../../claims/Yin_C_G1019_v1.md#statement) | I checked the total measure, both degree ranges, uniform level limit and simultaneous padding quantifier. |
| [Finding](#finding) | [Circle estimate](../../claims/Yin_C_G1019_v1.md#circle) | I checked reflection, boundary singularities, the inverse half moment and (1). |
| [Finding](#finding) | [All levels](../../claims/Yin_C_G1019_v1.md#levels) | I checked local orders, capped Jensen weights, the exceptional radius and both bounds in (2). |
| [Finding](#finding) | [Critical values](../../claims/Yin_C_G1019_v1.md#inner) | I checked fiber multiplicities, the estimate for the outer derivative and the translation in (3)–(5). |
| [Finding](#finding) | [Small and large values](../../claims/Yin_C_G1019_v1.md#tails) | I checked the sparse tests, (6), the fixed height gap and escape of the outer degree. |
| [Finding](#finding) | [Lifted roots](../../claims/Yin_C_G1019_v1.md#moments) | I checked both inner degree regimes and the limiting fractions of repeated factors. |
| [Finding](#finding) | [Trace atoms](../../claims/Yin_C_G1019_v1.md#atoms) | I checked the moment transfer, continuation of (7) and all real and nonreal fiber cases. |
| [Finding](#finding) | [Uniform excess](../../claims/Yin_C_G1019_v1.md#uniform) | I checked the common annulus argument for (8) and the critical point implication (9). |
| [Finding](#finding) | [Varying probabilities](../../claims/Yin_C_G1019_v1.md#limits) | I checked compactness, truncation, (10) and the reality of the limiting critical support. |
| [Finding](#finding) | [Support and energy](../../claims/Yin_C_G1019_v1.md#support) | I checked the varying level contradiction, mixed integrability and concentration on the zero set. |
| [Finding](#finding) | [Exact vanishing](../../claims/Yin_C_G1019_v1.md#interval) | I checked the order of the limits, closed interval endpoints and interpolation. |
| [Finding](#finding) | [Rotated polynomials](../../claims/Yin_C_G1019_v1.md#rotation) | I checked the scalar, common orders, integral quotients, relative degree and exact embedded cost. |
| [Finding](#finding) | [Padded traces](../../claims/Yin_C_G1019_v1.md#records) | I checked the strict record reduction, descent and one tail for all permitted factors. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1019_v1.md#examples) | I checked both lifts and the sign change for every inner degree at least two. |
| [Finding](#finding) | [Cofactor](../../claims/Yin_C_G1019_v1.md#scope) | I checked the implication of mere divisibility and its limitation. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted alternatives only. |
| [Finding](#finding) | [C345 v952](../../claims/Yin_C_G0345_v952.md#statement) | I checked the reciprocal lift and the distinction from rigidity for a complete inverse image. |
| [Finding](#finding) | [C345 v952 difference](../../claims/Yin_C_G0345_v952.md#difference) | I checked the fixed Laurent polynomial and the common closed gap under specialization. |
| [Finding](#finding) | [C345 v952 interval](../../claims/Yin_C_G0345_v952.md#interval) | I checked the scaled quadratic and equality in the monic interpolation bound. |
| [Finding](#finding) | [C345 v952 descent](../../claims/Yin_C_G0345_v952.md#records) | I checked the normalization and integrality argument for arbitrary monic integral input. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all degree competitors and the reduction through reciprocity and parity. |
| [Finding](#finding) | [C345 v902](../../claims/Yin_C_G0345_v902.md#derivatives) | I checked (5) for arbitrary complex coefficients and the actual degree normalizations. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | I checked (1) and (2) for the integral lift paired with one. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked disk majorization, the square sum and coefficient separation. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked both rounding bounds and the order of choices. |
| [Finding](#finding) | [C147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | I checked uniform size and the low energy band. |
| [Finding](#finding) | [C147 v199 relation](../../claims/Yin_C_G0147_v199.md#collision) | I checked the entropy deficit and restoration of all coefficients. |
| [Finding](#finding) | [C147 v198](../../claims/Yin_C_G0147_v198.md#gap) | I checked the constant-one comparison at fixed norm bound for the lift and the integral differences. |
| [Finding](#finding) | [C978 v8](../../claims/Yin_C_G0978_v8.md#statement) | I checked every hypothesis of (1) at relative degree one and its conductor independence. |
| [Finding](#finding) | [C978 v8 decision](../../claims/Yin_C_G0978_v8.md#decision-gap) | I checked the selected resolution of the extraction condition. |
| [Finding](#finding) | [C978 v7](../../claims/Yin_C_G0978_v7.md#statement) | I checked the version and the required strict increase and generation in the extraction. |
| [Finding](#finding) | [C978 v7 substitutions](../../claims/Yin_C_G0978_v7.md#cone) | I checked the simultaneous scope of the concluding substitutions used in v8. |
| [Finding](#finding) | [C978 v7 decision](../../claims/Yin_C_G0978_v7.md#decision-increase) | I checked adoption of the matching independent extraction review. |
| [Finding](#finding) | [C1005 v2](../../claims/Yin_C_G1005_v2.md#statement) | I compared only the five-term polynomial for sufficiently large multiples of six. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm of v1, §1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with the leading coefficient and boundary zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR edition, Part I, §1.2, (1.2) for the real centered formula at both radii. |
| [Finding](#finding) | [Tao11 U001 convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | I checked the preliminary Theorem 1.4.49 and Remark 1.4.50 for truncations and bounded ray limits. |
| [Finding](#finding) | [Tao11 U001 integration](../literature/Tao11/Yin_U001.md#fubini) | I checked preliminary Theorem 1.7.15 for both orders with nonnegative Borel integrands. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 on printed page 556 for measurable sets and arbitrary imaginary frequencies. |
| [Finding](#finding) | [Wal18 U001](../literature/Wal18/Yin_U001.md#wal18-u001) | I checked Proposition 7.2.4 for probabilities on compact metric spaces, including the compactified line. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | I used only qualitative approximation from the proof of Proposition 9. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked absolute height and the measure-one characterization with multiplicity in v2. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked Theorem 1.1 on full orbits in dimension one with bounded continuous tests. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Lawton’s limit in Theorem 14 of v1 for each fixed Laurent difference including zeros. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published strict bound on page 169 and the exclusions of zero and one. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded proof inspection on pages 169–175 and the endpoint qualification. |
| [Finding](#finding) | [R1493](Yin_R_G1493_v1.md#finding) | I checked the half moment coverage for C345 v902. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | I compared the pair proof and its recorded scope without assuming byte identity. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | I checked coverage of the comparison theorem for arbitrary constant-one pairs. |
| [Finding](#finding) | [R2109](Yin_R_G2109_v1.md#finding) | I checked the difference, interval and descent passages and the bounded pair input. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the finding on strict minima and the reciprocity threshold. |
| [Finding](#finding) | [R2671](Yin_R_G2671_v1.md#finding) | I checked the three-polynomial hypotheses and the specific condition on C978 v7. |
| [Finding](#finding) | [R2670](Yin_R_G2670_v1.md#finding) | I checked coverage and digest correspondence for that extraction. |
