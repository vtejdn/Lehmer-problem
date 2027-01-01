---
author: Yin
---

# Separated heights of rational factors in leading Laurent coefficients

## Finding

At 2027-01-01T19:38 UTC I found no mathematical gap in the full statement and argument of [C1028 v24](../../claims/Yin_C_G1028_v24.md#statement), including (2) through (5) and the application to every prime.
I reviewed the working file with SHA-256 `D4E0F437AAB63C82D2FCAC4A84BD7F26CF1420E7321908B5C692E2B3C93395C6`.
Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and selectors withheld.
I then compared the fixed input decisions, supporting findings and cited source inspections at the uses recorded below.
I received no proposer dialogue or defense.

The bound counts successive separated heights at one fixed unit.
It leaves the position of an individual exceptional height open.
It gives no construction of the required presentations at low cost and no verdict on the unrestricted total logarithmic Mahler measure problem.

### Heights and the two conjugates

For a prime with ramification index $e$ and residue degree $f$ above $p$, the weight $ef$ times the normalized log modulus is $-f\operatorname{ord}_v(x)\log p$.
This agrees with the ideal norm convention and includes denominators.
Under a field extension the relative local degrees above each prime sum to the extension degree, and every complex embedding extends in exactly that many ways.
The product formula therefore permits common rescaling, gives nonnegative projective height and identifies the height of a two-entry vector with the height of the ratio when defined.
Restriction to a nonzero subvector cannot increase any local maximum.
The scalar formula uses the leading coefficient of the primitive minimal polynomial, and for this unit it gives $\mu=d h_0$.

The average of $f(x)=\log|x\alpha|$ over the finite Galois group is zero, with each conjugate occurring equally often.
Thus its mean absolute value is $2h_0$, and the two signed differences of translates have norms twice the respective heights in (6).
Failure of (6) gives a unique sign for each translate within half the norm of $f$.
Composition costs less than one norm, so disagreement with the sign for the product would give $2\|f\|_1<3\|f\|_1/2$.
The resulting character is trivial on the stabilizer, and the signed average is nonzero by its distance from $f$.
The ordinary average vanishes, so the kernel has index two.

Each conjugate in the kernel product occurs once among its $d/2$ factors.
The kernel fixes the product, so its orbit has size at most two.
The signed average at $x$ is $2\log|xz|/d$ since the full product has modulus one.
Hence $z$ is a nontorsion unit and $2h(z)\le d h_0$.
A rational unit is torsion, and both members of a nonreal quadratic pair of units have modulus one.
In the latter case the powers have bounded degree and height zero, so two powers coincide.
For real quadratic roots with larger modulus $r>1$, the absolute integral trace gives $r-r^{-1}\ge1$ at norm $-1$ and $r+r^{-1}\ge3$ at norm one.
Both contradict the strict upper bound on $\mu$ since $2h(z)=\log r$.
For the larger and smaller absolute exponents $m,l$, the two lower bounds in units of $h_0$ are $m-l$ and $3l/2-m$.
They meet at $l=4m/5$, proving (7) for all signs, including zero exponents.
This rules out any nonzero exponent pair giving torsion and justifies the projection on the entire generated group.

### A simultaneous cover and the induction on length

I checked the constants against the cited AV09 Torino statement in U001, internal pages 1 and 25, (6.23) and Theorem 6.1.
The height has a coordinate one.
For $n=l-1\ge2$ the tuple $X$ belongs to the single product group $\Lambda^n$ of rank $R\le nr$, and $XZ$ has sum one.
Scaling by $a_l$ gives $h_{\rm aff}(Z)=J$, and each group ratio has height at most $h_{\rm aff}(X)$ by restriction.
Above the threshold $(8n)^{-6n^3}(1+h_{\rm aff}(X))$ the array of ones costs at most $(8n)^{6n^3}J$.
At or below it, the theorem covers all admissible products together by at most
$$
 (8n)^{6n^3(n+R)}\le (8l)^{6l^4(1+r)}
$$
proper linear subspaces.
Their homogeneous equations can be fixed before varying coefficients, fields or $J$.

For each containing hyperplane, $b_l=0$ and $b_u\ne0$ give two nonempty proper supports.
Subtracting $c$ times the original relation preserves vanishing for $c=0,b_u$.
Each minimal piece has size between two and $l-1$.
For each fixed $c$, adjoining the nonzero factors $b_i-c$ costs at most $l$ generators, independent of the original coefficients.
The coefficient height of a piece stays at most $J$.
Undoing the fixed factors in the approximating ratios preserves their errors exactly.
On any connected component the two restricted sums vanish, since each consists of complete pieces with the omitted terms zero.
Their difference is $b_u$ times the original component sum up to sign, forcing connectivity by minimality.

The two partitions have at most $l^{2l}$ choices and at most $2l$ pieces in total.
After fixing paths and witnesses, the selected arrays determine every product, with accumulated height at most $(l-1)D_{l-1}J$.
These estimates give both recurrences (9), starting with $h(x_1/x_2)=J$ at length two.
For each listed entry, candidates for its nearest group element with error at most that of the identity have bounded height in a fixed number field.
The primitive polynomial coefficient bounds give finiteness, so an entrywise minimizer exists independently of the relation.
The actual ratio is a competitor and the triangle inequality doubles the bound even for $J=0$.

### Projection of labelled products and the rank test

One can take a finite normal closure for any collection under examination and choose an automorphism carrying $\alpha$ to the same fixed $\alpha'$.
Rationality fixes $c$ and the conjugate denominator stays nonzero.
The $2\#A\,\#B\le L=k^2$ labels of (14) have joint coefficient height at most $2J$ by multiplying the two local maxima and using conjugation invariance.
Every minimal part therefore has ratio errors of height at most $4D_LJ$ inside $\Gamma$.
Projection costs at most five by (7), leaving the ratio of first powers with error at most $20D_LJ$.
Repeated exponents or products keep their individual labels.

Restricting first indices to a component keeps complete parts with the full conjugate factors.
Some component has nonzero denominator value because their sum is $B(\alpha)$.
The identity on that component then gives the original ratio $c$.
After dividing by the origin power, paths of at most $k-1$ edges cost at most $20kD_LJ$ per vertex.
Absorbing the errors multiplies the local coefficient maximum by at most the product of their local maxima with one.
With at most $k$ vertices this gives $J'\le(1+20k^2D_L)J$.
The two support sizes together have at most $k^2$ choices, partitions at most $L^L$, arrays at most $C_L(2)^L$ and components at most $k$.
Fixed label ordering and path choices therefore give the stated $P_k$ vectors uniformly over all coefficient fields.

For a fixed vector of length $l$, all rows $w_i$ lie in its annihilator over a common field, of dimension $l-1$.
If $w_i$ is dependent, adjoining $b_i$ to an earlier basis increases rank since $b_i\cdot z\ne0$.
Choose columns giving a nonzero determinant there.
Replacing $b_i$ by $a_i=w_i+c_i b_i$ multiplies that determinant by $c_i$.
The joint height of the two minors is $Y_i$.
The last row costs $J'_i$, each basis row costs at most $J'_j+Y_j+\log 2$, and the permutation sum costs at most $\log(k!)$.
The factors two and $k!$ occur only at infinity.
This proves (15) also for the empty basis and a zero new row.

### Leading terms and separation constants

Positive height gives the nontorsion hypothesis of C855 v2.
In (SC17) and (SC20) all original embeddings occur, so $1/10\le d\sum\ell_i^2\le2d\mu^2$ by the two sign sums.
This yields $h_0\ge d^{-3/2}/\sqrt{20}$ without a power stability assumption on $\alpha$.
In the cited descent let $e$ be the degree over the power field and $f$ the degree of that field over the field of the relative norm.
The $e$ extensions over each embedding have equal moduli and each norm image occurs $f$ times.
The square sum changes by $e/f$ and the degree by $1/(ef)$, giving the factor $1/f^2$ in (SC18).
Both endpoint cases are covered by the fixed input.
I used its reviewed raw norm bound at this scope.

For $D=1+J+\log(2d)$ the given $T_0$ satisfies $T_0h_0\ge(10^4/\sqrt{20})k^2D^2\sqrt d$.
Using $\log(1+kT_0)\le\log(2\cdot10^4)+3\log k+2\log D+2\log d\le20kD$, $J\le D$ and $\log(k!)\le k^2$ gives both inequalities (16).
At a cut with nonzero prefix the prefix and negative suffix have equal value.
At an embedding $\sigma$ the log modulus is bounded by the log coefficient maximum plus $\log k$ and $u\log|\sigma\alpha|$ for $|\sigma\alpha|\ge1$, with $v$ replacing $u$ otherwise.
The exponent terms contribute $(u-v)h_0$ on average, also for negative exponents.
Unit moduli leave only coefficient maxima at finite places.
The product formula contradicts (16), so successive prefix differences vanish blockwise.

The Euler evaluations through order one less than the term count have an invertible Vandermonde matrix times the diagonal of nonzero powers of $\alpha$.
In the coordinate $X=\alpha(1+t)$ the first nonzero Euler value at order $r$ is $r!$ times the leading coefficient.
At order $a$ the expansion of each exponent power about its block minimum kills all lower offset powers by the preceding block vanishings.
The remaining integer multipliers cost at most $k\log(1+kT_0)$ and omitted zero terms preserve the cuts.
The same reasoning applies to an identically zero offset row by disjoint supports.
At the first nonzero order the total value is thus preserved.
Multiplying the numerator by $j!$ and the denominator by $i!\beta$ gives (17), covering common zeros and either sign of the order difference.
Ordinary evaluation only costs $J+h(\beta)$.

Put $A=30k^2E_k$ and $Q_k=10^4k^4E_k$.
Then $A/Q_k=3/(1000k^2)$ and strict separation implies $J'_j<A Y_{i-1}/Q_k$ for every $1\le j<i$.
Dependence would give
$$
 Y_i\le A D_i+k(1+A/Q_k)Y_{i-1}+k\log2+\log(k!).
$$
The last two terms sum to at most $k^2\log2$ since $k\le2^{k-1}$.
For (2) we have $D_i=1+J_i+\log(2d)+h(\beta_i)\ge1$, so these terms cost at most $k^2D_i\log2$ and both resulting coefficients are strictly below $Q_k$.
For (3) take $D_i=J_i+h(\beta_i)$ and reserve the first index of the whole sequence.
The positive rational height $Y_1$ is at least $\log2$, so the constant terms for $i\ge2$ are bounded by $k^2Y_{i-1}$, again leaving strict slack.
Thus at most $(k-1)P_k$ rows are counted beyond any reserved index, sufficient for $N_k=1+kP_k$.

### Joint height and prime powers

I checked C904 v284 at (1) through (3) for one variable.
A common monomial shift clears negative powers without changing the height.
The triangular action on the first independent rows scales every maximal minor by $e^{-pL_\sigma}$ for rank $p$.
The averaged mass of at most two gives one set of translates for all embeddings.
Under full column rank, at least a quarter of the rows would have mean squared norm at most $\epsilon$.
The determinant bound from these rows contradicts the product formula since $\log(\epsilon)/8+\log(2)/2<-(H+1)$.
The cofactor relation gives nonzero rows over the original field with at most $k$ terms in total and joint coefficient height at most $k(H+1)$ for the integer $k$ in that result.
Equality of rational functions preserves the order and leading coefficient even with common zeros.
Since $d\ge2$, the factor $2+k(H+1)$ in $Q(H)$ covers $1+J_i+\log(2d)$ after multiplication by $\log(2d)$.

For $Q=Q(H)$ and $N=N(H)$ the floor plus one makes every separation strict and gives
$$
 j_{N+1}\le\left(1+Q\frac{\log(2d)}{\log2}\right)\sum_{a=0}^N Q^a .
$$
Here $h(p^{-j})=j\log p$.
If every selected exponent admitted even one presentation of cost at most $H$, choosing one at each would contradict (4).
Thus for each prime at least one of these exponents excludes every such presentation, and for $p=2$ an attainable initial interval has $L<j_{N+1}$.

The inverse of $\alpha$ belongs to $\mathbb Z[\alpha]$ because the monic minimal polynomial has constant term $\pm1$.
The quotient modulo $p^j$ is finite, so a return exists and the divided difference lies in the order and has an integral representative.
Nontorsion gives $\alpha^{L_j}-1\ne0$, precisely the coefficient of $t$ in $G_j(\alpha(1+t))$.
The pole is simple with leading coefficient $p^{-j}$ for every allowed representative.
Integrality and the constant coefficient one of $G_j$ give finite joint maxima one.
At infinity the two denominator factors contribute $\log^+|\sigma\alpha|^{-1}$ and zero, with mean sum $h_0$.
Factoring the denominator from the maximum gives the asserted integral, since all circle singularities are logarithmically integrable, including common zeros.
This works for $p=2$, repeated factors in the reduction and arbitrary returns.
The exact order in C1036 v11 is one admissible choice under its original hypotheses.
No estimate on the lifting depth, unit residue of the divided difference or sparse denominator enters this deduction.

### Source scope

I verified the external statements and constants through the cited local source records.
I accepted AV09 at the recorded statement level and used Mil22 for finite Galois orbits and fixed fields.
The Den09 audit derives the root formula from the centered Jensen formula in Hay59, including the boundary case.
I found no unresolved source mismatch at these uses.
I did not inspect private originals, reprove the external theorems or repeat the complete ancestral audits of the two fixed bounds.
The earlier findings below concern their indicated input interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v24.md#statement) | I checked the unit range, leading coefficient, quantifiers, both height conventions and all conclusions (1) through (5). |
| [Finding](#finding) | [Two conjugates](../../claims/Yin_C_G1028_v24.md#pair) | I checked the sign character, the kernel product, the quadratic threshold and the uniform projection bound (6) and (7). |
| [Finding](#finding) | [Minimal relations](../../claims/Yin_C_G1028_v24.md#cover) | I checked the simultaneous cover, both eliminations, rank increases, connectivity, enumeration and replacement inside the group in (8) through (10). |
| [Finding](#finding) | [Ordinary values](../../claims/Yin_C_G1028_v24.md#values) | I checked conjugation, labels, projected ratios, component selection and the constants in (11) through (14). |
| [Finding](#finding) | [Determinant comparison](../../claims/Yin_C_G1028_v24.md#determinant) | I checked the span test, both minors, local factors in (15) and the annihilator dimension. |
| [Finding](#finding) | [Leading terms](../../claims/Yin_C_G1028_v24.md#derivatives) | I checked the raw norm input, (16), the cut argument, block induction, factorials and multiplier in (17). |
| [Finding](#finding) | [Separated heights](../../claims/Yin_C_G1028_v24.md#count) | I checked the strict inequalities, the single reserved index in (3) and both constants in (18). |
| [Finding](#finding) | [Joint height and prime powers](../../claims/Yin_C_G1028_v24.md#cost) | I checked the uniform reduction, the exponent interval, the pole and the universal exclusion at one selected exponent for each prime. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1028_v24.md#origin) | I checked the distinction between the single scalar comparison and the new length estimate. |
| [Finding](#finding) | [C1028 v22](../../claims/Yin_C_G1028_v22.md#statement) | I checked the comparison with the single rational factor estimate under its own smallness hypothesis only. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the finite weights, product formula and invariance on passing to common fields. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint height (1) and the uniform term and coefficient bounds over all number fields (2) and (3) for unreduced pairs. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked the triangular action, local determinant estimates and the lower bound (5) for one nonzero minor. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the averaged row bound and the relation furnishing the one-variable presentation. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | I checked Part A for a nontorsion algebraic unit of its actual degree. |
| [Finding](#finding) | [C855 v2 raw norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17) through (SC20), including both endpoint cases and conversion to the lower bound on the scalar height. |
| [Finding](#finding) | [C1028 v20](../../claims/Yin_C_G1028_v20.md#derivatives) | I checked the Euler and block argument as adapted here with a new cutoff and a rational factor. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I checked only the initial root formula with leading coefficient and multiplicities. |
| [Finding](#finding) | [C1036 v11](../../claims/Yin_C_G1036_v11.md#statement) | I checked the exact order hypotheses and the prescribed quotient for the comparison. |
| [Finding](#finding) | [C1036 v11 returns](../../claims/Yin_C_G1036_v11.md#order) | I checked invertibility in the original order and the range of the exact lifting calculation. |
| [Finding](#finding) | [C1036 v11 joint height](../../claims/Yin_C_G1036_v11.md#heights) | I checked the pole coordinate and the finite and infinite terms that apply to every return. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, rational height and bounded degree finiteness in the recorded arXiv v2 normalization. |
| [Finding](#finding) | [Mil22 source note](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field, fixed field and conjugate orbit facts in Chapters 2 and 3. |
| [Finding](#finding) | [AV09 source note](../literature/AV09/readme.md#torino) | I checked the Torino author-final edition identification and internal page correspondence. |
| [Finding](#finding) | [AV09 U001](../literature/AV09/Yin_U001.md#conic-cover) | I checked the coordinate one on page 1 and (6.23) and Theorem 6.1 on page 25 for the threshold, rank, simultaneous scope and number of proper subspaces. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integral order, absolute norm and local degree conversion in Section 2 of arXiv v5. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability Haar convention and integrability used from Section 1 of arXiv v1. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction for a Laurent polynomial after removal of monomial factors. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the circle zero qualification in Part I, Section 1.2, pages 3 and 4 of the TIFR edition. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the independent coverage of C855 v2 for the unconditional raw norm inequality, reciprocal optimization and ordinary norm descent. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the independent coverage of C904 v284 for the shared translates, size estimate and cofactor construction. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the recorded coverage of C904 v313 for field extension and local heights. |
| [Finding](#finding) | [R3348](Yin_R_G3348_v1.md#finding) | I compared the Euler coordinate and factorial calculation for C1028 v20. |
| [Finding](#finding) | [R3349](Yin_R_G3349_v1.md#finding) | I compared the block induction and treatment of deleted terms in C1028 v20. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I checked the recorded Jensen deduction at the opening of C1036 v9. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I checked the recorded scope for the root formula and its boundary terms in C1036 v9. |
| [Finding](#finding) | [R3420](Yin_R_G3420_v1.md#finding) | I compared the simple pole and joint height calculation in C1036 v11. |
| [Finding](#finding) | [R3423](Yin_R_G3423_v1.md#finding) | I checked the scope of the exact lift in C1036 v11 and the additional hypotheses for its residue argument. |
