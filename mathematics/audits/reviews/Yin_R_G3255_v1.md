---
author: Yin
---

# Independent review of the two height bounds at irrational limiting ratios

## Finding

At 2027-01-01T09:41 UTC I found no mathematical gap in the entire working [C1024 v3](../../claims/Yin_C_G1024_v3.md#statement) for Sheng Yin, the human record author.
I checked the 342 lines of `mathematics/claims/Yin_C_G1024_v3.md` with SHA-256 `C9288B6279D8731567DC03B0F360D031CC8506715688837F80BA012D8D86943B`.
For each irrational $\rho\in(0,1)$, a single neighborhood and a single positive constant work for both inequalities in (2) for every admissible $a,b,r$ and every solution of (1) with nontorsion $u$.
The neighborhood and constant may depend on $\rho$.
This intermediate review makes no Task decision.

I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
The assignment supplied the fixed object, digest, scope, objective and startup facts.
I read the candidate, including its brief revision note, the relevant mathematical arguments of the cited Claims and the primary statement of Dim19 before forming my initial finding.
I withheld assessment histories and earlier review texts at that stage and received no development discussion or author defense.
I then compared the selected input decisions, review passages and source evidence with the uses in v3.
I checked the two issues recorded in R3250 and R3251 directly in v3.

### Equations and sizes

For a nonzero cycle the two evaluations give $G(z^r)=G(w^r)=zw$ and $(zw)^r=z^rw^r$.
Conversely any choice $z^r=x$ gives $(u/z)^r=y$, so both evaluations recover the cycle, including coincident points.
The nonzero values of $u,x,y$ and the original denominator conditions ensure that both $B$ and $B^\ast$ are nonzero at both arguments.
Reversal therefore gives $G(1/x)=1/G(x)$ and the same identity at $y$, even with a common polynomial factor.

At a finite place with $|u|>1$, the larger radius $R$ satisfies $R\ge |u|^{r/2}$ and dominance in both polynomials gives $|u|=R^{b+1}$.
This contradicts $r(b+1)>2$.
Inversion excludes $|u|<1$, and at $|u|=1$ the same comparison excludes $R>1$.
The product condition now gives three units.

After inversion at a complex embedding if needed, $R\ge1$ and the smaller radius is at least $1/R$.
For $a/b\le1-\eta$ and $R^b$ large enough in terms of $\eta$, the lower bound $R^b-(R^b)^{1-\eta}-1\ge R^b/2$ for the numerator polynomial and the upper bound $3R^b$ for the denominator polynomial give a ratio at least $1/6$.
Thus $R^{b+1}/6\le R^{2/r}$, giving $b\log R\le b\log(6)/(b-1)$.
The complementary range also bounds $b\log R$, and $br\log|u|\le2b\log R$ in this orientation.
This proves (3) uniformly in $r$.

### A putative sequence and the two powers

Failure of local uniformity for $Nh(u)$ gives a sequence with $a/b\to\rho$ and $Nh(u)\to0$ by taking the radius and proposed bound both equal to $1/n$.
Irrationality forces $b\to\infty$ and permits fixed $\eta>0$ on a tail.
Since $br\le N\le3br$, we have $brh(u)\to0$.
The unit bounds give $h(x),h(y)=O_\eta(1/b)$, so $T,S,U,V,A$ all have height tending to zero, including $A=u^{2-r}$ for unbounded $r$.
Dividing the cleared first equation by $xZ$ gives $Z-W-1-U/Z+U/W+U=0$.
The product equation supplies $T/Z,S/W$ for the second equation.

If $h(Z)\to0$ along any subsequence, $h(W)=(a/b)h(Z)$ and the heights of $T/Z,S/W$ tend to zero there too.
All quotients among the six nonzero signed terms in each equation then have height eventually below $1/(16\cdot6^2)$.
Each minimal vanishing block of length $\ell$ has $2\le\ell\le6$ and rational coefficients, so C904 v271 (2) bounds the field degree of its ratios by $\prod_{j=3}^{\ell}64j^2\log(2j)$.
The empty product covers pairs.
This is uniform over changes of the partition.
The coefficient estimate $\lvert a_j\rvert\le\binom dj\exp(dh)$ for a primitive minimum gives finiteness at bounded degree and height.
Consequently all within-block ratios are eventually torsion by the zero-height characterization.

At an embedding with $|u|\ne1$, division of log moduli by $\log|u|$ gives equal weights within each block.
Such an embedding exists for every nontorsion unit.
The weights of $x$ and $y$ sum to $r$, so the larger weight $s$ satisfies $s\ge r/2\ge1/2$.
In its equation $bs>as$ and $bs\ge3/2$ exceeds $0,1-s,1-(a+1)s,1-(b+1)s$.
This singleton weight is impossible.
Hence $h(Z)$ has positive lower limit, and $h(T/Z)\ge h(Z)-h(T)$ gives the same conclusion for $h(T/Z)$.

### The two inputs from C904 v271

I checked (3) of v271 and the rank argument behind (2).
For distinct conjugates the order of their difference is at least the sum of the two orders truncated above at zero.
The product formula then gives a lower bound of $-2h$ for the mean log distance normalized by the two archimedean maxima.
Each embedding of the base has equally many extensions, which transport the entire ordered pair sum.
Reflecting an exterior point $z$ to $1/\bar z$ gives the disk comparison by the identity for $|1-z\bar w|^2-|z-w|^2$.
For degree $m\ge2$ the absolutely convergent logarithm series at $t=1-1/m$ bounds the mean square of the reflected average by $2h+(2\log m+1)/m$, including the diagonal contribution $(\log m)/(mt)$.
Passing to phases costs at most twice the mean absolute log radius, hence at most $4h$.
This gives $6h+3\log(2m)/m$, also sufficient for $m=1$.

Projection onto the embedded relation space annihilates the normalized value matrix on the right, since the relation basis retains a nonzero minor.
The squared Gram error counts each unordered quotient twice, and the squared row error is bounded in mean by $2\sum_{i<j}h_{ij}$ by comparing each entry to a row maximum.
The trace estimate counts the row error twice, giving $16h_{ij}+6\log(2m_{ij})/m_{ij}$ per pair.
At the stated height threshold and with all degrees at least $64\ell^2\log(2\ell)$ the rank loss would be at most $(53/64)(1-1/\ell)<1$.
Adjoining a smaller-degree quotient and merging its pair preserves the absence of proper vanishing subsums and the height bounds on surviving ratios.
The tower law gives the quoted degree bound over every successive base field.

### Phases and the compact projection

Over $\mathbb Q$ the phase estimate applies to each fixed nontrivial character by taking the corresponding monomial.
Its conjugates have equal multiplicities in the chosen field.
The product of the one-dimensional Fejér kernels of integral one gives uniform approximation because outside any fixed arc the geometric sum bound gives kernel size $O(1/n)$.
Thus vanishing of the nonconstant Fourier coefficients gives convergence against continuous tests in the fixed dimension used here.
This is the phase argument in C904 v279 and requires no convergence theorem for unbounded tests.

Every putative sequence admits a subsequence with $r=2$ throughout or $r\ne2$ throughout.
For $(i,j)\ne(0,0)$ the exponent divided by $br$ tends to $i+\rho j\ne0$, since the correction from $k$ is at most $|k|/b$.
For $(i,j)=(0,0)$ a nonzero $k$ occurs only when $r\ne2$ and then $(2-r)k\ne0$.
Every fixed nontrivial character of $P$ therefore has small height and eventually nontorsion value, forcing degree divergence by finiteness.
If degree divergence fails for the enlarged tuple, one fixed character has bounded degree on an infinite subsequence and must involve $U$.
Its values eventually belong to a finite set of roots of unity.
After extraction and raising to the fixed order, (5) becomes $U^q=T^iS^jA^k$ with fixed $q>0$ after a possible inversion of both sides.
Every embedding satisfies this same relation, resolving the objection concerning conjugates of the coefficient.
No primitivity of the exponents or distribution of the lifts is used.
The base is $P$ under (5) and $(P,U)$ when all degrees diverge for the enlarged tuple.
Its phases converge to product arclength in either case.

Torsion of $U$ or $V$ infinitely often would give $h(Z)=bh(u)$ or $h(T/Z)=bh(u)$ there, contradicting the lower limits.
The same degree argument for every fixed nonzero power of $U$, $V$ or $T/S$ gives the three marginal limits.
If $h(Z)\ge h_0>0$, then $\log^+|Z|\le C_\eta$ and its mean is at least $h_0$, so at least $h_0/(2C_\eta)$ of the embeddings have $\log|Z|\ge h_0/2$.
A union bound for three short arcs retains at least half the chosen positive fraction $\sigma$.
The sum of the five absolute log radii has mean tending to zero by the unit property and the product formula.
Markov's inequality at the indicated vanishing threshold retains at least $\sigma/3$ with uniform radial errors tending to zero.

Any sequence of retained samples with indices tending to infinity has a convergent subsequence in fixed compact annuli.
The limit satisfies (4), the applicable base identities and (6), since $|W|=|Z|^{a/b}$ and $|\operatorname{ph}(T/S)-1|$ tends along this subsequence to the limiting $|T-S|$.
The limiting base entries equal the limiting base phases.
A sequence separated from the compact projection by a fixed positive distance would contradict this conclusion.
Continuous neighborhood cutoffs tested on the full base distribution therefore have limiting integrals at least $\sigma/3$.
Shrinking the neighborhoods gives the same lower bound for the projection.

### Elimination and specialization

The discriminant factors, up to $W^{-2}$, into $W^2-dW-U$ for the two values $d=U-1\pm2\sqrt{-U}$.
The factors have disjoint nonzero roots and both could have double roots only if the two values were $\pm2\sqrt{-U}$, forcing $U=1$.
A simple zero proves irreducibility over the rational function field in $W$, also with the varying coefficient field in the slice argument.
The second quadratic has leading coefficient $-V/T$ and mixed coefficient $V/S$.
Proportionality would force $S=T$.
Interchanging variables changes the discriminant shift to $1-U$ and gives the same obstruction.
Bézout identities over the respective fields yield nonzero univariate polynomials after clearing denominators, valid at all nonzero solutions for fixed parameters.
Only finitely many $U$ occur over each base point.

On a coordinate circle the substitution $v^q$ and all $q$ roots of the constant factor cover every lift of (5), even for nonprimitive exponents.
Each parametrization gives Laurent monomials times nonzero constants.
The cases $U=1$ or $S=T$ identically on a parametrization give no solutions satisfying (6).
Otherwise elimination over $\mathbb C(v)$ and monic normalization lose only finitely many parameter values, each already covered by fixed-parameter finiteness.
If the resulting polynomial has degree zero in the remaining unknown, its nonzero coefficient polynomial already restricts $v$ to a finite set.

On the unit circle conjugation replaces $v$ by $v^{-1}$ and conjugates the constants.
Successive division by the four separate monic polynomials gives a finite-dimensional vector space over $\mathbb C(v)$ with the indicated monomial basis.
For products of length at most $m$, one common denominator to power $m$ leaves numerator degrees $O(m)$ in each of a fixed number of coordinates.
The resulting dimension over $\mathbb C$ is $O(m)$, less than $\binom{m+2}{2}$ for large $m$.
A nonzero polynomial relation with constant coefficients thus holds in the quotient and specializes for every branch away from finitely many poles.
Substitution of $M^\rho$ gives distinct real exponents by irrationality.
For a nonzero real or imaginary part, division by its least power followed by differentiation removes exactly one term until the single-term case.
Rolle's theorem bounds the number of positive zeros by the original number of terms minus one.
This proves finiteness on every coordinate circle without a uniform bound across circles.

### A fixed modulus and the final dimension count

The graph of $K$ and the events $E_j$ are compact projections, and membership of any fixed modulus is closed.
By integration, positive probability of $E_j$ gives a positive measure set of fixed outer coordinates with positive conditional probability in the next coordinate.
The possible common members are contained in the finite set of moduli obtained by varying that coordinate at just one corner.
One of those members occurs on a set of conditional measure $p>0$, giving conditional probability at least $p^2$ for $E_{j+1}$.
Integrating the measurable event suffices without selecting the member measurably.
At the last stage opposite corners are independent, so positive intersection probability and one more integration against a fixed finite fiber give a single $M$ on a positive measure set.

With $c=\sqrt M>1$ and $e'=c^\rho$, conjugation and multiplication by $-U$ give exactly (8).
After multiplication by $Z$, the constant part in $W$ of the linear coefficient is $U-1\ne0$ in both quadratics.
A proportionality factor would have to be one, inconsistent with the leading coefficients $1$ and $1/c^2$.
Irreducibility and elimination over $K_0(U)(W)$ therefore give algebraicity of $W$ and then $Z$ over $K_0(U)$.
The reciprocal radii and $V\ne1$ give the same conclusion for $T/Z,S/W$ over $K_0(V)$.

Thus $T,S,A$ are algebraic over $K_0(U,V)$, with $V=1/U$ and $A=1$ when $r=2$.
With $s=2$ generators for $r\ne2$ and $s=1$ for $r=2$, the finite extension argument bounds the dimension of products of length at most $m$ over $K_0$ by $O(m^s)$, even for dependent generators.
The $\binom{m+s+1}{s+1}$ formal monomials in the $s+1$ entries of $P$ give a nonzero polynomial relation at each such point.
The field $K_0=\mathbb Q(c,e')$ is countable for these fixed radii.
Each polynomial zero set has product arclength zero by excluding the null set of a nonzero coefficient polynomial and then counting roots in the last coordinate.
The countable union remains null with a free $U$ coordinate as well.
This contradicts positive measure in every extracted case and rules out the original sequence.

### Total measure, examples and source scope

Every embedding of $\mathbb Q(u)$ extends to the working field, so (3) gives $\log\max_\sigma|\sigma u|\le3C_\eta/N$ after restricting the neighborhood.
Integrality and nontorsion make $P_u$ monic, irreducible and noncyclotomic.
A rational unit would be $\pm1$, so $d_u>1$.
I read and accept [Dim19, arXiv 1912.12545v1, Theorem 1, p. 1](../../literature/pdf/Dim19.pdf#page=1) at statement scope.
It gives $\log\max_\sigma|\sigma u|\ge(\log 2)/(4d_u)$ and hence $d_u/N\ge(\log 2)/(12C_\eta)$.
For a lower bound $c_1$ on $Nh(u)$, the common bound $c_1\min(1,(\log 2)/(12C_\eta))$ follows from $m(P_u)=d_u h(u)$.
The normalization includes the log leading coefficient and counts both embeddings of every complex pair.

At $x=y=u=1$ the denominators equal $-1$ and the measure vanishes.
The final exclusion now expressly requires nontorsion $u$.
For odd $a,b,r$ and $s\ge1$ we have $B(-s)\le-1$, $B^\ast(-s)\ge1$ and $v(s)\sim s^{b+1}$.
The continuous function $x(s)$ tends to infinity and its nonempty level set at one is compact.
Beyond its last crossing, $B^\ast(x(s))<0$ and $-G(x(s))-v(s)$ changes from negative to positive because $r(b+1)-1>1$.
The intermediate value theorem gives a root $s>1$, which is algebraic because clearing the nonvanishing denominators gives a nonzero polynomial over the integers.
The two distinct arguments then satisfy $xy=-v(s)^r=u^r$ and $|u|^r=sx(s)>1$.
Nearest odd numerators at large odd denominators give admissible approximations with error at most $1/b$.

I found the source evidence sufficient for these uses.
I checked the kernel formula on DTU17 v3, p. 15, and used the cited BGH21, Smy08, Hun74 and Mil22 passages at their recorded scopes.
The hashes of the mathematical bodies of C904 v271 and C933 v4 up to the blank line preceding each assessment history match R2177 and R1818 respectively.
The corresponding hash of C904 v279 matches both R2213 and R2214.
I used only the indicated estimates, phase argument and place formulas.
I did not audit the original proofs of the external results.
At rational $\rho$ the character exponent limit can vanish and distinct monomials can coincide after substitution of $M^\rho$.
The argument leaves rational limits, endpoints and the unrestricted Lehmer problem open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1024 v3 statement](../../claims/Yin_C_G1024_v3.md#statement) | I checked the cycle correspondence, the original denominators, coincidences and both bounds with their local quantifiers. |
| [Finding](#finding) | [Finite and infinite places](../../claims/Yin_C_G1024_v3.md#radial) | I checked simultaneous inversion, all three units and the uniform constants in (3). |
| [Finding](#finding) | [Powers and minimal subsums](../../claims/Yin_C_G1024_v3.md#powers) | I checked (4), the small heights, every possible block length and the lower limits for both powers. |
| [Finding](#finding) | [Phase distributions](../../claims/Yin_C_G1024_v3.md#angles) | I checked the two choices of base, the fixed character dichotomy, (5) at all embeddings and the simultaneous selection. |
| [Finding](#finding) | [Compact projection](../../claims/Yin_C_G1024_v3.md#compact) | I checked passage to (6), uniform proximity and positive product arclength using the full base distribution. |
| [Finding](#finding) | [Fixed parameters](../../claims/Yin_C_G1024_v3.md#finite) | I checked the discriminant in both variable orders, the mixed coefficients, coprimality and finiteness over a fixed base point. |
| [Finding](#finding) | [Coordinate circles](../../claims/Yin_C_G1024_v3.md#slices) | I checked all lifts, exceptional values, specialization, dimension growth and the bound on positive zeros. |
| [Finding](#finding) | [Common modulus](../../claims/Yin_C_G1024_v3.md#constant) | I checked measurability by compact projection, the conditional probabilities and independence of opposite corners. |
| [Finding](#finding) | [Algebraic dependence](../../claims/Yin_C_G1024_v3.md#rank) | I checked (8), both fields of algebraicity, the two generator counts and the countable union of null sets. |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G1024_v3.md#total) | I checked the common constant, torsion restriction, odd examples, limiting ratios and remaining scope. |
| [Finding](#finding) | [C904 v271 (2)](../../claims/Yin_C_G0904_v271.md#statement) | I checked the rational base, quotient heights, nondegeneracy and the degree bound for each block. |
| [Finding](#finding) | [C904 v271 (3)](../../claims/Yin_C_G0904_v271.md#phases) | I checked the place signs, embedding counts, disk comparison and angular estimate used for each fixed character. |
| [Finding](#finding) | [C904 v271 rank estimate](../../claims/Yin_C_G0904_v271.md#rank) | I checked the relation projection and both error terms in (1). |
| [Finding](#finding) | [C904 v271 degree descent](../../claims/Yin_C_G0904_v271.md#descent) | I checked the strict threshold, the merge over the enlarged field and the tower of quotient fields. |
| [Finding](#finding) | [C904 v279 phase argument](../../claims/Yin_C_G0904_v279.md#relative) | I checked the fixed character argument for continuous tests in the bounded coefficient discussion. |
| [Finding](#finding) | [C933 v4 place formulas](../../claims/Yin_C_G0933_v4.md#weights) | I checked the degree weights, signed orders and inversion formula underlying the estimates in v271. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the recorded local degrees and absolute height convention for §2 of the cited v5 edition. |
| [Finding](#finding) | [Smy08 U001 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimum, the leading term, bounded degree finiteness and the torsion criterion at height zero. |
| [Finding](#finding) | [Smy08 U001 house](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the Dim19 attribution, hypotheses, exponent and statement-only scope. |
| [Finding](#finding) | [Dim19 v1](../../literature/pdf/Dim19.pdf#page=1) | I verified Theorem 1 directly for the monic irreducible noncyclotomic minimum of degree greater than one. |
| [Finding](#finding) | [DTU17 edition](../literature/DTU17/readme.md#edition) | I checked the index shift and the normalized geometric sum formula for the Fejér kernel. |
| [Finding](#finding) | [DTU17 v3](../../literature/pdf/DTU17--arxiv-v3.pdf#page=15) | I checked the one-dimensional kernel of order $n-1$ and its integral in §2.1. |
| [Finding](#finding) | [Hun74 U007](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked the recorded polynomial example and III.3.9 and III.3.11 for Bézout over the rational function fields. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked characteristic-zero separability for equal extension multiplicities. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked the selection of the rank, phase and descent proofs and R2177. |
| [Finding](#finding) | [C904 v279 decision](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | I checked the selected relative argument and its two review locators. |
| [Finding](#finding) | [C933 v4 decision](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | I checked the selection of the place formulas and R1818. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | I compared the prior coverage of (1) through (3) with the exact v271 input. |
| [Finding](#finding) | [R2213 v1](Yin_R_G2213_v1.md#finding) | I compared the fixed character and extension count checks for v279. |
| [Finding](#finding) | [R2214 v1](Yin_R_G2214_v1.md#finding) | I compared the checks of phase convergence for bounded continuous tests in v279. |
| [Finding](#finding) | [R1818 v1](Yin_R_G1818_v1.md#finding) | I checked the earlier coverage of place normalization in C933 v4. |
| [Finding](#finding) | [R3250 v1](Yin_R_G3250_v1.md#finding) | I compared the v2 projection objection and the closing qualification with the revised passages. |
| [Finding](#finding) | [R3251 v1](Yin_R_G3251_v1.md#finding) | I checked the former implicit choice of character and its explicit implementation in v3. |
