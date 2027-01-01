---
author: Yin
---

# Independent review of the primitive resultant criterion in C910 v22

## Finding

At 2027-01-01T20:27 UTC I found the full argument of [C910 v22](../../claims/Yin_C_G0910_v22.md#statement) valid in both polynomial classes at the stated quantifiers.
The reviewed working file has SHA-256 `5A84DEB5790739A91CEB8C3CBEA79B01CEDEBC746CA74B787C4117A09A1C4017`.
I worked for Sheng Yin in a fresh isolated agent context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then compared the relevant decisions and earlier findings with the arguments I had checked and verified the source scopes from the cited local records.
I received no proposer discussion or defense.
This review concerns an intermediate integrality criterion.
It gives no Task verdict or bound on positive total logarithmic Mahler measure.

### Reduction at a denominator prime

For each depth $h$ from zero through $s$, the term $X^s(X+X^{-1})^{s-h}$ starts at degree $2s-h$ with coefficient one.
Successive subtraction therefore identifies the prescribed prefixes, coefficient rings and primes of nonintegrality in the reciprocal coordinates.
The remaining coefficients of $P$ follow by symmetry.
In the ordinary class the coordinates coincide.

For $t>2$ the two members of an inverse pair give the square of one trace evaluation since their monomial factors cancel.
At orders one and two the factors are $F(2)$ and $(-1)^sF(-2)$.
The ordinary nodes have multiplicity one at every order.
If a signed power of a complex number satisfies a monic integer equation, substitution and correction of the leading sign give such an equation for the number itself.
Thus (6) preserves integrality even for a zero reading.

Fix any bad prime of the coefficient field and normalize $v(p)=1$.
After extending the prime to include the nodes, the $p$-power roots collapse to one.
The product factorization of $X^m-1$ reduces to a separable polynomial for $p\nmid m$, so the $m$ roots stay distinct and their orders are preserved.
Multiplying lifts by a primitive root of the missing $p$-power order gives the entire reduced group for each $t$.
Equal traces give the same quadratic $Z^2-xZ+1$, hence the same inverse pair even in characteristic two.
Different stripped orders are disjoint, and all repetitions of one stripped order impose the same reduced group.
A node returns under the $a$-th power of residue Frobenius exactly when $p^{fa}$ is one modulo $m$ for roots or one of the two signs for traces.
This gives orbit length one also at $m=1$ and at $m=2$ when it occurs.

Scaling by the inverse of a coefficient of least valuation leaves a nonzero reduction supported in degrees below $k$.
Each scaled product has positive valuation or vanishes, and all its factors are integral locally.
The reduction vanishes at a node in each group and on its entire orbit over the actual residue field of size $p^f$.
Counting these disjoint orbits once per stripped order proves (7).
This works separately at every bad prime with its own $f$, for arbitrary ramification.
It proves sufficiency of (2) and, since every orbit has length at least one, of (3) for algebraic inputs.

### Complex coefficients

Condition (3) supplies at least $k$ original groups.
The fixed prefix and the unsquared readings belong to $\overline{\mathbb Q}$.
For the leading homogeneous relations in the $k$ free entries, multiplication by $U$ maps $S/(I,V)$ onto the kernel of reduction from $S/(I,UV)$ to $S/(I,U)$, with $I$ the other relations in the polynomial ring $S$.
This bounds the middle dimension by the sum of the two outer dimensions.
Splitting all products leaves one evaluation per group at $k$ distinct nodes.
A polynomial of degree below $k$ vanishing there is zero, so each final linear quotient has dimension one.
The resulting finite homogeneous basis spans after restoring the lower terms by reduction in descending degree.
Evaluation at the given solution places all unknowns in a finite dimensional algebra over $\overline{\mathbb Q}$, where the powers of each entry are linearly dependent.
This checks the use of C910 v19 with free dimension $k$, including zero data and either choice of nodes.

### Realizing failure of the residue test

For any failing pair $(p,f)$, the sum of $p^i$ over $1\le i<f$ is less than $p^f$.
In the field of size $p^f$ this leaves an element of full Frobenius orbit, giving the required irreducible polynomial, with a linear choice for $f=1$.
Changing the lifted constant term by a multiple of $p$ makes it negative and ensures a real root.
Monicity and irreducible reduction give degree $f$ over the rationals.
At each prime above $p$ the residue of that root has degree $f$.
The sum of the local degrees is $f$, forcing a unique prime of ramification index one and residue degree $f$.

Each chosen residue node has minimal polynomial of degree $\delta_{p,f}(m)$ by its orbit, so their product lifts to the asserted monic $B$ of degree $l<k$.
The empty product gives $B=1$.
For every extension of the prime and every original $t$, the full reduced group contains a zero of $\bar B$.
The corresponding $B(x)$ lies in $K_0(\zeta_t)$ of degree at most $f\varphi(t)$ over the rationals.
Its positive valuation is at least $1/(f\varphi(t))$, allowing infinity at zero.
This estimate persists on extension because $v(p)=1$ throughout.

For every allowed integer $e$, the chosen root $\pi$ has valuation $1/e$ at every prime above $p$.
For the alternative monic polynomial, reduction first gives positive valuation, then every intermediate term has valuation greater than one, forcing the extreme terms to tie.
The constant term also forces $\pi$ to be a unit away from $p$.
Every local ramification index in $K$ above $p$ is divisible by $e$, and every residue degree is at least $f$ by restriction to $K_0$.
Their products sum to the field degree, at most $ef$.
Thus the field used has precisely one such prime with exact invariants $(e,f)$, with $e$ arbitrarily large.

Since $s-l>j$, triangular multiplication by $B$ permits the required first $j$ integral coefficients of $BD$ for any prescribed rational integer prefix.
Both extra terms in (8) have degree below $k$.
Reduction of $\pi F$ gives $\bar B$, hence the coefficient of degree $l$ has valuation exactly $-1/e$.
Away from $p$ all coefficients are integral because $\pi$ is a unit there.
At the selected node the perturbation $pU$ has valuation at least one, preserving the lower bound $1/(f\varphi(t))-1/e$.
The other evaluations cost at most $1/e$ each, so the product has valuation at least $1/(f\varphi(t))-|S_t|/e>0$ by the choice of $e$ and $|S_t|\le\varphi(t)$.
This holds for every group separately even when reductions coincide.
A large constant integer $U$ makes $pU$ dominate the fixed part on the closed disk of radius two, excluding every torsion node.
This proves necessity across the allowed number fields for every failing pair with $1\le f\le r$.
For failure of (3), a common multiple of the orders of $p$ in the finitely many unit groups gives all orbit lengths one, with $f=1$ available for an empty set.
The resulting algebraic examples also establish necessity for complex inputs.

### Rational exceptions and sharp lengths

For fewer than $k$ groups the even common multiple $m$ gives $\Phi_m(m)>1$ by the distances from $m$ to the roots, including $\Phi_2(2)=3$.
Its prime divisor $p$ is odd and prime to $m$ since $\Phi_m(0)=1$.
Separability gives exact order $m$ for the residue of $m$, and the unit derivative gives unique lifts preserving orders.
Approximating the product of the selected linear factors modulo $p^M$ thus gives $v_p(B(x))\ge M$ at a chosen node of every group.
The monic term of $B/p$ gives exact denominator $p$ below the prefix.
The product valuation is at least $M-|S_t|>0$, and all factors are integral away from $p$.
Galois permutations preserve each group, giving rational products and hence integers.
The large constant perturbation again excludes torsion and permits the empty test.

Stripping at two leaves exactly $\lceil H/2\rceil$ odd orders in each set.
At an odd prime the single signs give $H-\lfloor H/p\rfloor$ distinct orders each, and the union contains either image.
This proves the unrestricted threshold $2k-1$, including $k=1$ and the failing empty prefix.
Before stripping, the single signs have size $H$ and the union has size $\lceil3H/2\rceil$.
The least indices reaching $k$ are $k$ and $\lfloor(2k+1)/3\rfloor$, respectively.
The rational examples prove failure below them for every allowed $r$.

At these indices $H\le k\le2H$, and primes above $2H$ give no collisions.
The binomial bounds in the cited arguments yield $\vartheta(H)-\vartheta(H/3)\ge H(\log 2)/3-o(H)$ by dyadic summation of the upper bound.
Removing two and the one possible prime $p$ still leaves at least $c_1H/L$ primes for large $H$, where $L=\log(2H)$.
Their chosen orders are distinct even when stripping two from $2q$.
An orbit of length at most $T$ forces $q$ to divide the product in the proof since squaring removes either sign.
Taking logarithms counts at most $fT(T+1)\log p/\log(H/3)$ such primes.
For $T=\lceil C_1L\rceil$ and all sufficiently large $H$, the logarithm ratio is at most two and $T(T+1)\le4C_1^2L^2$.
Since $f\le c k/\log^3(2k)\le 2cH/L^3$, the count is at most $16cC_1^2H/L$.
Choosing $c\le c_1/(32C_1^2)$ leaves at least $c_1H/(2L)$ orbits longer than $T$, contributing more than $2H$ when $c_1C_1>8$.
The constants are uniform in $p,f,s,j$ and in the two classes.
This verifies the large-$k$ qualification of the second row, including rational coefficients by $f=1$.

### Complete readings and source scope

The orders for $X^n-1$ divide $n$.
Those for $X^n+1$ divide $2n$ and fail to divide $n$, hence are exactly $2j$ with $j\mid n$ and $n/j$ odd.
In increasing index order the required proper factors are already known.
With nonzero data the quotients recover the primitive values, and reversing the resultant contributes $(-1)^{n\deg P}$ by reversing each root difference.
Matching the complete readings of an integer input of the same degree therefore gives integral quotients.
Integrality of the complete products alone gives no general divisibility guarantee.
For $s\ge4$ every positive-binomial sample below $2^{s-1}$ has fewer than $s$ distinct dyadic valuations.
For each distinct $i=v_2(n)$ the local examples of C910 v18 use one inverse pair of order $2^{i+1}$, leaving room for the denominator pair.
The open conditions admit the nontorsion rational realizations of C910 v8, so the lower bound applies even with nonzero readings.
For the separate primitive tests the index is $s$ for large $s$ over the rationals and $2s-1$ for unrestricted algebraic coefficients when $j=0$.

I found the cited source evidence adequate for these uses.
I accepted the identified statements at the passages bound below and checked the local deductions, including the passage from prime-field Frobenius to its $f$-th power.
The inclusion of integer rings in the finite node extension is injective and integral, so lying over supplies a prime extension.
The degree and valuation estimates use the local degree formula in the indicated fields.
The earlier prime tests and bounded-measure result supply context only.
I used the local source inspections without a new audit of the original works or a reassessment of the other conclusions of the cited Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0910_v22.md#origin) | I checked the change from complete readings to separately integral primitive products. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0910_v22.md#statement) | I checked both classes, all coefficient domains, the prefix, the quantifiers in (2) and (3), the exact lengths and the reading hypotheses. |
| [Finding](#finding) | [Primitive nodes](../../claims/Yin_C_G0910_v22.md#nodes) | I checked (6), the endpoints, surjectivity of reduction, collisions and the orbit lengths over each residue field. |
| [Finding](#finding) | [Degree bound](../../claims/Yin_C_G0910_v22.md#necessity) | I checked (7) for arbitrary ramification and the finite algebra argument for complex inputs. |
| [Finding](#finding) | [Failed local test](../../claims/Yin_C_G0910_v22.md#ramification) | I checked the specified residue degree, unbounded ramification, uniqueness of the bad prime, the prescribed prefix and the valuation bounds in (8). |
| [Finding](#finding) | [Rational exceptions](../../claims/Yin_C_G0910_v22.md#rational) | I checked simultaneous splitting, approximation, the exact denominator, rationality and avoidance of torsion. |
| [Finding](#finding) | [Prefix lengths](../../claims/Yin_C_G0910_v22.md#prefix) | I checked both rows of (4), the integer rounding, sharpness and the uniform range (5). |
| [Finding](#finding) | [Complete products](../../claims/Yin_C_G0910_v22.md#complete) | I checked the order factorizations, nonzero division, the resultant sign and the scope of the comparison. |
| [Finding](#finding) | [C345 v284 prime test](../../claims/Yin_C_G0345_v284.md#statement) | The comparison uses distinct odd primes and rational reciprocal inputs. |
| [Finding](#finding) | [C345 v284 examples](../../claims/Yin_C_G0345_v284.md#sharpness) | I checked the splitting prime and the selected trace mechanism extended here to arbitrary orders. |
| [Finding](#finding) | [C910 v18 hypotheses](../../claims/Yin_C_G0910_v18.md#statement) | The earlier short test for complete positive products assumes a measure ceiling and a discriminant floor. |
| [Finding](#finding) | [C910 v18 lifting and examples](../../claims/Yin_C_G0910_v18.md#local) | I checked order preservation in the lifts and the local obstruction for too few dyadic valuations. |
| [Finding](#finding) | [C910 v18 prime supply](../../claims/Yin_C_G0910_v18.md#small) | I checked the two constants for the prime sum and the count in the interval from one third of the index to the index. |
| [Finding](#finding) | [C910 v18 sampling cost](../../claims/Yin_C_G0910_v18.md#unbounded) | I checked the lower bound on the largest index for rational reciprocal complete readings without a measure ceiling. |
| [Finding](#finding) | [C910 v19 finite algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I checked product splitting and specialization for the leading relations in the free coefficients. |
| [Finding](#finding) | [C984 v5 orbit count](../../claims/Yin_C_G0984_v5.md#approximation) | The finite field counting argument gives an irreducible polynomial of any prescribed positive degree. |
| [Finding](#finding) | [C1036 v7 local degrees](../../claims/Yin_C_G1036_v7.md#places) | I checked normalized valuations and the sum of ramification indices times residue degrees for each base prime. |
| [Finding](#finding) | [C904 v275 local normalization](../../claims/Yin_C_G0904_v275.md#layers) | The rank and residue filtration calculation supplies the degree identity used in C1036 v7. |
| [Finding](#finding) | [C1036 v3 binomial bounds](../../claims/Yin_C_G1036_v3.md#primes) | I checked the prime power error and doubled interval bound used in C910 v18. |
| [Finding](#finding) | [C910 v8 local realization](../../claims/Yin_C_G0910_v8.md#realization) | I checked the open condition, irreducible reduction and exterior root in the comparison examples. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | The 2017 notes on pages 3 and 6 give the primitive factorization and integral cyclotomic polynomials. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | Stacks Tag 00GQ applies to the inclusion of integer rings used to extend primes. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | The 2022 book on pages 65 and 66 supplies finite fields and prime-field Frobenius for the orbit calculation. |
| [Finding](#finding) | [Mil22 U001](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Lemma 5.9 and Theorem 5.10 on pages 83 and 84 give the rational cyclotomic degree used to bound the compositum degree. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | Theorem 3.10 on pages 44 and 45 gives the fixed field for the characteristic zero splitting field and hence rationality of the invariant products. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | Stacks Tag 09E8 gives the degree sum for finite separable number fields and the valuation step in the original field. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Section 2 on page 4 of arXiv v5 identifies integer ideal orders and the normalization used in C1036 v7. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | The Section 2 convention recorded for C910 v18 uses the product over the roots of the first monic argument. |
