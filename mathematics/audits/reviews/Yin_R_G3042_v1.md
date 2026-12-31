---
author: Yin
---

# Common orders of minors for the degree-dependent exponent lists in C1008 v9

## Finding

At 2026-12-31T05:13 UTC I found no gap in (1) through (10) of [C1008 v9](../../claims/Yin_C_G1008_v9.md#statement) at the stated quantifiers.
This finding covers the entire working proof with SHA-256 `7BD3B5FF6C5A3688AA120780D3A0E4D104F40BA6D2A62EC4853E20404DF4BCE6`.
The reformulation leaves the required absolute upper bound open and supplies no sequence of inputs of shrinking positive measure.
This is an intermediate proof review with no Task verdict.

I acted for Sheng Yin as a fresh, isolated Codex reviewer with no role in developing this proof.
The delegation supplied the fixed candidate, the problem, administrative context including earlier adoption identifiers, and specific points to test.
I formed my initial findings from the mathematical bodies, including only the direct confluent determinant passage of C230 v1, before opening fixed input decisions, source findings or earlier review arguments.
I subsequently checked the relevant decisions, the local source evidence and the indicated parts of R3037 and R3038.
The checks below are my own and use no inherited verdict.

### The two directions for common minors

Put $k=n-r$ and choose a $k$ by $k$ pivot $A$ nonsingular modulo $P$.
In the localization at $(P)$, each entry of the Schur complement is a bordered minor divided by the unit $\det A$ up to sign.
Consequently the $r$ factors in each determinant term supply $P^{rj}$.
Clearing denominators prime to $P$ gives the same divisibility in $\mathbb Q[z]$.
The content formula makes every power of the primitive $P$ primitive, so divisibility over the rationals descends to the integral polynomial ring.
On the circle the row Gram determinant is at most $n^n$, including singular points by vanishing.
Integration and nonnegativity of the measure of the integral cofactor give $rj\mu\le n\log(n)/2$.
The empty case gives zero by definition and there are only finitely many sign choices.

Conversely, in $\operatorname{diag}(I_k,C)$ with $P^j$ dividing every entry of $C$, every nonzero term of every minor of order $k+1$ uses $C$.
Expanding minors of the inverse row and column transformations gives polynomial linear combinations of those minors over $\mathbb Q[z]$.
Primitivity applies to each original minor, including the trivial case of a zero minor.
Both transformations remain invertible in the residue field, so the rank is exactly $k$ for $j\ge1$.

### Volume and the worst measure range

For the auxiliary squarefree polynomial, let $E_0$ consist of the first $du$ columns of $E$ and $W_1$ of the last $t$ rows of $W$.
The least possible total Taylor degree in each block is $u(u-1)/2$ since the derivative indices must be distinct.
Cancelling the nonzero within-block Vandermondes gives $|\det E_0|=|\prod_{i<i'}(\beta_{i'}-\beta_i)|^{u^2}$ with divided derivatives and no factorial loss.
The square of the root product is symmetric over $\mathbb Z$ with individual degrees at most $2d-2$.
In each leading monomial subtraction the number of elementary factors telescopes to $b_1\le 2d-2$, and each is multilinear.
Thus the same degree bound persists and $a^{2d-2}$ clears every denominator.
Squarefreeness makes this integer nonzero, giving $|\det E_0|\ge |a|^{-(d-1)u^2}$.
For $d=1$ the product is one, and the divided derivative formula also permits a zero node.

Triangularity gives $|\det W_1|=|a|^{ut}$.
Since $EW=0$, the normalized matrices $WW_1^{-1}$ and $E_0^{-1}E$ are the vertical pair $B,I$ and horizontal pair $I,-B$ with $B$ real.
Equality of their Gram determinants yields $V=|a|^{ut}\sqrt{\det(EE^*)}/|\det E_0|$.
The row bounds contribute $d u^2\log(L)/2+u(L-1)(\mu-\log|a|)$ to the logarithm.
After including both determinants the remaining correction to (4) is $-u(u-1)\log|a|\le0$.
This checks the sign for nonmonic polynomials.

