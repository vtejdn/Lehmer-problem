---
author: Yin
---

# Independent review of common projections and mixed sign words on a dyadic grid

## Finding

At 2027-01-01T05:41 UTC I found no mathematical gap in the full argument of [C931 v7](../../claims/Yin_C_G0931_v7.md#statement) at its stated scope.
The SHA-256 of the entire working file I reviewed is `92A8E77958958A905D3A386B8E2D47F3E561877B655D9CE352AB7472D4EDEB37`.
Sheng Yin is the human record author.
I worked as a delegated agent in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the review requirements and the mathematical objective.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then compared the selected input decisions, the relevant portions of their reviews, the supporting passages in older records and the local source evidence.
I compared the matrix and price interfaces with [R3163](Yin_R_G3163_v1.md#finding), [R3164](Yin_R_G3164_v1.md#finding), [R3165](Yin_R_G3165_v1.md#finding), [R3166](Yin_R_G3166_v1.md#finding), [R3172](Yin_R_G3172_v1.md#finding) and [R3173](Yin_R_G3173_v1.md#finding).
For the grids, records, rational family, Salem construction and determinant I checked the relevant scope in [R1797](Yin_R_G1797_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R1478](Yin_R_G1478_v1.md#finding), [R1668](Yin_R_G1668_v1.md#finding), [R1241](Yin_R_G1241_v1.md#finding), [R1317](Yin_R_G1317_v1.md#finding) and [R1908](Yin_R_G1908_v1.md#finding).
I used no proposer discussion or defense.

The matrix rates, the common integral projections, the sign translates and the arithmetic comparisons hold without a price assumption.
The four-site assertions require the stated joint hypotheses on one price.
This finding concerns the intermediate claim alone and makes no Task decision.

### The two images and the local generator

The shift of $z^N+1$ by one has constant term two and reduces to $z^N$ modulo two, including for $N=2$.
Irreducibility gives full rank for every nonzero rational polynomial of degree below $N$.
The evaluation matrix divided by $\sqrt N$ is unitary by character orthogonality and intertwines multiplication with pointwise multiplication.
Negation permutes the grid, so the two absolute determinants coincide.

Write the horizontal matrix as $[M_+\ M_-]=AT$, where the columns of $A$ form a lattice basis of $\mathfrak a$.
Successive coordinate quotients give $|\det A|=G$, and inclusion of the first image gives $G\mid R$.
Expanding the determinant of $T$ times its integral right inverse expresses one as an integral combination of the maximal minors of $T$.
The common divisor for the original matrix is therefore exactly $G$.
For the signed permutation $D$ induced by inversion of $z$, one has $D^2=I$ and $D M_Q^t D=M_Q$ because the shift is orthogonal.
Thus $\operatorname{diag}(D,D)[M_+\ M_-]^tD=U$.
The transpose and signed permutations preserve the absolute maximal minors up to reordering.

At two the multiplicity $s$ is below $N$ by primitivity and the degree bound.
Every grid root is primitive of order $2N$, so evaluation gives the stated product of the $N$ factors $1-z^j$ with odd $j$ and its value two.
After extracting $\pi^s$ the lifted error from $2B_\pm$ lies in $\pi^{N-s}A_N$.
The remaining factors are units modulo two, including at $s=0$.
The determinant of multiplication by $\pi$ has modulus two, so $[A_N:\pi^s A_N]=2^s$.
The two inclusions between the first image, the joint ideal and $\pi^s A_N$ force both dyadic valuations to equal $s$.

For odd $p$ the relevant reduction is $\mathfrak a/p\mathfrak a$ in its own integral basis, even when $p\mid G$.
The characteristic polynomial of the shift survives that reduction and is separable.
On each eigenline at least one generator has nonzero projection since the pair generates the module.
The projection polynomial has nonzero denominator $N\lambda^{N-1}$, so vanishing for either generator is constant on each irreducible factor.
Bézout coefficients for the two coprime products select a single lift $a$, with a constant choice when one group is empty.
The powers of the shift applied to the resulting $Q$ span every eigenline after extension, hence give full rank before extension.
Consequently $[\mathfrak a:QA_N]$ is prime to $p$, which proves (6).

The adjugate identity shows that the index times every vector of $\mathfrak a$ lies in $QA_N$.
Dividing by it in the two reverse representations gives rational maps integral at $p$.
The forward representation is integral already.
The two compositions in (7) and the unit entry norm of $U$ force $\|M_Q\|_p=1$.
These contractions only require the indicated identities on the targets.

### Rates and the common projection

At a finite prime maximal pivots give rational elimination multipliers integral there.
The elementary row and column additions, swaps and their inverses contract the maximum norm, as do their exterior and tensor powers.
Thus the top exterior norm is $p^{-\operatorname{ord}_p G}$ for $U$ and $p^{-\operatorname{ord}_p R}$ for either square matrix.
At infinity the joint Gram eigenvalues are $2r(t)^2$.
The factor $\sqrt2$ in each singular value cancels the same factor in the entry norm $\sqrt{2N}C$ in the rank-$N$ threshold.
For one sign the corresponding values are $|P(\pm t)|$ and $\sqrt N C$.
This gives every local entry of (3).
Only primes dividing $R$ can contribute, and the sum of the finite terms is the normalized log of the corresponding integer.
The geometric mean inequality and the identity $N^{-1}\sum r(t)^2=C^2$ give $q\le J\le\log C$.

In the two-site type estimate the error on a constant-modulus block of size $m$ and modulus $t$ at budget $r_0<m$ is at least $\sqrt{m-r_0}\,t$ at infinity and $t$ at a finite place by restriction to the kernel.
Truncation below the entropy cutoff gives the matching exponent, with rational approximation of the two rank factors at infinity.
For unequal moduli a displacement at the uniform vector toward a larger modulus increases the linear term to first order while entropy has zero first variation.
This checks exclusion of every positive limiting endpoint at positive discount.
Equal moduli give zero, and rank budgets at most one give no positive rate.
Strict slack permits one discount on the tail of a fixed finite list.

The intersection $K$ is the kernel on $\mathbb Z^n$ of the stacked rational approximants.
The quotient $\mathbb Z^n/K$ is finitely generated and torsion free, with rank bounded by the sum of the rational ranks after tensoring with $\mathbb Q$.
Lifting a basis splits the quotient map integrally and gives $S_k^2=S_k$ with $(I-S_k)\mathbb Z^n\subset K$.
The fixed list length is absorbed by halving the discount for large $k$.
Right multiplication by $I-S_k$ contracts each finite error since its entries are integers.
For the joint matrix this controls the largest error over all words through one stacked target.
It costs no factor $2^k$ in the rank estimate.
There is no bound here on the real norm of the splitting.

For a deficient integral multiplication map the determinant vanishes also modulo two.
The augmentation ideal in the truncated $\pi_j$ variables has power $k(N-1)+1$ equal to zero.
Thus the multiplier has zero constant term and its complement is invertible there.
Right composition preserves nonvanishing of the reduced target, giving relative error one.

### Four sites and rational arrays

For $\epsilon=-1$ a primitive $2N$-th root and its square provide both scalars for C931 v6.
The output map $UM_+^{-1}$ and projection onto the first component give both price inequalities at the single lower right site.
This yields $(L+\sqrt{1+L^2})\log N$.
For rational scalar inputs clearing by a fixed integer scales the power and approximant by the same nonzero scalar power, preserving price and relative error.
The scalar upper bound applies to unrestricted arrays, including at two where the inverse character transform need not be integral.
Its proof bounds the inverse factors on the external registers, chooses the square size before the power and fixes one weighted boundary before applying the one-place implication to further powers.

Applying an output map to successive slices gives (8) with its operator norm at infinity or its maximum entry norm at $p$.
The maps in (7) cost at most one in both directions at their chosen prime.
There the content correction for $Q$ is zero and (6) supplies precisely the joint rate.
At infinity conjugate symmetry gives a real interpolant for $s_t=\sqrt2\,r(t)>0$.
In unitary coordinates the pseudoinverse of the column at $t$ is its adjoint divided by $s_t^2$.
The forward and reverse operator norms are the maxima of $|Q(t)|/s_t$ and its reciprocal, respectively.
The tensor entry norms each gain $\sqrt N$ from repetition.
As rational coefficients approach the interpolant, both costs tend to one and the scalar threshold tends to $\log C-J$.
Fixing the polynomial within a strict margin before taking powers proves both the upper bound and the strict converse.

For the converse at fixed height the character changes are isometries at infinity and at odd primes.
The retained labels save a positive multiple of $k$ in price.
Projection from the fixed completion onto the base coordinate fixes the rational target with a bounded loss in the entry norm.
Expanding the five maps gives at most $[F_u:\mathbb Q_v]^5$ terms of unchanged label sizes.
Rational approximation at each fixed power and the bounded price of summing these terms preserve the strict savings.

For the common finite projection one replicates the columns of $Y^{\otimes k}S_k$ by signed output shifts.
Only the target needs the intertwining identity for $Y$.
In particular the argument allows $S_k$ to fail to commute with the shifts.
The zero shift is a full first block and subtracting its signed copies from the other blocks is integrally reversible.
Replication preserves the maximum error and leaves rank at most $\operatorname{rank} S_k$ between the midpoints.
Moving the four grouped legs back costs at most $kL(2\log N+\tfrac12\log 2)$, leaving a common positive saving for sufficiently small fixed $L$.
Taking the least surviving discount and latest starting power works for each finite list.
The four-site result leaves endpoint attainment and the general fixed-height converse at two undecided.

### The sign orbit and the losses on records

Even $N$ makes negation compatible with the wrap.
Conjugation by each $D_\sigma$ gives the corresponding block, and invariance of $W$ makes its orthogonal projection commute with every sign.
Summing the equal squared errors and using $W^\perp\subset V^\perp$ gives (9).
In the complexified orthonormal evaluation basis the factor $2^k$ cancels and the residual weights in (10) lie in $[0,1]$ with sum $n-\dim W$ by the trace identity.
For $\varepsilon=(J-b)/2>0$ the lower tail has exponentially small fraction by the centered finite exponential moment.
On its complement the normalized sum of residual weights is at most $e^{-2k(J-\varepsilon-b)}$.
This proves (4) for arbitrary real $V$.

For $b>J$ the strict upper tail with cutoff $J+\varepsilon<b$ has exponentially small relative size and is stable under conjugation and every sign change.
On the omitted vectors (10) bounds the error by $e^{k(J+\varepsilon)}$ after taking a square root.
Splitting by the commuting parity projections preserves the real subspace.
Rational bases approximating each nonempty component preserve dimension and invariance, and continuity of the Gram inverse preserves the strict error margin for each $k$.
An empty tail gives the zero subspace directly.
No assertion at $b=J$ is needed.

The root product retains $|a_d|^N$ and uses $|1+\alpha^N|\le 2\max(1,|\alpha|)^N$ for each root, including zero and boundary roots.
Thus $0\le g\le q\le m(P)+(d/N)\log 2$.
For nonzero even and odd parts the two integer determinants are nonzero and $r(t)^2\ge 2|E(t)O(t)|$, giving (12).
The coefficient bounds for measures at most $\log 2$ ensure attainment in each bounded degree.
A strict decrease below that ceiling yields a monic irreducible unit after a sign choice, and Smyth's threshold gives reciprocity and even degree eventually.
If powering lowers degree, each fiber of embeddings over the power field has constant modulus.
Writing $L$ for the power field and $\gamma$ for the norm down to $L$, the total log measure of $\gamma$ is $m(P)/[L:\mathbb Q(\gamma)]>0$, contradicting strict minimality even at equality.
The nonzero constant supplies the even part and opposite roots would violate degree preservation under squaring.
Hence $q=o(1)$ and both losses are at least $\tfrac12\log 2-o(1)$ along the specified records.

For fixed $\eta$ as in (13), projection onto the approximant's row space gives its first inequality, with the zero space available when $C\le e^{q+\eta}$.
The second inequality would force $q+\eta\ge J$ since (4) applies along any unbounded subsequence.
The two parities of $\Phi_{15}$ and its unit determinant give $q=g=0$ at every allowed grid, so individual precision alone cannot enforce that dimension bound.
This example has zero measure.

### The denominator and the equal-degree controls

The first column records all coefficients, so the disjoint reciprocal pairs and the middle coefficient have rank $d/2$ on the perturbation space.
The last trace coefficient can be taken with valuation $-j$ strictly below the others at any prescribed prime.
After clearing, the monomial survives the product over all $b$ rotations since each root of unity is a unit, even if $p\mid b$.
Comparing powers of $z^b$ gives the monomial reduction of $p^{bj}Q$.
The multiplication determinant modulo $x^b-y$ ensures integrality of all coefficients away from $p$.
The leading coefficient $p^{bj}$ and nonzero reduction ensure primitivity.
Both cleared signs act invertibly modulo $p$ because $z$ is a unit.
Thus the raw norms are $p^{bj}$ for the rational inputs, the relative thresholds at $p$ are zero, and clearing adds $bj\log p$ to the total logarithmic measure.

The prime condition for $9K$ includes that for $K$.
In the Salem construction the torsion order bound forces $x^\ell=x$, and the degree-two seed bounds the remaining possible orders by $128$, all dividing $K$.
On those roots the diagonal value is $-2x$.
The multinacci parent has at most one exterior root by the circle comparison and has a real root between $\theta_{\ell+1}$ and $2$ by its endpoint signs.
Removing $\Phi_\ell$ leaves a monic reciprocal polynomial without torsion roots, so every irreducible factor would require an exterior root.
This verifies the use of irreducibility and the limit $\log 2$ for both seeds.

Adjacent seed copies shifted by $K\ell$ meet in their nonzero coefficients only at the two aligned $-2$ entries, and all other pairs have disjoint support.
The padding coefficients have squared sum seven and adjacent product sum $-4$, giving $7(6K+4)-32=42K-4$ against $54K+4$ for $A$.
The degrees are both $9K\ell+2$.
Every padding order has odd factors three and five, so the determinant is a unit.
The parity condition on general padding means the product polynomial satisfies $C_0(-z)=C_0(z)$.
That identity gives a common multiplier on both signs and zero change in $J$ after averaging its log modulus.
Modulo two the two seed multiplicities are $1+(\kappa-1)$, unchanged by padding, giving the positive dyadic valuation $\kappa$ throughout $N>d$.

The torsion factors of the two six-term polynomials have disjoint roots since $\ell$ is odd.
Their remaining factors are distinct monic irreducibles by the coefficient of $z$ and the even degree.
Coprimality forces each kernel multiplier of degree below $D$ to vanish by divisibility by the opposite polynomial.
The absolute determinant is bounded by the product of the column sums of absolute values, at most $8^{2D}$.
Reduction by the monic seed gives representatives of degree below $2D$ in the joint quotient, even when $N>2D$.
The columns vanish there, so its order divides the cokernel order.
Since $D=O(d)$ for both seeds, both joint finite sums tend to zero when $N/d\to\infty$.

### The two limits and the distinction at every grid

Substitution gives the stated $F_h$ and the second sign sends $(x,u,v)$ to $(-x,-u,v)$.
Half the numerator difference has modulus at least $2-|1-v|\ge |1+v|^2/4$.
The squared denominator lengths sum to four, so half the absolute difference is bounded by $\sqrt2 H_0$.
Together with $|F|\le8$ this proves (15).

For each fixed nontrivial character, $a+(b+ch)\ell$ is eventually nonzero and has magnitude below $N$ since $h\to\infty$, $\ell\to\infty$ and $N/d\to\infty$.
Its grid average vanishes, and the product Fejér kernels of integral one give uniform approximation for continuous functions.
The marginals for $u,v$ are uniform on the negative grids of lengths $N,N/\kappa$, respectively, since $\ell$ and $h\ell/\kappa$ are odd.
Both lengths are even and diverge.
The ordered chord bound and $\int_0^1\log^2 y\,dy=2$ give uniform second moments of the logarithmic singularities at $u=\pm1$ and $v=-1$.
By (15) these control both tails of $\log H_0$ under sampling and Haar measure.
For fixed truncation the discarded neighborhoods have arbitrarily small limiting mass by the marginals.
The truncation error is uniformly $O(1/T)$, proving (16) for both sequences without an independence assumption on the sampled coordinates.

With $b=ux^2\bar a$ the $v$-mean of $\log|a-vb|$ is $\log|a|$ almost everywhere.
The exceptional zero of $a$ is null by the $u$ fibers.
Subtracting the log moduli from constant upper bounds justifies the successive means, which give $\log|1-2x|$ and then $\log 2$.
The denominator has mean log modulus zero and the sign change preserves Haar measure.
At $(1,i,-1)$ the two numerators are $0$ and $4-4i$, so the moduli differ on an open set.
There the root mean square strictly exceeds the geometric mean, giving $\int\log H_0>\log 2$.
Consequently the differences $A-B$ at infinity and in total both tend to $\tfrac12\log(9/7)$.

For the assertion without the growth condition, the Gram determinant $D_P$ is a positive integer with logarithm $2NJ$.
The product of $|1-u^2|$ is four and (15) gives $D_A\le16^{2N}$.
The six-term estimate gives $G_B\le R_B\le8^N$.
For the reduced squared norm ratio $a/b$, equality at infinity forces $a^N\mid D_A$ and equality in total forces $a^N\mid D_A G_B^2$.
Either equality bounds $a$ by $16^2\cdot 8^2$.
The unreduced gcd divides $384$, so $a$ tends to infinity.
This proves eventual inequality uniformly over the allowed grids.

### Source coverage and limits

The recorded inspections support the cited statements and conventions at the uses below.
I accepted the stated module and polynomial facts over the respective principal ideal domains, the monic Eisenstein criterion, the cyclotomic unit case, the reciprocity threshold and the measure-one characterization at those scopes.
Den09 supplies the normalized integral and the local deduction from Hay59 supplies the root sum with boundary zeros and leading coefficient.
DTU17 identifies the kernel used in the direct approximation argument.
I found no outstanding source issue affecting this proof.
I did not reopen original publications or independently audit their complete proofs.
The inspection of Paper I presupposes a compatible extension and a dyadic test.
Existence of a single price with all required properties remains a premise.
The estimates supply no construction of the second bound in (13) on shrinking records and settle neither alternative of the unrestricted question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0931_v7.md#origin) | I checked the distinction between separate powers and the stacked family of all sign words. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0931_v7.md#statement) | I checked all hypotheses, (1)–(5), the quantifiers on rates and the arithmetic assertions. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G0931_v7.md#index) | I checked the lattice index, both prime cases, the ideal generator and the two maps in (6)–(7). |
| [Finding](#finding) | [Matrix errors](../../claims/Yin_C_G0931_v7.md#matrix) | I checked (3), positive endpoints, the single integral splitting and the obstruction for multipliers. |
| [Finding](#finding) | [Four sites](../../claims/Yin_C_G0931_v7.md#rectangle) | I checked price equality, both directions in (8), the rational constructions and both height ranges. |
| [Finding](#finding) | [Sign translates](../../claims/Yin_C_G0931_v7.md#signs) | I checked (9)–(10), the exponential codimension bound and invariant rational approximation. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0931_v7.md#records) | I checked (11)–(13), the two losses and the precise scope of the cyclotomic example. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0931_v7.md#denominator) | I checked rank, exact denominators at every full power, relative error and the measure after clearing. |
| [Finding](#finding) | [Common ideal](../../claims/Yin_C_G0931_v7.md#controls) | I checked both seeds, the even unit, dyadic multiplicities, coprimality and the quotient bound (14). |
| [Finding](#finding) | [Limiting mean](../../claims/Yin_C_G0931_v7.md#torus) | I checked (15)–(16), strictness, both precision limits and the independent integer test for all grids. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0931_v7.md#limits) | I checked the remaining condition on sign translates and the scope of the implication for records. |
| [Finding](#finding) | [C931 v1 grid](../../claims/Yin_C_G0931_v1.md#coordinates) | I checked the shifted monic polynomial for order twice the grid length. |
| [Finding](#finding) | [C931 v1 evaluation](../../claims/Yin_C_G0931_v1.md#argument) | I checked the column convention, unitary normalization and product of rotations with multiplicities. |
| [Finding](#finding) | [C931 v1 units](../../claims/Yin_C_G0931_v1.md#padding) | I checked integral invertibility for orders with two distinct odd prime factors. |
| [Finding](#finding) | [C931 v1 examples](../../claims/Yin_C_G0931_v1.md#controls) | I checked the common prime, padding orders, degrees and coefficient overlaps in (5)–(6). |
| [Finding](#finding) | [C931 v1 multiplicity](../../claims/Yin_C_G0931_v1.md#cost) | I used the multiplicity at one, whose computation holds independently of the shorter grid window there. |
| [Finding](#finding) | [C931 v1 powers](../../claims/Yin_C_G0931_v1.md#denominator) | I checked the monomial comparison, including primes dividing the exponent and integrality elsewhere. |
| [Finding](#finding) | [C931 v2 price](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the single price, restrictions, scalar invariance, segment cost and movement bound. |
| [Finding](#finding) | [C931 v2 phase](../../claims/Yin_C_G0931_v2.md#forces) | I checked the exact phase price (9) used in the scalar theorem. |
| [Finding](#finding) | [C931 v6 scalar theorem](../../claims/Yin_C_G0931_v6.md#statement) | I checked the negative grid, field, content correction and quantifiers for unrestricted rational errors. |
| [Finding](#finding) | [C931 v6 registers](../../claims/Yin_C_G0931_v6.md#coordinates) | I checked the signed shift, character action, entry norms and determinant mean. |
| [Finding](#finding) | [C931 v6 boundary](../../claims/Yin_C_G0931_v6.md#square) | I checked the weighted permutation and the determining port choices for the exact price. |
| [Finding](#finding) | [C931 v6 height](../../claims/Yin_C_G0931_v6.md#balance) | I checked the external inverse factors and the boundary height estimate at bad primes. |
| [Finding](#finding) | [C931 v6 upper bound](../../claims/Yin_C_G0931_v6.md#error) | I checked the weighted fixed-boundary test and the order of its choices. |
| [Finding](#finding) | [C931 v6 small heights](../../claims/Yin_C_G0931_v6.md#attain) | I checked the signed replication, rank budget and integral reduction of copies. |
| [Finding](#finding) | [C931 v6 fixed heights](../../claims/Yin_C_G0931_v6.md#fixed) | I checked truncation and rational descent at infinity and at primes away from the order. |
| [Finding](#finding) | [C931 v6 estimates](../../claims/Yin_C_G0931_v6.md#controls) | I checked the six-term polynomial and the gcd bound for the squared norm ratio. |
| [Finding](#finding) | [C928 v29 matrix threshold](../../claims/Yin_C_G0928_v29.md#statement) | I checked the two-site statement over the rationals at rank $N$ and distance one. |
| [Finding](#finding) | [C928 v29 bases](../../claims/Yin_C_G0928_v29.md#norms) | I checked local isometries, rectangular matrices and the exterior norm at full rank. |
| [Finding](#finding) | [C928 v29 rank budgets](../../claims/Yin_C_G0928_v29.md#rates) | I checked type truncation, kernel lower bounds and rational rank factorizations. |
| [Finding](#finding) | [C928 v29 strict rates](../../claims/Yin_C_G0928_v29.md#limit) | I checked the uniform type limit, strict exclusion and simultaneous interior rates. |
| [Finding](#finding) | [C933 v35 minima](../../claims/Yin_C_G0933_v35.md#records) | I checked strict decreases over all integer competitors, reciprocity and the degree of every power. |
| [Finding](#finding) | [C147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | I checked the single-polynomial bound by multiplying over the negative grid. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | I used the definition and dimension of the reciprocal perturbation space. |
| [Finding](#finding) | [C910 v6 rational family](../../claims/Yin_C_G0910_v6.md#range) | I checked the one-prime input and full-power convention. |
| [Finding](#finding) | [C910 v6 trace choice](../../claims/Yin_C_G0910_v6.md#amplification) | I checked when the constant is chosen after all other trace coefficients. |
| [Finding](#finding) | [C910 v5 valuation](../../claims/Yin_C_G0910_v5.md#arithmetic) | I checked the strict valuation separation at arbitrary depth for the prescribed prime. |
| [Finding](#finding) | [C147 v64 seeds](../../claims/Yin_C_G0147_v64.md#salem) | I checked the simultaneous prime choice, root count, torsion exclusion and irreducibility. |
| [Finding](#finding) | [C147 v64 orders](../../claims/Yin_C_G0147_v64.md#torsion) | I checked the six monomials, rank of their block differences and the order bound. |
| [Finding](#finding) | [C917 v200 Sylvester map](../../claims/Yin_C_G0917_v200.md#elimination) | I checked the kernel test for two coprime polynomials of the same degree. |
| [Finding](#finding) | [C147 v26 seed](../../claims/Yin_C_G0147_v26.md#seed) | I checked the torsion order bound for the degree-two seed. |
| [Finding](#finding) | [C262 v2 relations](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked that minimal blocks of at most six terms give ratio orders dividing thirty. |
| [Finding](#finding) | [C21 v1 multinacci roots](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | I checked the unique exterior root and its convergence to two. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the degree drop and embedding multiplicity in (17)–(19). |
| [Finding](#finding) | [Hun74 IV.6.1 and IV.6.5](../literature/Hun74/Yin_U005.md#main-proof-chain) | I matched lattice freeness and the finitely generated torsion-free quotient over the integers. |
| [Finding](#finding) | [Hun74 III.3.9 and III.3.11](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I matched polynomial division and the Bézout identity over the residue field. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for one variable and the successive circle means. |
| [Finding](#finding) | [Hay59 Part I §1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen (1.2), multiplicities and integrable boundary zeros. |
| [Finding](#finding) | [DTU17 v3 §2.1](../literature/DTU17/readme.md#edition) | I matched the kernel on page 15 with the indexing and normalization used for continuous functions. |
| [Finding](#finding) | [Paper I Theorem 2.2](../literature/Ope26af/Yin_U001.md#ope26af-u001) | I checked the singleton implication for a fixed boundary and unrestricted arrays over the splitting field. |
| [Finding](#finding) | [Paper I scope](../literature/Ope26af/Yin_U001.md#limits) | I checked the retained hypotheses on the extension and the dyadic criterion. |
| [Finding](#finding) | [Con26d Theorem 4.1](../literature/Con26d/Yin_U001.md#con26d-u001) | I matched the monic Eisenstein criterion at two. |
| [Finding](#finding) | [Lou97 unit case](../literature/Lou97/Yin_U001.md#lou97-u001) | I checked the unequal orders and exclusion of a prime-power ratio. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold for the irreducible unit on shrinking records. |
| [Finding](#finding) | [Smy08 Kronecker convention](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the measure-one characterization for monic factors with nonzero constant. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited resumption as context for the unchanged objective. |
| [Finding](#finding) | [Joint objective](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope with the unrestricted total measure including the leading coefficient. |
| [Finding](#finding) | [Rational grid question](../../strategies/Yin_S_G0018.md#rational-grid) | I located the cited origin of the question for context only. |
