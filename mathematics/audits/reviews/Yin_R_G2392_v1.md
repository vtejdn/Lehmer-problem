---
author: Yin
---

# Independent review of the logarithmic slope bound on a plane curve

## Finding

I found no mathematical gap in (1) of Yin_C_G0944_v16 or in the construction and bounds for the sets of constants.
Every maximizing pair at a given prime works for all the generic roots over the chosen Gauss field.
The nearest constant and the auxiliary extension used to realize its distance may depend on the root.

I performed this review at 2026-12-27T21:32 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the entire working candidate with SHA-256 `BC43D50C70B09FECC5BBEC0104BD9B2D562FCAD2298018938D82CDEAF0CBF50E`.
I first examined the candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
I formed my findings before consulting the fixed input decisions, earlier reviews and source assessments.
I received no proof discussion or author defense.
I checked the reasoning below independently and used the earlier findings to compare versions and scopes.

### The rational equation and the constants

The rank condition gives positive partial degrees and at least three terms.
Irreducibility over $\mathbb Q$ gives primitivity in $Y$ over $\mathbb Q[X]$ and excludes a factor $Y$.
Thus $F$ up to leading coefficient is the minimal polynomial over $\mathbb Q(X)$ of each chosen root, even on a component obtained by extending the constants or completing.
The nonzero constant coefficient in $Y$ and separability persist under these field inclusions.
This justifies division by $\eta F_Y(X,\eta)$ and the displayed implicit derivative.

Write $d=\deg_Y F$ and $a_d=[Y^d]F$.
The block calculation in v11 uses equal formal degrees.
Here the Sylvester map uses $l$ columns from $F$ and $d$ from $G=X^{m_-}T-X^{m_+}Y^l$.
Eliminating the top $l$ rows gives the factor $a_d^l$ and leaves multiplication by $G$ modulo $F$.
Evaluation at the $d$ distinct roots diagonalizes that multiplication, giving
$$
P(X,T)=a_d^l\prod_{F(X,y)=0}(X^{m_-}T-X^{m_+}y^l).
$$
Hence $P(X,Z)=0$ and the leading coefficient in $T$ is $a_d^l X^{d m_-}\ne0$ for either sign of $m$, including $m=0$.
The determinant bounds its $X$ degree by $lb+d|m|\le 2b^2$ and each coefficient by $(d+l)!(b+1)^l\exp(lH)$.
These estimates apply even if some character values coincide.

If $Z$ were algebraic over $E$, transcendence of $X$ over $E(Z)$ would force every $g_i(Z)$ to vanish.
At least one $g_i$ is nonzero, so $Z$ would be algebraic over $\mathbb Q$.
Substituting the character into its rational minimal polynomial gives a nonzero Laurent polynomial since $l>0$.
After clearing monomials, divisibility over $\mathbb Q(X)$ descends to $\mathbb Q[X,Y]$ by primitivity.
Indeed any irreducible factor of a least common denominator of the quotient would give a product of two nonzero polynomials equal to zero after reduction modulo that factor.
For the weight $la-mc$ on $X^aY^c$, the extreme parts of a product are products of the corresponding nonzero extreme parts.
The character polynomial has width zero and $F$ has positive width by affine rank two.
This excludes divisibility for every root, including when $F$ fails to be absolutely irreducible.

The product of the nonconstant $g_i$ has degree at most $b(2b^2+1)$.
Its distinct roots form a Galois-stable set, and the splitting group acts faithfully on them.
Adjoining zero changes no field.
For a root $\alpha$ of such a $g_i$, its primitive integral minimal polynomial $A$ divides $g_i$ integrally.
The root formula gives nonnegative logarithmic measure for the nonzero integral cofactor, and the circle supremum is bounded by the coefficient sum.
Consequently
$$
h_{\rm abs}(\alpha)=\frac{m(A)}{\deg A}\le m(g_i)\le\log\sum_k |[T^k]g_i|=O_b(1+H).
$$
This includes nonmonic factors, and zero has height zero.
The construction is independent of the prime, the embedding and $q,j$.

