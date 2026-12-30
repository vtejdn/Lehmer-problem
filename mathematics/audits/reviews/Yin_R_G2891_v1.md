---
author: Yin
---

# Independent review of power interpolation on a trace block

## Finding

At 2026-12-30T13:31 UTC I found **no unresolved mathematical gap** in the full argument of [C904 v322](../../claims/Yin_C_G0904_v322.md#statement) for the stated intermediate results.
The SHA-256 of the entire working file I reviewed was `9498D995A968AE3E0D9AA623BE9D255DBA544B242543E845B019975042400151`.
The strict inequality in (5) holds uniformly for $1\le k<b$ on the selected tail, with arbitrary coefficient denominators.
The finite exception assertion for unbounded powers holds separately at each fixed record.

I conducted this review for Sheng Yin as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the assigned revision, the mathematical questions, the objective and the main agent's startup information.
The assignment mentioned adoption of the common-shift comparison in v318.
I formed my initial findings from v322 and the mathematical passages of its inputs with assessment histories and selectors withheld.
I then checked the relevant fixed decisions, local source evidence and the three reviews cited in the proof.
For v297, C979 v13 and v310 the mathematical bodies through the final prose newline match the SHA-256 values recorded in R2238, R2842 and R2866 respectively.
I used no development dialogue, author defense or strategy material.
The Task and strategy links in the introduction serve only as provenance.

### Records and subsets

The total logarithmic measure includes the leading coefficient and gives absolute height $\mu/d$ for each record root.
The coefficient bound at the ceiling $\log 2$ gives attainment and forces $d$ to grow as $\mu$ shrinks.
Strictness excludes removing a zero or taking a positive-measure proper factor, and the bound below $\log 2$ forces the leading and constant coefficients to be units.
I used the eventual reciprocity in C933 v35.
If a power generated a proper subfield, all extensions of a given embedding of that subfield would send the root to numbers of equal modulus.
The relative norm would then have smaller degree and positive total measure at most $\mu$, contradicting strictness.
Thus every positive power has degree $d$, and no two distinct roots have torsion quotient.
At ceiling and auxiliary degree one, C995 v1 gives $u\ll(\log(3d))^{36}$ and $b=d/(2u)\ge d^{2/3}$ eventually.
The supported lifts of C345 v274 act on the actual roots, and the interpolation field can have arbitrary degree.

Distinct traces label precisely the inverse pairs, and Lagrange interpolation gives (7) in the splitting field.
In the inversion case a double flip meeting a proper subset once changes a single nonzero summand to a different value.
For a full block a vanishing sum would force $c_i=-c_j$ for every pair of indices, impossible for three nonzero entries in characteristic zero.
In the oriented case a three-cycle on two signs moves the exceptional sign of that triple and changes exactly two nodal values.
The nonzero polynomial difference vanishes at the $q-2$ unchanged nodes, including when $q=3$.
For constant signs, cycling two chosen labels and one omitted label gives $q-1$ common prescribed values.
At degree at most $q-2$ uniqueness forces the original polynomial to work at the omitted node.
This argument applies to each omission with the same original polynomial.

The stabilizers of the block and its chosen half fix exactly the corresponding coefficient fields, since the monic polynomials determine their root sets.
The stabilizer of a chosen root lies in both, giving field degrees $u,2,b$ in the successive extensions from $\mathbb Q$ to $\mathbb Q(x_i)$.
The half product is a unit of degree at most $2u<d$ and height at most $b\mu/d$, so strictness and the zero-measure criterion force torsion.
Interpolation uniqueness gives descent to $K$ and identifies the inverse assignment with $A_k^\tau$, even if the lift of $\tau$ permutes the nodes.
The values at distinct nodes are distinct for every $k$, so $A_k A_k^\tau-1$ has degree $2r_k$ and is divisible by $B$.
The recurrence gives monic $C_k$ of degree $k$ for every $k\ge1$.
For $k<b$ the sum congruence is equality and gives $k\le r_k$.
For $k\ge b$ it gives the remainder, and the product still gives $2r_k\ge b$.

For fixed data the last sum of (7) has constant nonzero coefficients and nonzero bases in one number field.
Lech's lemma on printed pages 417–418 gives a whole progression from infinitely many zeros.
On a progression of step $h>0$ the bases raised to $h$ remain distinct by power stability, also for negative signs.
The first $q$ equations then have nonzero Vandermonde determinant and cannot annihilate the nonzero shifted coefficients.
The finite union over blocks, subsets and signs permits their choice after $k$ and provides no uniform cutoff across records.

### Integral interpolation and ramification

The disjoint monic factors are coprime over $K$, so clearing a Bézout identity and dividing by $f$ proves finiteness of $R$.
Unit constant terms allow Laurent inversion in all the indicated quotients.
The difference of the residues in (10) lies in the sum of the ideals exactly when a common solution exists, by the displayed decomposition there.
The intersection is the product by coprimality over $K$ followed by monic division over $\mathcal O_K$ after a Laurent shift.
Inversion therefore fixes the unique solution class modulo the product.
In the quadratic presentation over $V$ the inverse to $Y$ is $\bar T-Y$.
Comparison of the coefficients of $Y$ forces $2b_1=0$.
Freeness over $\mathcal O_K$ gives $b_1=0$ even after localization above two, with no passage to invariants in residue characteristic two.
The invariant class has a unique representative of degree below $b$ in $T$, necessarily $A_k$.
Conversely its integral trace substitution gives both residues.
Monic reduction by $B$ over an extension preserves integrality, and the remainder descends to $K$.
This proves (3) for either half, including the zero ring convention.

For a ramified prime the degree sum in the separable quadratic extension forces a unique prime with index two and residue degree one.
Thus $\tau$ acts trivially on the residue field and reduction gives divisibility by the whole monic $\bar f$, including its multiplicities.
This yields $2k\ge b$.
Above two, $k<b$ would reduce (9) to the vanishing of a monic polynomial.
At $x=x_i$, the nonzero algebraic integer $1-x^{2k}$ belongs to $\mathfrak q\mathcal O_{\mathbb Q(x)}$.
Summing the orders with residue degrees over $\mathfrak q$ contributes at least $b\log\mathrm N\mathfrak q$ to the log absolute norm.
Division by $d$ gives at least $\log 2/(2u)$.

Here $z=x^{2k}$ belongs to the group generated by the roots, has degree $d$ and has height $2k\mu/d$.
The estimate in v297 (9) requires only the small height and nontorsion group membership on this tail.
In its proof the degree bound holds directly for $z$ and the error $u\log(1/\tau_0)/\sqrt b$ tends to zero for fixed $c_0$ and $\tau_0=c_0/(u^2\log(2u))$.
The remaining bound after multiplication by $u$ tends to zero with $c_0$, allowing an absolute choice.
Since $\log 2/2>1/1000$, the threshold $10\tau_0$ must be exceeded.
Hence $k>5c_0d/(\mu u^2\log(2u))$ and $k/b>10c_0/(\mu u\log(2u))$, proving the bounded-$u$ consequence.

### Equality at half the degree

Only an oriented coherent assignment with $b=2r$, $r_k=r$ and $k\le r$ can remain.
The product in (12) is $1-AA^\tau$ after trace substitution, so divisibility and degree give $c=-\gamma\tau(\gamma)$.
When $k=r$, the extreme coefficients of $F$ are $\gamma$ and $\gamma-1=-\tau(\gamma)$, both nonzero.
For $k<r$ both are $\gamma$.
The product has no torsion zero because $X^bB(t)$ has precisely the roots in the block.

The trace substitution preserves the finite coefficient norm by triangular recovery from the largest exponents.
When that norm is at most one, the reduction of $A(t)$ is symmetric and cannot equal $X^k$, even above two.
Strict dominance treats the other case.
Thus both factors have norm $\max(1,\|A\|_{\mathfrak p})$ and $B(t)$ has norm one.
Multiplicativity gives exactly $2J_0$ for the mean finite log norm of $G$ and the mean finite log modulus of $c$.
With integer orders weighted by $\log\mathrm N\mathfrak p$ and both complex embeddings counted, the product formula gives $-2J_0$ for the archimedean mean of $\log|c|$.
The $u$ blocks occur equally often and their product recovers $P$ up to a monomial.
Inversion preserves probability arclength, proving $2m_\infty(F)=\mu/u-2J_0$ with the same normalization over the enlarged field.

The two expressions for $W$ agree since $F^*=F+Z$.
At every $2k$-th root of unity the value is $-2k\zeta^k F(\zeta)\ne0$.
Off finitely many circle points the two bounds give the minimum of the two moduli times the derivative factor in the proof.
Both rational presentations have degrees at most $2r$ after the shift by $X^r$.
C979 v13 (5) at this scale bounds the two normalized positive logarithms uniformly, so the factor costs at most $\log r+O(1)$.
Subtracting the log minimum from the log product gives the log maximum.
This maximum in modulus dominates $|Z|/2$, and $|Z|\le2$ with $m(Z)=0$, giving (14) also where both moduli are small.
Circle zeros cause only integrable logarithms.

For $k<r/2$, Jensen's formula at the extreme coefficient $(r-k)\gamma$ and the product formula for $\gamma$ give (15).
For $r/2\le k\le r$, put $n=2k$.
Since $\zeta$ is a unit at every finite place, $|F(\zeta)|_{\mathfrak p}\le\|F\|_{\mathfrak p}$, which costs at most $J_0$ after summation and normalization.
Thus the mean log modulus of $W(\zeta)$ over embeddings is at least $\log n-J_0$.
Each embedding permutes the whole grid, allowing the average over the grid of each conjugate polynomial.
For $X^{r+k}W$ each linear factor adds at most $(\log 2)/n$ above its circle mean by $|y^n-1|\le2\max(1,|y|)^n$.
The degree divided by $n$ is at most $1+r/k\le3$.
This proves (15) even at $k=r$, where the extreme derivative coefficient cancels.

Combining the bounds leaves $I(F)+J_0\le\mu/u+O(1)$.
Consequently $T(1,G)=I(G)+2J_0\le2I(F)+2J_0=O(1)$ uniformly.
The numerator one cancels no pole, and the denominator meets exactly $b$ inverse pairs with no other nonzero nontorsion zeros.
Both alternatives in v310 (2) are impossible as $b,d\to\infty$ on (1).
The selection argument uses the geometric bound $2/\log d_0$ on successive penalties and supplies such a sequence under failure of the gap.
For $q\ge5$, $\lfloor q/2\rfloor\le q-3$, so the subset argument and (5) exclude the claimed smaller degrees.

### Reversal and limits

Multiplication by $X^r$ gives a polynomial divisible by $f$ with degree at most $2r$, so the quotient has degree at most $e$.
Fixed-grade reversal gives (6) even for $k=r$ or a missing extreme coefficient.
Conversely (6) makes $X^{-r}fD+X^k$ symmetric with exponents between $-r$ and $r$.
Pairing opposite powers via the integral $C_j$ and retaining the constant gives the unique interpolant because $r<b$.
This also gives uniqueness of $D$ and the integral converse to monic division.
For the solvable exponents, the distinct powers above $r$ make the right sides linearly independent in an image of dimension at most $e+1$.
For each fixed record all sufficiently large period multiples thus have full interpolation degree $b-1$ by the finite exception argument.
When the cofactor has positive degree, the constant factorization in (12) is unavailable and the proof gives no guarantee about additional poles or zeros on the grid.
The common-shift estimates do not supply that control for the higher traces.

### Source evidence and scope

I accept the external statements at the exact inspected scopes below.
The Lagrange formula is also verified by evaluation and uniqueness in (7).
The finite Galois statements apply over the intermediate fields because the same characteristic-zero splitting field remains a splitting field over each.
The local degree and inertia statements apply to the localized number rings, and Jensen applies after removing any power at zero.
I used the recorded number-field inspection of Lech's lemma and checked its specialization above.
I found no missing source input for these uses.
I did not re-audit original publications or the full internal proofs of all earlier Claims.
This finding covers the fixed intermediate argument and its input interfaces only.
It gives no growing lower bound for $2r_k-b$ at general $k$ and makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Power interpolation](../../claims/Yin_C_G0904_v322.md#statement) | I checked the record and selection hypotheses, quantifiers and conclusions (1)–(6). |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0904_v322.md#origin) | I checked the comparison between a common shift and the power traces. |
| [Finding](#finding) | [Subsets](../../claims/Yin_C_G0904_v322.md#actions) | I checked (7), the two flip cases, both three-cycle arguments and the smallest allowed subsets. |
| [Finding](#finding) | [Conjugate halves](../../claims/Yin_C_G0904_v322.md#halves) | I checked the fields, torsion, descent, reciprocal factorization and (8)–(9) in each degree range. |
| [Finding](#finding) | [Exceptional powers](../../claims/Yin_C_G0904_v322.md#zeros) | I checked the fixed field, signs, progression and finite union over all choices. |
| [Finding](#finding) | [Integral quotient](../../claims/Yin_C_G0904_v322.md#period) | I checked (10), the ideal intersection, inversion above two, the zero ring and extension of coefficients. |
| [Finding](#finding) | [Ramified primes](../../claims/Yin_C_G0904_v322.md#ramification) | I checked divisibility, the dyadic obstruction, (11), the absolute constant and bounded block counts. |
| [Finding](#finding) | [Finite costs](../../claims/Yin_C_G0904_v322.md#height) | I checked (12)–(13), the two extreme coefficients and all local weights. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0904_v322.md#derivative) | I checked the nonzero evaluations, degree scale, integrated minimum and (14). |
| [Finding](#finding) | [Roots of unity](../../claims/Yin_C_G0904_v322.md#grid) | I checked both ranges of (15), the equal-exponent case, the pair height and the contradiction for (5). |
| [Finding](#finding) | [Reversal](../../claims/Yin_C_G0904_v322.md#linear) | I checked both implications, uniqueness, integrality and the dimension bound in (6). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0904_v322.md#limits) | I checked large period multiples and the limits of the cofactor and trace arguments. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I used strict minimality, reciprocity, units and the degree of every positive power. |
| [Finding](#finding) | [C995 v1 parameters](../../claims/Yin_C_G0995_v1.md#statement) | I checked the record hypotheses for auxiliary degree and measure ceiling one. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the block size estimates and the supported actions on actual roots. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the torsion quotient hypothesis and the two possible actions. |
| [Finding](#finding) | [C345 v274 lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked support of double flips and pure three-cycles relative to the canonical halves. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the stabilizers, the reciprocal conjugate and the product height. |
| [Finding](#finding) | [C904 v297 group](../../claims/Yin_C_G0904_v297.md#statement) | I checked the group definition and the normalization of height. |
| [Finding](#finding) | [C904 v297 norms](../../claims/Yin_C_G0904_v297.md#small) | I checked (9) for powers of one root and the uniform choice of the small constant. |
| [Finding](#finding) | [C904 v310 poles](../../claims/Yin_C_G0904_v310.md#statement) | I checked (1)–(2) for the actual poles of the reciprocal of the product over the enlarged coefficient field. |
| [Finding](#finding) | [C904 v310 selection](../../claims/Yin_C_G0904_v310.md#selection) | I checked the successive smaller degrees and the summable penalties. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, relative prime weights, scalar extension and the Laurent coefficient norm. |
| [Finding](#finding) | [C904 v314 interpolation](../../claims/Yin_C_G0904_v314.md#statement) | I checked the common trace problem and the block notation used for comparison. |
| [Finding](#finding) | [C904 v314 fields](../../claims/Yin_C_G0904_v314.md#fields) | I checked distinct inverse-pair traces and the block coefficient field. |
| [Finding](#finding) | [C904 v314 substitution](../../claims/Yin_C_G0904_v314.md#height) | I checked the triangular recovery of coefficients after trace substitution. |
| [Finding](#finding) | [C904 v315 block mean](../../claims/Yin_C_G0904_v315.md#quadratic) | I checked equal frequencies of conjugate blocks and their average measure. |
| [Finding](#finding) | [C904 v315 derivative comparison](../../claims/Yin_C_G0904_v315.md#comparison) | I checked the use of two derivative expressions and the integral of the log minimum. |
| [Finding](#finding) | [C904 v316 cofactor](../../claims/Yin_C_G0904_v316.md#statement) | I checked the integral common-shift hypotheses for the comparison in the final section. |
| [Finding](#finding) | [C904 v318 comparison](../../claims/Yin_C_G0904_v318.md#statement) | I checked the form of the earlier degree estimate for a common shift. |
| [Finding](#finding) | [C979 v13 logarithmic derivatives](../../claims/Yin_C_G0979_v13.md#derivatives) | I checked the scope of (5) for both rational presentations at scale twice the interpolation degree. |
| [Finding](#finding) | [Smy08 measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, absolute height, multiplicities and the zero-measure criterion. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked DLMF 3.3.1–3.3.2 at distinct complex nodes in the recorded edition. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked the fixed-field and conjugate statements for finite characteristic-zero splitting fields. |
| [Finding](#finding) | [Lec53 exponential polynomials](../literature/Lec53/Yin_U001.md#zero-set) | I checked the number-field lemma on printed pages 417–418 for nonzero bases and constant coefficients. |
| [Finding](#finding) | [Lec53 residue classes](../literature/Lec53/Yin_U001.md#torsion-classes) | I checked the nondegenerate specialization on each progression and the qualitative scope. |
| [Finding](#finding) | [The26b ramification](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tags 09E8 and 09EC for the separable degree formula and trivial residue action. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of circle zeros on printed pages 1–4. |
| [Finding](#finding) | [R2238](Yin_R_G2238_v1.md#finding) | I checked the review of v297 (9) for the reflected mean and the absolute height threshold. |
| [Finding](#finding) | [R2842](Yin_R_G2842_v1.md#finding) | I checked the rational-function scope of C979 v13 (5), including circle singularities. |
| [Finding](#finding) | [R2866](Yin_R_G2866_v1.md#finding) | I checked the reviewed selection and pole bound with arbitrary coefficient fields and multiplicities. |
