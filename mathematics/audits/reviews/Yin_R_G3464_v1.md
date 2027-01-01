---
author: Yin
---

# Positive weights at the first nonzero power sum in C1039 v7

## Finding

**I found no mathematical gap in (1)–(3) or either strict-record consequence under the stated hypotheses.**
At 2027-01-01T21:37 UTC I completed this independent review for Sheng Yin, the human record author.
I checked the entire working [candidate](../../claims/Yin_C_G1039_v7.md#statement) with file SHA-256 `4D850B65B647FC48E6CB195670EE0D0C9E150D753A387F8D56FE66CC2CF2491B`.
I worked in a separate context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant fixed decisions, source evidence and earlier findings at their actual interfaces.
This finding covers the intermediate claim only and makes no Task decision.

### Scaling and the excess mass

The ordinary transpose gives $a_{j-k}$, so the positive moments annihilate the strict lower triangle and the diagonal is one.
The unrestricted negative moments lie above it.
Full row rank forces at least $N$ labels of positive weight even if labels repeat or other weights vanish.
For a set $I$ of $N$ columns the factor restoring its two scaled minors is
$$
 \exp\left(N\sum_{i\in I}\bigl|\log |x_i|\bigr|+t|I\cap J|\right)
 \le \exp(N\Delta+t|J|).
$$
Taking absolute values term by term permits this common bound despite complex cancellation.
Cauchy–Schwarz on the minor lists gives the product of the square roots of the two Gram determinants after conjugating the appropriate factors in Cauchy–Binet.
Since $0\le j<N$, the two radial scalings leave the squared row norms at most $1-p+pe^{-2t}$ and one, respectively.
Orthogonalization gives (5), including the exponent $N/2$.
Taking logs gives $t(p-|J|/N)\le\Delta+pt^2$.
The choice $t=\sqrt{\Delta}$ for positive $\Delta$ and division by $t$ followed by $t\downarrow0$ at zero give the claimed constant two.

### Weighted derivatives and bounded tests

Positivity of the real part of $1+2U$ gives $|W|<1$ in the disk.
Rationality and boundedness exclude a boundary pole of $W$.
For $|x_i|>1$ put $q_i=1/x_i$, so $u_i=\overline{q_i}$ and $F_i=-x_i(z-q_i)/(1-\overline{q_i}z)$.
Thus $-zF_i'/F_i$ contributes the original powers minus their reflected powers at zero.
Substitution into $W=(1-W)U$ gives both signs in (6).
The identity holds for germs, and the factor $F$ cancels every divisor $F_i$ in $E$.
Only the regular error and the tests need boundary values in (7).

On the circle $zF_i'/F_i=(1-|q_i|^2)/|z-q_i|^2$ has integral one by the two convergent geometric series.
The excess weights therefore cost at most $2e^\Delta\sum_i(p_i-1/N)_+$ against each permitted test.
For any subset $S$ the constant term and boundary modulus give $\|F_S-1\|_2^2=\prod_{i\in S}|x_i|^2-1\ll\Delta$.
This also bounds the pairing with $(1-F)W$ by $O(\sqrt\Delta)$.
Integration of the capped indicators is a finite sum over intervals between weight values.
The product rule gives exactly $F_{\mathcal J\setminus S_y}zF_{S_y}'$ before multiplication by $1-W$.
Through degree $N$ differentiation with the factor $z$ costs at most $N\|F_{S_y}-1\|_2$.
Higher coefficients cannot return to this range under analytic multiplication.
The multiplier has supremum at most $2e^\Delta$, and the test has two-norm at most one.
Integration over length $1/N$ cancels the derivative cost uniformly in the list and proves (7).

### The radial bound

The multiplier $F(1-W)$ has constant coefficient one, and $T$ starts at degree at least $N$.
Thus the monomial test controls $W_N-a_N$, and the coefficients below $N$ of $E$ equal those of $W$.
The Fejér test is admissible because the squared modulus of the geometric sum divided by $N$ is nonnegative with mass one and Fourier coefficients $(1-|j|/N)_+$.
Convolution preserves the supremum bound and analyticity, so pairing gives the claimed weighted sum of squares.
For $0\le j<N$ the chord bound is $r^{2j}\le1-j/N+(j/N)r^{2N}$.
The tail costs at most $r^{2N}$ times its squared coefficient mass.
Parseval and $\|W\|_\infty\le1$ give (8) with $\epsilon=r^N$.

For $A=U-W$ the small branch gives $|A|\le2|W|^2$ and the other gives $\Re A\ge-3/2\ge-6|W|^2$.
The mean of $\Re A$ on each smaller circle vanishes, so its mean absolute value is twice its mean negative part.
Taking the real part halves the positive Fourier coefficient at $N$, yielding $\epsilon|v_N-W_N|\le24\int|W(rz)|^2\,d\nu(z)$.
For $0<\Delta\le1$ one may take $r=(\Delta^{1/4}/2)^{1/N}$ for every $N$.
Combining with the monomial test proves (1), including $N=1$ when the Fejér test is zero.
At $\Delta=0$ every node equals its reflection.
The argument allows $a_N=0$ and requires no uniform upper bound for $|x_i|^N$.

### A common exponent and variable weights

Each embedding permutes the roots of $P$ and preserves the moduli of the torsion labels.
The leading coefficient and constant term have modulus one, so $\Delta=2\mu$ even with arbitrary torsion repetitions.
Fix one exponent $N$ across the embeddings and one original group $B$ before averaging.
There is no size constraint relating $N$ to $b$ or $d$.
The summation index $l$ in the logarithmic series varies independently of $N$, with absolute convergence from $r<1$.
For $|z|\le1$ the smoothing inequality follows from
$$
 |1-r^2z|^2-r^2|1-z|^2=(1-r^2)(1-r^2|z|^2).
$$
For two powered nodes on the same side of the circle the distance after reflection equals their original distance divided by the two maximum factors.
The disk identity in C904 v329 bounds that distance by $|1-u_x^N\overline{u_y}^N|$.
For opposite sides the last modulus itself equals the normalized distance.

The product of $x^N-y^N$ over ordered pairs of distinct roots in $B$ is a nonzero algebraic integer by the torsion quotient exclusion.
Its mean log modulus is the log absolute norm divided by the field degree, hence nonnegative even for a group that is not Galois invariant.
The off-diagonal terms cost $b-1$ from smoothing and $2N(b-1)M_B$ from the two maximum factors before averaging.
The diagonal costs $O(b\log(2b))$, also for $b=1$.
Keeping $l=1$, dividing by $r^2b^2$ and using $\sum_B M_B=\mu$ gives (9).
A choice of exponent depending on the embedding would lack this norm justification.

Capping the original weights costs $O(\sqrt\mu)$ at each embedding.
For $R<N$ both the capped exceptional weight and its replacement lie in $[0,1/N]$, so even $R/N$ bounds the replacement error.
The zero choice for a wholly exceptional group respects this bound.
The group masses obey $\sum_B c_B\le2$ and $\max_B c_B\le\min(2,b/N)$ pointwise.
Cauchy–Schwarz before averaging bounds the square of the mean modulus by $2\min(2,b/N)\sum_B\mathbb E|V_B|^2$.
The factor $b/N$ controls the $N\mu/b$ term for arbitrarily large $N$, while the bound two gives $O(d\log(2b)/b^2)$ for the other term.
This allows arbitrary dependence of the weights and exceptional positions on the embedding.
The torsion contribution costs at most its original mean mass $\vartheta$.
For $R\ge N$ the estimate follows from $|v_N|\le1$ and (1).
These checks give (2) with absolute constants.

### Arithmetic and strict records

In (3) the conjugate weights at each embedding are the simultaneous images of a fixed tuple, with the nodes carried by the same embedding.
For $a=a_N\ne0$ the product formula gives
$$
 \mathbb E\log|\sigma a|=[K:\mathbb Q]^{-1}
 \sum_{\mathfrak p}\operatorname{ord}_{\mathfrak p}(a)\log\mathrm N\mathfrak p
 \ge-h_f(a).
$$
Each complex pair counts twice, and the relative ramification and residue degrees multiply to local degrees whose sum above each prime is the extension degree.
This proves invariance of $h_f$ and gives (3) by the arithmetic-geometric mean inequality.
A finite list has a first nonzero positive moment by the rank bound, and simultaneous conjugation preserves that index.

For shrinking strict records, bounded degree would give only finitely many polynomials under the measure ceiling.
Minimality excludes zero roots and proper factors, the extreme coefficients are units, and eventually $e^\mu$ lies strictly below Smyth's threshold.
The reciprocal roots therefore form distinct inverse pairs.
If a power lowered degree, put $L=\mathbb Q(\alpha^n)$ for that power of a root $\alpha$ and $\gamma=\mathrm N_{\mathbb Q(\alpha)/L}\alpha$ as in C933 v35.
The norm $\gamma$ would have smaller degree and positive total measure $\mu/[L:\mathbb Q(\gamma)]\le\mu$ because all extensions over a given power have the same modulus.
This contradicts strict minimality even at equality and excludes every torsion quotient between distinct roots.
Thus the compressed degree is $d$ and each label has two roots.
The canonical partition gives $u$ blocks of pairs and $2u$ groups of size $b=d/(2u)$ after taking representatives and their inverses, with canonical halves in the oriented case.
The unrestricted bound $u<16\mu^2(29920\log(8d))^{36}$ gives $b\ge d^{2/3}$ eventually.
Consequently the group error is at most a constant times $d^{-1/6}\sqrt{\log(2d)}$.
When $R/N\to0$ and $\vartheta\to0$, (2) forces the mean modulus to zero and (3) forces $h_f\to\infty$.
For an integral nonzero sum its finite height vanishes, so $R/N\to0$ forces $1-\vartheta\to0$.

### Source scope and limits

I found the local source evidence sufficient for the uses above.
I checked the transpose convention against the Kni14 note on arXiv v3, (1), Theorem 7 and Corollary 8.
Multilinear expansion drops repeated column indices, and grouping the remaining permutations gives the paired minors in (4) and (5).
Tao09, Exercise 26 of 6 April 2009, identifies the Fejér mean used here with no convergence rate required.
I checked the finite kernel calculation directly.
Den09, arXiv v1, Section 1, supplies the probability integral, and the local root formula follows from Hay59, Part I, (1.2), including boundary zeros, multiplicities and the leading coefficient.
BGH21, arXiv v5, Section 2, supplies the ideal order convention.

I used the reviewed partition and orientation results only at their applicable large-degree interfaces.
I checked the strict threshold of Smy71, published page 169, and the block estimate's use of AV12, Theorem 1.1 and Definition 2.1(iii), against the retained source inspections.
Choose two conjugates from distinct pair labels in the same block.
They are multiplicatively independent since equal positive heights force any dependence to yield a torsion quotient or product.
Fixing the first conjugate preserves the block and leaves at most $2(b-1)$ images for the second, so their joint degree is at most $2d(b-1)$.
The monomial count gives a plane curve through them that is irreducible over $\mathbb Q$ and has degree of definition at most $\lceil\sqrt{4d(b-1)}\rceil$.
Independence excludes torsion cosets, and dimensions two and one give the constant $29920$ and exponent $18$ before squaring in C901 v150.
I did not re-audit the external proofs or the entire earlier project chain.
C904 v288 concerns a mixed record root and the finite cost of the whole phase determinant with arbitrary torsion padding.
That comparison supplies no premise for (1)–(3).
The strict-record consequences assume the stated conditions on the weights and make no existence assertion for such weights.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1039 v7 statement](../../claims/Yin_C_G1039_v7.md#statement) | I checked both estimates in (1), the average in (2), the nonzero condition in (3) and both record limits. |
| [Finding](#finding) | [C1039 v7 context](../../claims/Yin_C_G1039_v7.md#origin) | I checked the scope of the comparison with full integrality. |
| [Finding](#finding) | [Column scaling](../../claims/Yin_C_G1039_v7.md#mass) | I checked ordinary transposition, minor factors, row norms and the excess mass bound. |
| [Finding](#finding) | [Weighted products](../../claims/Yin_C_G1039_v7.md#weights) | I checked the germ identities, the boundary kernels and the capped derivative pairing through degree N. |
| [Finding](#finding) | [Coefficient transfer](../../claims/Yin_C_G1039_v7.md#transfer) | I checked the two admissible tests, the radial estimate and the real Fourier coefficient. |
| [Finding](#finding) | [Groups](../../claims/Yin_C_G1039_v7.md#groups) | I checked (9), the order of capping and replacement, and uniformity for variable weights and torsion. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G1039_v7.md#denominator) | I checked the norm inequality, extension invariance and both asymptotic implications. |
| [Finding](#finding) | [Kni14 v3](../literature/Kni14/readme.md#edition) | I checked the ordinary minor expansion and the conjugation needed for each Gram determinant. |
| [Finding](#finding) | [C917 v224](../../claims/Yin_C_G0917_v224.md#kernel) | I checked the geometric series giving unit mass at each interior pole parameter. |
| [Finding](#finding) | [C904 v329 comparison](../../claims/Yin_C_G0904_v329.md#transfer) | I checked the analytic transform and the real part estimate used at a single coefficient. |
| [Finding](#finding) | [Tao09 Exercise 26](../literature/Tao09/readme.md#fejer) | I matched the positive kernel and indices of the Cesàro mean. |
| [Finding](#finding) | [C904 v329 reflection](../../claims/Yin_C_G0904_v329.md#reflection) | I checked the normalized distance and smoothing at a common power with the actual mass of each group. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I used the total measure convention with leading term and multiplicities. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked the product formula with ideal orders and all complex embeddings. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum, eventual unit and reciprocal conditions, and preservation of degree at every positive power. |
| [Finding](#finding) | [C995 v1](../../claims/Yin_C_G0995_v1.md#actions) | I checked the inverse pairs, choice of halves and eventual size bound used in (2). |
| [Finding](#finding) | [C904 v288 mixed roots](../../claims/Yin_C_G0904_v288.md#repetitions) | I checked the role of active eigenspaces and the definition of mixing in the comparison. |
| [Finding](#finding) | [C904 v288 torsion](../../claims/Yin_C_G0904_v288.md#unrestricted) | I checked only the fixed rank comparison for a mixed record root and arbitrary torsion padding. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I matched natural logarithms and probability Haar measure. |
| [Finding](#finding) | [Den09 U001 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one-variable root sum. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and the boundary-zero convention as recorded. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal order and the residue degree in the norm. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked (16) and the conversion from local degrees to the absolute norm. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the reciprocal reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded extent of the published proof inspection and the endpoint qualification. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding multiplicities and possible equality in (17)–(19). |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the canonical partition at bounded total measure and uncompressed degree. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked uniqueness from the sizes and intersections of competing minimal blocks. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I checked the alternatives for reciprocal units with distinct powers. |
| [Finding](#finding) | [C345 v274 orientations](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the identification of the two orbits in the oriented case. |
| [Finding](#finding) | [C901 v150](../../claims/Yin_C_G0901_v150.md#statement) | I checked the unrestricted block bound (2) with two roots per label. |
| [Finding](#finding) | [C901 v150 curve](../../claims/Yin_C_G0901_v150.md#curve) | I checked the two-root degree estimate and the substitution in (3) leading to (2). |
| [Finding](#finding) | [AV12 U001](../literature/AV12/Yin_U001.md#av12-u001) | I checked Theorem 1.1 at the recorded statement level for a curve in the two-dimensional torus. |
| [Finding](#finding) | [AV12 degree](../literature/AV12/Yin_U001.md#degree-of-definition) | I checked the projective degree parameter in the curve estimate. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed the reviewed scope of the strict-record reduction in C933 v35. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I confirmed coverage of the record, block and orientation inputs to C995 v1. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I confirmed coverage of the canonical partition at the stated compressed degree. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I confirmed coverage of the two possible actions on inverse pairs. |
| [Finding](#finding) | [R562 v1210](Yin_R_G0562_v1210.md#finding) | I confirmed coverage of the unrestricted block estimate and the height theorem used there. |
