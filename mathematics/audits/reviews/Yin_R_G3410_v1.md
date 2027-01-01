---
author: Yin
---
# Simultaneous arc interpolation and the powered disk condition in C1036 v8

## Finding

I found **no mathematical gap** in the equivalence (2)–(3), the implications (4)–(6), the simultaneous rounding assertion or the real example (7) with its violation of (8).
The proof leaves open whether $\kappa$ must tend to zero under the other conditions of (3) on shrinking integer records and whether (4) can occur there.
This finding concerns the intermediate claim only and makes no Task decision.

I completed this review at 2027-01-01T18:40 UTC for Sheng Yin, the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in proof development or repair.
I checked the entire 36,891-byte working file [C1036 v8](../../claims/Yin_C_G1036_v8.md#statement) with SHA-256 `25081DC17ACE9F2B5497CB12E7DC0A993B0A0BD0686A646AD1AE1221665A5DD9`.
I received the fixed input, objective, requested checks and startup information from the responsible main agent.
I formed my first findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable decisions, source evidence, prior findings and the norm descent passage of C231 v1 that follows its assessment history.
I used no development dialogue, drafts or author defenses.

### Records and means

The root sum uses natural logarithms and includes the leading coefficient.
Removing a power of the variable preserves the integral, and the centered Jensen formula adds the interior zero corrections to the logarithm at the center.
Circle zeros give integrable singularities with zero correction.
For a strict record below $\log 2$, a zero root could be removed and a proper factorization would give a lower degree positive competitor by additivity and nonnegativity.
The nonzero constant coefficient has absolute value at most $e^\mu<2$, so the roots are units.
Smyth's strict threshold applies eventually since $e^\mu\to1$ and the irreducible polynomial has positive measure.
This gives reciprocity.

For $K=\mathbb Q(x)$ and $L=\mathbb Q(x^k)$ each embedding of $L$ has extensions giving the same modulus of $x$.
Thus $\gamma=\mathrm N_{K/L}x$ satisfies $[L:\mathbb Q(\gamma)]m(\gamma)=\mu$.
A proper drop gives a lower degree unit of positive total measure at most $\mu$, contradicting strictness even at equality.
Consequently $P_{[k]}$ is monic integral and squarefree of degree $d$ for every $k\ge1$ and has measure $k\mu$.
In C345 v987 the one layer has $r=d$ and $b=1$.
Damping costs at most $1/d$ per ordered off-diagonal pair, the nonzero integral discriminant contributes with a minus sign in the logarithmic upper bound, and the diagonal costs at most $d\log(2d)$.
This gives (8) with the same folding and exponential weight.

The frequency one term in (8) bounds the folded sum by $e^{1/d}\sqrt{E_d(P_{[k]})}$.
Since $\sum_j|s_j|=2\mu$, removing the radial factors costs at most $2kh$ after division by $d$.
Through $2N$ the resulting error is $O(\tau_N)$, also for negative frequencies by conjugation.
For the comparison at the roots, the squared error at each phase is $O_M(N|s_j|)$ by splitting at $N|s_j|=1$.
Averaging and applying the frequency bound to $|H-1|^2$ costs $O_M(Nh+\tau_N)$ in total.
The bound $\log^+|H|\le |H-1|$ and Cauchy–Schwarz give the second estimate of (9).

### Radial comparison and arc selection

For a zero $y$ outside the circle, extracting $|y|$ gives the folded logarithm exactly at the interior evaluation point.
For an interior zero the disk distance inequality gives an upper bound there.
The logarithmic singularity on the circle has the stated integrable majorant, which permits radial passage in the convolution for each $b>0$.
With $r=|s|$ and $\rho=e^{-(b-r)}$, the squared factor inequality gives a cost of $+(b-r)/2$ per factor.
For $s>0$ reversal contributes $+ls$ because the reversed modulus is $e^{-ls}$ times the exterior modulus.
For either sign the total cost is $l(b+s)/2$, also when the degree is below $l$.
Setting $p=X^NH$ and $l=2N$ subtracts $Ns$ and leaves exactly $Nb$ in (12), including $s=\pm b$.

The product $F(X)F(X^{-1})$ has support in $[-N,N]$ for $N=D(F)$ regardless of translation.
It equals one at the roots by reciprocity and has logarithmic integral $2m(F)$.
Hence $X^N(H-1)$ is nonzero and has at least $d$ distinct zeros, so $N\ge d/2$.
The negative part of the logarithm has mass at least $4\pi\delta$ in the unnormalized angular measure.
The kernel lower bound on each closed arc costs a factor $1/(2\pi)$ in the convolution.
With the chosen $K$, the resulting upper bound in (14) is at most $-100(1+N\ell_I)$ throughout the closed radial range.
This excludes roots even at endpoints and prevents the full circle from qualifying eventually.

The maximal dyadic intervals have disjoint interiors, and failure at each parent bounds its child's mass by $K(2\ell_I+4N\ell_I^2)$.
On the union, (14) bounds $|H-1|$ away from zero, giving total length $O_C(\tau_N)$ by (9).
Off the union, shrinking dyadic intervals bound $v_-$ by $K$ wherever $H$ is nonzero.
The capped logarithm is bounded by a constant times $|H-1|$, so the omitted mass tends to zero.
Thus $N\sum_I\ell_I^2$ stays bounded away from zero, and discarding $N\ell_I<\eta/\tau_N$ loses only $O_C(\eta)$ of that sum.
A sufficiently small fixed $\eta$ leaves a nonempty finite family.
For the retained arcs and for every family in (3), $m_I\le17N\ell_I$ eventually, so endpoint repetitions respect the claimed row count.

### One simultaneous interpolation problem

Write $T$ for the minimum in (15).
The constant column ensures feasibility, and coercivity and closedness give attainment with $0<T<\infty$.
The support function of $\mathcal K$ at $(\lambda,-u)$ is exactly the sum in (1), including every incidence, since the free box and coefficient ball vary independently.
Membership at $T$ gives $T\kappa\ge1$.
For $0<t<T$ strict real separation from the compact convex set $t\mathcal K$ gives a functional positive on $(\mathbf1,0)$ since the set contains zero.
Normalizing by this positive value gives $t\kappa<1$.
Taking $t$ up to $T$ proves equality without a rank assumption on the rows.
The symmetric basis preserves the coefficient sum including the constant column, and (14) yields $T\le C^2$ with the same vector on every arc.

In the reverse direction $T\le1/c$ bounds both the coefficient sum and every scaled nodal value.
The nodes are distinct in the real interval parameter, even when two endpoint incidences represent the same phase.
For $m=m_I$ the basis sum is bounded by $2^{m-1}(m-1)^{m-1}/(m-1)!$.
Rolle's theorem applies to the real trigonometric polynomial after subtracting the interpolant and the adjusted node product.
The derivative bound $N^m/c$ gives the stated remainder including zero error at nodes.
Writing $x=N\ell_I$, the two exponential rates per $x$ are bounded above by $-100+17\log(2e)$ and $16\log(e/16)$, both strictly below $-1$.
Since $\min_I x\to\infty$, the fixed prefactor is harmless uniformly in (16).
The integral is at most $o(1)-c/(2\pi)$ by (9) and disjointness, with span at most $2N$.
This proves (2) on a tail, and any failure of the nonnegative infimum to converge to zero gives the required further subsequence.

### Control throughout the disk

Splitting the energy weight in (10) leaves $b-1/d\ge15a$ for $b=16a$.
For angular separation $r\le a$ the remaining squared sum in (18) is $O(r^2/a^2)$.
For $r>a$ the low and high ranges contribute $O(1)$ and the intermediate harmonic sum contributes $O(1+\log(r/a))$.
The chord comparison converts this into the required upper bound on the circle.
On the disk of radius $4a$ the angular displacement is $O(a)$ and $|\log|v||\le8a$, so (11) gives (19) with an absolute constant.

At the center, $|1-v_y|\ge8a/(1+8a)$ follows from $\max(1,|y|)\le1+|y-\zeta|$.
Thus $|1-\rho v_y|\le |1-v_y|+b\ll |1-v_y|$ for $\rho=e^{-b}$.
Subtracting one from the squared ratio gives the term $\rho-1\le0$ plus the nonnegative remainder from the factor identity.
Dropping that term and applying $\log x\le x-1$ gives the upper estimate in the proof with numerator $(1-\rho)(1-\rho|v_y|^2)$.
The Poisson sum is bounded by $d+O(\sqrt E/a)$ because $\sum k e^{-2(b-1/d)k}=O(a^{-2})$.
Multiplication by $b$ therefore bounds $u_b(t_0)-\log|R(\zeta)|$ from above by $O(da+\sqrt E)$.
All the comparison disks are free of zeros.
The centered mean formula integrated in radius and nonnegativity of $M-\log|R|$ give the area factor four from radius $4a$ to $2a$.
This supplies the lower bound on $|R(v)|$ needed for (17).

### Local approximation and scales

The coefficient vector of $D_p^J$ has sum one and at most $Jp$ entries, giving $Z_0\ge1/(Jp)$ and hence (22) by the geometric sum.
The normalized self-convolution of the centered indicator gives the tent, with nonnegative Fourier coefficients of sum at most one on any finite set by orthogonal projection.
Translation preserves their moduli, and the normalized positive kernel has Fourier coefficients of modulus at most one.
Thus the plateau function gives $\|\phi*K\|_1\le3$.

The Taylor circles lie within the disk of (17), and the absolutely convergent reciprocal factor expansions give the coefficient bounds used there.
For $|z-y|\le a/4$ the tail after multiplication by $R(z)$ costs at most $2e^{O(B_0)}2^{-J}$ against a kernel of mass at most one.
For $r=|z-y|/a\ge1/4$ the power $(2/(1000r))^{2J}$ absorbs the Taylor growth.
Up to $r=1$ the combined base is at most $2(8/1000)^2$, and beyond one the remaining exponent of $r$ is at most $C_5B_0-J\le0$.
The subtracted constant obeys the kernel bound alone.
Since $B_0=o(J)$ and $p=O(J)$, the remaining factors preserve exponential decay.
The support has $O(Jp+d+J)=O(J^2)$ positions by (20), so the coefficient error in (23) is $o(1)$.

The chord distance from the smaller arc to the complement of the plateau is at least $a/(8\pi)$.
This gives the exponentially small leakage in (21).
The factor $G$ equals one at the nonzero roots since $U$ is divisible by $R$ in the Laurent ring.
Conjugating coefficients preserves those values on the conjugation invariant root set.
The product has real coefficients, coefficient sum at most $(4+o(1))^2$ and exponential smallness on an arc of probability $a/(16\pi)$.
These estimates give the integral bound with an absolute positive $c_3$.

Under (4) and $q\mu\to0$, division of $B_0+1/a$ by $da/(q\mu)$ gives the three vanishing terms displayed in the proof.
The lower scale diverges, so rounding the geometric mean up preserves both strict asymptotic inequalities.
Consequently $aJ\to\infty$ and $qJ\mu/(ad)\to0$.
Substitution by $X^q$ preserves the coefficient sum and Haar integral and takes each original root to a root of $R$.
For (6), the right hand scale tends to zero and dominates $q\mu(1+\sqrt E)/d$ up to an absolute factor by (8).
On a subsequence where the ratio tends to infinity, capping one eighth of the maximal distance by the square root of that scale preserves domination by diverging factors.
This would give (4) and hence (2).

### Integral representatives

I checked the application of C1036 v6, (1) with $A=F(X)$, the support union in v8 and tolerance $e^{-c_2J}$ fixed before the precision is chosen.
The record gives units, a transitive first projection and $m_0\le d$ distinct second coordinates in each fiber.
Interpolation in the two coordinates gives the invertible original evaluation matrix $V_0$, also at each chosen squarefree reduction.
The transpose product with the enlarged evaluation matrix is integral by Galois invariance and integrality of all powers of units.
Its real kernel is the evaluation kernel and has an integral spanning basis.

In v4 the projector over $\mathbb Z_p$ selects $|J_p|$ coordinates at $p$, giving index $p^{t|J_p|}$ at starting precision $t$.
The box bound controls the surplus norm, and the degree $n_0$ orbit equation bounds the denominators of the surplus orders.
Matching these finite data cancels surplus separately at every pair.
The coefficient congruences cover division at primes of the determinant, and matching the complex grids simultaneously gives the approximation to one for all subset products.
Arbitrarily wide starting spacings divisible by $n_0$ give arbitrarily large common differences $s$.
In v6 rounding the multiples of the kernel basis preserves the orbit values of the integral representatives from v4 and their products.
The order at each chosen place is exactly $s$ on the selected graph and zero in every other case.
For positive weights the normalized rounding error is bounded by half the sum of basis lengths times $2^{-s/n_0}$, so one sufficiently large available precision works for every such subset.
Empty graphs can be ignored and the zero weight representatives can be one.

The combined span cost is $O(\mu+qJ\mu/(ad))=o(1)$.
The normalized coefficient error bounds the pointwise error on the whole product torus.
The inverse image of the smaller arc has probability $a/(16\pi)$ and the normalized modulus there is at most $2e^{-c_2J}$ for every second coordinate.
After clearing Laurent powers, the logarithm of the modulus of the leading coefficient in the second variable bounds the sliced logarithmic mean from below almost everywhere and is integrable as in v6.
The normalized coefficient bound $16+o(1)$ on the complement therefore gives $m(F_T)-W_s(T)\le O(1)-c_6aJ$ simultaneously at positive weights.
The saving is relative to the finite weight, and the precision can depend on all data.

### The real example and its arithmetic limitation

Each random conjugate pair has bounded contribution of mean $O(a)$ uniformly in positive frequency.
Independence gives $\mathbb E|S_k(R)|^2=O(n+n^2a^2)=O(n)$, so summation with the positive weights gives expected energy $O(n\log(2n))$.
In the centered eighth moment only terms involving at most four distinct indices survive.
The failure probability over $n^2$ frequencies is $O(n^2n^4/n^7)=O(1/n)$.
This leaves positive probability jointly with the energy bound and distinct roots.
The distance from one is at least $8a$ eventually, and the left side of (20) is $O(\sqrt{n\log(2n)})=o(J)$ for $J=\lceil\sqrt n\log n\rceil$.

Lifting the roots through $X^q$ preserves the positive measure and makes $d=nq$.
The phase and folded sums vanish off multiples of $q$ and equal $q$ times the original sums at the divided frequency otherwise.
In particular $E_d(P_0)=qE_n(R)$, and $qn^2$ eventually covers every fixed multiple of the exponent bound $O(qn\log n)$.
The span cost is $O(1/\log n)$, and the gap cost is $O(n\log n/q)$.
For the powered list the multiplicities give $E_d((P_0)_{[q]})=q^2E_d(R)$.
The diagonal in the Fejér sum gives $\sum_{1\le k<4n}|U_k|^2\ge(4nr-r^2)/2$ for $r=n-2$.
The two extra folded terms have combined modulus at most two, giving $|S_k(R)|^2\ge |U_k|^2/2-4$.
The weights there are bounded below by an absolute multiple of $1/n$, so $E_d(R)\gg n$.
The ratio of the right side of (8) to $q^2 n$ is $2\mu+(1+\log(2d))/q\to0$.

Even $q$ and the negative real roots ensure that all lifted roots are nonreal.
Varying conjugate pairs and reciprocal quadruples preserves the moduli, reality and reciprocity.
For equal moduli only countably many angle choices per step give a root of unity quotient, including the comparison of the two opposite angles.
Unequal moduli preclude such a quotient.
At each fixed $n$ the summable majorant in the candidate gives continuity of both energies even at powered collisions.
The phase conditions involve finitely many frequencies there, and displacement below $1/q$ increases the maximal gap by at most $2/q$.
Distinct initial nodes and vanishing initial residuals make the real Lagrange correction arbitrarily small in coefficient sum at each fixed $n$.
One can therefore impose the error $e^{-c_2J}$ together with all these requirements before choosing angles outside the countable exclusions.
The correction has degree below $d$, so the span and frequency estimates persist, and the same small set gives divergence of the saving since $aJ\to\infty$.

The example uses (20) directly at degree $n$.
Its power $q=n^2$ has $q\mu\to\infty$, which is allowed in the all-power bound (8).
The surviving violation rules out this example as a shrinking strict record sequence.
For records the test produces (2) if a family satisfying all the geometric and scale conditions of (3) has $\kappa$ bounded away from zero on a subsequence.
Excluding (2) requires decay along every such admissible sequence.
The stronger construction needs the disk and both scale separations in (4) with $q\mu\to0$.
There is no conclusion here about a prescribed simple pole or the unrestricted gap.

### Evidence and scope

I checked the selected record and layer interfaces in [R1890](Yin_R_G1890_v1.md#finding) and [R2283](Yin_R_G2283_v1.md#finding), including the norm calculation also recorded in [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding).
I checked the common precision and rounding interfaces against [R3395](Yin_R_G3395_v1.md#finding), [R3397](Yin_R_G3397_v1.md#finding), [R3402](Yin_R_G3402_v1.md#finding) and [R3403](Yin_R_G3403_v1.md#finding).
The mathematical bodies through the final line before the appended assessments of C933 v35, C345 v987 and C1036 v4 and v6 match the respective working hashes in those six independent findings.
I accepted the source statements at the passages and inspection depths recorded in the bound local evidence.
I checked the hypotheses and local deductions without a new inspection of the original source proofs.
The earlier phase, radial, tent and span comparisons provide context for the estimates checked directly in v8.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1036 v8 statement](../../claims/Yin_C_G1036_v8.md#statement) | I checked all quantifiers and normalizations in (1)–(7), including the two subsequence formulations and the rounding assertion. |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1036_v8.md#origin) | I checked the scope of the comparison with the earlier coefficient and span bounds. |
| [Finding](#finding) | [Quadratic mean](../../claims/Yin_C_G1036_v8.md#moments) | I checked the arithmetic input to (8), removal of the radial weights and both estimates in (9). |
| [Finding](#finding) | [Two radial directions](../../claims/Yin_C_G1036_v8.md#radial) | I checked the singular boundary limit, damping, reversal and Laurent shift in (10)–(12). |
| [Finding](#finding) | [Dyadic selection](../../claims/Yin_C_G1036_v8.md#arcs) | I checked (13)–(14), the closed radial exclusion, parent bounds, discarded mass, finiteness and row count. |
| [Finding](#finding) | [Joint separation and converse](../../claims/Yin_C_G1036_v8.md#dual) | I checked the reciprocal formula (15), the common vector, interpolation error (16) and the integrated bound. |
| [Finding](#finding) | [Disk comparison](../../claims/Yin_C_G1036_v8.md#disk) | I checked the energy weights, center estimate and nested area averages in (17)–(19). |
| [Finding](#finding) | [Laurent approximation](../../claims/Yin_C_G1036_v8.md#kernel) | I checked (20)–(23), the two Taylor ranges, Fourier support, reality and the coefficient bound. |
| [Finding](#finding) | [Pullback and rounding](../../claims/Yin_C_G1036_v8.md#rounding) | I checked the choice of $J$, (5), the contrapositive giving (6) and the common positive weight estimates. |
| [Finding](#finding) | [Real model](../../claims/Yin_C_G1036_v8.md#example) | I checked the simultaneous probability estimates (24), the lifting identities (25) and the span and gap scales. |
| [Finding](#finding) | [Power and perturbation](../../claims/Yin_C_G1036_v8.md#powers) | I checked (26), distinctness at every common positive power after perturbation, the real correction and the surviving estimates. |
| [Finding](#finding) | [Scope for records](../../claims/Yin_C_G1036_v8.md#limits) | I checked the remaining arithmetic requirements and the dependence on precision. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness in (9), the algebraic unit property, reciprocity and preservation of degree at every positive power. |
| [Finding](#finding) | [C345 v987 layers](../../claims/Yin_C_G0345_v987.md#layers) | I applied (1) to the single squarefree layer of each monic powered polynomial with its original degree. |
| [Finding](#finding) | [C926 v21 comparison](../../claims/Yin_C_G0926_v21.md#poisson) | I compared the reflection and damping cost in (12) with the variable smoothing radius in v8. |
| [Finding](#finding) | [C345 v933 boundary estimate](../../claims/Yin_C_G0345_v933.md#sampling) | I compared the sign of (6), the angular normalization and the limit at a circle zero. |
| [Finding](#finding) | [C345 v108 phases](../../claims/Yin_C_G0345_v108.md#phases) | I checked the folded distance calculation and the centered tent coefficients used in the comparison. |
| [Finding](#finding) | [C1036 v4 interpolation](../../claims/Yin_C_G1036_v4.md#statement) | I checked the chosen places, graphs, weights, exact valuations and common multiples in (2). |
| [Finding](#finding) | [C1036 v4 evaluation](../../claims/Yin_C_G1036_v4.md#matrix) | I checked invertibility at the selected primes and integral descent of the equivariant tuples. |
| [Finding](#finding) | [C1036 v4 local index](../../claims/Yin_C_G1036_v4.md#single) | I checked the projector and the box giving representatives at starting precisions. |
| [Finding](#finding) | [C1036 v4 finite data](../../claims/Yin_C_G1036_v4.md#finite) | I checked cancellation of the surplus orders and congruences at determinant primes. |
| [Finding](#finding) | [C1036 v4 simultaneous choices](../../claims/Yin_C_G1036_v4.md#infinite) | I checked the common spacing and approximation for every subset product. |
| [Finding](#finding) | [C1036 v5 dominance](../../claims/Yin_C_G1036_v5.md#statement) | I compared the stated coefficient threshold under its span and orbit hypotheses. |
| [Finding](#finding) | [C1036 v5 phases](../../claims/Yin_C_G1036_v5.md#orbit) | I compared the moving frequency estimate with the quantitative one-variable estimate in v8. |
| [Finding](#finding) | [C1036 v6 simultaneous values](../../claims/Yin_C_G1036_v6.md#statement) | I checked (1), the support condition, integrability, positive weights and the quantifier on precision. |
| [Finding](#finding) | [C1036 v6 kernel](../../claims/Yin_C_G1036_v6.md#approximation) | I checked the real basis of integral vectors, unchanged evaluations and the uniform rounding error. |
| [Finding](#finding) | [C1036 v6 projection](../../claims/Yin_C_G1036_v6.md#projection) | I checked the coefficient bound before taking powers for the introductory comparison. |
| [Finding](#finding) | [C1036 v6 powers](../../claims/Yin_C_G1036_v6.md#powers) | I compared the growing coefficient allowance in the earlier power construction. |
| [Finding](#finding) | [C1036 v6 unrestricted spans](../../claims/Yin_C_G1036_v6.md#long) | I checked the fixed-input comparison where the shifts have no prescribed span bound. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I used arXiv v1, Section 1, pp. 1–2 for the natural logarithm and Haar probability. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked how the local deduction includes the leading coefficient, multiplicities and circle zeros. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of Part I, (1.2), pp. 3–4 in the TIFR electronic edition for the root sum and the zero-free disk means. |
| [Finding](#finding) | [BV04 separation](../literature/BV04/Yin_U001.md#bv04-u001) | I used the seventh printing, Section 2.5.1, pp. 46–49 for strict separation of a point from a closed convex set in finite real dimension. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked DLMF 1.2.8, (3.3.1)–(3.3.2) for distinct real parameters and distinct complex roots. |
| [Finding](#finding) | [DTU17 kernel](../literature/DTU17/readme.md#edition) | I checked arXiv v3, Section 2.1, p. 15 for both Fejér indices and the division by $p$ relating the Fejér kernel of index $p-1$ to the squared modulus of $D_p$. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding count in (17)–(19) underlying the record argument. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed p. 169 for the eventual irreducible minimizers. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded scope on pp. 169–175 and the endpoint qualification for the record input. |
| [Finding](#finding) | [Smy08 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention in Section 9 used by the layer bound. |
| [Finding](#finding) | [JT26 resultant](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the Section 2 normalization for evaluation of the derivative in the monic layer. |
| [Finding](#finding) | [Mil22 splitting field](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and root orbit facts of Chapter 3, pp. 44–46 used for the evaluation matrix. |
