---
author: Yin
---

# Two arithmetic tests for weighted powers in C1039 v8

## Finding

At 2027-01-01T21:45 UTC I independently reviewed the entire working version of [C1039 v8](../../claims/Yin_C_G1039_v8.md#statement) for Sheng Yin.
The SHA-256 digest of the complete file was `2499BC2D7EE3DF344C7119F5B097059FE9FE378ACFD35225DD11CD2CD8EDB0F6`.
I worked in a separate agent context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, earlier findings and local source evidence at the interfaces below.
I used no development dialogue or author defense.

I find (1)–(6), the exceptional case and the asserted strictness valid with the stated simultaneous realization of the two observations.
The final example inherits that requirement.
I give an explicit counterexample below to reading it as a claim about a single positive list with an arbitrary algebraic integer departure.
The proof gives no construction of the required observations for general integer polynomials.
This review makes no Task determination.

### First difference and determinant

The leading term of $D$ survives in $D-Q$ since all nodes are nonzero and $\deg Q<s$.
At $1/x_i$ only the summand with factor $p_i$ survives in $Q$, and its value is nonzero.
Thus $Q,D$ are coprime and $B-1$ has order $N$ between one and $s$.
In (7) the denominator has constant term one, so $R-aQ$ starts with $c z^{l-N}$ at a departure.
Its zero constant term and degree at most $s-1$ give (1).
Otherwise $D=Q(1-az^N)$ forces $Q=1$ and $s=N$.
The full orbit with uniform weights gives the reference sequence by summing roots of unity, and the first $N$ moments starting at zero determine the weights by Vandermonde invertibility.
This also covers a singleton.

The conjugation in $v$ gives $\overline{v_i}u_i=p_i$ and $v^*u=1$.
With $U=I+(Y-1)uv^*$ the determinant factor is $1-(Y-1)(B-1)$.
Multiplying by $D$ gives $YD+(1-Y)Q=Q-Yz^NR$, including the correct values at $Y=0,1$.
For $V>1$ the perpendicular component of $v$ has length $\sqrt{V-1/V}$, giving the off-diagonal entry $(Y-1)\sqrt{V^2-1}$.
The plane singular values are $r,r^{-1}$ with $r\ge1$ and $r-r^{-1}=2\sqrt{V^2-1}|\sin(\theta/2)|$.
This gives $\log r$ equal to the inverse hyperbolic sine in the integrand.
Concavity of the inverse hyperbolic sine on nonnegative arguments and the mean $2/\pi$ of the absolute half-angle sine give both cost bounds.
Equality in the defining triangle inequality at $V=1$ makes $v=u$ and $U$ unitary.

Triangularizing $XU$ puts the product of its expanding eigenvalues with multiplicity on the corresponding exterior diagonal.
Submultiplicativity and orthonormal singular bases bound the modulus by $e^M r$, including exterior degree zero and full degree, with $r=1$ in the unitary case.
Each factor $1-z\lambda$ contributes $\log^+|\lambda|$ to the first circle mean.
For the reverse order, $Q,R$ cannot vanish together and $|z^N|=1$, so the phase mean is $\log\max(|Q|,|R|)$ even when one coefficient vanishes.
Subtract the log modulus from a finite upper bound $C$ on the two circles.
This gives a nonnegative Borel function whose integral first in $z$ is at most $C$ since the determinant has constant term one.
Tonelli therefore gives finite integrals in both orders with probability arclength, proving (9).

### Disk coefficients

Write $F=Q/O$ and $G=R/O$ for the shared analytic denominator with $O(0)=e^J$.
For an interior root $b$ the reflected factor dominates because $|1-\bar b z|^2-|z-b|^2=(1-|b|^2)(1-|z|^2)$.
Exterior factors have harmonic logarithms in a neighborhood of the closed disk.
At a circle zero the radial logarithm series converges in $L^2$ by square summability of $1/n$ and agrees off the zero with the boundary logarithm in the limit.
The Poisson comparison thus gives both disk bounds for complex coefficients.
With $j=l-N>0$ the coefficient determinant satisfies
$$
 F_0G_j-G_0F_j=[z^j]\frac{R-aQ}{e^J O}=e^{-2J}c .
$$
Under the notation of C904 v282 this specializes $f_0g_0$ to $a$ and $\Delta$ to $c$.
The relative discrepancy there would be $c/a$.

Averaging a disk contraction over the $j$ rotations retains exactly its coefficients with indices divisible by $j$ and defines a contraction in $z^j$.
Moving its constant $b$ to zero and applying Schwarz gives the bound $1-|b|^2$ on the linear coefficient, with constancy for $|b|=1$.
For $|b|<1$ equality forces the averaged function to be a disk automorphism.
Putting $A=e^{-J}$ and $B=t e^{-J}$ gives $A,B\le1$ and bounds the determinant modulus by $(A+B)(1-AB)$.
The slack to $1-(AB)^2$ is $(1-A)(1-B)(1-AB)$.
Multiplying by $e^{2J}$ gives the two expressions in (2) at $J$, both strictly increasing in $J$ for fixed $t>0$.
This proves (2) since $J\le L$.

### Arithmetic and the common ceiling

The field norm gives $\mathbb E_\sigma\log|\sigma y|=[K:\mathbb Q]^{-1}\sum_{\mathfrak p}\operatorname{ord}_{\mathfrak p}(y)\log\mathrm N\mathfrak p\ge-h_f(y)$ for $y\ne0$.
This counts both complex embeddings in a pair.
In an extension every embedding repeats by the relative degree and the relative ramification indices times residue degrees above a prime sum to that degree.
The normalized quantities therefore persist under extension and the estimates are uniform as the field varies.
Only the prescribed conjugates and the common indices must match, so the lists can change with the embedding.

For $u_\sigma=\log|\sigma a|$, the second bound on the departure forces $2u_\sigma-4L_\sigma<0$ since $\sigma c\ne0$.
The mean of these arguments is at least $-2h_f(a)-4\bar L$.
Concavity followed by decrease of $\log(1-e^x)$ bounds the mean logarithm of the departure by $2\bar L+\log(1-e^{-2h_f(a)-4\bar L})$.
The norm lower bound for $c$ gives (3).
For integral $a$, adding $g_l$ preserves every negative order and keeps integral elements integral, so $h_f(a_l)=h_f(c)$, including $a_l=0$ with $\operatorname{ord}_{\mathfrak p}(0)=+\infty$.
When both observations are integral, $e^{2\bar L}-e^{-2\bar L}\ge1$ gives the stated golden ratio bound.

For (4) put $D_0=e^{2H}$ and $t=e^u\le\sqrt{D_0}<D_0$.
The derivative $f'(u)$ has the sign of $D_0-1-2t$ and $f'(0)=1/2-1/(D_0-1)\le0$.
Below $t=(D_0-1)/2$ the derivative is nonnegative.
Above that point $D_0-t\le1+t$ makes $f''(u)<0$.
The transition occurs at $t\le1$ even at $D_0=3$, giving the claimed derivative ordering on both sides of zero.
Integrating from zero in each direction proves the tangent bound throughout the required half-line.
Now $\mathbb E u_\sigma\ge0$ makes the mean tangent at most $f(0)=\log(4\sinh H)$.
This gives (4), including the growth from $4\sinh H\sim4H$, and inversion gives (5) since $\operatorname{arsinh}(1/4)=\log((1+\sqrt{17})/4)$.
A zero ceiling is excluded by (3), and a ceiling above the tangent range already exceeds this threshold.

### Strictness for arbitrary subsets

Positive weights give zero variation cost.
Selecting distinct nonzero roots charges each expansion at most once against the full root sum of $P$, and distinct torsion additions cost zero.
This proves (6) even with omitted or repeated polynomial roots.
After removal of any zero roots the absolute constant coefficient lies between one and $e^H\le\sqrt3$ in the strictness range.
For $H=m(P)>0$, one embedding with $J<H$ makes the averaged logarithmic estimate strict by the strict increase just checked.
In the remaining case $J=M=H$ at every embedding, so each list has an expanding coordinate.

At a list with a contracting coordinate, take the full generalized expanding subspace $W$ of $XU$.
For an orthonormal frame $T$ of $UW$, expansion of $\det(T^*X^*XT)$ weights the squared coordinate products by $|\det T_I|^2$ summing to one.
Equality at $e^{2M}$ forces every nonzero maximal minor to contain all expanding indices and omit all contracting indices.
Projection deleting an expanding index would have full column rank if its coordinate vector were absent from $UW$.
A nonzero contracting row could be extended to a row basis.
These two rank tests give the asserted inclusions even with arbitrary neutral coordinates.
Since $W=XUW$, the same inclusions hold for $W$.
For an expanding $i$, the vector $Ue_i$ then violates the exclusion of contracting coordinates whenever $Y\ne1$, since all entries of $u$ are positive.
The resulting strict loss holds on a set of full phase measure.

If all nodes have modulus at least one, the real-part identity is strict off the finitely many circle poles since some node expands.
Thus $|Q|<|Q-D|=|R|$ almost everywhere.
The continuous boundary log maximum has uniformly convergent Poisson means.
Consequently $|F|^2$ on increasing radii tends almost everywhere to a function strictly below one and is dominated by one.
Bounded convergence and circle orthogonality give $\sum_n|F_n|^2<1$.
Equality for $F_j$ would force the rotation average to be an automorphism since $|F_0|=e^{-H}<1$.
Its coefficients would have squared sum one, impossible for this subsequence.
The multiplier $|G_0|=t e^{-J}$ is positive, so this strict inequality survives in the departure bound and then in (4).
At equality in (6) this would give $1<4\sinh H=1$ for integral observations.

### Scope of the last example

A nontorsion quotient excludes the full orbit, so the stated two-node condition forces departure.
A prefix with the required matching at all embeddings cannot include an integral first departure below the threshold.
Rational integer observations allow the same list at every embedding.
For algebraic data with totally positive weights, conjugation preserves distinctness, the permitted roots, positivity, each preceding equality and the nonzero discrepancy.
No later integrality is needed.

The words “on any list” in the $a_1=1$ example require this arithmetic context.
To test the single-embedding reading, take
$$
 P(X)=X^8-X^5-X^4-X^3+1=X^4 q(X+X^{-1}),\qquad q(y)=y^4-4y^2-y+1 .
$$
The signs of $q$ at $-2,-1,0,1,2$ are respectively $+,-,+,-,-$, and $q(\sqrt{17}/2)=(33-8\sqrt{17})/16>0$.
Thus three roots lie in $(-2,2)$ and the fourth lies in $(2,\sqrt{17}/2)$.
The sole exterior root $\alpha$ satisfies $1<\alpha<(1+\sqrt{17})/4$ by monotonicity of $x+x^{-1}$ above one, so $m(P)=\log\alpha$ is below (6).
Even the quotient hypothesis holds.
Modulo two, $q$ has no root and has remainder one modulo the sole irreducible quadratic $y^2+y+1$, so $q$ is irreducible over the rationals.
For a root $y$ of $q$, the discriminant $y^2-4$ is negative under a real embedding and hence is a nonsquare in $\mathbb Q(y)$.
It follows that $P$ is irreducible of degree eight.
A splitting field automorphism sending one of two distinct roots with torsion quotient to $\alpha$ would give two distinct roots of modulus $\alpha$.

On $\alpha,-1$ the positive weights $2/(\alpha+1),(\alpha-1)/(\alpha+1)$ give $a_1=1$ and $a_2=2\alpha-1\ne1$, an algebraic integer.
An embedding sending $\alpha$ to $\alpha^{-1}$ makes the second weight negative.
This example rules out dropping the simultaneous realization requirement.
The stated theorem retains it.

### Source checks

I used the local source records at statement and applicability depth without reauditing the original publications.
Den09 supplies the normalized logarithmic integral and its audit derives the root formula from Hay59 (1.2), keeping the leading coefficient, multiplicities and circle zeros.
Tao11 Theorem 1.7.15 provides both orders directly, avoiding the duplicated display in 1.7.21, and Theorem 1.4.49 with Remark 1.4.50 applies to the bounded radial squares.
Kni14 uses a transpose, so the first frame factor is conjugated in the Gram expansion.
BGH21 uses integer prime orders and absolute residue norms.
ABS17 identifies Wiener's estimate at (2.11), with the equality argument supplied locally.

The torus integrability citation to C904 v276 before (9) points to the moving-support statement.
The applicable estimate is (5) in [the sublevel argument](../../claims/Yin_C_G0904_v276.md#sublevel).
It applies to the complex determinant since its constant coefficient is one and its support is finite.
This is a locator issue with an independent Tonelli justification already in the candidate.
I checked the present circle series and exterior norm calculations directly.
The separate checks in R2218, R2219 and R2226 support the indicated interfaces despite the reported earlier digest differences for C147 v199 and C934 v9.
I assert no historical byte identity.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1039_v8.md#origin) | I checked the contrast between the full determinant cost and the two scalar observations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v8.md#statement) | I checked the exceptional case, (1)–(6), the embedding quantifiers, strictness and the conjugation assertions. |
| [Finding](#finding) | [Series](../../claims/Yin_C_G1039_v8.md#series) | I checked coprimality, the orders at zero, the coefficient in (7) and the uniform orbit. |
| [Finding](#finding) | [Phase](../../claims/Yin_C_G1039_v8.md#phase) | I checked (8), both singular values, the exterior estimate, both circle means and (9). |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G1039_v8.md#coefficients) | I checked the shared denominator, discrepancy normalization and both bounds in (2). |
| [Finding](#finding) | [Mean](../../claims/Yin_C_G1039_v8.md#mean) | I checked the two applications of the norm, the tangent range, both constants and the denominator growth. |
| [Finding](#finding) | [Strictness](../../claims/Yin_C_G1039_v8.md#strict) | I checked the subset cost, equality of exterior volumes and the disk norm obstruction with arbitrary added torsion. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G1039_v8.md#limits) | I checked departure, integral prefixes and the required interpretation of the first-moment example. |
| [Finding](#finding) | [C904 v288](../../claims/Yin_C_G0904_v288.md#unrestricted) | I checked the use of the full finite determinant cost as context for the comparison. |
| [Finding](#finding) | [C904 v288](../../claims/Yin_C_G0904_v288.md#phase) | I compared the diagonal times unitary argument with the new oblique factor. |
| [Finding](#finding) | [C934 v9](../../claims/Yin_C_G0934_v9.md#plane) | I checked the exterior norm and triangularization after (7) with multiplicity and empty products. |
| [Finding](#finding) | [C904 v276](../../claims/Yin_C_G0904_v276.md#statement) | I checked the cited torus convention and the scope of the moving-support theorem. |
| [Finding](#finding) | [C904 v276](../../claims/Yin_C_G0904_v276.md#sublevel) | I checked the translation induction in (5) and integration of the negative logarithmic tail. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#slice) | I checked (5)–(7) with first polynomial Q and second polynomial R, and identified the two scalars of (8). |
| [Finding](#finding) | [C904 v282 decision](../../claims/Yin_C_G0904_v282.md#decision-minimum-over-number-fields) | I checked the recorded direct rechecks of the analytic denominator. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked reflection and the radial logarithm series for circle roots. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#gap) | I checked the coefficient averaging step in its disk setting. |
| [Finding](#finding) | [C1036 v9](../../claims/Yin_C_G1036_v9.md#statement) | I checked the total logarithmic root formula used in both circle variables and for P. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked the product formula with the negative finite logarithm and normalized extension weights. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked how the finite and infinite weights change in an extension. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the norm identity (16) and its passage to quotients. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | I checked Theorem 1.7.15 on the two probability circles for the nonnegative difference. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#bounded-convergence) | I checked Theorem 1.4.49 and Remark 1.4.50 with majorant one. |
| [Finding](#finding) | [ABS17](../literature/ABS17/readme.md#edition) | I checked the attribution at Section 2, (2.11), page 159, for the disk coefficient bound. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked v3, (1) and Corollary 8, including the conjugation needed for complex minors. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1, Section 1. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction after removing monomials at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula in the TIFR edition, Part I, (1.2), with boundary zeros. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime orders and residue norms in arXiv v5, Section 2, page 4. |
| [Finding](#finding) | [R2218](Yin_R_G2218_v1.md#finding) | I compared the reflection and logarithm series check on the current denominator. |
| [Finding](#finding) | [R2219](Yin_R_G2219_v1.md#finding) | I compared the direct disk calculation and its recorded digest limitation. |
| [Finding](#finding) | [R2226](Yin_R_G2226_v1.md#finding) | I compared the exterior power check on C934 v9 and its stated historical scope. |