By transcendence of $Z$, the polynomial $P(W,Z)$ in $W$ over $E(Z)$ is nonzero and vanishes at $W=X$.
Adjoining $X$ thus has degree at most $2b^2$, and $\eta^l=X^{-m}Z$ bounds the next degree by $l$.
The degree over $E(X)$ is at most $d$.
These bounds hold over every finite enlargement of $E$.

### The two Gauss estimates

I checked v15 on the completion of $E(X,\eta)$ at the chosen valuation.
The local degree is the degree of the corresponding irreducible factor over the completed base, hence at most the degree before completion.
In the power basis of the local factor we can approximate each coefficient by elements of the rational function field, so the image of the original field is dense.
The norm construction in v15 permits imperfect residue fields.
If both endpoint coefficients vanish in the normalized reduction of a minimal polynomial, the coprime factors $T^r,Q$ lift by solving modulo $T^r$ and then dividing by $T^r$.
Allowing the complementary correction degree up to the original degree minus $r$ handles degree loss.
The endpoint test gives the ultrametric inequality for $|N(x)|^{1/n}$ in degree $n$.
For $x\ne0$, applying the unit ball test to $x^n/N(x)$ and its inverse gives uniqueness.
The trace dual basis gives completeness and bounds the derivation using the contraction on the rational Gauss field.
Separability gives the unique extension of the derivation and commutation with embeddings.

For the derivative estimate in v15, boundedness and discreteness give a maximum of $|\delta z|/|z|$ over nonzero $z$.
For an extremizer $z$ of least degree $e$, the subgroup moving $z$ by less than $|e||z|$ contains its stabilizer.
The orbit size divides $e$, so averaging the distinct images gives a difference from $z$ of modulus less than $|z|$ even when $p$ divides the orbit size.
The average belongs to the field generated by $z$ because the stabilizer fixes it.
The extremal bound on that difference preserves both norms in the ratio.
An orbit of size greater than one would lower the degree.
Thus each conjugate difference in the minimal polynomial derivative has modulus at least $|e||z|$.
The coefficient derivative has modulus at most $|z|^e$ at $z$ by the symmetric sum bounds.
This gives loss $(e-1)v_p(e)\le(n-1)v_p(n)$ since $e\mid n$.

In v16 the two local degrees are bounded by $b$ and $2b^3$ once the common Gauss restriction is established.
For each actual degree $n\le B$, both $(n-1)v_p(n)$ and $v_p(n)$ are at most $u=Bv_p(B!)$.
This comparison also applies after enlarging the constants, without any monotonicity assumption on the loss as the degree changes.
In particular the first estimate gives (3) on the field of a single root.
I read $b$ as an integral degree bound in the factorials.
For real $b\ge1$, taking its floor throughout leaves the allowed degrees, integer pairs and condition on $q$ unchanged.

### The choice at each prime

Coprimality and $q>b$ force every $\lambda_{m,l}$ to be nonzero and the weights $w_i$ to be distinct.
The set contains $(0,1)$, so a finite maximum exists.
If $q-j\kappa=0$, the same rational divisibility argument applies to $qYF_Y+jXF_X$.
Its coefficients are those of $F$ multiplied by the distinct $w_i$.
It is nonzero and its partial degrees force any quotient by $F$ to be constant, which is impossible.

