---
author: Yin
---

# Independent review of the cost of a finite trace interval

## Finding

At 2026-12-30T21:33 UTC I found no mathematical gap in the implication (5) or the accompanying estimates of [C992 v31](../../claims/Yin_C_G0992_v31.md#statement) at the scopes specified below.
I reviewed the entire working file with SHA-256 `A5633AD60DC5C47EC7F6078E272D9599709747F1C9041027DCC55A9D118A7032`, including (1)–(29), the example and the limits.
I acted as an isolated Codex reviewer for Sheng Yin and took no part in developing the proof.
The assignment identified the fixed input, the research objective, earlier adoption metadata and the points to test.
I formed my initial findings from the candidate and the cited mathematical passages with assessment sections excluded.
I then checked the relevant fixed decisions, review evidence and local source inspections.
I used no development dialogue, author defense, private profile or memory file.

### The interval and its terminal correction

Reciprocity gives the factors $1-\alpha X$, and multiplication of each finite geometric series by its factor leaves $1-\alpha^T X^T$.
This proves (6) with the indicated sign and gives $R_T=(R-PE^0)/X^T$ in $\mathbb Z[X]$.
At a root $x$ only the index $x^{-1}$ survives in the two products with $P$.
Hence $N(x)=(x^{-T}-1)(-xP'(x))$ and the residue of $F^\sigma(z)/z$ is $-1/a$ at every such root.
Irreducibility and positive measure exclude torsion, and the full support condition persists under all embeddings because they permute the grid.
The unit constant term of $PG$ gives integral coefficients through index $T-1$, including for $T=1$.

At a prime above $p$, the positive part of the denominator valuation of $N/a$ equals the ramification index times $\operatorname{ord}_p(a/c)$.
Adding $-PJ$ leaves the maximum with one unchanged, and the finite Gauss norm of $PG$ is one.
Summing gives $\log(a/c)$ for arbitrary composite $a$ as well.
The coefficients of $N/P$ test equality of the shifted and original traces, and the unit end coefficients allow the recurrence to run backwards.
The nonzero integer resultant with $N/c$ gives the lower bound in (3) since the product of the root moduli is one and $\prod_x |1-x^T|\le 2^d e^{T\mu}$.
In (8) the quantity called $E(P)$ in C933 v233 is exactly $\Delta$ here.
The integer discriminant gives $\Delta\le\log d$, so the stated lower bound on $\mu$ and divergence in (3) follow for the indicated sizes.

The terminal numerator is integral precisely when $N-W$ belongs to $a\mathcal O_K[X]$.
Evaluation at $x$ and at a grid point gives the two survival tests, and $W=N$ removes the entire original orbit.
In the quadratic example I obtain $R_T=18-7X$, $J=-2X^2$ and $N-W=15-3X$, which vanishes at neither root.
The displayed numerator and both grid evaluations agree.

In the circle estimate of C992 v14 the centering parameter is $d/2$ and the scale is $1/a$.
This gives a bounded cost for $R/(aP)$ and hence the two directions of the first comparison in (9).
For the second comparison $X^T$ has unit boundary modulus and $I(1/G)=I(G)\le\log 2$.
The pole-count consequence following (9) retains the preceding hypothesis that $Y_W$ is integral.
Then the finite maxima are one, and surviving pairs ensure $Y_W\ne0$.
With at least $d^\eta$ such pairs, both alternatives of C904 v310 (2) fail at height $o(\log\log d)$.
For a general correction the finite contribution would still have to be bounded.

### A relation using only the integral prefix

Under the contradiction hypothesis the analytic normalization uses the archimedean mean $H=\mu+I(F)$ alone.
The linear factor Poisson formula gives equality for denominator roots on or outside the circle and majorizes interior numerator factors.
It justifies both the two bounded normalized series and the later use on rational functions after removal of disk poles.
Parseval on concentric circles gives mass at most two.

There are $\lfloor(\log d)/(4\log L)\rfloor-1$ available intervals eventually.
Their reciprocal count is $O((\log d)^{-\delta/2})=o(\epsilon)$ for fixed $\delta$, since $\epsilon^{-1}=(\log d)^{o(1)}$.
In the box construction at threshold $\epsilon/2$, a new generator differs from a point in $[0,b)$ by a combination of at most $D_0$ earlier generators with coefficients bounded by $C_0$.
Iteration gives the stated diameter bound, and $D_0^2\log(2D_0)=o(\log L)$ controls both the size and diameter factors.
Translating both sets together puts the least shift at zero.
For $j<m_0$ the omitted nonnegative indices in $j-S$ then lie in the chosen interval, so their mass fits in the remaining $\epsilon/2$.

Since $m_0\le d^{1/4}<T$ eventually, every shifted entry used in a determinant is integral.
Selection in increasing order puts each discarded row in the span of earlier retained rows.
Division by the analytic normalizer therefore acts on the retained rows by a triangular matrix with diagonal $e^{-h_\sigma}$ for every column choice.
If $p=2s$, the nonzero integral determinant gives the mean lower bound $-pH$ after division.
At least $p/4$ retained rows have mean square at most $\epsilon$ and every row has mean square at most two.
Hadamard and concavity give the strict upper bound $p\log(\epsilon)/8+p\log(2)/2<-pH$.

The distinct initial indices of the shifted $B$ columns force their independence.
The signed minor relation consequently has $V\ne0$, even if $U$ is initially zero.
The column norm bound at infinity and integrality at the finite primes give joint projective height at most $pH$.
Since $B(0)=1$, removing the order $q$ of $V$ removes only zeros from $U$ below $q$.
The loss $q\le\max S\le bL^{o(1)}$ leaves $m_1\ge bL/2$, and the scalar normalization preserves height.
No step uses integrality of a coefficient at index $T$.

### Simultaneous descent and the common pole

Passing to a finite normal closure containing the denominator roots preserves the averages and the finite weights.
The two coefficient lists occupy separate coordinates of one vector.
Projection of its conjugate span onto the pivot columns is bijective, so the rows with prescribed unit pivot vectors are fixed by the Galois group.
The joint minors have projective height at most $r h_{\rm c}(U,V)+\log(r!)$.
After clearing each rational row to a primitive integer row, the largest absolute entry is bounded by the exponential of this quantity, including the clearing scalar in the pivot position.
The constant coefficient $V(0)=1$ makes every local row maximum at least one.
Thus the same height bound works for each cofactor and the determinant individually, including the empty cofactor when $r=1$.
The quotient and product inequalities for scalar heights give (12) after summing over at most $k^2$ entries.
Conjugating this one invertible change of basis fixes its integer output.

For (13) each earlier neighbor contributes once to the diagonal product of the triangular transformation of the original Vandermonde rows.
Expansion of the divided difference series gives $\binom{\ell}{h}$ terms for $\ell\ge h$.
Ordering by modulus bounds the row by $n^{h+1/2}\max(1,|z|)^{n-1}$.
The leading factor $|c_1|^{n-1}$ and the sum of the earlier neighbor counts give exactly (13), including the singleton case.
There is no maximum valency restriction.

Removing repetitions from $\Phi$ decreases or preserves its all-place measure by additivity and nonnegativity.
For monic $Q_1$ each finite root difference costs at most the product of the two maxima with one.
The product formula therefore bounds the mean negative half log discriminant by the finite contribution to $(n-1)\mathcal M(Q_1)$.
Using one closest edge or the empty graph gives mean separation loss at most $bL^{o(1)}$, also valid for $n\le1$ by definition.
Right multiplication by each $\tau_j$ permutes the embeddings.
The nonnegative sum in the candidate hence supplies a single $\sigma$ controlling separation, all the costs of $F_j$, all coefficient maxima and all the change of basis entries.
This selection costs no factor depending on the field degree.

The Blaschke product removes the interior poles of every error and preserves the boundary modulus.
Dividing by $z^{m_1}$ gives (14), with integrable boundary logarithms for the nonzero functions.
The selected separation satisfies $\log(1/s_\sigma)\le bL^{o(1)}$, so $4\eta<s_\sigma$ eventually.
Excluding radii for at most $d+rD$ points leaves a circle in the specified interval.
Its disk avoids zero and fits inside $|z|\le e^{-3g/4}$ since $\eta=o(g)$.
The depth hypothesis gives $\log(1/g)/\log L\le(\log d)^{-\delta/2}$.

At depth at least $g/2$ the numbers of relevant $P$ and $V_j$ roots are bounded by $2\mu/g$ and $2m(V_j)/g$ respectively.
Each is $L^{o(1)}$, even counting multiplicities, and $\log(2/\eta')=bL^{1/4}+O(\log d)$.
For shallower interior poles (15) costs $O(\mu/g)$ in total, and the remaining denominator factors cost $O(D\log(2/g))$.
These losses are at most $bL^{1/4+o(1)}$, whereas $m_1g\ge bL^{1-o(1)}/2$.
Thus (16) leaves sufficient room for integration even after comparison with $1/a$.
All the enclosed original residues after division by $z$ have the same sign, so every ratio must have an actual pole within the disk.
Its diameter is smaller than the separation of distinct roots of the whole product.
This forces a common $\gamma$, including when some denominator roots repeat, and excludes $U=0$.

### Finite estimates for the rational factor

Vanishing through any fixed list of derivative orders is linear on either component of the joint rows.
The invertible change preserves both minima in (17), and the row minimizing the denominator order has strictly smaller numerator order.
The Vandermonde matrix on occupied exponents gives $j_0<k$ since $\gamma\ne0$.
Separability and rationality transfer the order $j_0+1$ to every root of $Q$ in every $C_i$, and the inverse change transfers it to every $V_j$.
A nonzero $C_i$ exists, and primitivity of $Q$ gives an integral quotient.
The interior root and the nonzero integral constant term give strict positivity in (18).

The divided derivative $Z$ is integral, with no common root with $Q$ by irreducibility.
Its length costs at most an additional $j_0\log(2D)$ in logarithms.
The factor $q_*^{\deg Z}$ in (19) accounts for a possibly nonmonic $Q$.
At each finite prime, the polynomial truncation $T_j$ is integral because $m_1\le T$.
Removing the initial zero coefficients in $T_jV_j-U_j$ gives the asserted Gauss bound on $D_j$.
At a root with $|\beta|_v<1$, the divided derivative of $T_jV_j$ vanishes and integral binomial coefficients leave the power $m_1-j_0$ in (20).
The logarithms of the maxima defining $C_v^*$ sum after normalization to at most $L^{o(1)}$ by (11)–(12) and permutation of finite places.

The finite Gauss norm of the primitive $Q$ is one.
The large-root factors therefore cancel $|q_*|_v^{\deg Z}$, and the small-root product is $|Q(0)|_v$.
The product formula gives the sign in the upper bound for $(m_1-j_0)\log|Q(0)|$.
Dividing by at least $bL/3$ forces $|Q(0)|=1$ by discreteness.

### Matching, circle estimates and uniformity

The shallow depths sum to at most $2\rho$.
Each match has $t'_x\ge(1-\rho)s_\beta$ and both moduli eventually exceed $1/2$, giving the factor $1+4\rho$ on logarithmic depths.
For an unmatched $\beta$ each eligible $x$ was taken at distance no greater than $|\beta-x|$, including ties.
A zero distance would contradict distinctness of the roots of $Q$.
The matched endpoint determines $x$ uniquely, and the two types of endpoints distinguish their roles, so the resulting graph is simple.

After removal of an initial monomial from $C_i$, its sector estimate applies to every root of $Q$.
For (22) the directions differ by $O(t'_x)$ and $t'_x\ge\rho/(2D)$.
Summing $O(Dt'_x+k)$ over the possible $x$ gives the edge count in (24).
All edge lengths are less than one, and (13) with the integer discriminant bounds the sum of their logarithmic losses.
Selecting a closest $x$ when it sets the radius uses at most one such edge per unmatched root, so (25) follows even for overlapping disks.

At depth scale $h$, each angular strip of width $h$ has $O(Dh+k)$ roots and kernel bound $O(1/(h(1+m^2)))$ at strip index $m$.
Summing first over strips and then over the dyadic scales from $\rho/D$ proves (26).
On each circle the kernel is bounded by a constant times the central kernel.
In (15) the far terms cost at most a constant times $\rho^{-2}t'_xP_\beta(\zeta_x)$ each, by the two distance comparisons in the candidate.
Their sum costs $bL^{3/20+o(1)}$ using (26).
Each near term uses a distinct edge and costs at most $\log(6/|\beta-\beta'|)$, proving (27).

At each unmatched center the analytic product $F_jV_j$ vanishes through order $j_0$.
Cauchy's formula costs $r_\beta^{-j_0}$ and the same row of the basis change combines the derivatives at every center.
The positive Poisson integrals sum using (26) and (14), and multiplying (25) by $j_0<k$ preserves its exponent.
The omitted roots in (19) cost at most $(\deg Z)m(Q)+n_Q\log\ell(Z)$ including the leading factor.
Thus (28) gives $\sum_{\mathcal U}s_\beta\le L^{-17/20+o(1)}$, which also bounds the logarithmic depths up to a factor of two eventually.

By (21) the interior logarithmic depths give the entire measure of $Q$.
Its degree is at most $bL^{o(1)}<\sqrt d$ since $bL\le d^{1/4}$, and (8) gives $L^{-1/20}=o(\mu/\log d)$.
The upper bound $\mu+O(L^{-1/20})$ contradicts (4) since $e^{1/\log d}-1\ge1/\log d$.
Negating the simultaneous constants in (5) permits the three choices $1/j,1/j,j$ for the lower bound constant, measure cutoff and degree cutoff.
The resulting sequence has $H=o(\log\log d)$ by (9), with the size constants and $\delta$ fixed throughout.
This proves $\min\{H_E,I(F)\}\ge c_*\log\log d$ under the stated selection, size and depth hypotheses.
I found no scale conflict or loss of uniformity in the lift or the field.

### Salem inputs and scope

For a Salem polynomial $g=\mu$, so (8) implies the depth condition for every fixed allowed $\delta$.
The monic recurrence of the $k_0$ bases propagates membership in $a\mathcal O_K$ from the first $k_0$ corrections, allowing zero weights and the empty set.
A unit weight of one at a single root fails already at index zero.
The frequency $1-k_0/d$ follows by transitivity since distinct bases cannot both map to $\lambda$ under one embedding.
For these embeddings the annihilating product has measure zero and all its coefficients enter the convolution at index $T-1$ because $k_0<T$.
The exterior term loses at most $(1+k_0)\mu+k_0\log(1/\mu)$ from $T\mu$ in its logarithmic lower bound.
This loss and $\log d+k_0\log 2$ are $o(T\mu)$ under (8) and the size hypothesis in (29).
The coefficient estimate at the actual degree costs at most the stated binomial factor, whose logarithm is $o(T\mu)$ by the displayed substitution for $v$ and is zero for $k_0=0$.
Finally $\log a=o(T\mu)$ and $k_0/d\to0$, so averaging gives $H_E\ge(1-o(1))T\mu$ in (29) without (4).
The same algebraic weights are transported by each embedding across the whole interval.

The final upper estimate follows by integrating $\log^+ u\le\frac12\log(1+u^2)$ for $u=|E^\sigma|/a$, applying concavity and Parseval, and adding $I(1/G)$.
I used the cited local source inspections at their stated depths, including the centered Jensen formula with boundary zeros and the leading coefficient in total measure.
I checked the project inputs at their used interfaces and did not repeat the original source proofs or the entire earlier project proof chain.
I found no unsupported source use at these interfaces.
The conclusion concerns the finite interval, the selected records with a sufficiently deep root and the indicated Salem corrections.
It gives no small integral quotient on the remaining records and supplies no completion finding for Lehmer's problem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0992_v31.md#origin) | I checked the scope of the introductory comparison with periodic lifts. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v31.md#statement) | I checked the normalizations, full ideal, grid support, strict selection, depth and all uniform quantifiers in (1)–(5). |
| [Finding](#finding) | [Terminal correction](../../claims/Yin_C_G0992_v31.md#tail) | I checked (6)–(9), the prime case, both pole tests, the quadratic example and the integral height condition. |
| [Finding](#finding) | [Interval](../../claims/Yin_C_G0992_v31.md#scales) | I checked the Poisson estimate, mass, box growth, translation and cutoff in (10). |
| [Finding](#finding) | [Sparse relation](../../claims/Yin_C_G0992_v31.md#rows) | I checked retained ranks, both determinant bounds and the precision and height after normalization in (11). |
| [Finding](#finding) | [Rational basis](../../claims/Yin_C_G0992_v31.md#descent) | I checked simultaneous pivots, clearing scalars, invertibility and all local height estimates in (12). |
| [Finding](#finding) | [Graph determinant](../../claims/Yin_C_G0992_v31.md#graph) | I checked the divided difference rows, discriminant factor and arbitrary simple graph in (13). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0992_v31.md#separation) | I checked the squarefree product, finite discriminant sign and one common embedding for the full basis. |
| [Finding](#finding) | [Common pole](../../claims/Yin_C_G0992_v31.md#contour) | I checked (14)–(16), both depth ranges, actual poles, equal residues and coincidence at one root. |
| [Finding](#finding) | [Rational factor](../../claims/Yin_C_G0992_v31.md#finite) | I checked (17)–(21), transfer of orders, the divided derivative and both bounds for the integer resultant. |
| [Finding](#finding) | [Matching](../../claims/Yin_C_G0992_v31.md#matching) | I checked the depth cutoff, ties, injectivity, the sector count and the edge sum in (22)–(24). |
| [Finding](#finding) | [Circles](../../claims/Yin_C_G0992_v31.md#circles) | I checked the radii, uniform kernel sum and near and far losses in (25)–(27). |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0992_v31.md#measure) | I checked (28), the omitted roots, the comparison at smaller degree and the quantifiers giving (5). |
| [Finding](#finding) | [Salem comparison](../../claims/Yin_C_G0992_v31.md#salem) | I checked the recurrence, embedding frequency, convolution and binomial loss in (29), including the empty correction. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0992_v31.md#limits) | I checked the Parseval bound and the stated restrictions on the conclusions. |
| [Finding](#finding) | [C992 v25 trace](../../claims/Yin_C_G0992_v25.md#trace) | I used the geometric expansion and compared the sign and range of the periodic identity. |
| [Finding](#finding) | [C992 v27 statement](../../claims/Yin_C_G0992_v27.md#statement) | I checked the least period and multiplicity hypotheses solely for the introductory comparison. |
| [Finding](#finding) | [C992 v19 statement](../../claims/Yin_C_G0992_v19.md#statement) | I checked the meaning of full support at each inverse grid point independently of the period hypothesis. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked local normalization, field extension, the product formula, Gauss multiplication and nonnegativity. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima over all integer competitors, reciprocity and degree preservation by the norm argument. |
| [Finding](#finding) | [C904 v310 statement](../../claims/Yin_C_G0904_v310.md#statement) | I checked (1) and the two alternatives of (2) for actual surviving pairs in the integral presentation. |
| [Finding](#finding) | [C933 v233 statement](../../claims/Yin_C_G0933_v233.md#statement) | I applied (1) for irreducible units with small positive total measure to obtain (8). |
| [Finding](#finding) | [C992 v14 circle](../../claims/Yin_C_G0992_v14.md#circle) | I checked the logarithmic derivative estimate at scale $1/a$ for a reciprocal polynomial of degree $d$. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I checked the distinction between joint torus height and projective coefficient height. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked analytic division and its action on retained minors restricted to the integral prefix. |
| [Finding](#finding) | [C904 v317 poisson](../../claims/Yin_C_G0904_v317.md#poisson) | I checked (9) for a single linear factor, including equality at boundary and exterior zeros. |
| [Finding](#finding) | [C147 v203 shifts](../../claims/Yin_C_G0147_v203.md#shifts) | I checked (2) at half the threshold and the generator construction used to bound the diameter. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5)–(6) on a single joint coefficient vector with two sets of positions. |
| [Finding](#finding) | [C917 v234 graph](../../claims/Yin_C_G0917_v234.md#graph) | I compared the transformation of original rows and the generating series with the simple-node case. |
| [Finding](#finding) | [C917 v244 circles](../../claims/Yin_C_G0917_v244.md#circles) | I checked the excluded-radius method and the separate depth estimates at the changed scale. |
| [Finding](#finding) | [C917 v244 residues](../../claims/Yin_C_G0917_v244.md#residues) | I checked the use of division by the integration variable before summing enclosed residues. |
| [Finding](#finding) | [C879 v1 angular count](../../claims/Yin_C_G0879_v1.md#angular-count) | I checked the sector estimate with multiplicity and endpoints on a sparse multiple of $Q$. |
| [Finding](#finding) | [C904 v331 statement](../../claims/Yin_C_G0904_v331.md#statement) | I checked the forward propagation of integral moments after dividing the correcting sums by $a$. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, integrability and the unnormalized logarithm with the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR centered formula (1.2) with the recorded treatment of boundary zeros. |
| [Finding](#finding) | [JT26 v1](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant convention for monic $P$ and arbitrary leading coefficient of $Q$. |
| [Finding](#finding) | [Smy08 v2 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared differences and the leading power in the discriminant. |
| [Finding](#finding) | [Smy08 v2 Salem number](../literature/Smy08/Yin_U003.md#smy08-salem-number) | I checked the unique exterior conjugate and its contribution to total measure. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I used the recorded statements on separability, finite Galois closure, fixed fields and root orbits. |
| [Finding](#finding) | [EP17 v1](../literature/EP17/readme.md#edition) | I checked the attribution of the simple graph row ordering in Theorem 3 and verified (13) directly. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the use of Lemma III.6.11 to pass from rational divisibility to an integral quotient. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked coverage of the record threshold and the descent for powers. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked coverage of the absolute constants in the discriminant deficit for all irreducible units. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked coverage of arbitrary coefficient fields and the uniform alternatives for selected records. |
| [Finding](#finding) | [R2906](Yin_R_G2906_v1.md#finding) | I checked coverage of the centered logarithmic derivative on the circle. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | I checked the sector argument with boundary rays and multiplicities. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted objective only to delimit this intermediate result. |
