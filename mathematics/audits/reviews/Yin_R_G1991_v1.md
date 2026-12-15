---
author: Yin
---

# Periodic lifts for a prescribed Salem polynomial and their dependence on the presentation

<a id="finding"></a>
## Independent finding on C917 v232

At 2026-12-15T22:21 UTC I found [Theorems 1–3](../../claims/Yin_C_G0917_v232.md#statement), the minimum and limit assertions, the trace transfer and the failure of unrestricted period transfer supported at their stated scopes.
In particular (14) holds for the entire specified family of presentations without an additional exception at any order.
The exclusion for every nonzero member of the shift span uses the subprogression of (16).
On the larger progression the gcd in the proof gives the exact intersection.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
Before inspecting the candidate I verified SHA-256 `A412DE7B9895904BE07503DC561D2BDB666047B16DBF6CC555A83DC99F206590` on the 32,717-byte working file.
This finding covers those bytes before any later decision append.
I read the assignment, governing rules, Task and allocation scope, then the candidate, necessary mathematical arguments and source records.
The candidate itself names earlier findings on its inputs.
I formed my first findings before reading the earlier project verdicts, then checked the applicable decisions, review reasoning and bindings and further source and scope details.
I found no project erratum file or relevant outstanding objection.

### The two presentations and the uniform progression

The map from roots to traces identifies exactly inverse pairs since \(z^2-yz+1=0\) at trace \(y\).
The pairs form one orbit and give \(g\) distinct algebraic integer traces, one above two and the others strictly between the endpoints.
Thus \(B\) in C147 v105 has the required degree and simple roots.
Interpolation at these roots gives arbitrary real residues in degree below \(g\).
Concentration at the exterior trace gives the strict endpoint ordering, preserved for positive nearby weights and rational coefficients.
Clearing denominators and scaling gives room for the integer \(a\ge2\).
The term \(X^g C(X+X^{-1})\) has support in \([1,2g-1]\), so \(D_0\) is reciprocal with both end coefficients \(a\).

For both choices \(e=0,1\), division by \(h\) leaves the same strict limiting signs and positive residues.
At \(1,-1\) the differences \(z-ha-R_{h,e}(z+z^{-1})\) are respectively positive and negative.
Positive residues exclude cancellation at a pole and give opposite imaginary signs for the two sides at nonreal exterior points.
At a nonreal circle point the trace is real.
On the real exterior branches the difference increases strictly between poles, with the sole exterior pole at \(\tau\) and a jump from positive to negative infinity.
The endpoint and infinity signs give one simple zero beyond \(\tau\) and no other zero of modulus at least one.
A nonconstant monic integral factor omitting that zero would have nonzero integral constant of modulus below one.
This verifies the application of v105 without its extra genericity conditions.
The monomial \(X^g\) preserves the symmetry about \(g\), so reversal gives (1) for both seeds.

Every allowed \(F\) is nonzero at zero and throughout the circle.
Irreducibility and odd degree exclude a common factor with its reversal, since proportionality would force a zero at a real endpoint.
For a torsion zero of order \(m\), C147 v26 uses conjugate exponents \(2,1+m/2,2+m/2\) for odd \(m\), \(4\mid m\), and \(m\equiv2\bmod4\), respectively.
These are units in their respective cases, including orders one and two.
The pole at \(\theta_F\) cannot be matched at \(\theta_F^2,-\theta_F,-\theta_F^2\).
The cleared polynomial is therefore nonzero of degree at most \(4l\), giving \(\sqrt{m/2}\le\varphi(m)\le4l\) independently of the delay and coefficients.
On the chosen progression the value at every candidate equals the value at delay one.
Exactly \(1,-1\) survive because a Salem minimum has no torsion zero.

For \(|z|=1\), \((z-b)(1-\bar b z)=z|z-b|^2\), giving (6) by pairing the conjugates.
The only negative summand is bounded below by \(-(\theta_F+1)/(\theta_F-1)\).
For \(\theta_F\ge2\) this is at least \(-3\), and for \(\theta_F<2\) bounded integral coefficients give finitely many possibilities at fixed degree.
Hence \(N+A_F>0\) uniformly for large \(N\).
Substituting \(x^NF(x)=F^*(x)\) at a circle zero gives (7), in particular simplicity at both endpoints.
Since \(F(1)<0\), the derivative there is negative and monicity supplies a real exterior zero.
For \(0\le r<1\) the strict comparison \(r|F^*|<|X^NF|\) on the circle gives \(N+l-1\) interior zeros.
Any exterior zeros at \(r=1\) persist with multiplicity on small exterior disks as \(r\) approaches one, so only one is possible.
Reversal gives its sole interior inverse.
The unit constants put this pair in one irreducible factor and Kronecker leaves only cyclotomic factors elsewhere.
Removing the two simple endpoints gives degree \(N+2g-1\), eventually at least four.
For fixed \(F\), convergence of \(X^{-N}T_{N,F}\) to \(F\) on short closed real intervals around its simple exterior root gives the stated convergence by sign change.

### Periods, traces and costs

Expanding \(F_h=XP-\ell D\) and \(F_h^*=P-\ell XD\) gives both identities in (8).
At slope \(-1\) the order-one determinant is \(\ell(X-X^{-1})D\), so the two divisors in v229 (4) agree at \(N+1\).
At slope \(1\) and order one the monic product \((X^2-1)P\) has a circle root in each irreducible factor.
This last check makes no assertion about larger twists.

For \(k\ge1\) the two positions in (4) are distinct within one period.
Odd \(\ell\) distinguishes their signs modulo one, so the unique occurrence of \(1/\ell\bmod1\) forces the full period.
The Fourier amplitudes are \(|1-\zeta^2|/(\ell M)\), with a zero at one and mean numerator tending to \(4/\pi\) by integrating \(2|\sin t|\).
The series of the two offsets equals \(-z^k/(\ell H_{k+1})\).
Adding the proper fraction in (9) gives exactly the stated quotient with integral numerator and unit constant in the denominator.
The coefficient of \(1/(1-z/x)\) is minus the residue divided by \(x\), and \(P(x)\ne0\) by irreducibility and the larger degree of \(Q\).
Each embedding taking \(\beta\) to \(x\) takes \(\alpha\) to \(x^{-1}\), giving exactly the trace and a nonzero weight.
The recurrence kills that trace bilaterally.
Periodicity extends integrality of \(Q(S)f_N\) to all indices and the unit constant then propagates integrality of the sum backwards.
The two classes are opposite and have the same least period.

The disk argument of v225 applies because \(Q\) is a mixed irreducible unit polynomial and the trace is rational.
After clearing denominators the bilateral recurrence permutes residue states.
Poisson probabilities preserve nonnegative moments and contract variation.
Using \(t_N(n+1)\) and multiplying the swept measure by \(z\) uses only the supplied positive indices.
The atomless moments have vanishing mean square, while the atomic almost periods in the residue lattice have bounded gaps.
This gives the bilateral congruence with the atoms alone, and discreteness after clearing denominators forces an exact period and finite torsion support.
Thus any competitor yields a real periodic \(b\) of norm at most its variation in the class of \(f_N\).
If the representatives differ, some value of \(b\) has modulus at least \(1-1/\ell\ge2/\ell\), including equality in this comparison at \(\ell=3\).
Fourier inversion bounds that value by the norm and supplies the attaining measure for \(f_N\).

At the interior root the delayed derivative tends to zero and the reversed derivative has a nonzero limit.
Thus the factor \(\beta^{k-1}\) makes \(w_\beta\to0\).
In the exterior weight the exponent after reversal is \(k-1+2g-(d-2)=1-k\), giving \(w_\alpha=-w_\beta\).
The circle roots of \(Q\) exclude both endpoints, so (7) gives (11) without division at a removed zero.
For fixed \(F\), bounded \(A_F\) and \(b_h\le2\) give an error \(O_F(1/(\ell N^2))\) per root in replacing the denominator factor by \(1/N\).
The strictly increasing phase counts the roots on each half-open arc with bounded error, including removal of two points.
There are \(N+O_g(1)\) terms, so uniform approximation by step functions gives the probability integral in (5).

The numerator is nonzero off a finite set and (1) bounds the ratio by two.
Away from arbitrarily short neighborhoods of the finite circle zero set of \(D_0\), the magnitude of \(F_h\) grows uniformly with \(h\).
This gives positivity for fixed \(h\) and decay of \(\lambda_h\), including when \(D_0\) has circle zeros.
The limiting sum is at most \((4/\pi+2)/\ell<4/\ell\).
A strict budget therefore holds on a tail after choosing the prime and then the presentation.
At a prescribed prime only the trace limit can be driven to zero by increasing \(h\).
No convergence uniform in the changing seed is needed.

### Common lifts and the role of orders

In (12) the two \(U\)'s differ by the Laurent unit \(X^{g+1}\) times \(B_N\).
Their ideal is therefore \((C_NP,B_N)\).
When \(N\) is odd, \(C_N=1\).
When \(N\) is even, \(B_N=1+X+\cdots+X^{N-2}\) takes value one at \(-1\), so division by \(X+1\) gives the required integral combination, also for \(N=2\).
This proves (13) over the integer Laurent ring, which acts on bilateral classes because \(S\) is invertible.
It requires no cancellation of a nonunit acting on a torsion group.

For the two fixed presentations at large delays, the Salem factor divides \(U\) even if other cyclotomic factors remain.
A common lift therefore satisfies \(P(S)[f]=B_N(S)[f]=0\).
Since \(W_N^0B_N=X^{N-1}-1\), its class period divides \(N-1\).
Away from (3) this gives only the indicated implication for the actual factors.
On (3) every \(U\) is the corresponding Salem factor, so (12) gives the intersection over the entire family from the two chosen presentations.
The proof uses the specified monomial difference for the selected pair and imposes no further restriction on the other presentations.

For the reverse inclusion in (14), v225 (1) bounds the class period \(q\) at fixed \(P,V\), including \(V=0\).
The matrix \(P(S_q)\) is invertible over \(\mathbb Q\) because all shift eigenvalues are torsion and \(P\) has none among its roots.
Applying the integer adjugate to \(P(S_q)[f]=0\) gives \(d_q[f]=0\) for \(d_q=|\det P(S_q)|\).
In particular no assumption that \(P(1)\) or \(P(-1)\) is a unit is needed.
The factor \(2qd_q\) in \(\Lambda\) ensures \(qd_q\mid k\).
Each block of \(q\) summands in \(H_k(S)[f]\) repeats, and the number of blocks annihilates the class.
This argument includes even \(q\), orders one and two, and real representatives whose periods exceed \(q\).
Equation (12) applies without changing the representative, so each norm and real period is preserved as well.
The progression depends only on \(P,V\) and the threshold in (3) is uniform in \(h\).

The same determinant makes the values of the given real lift rational.
Distinct nodes give a square invertible \(W\), and \(WW^{\mathsf T}\) has rational entries and determinant \((\det W)^2\ne0\).
Thus the solution \(w\) has the claimed form with rational \(b\), giving conjugates on the original orbit.
The first \(2g\) exact cancellations and the two unit end coefficients give integrality on both sides.
A nonzero class excludes a zero trace sequence.
The inverse matrix estimate uses only \(\|f\|_\infty\le\|f\|_A\) and depends on \(P\).
Equal classes suffice for the recurrences, while the norm statement concerns the chosen representative.

### The complementary classes

Under the stated identification the class is \((S^{-2}-1)e\).
The shifts of \(e\) give the full cyclic basis, so \(A(S)[f_N]=0\) is equivalent to divisibility of \(A(X)(X^2-1)\) by \(X^M-1\).
Polynomial cancellation gives exactly \(\overline H_{k+1}\mid A\), even if \(\ell\mid M\).
The first \(M-2\) shifts are independent and the two unit end coefficients give that same dimension for the bilateral kernel.
Bézout over \(\mathbb F_\ell[X]\) gives the stated gcd intersection on the full progression, retaining multiplicities.

The product \(J\) has nonzero constant, so \(X^2\) is a unit modulo \(J\) even with repeated factors.
The choice \(\ell o\mid k\) gives a multiple of \(\ell\) identical blocks in \(\overline H_k\), hence (17).
After removing a power of the invertible shift and scaling, every nonzero reduction of degree at most \(r\) divides \(J\), including the constant case.
The operator \(\overline H_{k+1}(S)\) is the identity on those kernels and zero on \(V_N\).
Thus their intersections with \(V_N\) are zero, including for the monic polynomials \(P,(X^2-1)P,F_h\) of degrees at most \(r\).
The opposite trace class generates the same span.
For any shift-commuting additive map from \(V_N\) into such a kernel, the same operator kills the image by commutation and fixes it by (17), forcing the map to vanish.
By (8) the reduced product is exactly \(\bar P\,\overline H_{k+1}\).
On its kernel the operator has image in \(\mathcal K(\bar P)\), acts identically there and leaves a remainder in \(V_N\), proving the direct sum and the projection.
The two additional congruences on \(N\) are compatible by a common multiple.

### Failure of transfer and the original question

For a fixed \(F_*\), the multiplier bound \(2B_*\|f\|_A<1\) forces the integer sequence \(T_{N,F_*}(S)f\) to vanish.
Only frequencies \(1,-1\) can remain on (3), giving real period dividing two.
The disk reduction gives the analogous class-period bound for corrected traces.
Thus each fixed seed has a positive lower bound on the cost for periods exceeding two on this progression.
Theorem 1 makes the infimum over presentations zero by allowing the seed to depend on the budget.
For fixed \(P,V\), v225 (7) gives finitely many possible weight vectors of total size at most one by bounded integral numerators and bounded \(q\), with no zero of \(P\) satisfying \(x^q=1\).
This separates nonzero weights from zero at that fixed input.

For the plastic cubic the two off-circle roots of each sufficiently late return stay in the same factor, the removed degree is bounded for either sign and the exterior root tends to the plastic number.
In v230 the norm products rule out an orbit missing the circle in all four nonzero slope ranges.
At zero slope order two leaves only \(-1\) among nonzero roots in the substituted variable, and the three real Cayley roots cover the other orders after conjugation.
The component test modulo a prime survives repeated torsion roots by polynomial coprimality, including the nonzero \(Z^a\) coefficient at slope zero.
Thus the exceptional set in v229 (3) is empty for both signs.
The upper argument uses bounded signed coset counts, vanishing outside averages, integral division on the stabilized group and removal on all translates.
The remaining kernel has bounded torsion orders and the period lemma of v227 handles products of differences even with repetitions.
This gives a common multiple for all periods on a tail at each fixed budget.
The disk reduction preserves the budget separately for each input without bounding the trace weights.

For each \(j\) the choices at budget \(1/j\) precede taking \(N_j\ge j\) sufficiently far along the indicated progression.
Consequently the later periods escape with both costs tending to zero, while every fixed uniform budget bounds all original periods on a tail even with a fresh choice on each original orbit.
This disproves that transfer under the given hypotheses.
The identity (1) recovers the complete integral \(P\) by exact division, and (12)–(13) use the full recurrence, meeting the observation requirement of C910 v16.
The plastic family has positive limiting total logarithm, and the constructed Pisot root exceeds \(ha\) by the root product.
The examples establish no shrinking-record conclusion.
The negation of v225 (13) would require, for every finite \(K\ge0\), some strict record \(P\) for which every \(h\ge\deg P\) with \(A_h\le1\) has \(B_h>K\).
Even this would defeat only that sufficient estimate.
Neither alternative of the unrestricted Task follows.

### Source completeness and review limits

I found the source identifications sufficient for the uses checked.
I used the recorded source inspections at their stated depths, including the strict disk form of Rouché, Kronecker for nonzero monic unit factors, polynomial Bézout over a field and Sanders for integer functions on finite cyclic groups.
Hironaka identifies the sign convention.
For the minus sign the McKee–Smyth report of Boyd gives cofactor \(X-1\), distinct from \(X^2-1\) in (1).
It supplies a comparison only.
I did not re-audit the external proofs, independently compare the journal pagination with the preprint or repeat the novelty search.

The pre-assessment prefixes of v225, v227, v229 and v230 match the digests in R1940, R1969, R1975 and R1976.
Omitting only the later cyclicity citation markup and locator from the pre-assessment text of v228 reproduces the digest in R1971.
The earlier findings apply only to the arguments identified below.
In particular R1400 checks the derivative at one, and the general circle computation is verified here.
R0532 is a self-review of the older block bound.
The local argument and the independent checks in R1975 cover the relevant rational relations.
This is a mathematical review of the specified revision, without proof-assistant verification, adoption or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v232.md#statement) | Salem domain, normalization and full conclusions of Theorems 1–3 with their stated qualifications. |
| [Finding](#finding) | [Presentations](../../claims/Yin_C_G0917_v232.md#presentations) | Degree, irreducibility, sign, first return, reciprocal and progression conventions in (1). |
| [Finding](#finding) | [Lifts and Theorem 1](../../claims/Yin_C_G0917_v232.md#lifts) | Real periods, periods modulo one, norm, all parameters in (2)–(5), disk minimum and order of choices. |
| [Finding](#finding) | [Two seeds](../../claims/Yin_C_G0917_v232.md#proof) | Trace pairs, strict cone, both perturbations, endpoints, irreducibility and reversal. |
| [Finding](#finding) | [Uniform delays](../../claims/Yin_C_G0917_v232.md#progression) | All torsion orders, (6)–(7), uniform threshold, root count, factorization and fixed-seed convergence. |
| [Finding](#finding) | [Lift and trace](../../claims/Yin_C_G0917_v232.md#costs) | Both slope comparisons, (8)–(10), exact period, norm, residues and bilateral integrality. |
| [Finding](#finding) | [Minimum variation](../../claims/Yin_C_G0917_v232.md#minimum) | Every complex disk competitor at positive indices and the attaining Fourier measure. |
| [Finding](#finding) | [Trace limit](../../claims/Yin_C_G0917_v232.md#variation) | Real pair, (11), uniform approximation at fixed seed, changing seed and the combined budget. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0917_v232.md#invariant) | All of (12)–(14), both parities, the implication off the progression and both inclusions at each finite budget. |
| [Finding](#finding) | [Shared trace](../../claims/Yin_C_G0917_v232.md#trace-transfer) | Rationality, invertibility, all conjugates, bilateral recovery and dependence on the original polynomial. |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0917_v232.md#obstruction) | Annihilator, dimension, exact intersection, subprogression, (15)–(17), exclusions, projection and equivariant maps. |
| [Finding](#finding) | [Transfer failure](../../claims/Yin_C_G0917_v232.md#limits) | Small fixed-seed budget, infimum, both plastic signs, simultaneous choice at growing degrees and limits for the Task. |
| [Finding](#finding) | [Provenance and scope](../../claims/Yin_C_G0917_v232.md#sources) | Earlier arguments, their actual reviews, source roles, arithmetic observation and scope of the reported search. |
| [Finding](#finding) | [C147 v105 selection](../../claims/Yin_C_G0147_v105.md#decision-spectral-incidence) | Selection of the integer realizations with R1358. |
| [Finding](#finding) | [Strict cone](../../claims/Yin_C_G0147_v105.md#realizations) | Residue interpolation, rational scaling, endpoint tests, root locations and irreducibility without the compression conclusions. |
| [Finding](#finding) | [C147 v26 selection](../../claims/Yin_C_G0147_v26.md#decision-plastic-salem-orders) | Selection of the fixed-seed argument with R1278. |
| [Finding](#finding) | [Torsion order](../../claims/Yin_C_G0147_v26.md#seed) | All three conjugations, genuine pole, degree and order bounds before the eventual simplicity argument. |
| [Finding](#finding) | [C147 v146 selection](../../claims/Yin_C_G0147_v146.md#decision-long-cyclotomic-delays) | Location of the derivative calculation checked by R1400. |
| [Finding](#finding) | [Derivative at one](../../claims/Yin_C_G0147_v146.md#seven) | Factor pairing and signs at one only. |
| [Finding](#finding) | [C917 v225 selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Period theorem and disk corollary selected with R1940. |
| [Finding](#finding) | [Fixed period bound](../../claims/Yin_C_G0917_v225.md#statement) | Mixed irreducible units, arbitrary real periods and finite budgets in (1). |
| [Finding](#finding) | [Fixed-input proof](../../claims/Yin_C_G0917_v225.md#proof) | Passage from finite defects to a bound depending on the entire polynomial. |
| [Finding](#finding) | [Local division](../../claims/Yin_C_G0917_v225.md#local) | Dyadic kernels, order of limits and Laurent division at a neutral root. |
| [Finding](#finding) | [Signed classes](../../claims/Yin_C_G0917_v225.md#periods) | Sanders on the actual cyclic group, norm bound, multiplicities and bounded-period inverse. |
| [Finding](#finding) | [Growing moduli](../../claims/Yin_C_G0917_v225.md#groups) | Ratios, splitting, separation and choice of windows. |
| [Finding](#finding) | [Integer translates](../../claims/Yin_C_G0917_v225.md#subtraction) | Removal everywhere with bounded cost and exhaustion of the defect. |
| [Finding](#finding) | [Disk corrections](../../claims/Yin_C_G0917_v225.md#disk) | Rational bilateral traces, positive indices, sweep, atomic reduction, norm and the fixed-input separation in (6)–(7). |
| [Finding](#finding) | [Record test](../../claims/Yin_C_G0917_v225.md#criterion) | Strict records and simultaneous quantifiers in (13) for scope only. |
| [Finding](#finding) | [Negation](../../claims/Yin_C_G0917_v225.md#limits) | Failure of the simultaneous estimate for every proposed constant. |
| [Finding](#finding) | [C917 v227 selection](../../claims/Yin_C_G0917_v227.md#decision-growth-of-periods) | Period lemma selected with R1969. |
| [Finding](#finding) | [Polynomial sequences](../../claims/Yin_C_G0917_v227.md#periodic) | Signed means, finite slope orders, induction on progressions and repeated steps in the v229 upper bound. |
| [Finding](#finding) | [C917 v228 selection](../../claims/Yin_C_G0917_v228.md#decision-many-periods) | Earlier construction with R1971 and the later citation change. |
| [Finding](#finding) | [Earlier costs](../../claims/Yin_C_G0917_v228.md#statement) | Period and simultaneous weight bounds for specially chosen seeds, for comparison. |
| [Finding](#finding) | [Earlier trace](../../claims/Yin_C_G0917_v228.md#trace) | Residue sign, embedding, backward recurrence and weight method only. |
| [Finding](#finding) | [C917 v229 selection](../../claims/Yin_C_G0917_v229.md#decision-slopes-of-periods) | Selection of the fixed-seed classification with R1975. |
| [Finding](#finding) | [Fixed seed](../../claims/Yin_C_G0917_v229.md#statement) | Hypotheses, signs, factorization, lift, norm and periods. |
| [Finding](#finding) | [Slope tests](../../claims/Yin_C_G0917_v229.md#tests) | Determinant, finite characteristic and complex criteria, including the two order-one substitutions. |
| [Finding](#finding) | [Period conclusions](../../claims/Yin_C_G0917_v229.md#bounds) | Upper divisibility (3) for the plastic seed and the single-witness comparison in (4)–(5). |
| [Finding](#finding) | [Roots](../../claims/Yin_C_G0917_v229.md#inputs) | Fixed-seed convergence, torsion control, simplicity, derivative and Salem factor. |
| [Finding](#finding) | [Integral division](../../claims/Yin_C_G0917_v229.md#algebra) | Cyclic coordinates, both determinant tests and clearing scalar denominators. |
| [Finding](#finding) | [Local limits](../../claims/Yin_C_G0917_v229.md#patterns) | Signed classes, lattice extraction and divisibility at a fixed slope. |
| [Finding](#finding) | [Averages](../../claims/Yin_C_G0917_v229.md#projection) | Outside error, inverse phases and limiting character pairing. |
| [Finding](#finding) | [Division on the torus](../../claims/Yin_C_G0917_v229.md#division) | Cutoffs, graph and component poles, primitivity and integrality. |
| [Finding](#finding) | [Period divisor](../../claims/Yin_C_G0917_v229.md#removal) | Global subtraction, bounded stages, residual kernel and lcm conclusion. |
| [Finding](#finding) | [Finite characteristic witness](../../claims/Yin_C_G0917_v229.md#construction) | Nonintegrality after the cyclotomic multiplier for the first test. |
| [Finding](#finding) | [Projected sequence](../../claims/Yin_C_G0917_v229.md#quotient) | Finite cyclic projection, norm and divisibility of every period. |
| [Finding](#finding) | [One slope](../../claims/Yin_C_G0917_v229.md#combination) | Empty product for a singleton and the two period divisors. |
| [Finding](#finding) | [Fixed-seed trace](../../claims/Yin_C_G0917_v229.md#trace) | Bounded residues and bilateral correction for comparison only. |
| [Finding](#finding) | [C917 v230 selection](../../claims/Yin_C_G0917_v230.md#decision-uniform-plastic-periods) | Adopted period implication with R1976 and the subsequent v229 selection. |
| [Finding](#finding) | [Plastic seed](../../claims/Yin_C_G0917_v230.md#statement) | Both tests for all slopes and torsion twists. |
| [Finding](#finding) | [Uniform plastic periods](../../claims/Yin_C_G0917_v230.md#periods) | Both signs, every finite budget, tail uniformity and traces with unrestricted weights. |
| [Finding](#finding) | [Units](../../claims/Yin_C_G0917_v230.md#proof) | Nonzero slope, inversion, integral norms and expansions. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_G0917_v230.md#inequality) | Range and endpoint inequalities in (6). |
| [Finding](#finding) | [Four ranges](../../claims/Yin_C_G0917_v230.md#slopes) | Signs, endpoints and contradictions to the norm products. |
| [Finding](#finding) | [Zero slope](../../claims/Yin_C_G0917_v230.md#zero) | Orders one, two and higher, Cayley change and circle conjugates. |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0917_v230.md#determinant) | All components, repeated roots in finite characteristic and integral division. |
| [Finding](#finding) | [Plastic application](../../claims/Yin_C_G0917_v230.md#application) | Cubic hypotheses, degree, positive limiting logarithm, empty exceptional set and disk reduction. |
| [Finding](#finding) | [Separate numerator](../../claims/Yin_C_G0917_v230.md#two-term) | Index and cost restrictions only, outside the transfer argument. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Rank comparison selected with R1668. |
| [Finding](#finding) | [Observation warning](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and loss of denominator information at deficient rank. |
| [Finding](#finding) | [Rank convention](../../claims/Yin_C_G0910_v16.md#observations) | Full rational coefficient space and affine observation rank only. |
| [Finding](#finding) | [C147 v186 selection](../../claims/Yin_C_G0147_v186.md#decision-explicit-pisot-return-gaps) | Disk sweep with R1453 only. |
| [Finding](#finding) | [Disk sweep](../../claims/Yin_C_G0147_v186.md#torsion) | Probability kernels, moments and contraction of variation. |
| [Finding](#finding) | [C147 v190 selection](../../claims/Yin_C_G0147_v190.md#decision-torsion-corrections-for-divided-traces) | Atomic argument with R1464. |
| [Finding](#finding) | [Moment convention](../../claims/Yin_C_G0147_v190.md#support) | Positive powers from index zero. |
| [Finding](#finding) | [Periodic atoms](../../claims/Yin_C_G0147_v190.md#atomic) | Arbitrary modulus, mean square, almost periods, bilateral congruence and finite support. |
| [Finding](#finding) | [C934 v7 selection](../../claims/Yin_C_G0934_v7.md#decision-finite-quadratic-minima) | Approximation with R1939 only. |
| [Finding](#finding) | [Product kernels](../../claims/Yin_C_G0934_v7.md#energy) | Mass, concentration and uniform continuity in fixed dimension. |
| [Finding](#finding) | [C901 v166 selection](../../claims/Yin_C_G0901_v166.md#decision-primitive-plastic-salem-boyd-factors) | Root count with R0562 v1226. |
| [Finding](#finding) | [Plastic roots](../../claims/Yin_C_G0901_v166.md#roots) | Both signs, real exterior root, inverse, convergence and coprimality. |
| [Finding](#finding) | [C262 v2 selection](../../claims/Yin_C_G0262_v2.md#decision-complete-retained-adoption) | Retained minimal-relation bound and self-review. |
| [Finding](#finding) | [Minimal relation](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Relative degrees and squarefree grouping in the older torsion argument. |
| [Finding](#finding) | [Mann attribution](../../claims/Yin_C_G0345_v204.md#orders) | Secondary identification through Evertse for the rational relation bound only. |
| [Finding](#finding) | [Plastic cofactor](../../ledger/Yin_L_G0462_v24.md#all-delays) | Three conjugations and bounded degree of the removed cyclotomic product for either sign. |
| [Finding](#finding) | [Salem numbers](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Unique exterior root, inverse, neutral roots and degree at least four. |
| [Finding](#finding) | [Measure and Kronecker](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm and the measure-one characterization for irreducible nonzero unit factors, p. 322. |
| [Finding](#finding) | [Salem–Boyd convention](../literature/Hir06/readme.md#reciprocal-sequence-method-attribution) | Reversal on p. 497 and the minus sequence of §3.1 (4), p. 504. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity on each disk. |
| [Finding](#finding) | [Polynomial gcd](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 over a field, including the coefficient identity. |
| [Finding](#finding) | [Cyclotomic degrees](../literature/Bel17/Yin_U001.md#bel17-u001) | Irreducibility and conjugation by unit exponents on pp. 6–7. |
| [Finding](#finding) | [Sanders edition](../literature/San20/readme.md#arxiv-v5) | Version and statement locator. |
| [Finding](#finding) | [Fourier normalization](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Probability on the finite cyclic group and counting measure on the dual. |
| [Finding](#finding) | [Signed cosets](../literature/San20/Yin_U001.md#san20-u001) | Theorem 1.1 at fixed norm for integer functions, in the period dependencies only. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive probability and harmonic polynomial reproduction in the unit disk. |
| [Finding](#finding) | [McKee–Smyth edition](../literature/MS12b/readme.md#ms12b-salem-and-pisot-numbers-via-interlacing) | Retained arXiv v2 and pagination boundary. |
| [Finding](#finding) | [Boyd comparison](../literature/MS12b/Yin_U001.md#ms12b-u001) | Reported Theorem 7.1, sign and different cyclotomic cofactors. |
| [Finding](#finding) | [Interlacing scope](../literature/MS12b/Yin_U002.md#ms12b-u002) | Separate coverage and consecutive quotient results, for distinction only. |
| [Finding](#finding) | [R1358](Yin_R_G1358_v1.md#finding) | Independent check of the strict cone and root argument in v105. |
| [Finding](#finding) | [R1278](Yin_R_G1278_v1.md#finding) | Independent check of the three torsion conjugations in v26. |
| [Finding](#finding) | [R1400](Yin_R_G1400_v1.md#finding) | Independent derivative calculation at one in v146. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Independent fixed-input period, disk and record-scope checks in v225. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | CEF19, v6 Theorem 1.1, one-sided atomless mean square only. |
| [Finding](#finding) | [R1969](Yin_R_G1969_v1.md#finding) | Independent progression and period lemma in v227. |
| [Finding](#finding) | [R1971](Yin_R_G1971_v1.md#finding) | Independent review of the earlier costs and trace mechanism in v228. |
| [Finding](#finding) | [R1975](Yin_R_G1975_v1.md#finding) | Independent v229 roots, tests, divisibility, realization and trace checks, including source checks for Gauss’s lemma and approximation. |
| [Finding](#finding) | [R1976](Yin_R_G1976_v1.md#finding) | Independent plastic exclusion, degree estimate, v229 upper argument and disk scope. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent rank comparison only. |
| [Finding](#finding) | [R1453](Yin_R_G1453_v1.md#finding) | Independent disk probability and variation check. |
| [Finding](#finding) | [R1464](Yin_R_G1464_v1.md#finding) | Independent general atomic reduction. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Independent finite product approximation check. |
| [Finding](#finding) | [R0562 v1226](Yin_R_G0562_v1226.md#finding) | Independent plastic root calculation. |
| [Finding](#finding) | [R0532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of the rational block bound only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active assignment only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion alternatives only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Selected common objective only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total logarithmic measure and both alternatives, for comparison only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full coefficient information and scope of the inquiry. |
| [Finding](#finding) | [Periodic lifts](../../strategies/Yin_S_G0004.md#periodic-lifts) | Fixed-seed question and distinction from the two-term test. |