Suppose $s>8hu$.
When $p\mid j$, the unit $q$ forces $v(j\kappa)=0$, giving $v_p(j)\le u$ by (3).
The same bound holds for a unit $j$.
For $E_{k,i}=\Theta^kT_i-w_i^kT_i$, the product rule and constancy of $w_i$ give
$$
E_{1,i}=-b_i(q-j\kappa)T_i,\qquad
E_{k+1,i}=\Theta E_{k,i}+w_i^k E_{1,i}.
$$
Each differentiation loses at most $u$, even when a weight or exponent is zero.
Thus the power sums through order $h-1$ have valuation at least $\min_\nu v(T_\nu)+s-(h-2)u$, with order zero vanishing exactly.
For a minimizing $i$, the integral coefficients of $\prod_{\nu\ne i}(W-w_\nu)$ preserve this bound and leave $T_i\prod_{\nu\ne i}(w_i-w_\nu)$.
Cancelling $v(T_i)$ gives (4).

If all differences had valuation at most $6u$, (4) would give $s\le(7h-8)u$.
A difference with equal second exponents has valuation at most $v_p(j)+v_p(a_i-a_\nu)\le2u$.
A difference of valuation greater than $6u$ therefore has nonzero second exponent difference.
Its positive gcd with the first exponent difference is at most $b$, so division loses at most $u$.
Changing sign to make the second entry positive gives an admissible pair, including $(0,1)$ when the first difference vanishes.
This proves $t>5u$ for the maximum fixed before choosing the root.
The argument uses only this lower bound on the maximum and allows every tie.

### The common valuation and the distance

The nearest distance valuation $r$ is finite and at least $v(Z)$ because zero is available.
The value group in a finite extension of the completed Gauss field lies in a rational multiple of $\mathbb Z$, so a finite constant extension supplies $\rho$ even for negative $r$.
The new residue constants are algebraic over the old ones, preserving transcendence of $\bar X$.
On the compositum the derivation kills the new constants and agrees on the original field by separability and continuity.

For every factor indexed by $c'$, the ultrametric inequality gives the minimum of $v(c-c')$ and $r$ when these differ.
In a tie, a strict increase would contradict maximality of $r$.
Thus evaluation at $U$ preserves the Gauss norm of every nonzero $g_i(c+\rho T)$ by multiplicativity, including multiplicities and constant factors.
Dividing by one coefficient of minimum valuation across all polynomials makes every coefficient integral and leaves at least one evaluated polynomial nonzero on reduction.
If $\bar U$ were algebraic, the reduced relation would annihilate $\bar X$ by a nonzero polynomial over an algebraic extension of the residue constants.
This contradicts transcendence.
A unit of transcendental reduction gives the Gauss valuation by scaling and reducing each polynomial.

Now $E(U)=E(Z)$ and the same valuation works for $X$ and $U$.
With $A=D_X(U)/U$, the derivation $D_X-A D_U$ kills $E(U)$ and its separable extension.
Evaluation at $X$ gives $A^{-1}=D_U(X)/X$.
The derivative bound for the $U$ projection therefore gives $v(\delta U)=v(A)\le u$.
Together with $j\delta Z/Z=\lambda-l(q-j\kappa)$ this yields
$$
\min(t,s)\le v_p(j)+v(\delta Z)-v(Z)\le 2u+r-v(Z).
$$
Hence $r-v(Z)>3u$, including when $u=0$, and $c$ is nonzero with $v(c)=v(Z)$.

### Trace and clipping

I checked the constant obstruction in v15 for arbitrary pole orders.
For rational $g$ and a nonzero constant $a$, the simple coefficients of $g'-a/X$ in the open unit disc sum to $-a$.
After clearing poles, monic remainder modulo the inside factor and inversion of the outside factor on that quotient are contractions.
The latter has invertible reduction modulo the power of $X$ since the normalized outside factor has unit constant term.
Only simple fractions contribute to the highest possible remainder coefficient, giving $|\delta g-a|\ge |a|$.
Continuity extends this bound to the completed base.
Trace commutation and isometry of embeddings then give $|\delta Z-a|\ge|\delta\operatorname{Tr}Z-na|\ge|na|$ in the chosen local extension of degree $n\le b$.

