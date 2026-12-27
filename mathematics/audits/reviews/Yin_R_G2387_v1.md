---
author: Yin
---

# Independent review of the content comparison and the scaled reciprocal derivative in C944 v13

## Finding

I found no mathematical gap in (1) or (2) for the stated sequences at each fixed $n\ge 1$.
The content comparison costs $n\delta_{\mathcal P}(K)$ before division by $n$, so the scaled height in (2) carries one copy of $\delta_{\mathcal P}(K)$.
The constant $c_n$ can be chosen independently of both integer scales.

I completed this review for Sheng Yin (Yin) at `2026-12-27T21:16` UTC as a separately delegated Codex reviewer in a fresh isolated context.
I had no role in developing the proof.
I checked the entire working [C944 v13](../../claims/Yin_C_G0944_v13.md#statement) with SHA-256 `6CEC3F7ACA79FE806ACBB79275D2ADDC060759A2A69DEE81C7789E4EA858120B`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and prior findings withheld.
I then checked the applicable decisions, source evidence and earlier independent findings against the arguments used here.
I used no development dialogue or author defense.

### The graph, heights and local tests

Integers $u,v$ with $uj+vq=1$ give $\beta=x^u y^v$, hence exactly $K=\mathbb Q(x,y)$.
The units satisfy $h(y)=qh(\beta)=O(L)$ and $h(x)=(j/q)h(y)=o(L)$, and the degree of $x$ is at least $D_*$ even as $j$ varies.
Coprimality gives polynomials $P_1,P_2\in\mathbb Q[Y]$ with $P_1U+P_2V=1$, and the identity persists over the algebraic closure.
Any factor of $F$ independent of $X$ divides both, and linearity in $X$ forces such a factor in any nontrivial factorization.
Thus $F$ is absolutely irreducible, with integer content one by the joint gcd.

I read the measure in the bound at line 75 as the total logarithmic measure $m$.
For a root $c$ of $P=U$ or $V$, the primitive integer minimal polynomial $P_c$ of $c$ divides $P$ in $\mathbb Z[Y]$.
The remaining nonzero integer factor has nonnegative log measure, so
$$
  [\mathbb Q(c):\mathbb Q]h(c)=m(P_c)\le m(P)
       \le \log\big((n+1)\|P\|_\infty\big)\le L+\log(n+1).
$$
This includes nonintegral roots and repeated roots.
The distinct centers form a stable set of size at most $2n$ in a Galois splitting field of degree at most $(2n)!$.

At a generic root of $F$, the value of $V$ is nonzero and $X=R(Y)$ makes $Y$ transcendental over the constants.
Separability and the nonzero constant row give $YF_Y\ne0$ there.
The value of $D$ is $V(Y)(qYR'(Y)-jR(Y))$, where the rational function in parentheses is nonzero at zero.
This verifies nonvanishing of both resultants in the setting of v10.
Their $2n$ columns are affine in $X$ with coefficients of size at most $(n+1)q\exp L$, giving degree at most $2n$ and log norm $O(L)$.
In particular $\log C_Q=O(L)$.

Choose the residue degrees of the $a_p$ above the threshold in v10 and at least $\lceil L\rceil$, using lifts of residue elements.
Reduction after coefficient normalization preserves the least valuations of the endpoints and both resultants.
The tested fibre therefore has $n$ simple nonzero roots.
At each root $\eta$ write $T_\eta=\eta R'(\eta)/R(\eta)$ and $s=v_p(q-j/T_\eta)$.
The leading factors cancel in the quotient of determinants, giving $v_p(Q)-v_p(A)=\sum_\eta v_p(q-j/T_\eta)$.
In the translated coordinate the sum of the residues of one integral class is bounded by the Gauss norm of the simple fractions, since the normalized outside factors are invertible modulo the monic class polynomial with integral inverse.
I used the closest center in $\mathcal C\cup\{0\}$, choosing zero whenever it ties for the minimum distance.
If the chosen center $c$ is nonzero, the relative depth is therefore $w=v_p(\eta-c)-v_p(\eta)>0$.
For $p\mid q$, the unit $j$ bounds the excess by $w$ when $v_p(q)>w$, and the class estimate bounds it by $v_p(q)+b$ otherwise, where $b=v_p((2n+2)!)$.
Replacing $w$ by the absolute depth before clipping costs at most $|v_p(\eta)|$.
For $p\nmid q$ this case costs at most $b$.

With zero as closest center the excess is nonpositive for $p\mid q$.
For unit $q$, excess $s>b$ forces a reduced monomial with $0<|e|\le n$ and $s\le v_p(qe-j)$.
Two such exponents would have difference of valuation greater than $b$ and magnitude at most $2n$, so every maximizing choice in v13 works.
The Taylor estimate through order $2n$ loses at most $b$ in division by the indices.
At unit radius inversion then gives $v_p(\lambda^2-1)\ge s-b$ for $\lambda=a_p\eta^{-e}$, and the separation of the two signs costs at most $v_p(2)\le b$.
At nonunit radius clearing the denominator costs at most $n|v_p(\eta)|$, and rescaling the Laurent powers costs at most $2n|v_p(\eta)|$ more.
At radius one the two resulting terms have unequal Gauss norms, one equal to one, so $s\le b+3n|v_p(\eta)|$.
These bounds fit the endpoint and factorial allowances of v10, including ties and residue characteristic two.

### Transfer and the discriminant

Every possible $n_p$ is positive and at most $(n+1)q$.
The product of $p^{m_p}$ divides $q\prod_{1\le |e|\le n}|qe-j|$ by comparing prime exponents separately.
Thus (3) bounds the total log modulus and each $n_p h(\beta)$ by a fixed multiple of $L$.
A clipping level can differ from $v_p(C_Q)$.
A zero level contributes zero contact.

For the endpoint application of v9 take the product of the two endpoint contents as modulus.
Its logarithm is at most $2L$.
Primitivity gives least coefficient valuation zero on the tested fibre, so factoring it and its reverse gives
$$
 \sum_\eta |v_p(\eta)|=v_p(F_0)+v_p(F_n).
$$
The right side is the clipping level for this application.
The list $Y,Y^{-1}$ detects the full absolute valuation at each tested root and gives zero at every actual embedding.
Consequently v9 (2) gives the sum of the two log contents divided by $n$ as $o(L)$.
The local difference outside $\mathcal P$ is $-v_p(A)\le0$.
Inside $\mathcal P$ the endpoint error in v10 is therefore $o(L)$ in total, and the factorial error is at most $2n\log((2n+2)!)$.
This proves (4).

The partition into the root list and one sign list per exponent has at most $2n+1$ parts.
For each nonempty part the product of its prime powers is admissible in v9 (2).
The Laurent exponents in the lists have magnitude at most $n$, and the root height bound controls every moving coefficient.
The coefficient action permutes each full list.
In v9 the average over the coefficient group of order $[E:\mathbb Q]$ separates it from the point embeddings even if $E$ intersects $K$.
Each embedding of $K$ has $[EK:K]$ extensions, and the group runs through every coefficient embedding once for each extension.
On the tested side each distinct generic image has its extension multiplicity.
The resulting weights per pair are $1/(d[E:\mathbb Q])$ and $1/(n[E:\mathbb Q])$.

The rescaling in v9 detects either sign of the discrepancy by selecting the primes before rescaling.
The extra prime avoids a product of log size $O(L)$ and has log size $o(L)$.
For the sublist minima the expected excess from cancellation is bounded by $1/(p-1)+m_p/\lceil L\rceil$ by integrating the one-coefficient congruence bound.
Its weighted sum is $o(L)$ by first cutting off finitely many small primes and then increasing the cutoff.
The inclusion-exclusion formula uses boundedly many minima to recover the maximum even when several centers coincide in reduction.
The weighted absolute error for the two means thus remains $o(L)$ after adding the parts.
Multiplication by $n$ gives exactly $n/d$ in (5), without matching individual tested roots to individual conjugates.

For $p\mid q$ the exponent is $q$ and the centers are the images of the same root set for every embedding.
For $p\nmid q$ the monomial evaluates to $(\sigma\beta)^{j-qe_p}$.
For a unit $t$ and a sign $\epsilon$, the identity $t^{-1}-\epsilon=-\epsilon(t-\epsilon)/t$ preserves even exact contact, giving the positive exponent $|qe_p-j|$.
Apply C901 v626 (2) once to the whole union $\mathcal P_+$ with center bound $2n$, degree parameter $D_*$ and a single constant covering both bounds in (3).
The required divisibility $p^{m_p}\mid n_p$ is exact.
The all-powers hypothesis also applies to the common multiple of torsion quotient orders in v626, so the discarded fraction of ordered pairs is at most $1/D_*$.
With $H=\sum m_p\log p=O(L)$ the bound for the squared excess is at most $2nH(H/D_*+cL/\sqrt{\log L})=o(L^2)$ for a fixed $c$.
A place of index $e$, residue degree $f$ and integer different exponent $t_0$ contributes $ef$ embeddings of weight $t_0/e$ each, giving $ft_0$ before division by $d$.
Thus the mean costs at most $\delta_{\mathcal P_+}(K)+o(L)$, proving (1) by monotonicity and (5).
Empty prime sets give zero sums throughout.

### The equation of the scaled inverse

Write $z=J/(BD_0)$.
The determinant for $G$ has partial degrees at most $2n$ in $X$ and $n$ in $Z$.
Over $\mathbb Q(X)$ elimination in the first block leaves multiplication on the quotient by $F$, so
$$
 G(X,Z)=F_n(X)^n\prod_{F(X,\eta)=0}(BZ D(X,\eta)-J)
$$
up to a fixed sign.
This polynomial identity retains the power $n$ when the second argument specializes to the constant $-J$.
Thus the top and bottom coefficients are $B^nQ$ and $(-J)^n F_n^n$ up to the common sign, and $Q\ne0$ gives exact degree $n$ in $Z$.

Any common nonconstant factor in $\mathbb Q[X]$ must divide $F_n^n$.
At its only possible zero $x_0=U_n/V_n$ the first polynomial is nonzero by coprimality and $n>0$.
Its degree may fall all the way to zero.
The second polynomial has leading coefficient $-BZjU_n\ne0$ over $\mathbb Q(Z)$.
Every finite root of the first polynomial is algebraic over $\mathbb Q$, so the second argument there still has constant coefficient $-J\ne0$ in $Z$.
For these coprime polynomials $f,g$, a relation $hf+kg=0$ forces $g\mid h$.
Since $\deg g=n$ and $\deg h<n$, both multipliers vanish.
This verifies injectivity at the drop and proves primitivity in $Z$ over $\mathbb Q[X]$.

The irreducible graph defines a separable extension of degree $n$ over $\mathbb Q(X)$.
All images of the generic inverse are defined by $Q\ne0$.
If its minimal polynomial has degree $r$, each conjugate occurs $a=n/r$ times by extension of embeddings.
Clearing its denominators and removing the common $X$-factor gives a primitive irreducible $G_1$.
Gauss's lemma makes $G_1^a$ primitive, so its proportionality factor with $G$ belongs to $\mathbb Q^\times$.
At $(x,z)$ both arguments of the determinant vanish at $y$, since $D_0\ne0$ and $BzD_0=J$.
Evaluation at $y$ annihilates the image of the specialized Sylvester map, hence $G(x,z)=0$ and $G_1(x,z)=0$.
This also covers coincident images and any further factorization on the specialized fibre.

The projective height cancels the rational scalar by the product formula.
Reduction of normalized polynomials proves multiplicativity at finite places.
At infinity the coefficient maximum of an $a$th power is bounded above and away from zero on each unit coefficient sphere by continuity and the absence of zero divisors.
Only finitely many degree boxes and powers occur, so the error is $O_n(1)$.
The local triangle inequalities give
$$
 h(D_0)\le L+\log q+h(x)+nh(y)+O_n(1),\qquad
 h(z)\le \log(JB)+h(D_0)=O(L).
$$
Here integrality of the coefficients handles the finite places and $j<q$ bounds the coefficient multipliers at infinity.
C944 v9 (1) applies to $G_1$ over $\mathbb Q$, with base degree tending to infinity and $h(x)=o(L)$.
For the upper estimate v8 excludes additional relations in any fixed box once the degree of $x$ exceeds the eliminant degree.
For the reverse estimate the same argument keeps both end strips nonvanishing at $(x,z)$, since $z\ne0$ and each strip has $Z$-degree below $r$.
With $N$ levels in $Z$, the product formula saves $N-2r+1$ powers of $z$ in v9.
After taking the input limit at fixed box sizes and then increasing the base width, the coefficient of $h_{\rm pr}(G_1)$ in the bound for $r h(z)$ tends to $(N-r)/(N-2r+1)$.
This tends to one as $N$ grows, and the upper estimate already gives $h_{\rm pr}(G_1)=O(L)$.
There are only finitely many possible degree pairs.
Multiplying $r h(z)+o(L)$ by $a\le n$ gives (7).

### Integer content and the remaining height

For $p\nmid B$ the top coefficient bounds the least valuation of $G$ by $v_p(Q)$ even if $p\mid J$.
For $p\mid B$ the constant coefficient bounds it by $n v_p(F_n)$ because $p\nmid J$.
Both bounds are nonnegative, giving $\log\operatorname{cont}G\le\log C_Q+o(L)$ by the endpoint estimate.
The top coefficient also gives $\log\|G\|_\infty\ge n\log B+\log\|Q\|_\infty$.
Consequently (7) yields
$$
 n(h(z)-\log B)\ge\log\|Q\|_\infty-\log C_Q-o(L).
$$
This allows $C_Q\mid J$ within the same coprimality and size requirements.

I checked both uses of v11 for the varying map.
The three fixed marks add three zeros to the $2n-2$ orders forced by ramification in the linearized system, including the reversed chart and poles.
A variation of degree at most $2n$ therefore vanishes, and the normalization kills scalar variation.
The formal perturbation and highest surviving parameter coefficient in the determinant give rational coordinate bounds polynomial in $\|A_{\rm prim}\|_\infty$ with degree depending only on $n$.
This gives $L\le C_n(1+h_{\rm pr}(A))$, including $n=1$.
On the regular disk the connected range of each log root modulus lies in a union of bounded total length, giving a uniform logarithmic derivative bound at its center.
The common leading factors cancel there, and $j/q\to0$ eventually makes all $n$ factors in the quotient of determinants at least $q/2$ in modulus.
Thus $\log\|Q\|_\infty\ge n\log q+\log\|A\|_\infty-O_n(1)$ for the full norms.

Adding $n\delta_{\mathcal P}(K)$ and applying (1) leaves $\log\|A\|_\infty-\log C_A=h_{\rm pr}(A)$ in addition to $n\log q$, up to $o(L)$.
Division by $n$ proves (2), since $h_{\rm pr}(A)\ge L/C_n-1$ allows $c_n=1/(2nC_n)$ eventually.
The starting index can depend on the sequence.
For a set $S\supseteq\mathcal P$, an upper bound $h(z)-\log B\le\delta_{S^c}(K)+o(L)$ at those same scales would give a left side in (2) at most $\delta_K+o(L)$ by disjointness.
Under $\delta_K\le\log q+o(L)$ this would contradict the positive linear gain.
Those upper bounds remain separate hypotheses.
This intermediate review gives no uniformity for increasing map degree and no Task verdict on the unrestricted total logarithmic Mahler measure problem.

### Earlier evidence and source scope

The selected input decisions identify the independent findings R2374, R2380, R2381, R2384 and R2383.
I checked the bindings at the actual uses below.
Through their last mathematical lines with one final newline, the bodies of C944 v8, v9, v11 and C901 v626 reproduce the hashes in R2374, R2380, R2384 and R2383 respectively.
The same comparison holds for C901 v618 and v623 in R2361 and R2376.
I used these findings only for their recorded inputs.

R2381 reviewed the earlier C944 v10 file with SHA-256 `3311EFA6C52EC6BD06004693666D8F60FB735D14B696859F237E88F5AB40CCEE`.
The current mathematical body through its last line with one newline has SHA-256 `F0FCE2E7E98DC21B2F884FA3198F569B0CD4CDD95746DF9672F709B2E7DA5076`.
The v10 decision records the in-place replacement of the Con26g citation at the root coordinate.
I checked the current proof directly.
Lifts of independent residues are independent over $\mathbb Q_p$ because a relation scaled to integral coefficients with one unit would give a nonzero residue relation.
The residue degree of the enlarged field is thus at most $n(2n)!$, and the tower law leaves the residue of $a_p$ of degree greater than $8n+8$ over its residue field.
This is the dimension argument already checked in R2381.
The earlier attribution objection is resolved at this use.

I found the local source evidence sufficient at the cited interfaces.
Den09 U001 records the univariate root formula as a consequence of Jensen's formula.
Smy08 (1) through (5) gives the explicit product and the degree divisor for absolute height, consistent with the clarified attribution in C345 v929.
The disputed height sentence in Den09 and the minimal-polynomial resultant issue in Smy08 play no role.
Hun74, Lemma III.6.11, applies to primitive products over the unique factorization domain $\mathbb Q[X]$.
The formal degree convention at specialization follows from the determinant calculation in v11.
For the discriminant I used the trace-dual and base-change evidence recorded in ND26 U002 and the different norm in Con26g, Theorem 4.8.
I accepted these source interfaces at the recorded inspection depth without reopening the original publications or independently auditing their proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v13 statement](../../claims/Yin_C_G0944_v13.md#statement) | I checked the fixed degree, moving data, all power degrees, scales, quantifiers and both conclusions. |
| [Finding](#finding) | [C944 v13 context](../../claims/Yin_C_G0944_v13.md#origin) | I identified the three inputs to the content comparison and the role of the primitive height. |
| [Finding](#finding) | [Prime tests](../../claims/Yin_C_G0944_v13.md#test) | I checked the field equality, graph, center heights, degrees, residue choices, lists and budgets in (3). |
| [Finding](#finding) | [Conjugates](../../claims/Yin_C_G0944_v13.md#transfer) | I checked (4), the factor in (5), the sign inversion and the single discriminant charge in (1). |
| [Finding](#finding) | [Inverse equation](../../claims/Yin_C_G0944_v13.md#equation) | I checked (6), the exceptional fibre, common factors, conjugate multiplicities, actual root and (7). |
| [Finding](#finding) | [Integer scales](../../claims/Yin_C_G0944_v13.md#cost) | I checked both prime cases, the surviving full norm, subtraction of content and the constant in (2). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0944_v13.md#limits) | I checked the conditional upper comparison and the restriction to fixed map degree. |
| [Finding](#finding) | [C944 v8](../../claims/Yin_C_G0944_v8.md#statement) | I checked the projective coefficient convention and the specialization of (2) to one base variable over the rationals. |
| [Finding](#finding) | [C944 v8 elimination](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the fixed box degree test and the order of the two box limits used in v9. |
| [Finding](#finding) | [C944 v9](../../claims/Yin_C_G0944_v9.md#statement) | I checked (1) at the irreducible inverse equation and (2) for the bounded stable lists with varying prime sets. |
| [Finding](#finding) | [C944 v9 reverse height](../../claims/Yin_C_G0944_v9.md#strips) | I checked the nonzero strips and the limiting coefficient for the scaled root. |
| [Finding](#finding) | [C944 v9 endpoints](../../claims/Yin_C_G0944_v9.md#ends) | I checked (3) using both absolute valuation contributions and the full clipping level. |
| [Finding](#finding) | [C944 v9 orbit](../../claims/Yin_C_G0944_v9.md#orbit) | I checked the equality of image multiplicities and specialization over the coefficient field. |
| [Finding](#finding) | [C944 v9 averages](../../claims/Yin_C_G0944_v9.md#scaling) | I checked the subset choices, auxiliary scaling and both weights for intersecting fields. |
| [Finding](#finding) | [C944 v9 maximum](../../claims/Yin_C_G0944_v9.md#several) | I checked the cancellation loss and inclusion and exclusion for the maximum. |
| [Finding](#finding) | [C944 v10](../../claims/Yin_C_G0944_v10.md#statement) | I checked (1) with the same resultants, threshold, exponents, clipping and factorial error. |
| [Finding](#finding) | [C944 v10 closest center](../../claims/Yin_C_G0944_v10.md#near) | I checked the tie rule and the conversion from relative depth to clipped absolute depth. |
| [Finding](#finding) | [C944 v10 root coordinate](../../claims/Yin_C_G0944_v10.md#coordinate) | I checked the current residue dimension argument, enlargement by the scale and the resulting degree test. |
| [Finding](#finding) | [C944 v10 inversion](../../claims/Yin_C_G0944_v10.md#orientation) | I checked both radii, the sign loss at two and the endpoint allowance. |
| [Finding](#finding) | [C944 v10 decision](../../claims/Yin_C_G0944_v10.md#decision-excess-of-the-derivative-resultant) | I checked the recorded attribution correction against the present text and the earlier review. |
| [Finding](#finding) | [C944 v11](../../claims/Yin_C_G0944_v11.md#statement) | I checked (1) for the primitive height and (2) for the full norms at the eventual ratio threshold. |
| [Finding](#finding) | [C944 v11 coefficient bound](../../claims/Yin_C_G0944_v11.md#elimination) | I checked the formal lift, determinant specialization and rational denominators in the height estimate. |
| [Finding](#finding) | [C944 v11 Sylvester map](../../claims/Yin_C_G0944_v11.md#values) | I checked the leading power in (4), the degree convention and specialization at a drop. |
| [Finding](#finding) | [C944 v11 comparison](../../claims/Yin_C_G0944_v11.md#comparison) | I checked the common regular fibre and uniform lower bound for each factor. |
| [Finding](#finding) | [C901 v626](../../claims/Yin_C_G0901_v626.md#statement) | I checked (2) for one exponent per prime with common centers, bounded total logarithm and all power degrees. |
| [Finding](#finding) | [C901 v626 quotient orders](../../claims/Yin_C_G0901_v626.md#ratios) | I checked the all-powers condition for the omitted pairs and the height budget for reduced exponents. |
| [Finding](#finding) | [C901 v626 discriminant](../../claims/Yin_C_G0901_v626.md#average) | I checked the excess estimate and local embedding multiplicities in the actual field. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the root product and absolute height in math/0701397v2, pages 322 to 323, including the leading coefficient. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Jensen consequence and logarithmic integrability recorded for arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Den09 height correction](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked the missing degree factor against the root bound used in v13. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the recorded content law on pages 162 to 163 over a unique factorization domain. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the ordinary root product convention in Section 2 of arXiv 2610.33631v1 used in v11. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the boundary-zero convention in the centered formula (1.2) used for the height input. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from ideal order to valuation with $v_p(p)=1$ in the height weights. |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the inverse trace-dual convention used by v626. |
| [Finding](#finding) | [ND26 U002 base change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the recorded unramified field factor and local degree formulas used by v626. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the different norm in Theorem 4.8 and the limits of this locator for the residue field argument. |
| [Finding](#finding) | [R2374](Yin_R_G2374_v1.md#finding) | I matched the v8 height and elimination bindings and the reviewed body. |
| [Finding](#finding) | [R2380](Yin_R_G2380_v1.md#finding) | I matched the v9 height, contact and endpoint bindings and the reviewed body. |
| [Finding](#finding) | [R2381](Yin_R_G2381_v1.md#finding) | I checked the v10 local comparison bindings and the independent dimension check on the earlier input. |
| [Finding](#finding) | [R2384](Yin_R_G2384_v1.md#finding) | I matched the v11 determinant, primitive height and full norm bindings and the reviewed body. |
| [Finding](#finding) | [R2383](Yin_R_G2383_v1.md#finding) | I matched the v626 local, quotient and average bindings through (2) and the reviewed body. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I checked the earlier v618 local congruence and derivative bindings used by v626. |
| [Finding](#finding) | [R2376](Yin_R_G2376_v1.md#finding) | I checked the v623 trace-dual, pair and local multiplicity bindings used by v626. |
| [Finding](#finding) | [C345 v929 attribution](../../claims/Yin_C_G0345_v929.md#sources) | I checked the distinction between the explicit root formula and its derivation from Jensen. |
| [Finding](#finding) | [R1808](Yin_R_G1808_v1.md#finding) | I checked the recorded source clarification for the univariate root formula. |
| [Finding](#finding) | [G0001 continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | I checked the cited assignment context only. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the fixed degree conclusion with the unrestricted question about total log measure. |