For the irreducible input of large degree, a zero root is impossible and a torsion root would force divisibility of some $z^s-1$ by $P$, contradicting $\mu>0$.
A root has degree $d$ and its primitive minimal polynomial agrees with $P$ up to sign.
Voutier therefore bounds the total $\mu$ as in (5).
Put $A_d=n\log(n)/(2r)\sim d l^{10}h$.
Rounding changes $\mu u$ from $(1-h^{-1/2})A_d$ by at most one.
Using $\mu>h^3/(4l^3)$ twice gives
$$
\frac{du}{L}=O\bigl(l^{-4}h^{-1}\bigr),\qquad
\frac{du\log L}{L\mu}=O(h^{-4}).
$$
Indeed $d A_d/L=O(h^2/l^7)$ and $\log L\sim 2l$.
Also $u/r\gg lh^2$ even at $\mu=1$.
These estimates control $t=L-du$ uniformly.

The independent shift columns span a rank $t$ lattice in their real image.
The cube in v7 has volume $2^t V>V$, so two distinct points in the cube coincide modulo the lattice.
Their difference gives a nonzero integral multiple with coefficient maximum at most $2\sqrt t\,V^{1/t}$.
In (7), $(L-1)/t=1+O(du/L)$, the quadratic term relative to $\mu u$ is $O(h^{-4})$, and $\log(2\sqrt t)/(\mu u)=o(h^{-4})$.
The extra cost $r\log L/(\mu u)=O(h^{-2})$ bounds the contribution of the powers in both arrays.
Only the finite lattice argument of v7 is used here.
Its asymptotic error for a fixed polynomial would give no uniform estimate.

### Equations, padding and order

In the v7 digit construction, the binary core satisfies $A^{\mathsf T}A=b(I+J)$ by deleting the first row and column of the normalized sign matrix and replacing its signs by binary entries as prescribed.
Balancing each group kills the $J$ term.
Eliminating the balancing and auxiliary variables first leaves unit triangular successor equations in digit order, even when a group includes consecutive positions.
There are $rm+q\lceil rm/(q-2)\rceil$ variables before the output forms.
The error in (8) is uniform in $q\ge8$ because $q/(q-2)=1+O(1/q)$ and each output needs bounded work per binary position independently of its support.
Fresh outputs exist for zero forms too.

For a defining block $Av+Bx=0$ with projection $S$, the transposed block gives $B^{\mathsf T}v'=-B^{\mathsf T}A^{-\mathsf T}S^{\mathsf T}w=T^{\mathsf T}w$.
The new variables and the inputs are disjoint, so transposition preserves binary entries.
The final $r$ conditions balance the $r$ original inputs without introducing extra outputs.
The $L$ middle equations have their own identity pivot.
The construction is square and elimination uses polynomial inverses of the defining blocks.

The digit choice gives strict bounds below $b^{m_T}$ even at exact powers.
Since $q\asymp n/l$ and $\log b=\log n+O(h)$, rounding the two digit counts costs $O(r)$ and $r(m_U+m_V)=O(n)$.
The reciprocal logarithm has relative error $O(h/l)=o(h^{-2})$.
All additive errors in (9) are $O(n/h)$, including $L\log q$ and the group remainders.
The saving $n/\sqrt h$ dominates them and leaves at least two slots uniformly.

The residual matrix has entries $-\theta^{i+j}F$.
At a nonzero root $\alpha$ of $P$, put $K=\operatorname{ord}_{\alpha}F\ge u$.
In $z=\alpha\exp x$ the first $r$ derivatives starting at order zero have orders $K-j$ for $0\le j<r$.
Their Wronskian has leading determinant equal up to nonzero column factors to the Vandermonde on these distinct orders, since falling factorials are monic.
Summing the column orders and subtracting $0+\cdots+(r-1)$ gives order $r(K-r+1)$, proving nonvanishing for the actual $r$.
Entrywise differentiation loses at most $2r-2$ factors, so the common exponent is at least $u-2r+2$.