For $a=(\lambda/j)c$, subtracting $v(a)$ from the valuations of $(\lambda/j)(Z-c)$ and $-(l/j)Z(q-j\kappa)$ gives $r-v(Z)$ and $v_p(l)+s-t$, respectively.
If $s>t+u$, both differences exceed $u\ge v_p(n)$, contradicting the trace bound.
This proves $s\le t+u$ in the case $s>8hu$ even at primes dividing $l$ or the local degree.
It follows that $\min(t,s)\ge s-u$, hence $s\le r-v(Z)+3u$.
For $r\le t$, replacing $r$ by $\max(0,r)$ and $-v(Z)$ by $l|v(\eta)|$ gives the required bound even for $r<0$.
For $r>t$ the clipped maximum is $t$ and the trace bound suffices.
Monotonicity of clipping gives the same maximum whether applied before or after taking the largest valuation.
The case $s\le8hu$ is covered since $h\le(b+1)^2$ and $C_bv_p(M_b)=8(b+1)^2u$.
When $p>B$ the loss vanishes, and $t=0$ then precludes positive $s$.

### Sources and limits

I found the cited source evidence adequate for these uses.
The mathematical bodies of v11 and v15 up to the assessment histories, with one terminating LF, match the SHA-256 values recorded in R2384 and R2389 respectively.
Their selected decisions cover the determinant calculation and the local estimates used here.
The rational graph in v10 provides context only.
The Sylvester map in C345 v929 and the product convention recorded for JT26 Section 2 use the actual degrees, as in the block calculation above.
The earlier monic lifting and simple-fraction arguments are extended within v15 itself.
I used R2389 for the scope of the Stacks attribution to Section 59.32, item (f), on monic coprime lifting over $\mathbb Z_p$.

I checked the following local source units at the indicated SHA-256 revisions.
Smy08 U001, `CFC92B1262DE7B4E08637237AED4CFE889CD3E3AF126C116B5B605E850DE15B8`, records the height convention in arXiv math/0701397v2, equations (3)–(5).
The objection concerning a resultant in Section 4.2 does not enter the height calculation.
Den09 U001, `010A00E148BE0E975F061046FCB0EEB49DF98CE5CFEE52CB6CF97F19B5A7A4D2`, supplies the one-variable formula from arXiv 0905.0604v1, Section 1, pages 1–2.
The division by degree above avoids the normalization error flagged on page 1.
JT26 U001, `6F46C912ABF518D603FE8F22FBFE4E045C930F3E42E4A0F780F5B2B556DC8D12`, records the product convention for arXiv 2610.33631v1, Section 2.
I used the local inspections for the source passages and did not reread the originals or audit their proofs.

