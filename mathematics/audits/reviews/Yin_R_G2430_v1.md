---
author: Yin
---

# Independent review of the number of roots discarded after finite free addition

<a id="finding"></a>
## Bounds for the complementary degree and the displacement

At 2026-12-28T05:09 UTC I found the full argument of [C949 v3](../../claims/Yin_C_G0949_v3.md#statement) correct for (A)–(D), including arbitrary monic integral divisors with repetitions.
I worked for Sheng Yin as an isolated Codex reviewer with no part in developing or repairing the proof.
I checked the unassessed candidate with SHA-256 `DA7DCA23EF69D4CC75B7D1521D1CF5048C3ABAD8726F697B6A06BE397333FE98`.
I read the candidate and the necessary mathematical passages of its inputs and reported my first findings before consulting earlier assessments, reviews and the supporting source records.
The opening section was checked for the mathematical question and comparisons only.
I did not investigate the account of contributions, draft history, strategy or authorization.
This is a review of an intermediate result and leaves the existence of smaller exterior integral factors and of a shrinking sequence open.

### Input and contraction

Pairing opposite powers in the symmetric Laurent polynomial gives an integral monic \(Q\) because \(Z^j+Z^{-j}=T_j(Z+Z^{-1})\) for the stated monic \(T_j\) with \(j\ge1\).
Irreducibility of \(P\) in characteristic zero excludes repeated traces and either endpoint, and a torsion root would force zero measure.
For each fixed degree \(m\), the absolute coefficients at descending index \(i\) are at most \(2\binom mi\) once the multiplicative measure is at most two.
This proves the degree divergence both for the input and for positive measures of integral lifts bounded above by \(\mu\).
In a strict record the minimum includes competitors of the same degree, so even one integral factor with positive lift measure below \(\mu\) contradicts minimality.
No such minimum enters (A)–(D).

I checked the contraction and endpoint inputs of v1 against their arguments and the unchanged scope of R2427.
Each trace \(x=z+z^{-1}\) contributes \(\lvert\log\lvert z\rvert\rvert\) to the total logarithmic measure by the two focal distances.
In the unit disk comparison, multiplication by the selected inner roots clears the poles, and the zero-coordinate specialization gives \(-aZ\) times the reduced average with kernel \(f'/g\).
The closed interval bound on this kernel and the strong maximum principle give strict loss at any positive input measure.
The fixed-degree continuity and subharmonicity argument applies also at a drop of degree.
In the strip comparison the imaginary translations change only phases, so convexity reduces the upper estimate to one nonzero cost.
Interlacing allows at most one exterior trace for a real change in one entry.
The two square-root bounds in the half-planes then yield \(m(H^\sharp)\le 2\sqrt{2a}\sinh(\mu/2)\).

If there is an exterior integral factor, a monic irreducible one of degree \(h_0\) can be selected by Gauss's lemma.
Its lift is squarefree and nontorsion since one torsion root would put every conjugate trace in the interval.
The degree of a lift root is between \(h_0\) and \(2h_0\).
Voutier's lower bound for this root and the preceding estimate imply \((\log(2h_0))^{-3}\ll\sqrt a\,\mu\) eventually.
For \(a\le1/2\), v1 (8) would give \(a\ll\log(2h_0)/h_0\) after absorbing \(O(a\mu^2)\), contradicting that lower bound as \(h_0\to\infty\).
Hence \(a>1/2\) eventually and the same comparison gives \(\delta\to0\).
This use of v1 concerns just the selected irreducible factor.

### Ordered sums and the endpoint count

For real lists the single-entry rational function in v1 has simple poles with positive residues summing to one, so each ordered root is nondecreasing and translating the lists gives the simultaneous Lipschitz bound.
Matching the same \(l\) positions in two ordered root lists and then sorting their subset sums multiplies the bound by at most \(l\).
The polynomial of subset sums is symmetric in the root occurrences, with degree \(m=\binom gl\) in its first argument and homogeneous coefficient of weight \(j\) at index \(j\).
The line polynomial therefore has degree \(m\) with nonzero leading coefficient for \(t\) above the largest unperturbed sum.
For negative \(w\) the unperturbed order reverses, so the line is below every branch at the negative end and above every branch at the positive end.
At a shared crossing each meeting factor is \(O(\lvert w-w_0\rvert)\), counting all occurrences toward the multiplicity.
All \(m\) zeros are real, and the arguments at \(w=-\mathrm i\) are \(-\mathrm i\) times \(t+\mathrm i\eta,u,b\).
This excludes every subset sum with real part above the claimed bound, including ties and the case \(l=g\).

The limiting exceptional fraction for either sign is \(\arccos(7/8)/\pi<1/4\).
In the binary recurrence of v1 the previous ratio is at most \(8j/g\le2\) and \(1/4-1/32-2/32>1/8\), giving the asserted gap \(1/128\).
After clipping, the two upper bounds \(2a\) and \(2\delta\) sum to two and the common step is \(2\delta\) eventually.
Restoring an entry moves each ordered real root weakly upward with total increment equal to that entry's change by the trace coefficient.
Thus the total increment is bounded by \(2a\sum_i(\cosh v_i-1)=O(\mu^2)\).
Maximizing the signed prefix excess over all lengths, with zero allowed, transfers this bound to (F) by (E).

Clearing denominators in any monic rational factorization of a monic integral divisor gives primitive factors with positive leading coefficients.
Their product is primitive, so the rational scalar is one and both leading coefficients are one.
Distinct irreducibles have disjoint roots and hence divide \(H\) simultaneously even for a nonintegral \(H\).
Deleting the two endpoint factors removes precisely the possible double roots within individual lifted quadratics.
Consequently \(U^\sharp\) is squarefree of degree \(D=2h\), with \(0<m(U^\sharp)<\mu\).

The no-torsion assumption of C147 v45 is unnecessary for the reproduced discriminant calculation.
For \(0<r<1\) the logarithmic series converges absolutely even at unit moduli.
The mixed interior and exterior pairs give equality in the reflection bound, and same-side pairs use the closed disk inequality.
The ordered distances give the absolute discriminant, the radial denominators cost \(2(D-1)m(U^\sharp)\), and damping costs \(D-1\).
The diagonal contributes at most \(D\log(1/(1-r))\).
These estimates prove the required energy bound including torsion roots.
The triangle coefficients have uniformly bounded \(\sum_{n\ge1} n|c_n|^2\) by splitting at \(1/v\).
Up to \(D\), the replacement of the damped radii by unit radii costs \(O(\log(2D)/v)\) and the tail costs \(O(1/v)\).
Thus for \(h\delta>C\log(2h)\) with \(C\) sufficiently large the main term dominates both errors.
At least a constant times \(h\sqrt\delta\) distinct traces then each contribute at least \(c_1\delta/2\) in (F), since an inverse pair accounts for at most two phases and the signed cosine is positive.
This gives \(h\delta^{3/2}\ll\mu^2\), establishing (B) together with the small displacement case.

### Uniform moments and the integer matrix

Newton's identities preserve the degree bound \(2n\) in \(s\) through all collisions, while the initial simple roots have derivatives \(\bar c-x_i\) by differentiating the permutation average.
The entire segment satisfies the measure bound by contraction and continuity.
For \(n\le N=\lfloor c\log g\rfloor\) at any fixed \(c\ge4\), \(e^{2N\mu}=g^{o(1)}\) without a bound on \(\mu\log g\).
The Fourier coefficient bound and the derivative expansion give \(\sup|B''|\ll g n^5 e^{2n\mu}\), including the constant rescaling of the argument.
Through \(2N\) the reflected energy bounds each frequency \(j\) by \(O(\sqrt{jg\log(2g)})\), and replacing the exterior radii costs at most \(2j\mu e^{j\mu}\).
The first odd frequency in \(T'_{2n}\) contributes \(4n\) to the constant after multiplication by the trace, with all nonconstant coefficients summing in modulus to \(O(n^2)\).
Thus the linear term in the change is \(-4nR+O(Rg^{-1/2+o(1)})\).
The quadratic remainder is \(O(R^2g^{-1+o(1)})\), yielding the relative estimate (1) even for arbitrarily small positive \(R\).

Each discarded trace gives two inverse squared roots with product one, including coincidences.
Hence \(C\) has top coefficient one, and \(\sum_j\lvert\log\lvert\lambda_j\rvert\rvert\le4\mu\) gives the asserted column bound in aggregate.
The sign in (3) follows from \(\log W_U=-\sum_{n\ge1}S_{2n}(U)z^n/n\).
Integrality uses only \(Q,K\) and their monic lifts, with the formal inverse allowed by the unit constant term.
Even extension and \(D_0=-d\) make the centered second difference of \(-4R|n|\) equal to \(-8R\) at zero and zero elsewhere.
The other terms give the rank-one contributions and a remainder with operator norm at most \(4N\max |e_n|\).

For \(i\le d\) the principal minors have size \(N-i\), and repeated labels among their selected \(B_j\) columns force dependence even after row restriction.
At least \(N-2d\) columns therefore come from \(G\) in a nonzero term.
Hadamard's bound follows by orthogonally projecting successive columns off their predecessors, which preserves absolute volume and cannot increase the lengths.
Each radial exponent occurs at most once in a term.
The logarithms of the minor count, the column and label choices and the column lengths contribute at most \((1+2+1/2)C_0\log g+o(\log g)\) apart from the contraction factor.
Here \(4N\mu=o(\log g)\), and \((7/2)C_0+c\log(0.51)<0\) even at the limiting \(C_0=1/2,\ c=4\).
The first \(d+1\) integer coefficients vanish, giving nullity at least \(d+1\) by real symmetry.
Over \(\mathbb C\) a nonzero null vector therefore also lies in the kernel of \(\sum_j B_j\), which has codimension at most \(d\).
On this vector \(E\) acts by the scalar \(8R-M\), proving (4) even for \(d=0\) or an initial nearest-integer tie.

### Clearing denominators and excluding the final coefficient

Through degree \(N\) the coefficient norm of the exponent in the correction to \(C\) is at most \(N(|B-4R|+\max |e_n|)\le g^{-\sigma_0+o(1)}\).
The factor \(2^d e^{2\mu}=g^{o(1)}\) leaves (5) uniform for all \(d<n\le N\).
At \(n=d+1\) the multiplier \(2^n n!\le g^{C_0+o(1)}\) forces the integer to vanish, and all summands except \(M^n\) are even.
For integral \(B\), taking the first multiple of \(p\) greater than \(d\) forces every term of \(n!f_n\) below the top one to vanish modulo \(p\).
Each previously established \(q\mid B\) removes all of the \(q\)-denominator since \(v_q(j!)\le j\).
For \(p>d\) only \(p\) remains, and for \(p\le\eta d\) the entire factorial has exponent at most \((1+\eta)C_0+o(1)<\sigma_0\) in base \(g\).
In the middle range \(n\le2d\) and each remaining prime occurs at most \(2/\eta\) times for large \(d\), so the dyadic central binomial bound gives \(\exp(O_\eta(d))\) for the denominator.
Bounded \(d\) only requires a bounded multiplier in this range.
This proves the induction uniformly through \(N\).
In the reverse estimate the central binomial coefficient contributes at most one copy for each prime power up to \(N\), so extra copies cost at most \(N^{\sqrt N}\).
The resulting prime product is at least \(g^{c\log2-o(1)}\), forcing \(B=M=0\).

Now \(0<R\le g^{-\sigma_0+o(1)}\).
Dividing the truncated linearization error by \(R\) costs \(O(2^d e^{2\mu}(Ng^{-1/2+o(1)}+N^2R))=o(1)\).
The two terms \((1-z)C\) and \(-4RzC\) contribute exactly \(-1\) and \(-4R\) at degree \(d+1\), also for the empty product.
This puts an integer strictly between \(-2\) and \(-1\).
Any failure of (A) gives (2) with \(C_0<\sigma_0\) since \(d=2k\).
For (D), \(d\le C_1\log g\) gives \(2^d\le g^{C_1\log2}\), and choosing \(c>C_1+1\) leaves the needed coefficient within the interval.
The same relative error tends to zero whenever \(C_1\log2<\min(u,1/2)\), which suffices for the lower limit.

For \(h\ge g^{\lambda+o(1)}\), (B) gives \(R\le g^{1-2\lambda/3+o(1)}\), and \(\lambda>3/4\) makes that exponent strictly below \(1/2\).
Substitution gives (C) and the constant \(1/12\) at \(\lambda=1\).
An irreducible exterior factor of bounded complementary degree would itself supply \(g-O(1)\) distinct roots and hence contradict (C).
The maximal integral divisor may include every integral irreducible with its full multiplicity since they are pairwise coprime.
The distinct-root count is used only in (B) and its consequences.
The cofactor estimates count all remaining occurrences and require no integrality of the cofactor.

### Comparisons and source evidence

The bounded-displacement whole-output obstruction of v1 is included in (A) with \(\rho=0\).
The padded input of v2 is reducible for \(g>1\) and its small quantity involves the additional scale \(\sqrt a\).
That construction is only a comparison and its equivalence proof was outside this review.

I found the recorded sources adequate for the uses here.
I checked the retained source inspections and relevant earlier findings at the scopes below without reopening the original PDFs or independently auditing external proofs.
Den09, arXiv:0905.0604v1, p. 1 uses Haar probability, and the total logarithmic root product in its inspection has no division by degree.
The permutation coefficient \(\binom{g-i}{j}/\binom gj\) agrees with MSS15, arXiv:1504.00350v2, Definition 1.1 on p. 2.
The polarization and real-root attributions in v1 have the page checks in R2427, and v1 gives direct proofs.
For the product of primitive polynomial factors I used Hungerford, Lemma III.6.11, pp. 162–163, over \(\mathbb Z\).
I accept Voutier's theorem in arXiv:1211.3110v1, pp. 1 and 3, at its recorded statement scope \(d h(\alpha)=\log M(\alpha)\) for a nonzero nontorsion algebraic number of degree \(d\ge2\).
The strict-record comparison uses only minimality once the stated input class is fixed.
I checked the recorded Smyth threshold for the passage to that class in C933 v35.
The column bound is the diagonal case of the positive definite determinant inequality in Nayak, arXiv:1704.05421v2, Theorem 1.1 on p. 2, applied to the Gram matrix of independent columns.
Dependent columns give zero directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0949_v3.md#origin) | Mathematical scope of the cofactor test and comparisons with v1 and v2. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0949_v3.md#statement) | All hypotheses, quantifiers, constants, multiplicities and conclusions (A)–(D). |
| [Finding](#finding) | [Subset sums](../../claims/Yin_C_G0949_v3.md#subsets) | Homogeneity, ordered crossings, clipping, restoration and (E)–(F). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0949_v3.md#density) | Union of factors, endpoint exclusions, torsion, reflected energy, triangle and (B). |
| [Finding](#finding) | [Moment interval](../../claims/Yin_C_G0949_v3.md#interval) | Derivatives, frequency bounds, uniform Taylor error and relative estimate (1). |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0949_v3.md#quotient) | Subsequence, discarded radii, inverse pairs and integral formal series. |
| [Finding](#finding) | [Matrix](../../claims/Yin_C_G0949_v3.md#matrix) | Centered differences, rank, minors, nullity and nearest integer estimate. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0949_v3.md#denominators) | Truncation, parity, induction for all primes, denominator sizes and prime product. |
| [Finding](#finding) | [Small displacement](../../claims/Yin_C_G0949_v3.md#small) | Coefficient contradiction, empty cofactor and both lower limits (A) and (D). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0949_v3.md#limits) | Maximal integral divisor, bounded complement, consequence of (C) and existence limits. |
| [Finding](#finding) | [C949 v1 definitions](../../claims/Yin_C_G0949_v1.md#test) | Convolution, trace cost, contraction (1), factor estimate (2) and record descent. |
| [Finding](#finding) | [Real roots](../../claims/Yin_C_G0949_v1.md#real) | One-entry comparison, monotonicity and the uniform Lipschitz estimate. |
| [Finding](#finding) | [Strict contraction](../../claims/Yin_C_G0949_v1.md#strict) | Deleted kernel, continuation and the interior maximum principle. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0949_v1.md#scale) | Concentration and the small-\(a\) upper bound used for the exterior factor. |
| [Finding](#finding) | [Loss](../../claims/Yin_C_G0949_v1.md#loss) | Real-shift loss in (1) only. |
| [Finding](#finding) | [Angles](../../claims/Yin_C_G0949_v1.md#angles) | Recurrence, limiting exceptional fractions, triangle coefficients and endpoint estimates. |
| [Finding](#finding) | [Edge](../../claims/Yin_C_G0949_v1.md#edge) | Line comparison, binary recurrence and the constant in (7). |
| [Finding](#finding) | [Exterior factor](../../claims/Yin_C_G0949_v1.md#factor) | Applicability of (2) to one irreducible factor and exclusion of small \(a\). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0949_v1.md#moments) | Polynomial dependence, root velocity and the frequency expansion in (9). |
| [Finding](#finding) | [Whole polynomial](../../claims/Yin_C_G0949_v1.md#whole) | Comparison with the bounded-displacement obstruction only. |
| [Finding](#finding) | [Previous limits](../../claims/Yin_C_G0949_v1.md#limits) | Previously uncovered proper cofactors at bounded displacement. |
| [Finding](#finding) | [Attribution](../../claims/Yin_C_G0949_v1.md#attribution) | Sources of the polarization and real-root assertions proved locally. |
| [Finding](#finding) | [C949 v2](../../claims/Yin_C_G0949_v2.md#equivalence) | Different padded input and scaled smallness condition only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Coefficient finiteness, strict minima and reciprocal tail. |
| [Finding](#finding) | [C147 v45](../../claims/Yin_C_G0147_v45.md#energy) | Ordered reflected discriminant estimate (2) and scope of its extension. |
| [Finding](#finding) | [C948 v6](../../claims/Yin_C_G0948_v6.md#traces) | Focal distance identity for each inverse pair. |
| [Finding](#finding) | [C904 v28](../../claims/Yin_C_G0904_v28.md#contraction) | Bounded-degree continuity and subharmonicity in holomorphic parameters. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total one-variable logarithmic measure with unit-circle roots. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Gauss's lemma over the integers and monic rational factors. |
| [Finding](#finding) | [MSS15](../literature/MSS15/Yin_U001.md#finite-free-definitions) | Definition 1.1 and the monomial coefficient normalization. |
| [Finding](#finding) | [MSS15 edition](../literature/MSS15/readme.md#yin-arxiv-v2) | Theorem 1.3 attribution in v1 through R2427. |
| [Finding](#finding) | [BBL09](../literature/BBL09/readme.md#edition) | Polarization attribution in v1 through R2427. |
| [Finding](#finding) | [Voutier via JT26](../literature/JT26/Yin_U001.md#external-inputs) | Statement and height convention used by v1. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Degree of a single lifted root and total logarithmic lower bound. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for the record comparison. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | Diagonal determinant inequality for the nonsingular Gram matrix, for attribution. |
| [Finding](#finding) | [R2427](Yin_R_G2427_v1.md#finding) | Unchanged v1 inputs and source checks, excluding any extension of the old review to v3. |
| [Finding](#finding) | [R2429](Yin_R_G2429_v1.md#finding) | Padded input and scope of the v2 comparison. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Bounded degree and strict record comparison only. |
| [Finding](#finding) | [R1297](Yin_R_G1297_v1.md#finding) | Reflected ordered pairs and damping in C147 v45 (2) only. |
