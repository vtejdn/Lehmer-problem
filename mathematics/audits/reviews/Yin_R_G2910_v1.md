---
author: Yin
---

# Independent review of the discriminant deficit for squarefree products of nontorsion units

## Finding

At 2026-12-30T15:28 UTC I found no mathematical gap in the full argument of [C933 v237](../../claims/Yin_C_G0933_v237.md#statement), including (1) through (12) and both residue conclusions.
I checked the working file with SHA-256 `3D2090E93E9E0798AF3438E8BD0619EF3CF6B2DD58A9C3F9ABF19B557287B243` for Sheng Yin as an isolated agent who took no part in developing the proof.
The assignment identified the adoption of C933 v235 with R2904 and specified points to examine.
I formed my initial findings from the candidate and the cited mathematical arguments before consulting decision records, earlier findings or source assessments.
I then checked the relevant input selections, review coverage and source evidence.
This finding covers the intermediate claim only.

### Layers and invariant products

Monicity and the unit constant term give integrality of each root and its inverse.
If a root had height zero, every conjugate would have modulus one by the unit norm.
The monic integer polynomials on the full lists of powers of those conjugates would then have uniformly bounded coefficients in fixed degree, contradicting infinitely many distinct powers.
This proves positivity on every orbit, also after powering.

Galois conjugation preserves fiber sizes, so the nonempty layers are squarefree integer unit polynomials without torsion roots.
A value with fiber size $r$ occurs in exactly $r$ layers.
Consequently the degrees sum to $n$ and the measures sum to $p\mu$ with no degree weights.
Empty layers require no evaluation of $E$.

The ordered differences within fibers have radial product one since $\prod_z z^{r_{z^p}-1}$ is a rational unit.
The quotients cover each primitive $p$th root equally often by cyclotomic transitivity, giving the stated $\sum_y r_y(r_y-1)\log p/(p-1)$.
For two distinct image values, completing the larger fiber produces $\min(r_y,r_{y'})$ copies of the absolute image difference, exactly the joint layer count.
Choosing the second fiber in a tie preserves equivariance on ordered pairs.
The added differences are nonzero algebraic integers in a common normal splitting field.
Their product before taking absolute values is fixed on each invariant collection of ordered pairs, hence is a nonzero integer.
This proves nonnegativity on every such collection and its complement, even though individual logarithms can be negative.
Subtracting the within-fiber and completed contributions gives (2) since $\sum_j\pi_j\log d_j=\log n-\mathcal H$ over nonempty layers.
Concavity for the mixture of the uniform distributions and the chord of $\log r$ on $[1,p]$ give $G\ge0$.

### Returning singleton images

Frobenius on the elementary symmetric functions gives $A^{[p]}\equiv A\pmod p$ for the full list, including multiplicities and the case $p=2$.
On an orbit of degree $m$ consisting of roots in singleton fibers the images are distinct and transitive, so $A^{[p]}$ is irreducible of degree $m$.
Its measure is $p\,m(A)>m(A)$, which ensures coprimality with $A$.
The congruence makes each $A^{[p]}(x)/p$ integral at a root of $A$, and their product is a nonzero rational integer, proving (3).

For a return to $B=A^{[p]}$ with singleton fibers on both orbits, the two image sets are disjoint by injectivity on the singleton part.
Their ordered rectangle in (2) subtracts $R(A,B)$ from $R(A^{[p]},B^{[p]})$.
Factoring $(x^p-y^p)/(x-y)$ for $A(x)=B(y)=0$ leaves precisely the factors of (4) up to sign.
For each nonidentity $\zeta$ in $\mu_p$, both $A(y)$ and $A(\zeta y)-A(y)$ belong to $(1-\zeta)$ in the common ring of integers.
Indeed $A(y)$ belongs to $(p)$ by the congruence with $B$, and $\prod_{\zeta\ne1}(1-\zeta)=p$ over this group.
Multiplying the divisibilities over all $\zeta\ne1$ and all $m$ roots of $B$ gives divisibility by $p^m$ even with ramification.
The quotient is invariant and nonzero, proving the gain in (4).

Different starting orbits give disjoint first image sets.
Equality with a reversed rectangle would force a two-cycle of positive measures under multiplication by $p$.
Thus the rectangles and their reversals contribute twice the gain, and the unused ordered pairs form an invariant remainder.
This gives (5) even for chains sharing an intermediate orbit.
Squaring the Vandermonde determinant bound from the row norms in degree $d$ gives $\log\Delta(F)\le d\log d+2(d-1)m(F)$.
Hence $\sum_j d_j E(F_j)\ge-2np\mu$, giving (6).

### Images outside the original set

With the first layer counted once, the maximum and minimum identity leaves a cross sum on disjoint supports.
Each orbit pair has constant weights and contributes a nonnegative multiple of a log absolute integer resultant.
For an orbit in $\mathcal X$, the first difference of weights is at least $1/2$ even when the starting point is itself an image.
The second difference on its outside image is $1/2$.
The cross term occurs twice, giving the coefficient $1/2$ in (7) from (3).
The remaining image orbits may have collisions.

At depth $1/n$ the logarithmic series converges absolutely and the positive forms for $e^{-k|l_x-l_y|}$ apply to each list on the union of distinct points.
For $h=e^{-2/n}$ and $\xi=e^{-|l_x-l_y|+\mathrm i(\arg x-\arg y)}$, the difference $|1-h\xi|^2-h|1-\xi|^2=(1-h)(1-h|\xi|^2)$ is nonnegative.
The diagonal costs at most $\log(2n)$ per squared weight.
Both $\sum b(x)l_x$ and $\sum b(x)^2l_x$ vanish by the unit norms on complete orbits, so removing the diagonal leaves the asserted half sum of absolute radial differences.
For each list that term is bounded by twice its mass times its weighted sum of positive log moduli.

The combined mass is at most $3n/2$, the sum of squares is $n+d_1/4$, and the combined positive log sum is at most $(1+p/2)\mu$.
Thus the error above $(n+d_1/4)\log n$ is at most $n(4+3p\mu)$, using $p\ge2$.
Equation (2) and the row bound on the other layers give $d_1E(F_1)\le nE(T)+2np\mu$.
Using $d_1\log(n/d_1)\le n$ in (7) now gives
$$
 \tfrac12|\mathcal X|\log p\le
 \tfrac54 n E(T)+n(17/4+7p\mu/2).
$$
This verifies the coefficient $2/5$ in (8).
Among the $sn$ distinct images of roots in singleton fibers at most $(1-s)n$ are roots of $T$ belonging to nonsingleton fibers.
For $s>3/4$ at least one of $\mathcal I$ and $\mathcal X$ has size greater than $n/4$.
Together (6) and (8) therefore give (9) with loss at most $7$ when $p\mu\le1$.

### Collisions and induction

For $s\le3/4$ we have $\pi_1\le7/8$, so every nonempty layer has strictly smaller degree.
In the entropy difference each inner mean is at least $-\log(\sum_{j\le r}\pi_j)\ge0$ by concavity.
The singleton contribution is at least $s\log(8/7)$.
For $2\le r\le p$ the chord in $\log r$ gives $g_p(r)\ge\log(p/r)/(4\log(p/2))$ since $g_p(2)\ge1/4$ for $p\ge7$.
This proves (10) with the stated $c_0$, using $\langle\log r\rangle\le\mathcal H\le\log p$.

In (11) the first derivative is at least the second for $t\le0$, so integration back from zero gives the required direction.
For $0\le t\le1$ the chord bound $e^{-t}\le1-t/2$ reverses the derivative order for $L\ge16$.
From $1$ to $L/2$ the bounds $1/\sqrt2<1/(1+e^{-1})$ preserve that order.
Each $y_j$ is positive on the nonempty layers and their unweighted sum is $p$.
With $k\le p$ such layers, Jensen's inequality for the displayed ratios has upper bound $\log((k+p)/(2p))\le0$.
This yields (12) with loss $(\log p-\mathcal H)/\sqrt L$.
For full fibers all $p$ layers coincide, $\pi_j=1/p$ and $y_j=1$, so the loss and $G$ both vanish while the degree decreases.

For $x=e^{\sqrt L}$ the modulus-one prime count at $2x$ and $x$ with error exponent two gives $(1+o(1))x/\log x$ primes in $(x,2x]$.
One absolute $L_0\ge16$ therefore suffices for the prime choice, $\log p\le2\sqrt L$ and $p\mu\le\sqrt\mu\le1$.
Degree one is empty, and $E(T)\ge-2\mu$ covers $L\le L_0$ with $C\ge2+c\sqrt{L_0}$.
Taking also $C\ge7$ covers (9) for $c\le1/10$.
In the other branch all nonempty layers lie in the induction range, their weights sum to one, and $c\le c_0/2$ makes $c_0/\log p-c/\sqrt L$ nonnegative.
Thus the same two constants work throughout the induction.

### Residues, source evidence and limits

At the simple roots of $T$, the product of the absolute derivatives equals $\Delta(T)$.
The arithmetic and geometric mean inequality gives the lower bound $E(T)+n^{-1}\log|\prod_z F(z)|$ for the log sum of absolute residues there.
Coprimality makes the product nonzero and the unit condition permits negative exponents.
For coefficients integral over $\mathbb Z$ in a number field $K$, the product belongs to its ring of integers by symmetry.
Averaging over all embeddings, counting both members of each complex pair, gives an added term $\log|N_{K/\mathbb Q}(\prod_z F(z))|/(n[K:\mathbb Q])\ge0$.
The integer case takes $K=\mathbb Q$.

The cited source units support the conventions and external statements at the indicated passages.
I accept cyclotomic transitivity and the modulus-one prime count at statement scope using that evidence.
I did not re-audit the original source proofs or obtain an effective threshold.
I checked the relevant portions of the adopted reviews of C933 v231, v232, v233 and v235 and the underlying kernel and Frobenius interfaces after my direct examination.
The stronger estimates for separated bases and irreducibles enter only as comparisons.
The proof needs neither a distinguished factor nor separation among powers.
Since $\Delta(T)$ is a positive integer, $E(T)\le\log n$ remains compatible with shrinking positive measures in unbounded degree.
This review makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the comparison](../../claims/Yin_C_G0933_v237.md#origin) | I checked which hypotheses on factors and powers the new argument removes. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v237.md#statement) | I checked the entire polynomial class, positivity, uniformity of (1) and the two residue claims. |
| [Finding](#finding) | [Layers](../../claims/Yin_C_G0933_v237.md#layers) | I checked the full multiset, ordered products, invariant remainders and entropy in (2). |
| [Finding](#finding) | [Returning images](../../claims/Yin_C_G0933_v237.md#returns) | I checked (3) through (6), including divisibility at ramified primes and disjointness after reversal. |
| [Finding](#finding) | [Outside images](../../claims/Yin_C_G0933_v237.md#outside) | I checked orbit weights, radial terms, first layer elimination and the count in (7) through (9). |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0933_v237.md#entropy) | I checked (10) at both endpoints and for mixtures of fiber sizes. |
| [Finding](#finding) | [Measures of the layers](../../claims/Yin_C_G0933_v237.md#induction) | I checked the derivative directions in (11), the unweighted total of the ratios and the weighted inequality (12). |
| [Finding](#finding) | [Degree induction and consequences](../../claims/Yin_C_G0933_v237.md#conclusion) | I checked the prime interval, uniform constants, induction, residue averages, comparisons and degree limitation. |
| [Finding](#finding) | [C933 v231 comparison](../../claims/Yin_C_G0933_v231.md#statement) | I checked separation on the base roots and the stronger rate for those products as context. |
| [Finding](#finding) | [C933 v231 images](../../claims/Yin_C_G0933_v231.md#images) | I checked the coefficient congruence before substitutions, with multiplicities retained in the present use. |
| [Finding](#finding) | [C933 v231 weights](../../claims/Yin_C_G0933_v231.md#weights) | I checked identity (5) for overlapping supports and the grouping by orbit pairs. |
| [Finding](#finding) | [C933 v231 kernel](../../claims/Yin_C_G0933_v231.md#radial) | I checked (7) on both invariant lists at common depth $1/n$. |
| [Finding](#finding) | [C933 v232 layers](../../claims/Yin_C_G0933_v232.md#statement) | I checked the fiber definitions, invariance, integrality and counting with exponent $p$. |
| [Finding](#finding) | [C933 v233 comparison](../../claims/Yin_C_G0933_v233.md#statement) | I checked the scope and rate of the irreducible bound for arbitrary power degrees. |
| [Finding](#finding) | [C933 v233 completion](../../claims/Yin_C_G0933_v233.md#completion) | I checked how the invariant integer product argument applies to unequal fibers without a coset hypothesis. |
| [Finding](#finding) | [C933 v235 normalizations](../../claims/Yin_C_G0933_v235.md#statement) | I checked the definition of $dE(F)$ in degree $d$ and the scope of the residue formula (4). |
| [Finding](#finding) | [C933 v235 row estimate](../../claims/Yin_C_G0933_v235.md#weights) | I checked division of (6) by the degree on each nonempty layer. |
| [Finding](#finding) | [C933 v235 residue argument](../../claims/Yin_C_G0933_v235.md#records) | I checked the derivative product, Laurent evaluations and field norm in (4) for the present hypotheses. |
| [Finding](#finding) | [C147 v272 kernel](../../claims/Yin_C_G0147_v272.md#proof) | I checked the positive form (7) and the distance comparison underlying C933 v231. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | I checked the first congruence in (3) at exponent one underlying C933 v231. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the one-variable formula in Section 1 of the first preprint version with natural logarithms and leading coefficient. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the absolute discriminant and the Vandermonde estimate at (33) in Section 9 of the second preprint version. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree divisor in absolute height and the zero-height case for units. |
| [Finding](#finding) | [Smy08 U001 multiplicities](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | I checked that the warning at Section 4.2 about degree loss does not affect (3) or (4). |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked that Lemma 5.9 and Theorem 5.10 over the rationals give transitivity for prime order. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked monic evaluation and symmetry in absolute value under the Section 2 convention. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 on page 3 at modulus one with fixed error exponent two and both endpoints of the interval. |
