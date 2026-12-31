---
author: Yin
---

# Independent review of separation by integer-valued polynomials in many trace coefficients

## Finding

At 2026-12-31T05:27 UTC I found the full argument of [C1010 v6](../../claims/Yin_C_G1010_v6.md#statement) sound at the stated thresholds.
I checked the 52,781 bytes in all 787 lines of the working file with SHA-256 `479B09E9091F9E9C77333930FDD7BD7979C3AA838B4CADEFDFC50CF8DBA6E873`.
The polynomial in (1) may depend on $g,J,\sigma$ and works simultaneously for every qualifying integral input.
The cutoff in (2) gives the stated bound for every $\tau>0$.
I found no gap in (18), in its use in (23), or in the separate limitations (26) and (27).
This intermediate finding makes no Claim adoption or Task decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in proof development or repair.
The assignment supplied the locator, digest, scope, review questions and background including notices of earlier adoptions.
I formed my initial findings from the candidate and the relevant mathematical bodies of its fixed inputs with assessment histories and selectors withheld.
I used no development dialogue or author defense.
I then checked the cited decisions, findings, source evidence and the scope of the questions.
The proof texts through their final lines before the assessment append in C1010 v2, C933 v35 and C1005 v2 reproduce the digests in R3034, R1890 and R3020 respectively.
The corresponding text of C1010 v3 matches the clarified digest in R3033.

### The two dimension estimates needed for nonvanishing

All dimensions of polynomial spaces use ordinary total degree in the free coefficients.
Successive differences $a_i=\lambda_i-\lambda_{i+1}$ identify every orbit list exactly once, with $\lambda_1=|a|$.
The largest root monomial in $y^a$ has coefficient of modulus one, and lowering any exponent componentwise strictly lowers the leading list.
Thus the binomial products have triangular orbit coordinates with absolute diagonal $1/a!$.
The forward differences at zero in C1010 v2 recover the integral basis coefficients.
Conversely $\binom{-b}{j}=(-1)^j\binom{b+j-1}{j}$ for $b\ge1$ covers negative integer arguments.

The average over translates is the cube volume divided by the product of those diagonal entries.
Within a translate attaining at least this average, differences belong to $W$.
A coordinate outside $I$ is fixed once its prefix is fixed, because its inclusion gives no increase in the image dimension of $W$.
At a pivot, zero prefix in a lattice difference forces the preceding basis coefficients to vanish, giving spacing at least $1/a!$ between distinct values.
This proves the product inequality and subtraction of the logarithms gives (5).
For $|a|>s$, the loss in $0.96L\log L$ from the factorial estimate is at most $0.96L(5\log D+1-\log 0.96)$.
It is less than $0.01L\log L$ for large absolute $D_0$.
With $Z=L\log L$, the number of missing high coordinates is therefore at most
$$
\frac{\mathcal D_s(\log 2+0.90Z)+\mathcal D_L e^{-0.05Z}}{0.05Z}.
$$
Since $\log\mathcal D_L=o(Z)$ uniformly, adding the low coordinates gives (4) with slack.
The basis can be chosen from the small rational lattice vectors themselves.
Each root monomial is bounded by $e^{Lm(Y)}$, giving (6) even at repeated roots.

For a nonzero evaluation it suffices to have evaluation rank strictly above this codimension.
A rank bound on the coefficient map $T$ alone would leave this step open.
I checked the projected cardinalities and the passage to polynomial evaluation below.

### Powers and the divided derivatives

Counting prime powers in the central binomial coefficient gives a contribution of zero or one in each exponent layer and one throughout $(n,2n]$.
Dyadic summation gives $\psi(X)\le4X\log 2$ and the largest binomial coefficient gives $\psi(8X)\ge8X\log 2-O(\log X)$.
Subtracting the prime powers of exponent at least two costs at most $\sqrt{8X}\log(8X)$.
Since $X\ge100\log L$, the crossing of $4\log d$ in (7) exists uniformly and each summand exceeds one.
The number of exponents stays bounded as $\sigma$ decreases for fixed $d$.

In each multiplicity layer the product of the chosen ratios has squarefree order equal to the product of the collision primes.
Characteristic zero gives the full cyclotomic orbit inside the splitting field.
The image of the base root has at most $d$ choices and each companion has at most $r_p-1$ remaining choices over it.
The layer is invariant under the group, so this gives (9) without assuming any invariance of the logarithmic weights under conjugation.
Within a class for the product exponent all weights agree and a $p$-fibre varies just one coordinate.
For a fixed prefix of size $n$, summing $r_p n_i/n$ over one suffix gives at most the number of available digits there.
Summing over suffixes and using $\log x\le x-1$ makes the average logarithmic contribution at most the average drop of the logarithm of the prefix count.
The drops telescope to $\log |B_0|\le\log d$.
This proves (10) after weighting and summing the layers.
The strict crossing in (7) leaves at least half the weight for one prime.
Over any image there is at most one survivor per layer, and the number of surviving layers is bounded by the truncated sum of the preimage multiplicities.
This proves (8) even for unequal multiplicities across different irreducible factors.

The recurrence for the powered trace and the symmetric leading monomial calculation give integral coefficients of ordinary degree at most $p$ in $c$.
In (11) differentiation is in $z$ and the coefficient of $x^j$ in $E(z+x)$ is $E^{(j)}(z)/j!$.
At a root of order $a$ the coefficient at order $(a-J)_+$ has a nonzero term in $t^{\min(a,J)}$ equal to the first nonzero Taylor coefficient times $\binom{a}{\min(a,J)}$.
Even for $a<J$, higher powers of $t$ cannot cancel that coefficient identically.
At most $dJ$ exceptional integers are excluded, so one choice works at every root.
Monic factorization and division give integral $R,U,V$ with $\gcd(U,V)=1$, $U(0)=\pm1$ and $b=\mu_J(E)\ge p\sigma/2>50\log L$.
The products in (14) are indexed by labelled subsets, with no further factorial.

### Circle estimates and the common multiplier

For $c\in K_g$ all powered roots are on the circle, including the endpoint pairs.
The chord bound gives $\nu(\Delta<e^{-v})\le\min(1,de^{-v})$ for $v\ge0$.
The resulting integral bound $1+\log d$ applies even when roots coincide.
The logarithms of $E$ and the monic $Y$ are integrable, so integrating the quotient estimate discards only a null set.
The excess over $0.8\log L$ in (15) is bounded by $10\log D+O(1)+J(4\log D+O(1))$, below $0.02\log L$ uniformly.

Reflection of the factors of $U$ preserves the entire Gram matrix by circle orthogonality.
The constant coefficient after reflection is $e^b$ and the inverse triangular block consists of truncated reciprocal series coefficients.
At each index there are at most $(m_0+1)^d$ products of powers of parameters of modulus at most one.
The factor $e^{-b}$ cancels $e^b$ in the tail block.
The entry bound and $\sqrt{fm_0}\le m_0$ give the claimed operator norm for $T_2$.
Only $f\le d$ eigenvalues of $I+T_2^*T_2$ can exceed one.
Taking the square root of the Gram determinant and then the $m_0$-th root costs at most $e^b\exp(O(d^2\log D/m_0))$.
The lattice here is the original real lattice of independent shifts.
The cube difference contributes $2\sqrt{m_0}$, within the allowance $D^3$ after the exponential error.

For $1\le j\le J$ each product of $j$ labelled linear factors in (14) divides the polynomial retaining $\min(a,J)$ copies at every root.
Division by one linear factor costs at most $w+1$ in coefficient norm by solving downwards for $|\alpha|\le1$ and upwards for $|\alpha|>1$.
Thus the same $C_0$ works for both polynomials with loss at most $D^3(1+J(4D^6)^J)\le D^{20J}=L^{0.01}$.
This part uses neither a lower bound for $b$ nor coprimality, which matters for (26).

### Projection counts and the determinant comparison

Suppose a complex quotient of rank $k\ge30w$ gives at most $L^k$ images.
The $h$ independent shifts of $E$ imply $k-d\le j\le k$.
The real independent integer columns adjoined to $W_0$ remain complex independent and are killed by $\pi T$, giving $r\ge j$.
Saturation follows from taking the full intersection with $\mathbb Z^N$.
Primitive vector reduction extends a basis of that intersection to a unimodular basis.
Projection of the complementary vectors has covolume $1/H_0$ by the block determinant, and its dual in $W_0^\perp$ is the integral orthogonal lattice.
Thus both integral lattices in (17) have covolume $H_0\ge1$.

For two distinct projections in one fibre, the difference of the original points is an integer vector in $\ker(\pi T)$ outside $W_0$.
Its distance to $W_0$ equals the distance between the projections and exceeds $\rho$ by the stopping rule.
Packing inside radius $\sqrt N M+\rho/2$ bounds their number by $(1+2N^{7/2})^r\le N^{5r}$.
For a fixed projection the slice uses a translate of the full lattice $\Lambda$.
Reverse rounding controls each orthogonal component by $\rho/2$ even if the adjoined vectors generate a proper sublattice.
The nearest point cells tile the affine space of the slice up to null sets.
Cells centered at the counted lattice points fit inside the enlargement by $M/N^2$ in each coordinate.
Each has volume $H_0$.
The real orthonormal minors have squares summing to one, so some coordinate projection of the slice has Jacobian at least $\binom Nr^{-1/2}$.
The enlarged slice volume is at most $e^2N^{r/2}M^{N-r}$, including the empty minor in dimension zero.
Counting the original $(M+1)^N$ points gives
$$
1\le H_0\le e^2N^{6r}L^k M^{-r}\le L^{k-0.75r}.
$$
Indeed $r\ge1$ and $2+\log 2+6\log N\le0.05\log L$ for large $D_0$.
In particular $r\le4k/3$.

The convolution in (20) uses ordinary row multiplication, with last possible index $h-w-1+w+d=G-1$.
Its coefficients vanish because $V_0E=U_0B_t$.
Every row of $\pi T$ has real and imaginary parts in $W_0^\perp$ and lies in the complex solution space of these equations.
In an integral basis of $\Lambda^\perp$ the equations have an integer matrix.
Equality of rational and complex ranks and clearing denominators give integral kernel rank at least $j$ for arbitrary complex $\pi$.
For a rank drop the covolume multiplier is the length of the projected normal divided by the positive generator of the image in $\mathbb Z$.
Thus at most $r-j$ factors of $e^b L^{0.1}$ occur.
The $4w$ endpoint conditions have unit normals and leave rank $q\ge j-4w>0$.
This gives (21).

Support in $[w,h-1-w]$ leaves only the powers $0$ through $h-w-1$ after multiplication by the reversed Laurent factors.
All their coefficients vanish by (20).
Cancellation of the nonzero $C_0(z^{-1})$ and coprimality give divisibility of $u$ by $U^\vee$ in the rational Laurent ring.
Its constant term one removes any power of $z$ from the divisibility test, and its leading coefficient $\pm1$ gives an integral quotient.
For $u=0$ the identity forces $v=0$ since $U\ne0$.
Inversion preserves the integral and the nonzero integer quotient has nonnegative measure.
Concavity applied to the squared modulus and orthogonality therefore bound the vector norm below by $e^b$.

The cube argument gives a lower log covolume of $q(b-\tfrac12\log q)$ by taking the limit from shorter sides.
Since $q\le N$ and $b>\tfrac12\log N$, (19) and (21) give
$$
(2j-r-4w)b\le (k+0.1(r-j))\log L+\tfrac12(j-4w)\log N.
$$
Even at $k=30w$ the left coefficient is at least $2k/3-2d-4w\ge k/3$.
The right side is at most $2k\log L$, contradicting $b\ge50\log L$.
This proves the strict inequality in (18) for the pair selected in (12).

### From components to a single test

For a proper hypersurface cut of an integral projective component of positive dimension $a$, the local equation is a nonzero divisor and each surviving component has codimension one.
The leading term of $P(n)-P(n-l)$ is $l\deg(Z_0)n^{a-1}/(a-1)!$.
Passing to the reduced scheme can only decrease this coefficient by eventual nonnegativity for the kernel sheaf.
The intersections of disjoint lists of distinct components have smaller dimension, so the exact sequence in the proof adds their top coefficients, including for a finite set of points.
Projective closure preserves affine dimension and discarding components at infinity only decreases the sum.
A finite basis of the equations suffices.
Proper cuts, retention of contained components and deletion of excluded points or redundant components all preserve the upper bound $L^G$ on the sum of degrees weighted by $L^{\dim Z_0}$.
Positive integral degrees then give the claimed count $L^{G-a}$.

The zero sets increase because $0\in S$, and translating a defining polynomial preserves the degree bound.
Among $G+2$ nonempty sets two successive dimensions agree.
Each translate of a top component at that step is a component of the next set.
Integer translation invariance extends to each complex line by polynomial vanishing, so the stabilizer is a complex subspace contained after translation in that component.
Its quotient of rank $k$ distinguishes exactly the distinct translates.
Since $G-a\le k$, the count is at most $L^k$, forcing $k<30w$ by (18).
Thus the final zero set contains an affine subspace of dimension at least $G-30w$.

Every polynomial of degree at most $L$ vanishing on the sums vanishes on that subspace, and affine coordinates extend to the ambient space.
The resulting lower bound on evaluation rank has log ratio to $\mathcal D_s$ at least
$$
G\log(L/(s+G))-30w\log(L+G).
$$
Each removed dimension costs at most $\log(L+G)$, and $w\log(L+G)=O(D^4\log D)=o(G)$ even for $J=d$.
The ratio eventually exceeds $100$.
Reversal and translation preserve rank, and the sums use exactly the permitted coefficient range in (13).
The kernel cannot contain $W$ by (4), proving nonvanishing for some basis vector.

The entire sum (24) is fixed before $c$ is given.
Each summand at an integral input is the square of an integer.
On $K_g$ the exponent before squaring is at most $-0.08L\log L+\log(\mathcal D_LG!)$ by (6) and (15).
The loss here and the log number of summands are $O(G\log L)$ independently of $\sigma$.
Thus the squared sum satisfies (25).
The example with trace root $5$ qualifies for (1) even at $\sigma=1$, and the compact set is nonempty, forcing positive degree.
From $\sigma\ell\le1600L\log L$ the rate $\eta=1/16000$ follows for the actual degree.
The inequality $1600L\log L\le L^2$ and $d\ge2$ absorb the fixed enlargement to $D_0$.

### Thresholds and limits of the result

For (2), when $J=d$ all multiplicities are retained.
Otherwise every monic irreducible factor is integral with constant coefficient of modulus one.
Degree one and roots of unity contribute zero.
A remaining factor of degree $d'\ge2$ has simple roots and total measure $d'h(\alpha)>2/\log^3(3d')\ge2/\log^3(3d)$.
With multiplicity at least $J$ it contributes more than $\sigma$ after truncation, including equality of the multiplicity with $J$.
If none has that multiplicity, the measure is unchanged.
This covers $J=1$, arbitrarily small positive thresholds, $\tau=1$ and $\tau>1$ with $\sigma=1$.
The ceiling costs at most one, giving (2) with the stated dependence on $\sigma$.

In C933 v35 the finite coefficient bound includes the leading coefficient and all integer competitors.
Additivity and nonnegativity on integer factors exclude reducibility at a strict decrease below $\log 2$.
A degree drop under powering would give a norm to the smaller field whose minimal polynomial has positive measure at most the record value, contradicting strict decrease.
Eventual reciprocity and the absence of fixed points of inversion allow the integral trace representation by pairing opposite powers.
For fixed $J,\tau$ on the hypothetical sequence, $r_0=\lceil\tau/\mu\rceil>J$ eventually.
The repeated product satisfies both $m(P)\ge\tau$ and $\mu_J(P)=J\mu\to0$.
All powered base conjugates remain distinct, and $f^{r_0-J}$ divides every term of (11) even at exceptional $t$.
Using $U=f^J$ in (16) gives $b/\log L\le800J\mu/\sigma\to0$ uniformly.
For each fixed pair the division and multiplication preserve distinctness.
The log coefficient bound divided by $\log L$ is at most $0.8+10/(2000J)+0.01+o(1)<0.83$.
As $m_0=o(G)$, summing over the pairs gives (26).
The dimension satisfies $\log\mathcal D_s\ge G\log(s/G)\ge0.99G\log L$ eventually.
This defeats the sufficient rank comparison and leaves the actual evaluation of $W$ undecided.

At the repeated root $1$ the constant Taylor contributions have signs $(-1)^{d-j}$ and absolute factors $\binom dj t^j$.
The ratio of each preceding absolute term to the following one is at most $J/(d-J+1)$ for $t\ge1$.
The geometric tail is eventually below half the last term when $J=o(d)$, yielding (27) from the constant coefficient.
For $J\to\infty$ the ratio $J\log(d/J)/\log d$ diverges on both sides of $\sqrt d$ in that range.
Triangularity and $l!Q$ integral give $S_Q\ge1/l!$ by coefficient extraction.
The disk argument in each root has separate degree at most $l$ and gives an upper estimate whose right side exceeds one when $m(Y)>\log L$ and $1\le l\le L$.
These obstructions concern the indicated estimates and allow cancellation in actual evaluations.

For the specified C1005 v2 factors, separability gives $\mu_1=m(P)$ and cyclotomic additions preserve this value whenever the product still has the trace representation.
The uniform positive lower bound supplies a fixed $\sigma$.
On the original factors the small house comparison of C1010 v3 uses $B=1$ eventually and rate $\eta\sigma$, so its degree lower bound of order $g/\log g$ is compatible with (1).
For a shrinking record the first exterior pair in C1010 v2 gives a strict disk bound because the nonzero reversed polynomial of positive test degree satisfies inversion symmetry and cannot be constant.
Thus the rate of each nonvanishing test is below the record measure.
The choice $\sigma=\mu$ gives a rate tending to zero and supplies no uniform gap.

### Source scope

I checked the local evidence at the bindings below and the applications of the stated results.
Den09 supplies Haar probability, and centered Jensen in Hay59 after removing the power of $z$ at zero gives the root sum including the leading coefficient and integrable boundary zeros.
The Mil22 results apply over the rationals to the splitting field of the distinct factors and to monic divisors of an integral monic polynomial.
I used the foundational statements recorded in the candidate for the identified Vak25 draft and the hypersurface calculation in ND26 U004.
I checked the degree argument for arbitrary equations directly, including the passage to reduced components.
I used Vou96 Corollary 2 at statement scope for the individual primitive minimal polynomial.
I did not open private originals, conduct new audits of external proofs or verify the numerical inputs to the height theorem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1010 v6 question](../../claims/Yin_C_G1010_v6.md#origin) | I checked the comparison with the scalar construction and the role of the supplied threshold. |
| [Finding](#finding) | [C1010 v6 statement](../../claims/Yin_C_G1010_v6.md#statement) | I checked the normalization, quantifier order, uniform degree and rate claims and the scope of (18), (26) and (27). |
| [Finding](#finding) | [C1010 v6 parameters](../../claims/Yin_C_G1010_v6.md#parameters) | I checked the uniform estimates in (3) for the full range of degrees and truncations. |
| [Finding](#finding) | [C1010 v6 small polynomials](../../claims/Yin_C_G1010_v6.md#space) | I checked the triangular lattice, prefix counts, codimension and evaluation estimate in (4)–(6). |
| [Finding](#finding) | [C1010 v6 primes](../../claims/Yin_C_G1010_v6.md#primes) | I checked the interval and the uniform cardinality bound in (7). |
| [Finding](#finding) | [C1010 v6 collisions](../../claims/Yin_C_G1010_v6.md#collisions) | I checked the orbit count, weighted prefix inequality and surviving multiplicities in (8)–(10). |
| [Finding](#finding) | [C1010 v6 two multiples](../../claims/Yin_C_G1010_v6.md#derivatives) | I checked the divided derivatives, exceptional parameters, coprime pair and substitution degrees in (11)–(13). |
| [Finding](#finding) | [C1010 v6 circle estimate](../../claims/Yin_C_G1010_v6.md#circle) | I checked the labelled expansion in (14) and the uniform logarithmic integral in (15). |
| [Finding](#finding) | [C1010 v6 multiplier](../../claims/Yin_C_G1010_v6.md#multiple) | I checked the reflected Gram determinant, the lattice difference and simultaneous division bounds in (16). |
| [Finding](#finding) | [C1010 v6 orthogonal lattices](../../claims/Yin_C_G1010_v6.md#volume) | I checked (17), the determinant cost of each equation and the minimum length bound. |
| [Finding](#finding) | [C1010 v6 fibre counts](../../claims/Yin_C_G1010_v6.md#fibres) | I checked the real spans, packing, covering radius and slice volume for arbitrary complex projections in (18)–(19). |
| [Finding](#finding) | [C1010 v6 polynomial identity](../../claims/Yin_C_G1010_v6.md#equations) | I checked the integral solution rank, endpoint conditions, Laurent divisibility and contradiction in (20)–(22). |
| [Finding](#finding) | [C1010 v6 components](../../claims/Yin_C_G1010_v6.md#components) | I checked the hypersurface degree calculation and the weighted sum for any number of equations. |
| [Finding](#finding) | [C1010 v6 evaluation rank](../../claims/Yin_C_G1010_v6.md#rank) | I checked the stabilizer quotient, affine restriction and the strict dimension comparison in (23). |
| [Finding](#finding) | [C1010 v6 single polynomial](../../claims/Yin_C_G1010_v6.md#uniform) | I checked the common choices, integer values, norm and actual degree in (24)–(25). |
| [Finding](#finding) | [C1010 v6 multiplicity cutoff](../../claims/Yin_C_G1010_v6.md#cutoff) | I checked the height substitution, ceiling, full degree cap and both ranges of the total threshold. |
| [Finding](#finding) | [C1010 v6 repeated records](../../claims/Yin_C_G1010_v6.md#repetitions) | I checked all parameters including exceptional derivative choices and the rank limitation in (26). |
| [Finding](#finding) | [C1010 v6 limits](../../claims/Yin_C_G1010_v6.md#limits) | I checked (27), the factorial obstruction, the example family and the rate on individual records. |
| [Finding](#finding) | [C1010 v2 trace tests](../../claims/Yin_C_G1010_v2.md#statement) | I checked the trace set, total degree and scalar comparison in (2)–(3). |
| [Finding](#finding) | [C1010 v2 root coordinates](../../claims/Yin_C_G1010_v2.md#roots) | I checked the leading vector and strict maximum estimate (8) for a nonzero test value. |
| [Finding](#finding) | [C1010 v2 powered lists](../../claims/Yin_C_G1010_v2.md#powers) | I checked the integral recurrence, degree under powering, reflection and scope of the scalar obstruction. |
| [Finding](#finding) | [C1010 v2 binomial basis](../../claims/Yin_C_G1010_v2.md#binomial) | I checked lattice integrality, the factorial divisor in (9) and the averaging argument. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the reduction in (9) over all integer competitors and the preservation of every power degree. |
| [Finding](#finding) | [C1005 v2 selected factors](../../claims/Yin_C_G1005_v2.md#statement) | I used (1) for the monic irreducible reciprocal factors at sufficiently large multiples of six. |
| [Finding](#finding) | [C1005 v2 largest root](../../claims/Yin_C_G1005_v2.md#root) | I checked the identification of the house on the selected factor. |
| [Finding](#finding) | [C1005 v2 factor estimates](../../claims/Yin_C_G1005_v2.md#measure) | I checked which factor receives the uniform positive measure bound and reciprocity. |
| [Finding](#finding) | [C1010 v3 small house](../../claims/Yin_C_G1010_v3.md#statement) | I checked the hypotheses and degree comparison in (3)–(6) on the original factors. |
| [Finding](#finding) | [C1010 v3 rate dependence](../../claims/Yin_C_G1010_v3.md#rates) | I checked the fixed positive rate in the lower bound. |
| [Finding](#finding) | [C1010 v3 house limit](../../claims/Yin_C_G1010_v3.md#family) | I checked the integral trace representation and the eventual choice of the house constant. |
| [Finding](#finding) | [C1010 v2 trace decision](../../claims/Yin_C_G1010_v2.md#decision-optimal-rate) | I confirmed the selection of the trace estimates and R3034. |
| [Finding](#finding) | [C933 v35 record decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed the selection of the record reduction and R1890. |
| [Finding](#finding) | [C1005 v2 factor decision](../../claims/Yin_C_G1005_v2.md#decision-powers-and-units) | I confirmed the selection of the individual factor bounds and R3020. |
| [Finding](#finding) | [C1010 v3 house decision](../../claims/Yin_C_G1010_v3.md#decision-small-house-denominator) | I confirmed the selection of the house estimates and both cited R3033 passages. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention in the local inspection of arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction with the leading coefficient and removal of roots at zero. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the signs and boundary zeros in the recorded TIFR centered formula (1.2). |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#polynomials) | I checked complex factorization and the disk maximum principle at the May 2023 statement scope. |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked the integral ring convention and the scope of Theorem 5.36. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | I checked the Section 1.3 attribution and the local averaging proof for strict volume comparisons. |
| [Finding](#finding) | [Dus10](../literature/Dus10/readme.md#prime-powers) | I checked the counting conventions for primes and prime powers used in the elementary argument. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for the product of distinct collision primes. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the orbit identification from Theorem 3.10 and Remark 3.14 after removal of repeated factors. |
| [Finding](#finding) | [Mil22 monic factors](../literature/Mil22/readme.md#editions) | I checked the book locator for Proposition 1.14 and its use for monic rational factors. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked the transpose convention in v3 (1) for the real sum of squares of minors. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the Section 2 Landau bound at version 1.0, revision 25cfec7, for the integral first block. |
| [Finding](#finding) | [ND26 U004](../literature/ND26/Yin_U004.md#nd26-u004-degree) | I checked the hypersurface degree calculation and the treatment of contained components. |
| [Finding](#finding) | [Vak25](../literature/Vak25/readme.md#edition) | I identified the 21 October 2025 draft and checked the uses of the dimension and Hilbert polynomial statements recorded in the candidate. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the recorded author edition v1 at degree at least two with the total logarithmic normalization. |
| [Finding](#finding) | [R3034](Yin_R_G3034_v1.md#finding) | I confirmed the reviewed scope of the powered coefficients, basis and strict upper bound. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed coverage of the strict minimum and degree descent. |
| [Finding](#finding) | [R3020](Yin_R_G3020_v1.md#finding) | I confirmed coverage of the positive uniform bound for the individual reciprocal factor. |
| [Finding](#finding) | [R3033](Yin_R_G3033_v1.md#finding) | I confirmed coverage of the degree and house comparison. |
| [Finding](#finding) | [R3033 clarification](Yin_R_G3033_v1.md#confirmation-of-the-source-clarification) | I matched the corrected attribution for the root formula. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited authorization locator as context for the assignment. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the intermediate result with the unrestricted total measure question. |
| [Finding](#finding) | [Prescribed rate](../../strategies/Yin_S_G0074.md#rate) | I checked the question about one polynomial for all inputs above a fixed threshold. |
| [Finding](#finding) | [Linear degree](../../strategies/Yin_S_G0074.md#separation) | I checked the scope of the question about degree proportional to the trace degree. |
