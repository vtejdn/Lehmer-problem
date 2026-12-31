---
author: Yin
---

# Small products of residues and the choice of a cusp in C1013 v4

## Finding

At 2026-12-31T08:23 UTC I completed an independent mathematical review for Sheng Yin of the entire working [C1013 v4](../../claims/Yin_C_G1013_v4.md#statement).
The SHA-256 of the full file was `21CEA061C866DCB71918CDD2F8854DE9E1A376591784991B6F1D72843962EC81`.
I found no mathematical gap in (1), (2), the integral change of coordinates and selection in (10), or the stated interpretation of the logarithmic series.

I worked as an isolated agent with no role in developing the proof.
The assignment identified the adopted versions of earlier inputs and their review numbers.
I formed my initial findings from the candidate and the relevant mathematical sections of C1013 v1 through v3 with assessment histories excluded.
I then checked the selected decisions, the corresponding parts of R3071 through R3076 and the cited source evidence.
I received no prior finding on v4 and used no development discussion or author defense.

### Uniformity of the incidence estimate

Write $M_0=\max(1,p/V)$, so $Q=100M_0/\epsilon$ for positive incidence density $\epsilon$.
A uniform upper bound $C_1>0$ on $\log(1/\delta)/\log Q$ gives $\epsilon V\le100\delta^{1/C_1}\max(p,V)$.
Zero density already satisfies (1).
If the ratios were unbounded, taking them successively above the positive integers would give a single sequence on which $1/\delta$ dominates every fixed power of $Q$.
This includes bounded $Q$.

Swapping sides preserves the density.
If both sides exceed $\sqrt p$, the $\lfloor\sqrt p\rfloor$ largest degrees on one side have at least the original average and the new product exceeds $p/2$.
Thus the recomputed $Q$ is at most twice its old value and the divergence persists.
On either side a fixed vertex has at most $2\delta p$ neighbors, since multiplication is injective and zero is excluded.
Consequently both sizes are at least $\epsilon V/(2\delta p)\ge1/(Q\delta)$ even for unbalanced sets.
Positive density gives $\delta p\ge1$, so eventually $1<T=\lfloor1/(16\delta)\rfloor<p$ and $\log T/\log Q\to\infty$.
For the extreme case $A=\{1\}$, $B=\mathbb F_p^\times$, $\delta=1/p$, there are exactly two incidences and $Q$ grows proportionally to $p$, consistent with this reduction.

The phases in the first kernel have absolute value at most $4\pi(T-1)\delta\le\pi/4$ on the doubled interval.
Projecting onto the real axis before squaring gives the lower bound $1/2$.
The diagonal has weight $1/T$ and the coefficient at signed index $t$ with $0<|t|<T$ is $(T-|t|)/T^2$.
For $1/T\le\tau/4$ the first moment over positive $t<T$ is at least $\tau T|B|/8$.
Cauchy–Schwarz gives (7), and discarding terms below $\tau|B|/16$ leaves at least $\tau T/16$ indices by the bound $|S|\le|B|$.
For each fixed $1\le t<T$ the sum of squares over all field elements $u$ is $p|B|$ because $t$ is invertible.
Summing over all $1\le t<T$ bounds the number of eligible $u$, including zero, by $64p/(\tau^2|B|)$.
Both choices of $\tau$ are admissible eventually since $\epsilon\ge100/Q$.

### From many neighbors to one set of dilates

I tracked explicit losses to test whether a hidden dependence on $p$ could enter the power of $Q$.
The degree cutoff gives $|A_0|\ge\epsilon|A|/2$.
For a random column the mean of $|Y|$ is at least $\epsilon|A_0|/2$, and a poor ordered pair belongs to $Y^2$ with probability at most $\epsilon^2/10^5$.
Thus the expected value of $|Y|^2-100P_Y$ is at least $(1/4-10^{-3})\epsilon^2|A_0|^2$.
The chosen column loses at most $5P_Y/|Y|\le|Y|/20$ vertices, giving
$$
 N\ge\frac{19}{20}\frac{\epsilon^2|A|}{2\sqrt8}\ge\frac{\epsilon^2|A|}{7}.
$$
In particular $N\le\sqrt p$ and $\log N/\log Q\to\infty$.

The two sets of poor partners of retained vertices together occupy at most $2|Y|/5$ positions in the original $Y$.
Each of the two pairs through a remaining intermediate vertex has at least $\tau|B|$ common neighbors, with $\tau=\epsilon^2/10^5$.
Subtracting the two centered products for each such neighbor puts the corresponding difference in $D_0$.
For fixed endpoints the first difference recovers the intermediate vertex, so counting ordered representations gives
$$
 |D_0|\le 448\cdot10^{10}\epsilon^{-6}(p/V)N\le5Q^6N,
 \qquad
 |X-X|\le\frac{5|D_0|^2}{3|Y|}\le Q^{13}N.
$$
This uses the original columns even after pruning the rows.

With $\tau=\epsilon/2$, every retained row contributes at least $\epsilon T/32$ indices to the second count.
Each $t$ acts injectively on $X$, so $\sum_{t=1}^T|tX\cap\Lambda|\ge TN/Q$.
Parseval gives $|\Lambda|\le1024p/(\epsilon^2|B|)\le Q^4N$.
Cauchy–Schwarz on the multiplicities in $\Lambda$ therefore gives $\sum_{t_0,t}|t_0X\cap tX|\ge T^2N/Q^6$.
Some fixed $t_0$ has at least $T/(2Q^6)$ partners with intersection size at least $N/(2Q^6)$, by the upper bound $N$ per partner.
Using that intersection as the middle set bounds both differences by $|X-X|$, so $D(t/t_0)\le 2Q^{32}\le Q^{33}$ on this one set $E$.

### Scalar arithmetic and the contradiction

The injection for the triangle inequality recovers the chosen difference by addition and then recovers the middle element.
For $t\ne0$ the two differences through $tX$ have sizes $ND(t)$ and $ND(u)$, and for $t=0$ the product estimate follows from $D(u)\ge1$.
Scaling and reversing a difference give $D(t^{-1})=D(t)$.
For the minimizer $Y$ of relative growth, the inclusion of $b+Y_b$ in earlier translates of $Y$ puts $b+Y_b-X$ in the earlier translates of $Y-X$.
Subtracting $|Y_b-X|$ therefore bounds the increment by $K_0(|Y|-|Y_b|)$, including $Y_b=\varnothing$.
Iterating with the negatives of successive sums of $X$ and using $Y$ between the threefold and twofold sums gives the bound $K^5|Y|\le K^5N$.
Maximal disjoint translates of $-X$ with centers in $tX$ give at most $D(t)$ translates of $X-X$ covering $tX$.
Using two such covers leaves $X+(X-X)+(X-X)$ up to translation for either sign, proving the addition and subtraction costs in (3).

For the set $E$ above, $b\ge T/(12Q^{12})-1$ and hence $\log b/\log Q\to\infty$.
Eventually $(b+1)T<|E|^2$.
For every $1\le h\le b$ a collision of integer sums gives $h=(e'_1-e_1)/(e_2-e'_2)$, since equal second entries would force identical pairs.
The denominator is nonzero modulo $p$ because its absolute value lies between $1$ and $T<p$.
For either difference, (3) gives $D((e-e')/t_0)\le Q^{5\cdot13+2\cdot33}=Q^{131}$, with the same $t_0$ for both.
Thus $D(h)\le Q^{262}$ uniformly up to and including the base.
Each digit step costs at most $Q^{589}$ times the previous bound, with $D(0)=1$ also covering zero digits and vanishing partial values.
For every $1\le h\le N^4+1$ this gives
$$
 \frac{\log D(h)}{\log N}
 \ll \frac{\log Q}{\log N}+\frac{\log Q}{\log b}\longrightarrow0.
$$
The two divergences suffice even if the number of digits grows without bound.

If $N^4+1<p$, the trial integers are distinct residues, so one misses all ratios of differences with nonzero denominator and gives $D(h)=N$.
If $N^4+1\ge p$, the trials include every residue and the exact mean collision count over the field is $N^2+(N^4-N^3)/p\le2N^2$.
The diagonal contributes $N^2$ and each quadruple with distinct second coordinates determines one field scalar.
Cauchy–Schwarz then gives $D(h)\ge N/2$ for some trial.
Either case contradicts the uniform digit bound, proving existence of absolute constants in (1).

### The direction classes and the logarithmic weights

Let $r_0$ count the nonzero vectors and let $r_*$ be the largest size of a class on a line through the origin.
Then $m=r_0-r_*$ because every line contains every zero vector.
If $r_*\ge m/3$, assigning an entire largest class to the first group leaves exactly $m$ labels for the second.
Otherwise the first group reaches size in $[m/3,2m/3)$ by adding whole classes and the remainder has size at least $m/3$.
For $H/2<j_a\le H$, any nonzero vector with $d(as)\le H/2$ lies in $L_a$ since $d(as)/a=s$ in $G$.
Only one group can represent this direction, so the set of possible $a$ lies in the union of the two avoidance sets.
The avoided group may vary with $a$ and both groups may be absent.
This also covers $m=1$, ties for the largest class and lines with no nonzero vector.

The second kernel counts differences in an interval of size $b=\lfloor H/2\rfloor+1$ and divides by $b$.
Its support has $d\le b-1$, its constant Fourier coefficient is $b/p$, and its nonnegative coefficients sum to $\Phi(0)=1$.
For each nonzero frequency the squared counting norm over all $a$ is $p|B|$ because the chosen representatives of $B$ are distinct.
The triangle inequality gives squared norm at most $p|B|$ after centering.
Each avoiding residue contributes $(b|B|/p)^2$, so there are at most $p^3/(b^2|B|)$ such residues.
Passing to positive representatives and summing over the two groups proves (8), including $H=1$.

The signed progressions are distinct for odd $p$ and start at $r,p-r\ge r$.
Their subsequent terms increase the argument by $p/H\ge1$, so for $r>H$ the whole sum is $O(e^{-r/H})$, and for $r\le H$ it is $O(1+\log(H/r))$.
Increasing $j_a$ to $H$ only increases each positive logarithmic weight.
For $S=\operatorname{supp}x$, (8) and $|S|\le m$ give $\max(p,|\mathcal A_H||S|)\ll p^3/H^2$ because $H\le p$.
The support can meet either group.
After applying (1) on the positive representatives, the costs for $r\le H$ and $r>H$ relative to $(p^3/H^2)(H/p)^c$ are bounded by absolute multiples of
$$
 \sum_{l\ge0}(1+l)^2 2^{-lc}
 \quad\text{and}\quad
 \sum_{l\ge0}e^{-2^{l+1}}2^{(l+1)c}.
$$
For $2^{l+1}H>p$ the trivial count works since $(2^{l+1}H/p)^c>1$.
Empty sets contribute zero.
Cauchy–Schwarz on the support and $j_a^2\le H^2$ cancel the factor $H^{-2}$ in (9).
The powers of two through $p$ cover $1\le j_a\le n$ since $2n<p$, and $\sum_H(H/p)^c\le(1-2^{-c})^{-1}$ proves (2).

### The integral basis and the analytic boundary

Multiplication by $k$ pairs the labels in $G$, so $\|Ex\|_2^2=2\|x\|_2^2$.
Division by two permutes the labels and gives the lower and upper norm factors $3,5$ for $J$.
Thus the vectors with coordinates $(JE u)_s,(JE v)_s$ span the plane.
For a nonzero vector $(\alpha,\beta)$ on a largest line, the row $(\beta,-\alpha)/\gcd(\alpha,\beta)$ is primitive and has exactly that kernel.
Bézout gives an integral second row with determinant one.
The first combination $x$ is nonzero and $JE x$ has support exactly $m$, since the kernel removes the entire chosen class and all zero vectors.
This choice uses the transformed coefficients before selecting the cusp.

On $\mathcal A$ the original order vector is nonzero since its first transformed coordinate is $S_a(x)\ne0$.
Applying the same matrix to that vector and each coefficient vector multiplies their determinant by a unit, preserving the first nonzero index.
The line in (2) is therefore the original order line for each $a$, regardless of the class killed by the row.
Integrality gives divisibility by $\gcd(S_a(x),S_a(z))$ even when $S_a(z)=0$.

I checked the counting norms in v1 (8) and (9) with all columns present.
The signed even extension has norm $2\|x\|_2$ and its unnormalized transform has norm $2\sqrt p\|x\|_2$.
The second difference of $d$ has masses $2,-1,-1$ at $0,n,-n$, so all nonconstant Fourier coefficients are negative with absolute sum $\widehat d(0)<p/4$.
The equal modes at $\pm1$ leave a lower multiplier $4|\widehat d(1)|-\widehat d(0)\ge(4/\pi^2-1/4)p$ after subtracting the remaining mass.
The full residue norm of $-2S_a(x)$ is $4\|Mx\|_2$ by evenness and $S_{ka}(x)=-S_a(x)$.
Consequently $\sum_{\mathcal A}|S_a(x)|^2=2\|Mx\|_2^2\gg p^3\|x\|_2^2>0$.
Together with $\|JE x\|_2^2\le50\|x\|_2^2$, (2) bounds the weighted mean of $(j_a Z_a(JE x)/|S_a(x)|)^2$ with weights $|S_a(x)|^2$.
Some label meets (10) after a possible sign change of the first row, which preserves the index and absolute weights.

In v1 (7) the leading sign has modulus one and the initial exponent for the product is $S_a(x)$.
For $u=d(as)$ the denominator contributes four logarithmic series on the classes $\pm as$ and the numerator subtracts one on $\pm2as$, since $1\le u,2u<p$.
Grouping equal factors gives $(JE x)_{d/a}$ multiplying $\sum_{\ell\ge1}t^{d\ell}/\ell$ for $p\nmid d$.
At $|t|=e^{-1/j_a}$ the sum of the absolute values of these grouped terms is $Z_a(JE x)$.
In the transverse combination with multipliers $S_a(x),-S_a(z)$ on the second and first logarithms, all contributions from proper divisors of $j_a$ vanish by minimality.
The coefficient of $t^{j_a}$ is therefore exactly the tested nonzero determinant.
The series converge throughout $|t|<1$.
The disjoint disks in v3 require $|t|<e^{-2\pi/p}$, which at this radius would require $j_a<p/(2\pi)$.
The selection alone gives no such disjointness at the chosen radius and leaves the analytic comparison and image multiplicities open.
This finding gives no Mahler measure estimate for the general pair and makes no Task determination.

### Source completeness and earlier evidence

I verified the cited attributions against the local arXiv v3 texts.
Tao08, Definition 3.1 and Lemma 3.2 on p. 5, give the triangle inequality with counting measure in the additive group, and Lemma 3.6 on p. 7 applies to $-X,tX$.
In Pet12, Proposition 2.1 on pp. 5–6, the source sets $X,B,C$ become $Y,-X,B$ respectively, and minimality holds for every nonempty subset of $Y$.
I checked the indicated arguments and their finite proofs in v4.
BKT04, Lemma 3.2 and Proposition 3.3 on pp. 6–7, describe covering and closure of scalars with changing constants under the hypotheses of that paper.
This comparison supplies no quantitative input to the digit argument.
I found no missing source justification for these uses.

I compared the mathematical bodies preceding the extra line break before the assessment histories with the recorded SHA-256 values for [v1](../../claims/Yin_C_G1013_v1.md#decision-modular-products), [v2](../../claims/Yin_C_G1013_v2.md#decision-radial-projections) and [v3](../../claims/Yin_C_G1013_v3.md#decision-sparse-direction).
They match [R3071](Yin_R_G3071_v1.md#finding) and [R3072](Yin_R_G3072_v1.md#finding), the layout checks in [R3073](Yin_R_G3073_v1.md#display-layout) and [R3074](Yin_R_G3074_v1.md#display-layout), and [R3075](Yin_R_G3075_v1.md#finding) and [R3076](Yin_R_G3076_v1.md#finding), respectively.
I used the established modular product description at the signed expansions and checked the orders and coefficient rules above.
The earlier integer qualification concerns the gap consequence of v2 and has no bearing on the expansion used here.
The [strategy](../../strategies/Yin_S_G0077.md#mechanism), [continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) and [common contract](../../tasks/Yin_T_G0002_v1.md#contract) identify the motivation and the wider question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1013 v4 · Motivation](../../claims/Yin_C_G1013_v4.md#origin) | I checked which support restriction motivated the selection. |
| [Finding](#finding) | [C1013 v4 · Two bounds](../../claims/Yin_C_G1013_v4.md#statement) | I checked the quantifiers, counting norms, allowed supports and uniform constants in (1) and (2). |
| [Finding](#finding) | [C1013 v4 · Dilation estimates](../../claims/Yin_C_G1013_v4.md#sums) | I checked the product, reciprocal, sum and difference bounds, including zero scalars. |
| [Finding](#finding) | [C1013 v4 · Integer scalars](../../claims/Yin_C_G1013_v4.md#digits) | I checked the collisions, the base expansion and both ranges of the field size. |
| [Finding](#finding) | [C1013 v4 · Small products](../../claims/Yin_C_G1013_v4.md#spectrum) | I checked thinning, the two growth conditions and both moments in (7). |
| [Finding](#finding) | [C1013 v4 · Common neighbors](../../claims/Yin_C_G1013_v4.md#neighbors) | I checked all losses up to the single denominator and the set of good dilations. |
| [Finding](#finding) | [C1013 v4 · First departure from a line](../../claims/Yin_C_G1013_v4.md#waiting) | I checked the class partition, the two possible avoidance sets and the second kernel in (8). |
| [Finding](#finding) | [C1013 v4 · Logarithmic sums](../../claims/Yin_C_G1013_v4.md#logs) | I checked the signed progressions, both tails in (9) and the uniform sum over scales. |
| [Finding](#finding) | [C1013 v4 · Selection for two products](../../claims/Yin_C_G1013_v4.md#selection) | I checked the primitive row, the order line, the determinant, divisibility and (10). |
| [Finding](#finding) | [C1013 v4 · Analytic scope](../../claims/Yin_C_G1013_v4.md#scope) | I checked the absolute sum, the first transverse coefficient and the limit on the conclusion. |
| [Finding](#finding) | [C1013 v3 · Earlier support hypothesis](../../claims/Yin_C_G1013_v3.md#statement) | I compared the prior rational support condition with the hypotheses of (10). |
| [Finding](#finding) | [C1013 v3 · Orders at the cusps](../../claims/Yin_C_G1013_v3.md#cylinders) | I checked the label convention, the orders on the paired labels and the range of disjoint disks. |
| [Finding](#finding) | [C1013 v3 · Linear maps](../../claims/Yin_C_G1013_v3.md#arrays) | I checked the unscaled maps E and J and their Euclidean norms. |
| [Finding](#finding) | [C1013 v1 · Orders and representatives](../../claims/Yin_C_G1013_v1.md#statement) | I checked the definitions of the products and the matrix on all columns. |
| [Finding](#finding) | [C1013 v1 · Order matrix](../../claims/Yin_C_G1013_v1.md#matrix) | I checked (8) and the lower bound in (9) with counting norms. |
| [Finding](#finding) | [C1013 v1 · Signed leading powers](../../claims/Yin_C_G1013_v1.md#products) | I used the established expansion (7) for each ratio and checked its exponents and signs. |
| [Finding](#finding) | [C1013 v2 · Logarithmic series](../../claims/Yin_C_G1013_v2.md#statement) | I checked the series normalization and the zero extension at multiples of the prime. |
| [Finding](#finding) | [C1013 v2 · Theta factors](../../claims/Yin_C_G1013_v2.md#products) | I checked the factor assignment to both signed progressions for arbitrary integral combinations. |
| [Finding](#finding) | [Tao08 on the triangle inequality](../literature/Tao08/readme.md#triangle) | I checked the finite additive specialization used in (3) and for the intersection. |
| [Finding](#finding) | [Tao08 on covering](../literature/Tao08/readme.md#covering) | I checked the orientation and the number of translates. |
| [Finding](#finding) | [Pet12 on minimal growth](../literature/Pet12/readme.md#edition) | I checked the edition and the subset hypothesis of Proposition 2.1. |
| [Finding](#finding) | [Tao08, p. 5](../../literature/pdf/Tao08--arxiv-v3.pdf#page=5) | I checked Definition 3.1 and the measure inequality in Lemma 3.2. |
| [Finding](#finding) | [Tao08, p. 7](../../literature/pdf/Tao08--arxiv-v3.pdf#page=7) | I checked Lemma 3.6 and its disjoint translates argument. |
| [Finding](#finding) | [Pet12, pp. 5–6](../../literature/pdf/Pet12--arxiv-v3.pdf#page=5) | I checked the order of the three sets and the increment argument in Proposition 2.1. |
| [Finding](#finding) | [BKT04, pp. 6–7](../../literature/pdf/BKT04.pdf#page=7) | I checked Lemma 3.2 and Proposition 3.3 for the comparison with scalar closure. |