After identity padding to $n-2$, only the $L$ middle rows have exponent one and the distinct $y_e$ columns have exponents $e$ even for zero coefficients.
All other exponents are zero.
The sign conversion adds one row of each type and two zero-exponent columns.
Subtracting the matching rows leaves the scaled padded block and zero upper right block.
The lower right constant block has determinant $-2$, so column operations clear the lower left block over $\mathbb Q[z]$.
Both the scaling and the two new pivots are units there.
Permuting gives exactly $L+1$ ones in the row list and one copy each of $1,\ldots,L-1$ in the column list, with all remaining entries zero.
The common exponent is positive eventually and its ratio to $A_d/\mu$ differs from one by $O(h^{-1/2}+r/u)$ uniformly.
This proves the asserted lower estimate with the prescribed rank.

### Global scope and sources

The monic Eisenstein test at two applies to $z^d-2$ and the root formula gives $\log 2$.
The coefficient bound $2^d\exp(1)$ makes the search below measure one finite for each fixed degree.
Hence a positive minimum exists and lies in the uniform range.
The upper bound for every positive $\mu$ and the lower bound for each minimizer give (3).
Extracting content and factoring over $\mathbb Q$ reduces the full infimum to the infimum of the $\lambda_d$, since each factor $z$ has measure zero and nonunit content contributes at least $m(z-2)$.
This includes constants and polynomials with zero or boundary roots.
If the infimum vanishes, strict new minima occur in unbounded degrees and tend to zero.
At every such minimizer (2) itself forces $J_d(P)/(\sqrt n\,h\log n)\sim 1/(2\lambda_d)$ along these degrees.
This proves the assertion for individual record polynomials directly from the uniform estimate.
A positive gap gives the uniform bound directly from the determinant estimate.

