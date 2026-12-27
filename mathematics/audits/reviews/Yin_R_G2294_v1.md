---
author: Yin
---

# Independent review of the two recurrence intervals in C933 v169

## Finding

At 2026-12-27T10:14 UTC I found no mathematical gap in the [statement and proof of C933 v169](../../claims/Yin_C_G0933_v169.md#statement), including (1) through (3) and their stated consequences.
I reviewed the entire working file for Sheng Yin at SHA-256 `2827CD237F96D9787A802AE0B1F664B9DB4E8FFB5DF1F4574CE35E76A450A859`.
I was an isolated agent with no role in developing the argument.
I first checked the candidate and the mathematical passages of its inputs with Claim histories withheld.
I then compared the relevant decisions, source inspection evidence and earlier findings with the interfaces used here.
I received no proposer dialogue or defense.
This finding covers the intermediate estimate and makes no Task completion judgment.

### Normalization and prediction

The monic root formula gives $\mu=\sum_{|\alpha|>1}\log|\alpha|$ and bounds the coefficient at index $j$ in modulus by $e^\mu\binom dj$.
Finiteness in bounded degree therefore forces $d\to\infty$.
Irreducibility in characteristic zero gives simple roots, and one torsion root would force measure zero.
Conjugation and inversion give precisely $fd/2$ exterior roots with distinct partners $1/\bar\alpha$ on their respective rays.
The positive measure implies $f>0$.

The power basis identifies multiplication by $X$ with the integral matrix $T$ of determinant $(-1)^d P(0)$.
Every interval of length at least $d$ contains a translated basis, and translating its Gram matrix by congruence with an integral power of $T$ preserves the determinant.
The formula $v_i^{\mathsf T}x$ agrees with the initial entries and obeys the recurrence in both directions.

For the remainder matrix $[I\ C]$ of length $l$, the graph columns with blocks $-C,I_{l-d}$ and the $l-d$ shifts of $P$ are integral bases of the same kernel by monic division.
Their Gram determinants coincide and equal $\det(I+C^{\mathsf T}C)=D_l$, including the empty determinant at $l=d$.
Appending a shift gives the squared least residual for a monic multiplier of degree $t-d$.
Multiplication by $X$ preserves its norm and proves nonincrease.
Computing the same determinant ratio by projecting the first shift against the later ones gives the constant-term-one prediction convention in C345 v989.
The real Gram matrix gives the same minimum over complex coefficients.
Reflecting each exterior factor $X-\alpha$ to $1-\bar\alpha X$ preserves the circle norm and gives leading coefficient of modulus $e^\mu$ for the monic multiplier calculation.
Thus $c(t)\ge e^{2\mu}$.

For width $t-d$, monotonicity gives $c(t)^{t+1-d}\le D_{t+1}$.
The squared evaluation row lengths in $V_{t+1}$ bound its Gram determinant by $(t+1)^d e^{2t\mu}$.
Dividing by $|\det V_d|^2=|\operatorname{disc}P|\ge1$ and subtracting $2\mu$ after division of the logarithm by $t+1-d$ gives exactly (4).
This checks the width substitution even at $t=d$.

### Successive row distances and the product

Evaluation gives $V_l=V_d[v_0\ \cdots\ v_{l-1}]$, so the Gram determinant ratio uses the same ordering at both lengths.
Orthogonalizing the conjugate rows identifies each distance with the norm of evaluation on coefficient columns annihilated by all preceding rows.
All distances are positive since the first $d$ columns have full rank.
The product of a short maximizer and $H(X^d)$ has degree at most $qd-1$ and norm equal to the product of the norms by disjoint coefficient blocks.
The unconstrained norm of evaluation on $H$ gives (6).

For the row at $\beta=1/\bar\alpha$, deleting just the condition at $\alpha$ keeps every other preceding condition in $\delta_d^-(\beta)$.
Division of any admissible short polynomial by $X-\alpha$ preserves those conditions because the roots are distinct.
The first $d$ coefficients of the reciprocal series are $-\alpha^{-j-1}$ for $0\le j<d$.
Their absolute sum is at most $d$, and the corresponding truncated convolution contains the whole quotient of degree at most $d-2$.
The triangle inequality on coefficient vectors gives (7) in the required upper-bound direction.
For the long row a maximizer with that one condition deleted still vanishes at all the other preceding roots.
Imposing $H(\alpha^d)=0$ restores the missing condition without affecting the norm product.
No angular separation or lower bound for $\delta_d^-(\beta)$ enters the comparison.

With $u=d\log|\alpha|$, the cross inner product at the powered pair is $q$ because $\alpha\bar\beta=1$.
The product of the two row norms is $e^{(q-1)u}A_q(u)$.
The mean of $(2j-q+1)^2$ over $0\le j<q$ is $(q^2-1)/3$, so the hyperbolic cosine bound gives a normalized inner product at most $(1+q^2u^2/8)^{-1}$ for $q\ge2$.
For $z\ge0$, concavity on $[0,1]$ and monotonicity give $1-(1+z/8)^{-2}\ge(17/81)\min(1,z)$.
The constrained squared norm at $\beta^d$ therefore retains at least this fraction of $A_q(u)$ with $z=q^2u^2$.
For $0<u\le1$, division by the square of $d|\alpha-\beta|=2d\sinh(u/d)\le4u$ gives a gain of order at least $\min(q,1/u)^2$.
For $u>1$ the original estimate (6) suffices since $w=1$.
This proves (8) even with arbitrarily many earlier rows.

For $u\le1$ the first $\lfloor w\rfloor\ge w/2$ terms of $A_q(u)$ are each at least $e^{-2}$, and for $u>1$ its first term suffices.
The exterior row supplies $e^{2(q-1)u}A_q(u)$, so each pair contributes at least an absolute constant times $e^{2(q-1)u}w^4$.
Every remaining row contributes at least $q$.
The sum of the exterior $u$ is $d\mu$, giving exact cancellation in $\Gamma_{qd}$.
The geometric mean of the $w$ is at least the reciprocal of the arithmetic mean of $u+1/q$, hence at least $f/(3\mu)$ for $q\ge B$.
Taking the $d$-th root raises the pair constant to $f/2$ and the mean of the $w$ to $2f$.
The factor $(f/3)^{2f}$ extends positively to $f=0$ and stays bounded below on $[0,1]$.
This gives (5) uniformly, including $f=1$ and sequences with $f\to0$.

### The two shifted observations and their determinant

For each $0\le j<r$ the left observations run from $-L+j$ to $-r+j\le-1$ and the right observations run from $M+j$ through $M+t-1+j\le M+L-1$.
Both lists have length $t=L-r+1\ge d$.
Each shift costs at most the original energy, so the sum over shifts costs at most $r\mathcal E_{L,M}$.
For fixed $h=y-x$, the proposed minimizing vectors have difference $(G_+^{-1}+G_-^{-1})Jh=h$ and weighted sum $G_-x+G_+y=0$.
A common increment adds just its quadratic form for $G_-+G_+$.
The minimum is $h^{\mathsf T}Jh$ with coefficient one.

Singularity of the integral $K$ would give a rational kernel vector and a nonzero polynomial of degree below $d$ annihilating $k$ at $d$ consecutive starts.
The recurrence then gives annihilation everywhere, and coprimality with $P$ forces $k=0$ by Bézout's identity.
Rowwise propagation gives $h_j=Kv_j$.
Thus the summed minimum is the trace of $J^{1/2}K G([0,r-1])K^{\mathsf T}J^{1/2}$, a positive definite matrix of determinant $\det J\,|\det K|^2D_r$.
The eigenvalue inequality gives the factor $d/r$ in (9).

Factoring the inverse sum as $G_-^{-1}(G_-+G_+)G_+^{-1}$ gives $\det J=D_t^2/\det(G_-+G_+)$ without a commutativity assumption.
The two disjoint intervals omit $M+r-1$ sites in their hull, also when $M=0$.
Adding the missing positive semidefinite terms increases the determinant weakly by positive definite congruence.
This gives the denominator $D_{2t+M+r-1}$ in (9).
For $d\le u\le t$ the upper ratio from $t$ to the hull has $t+M+r-1$ factors at most $c(t)$ and the lower ratio from $u$ to $t$ has $t-u$ factors at least $c(t)$.
The resulting lower bound for the quotient is $D_rD_u c(t)^{-(u+M+r-1)}$.
In the exponential the remaining coefficient of $2\mu/d$ is $(r-d)+(u-d)-(u+M+r-1)=1-2d-M$, proving (10).

### Uniform losses and consequences

Voutier's Corollary 2 applies to a nonzero nontorsion root of degree $d\ge2$ with primitive minimal polynomial $P$ and $d h(\alpha)=\mu$.
It gives $B<\log^3(3d)/2$.
Writing $L=dBb$, the hypothesis gives $b/\log(3d)\to\infty$, hence $\mathcal B_L/B=b/\log(2dBb)\to\infty$ even for unbounded growth of $b$.
Consequently $r=d\lceil B\rceil=o(L)$ and $u=d\lfloor\mathcal B_L\rfloor=o(L)$ satisfy $d\le r\le u\le t$ eventually.
Both multiples have quotient at least $B$ and at least two.

An explicit uniform choice for the error in the coefficient of $M$ is
$$
\varepsilon(d,\mu,L)=
\frac{d\log(t+1)+2(d-1)\mu}{(t+1-d)\mu}.
$$
It bounds $\delta_t/\mu$ from above and tends to zero since $t\sim L$ and $B/\mathcal B_L\to0$.
The substitution weakens the lower bound for every $M\ge0$ simultaneously.
Also $(u+r)\delta_t/d=O(1)$ and $2\mu(2d-1)/d\le4$ eventually.
The floors and ceilings cost absolute factors since $0\le1-f\le1$.
The powers of $B$ from $d/r$ and the two uses of (5) sum to $-1+(1-f)+4f=3f$.
This proves (1).

After multiplication by $\mu$, the length and measure factors are the weighted geometric mean of $\mathcal B_L/B$ and $B^2$.
Both diverge, $|\det K|\ge1$, and the exponential stays bounded below for $M=O(d/\mu)$.
At $L\ge d\log^{10}(3d)$, monotonicity of $L/\log(2L)$ gives $\mathcal B_L\gg\log^9(3d)\gg B^3$, proving (2).
For energy $O(B)$ this forces $(2+\varepsilon)M\mu/d\ge2\log B-O(1)$, giving the stated necessary lower bound for $M$.

### The impulse, determinant and support

A monomial shift preserves every coefficient autocorrelation and multiplies the root product by a unit of absolute value one.
In the integral quotient $X$ is invertible, so $F(T)$ is integral even for Laurent support.
Evaluation diagonalizes it with eigenvalues $F(\beta)$, all nonzero by irreducibility and $P\nmid F$ after clearing a monomial.
This proves the assertion about $J(F)$.

For support in $[1-g,0]$, $F(S)e_0$ has entry $[X^{-i}]F$ at $i$.
The recurrence at zero gives $c_0=-1$, and cutting off through zero leaves the leading contribution $c_d=1$ at start zero and zero residual at every other start.
In particular the impulse has positive sign.
As a check on orientation, interpolation of $X^j$ for $0\le j<d$ and comparison of the coefficient at $d-1$ give
$$
 c_i=\sum_{P(\beta)=0}\frac{\beta^{i-1}}{P'(\beta)},\qquad
 (F(S)c)_i=\sum_{P(\beta)=0}\frac{\beta^{i-1}F(\beta)}{P'(\beta)} .
$$
The first sum has the prescribed values at $1,\ldots,d$ and satisfies the bilateral recurrence, which proves the identity at every integer.
For a root $\alpha$ the second sum is $\operatorname{Tr}_{\mathbb Q(\alpha)/\mathbb Q}(\alpha^{i-1}F(\alpha)/P'(\alpha))$, as required by the forward shift.

The homogeneous left extension agrees with $y$ through $d-1$ because all negative starts have zero forcing.
The right extension agrees from $g$ onward for the same reason at starts at least $g$.
Every exponent of the shifted $F$ is nonpositive, so $F(S)c^+$ vanishes through $d-1$ and equals $y-a$ by equal forcing and initial data.
For $i\ge g$ every index used is at least $i+1-g\ge1$, where $c^+=c$.
Hence $b-a=F(S)c$ everywhere by uniqueness, and the jump is integral by the unit end coefficients.

For $H=(c_{i+j})_{0\le i,j<d}$ the matrix $T^{\mathsf T}H$ has entries $c_{i+j+1}$.
Reversing the columns makes it unit lower triangular, so $|\det H|=1$.
The same state transition in each column gives $K=F(T^{\mathsf T})H$ and $|\det K|=J(F)$.
In particular the jump is nonzero.

For a length $N$ window starting at $s$, the shifted coefficient matrix of $P$ has full row rank and maps $y$ to the forcing list of length $N-d$.
Projection onto its row space gives the inverse Gram quadratic form of C933 v167, equation (5).
Writing $F=\sum c'_j X^j$, substitution $v=-s-i-j$ in $c'_{-s-i}c'_{-s-j}$ interchanges the autocorrelation factors.
Only finitely many starts contribute, and division by $N$ gives exactly $\mathcal Q_N(F)$.
This identity uses only $N>d$.

With $L=\lfloor N/8\rfloor$ the containing starts are $g+L-N\le s\le-L$.
There are $N-g-2L+1\ge N/4$ of them for every $1\le g\le N/2$, including a single occupied exponent and the upper endpoint when integral.
The best fit on each window extends bilaterally, so subtracting it from both ends preserves the same jump and leaves the two observed portions of the residual.
Applying (1) to each window and averaging retains an absolute positive factor.
Here $L\sim N/8$, $\mathcal B_L\gg\mathcal B_N$, and $\varepsilon(d,\mu,\lfloor N/8\rfloor)$ is independent of $g$ and $F$.
For the long-window simplification one uses $\mathcal B_N\gg B^3$ directly at the stated threshold on $N$.
This proves (3) with the full asserted uniformity.

### Source evidence and scope

I checked the total logarithm against Den09, arXiv 0905.0604v1, Section 1, pp. 1–2, through the cited source audit.
The questioned height wording there plays no role.
I accept Vou96, author manuscript, Section 1, Corollary 2, pp. 1, 3–4, at the statement scope of its cited inspection.
I found the source evidence adequate for these uses and did not independently audit the original source proofs.
I checked the proved decisions of C933 v66, C345 v989, C933 v167 and C933 v35 and the corresponding portions of R2008, R2286, R2292 and R1890 after my initial mathematical checks.
The comparisons with arbitrary-span divergence and shrinking records supply context only.
The estimate allows attenuation for a long middle, and (3) retains its span restriction.
This review establishes no construction or exclusion of shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v169 method](../../claims/Yin_C_G0933_v169.md#origin) | I checked how successive projections account for cancellation within the observed intervals. |
| [Finding](#finding) | [C933 v169 statement](../../claims/Yin_C_G0933_v169.md#statement) | I checked the hypotheses, all quantifiers and conclusions of (1) through (3), including the scaled consequences. |
| [Finding](#finding) | [C933 v169 remainder matrices](../../claims/Yin_C_G0933_v169.md#gram) | I checked the bilateral observations, interval determinant, prediction ratio and (4). |
| [Finding](#finding) | [C933 v169 successive distances](../../claims/Yin_C_G0933_v169.md#rows) | I checked (6) through (8) with all preceding constraints, the two powered rows and uniform constants. |
| [Finding](#finding) | [C933 v169 pair product](../../claims/Yin_C_G0933_v169.md#product) | I checked the fourth power gain, cancellation, geometric mean and uniformity in (5). |
| [Finding](#finding) | [C933 v169 parallel sum](../../claims/Yin_C_G0933_v169.md#split) | I checked both shifted ranges, the minimum, invertibility of the jump matrix, the trace and the hull in (9). |
| [Finding](#finding) | [C933 v169 lengths](../../claims/Yin_C_G0933_v169.md#parameters) | I checked (10), both rounded lengths, uniform losses and the necessary length of the middle. |
| [Finding](#finding) | [C933 v169 forcing](../../claims/Yin_C_G0933_v169.md#forcing) | I checked the sign and orientation, both extensions, Hankel determinant, residual sum, support and long-window estimate. |
| [Finding](#finding) | [C933 v169 scope](../../claims/Yin_C_G0933_v169.md#limits) | I checked the limits of the conclusions for long middles and the absence of a record exclusion. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the logarithm, total root formula and treatment of unit-circle roots. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 with the degree of a root and total measure equal to degree times height. |
| [Finding](#finding) | [C933 v66 Gram identity](../../claims/Yin_C_G0933_v66.md#gram) | I checked the two integral bases, determinant, squared prediction ratio, monotonicity and reflection. |
| [Finding](#finding) | [C345 v989 prediction](../../claims/Yin_C_G0345_v989.md#statement) | I matched the hypotheses, width and determinant indexing of (4) with the required logarithmic bound. |
| [Finding](#finding) | [C345 v989 normal equations](../../claims/Yin_C_G0345_v989.md#equations) | I checked the constant coefficient normalization of the prediction minimum. |
| [Finding](#finding) | [C345 v989 volume](../../claims/Yin_C_G0345_v989.md#width) | I checked the evaluation determinant upper bound at one more shift and the discriminant term. |
| [Finding](#finding) | [C933 v167 inverse Gram cost](../../claims/Yin_C_G0933_v167.md#statement) | I checked the cost at arbitrary window length and the separate range of the arbitrary-span comparison. |
| [Finding](#finding) | [C933 v167 projection](../../claims/Yin_C_G0933_v167.md#scales) | I checked the line identity (5), reversed coefficients, normalization and bilateral extension without a length threshold beyond degree. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the meaning of strict degree records in the final limitation. |
| [Finding](#finding) | [R2008](Yin_R_G2008_v1.md#finding) | I compared the prior coverage of the integral kernel and prediction ratio with the use of C933 v66. |
| [Finding](#finding) | [R2286](Yin_R_G2286_v1.md#finding) | I compared the prior coverage of prediction and the width inequality with the use of C345 v989. |
| [Finding](#finding) | [R2292](Yin_R_G2292_v1.md#finding) | I compared the prior coverage of the residual projection and autocorrelation with the use of C933 v167. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the prior scope for the record comparison in C933 v35. |