This finding covers the intermediate inequality for bounded partial degrees at a generic Gauss valuation.
Transfer of the clipped distances to actual conjugates remains outside the proof.
I make no Task completion assessment for the unrestricted question about total logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Setting](../../claims/Yin_C_G0944_v16.md#origin) | I distinguished the rational graph comparison from the two projection estimates used here. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v16.md#statement) | I checked (1), the common choice at each prime, all roots, uniformity and the bounds on constants. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0944_v16.md#characters) | I checked rational minimality, the resultant, the width obstruction, heights and both degrees in (2). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0944_v16.md#weights) | I checked (3), the derivative errors, interpolation in (4) and the primitive exponent difference. |
| [Finding](#finding) | [Second parameter](../../claims/Yin_C_G0944_v16.md#parameter) | I checked the nearest constant, simultaneous reduction, the common valuation and (5). |
| [Finding](#finding) | [Trace comparison](../../claims/Yin_C_G0944_v16.md#trace) | I checked both valuation differences, the local trace loss, clipping and the explicit error for every prime. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0944_v16.md#limits) | I checked the restriction to generic roots and bounded partial degrees. |
| [Finding](#finding) | [C944 v10](../../claims/Yin_C_G0944_v10.md#statement) | I compared the earlier rational graph setting and its choice of targets. |
| [Finding](#finding) | [C944 v11](../../claims/Yin_C_G0944_v11.md#values) | I checked the block calculation of (4) for the two actual degrees used in v16. |
| [Finding](#finding) | [C944 v15](../../claims/Yin_C_G0944_v15.md#statement) | I checked the hypotheses and degree losses of (1), (3) and (4) on the chosen completion. |
| [Finding](#finding) | [Valued extensions](../../claims/Yin_C_G0944_v15.md#valuation) | I checked lifting with degree loss, uniqueness, rational values and completeness. |
| [Finding](#finding) | [Gauss criterion](../../claims/Yin_C_G0944_v15.md#gauss) | I checked multiplicativity, transcendental reduction and contraction on the base. |
| [Finding](#finding) | [Algebraic derivation](../../claims/Yin_C_G0944_v15.md#derivation) | I checked extension by separability and commutation with embeddings and traces. |
| [Finding](#finding) | [Derivative loss](../../claims/Yin_C_G0944_v15.md#orbit) | I checked the extremum, orbit average, conjugate separation and degree bound. |
| [Finding](#finding) | [Constant obstruction](../../claims/Yin_C_G0944_v15.md#residues) | I checked (2) for higher poles, passage to limits and the trace deduction of (3). |
| [Finding](#finding) | [Local degrees](../../claims/Yin_C_G0944_v15.md#completion) | I checked the factor and trace at the chosen valuation for each projection. |
| [Finding](#finding) | [Change of variable](../../claims/Yin_C_G0944_v15.md#variables) | I checked the reciprocal derivative giving the upper bound in (4). |
| [Finding](#finding) | [Extended constants](../../claims/Yin_C_G0944_v15.md#constants) | I checked the compositum, Gauss restrictions and compatibility of the derivations after adjoining the scale. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the edition and inspection scope for the height convention. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, leading coefficient, degree divisor and zero. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#den09-u001) | I checked the preprint and passage used for the root formula. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, integral cofactor bound and allowance for roots on the circle. |
| [Finding](#finding) | [Height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the flagged sentence supplies no step in the height estimate. |
| [Finding](#finding) | [Sylvester map](../../claims/Yin_C_G0345_v929.md#kernel) | I checked the column counts and determinant degree with unequal degrees. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#jt26-u001) | I checked the edition and scope of the Section 2 conventions. |
| [Finding](#finding) | [Resultant convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the exponent of the leading coefficient against the actual degree of the second input. |
| [Finding](#finding) | [Lifting precedent](../../claims/Yin_C_G0345_v216.md#lifts) | I compared the coprime correction equation with the extension in v15. |
| [Finding](#finding) | [Earlier Gauss norm](../../claims/Yin_C_G0944_v10.md#ratio) | I compared the normalization on polynomials and quotients. |
| [Finding](#finding) | [Earlier simple fractions](../../claims/Yin_C_G0944_v10.md#residues) | I compared the integral remainder calculation with its use for higher poles. |
| [Finding](#finding) | [Earlier residue check](Yin_R_G2381_v1.md#residue-classes-and-choice-of-scale) | I compared the unit determinant argument for repeated reduced roots. |
| [Finding](#finding) | [Selection in v11](../../claims/Yin_C_G0944_v11.md#decision-height-from-critical-values) | I checked the selection of the determinant argument and its conventions. |
| [Finding](#finding) | [R2384](Yin_R_G2384_v1.md#finding) | I compared the body hash and the precise scope of the prior determinant check. |
| [Finding](#finding) | [Selection in v15](../../claims/Yin_C_G0944_v15.md#decision-gauss-derivatives) | I checked the selected Gauss estimates, their hypotheses and the extension assertions. |
| [Finding](#finding) | [R2389](Yin_R_G2389_v1.md#finding) | I compared the body hash, the local estimates and the recorded scope of the lifting attribution. |