The cited passages support the uses listed in the review bindings.
I accepted established inputs at statement and applicability depth from the identified local source records and checked the local deductions, including the discriminant integrality and the volume comparison.
The integral convention comes from Den09 and the root sum follows by applying Hay59 after removing the zero roots.
The confluent formula, discriminant convention and monic Eisenstein citation agree with their respective local arguments.
I did not independently audit the original external proofs or verify any Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1008 v9, question](../../claims/Yin_C_G1008_v9.md#origin) | I checked the change from a fixed polynomial to data determined by the degree. |
| [Finding](#finding) | [C1008 v9, statement](../../claims/Yin_C_G1008_v9.md#statement) | I checked both exponent lists, the rank, the maxima, the uniform range and both gap implications. |
| [Finding](#finding) | [C1008 v9, minors](../../claims/Yin_C_G1008_v9.md#minors) | I checked the local pivot, integral descent and transfer to every minor of the required size. |
| [Finding](#finding) | [C1008 v9, volume](../../claims/Yin_C_G1008_v9.md#volume) | I checked the divided derivatives, integer discriminant and complementary Gram determinants for (4). |
| [Finding](#finding) | [C1008 v9, uniformity](../../claims/Yin_C_G1008_v9.md#uniform) | I checked (5) through (7) and the two array bounds at both ends of the measure range. |
| [Finding](#finding) | [C1008 v9, transpose](../../claims/Yin_C_G1008_v9.md#transpose) | I checked the binary transpose, the count of conditions, the digit lengths and the uniform slack in (9). |
| [Finding](#finding) | [C1008 v9, orders](../../claims/Yin_C_G1008_v9.md#orders) | I checked nonvanishing, entry orders, padding, the ordered lists and the exact residue rank in (10). |
| [Finding](#finding) | [C1008 v9, gap](../../claims/Yin_C_G1008_v9.md#gap) | I checked the minimum, (3), the unrestricted infimum and the restriction to strict records. |
| [Finding](#finding) | [C1008 v7, statement](../../claims/Yin_C_G1008_v7.md#statement) | I checked the total natural logarithm convention with the leading coefficient. |
| [Finding](#finding) | [C1008 v7, upper bound](../../claims/Yin_C_G1008_v7.md#upper) | I checked the circle bound, primitive division, exclusion of torsion and factorization with content. |
| [Finding](#finding) | [C1008 v7, multiple](../../claims/Yin_C_G1008_v7.md#multiple) | I checked the finite cube argument with the actual image dimension and covolume. |
| [Finding](#finding) | [C1008 v7, Hankel matrix](../../claims/Yin_C_G1008_v7.md#hankel) | I checked (5) and the local determinant calculation for the new choice of rank. |
| [Finding](#finding) | [C1008 v7, equations](../../claims/Yin_C_G1008_v7.md#equations) | I checked the binary signed forms, distinct output variables and elimination of defining blocks. |
| [Finding](#finding) | [C1008 v7, digits](../../claims/Yin_C_G1008_v7.md#digits) | I checked (6) through (8) with growing group size and arbitrary rectangular arrays. |
| [Finding](#finding) | [C1008 v7, signs](../../claims/Yin_C_G1008_v7.md#signs) | I checked the two added rows and columns and the identity padding. |
| [Finding](#finding) | [C1008 v4, Wronskian](../../claims/Yin_C_G1008_v4.md#trigger) | I checked the derivative orders used in v7 independently of the later reciprocal specialization. |
| [Finding](#finding) | [C230 v1, formula (2)](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked the Taylor coefficient comparison after transposing and taking equal multiplicities. |
| [Finding](#finding) | [Yin_T_G0002_v1, contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the domain and normalization for the reduction alone. |
| [Finding](#finding) | [Mat96, Yin U001](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I matched the divided derivatives and Lemma 4 on printed pages 416–417. |
| [Finding](#finding) | [Smy08, Yin U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the Section 9 discriminant convention in degree at least two. |
| [Finding](#finding) | [Mil22, symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked Theorem 5.36 and the leading subtraction on pages 100–101 over the integers. |
| [Finding](#finding) | [Nay18, arXiv v2](../literature/Nay18/readme.md#edition) | I checked Theorem 1.1 with singleton blocks for the positive definite row Gram matrices. |
| [Finding](#finding) | [Vou96, Yin U001](../literature/Vou96/Yin_U001.md#height) | I checked the author edition Section 1 Theorem for arbitrary nonzero algebraic numbers of degree at least two outside the roots of unity. |
| [Finding](#finding) | [Con26d, Yin U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic hypotheses of Theorems 2.1 and 4.1 on pages 2–4 at the prime two. |
| [Finding](#finding) | [Den09, Yin U001, integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability normalization from Section 1 of the preprint. |
| [Finding](#finding) | [Den09, Yin U001, root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and boundary zeros. |
| [Finding](#finding) | [Hay59, Yin U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) in Part I, Section 1.2, on the unit disk. |
| [Finding](#finding) | [Hun74, primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content formula of Lemma III.6.11 over the integers for the divisibility steps. |
| [Finding](#finding) | [Fuk19, Spring 2019 notes](../literature/Fuk19/readme.md#edition) | I checked the strict volume comparison in Section 1.3 as attribution for the lattice argument. |
| [Finding](#finding) | [R3037 v1, context](../reviews/Yin_R_G3037_v1.md#finding) | I compared the prior v7 checks of the Gram bound, digit elimination and padding after my initial findings. |
| [Finding](#finding) | [R3038 v1, context](../reviews/Yin_R_G3038_v1.md#finding) | I compared the prior v7 checks of complex Gram matrices, the derivative calculation and equation counts. |
