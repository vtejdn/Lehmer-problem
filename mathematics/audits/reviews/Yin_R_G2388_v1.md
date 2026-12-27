---
author: Yin
---

# Independent review of the height bound for a reciprocal plane curve

## Finding

I find that (1) holds under all the stated hypotheses of [C944 v14](../../claims/Yin_C_G0944_v14.md#statement), including for singular curves and for a drop in the degree of the logarithmic slope.
For each fixed pair of positive degree bounds $M,N$, the argument gives a finite constant $C_{M,N}$ with $h_{\rm pr}(F)\le C_{M,N}(1+h_{\rm pr}(A))$.
Both heights use natural logarithms and primitive integer coefficient vectors.
The proof gives no numerical constant, control of the removed integer content of $A$, or estimate for a specialized derivative.
This finding covers the whole intermediate proof and its examples and gives no Task verdict.

I performed this review for Sheng Yin at 2026-12-27T21:25 UTC as a separately delegated agent in a fresh isolated context with no role in developing the proof.
I checked the working file `Yin_C_G0944_v14.md` at SHA-256 `E72DFD5663ECAA71F4A049DE810F84422423A779F79A80CA04B6FFAC4F07240A`.
I formed my initial findings from the mathematical text and the cited Claim passages before consulting any decisions, earlier findings or source audits.
I then compared the relevant input decisions, review passages and source evidence at the uses below.
I received no development dialogue or defense and used no earlier verdict to establish a step.

### The equation retained under specialization

Absolute irreducibility and positive $Y$-degree give primitivity over the polynomial ring in $X$ after extending constants to an algebraic closure.
In characteristic zero the $n$ generic roots $y_i$ are distinct, and $Y\nmid F$ keeps them nonzero.
For $a_n=[Y^n]F$, eliminating the high powers in the first block of the descending Sylvester matrix gives
$$
 B=a_n^n\prod_i\bigl(Zy_iF_Y(X,y_i)+XF_X(X,y_i)\bigr).
$$
The remaining block acts by multiplication modulo $F$ and evaluation at the roots diagonalizes it.
This checks the sign and the exponent $n$ even if the second polynomial loses degree at a specialization.
The product has nonzero leading coefficient and vanishes at $\kappa$.
The $2n$ columns have $X$-degree at most $m$, and only $n$ columns involve $Z$.
Clearing the minimal polynomial primitively gives $G\mid B$ over $\mathbb Q[X,Z]$, so that $r\le n$, $\deg_XG\le 2mn$ and $A\mid [Z^n]B$ over $\mathbb Q[X]$.

Evaluation at $\eta$ kills the numerator in (3).
For both divisions, a prime dividing a reduced denominator would make the product of the scalar numerator and the primitive factors zero modulo that prime, although every factor has nonzero reduction.
The partial degree bounds $2mn+rm,rn$ therefore suffice for the quotient $H$, including the zero case.
Scaling $F,G$ by $a,b$ multiplies the numerator by $a^rb$ and the quotient by $a^{r-1}b$.
Thus the two normalizations preserve (3) and its bounded number of coefficients.

### Splitting and variation on moving branches

After the translation removing the next highest power, vanishing of every lower coefficient gives a repeated root immediately.
Otherwise clearing the denominator of the minimum slope $\gamma$ gives orders $b(\operatorname{ord}_S a_i-i\gamma)\ge0$ with equality somewhere, also for negative $\gamma$.
A reduction with only one root would be $(V-c)^d$, so $dc=0$ and the unit lower coefficient would disappear.
Grouping whole multiplicities gives coprime monic factors of smaller positive degrees.
The correction modulo $P_0$ determines $P_1$ uniquely, and the degree of $E-P_1Q_0$ is less than $d$, giving $\deg Q_1<\deg Q_0$.
The quadratic error has order at least $2a\ge a+1$.
Coefficientwise compatibility gives the exact product in $k[[W]]$.
The least common multiple of the two inductive indices embeds both splittings by integral powers of one parameter, and undoing the scaling and translation preserves Laurent series.

For a separable algebraic generator the differentiated defining equation uniquely determines its derivative, and the resulting rule kills the defining ideal.
This proves extension through finite towers, compatibility on their union and agreement after embedding.
It applies separately to the coefficient derivation fixing $X$ and to $d/dX$ killing $k$.
Equation (3) gives $G(X,\kappa)=0$ since $\eta F_Y(X,\eta)\ne0$ in the field.
Only this identity, polynomial coefficients, positive $Z$-degree and the leading coefficient of $G$ are used here.

Each substitution embeds $k(X)$ since the substituted $X$ is transcendental over $k$.
The generic leading coefficient of $F$ remains a nonzero Laurent series, so all $n$ embeddings are present even over a singular fibre.
For $y=T^s v$ with $v$ a power series unit and $s$ any integer, $\delta_0 y/y=\delta_0 v/v$ is regular.
At infinity $\delta_0$ fixes $T^{-e}$.
At a finite centre $\lambda$, the derivation $D=(eT^{e-1})^{-1}d/dT$ sends $X$ to one and $\delta_0-(\delta\lambda)D$ fixes $X$.
Consequently $Dy/y=\iota(\kappa)/(\lambda+T^e)$, giving exactly the minus sign and factor in (5).

The centre zero is fixed, and each zero of normalized $A$ is algebraic over the constants of $\delta$.
Its separable minimal polynomial forces $\delta\lambda=0$ even for a multiple zero of $A$.
At every remaining finite centre both $X$ and $A(X)$ are units.
A negative order for $\iota(\kappa)$ would give the leading power in its monic equation strictly smaller order than every other term.
This proves regularity of every image of $u$ without evaluating a quotient of partial derivatives at the closed point.

### Constants and algebraic dependence

The evaluation matrix of the power basis has nonzero Vandermonde determinant at each substitution.
It conjugates multiplication by $u$ to the diagonal matrix of all its images, including repetitions of values.
The characteristic coefficients are rational functions regular after every finite substitution and at infinity.
A reduced denominator with a root would give a pole of order multiplied by $e$, and a positive polynomial degree would give a pole at infinity.
Thus all these coefficients lie in $k$.
The characteristic polynomial annihilates $u$ by any one embedding and splits over $k$, so the absence of zero divisors in $E$ gives $u=c\in k$.

Differentiation now gives divisibility of $F^\delta+cYF_Y$ by $F$ over $k[X,Y]$.
Additivity of both partial degrees for nonzero products makes the quotient a scalar $b$, and the zero case gives $b=0$.
The two opposite nonzero coefficients at $Y$-degrees $0,n$ have logarithmic derivatives $b,b-cn$ and differ by the fixed sign $\varepsilon$.
Hence $cn=0$, so $c=0$, and the normalized coefficient forces $b=0$.
This works for either sign and for $n=1$.
I found no use of full affine rank in this implication.
If a normalized coefficient were transcendental over the field generated by the normalized coefficients of $A$, it could begin a transcendence basis.
In the countable field below the greedy enumeration leaves every skipped element algebraic over the final rational function field.
Differentiating just the chosen basis element to one and extending by separability contradicts the vanishing just proved.

### The diagonal subsequence and projective heights

Failure of a uniform bound for fixed $M,N$ gives a sequence with ratio tending to infinity since $1+h_{\rm pr}(A)\ge1$.
There are finitely many choices of support, sign and degrees retained in (7).
Closure of the scalar sequences under field operations with the specified zero convention and finite root lists takes countably many countable stages.
Nested infinite sets settle each equality on a tail of the diagonal.
Thus nonzero classes have eventual inverses and rational constants embed.
For any polynomial of positive degree over this field, representatives of its actual coefficient list occur together at a finite stage and its leading coefficient survives on a tail.
The recorded roots then split it with multiplicities, proving algebraic closure.

Bounded partial degrees make (3) and reciprocity finite systems of coefficient identities.
Any nontrivial factorization over the sequence field would specialize on one tail by retaining the product identities and one nonzero coefficient of positive degree in each factor.
This contradicts absolute irreducibility of the inputs.
The monic normalization in $X$ keeps $A$ nonzero and preserves $r$.
No transfer of minimality of $G$ or coordinatewise action of the derivation is needed.

Clearing denominators nonzero at $\mathbf a$ gives a fixed integer equation for each normalized coefficient.
One nonzero polynomial coefficient and the equality at the proposed root survive together on a tail.
Only finitely many such tails are intersected.
Writing $H_\ell^*=\|(A_\ell)_{\rm prim}\|_\infty$, multiplication by $b_\ell^{s_f}$ uses at most $s_f$ primitive entries or leading coefficients per monomial.
The sum of absolute coefficients of $P_f$ therefore gives the stated bound even for constant $A_\ell$, when $H_\ell^*=1$.
After removing initial powers of the variable, coprimality bounds a nonzero rational root's numerator and denominator by the absolute constant and leading coefficients, respectively.
The zero root uses denominator one.
Multiplication by the product of the denominators uses one numerator and all the other denominators in each entry.
The resulting integral vector is a nonzero integer multiple of the original primitive vector by Bézout's identity.
Hence $h_{\rm pr}(F_\ell)\le\log C+s h_{\rm pr}(A_\ell)$ with fixed $C\ge1,s\ge0$ on this tail.
The ratio is bounded there by $\max(\log C,s)$, contradicting (7) even though the equations may depend on the subsequence.

### Examples and necessity of the hypotheses

For the node the outer coefficients are both $-2X$, coprime to the middle coefficient $(X+1)^2$.
The support has rank two and reversal preserves the coefficients.
The discriminant $(X-1)^2(X^2+6X+1)$ has two simple zeros away from $1$, proving absolute irreducibility.
The quadratic tangent cone has two distinct lines.
Logarithmic differentiation of $2(\eta+\eta^{-1})=X+X^{-1}+2$ and cancellation in the function field give $\kappa^2=(X+1)^2/(X^2+6X+1)$.
Its two simple poles force degree two, and the displayed numerator and denominator are coprime.
The sign $(-1)^3$ in the quadratic resultant gives $[Z^2]B=-4X^2(X-1)^2(X^2+6X+1)$ while $A(1)=8$ for the chosen sign.

For $QY^n-P$, reversal gives sign $-1$ and the four support corners give rank two.
The coprime coefficients in $X$ prove absolute irreducibility by linearity in $X$.
Since $2Q-P=3$, the slope is $3X/(nPQ)$ of degree one over $\mathbb Q(X)$.
For $F_a$ reversal exchanges the two square terms and fixes the middle term.
The outer coefficients are coprime and $a^2-4$ lies strictly between consecutive squares for $a\ge3$.
Thus rational irreducibility coexists with two geometric components, each with slope $3X/(PQ)$.
The coefficient of $X^2Y^2$ is one, the four corners survive and $PQ=2X^2+5X+2$ gives the respective primitive norms $5a$ and $5$.
Finally $Y-a(X+1)$ is primitive, linear and monic in $Y$ with triangular support and fails reciprocity.
Its norm is $a$ and its slope $X/(X+1)$ is independent of $a$.

### Source evidence and scope

The rational returns in C345 v1010 and the rational graph estimate in C944 v11 motivate the question.
The projective height in C944 v8 gives the stated rational formula because every finite local maximum of a primitive integral vector is one.
C944 v9 supplies the determinant construction and C944 v11 supplies the formal degree and discriminant formulas checked above.
The Sylvester map in C345 v929 and the Section 2 convention recorded for JT26 use actual degrees.
The block elimination in C944 v11 justifies retaining the formal exponent at a degree drop.

I checked the statement of The26b, *More on Algebra*, version `ed88ff78` compiled on 14 July 2026, printed and PDF p. 346, Lemma 116.7, Tag 0EXW.
For a finite separable tame extension the lemma permits containment in an unramified extension after adjoining an $e$-th root of a uniformizer with $e$ invertible in the residue field.
This is the stated comparison for the parameter change in the formal Newton–Puiseux theorem.
Here the splitting field is tame in residue characteristic zero, and over $k((T))$ an unramified extension has unchanged residue field and uniformizer.
Successive subtraction of residues in $k$ and division by $T$ recover each integral element as a series in $k[[T]]$ by completeness and separation.
The candidate independently proves splitting by induction.

ND26 U002 records the complete valuation ring and coprime lifting statements of The26b, Tags 04GM and 04GG(4), checked there on 27 December 2026.
The ring $k[[W]]$ is complete and the reduced monic factors are coprime, precisely the lifting hypotheses.
The successive corrections in C345 v216 work with $W$ in place of the local prime.
C345 v1000 supplies the separable extension formula and C917 v237 supplies the scalar diagonal construction.
The proof verifies both at the required scope.
I found the attributions adequate for these uses.
I used the cited audit passages for the recorded conventions and lifting statements and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0944_v14.md#origin) | I distinguished the two rational map comparisons from the proof inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0944_v14.md#statement) | I checked the quantifiers, slope, primitive normalizations and bound (1). |
| [Finding](#finding) | [Equation](../../claims/Yin_C_G0944_v14.md#equation) | I checked the determinant, divisibilities, degree bounds and scaling in (2) and (3). |
| [Finding](#finding) | [Formal splitting](../../claims/Yin_C_G0944_v14.md#series) | I checked translation, negative orders, coprime lifting and the common root substitution. |
| [Finding](#finding) | [Derivations](../../claims/Yin_C_G0944_v14.md#derivations) | I checked the field extensions, embeddings and use of (3) for general equations. |
| [Finding](#finding) | [Branches](../../claims/Yin_C_G0944_v14.md#regularity) | I checked (4) and (5) at moving centres, fixed multiple roots, zero and infinity. |
| [Finding](#finding) | [Constants](../../claims/Yin_C_G0944_v14.md#constant) | I checked the characteristic polynomial, reciprocity in (6) and algebraic dependence. |
| [Finding](#finding) | [Sequence field](../../claims/Yin_C_G0944_v14.md#sequence) | I checked the diagonal field, algebraic closure, irreducibility and survival of (3) and (7). |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0944_v14.md#heights) | I checked nonzero specialization, rational root bounds, primitive rescaling and uniformity. |
| [Finding](#finding) | [Node](../../claims/Yin_C_G0944_v14.md#node) | I checked the tangent cone, discriminant, slope equation and lost factor. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0944_v14.md#examples) | I checked degree loss and both families violating a hypothesis. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0944_v14.md#limits) | I checked the restrictions on effectivity, content and specialization. |
| [Finding](#finding) | [C944 v8](../../claims/Yin_C_G0944_v8.md#statement) | I checked the rational specialization of projective coefficient height. |
| [Finding](#finding) | [C944 v9](../../claims/Yin_C_G0944_v9.md#orbit) | I checked the adapted Sylvester construction for a rational expression in a root. |
| [Finding](#finding) | [C944 v11 values](../../claims/Yin_C_G0944_v11.md#values) | I checked (4) and (5) over the generic field and the sign in the node example. |
| [Finding](#finding) | [C345 v929](../../claims/Yin_C_G0345_v929.md#kernel) | I checked the underlying Sylvester map and column count. |
| [Finding](#finding) | [JT26 U001 edition](../literature/JT26/Yin_U001.md#jt26-u001) | I checked the recorded arXiv 2610.33631v1 edition and Section 2 inspection scope. |
| [Finding](#finding) | [JT26 U001 convention](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the actual degree convention behind C944 v11. |
| [Finding](#finding) | [The26b Lemma 116.7](../../literature/pdf/The26b--more-algebra-20261002.pdf#page=346) | I checked the tame uniformizer comparison in Tag 0EXW, parts (1) and (2). |
| [Finding](#finding) | [ND26 U002 edition](../literature/ND26/Yin_U002.md#nd26-u002) | I identified the inspection of ND26, Hexagon version 2612.05226v1, underlying the lifting reference. |
| [Finding](#finding) | [ND26 U002 lifting](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the recorded The26b tags for completeness and the lift of coprime factors. |
| [Finding](#finding) | [C345 v216](../../claims/Yin_C_G0345_v216.md#lifts) | I checked the correction equation and compatible lifts with a formal parameter. |
| [Finding](#finding) | [C345 v1000](../../claims/Yin_C_G0345_v1000.md#derivations) | I checked extension by separability and differentiation of a basis element. |
| [Finding](#finding) | [C917 v237](../../claims/Yin_C_G0917_v237.md#stabilization) | I checked the scalar equality tests, reciprocal convention and root lists. |
| [Finding](#finding) | [C345 v1010](../../claims/Yin_C_G0345_v1010.md#statement) | I identified the motivating return condition on two powers. |
| [Finding](#finding) | [C944 v11 graph](../../claims/Yin_C_G0944_v11.md#statement) | I compared the rational graph bound using the full resultant polynomial with (1). |
| [Finding](#finding) | [G0001 continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | I identified the cited continuation as the context of the assignment. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I distinguished the unrestricted Mahler measure question from the fixed degree height estimate. |
