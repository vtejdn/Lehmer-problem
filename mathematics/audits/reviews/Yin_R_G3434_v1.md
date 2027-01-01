---
author: Yin
---

# Independent review of the recovery of reciprocal polynomials in C910 v19

## Finding

At 2027-01-01T19:39 UTC I found the full [statement](../../claims/Yin_C_G0910_v19.md#statement) supported under its stated hypotheses, including both families of examples.
This finding covers the working file `Yin_C_G0910_v19.md` with SHA-256 `895A29C2975CC50CE3F56CD89AC66A04774357A108629E3775F8C627B3974BE1` and only that revision.
I worked as a fresh isolated agent for Sheng Yin and had no role in developing the proof.
I read the candidate and the relevant mathematical bodies with assessment histories withheld, checked the reasoning and recomputed the certificates before consulting prior decisions, review evidence or source assessments.
I then checked the selected decisions and the applicable passages of [R3181](Yin_R_G3181_v1.md#finding), [R3182](Yin_R_G3182_v1.md#finding), [R3192](Yin_R_G3192_v1.md#finding) and [R3193](Yin_R_G3193_v1.md#finding) concerning positive binomials and Newton's recursion.
I checked both arguments directly.

One qualification in the closing summary matters when it is read separately.
The first $g$ products force algebraicity of the coefficients over $\mathbb Q(B_1,\ldots,B_g)$.
The conclusion over $\mathbb Q$ uses the rational data in the statement, and algebraic data would also suffice.
For example, at $g=1$ a transcendental real trace $t>2$ gives $B_1=2+t$ and coefficient $-t$.
This qualification leaves the stated theorem intact.

### Observations and finite fibers

The constant coefficient is one and inversion pairs every root with equal multiplicity since the fixed points are excluded.
Disjointness of the node sets follows because a trace determines the pair of roots of a monic quadratic with constant term one.
The recurrence for the traces of powers is triangular with unit diagonal, so passing between $F$ and $P$ preserves the coefficient ring.
The two choices of a square root differ by a sign which cancels in every odd ratio, and inversion leaves each sum unchanged.
For $1+z^n$ the possible orders are exactly $2j$ with $j\mid n$ and $n/j$ odd.
The order two factor for odd $n$ gives $D_1$, and interchanging $s-t_i$ with $t_i-s$ gives the sign $(-1)^{gd_j}$.
This proves (4), including $B_1=(-1)^g F(-2)$.
The symmetric polynomial input applies over $\mathbb Z[c_0,\ldots,c_{g-1}]$.
Nonvanishing permits triangular division, and the same division through a finite index only needs nonvanishing through that index.

In the homogeneous reduction multiplication by $U$ is well defined modulo $(I,UV)$ on classes modulo $(I,V)$.
Its image is precisely the kernel of reduction modulo $(I,U)$.
The resulting dimension inequality needs no injectivity at the left.
Iteration counts repeated factors separately and ends in $M$ quotients of dimension one by interpolation at distinct nodes, including the case of an added disjoint singleton.
Extension of scalars preserves the rank of the homogeneous relations degree by degree.
A homogeneous monomial basis of the leading quotient includes the constant, and replacing each leading relation by $b_j-a_j$ lowers the remaining degree in $c$ over $A$.
Thus every specialization has dimension at most $M$.
Evaluation makes each coordinate algebraic over the data field, and interpolation on any finite set of solutions makes its evaluations independent even in a nonreduced fiber.
Taking the exponents in (4) gives both stated bounds, including the empty product for $g=1$.

### Branches and recovery

For the groups omitting $E_2$, the free parameter $T$ makes $t$ transcendental and keeps every other node off the zero set of $F_0$.
The differential of each unsquared product is a nonzero multiple of evaluation at just its chosen node.
Together with evaluation at $-2$ these rows solve for each homogeneous part in (5) uniquely.
The constant terms in the formal variables distinguish node choices and the unsquared equations distinguish signs.
Substitution of the independent squares embeds $A$ into the common fraction field.
The $M$ independent evaluations force the spanning set to be a basis of size $M$ over that field.
A nontrivial $A$-relation would survive this injection.
This proves freeness and validates specialization of the multiplication matrix.

Equality of the constant observations gives the same double zero $-2H(-2)$ in $T$, hence a common $t$.
The linear coefficient in (6) is twice $-tH(0)$ times the interpolated first variation at zero.
All prescribed zeros of $\ell_j$ avoid zero and the remaining factors $H(s)$ are nonzero.
The numerator can vanish in $t$ only at zero, outside every pole set.
Thus the pole set determines the omitted node even for a singleton, and with all nodes fixed the coefficient determines $\epsilon_j$.
Distinct eigenvalues give a nonzero discriminant whose pullback stays nonzero by freeness and elimination of the parameters.
Real simple traces above two furnish an open set of admissible inputs.
At any observed simple root the evaluation row spans the left eigenspace and takes value one on the constant.
The normalized linear system over the data field therefore recovers every coordinate even if other roots are multiple.
A repeated observed root gives no conclusion about the number of distinct solutions.

For the signed test, the $2^g$ indexed products have product one by sign balance and are closed under inversion.
Their first $2^{g-1}$ power sums determine half the coefficients by the formal logarithmic derivative, and reciprocity determines the rest.
One can match $D_1$ for both lists by negating one square root, which negates all indexed products.
Consequently all squared power sums agree.
The Vandermonde system on distinct nonzero subset products recovers multiplicities after collisions.
In C931 v9 the common integral grading exists by avoiding finitely many hyperplanes after quotienting out torsion.
Orienting negative degrees extracts the lowest monomial, and the least positive component then counts individual oriented factors.
Multiplication by a positive-degree binomial preserves the lowest component of every nonzero finite sum, so cancellation is injective even with torsion in the generated group.
Each oriented multiplicity is twice the original count on either side of its inverse pair.
Since $2^{g-1}\ge g$, rational signed data give algebraic coefficients.
Every conjugate preserves the signed data by (4) and the absence of torsion, so uniqueness and the fixed field give rational coefficients.
Equation (4) also gives the converse.

### Exact checks of the quintics

I recomputed the two certificates with integer and rational arithmetic from the displayed data.
The ascending coefficient vectors of $J$ are $(12070141,3005400,-2899440,-907200,-32400)$ and $(-179789,-427740,-8010,24300,-2025)$.
At the two endpoints the floors of $L^4J/10^{34}$ are respectively $(418,-17)$ and $(21,-19)$, all with nonzero remainders.
The endpoint bounds for the affine functions $Q$ and $N'+x_0Q'$ hold throughout each interval, with constant sign for $Q$.
The bound at $y_0$ and the derivative estimate give $|x-x_0|<4\cdot10^{-7}/360<2\cdot10^{-9}$.
Reducing $F$ modulo the three quadratics reproduces all three linear remainders.
Before imposing $J=0$, the difference between $144(U^2+UV-V^2-v)$ and the claimed multiple of $Q(y)x+N(y)$ is exactly $180(x^2-2y^2-R)$ in both columns.
Together with the evaluations at $-2,0,1$ this gives both signed tuples and both lists of $B_n$ in the statement.
The second column has primitive absolute values $8,2,3,6,2$.

The error bound for $F$ follows from $|A_0(Y)|\le 2.01\cdot4.01\cdot3.01$ on the indicated disk.
Direct evaluation of $F_*$ reproduced both pairs $(G,H)$, all sixteen endpoint floors, the scaled values $-5959520,-67217216$ at two and the final floors $48,1945$.
All signs survive the error, giving five disjoint intervals and hence five simple traces per column.
Only the trace above two contributes to the measure, and $m(P)^2<t_5-2$ gives the two strict upper bounds.
The product of one quadratic at the roots of another equals the squared trace difference, which gives the fourth powers in (7).
The two endpoint gap products exceed $106.7$ and $112.25$.
Using the stated lower bounds for $|F(2)|$ gives absolute discriminants above $6428$ and $711251$.
The upper bounds give $|P(1)|<1$.
For the sixth reading I obtained the center $(U_6,V_6)=(-38978654949/10^{10},-78521717521/(3\cdot10^{10}))$ in I.
In II the center is $(12847354399/(2\cdot10^{10}),-12855756551/(6\cdot10^{10}))$.
Allowing $4\cdot10^{-9}$ on each coordinate keeps $U_6^2-3V_6^2$ negative in I and positive in II.
Squaring the endpoint bounds and multiplying by $e^2$ puts $B_6$ in $(114.86887,114.86889)$ and $(0.30230,0.30231)$, respectively.

I reduced the two quartics at $7$ and $11$, respectively.
For the two embeddings I obtained $(J,J',Q,x)=(0,15,11,34)$ at $45$ modulo $59$ and $(0,6,1,1)$ at $1$ modulo $7$.
I substituted these residues in the quintics and reproduced all four reduced polynomials.
Successive multiplication by $X$ modulo each polynomial reproduced both power columns and the three intermediate powers at $59$.
Each supplied $b$ multiplied by $X^{q^2}-X$ reduced to the constant one.
This excludes factors of degrees one and two, enough in degrees four and five.
Scaling to minimum valuation zero preserves nonzero products on reduction, and the leading valuations then sum to zero, preserving both degrees.
Thus each $J$ is irreducible over $\mathbb Q$ and $a$ is irrational.
At the lifting primes the derivative is a unit, so the lifted simple root supplies an embedding of the entire quartic field and both denominators are units.
Irreducibility of the reduced quintic therefore gives irreducibility over $\mathbb Q(y)$.
In the splitting field of $P$ the trace orbit reaches the exterior trace from each index.
The other traces then all correspond to roots of modulus one, so taking absolute values in any relation modulo torsion forces the chosen exponent to vanish.

### The prime family

For odd $\chi$ the zero frequency vanishes and orthogonality of additive exponentials gives $|\tau(\chi)|^2=p$.
The sine sum against $\chi$ equals $\overline\chi(n)\tau(\chi)/i$ by oddness, also at multiples of $p$.
The argument of $1-\zeta^a$ is $\pi a/p-\pi/2$ for $1\le a<p$.
The character has bounded partial sums by periodicity and zero mean, and $r^n/n$ decreases to zero, giving a uniform tail bound $O_p(1/N)$ as $r$ tends to one.
The radial limit of the weighted sine sums is $-\pi S(\chi)/p=\tau(\chi)L(1,\overline\chi)/i$.
The conjugate character is nonprincipal, so the cited nonvanishing gives $S(\chi)\ne0$.
Doubling subtracts $p$ on the upper half, whose character sum is the negative of the lower one.
The alternating sum is twice the even sum and has factor $2(1-2\chi(2))/p$, which cannot vanish.
The geometric expansion of the tangent quotient now gives a nonzero first row pairing for each odd character.
The inner products on the half period are half those on the full group, so the $h$ odd characters restrict to a basis.
Multiplication by $n$ permutes the full residue set, giving the factor $\overline\chi(n)$ in row $n$ and hence an invertible map to the conjugate basis.

After clearing denominators the inverse column substitution contributes the scalar $-w_i^{-h(h+1)/2}$ relative to column $i$.
The three substitutions give prime kernels over the integers and the corresponding factors are pairwise nonassociate.
Their number is $h+2\binom h2=h^2$.
All the exponents $k,j-i,i+j$ are nonzero modulo $p$ and so is each $kn$ in a clearing factor.
The norms are consequently $p$ for each extracted factor and one for each denominator.
The remaining nonzero integral polynomial value has absolute norm at least one.
The signed permutations act on the columns of the original quotient matrix $iT$, so every conjugate determinant has modulus $|\det T|$.
This yields $|\det T|\ge p^{h/2}$.
Bounding each cofactor by the product of the remaining absolute row sums gives (8) since summing $p/(p-2k)$ costs $O(p\log p)$.

The extra copy of one and the permuted grid give $B_n=4$ initially for every $1\le n\le h$.
The perturbed logarithms are real and smooth throughout the ball because $n\rho/2$ is smaller than half the initial pole clearance.
Differentiating gives $-T$ at zero, and the entrywise change is $O(p^3\rho)$, hence $O(p^4\rho)$ in row sum.
Since $\log\cosh v\le v^2/2$, the initial residual is $O(p\mu^2)$.
The derivative norm of $G$ is at most $p^{-p/12+o(p)}$ and $\|G(0)\|_\infty/\rho$ is at most $p^{-p/6+o(p)}$ uniformly in the chosen range of $\mu$.
This gives a contraction into the closed ball and an exact solution.
Through $h=g-1$ each signed even reading is $\pm2$ and each odd ratio is $\pm1$.
Only $e^\mu$ contributes to $m(P)$.
Apart from the real pair each original distance is bounded below by a constant times $1/p$, giving a total logarithmic error $O(p^3(\mu+\rho))$ and preserving simplicity.
The derivative product $p^{p-2}$, the two sets of cross distances contributing $p^4$ and the real squared distance asymptotic to $4\mu^2$ give $|\operatorname{disc}P|=(4+o(1))\mu^2p^{p+2}>1$.
The corresponding product at one is asymptotic to $p\mu^2$, which tends to zero.

Strict monotonicity permits a transcendental exterior trace in the prescribed interval.
Nonvanishing of the first $g-1$ products precludes a trace at any of their nodes, before any global torsion conclusion is needed.
An algebraic trace would add a disjoint singleton with evaluation zero and force all coefficients, hence the exterior trace, to be algebraic.
For each chosen transcendental trace the translation on a transcendence basis extends over the finite algebraic extension into $\mathbb C$.
After subsequence extraction each fixed nonzero primitive product forces at least one other trace to tend to a node in that group, since otherwise the escaping factor makes its modulus unbounded.
Disjointness exhausts the other $g-1$ traces.
Their quadratic roots approach modulus one, including at a limiting endpoint, while the chosen representative tends along a further subsequence to zero or infinity.
The torsion value is fixed, so the chosen exponent vanishes.
This proves joint independence for the examples at every sufficiently large odd prime.

### Source scope and limits

I checked the cited local source records at the passages and editions listed below and found their evidence sufficient for these uses.
I accepted the identified classical statements at their recorded editions and checked the hypotheses and local deductions without independently reauditing the original proofs.
The centered Jensen formula handles circle zeros and yields the root sum after removal of any monomial at zero.
The probability normalization retains the leading coefficient and uses natural logarithms without degree normalization.
I did not reread the original publications.
The class number formula and cyclotomic zeta factorization underlying the cited nonvanishing theorem are outside this review.
The earlier congruence and comparison results supply context only, apart from the two explicitly checked reconstruction steps and the definition of $W_1(1)$.
Here $W_1(1)=\log|P(1)|<0$ in every example.
Recovery on the exceptional locus remains unsettled by this argument.
The examples have nonintegral coefficients, and this intermediate finding gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C910 v19 context](../../claims/Yin_C_G0910_v19.md#origin) | I checked the distinction between exact consecutive products and the preceding comparisons. |
| [Finding](#finding) | [C910 v19 statement](../../claims/Yin_C_G0910_v19.md#statement) | I checked all hypotheses, both fiber bounds, both recovery claims and every assertion about the examples. |
| [Finding](#finding) | [Primitive products](../../claims/Yin_C_G0910_v19.md#products) | I checked the trace conversion, disjoint orders, odd normalization, signs and successive divisions in (4). |
| [Finding](#finding) | [Finite algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I checked the homogeneous bound, specialization, singleton extension, formal solutions, freeness and characteristic polynomial. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0910_v19.md#separation) | I checked the double zero, pole sets, signs, discriminant pullback and normalized linear recovery. |
| [Finding](#finding) | [Signed recovery](../../claims/Yin_C_G0910_v19.md#signed) | I checked the half-length recursion, common square root choice, uniqueness with multiplicities and rational descent. |
| [Finding](#finding) | [Quintic data](../../claims/Yin_C_G0910_v19.md#quintics) | I recomputed the defining quartics, parameter bounds, primitive remainders and signed observations. |
| [Finding](#finding) | [Real root certificates](../../claims/Yin_C_G0910_v19.md#intervals) | I checked the exact signs, errors, degree count, measure, discriminant, value at one and sixth reading. |
| [Finding](#finding) | [Quintic fields](../../claims/Yin_C_G0910_v19.md#fields) | I checked the four residue certificates, lifting, irreducibility, irrationality and orbit argument. |
| [Finding](#finding) | [Tangent matrix](../../claims/Yin_C_G0910_v19.md#tangent) | I checked the Gauss sums, radial limit, nonvanishing, doubling identity and character basis. |
| [Finding](#finding) | [Cyclotomic norm](../../claims/Yin_C_G0910_v19.md#determinant) | I checked polynomial divisibility, norms, conjugate moduli and the inverse row sum bound. |
| [Finding](#finding) | [Perturbation](../../claims/Yin_C_G0910_v19.md#angles) | I checked the uniform contraction, exact observations, root separation, discriminant and evaluation at one. |
| [Finding](#finding) | [Transcendental traces](../../claims/Yin_C_G0910_v19.md#independence) | I checked the extra singleton, field embeddings, limiting nodes and each exponent in a torsion relation. |
| [Finding](#finding) | [Limits of recovery](../../claims/Yin_C_G0910_v19.md#limits) | I checked the data field qualification, exceptional case and failed inequality at one. |
| [Finding](#finding) | [C931 v9](../../claims/Yin_C_G0931_v9.md#rigidity) | I checked recovery of nontorsion inversion-stable lists from equal positive binomial products with collisions. |
| [Finding](#finding) | [C931 v11 recursion](../../claims/Yin_C_G0931_v11.md#moments) | I checked the formal elementary symmetric recursion over characteristic zero through the middle coefficient. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I used the primitive order factorization and integrality from page 3 and Theorem 7 on pages 6–7. |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 on page 100 over the integral coefficient polynomial ring. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed field and the orbit of a trace in characteristic zero on pages 42 and 44–46. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the field sizes, Frobenius powers and multiplicative cyclicity used on pages 65–66. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I used Lemma 5.9 and Theorem 5.10 on pages 83–84 for all primitive conjugates over the rationals. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability integral and natural logarithm in section 1 of the first arXiv version. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the root sum with the leading coefficient retained. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of the centered formula (1.2) and the circle zero argument on pages 3–4 of Part I. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the monic specialization of the discriminant convention in section 9 of the second arXiv version. |
| [Finding](#finding) | [Con26e U001](../literature/Con26e/Yin_U001.md#con26e-u001) | I checked Theorem 4.1 on page 6 for the two simple roots over the corresponding completions. |
| [Finding](#finding) | [Sut21b U001](../literature/Sut21b/Yin_U001.md#sut21b-u001) | I checked Lecture 19, Theorem 19.16 on page 12 for the conjugate of each odd character. |
| [Finding](#finding) | [Hil05 attribution](../literature/Hil05/readme.md#factors) | I checked the attribution of the grading method in C931 v9 and the separate local argument for positive signs. |
| [Finding](#finding) | [C910 v15 comparison](../../claims/Yin_C_G0910_v15.md#statement) | I checked the fixed order scope of the protected evaluations as context. |
| [Finding](#finding) | [C1038 v1 comparison](../../claims/Yin_C_G1038_v1.md#statement) | I checked the simultaneous quantifiers and the definition giving the strict inequality at one. |
| [Finding](#finding) | [C931 v10 comparison](../../claims/Yin_C_G0931_v10.md#statement) | I checked the dyadic interval congruence setting as context. |
| [Finding](#finding) | [C931 v11 comparison](../../claims/Yin_C_G0931_v11.md#statement) | I checked the common list at each successful prime in the one-level comparison. |
| [Finding](#finding) | [G0002 scope](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full integer domain and total logarithmic normalization only to delimit the intermediate claim. |
