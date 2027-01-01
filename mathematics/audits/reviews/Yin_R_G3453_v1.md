---
author: Yin
---

# Independent review of the monomial integrality test in C910 v23

## Finding

I find the full argument of [C910 v23](../../claims/Yin_C_G0910_v23.md#statement) valid, including both bounds in (3) and the uniform cutoff in (2).
I completed this review for Sheng Yin at 2027-01-01T20:43 UTC as a delegated agent in a fresh isolated context.
The entire working file had SHA-256 `C2E9BCE5C4004A0E08AC98687CD89703EBE86E113CB1D985300AB1F6CECEAACC`.
I took no part in developing the proof and received no proposer discussion or defense.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories withheld.
I then checked the selected input decisions, the relevant portions of their reviews and the cited local source evidence.
For each of the six input Claims below, I matched the text preceding its assessment history, with one final newline, to the hashes in both selected reviews.
I checked the deductions used here directly.
This finding covers an intermediate integrality criterion and gives no Task verdict or bound on positive total logarithmic Mahler measure.

### From the primitive readings to algebraicity

The terms $X^s(X+X^{-1})^i$ for $0\le i\le s$ have successive top degrees $s+i$ with leading coefficient one.
Reciprocity determines the lower half, so triangular elimination gives the monic $F$ and transfers the integral prefix in either direction.
Each linear factor of $F$ gives the quadratic $X^2-y_iX+1$ of $P$, including a double root for $y_i=\pm2$.
Changing a representative reverses one sign in the product and relabelling permutes its factors.
With integral coefficients, monicity and transitivity of integrality apply to both members of every pair, which covers negative exponents as well.

For one nonzero entry equal to one, each chosen position and sign occurs $2^{s-1}(s-1)!$ times, counting even coincident roots separately.
Exchanging the products over roots and primitive roots introduces the sign $(-1)^{2s\deg\Phi_j}=1$.
Substitution of the repetition power into a monic integer equation gives integrality of the primitive product, including when it vanishes.
In the trace variable the inverse pairs of primitive roots give squares for $j>2$, and the singleton groups for $j=1,2$ give one evaluation up to sign.
Thus the unsquared products are algebraic integers.

Since $H\ge 9d/10\ge s$, take any $s$ groups and initially leave all $s$ lower coefficients of $F$ free.
The leading forms of these equations over $\overline{\mathbb Q}$ are products of evaluations on polynomials of degree less than $s$.
In the quotient by the other relations and $UV$, multiplication by $U$ maps the quotient with $V$ onto the kernel of reduction modulo $U$.
Splitting the products therefore bounds the dimension by the sum of the dimensions for one evaluation per group.
Distinct groups have disjoint traces because a trace determines the inverse pair.
Each resulting Vandermonde system gives quotient dimension one.
Reduction in descending degree by the full equations preserves finite spanning for any observed values, including zero.
Evaluation at the given solution puts its coefficients in a finite dimensional algebra over $\overline{\mathbb Q}$, proving algebraicity without genericity.

### A common prime and the selected labels

For a nonintegral coefficient $b$ in the coefficient field $K$, the ideal of $a\in\mathcal O_K$ with $ab\in\mathcal O_K$ is proper.
At a maximal ideal containing it, $b$ cannot belong to the localization.
Extend this prime to a single number field containing the roots of $P$ and all the needed roots of unity.
The inclusion of integer rings is injective and integral, so lying over applies.
Use the integer order at this prime and divide it by the ramification index to normalize $v(p)=1$.

The minimum coefficient valuation of $F$ is negative by triangularity.
Scaling to minimum zero kills the leading term and all $L$ prescribed coefficients on reduction, leaving degree at most $s-L-1$.
Every primitive trace group consists of integral nodes.
Scaling increases the valuation of its product strictly when the product is nonzero and preserves zero otherwise.
Thus each group supplies at least one root of the reduced polynomial.
The $p$-power part of a root of unity reduces to one, and its prime-to-$p$ part retains its order by separability of $X^t-1$ for $p\nmid t$.
Equal reduced traces give the same quadratic and hence the same stripped order, even in characteristic two.
The distinct stripped orders through $H$ therefore cost at least $H-\lfloor H/p\rfloor$ degrees.
For $p\ge3$ this is at least $2H/3>s$, so $p=2$ and $m=s-\lceil H/2\rceil\ge L+1$.

Replacing every negative-valuation trace factor by $1-Y/y_i$ produces a product with monic nonzero reduction from the remaining factors.
Its scaling differs from the preceding normalization by a unit.
Whenever $v(x_i)\ne0$, the unequal valuations of the two summands give $v(y_i)=-\lvert v(x_i)\rvert$.
Thus every surviving label has two units whose reductions solve the prescribed quadratic.
This includes the repeated reduced root at order one.
We can fix one distinct label for each odd order through $H$ before choosing any input vector.
At least one of the other $m$ labels has negative trace valuation, since otherwise all coefficients would be integral at the chosen prime.

### What the remaining exponents determine

For each positive input vector, choose the signs so that every term in the monomial valuation is nonpositive and at least one is negative.
Then the valuation of that monomial minus one is negative.
Integrality of the product forces some factor of positive valuation, with a zero factor included by $v(0)=+\infty$.
Its monomial is a unit reducing to one.
The sum of its signed integer orders is zero, so the uniformizer powers cancel exactly in (4), even at a ramified prime.
The signs and permutation may vary with the vector while the prime and selected labels stay fixed.

For large $H$ each prime $q$ in $(H/3,H]$ is odd and $3q>H$.
Among the selected labels only the label for $q$ has order divisible by $q$.
Fix the signed values at the other $m$ labels and divide two solutions of (4), even for different input vectors.
All contributions from those $m$ labels cancel regardless of their orders.
The quotient at the label for $q$ has order dividing $q$ and equals a product of elements of orders prime to $q$.
It is one, so the difference of the two signed values is divisible by $q$ and has magnitude at most $2B\le H/4<q$.
This forces equality at every such label simultaneously.
A feasible assignment therefore requires a fixed multiset of $k$ entries occupying distinct positions of the input, including a separate position for every repetition.
Allowing all $(2B)^m$ assignments only enlarges the covering family.

### Uniform bound and endpoints

The central binomial lower estimate loses at most $O(\sqrt H\log^2 H)$ from powers of exponent at least two.
Summing the doubled-interval upper estimate at successive halvings costs at most $O(\log^2 H)$ for rounding.
This gives $\vartheta(H)-\vartheta(H/3)\ge H(\log 2)/3-o(H)$.
Consequently $k\ge A H/\log H$ for large $H$ with $A=(\log 2)/6$, independently of the field and the polynomial.

For counts $l_i$ summing to $s$ there are $s!/\prod_i l_i!$ ordered vectors.
Summing over $l_i\ge r_i$ gives the coefficient in the proof.
Evaluation at $\lambda=s/B$ bounds that coefficient by the series value divided by $\lambda^s$.
Using $B\lambda=s$ yields the prefactor $s!e^s/s^s$, bounded by $es$ since $\log(s!)\le\log s+\int_1^s\log t\,dt$.
The range of $H$ gives $B\ge9s/40-1$, so $\lambda\le6$ for large $s$.
For $1\le r\le17$ the normalized tail is at most $1-e^{-6}$.
For $r\ge18$ weighting each term by $2^{l-r}$ gives the bound $2^{-r}e^\lambda\le2^{-r/2}$ since $9\log 2>6$.
Thus $\rho=\max\{(1-e^{-6})^{1/17},2^{-1/2}\}<1$ works uniformly, including $r=0$ with tail one.
The product bound is $\rho^{\sum_i r_i}=\rho^k$ even if all required entries coincide.

The covering gives $m\log(2B)\ge k\log(1/\rho)-1-\log s$.
Since $s\le5H/9$ and $\log(2B)\le\log H$, for sufficiently large $H$ this implies
\[
 m\ge C H/\log^2 H,\qquad C=A\log(1/\rho)/2>0 .
\]
For any remaining finite range the bound $m\ge1$ permits a smaller absolute constant in (3).
The two estimates on $m$ hold simultaneously.
At $H=d-1$ or $d$ the degree bound alone excludes nonintegrality.
For larger $H$ both tests restrict to those at $d$ by monotonicity.
Taking $c=C$ in (2) ensures $H\ge9d/10$ for large $d$ and, after restriction to $H\le d$, gives $m=\lfloor(d-H)/2\rfloor\le Cd/(2\log^2 d)$.
This contradicts $m\ge 9Cd/(10\log^2 d)$.
The test with $j\lVert a\rVert_\infty\le H$ includes both required families.

### Source scope

The cited local evidence suffices for the external inputs used here.
I accepted Bell's 2017 definition and Theorem 7 for positive indices and the Stacks Project lying-over statement in Tag 00GQ as inspected on 15 October 2026.
The local order conventions agree with BGH21 v5 and the number field specialization recorded under Tag 09E8.
I checked the applications through the indicated source units and did not re-audit the original proofs.
The sharp primitive comparison uses the unrestricted reciprocal row of C910 v22 with $L=0$, giving $2s-1$ even for both signs.
The new argument uses the primitive readings, algebraicity and the denominator obstruction from that criterion.
The passage to (4) requires integrality at the common finite place and uses no Galois action on the signed permutations or positivity assumption at a complex embedding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C910 v23 comparison](../../claims/Yin_C_G0910_v23.md#origin) | I checked the primitive threshold comparison and the role of the signed permutations. |
| [Finding](#finding) | [C910 v23 statement](../../claims/Yin_C_G0910_v23.md#statement) | I checked the reciprocal class, the two tests, the full family, the integral prefix and all quantifiers in (1) through (3). |
| [Finding](#finding) | [C910 v23 orders](../../claims/Yin_C_G0910_v23.md#orders) | I checked multiplicities, algebraicity, the degree loss, the prime and the choice of unit labels. |
| [Finding](#finding) | [C910 v23 residues](../../claims/Yin_C_G0910_v23.md#residues) | I checked (4), zero factors, cancellation and simultaneous uniqueness of the required entries. |
| [Finding](#finding) | [C910 v23 count](../../claims/Yin_C_G0910_v23.md#count) | I checked the uniform multiset estimate, the union bound and the cutoff including rounding. |
| [Finding](#finding) | [C1038 v3 trace substitution](../../claims/Yin_C_G1038_v3.md#local) | I checked triangularity with diagonal one and the induced pairing with multiplicity. |
| [Finding](#finding) | [C910 v22 primitive tests](../../claims/Yin_C_G0910_v22.md#statement) | I matched the reciprocal parameters and the unrestricted comparison with both signs. |
| [Finding](#finding) | [C910 v22 nodes](../../claims/Yin_C_G0910_v22.md#nodes) | I checked the endpoint signs, squares, reductions and disjointness of stripped orders. |
| [Finding](#finding) | [C910 v22 necessity](../../claims/Yin_C_G0910_v22.md#necessity) | I checked the finite algebra and the reduction of degree at most $s-L-1$ at every denominator prime. |
| [Finding](#finding) | [C1036 v7 places](../../claims/Yin_C_G1036_v7.md#places) | I checked the conversion from integer order to valuation one on the rational prime. |
| [Finding](#finding) | [C910 v18 prime count](../../claims/Yin_C_G0910_v18.md#small) | I checked the two constants giving a positive prime weight in the required interval. |
| [Finding](#finding) | [C910 v19 finite algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I checked the dimension inequality and finite spanning after specialization for the equations in C910 v22. |
| [Finding](#finding) | [C1036 v3 binomial estimates](../../claims/Yin_C_G1036_v3.md#primes) | I checked the prime power loss and the doubled-interval estimate used by C910 v18. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the primitive-root definition on page 3 and integrality in Theorem 7 on page 6, including index one. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked injectivity and integrality for extending the denominator prime under Tag 00GQ. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the local discrete valuation setting for finite number fields under Tag 09E8. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer order and ramification normalization in Section 2 on page 4 of arXiv v5. |
