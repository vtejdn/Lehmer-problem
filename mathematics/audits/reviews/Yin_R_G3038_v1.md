---
author: Yin
---

# Sharp multiplicities in signed monomial determinants in C1008 v7

## Finding

At 2026-12-31T05:01 UTC I independently reviewed the entire working [C1008 v7](../../claims/Yin_C_G1008_v7.md#statement) for Sheng Yin.
The SHA-256 of the full file was CCB326D085FC54538E819D6FF399F4294C391B04ED8ED9670C0180BC1E2A69FB.
I find the upper bound and sharp limit in (1), the simultaneous restrictions (2) and the extended limit and equivalence in (3) proved at their stated scopes.
The construction takes a fixed polynomial of positive measure as input.
The existence of a uniform bound for the multiplicities remains open in this argument.
This finding covers an intermediate claim and gives no Task verdict.

I worked as a separate Codex reviewer in a fresh context and took no part in developing the proof.
The assignment supplied the objective, the candidate and hash, the review requirements and administrative information including the adoption of earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical passages with assessment histories withheld.
I then compared the fixed input decisions, the relevant portions of R3035 and R2041 and the cited source evidence with those findings.
I used no development dialogue, author defense or earlier review of this candidate.
The [signed determinant test](../../strategies/Yin_S_G0073.md#mechanism) explains the question.
All mathematical checks below concern the fixed proof and its inputs.

### Normalization and the domain of the upper bound

For a nonzero polynomial remove the power of $z$ at zero before applying the centered formula at radius one.
For the remaining polynomial $G$, the boundary mean equals $\log|G(0)|$ plus the sum of $\log(1/|\alpha|)$ over interior zeros with multiplicity.
The interior terms cancel the corresponding logarithms in $\log|G(0)|$, leaving the natural logarithm of the absolute leading coefficient and all exterior contributions.
Boundary zeros give locally integrable logarithms and zero correction.
This proves additivity and nonnegativity on nonzero integer polynomials, including constants, in the normalization of the common contract.

The constant sign matrix with all entries one except for diagonal entries $-1$ after the first has determinant $(-2)^{n-1}$ by subtraction of the first row.
All exponents can be zero, even at the smallest restricted sizes.
For any admissible matrix on the circle, the diagonal of its row Gram matrix is constantly $n$.
At invertible points the singleton block inequality gives $|D|^2\le n^n$, and the inequality holds at singular points by vanishing.
Integration and the integral cofactor in $D=P^kG$ give $k\mu\le n\log(n)/2$.
Thus the attainable integers include zero and have a maximum, even with arbitrary nonnegative row exponents.

For a primitive divisor $B$ of an integral polynomial over the rationals, write the quotient as $aH/b$ with $H$ integral primitive and $a,b$ coprime integers with $b>0$.
Primitivity of $BH$ forces $b=1$.
This also works for powers of a nonmonic primitive divisor.
For a nonzero algebraic root, the primitive irreducible polynomial $Q$ is separable in characteristic zero.
For the largest integer $k$ such that $Q^k$ divides $D$ in $\mathbb Q[z]$, the remaining factor cannot vanish at the root by minimality.
The point order is therefore exactly the integral factor exponent.

If $Q(0)\ne0$ and $m(Q)=0$, its leading coefficient is a unit and all its roots have modulus at most one.
The nonzero integral constant term forces their product to have modulus one, so each has modulus one.
For each positive integer $s$ the monic polynomial $\prod_{Q(\gamma)=0}(z-\gamma^s)$ has integral coefficients by symmetry over $\mathbb Z$ and coefficient bounds given by binomial coefficients of the fixed degree.
Only finitely many such polynomials occur, so every root has two equal positive powers.
Conversely a root of unity forces integral divisibility of some $z^h-1$ by $Q$, whence $m(Q)=0$.
These implications apply to the minimal polynomial of every nontorsion zero of $D$ and to every root of each eligible positive-measure irreducible.

### Coefficient volume and the order at every root

The $t$ shifts of $P^u$ are independent by injectivity of polynomial multiplication and span a real space of dimension $t$ in $L$ coordinates.
For one linear factor each column of index $j$ can meet only rows $j,j+1$.
Distinct rows in a matching must therefore increase with the columns, including for adjacent columns.
For a map from $s$ to $s+1$ coordinates the norm on the exterior power of order $t$ is bounded by the Frobenius norm, at most
$$
\sqrt{\binom{s}{t}\binom{s+1}{t}}\,\max(1,|\beta|)^t
\le \binom{L}{du}\max(1,|\beta|)^t .
$$
Complexification preserves the Gram determinant of the real columns.
The scalar leading coefficient $c^u$ contributes $|c|^{ut}$ to the exterior norm.
For fixed $P$ the accumulated error in $\log V/t$ is bounded by
$$
\frac{d^2u^2}{t}\log\frac{\mathrm e L}{du}
=O_P\left(\frac{u\log l}{l^2}\right)=o_P(u).
$$
The cube has volume $2^t V$ in the image space, whose lattice of integer column combinations has covolume $V$.
Translating the pieces cut by half-open fundamental cells forces an overlap from two distinct cells.
The difference of the two original points is a nonzero integral polynomial multiple of $P^u$ with coefficient norm at most $2\sqrt t\,V^{1/t}$.
The additional logarithmic cost is $o(u)$, as required in (4).

For support size $s$ and $\alpha\ne0$, the first $s$ Euler evaluations have the Vandermonde matrix on the distinct exponents with nonzero column factors $\alpha^e$.
Thus $K<s$ at a zero of order $K$, and here $s>K\ge hu\ge r$.
Equation (5) follows entrywise from $f_e e^{i+j}$, including the constant term with $0^0=1$.
In the local coordinate $z=\alpha\exp x$ the columns arise from functions of orders $K-j$ for $0\le j<r$.
Removing $x^{K-j}$ from column $j$ and $x^{-i}$ from row $i$ leaves leading coefficients times the falling factorials of degree $i$ at $K-j$.
The resulting determinant is nonzero because these polynomials are monic of successive degrees and the orders are distinct.
The difference between the order $rK-r(r-1)$ and the required $hr(u-r+1)$ equals $r(K-hu)+r(h-1)(r-1)$ and is nonnegative.
This checks repeated roots and unit-circle factors as well as nonvanishing of the determinant.
Division by $P^{r(u-r+1)}$ has zero remainder over $\mathbb C$ by these orders, hence also over $\mathbb Q$ by uniqueness of division.
The primitive product argument makes the quotient integral.

### Binary equations and the simultaneous determinant

Each new variable in the construction comes with one defining equation.
A single row may contain arbitrarily many distinct variables once each.
Separate negative sums of the two sign classes, followed by sign changes and addition, use boundedly many new variables, including for an empty class.
Doubling uses two distinct representatives of the same value.
Combining the signed sums for successive bits by doubling and addition therefore costs a bounded number of rows per bit of a form, independently of its length.
Every new variable has a unit diagonal equation and a fresh output is possible even for a zero form.

The doubling construction preserves the all-one first row and column and doubles the squared column norm while keeping distinct columns orthogonal.
For the core $H_0$, the two cross products with $J$ in $(J-H_0)^{\mathsf T}(J-H_0)$ each contribute $+J$ after their minus signs.
Together with $(q-1)J$ and $qI-J$ this gives $q(I+J)$ before division by four.
Appending the negative sum of each group makes $Jv=0$ even in the final partially filled group.
Holding every digit variable formal, the appended variables and then the $w$ variables have triangular equations with unit diagonal.
Their elimination gives $A^{\mathsf T}w=-bv$.
Each occupied position now gives $x_{i,j+1}-b x_{i,j}=0$.
Every successor occurs as the designated output exactly once, so the remaining block is triangular with unit diagonal in increasing digit order.
This argument permits a successor to be a source in the very same group.
No individual binary row requires a repeated variable, since the successor row uses only that successor and distinct auxiliary coordinates.
All these eliminations have determinant of modulus one.

There are $rm$ successor rows and one appended row plus $q-1$ auxiliary rows per group.
Thus the total is $rm+q\lceil rm/(q-2)\rceil=2rm+O(rm/q+q)$, including the unused final successors.
In each output row of $U$, all the signed digits are coefficients on distinct positions $(i,j)$ with $j<m$.
Their absolute values are below $b$, so the binary cost of the $L$ forms is $O(L\log q)$ even when $q>r$.
This checks the simultaneous saving in (8).

### Size, padding and the limit

The strict digit bound holds even at an exact power of $b$ because the formula for $m$ adds one after taking the floor.
We have $\log b=2l-10\log l+O(1)$ and $r\log L=O_P(u/l^3)$.
Consequently $2rm\le(\mu+o_P(1))ru/l$.
The costs $rm/q$, $q$, $L\log q$ and $r^2\log L$ are respectively $O_P(l^5)$, $O(u^2/l^{10})$, $O_P(ul^3)$ and $O_P(u^2/l^7)$.
Each is $o_P(ru/l)$.
The last cost covers the nonconstant part of computing $r$ forms with coefficients bounded by $L^r$.

The $L$ monomial equations give $w=-\operatorname{diag}(z^e)Ux$ in fresh variables.
The $r$ final conditions balance the $r$ inputs and leave the matrix $-C$ after substitution, so the determinant is $\pm\det C$.
Only the monomial rows have exponent one and only the $y_e$ columns need exponent $e$.
In particular the coefficient of each fresh $w_e$ is one, and the two variables in the row for $e=0$ remain distinct.
Identity padding preserves the determinant.
After filling the zeros, subtracting the added row of matching exponent cancels both new columns in every old row and leaves $-2B$ on the old columns.
The last block has determinant $-2$, hence the multiplier is $(-2)^{N+1}$ with $L+1$ rows of exponent one and maximum column exponent at most $L-1$.

For fixed $P$ and $\varepsilon>0$ the size function $(\mu+\varepsilon)u^2/l^5$ increases for $u\ge20$ and its successive ratio tends to one.
The largest admissible integer therefore gives $n\sim(\mu+\varepsilon)u^2/l^5$ along all large sizes.
The slack over (10) eventually exceeds two, and $(L+1)/(\sqrt n(\log n)^5)=O_{P,\varepsilon}(l^{-1/2})$.
Since $\log n\sim2l$ and $r(u-r+1)\sim u^2/l^4$, we obtain
$$
\liminf_{n\to\infty}\frac{2R_n(P)}{n\log n}
\ge \lim_{n\to\infty}\frac{2r(u-r+1)}{n\log n}
=\frac{1}{\mu+\varepsilon}.
$$
Sending $\varepsilon$ to zero after this lower limit gives (1) under both restrictions together.
The auxiliary equations allow unrestricted integral coefficients before encoding, so the earlier ternary factorization in C1008 v4 (5) imposes no extra hypothesis here.

### Passage to all integer polynomials

Rational factorization with primitive factors leaves integral content by the same primitive product argument.
The factor $z$ contributes zero, and positive content cost is at least $\log 2=m(z-2)$.
Thus constants, monomials, reducible polynomials and arbitrary leading coefficients leave the infimum equal to that over the eligible primitive irreducibles.
At each fixed size even unrestricted exponents give at most $n!$ terms after collection, hence order at most $n!-1$ at any nonzero point by the same Euler evaluation argument.

For $\lambda>0$ the point order bound gives $2M_n/(n\log n)\le 1/\lambda$ in all three classes.
For any one eligible irreducible $Q$, choose one of its roots and apply the restricted construction to obtain a lower limit at least $1/m(Q)$ in every class.
Taking the supremum only after this lower limit also proves divergence to infinity when $\lambda=0$.
No attainment or uniformity in $Q$ is needed.
The implied constant in the equivalent upper bound must be independent of the determinant, size and nontorsion point.
A constant depending on the point already follows for algebraic points from their individual minimal polynomials and would leave the gap question open.

### Source evidence and limits

I checked the cited local source records and the corresponding passages in the local editions identified below.
I accept the stated external inputs at the uses in this finding.
Den09 supplies the probability integral, and the root sum follows from Hay59 (1.2) with the zero at the center removed.
I checked the centered display and boundary argument, including the absolute values in the rendered formula.
I used Nay18 for positive definite complex matrices and Mil22 for symmetric polynomials over the integers at statement level.
I checked the primitive product proof in Hun74, the strict volume comparison in Fuk19 and the Vandermonde calculation cited in C1008 v4.
Fuk19 states the unit lattice theorem and lists the arbitrary lattice version in Problem 1.13.
The candidate proves the required strict comparison directly in the image space.
I found no mismatch in the cited uses and did not audit the original works in full.

The zero-measure implication is the familiar Kronecker criterion for monic integer polynomials with nonzero constant term.
I verified the complete local argument above.
Mil22 supplies the symmetric polynomial theorem used in it.
A separate reference for the criterion itself remains unverified within the assigned passages.
This attribution limit leaves no outstanding mathematical premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1008 v7 statement](../../claims/Yin_C_G1008_v7.md#statement) | I checked the polynomial class, total measure, exponent domains, maxima and quantifiers in (1) through (3). |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1008_v7.md#origin) | I distinguished the motivating determinant test and earlier Wronskians from the mathematical premises. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G1008_v7.md#upper) | I checked the Gram estimate, the minimal polynomial exponent, the infimum and the order of the two bounds in (3). |
| [Finding](#finding) | [Integral multiple](../../claims/Yin_C_G1008_v7.md#multiple) | I checked the exterior norm at each dimension, the leading coefficient, the lattice difference and the error in (4). |
| [Finding](#finding) | [Hankel determinant](../../claims/Yin_C_G1008_v7.md#hankel) | I checked the support threshold, factorization (5), exact orders at all roots and integral divisibility. |
| [Finding](#finding) | [Binary forms](../../claims/Yin_C_G1008_v7.md#equations) | I checked the signed bit sums, distinct copies, zero forms, unit diagonal and determinant under elimination. |
| [Finding](#finding) | [Digit multiplication](../../claims/Yin_C_G1008_v7.md#digits) | I checked (6) through (8), including overlapping source and successor groups, partial padding and the count per form. |
| [Finding](#finding) | [Matrix size](../../claims/Yin_C_G1008_v7.md#size) | I checked the strict digit cutoff, monomial placement, square system, remaining determinant and every error in (10). |
| [Finding](#finding) | [Signs and padding](../../claims/Yin_C_G1008_v7.md#signs) | I checked the two added rows and columns, determinant multiplier, exponent budgets and interpolation to every large size. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1008_v7.md#limits) | I checked the uniformity required of the pointwise upper bound and the role of the auxiliary equations. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the stated continuation of the unrestricted objective as context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the infimum and uniformity in (3) with the full polynomial domain and both alternatives. |
| [Finding](#finding) | [C1008 v4 statement](../../claims/Yin_C_G1008_v4.md#statement) | I checked the distinction between the ternary representation (5) and the support and order hypotheses in (7). |
| [Finding](#finding) | [Constant signs](../../claims/Yin_C_G1008_v4.md#signs) | I checked the nonsingular sign example for every size. |
| [Finding](#finding) | [Leading orders](../../claims/Yin_C_G1008_v4.md#orders) | I checked the local coordinate and falling factorial determinant in (12). |
| [Finding](#finding) | [Common polynomial](../../claims/Yin_C_G1008_v4.md#trigger) | I checked (7) for the actual nonzero support and the order of each root of the multiple. |
| [Finding](#finding) | [C1008 v4 decision](../../claims/Yin_C_G1008_v4.md#decision-tensor-and-wronskian) | I checked the selected sign and Wronskian arguments and the fixed review locator. |
| [Finding](#finding) | [R3035](Yin_R_G3035_v1.md#finding) | I compared its bindings for signs, (12) and (7) with the uses in v7 after forming my findings. |
| [Finding](#finding) | [C147 v227 lattice](../../claims/Yin_C_G0147_v227.md#lattice) | I compared the strict volume argument only, excluding the evaluation lattice covolume and rounding conclusions. |
| [Finding](#finding) | [C147 v227 decision](../../claims/Yin_C_G0147_v227.md#decision-integral-principal-parts) | I checked the selected lattice passage and its attribution for strict volume. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | I checked the scope recorded for the lattice difference and Fuk19. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1, §1, pp. 1–2 for the logarithmic integral against Haar probability. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, zero roots and circle singularities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2) at radius one with nonzero center value. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | I checked arXiv v2, pp. 1–2, Theorem 1.1 on the row Gram matrix with singleton blocks. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#symmetric) | I checked pp. 99–100, Theorem 5.36 over the integers for the coefficients of the polynomials on powers of the roots. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked pp. 162–163, Lemma III.6.11 and the removal of denominators for primitive factors and powers. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | I checked §1.3, pp. 10–11, the strict part of Theorem 1.3.1 and the general lattice formulation in Problem 1.13. |
| [Finding](#finding) | [Kra99](../../literature/pdf/Kra99--arxiv-v3.pdf#page=5) | I checked arXiv v3, §2.1, (2.1)–(2.2) for the Vandermonde and its monic polynomial variant used in C1008 v4. |
