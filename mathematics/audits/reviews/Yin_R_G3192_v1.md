---
author: Yin
---

# Independent review of descent from finitely many signed determinants

## Finding

I found no mathematical gap in the deduction of (3) from the stated hypotheses, the gap equivalences or the degree-two examples of C931 v11.
I read $s_0$ as an integer counting dyadic levels, as required by the exponents and the congruence modulus in the example.
The lower bound on the density of failures concerns the upper natural density.
The examples establish the order in $N$ for fixed $s_0$ and leave the optimal constant open.
The equivalences leave the existence of an absolute positive gap undecided.

Sheng Yin is the human record author.
I completed this intermediate proof review at 2027-01-01T06:00 UTC as an isolated agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0931_v11.md` with SHA-256 `DCBBBB5CA1219C1822F931078015F93457EB572BAEFBF02B7C77029C718DCFDD`.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories excluded.
I then checked the relevant input decisions, selected review passages and local source evidence against those arguments.
I received no proof-development discussion or author defense.
This finding covers the fixed candidate and its input interfaces only.

### Finite power sums and integrality

Condition (2) leaves infinitely many successful primes above $D$ because $dN\ge2$.
For any one of them the same $d$ entries give all $J$ moments of the $D$ indexed subset products, including the empty product.
Newton's triangular system is invertible there since $1,\ldots,D$ are units.
The constant coefficient is nonzero modulo each such prime, and the monic recurrence expresses every subsequent moment through $J$ over $\mathbb Z[1/D!]$.
A nonzero numerator of the difference from a given $B_j$ would have infinitely many prime divisors.
This proves (4) even when several subset products coincide.
For $d=1$ inversion gives $x_1^2=1$ and even $N$ forces every $B_j=2$ by infinitely many congruences, so the strict size condition excludes this case.

At a place over $p$, suppose the largest norm $R>1$ occurs at $a$ indices.
Those indices form the unique maximizing subset of size $a$, even for repeated roots.
Thus the rational $e_a$ has norm $R^a\ge p$ with $|p|_p=p^{-1}$.
The same subset gives norm $R^{aq}\ge p^q$ for the elementary symmetric function of order $a$ on the $q$-th powers.
Take the least power $q$ of $p$ with nonnegative exponent and $q>a/(p-1)$.
If $q$ exceeds one, its predecessor satisfies $q/p\le a/(p-1)$, giving $q\le2a$.
The bound also holds for $q=1$, so $aq\le2D^2=J$.
Newton's recursion on the moments at $q,2q,\ldots,aq$ clears this function's denominator by $a!$, since $(j-1)!$ clears each term before division by $j$.
This contradicts $v_p(a!)\le a/(p-1)<q$, including at $p=2$.
Consequently all the rational coefficients are integral.

For the roots raised to the power $2D$, the moments at indices $2Di$ through $i=D$ are bounded by $L^{2Di}$ for $L=\exp(NB_*)$.
At step $i$ the recursion averages $i$ terms each of modulus at most $L^{2Di}$.
The geometric bound on the lower terms therefore excludes a root of that power polynomial outside radius $2L^{2D}$.
Dividing the logarithm by $2D$ gives exactly (5).

### Lifting and multiplicities

For the fixed $f$, take the set of products of at most $d+2$ roots with repetition, including the empty product.
Exclude $p\le D$ and the rational primes dividing the norms of any of these nonzero elements or of differences between distinct elements.
This finite exclusion works at every place above each remaining prime and for every local realization.
The set includes every product needed for a subset or an inverse test.
Lying over applies to the integral inclusions of the integer rings, including $\mathcal O_F\subseteq\mathcal O_K$ once $F$ has been chosen.
At any remaining successful prime and chosen place, each singleton selects one root value.
For every indexed subset its product reduces to a prescribed root and hence equals that root by separation.
Counting these subsets gives the original root multiplicities since distinct root values have distinct residues.
Inversion of the local entries induces inverse pairings of their powers and hence of their lifts, making each lifted entry a unit.

An entry of even order $u$ would have $\varphi(u)\le D$ since it is a root of $f$.
The prime-power factors in $\varphi(u)^2/u$ give a product at least $1/2$, so $u/2\le D^2$.
At that index the subset expansion of (4) has a zero binomial factor, contrary to nonvanishing.

I checked the part of C931 v9 that starts with equality of the subset multisets.
A common integral grading separates the finitely many infinite-order entries from degree zero by avoiding finitely many hyperplanes in the rational dual and clearing denominators.
The odd torsion factors have inverses given by half the alternating sums.
Orienting negative degrees extracts a monomial, so the common lowest component is a unit.
After division, the least positive component counts the entries of that degree with multiplicities.
Each such binomial preserves the lowest component of any nonzero finite sum upon multiplication, which permits cancellation even in the presence of zero divisors.
Iteration determines the oriented list, and inverse pairing divides each oriented count by two.
This applies to two arbitrary lifts and to their conjugates because every one has the full root multiset of $f$ as its subset products.
The resulting common nontorsion list is Galois stable, and inverse pairing gives a monic reciprocal integer polynomial $P$.

A maximal product in modulus takes all expanding entries and no contracting ones, so its logarithm is $m(P)$.
If that modulus were at most one, (4) would give $|B_j|\le D$ for every reading.
Thus a root $y$ with $|y|>1$ exists, and its minimal polynomial occurs $q$ times in $P$, giving $qa\le d$ and $q m(y)\le m(P)$ for $a=[F:\mathbb Q]$.
For every prime of residue degree one of $F$ over a sufficiently large successful $p$, extension to $K$ identifies exactly $q$ indices with $x_i^N=\bar y$.
The separation argument excludes any extra coincidence, including with a torsion entry.
Frobenius permutes this submultiset because $\bar y\in\mathbb F_p$.
Its product belongs to $\mathbb F_p^\times$ and is an $N$-th root of $\bar y^q$, proving (7) for each such prime separately.

### Density and descent

In the splitting field $E/F$ of $T^N-c$ with $c=y^q$, the kernel over $F(\zeta)$ acts faithfully by translations on the roots.
If nontrivial, at least half the kernel consists of nonidentity translations and its index is at most $\varphi(N)$.
If the kernel is trivial, one element fixing no root already accounts for at least $1/\varphi(N)$.
In the remaining case the abelian cyclotomic subgroup has a fixed root for each element.
A trivial group gives a root in $F$ directly, covering $N=2$ in this case.
In a nontrivial group choose $g$ with $g\zeta=\zeta^u$ minimizing $t=v_2(u-1)<s$ among nonidentity elements.
Take a root $\alpha$ fixed by $g$.
Commutation with $h\alpha=\zeta^b\alpha$ gives $2^{s-t}\mid b$.
At $t=1$ all elements fix $\alpha^2$, which yields an $N$-th root of $c^2$ in $F$.
At $t\ge2$ repeated squaring increases the valuation by exactly one at each step.
The order $2^{s-t}$ exhausts the classes congruent to one modulo $2^t$, which contain the subgroup by minimality.
Then $g$ generates it and fixes $\alpha$.

Outside finitely many primes, unramified Frobenius fixes a root exactly when the reduction has a residue-field root, since the roots are integral and reduce distinctly.
KW22 counts the union of the classes fixing no root in the fixed Galois extension $E/F$.
The base $F$ may be nonnormal over $\mathbb Q$.
For proportion $\delta$ this gives $(\delta+o(1))\operatorname{Li}(X)$ prime ideals and the trivial extension of $\mathbb Q$ gives $\pi(X)\sim\operatorname{Li}(X)$.
An ideal of larger residue degree in this count lies over $p\le\sqrt X$, so at most $a\sqrt X$ ideals have residue degree greater than one by the local degree sum.
Each remaining ideal forces failure by (7), with at most $a$ ideals counted per rational prime.
The first alternative in (8) would give lower natural density at least $\delta/a\ge1/(aN)\ge1/(dN)$ since $2\varphi(N)=N$.
This contradicts the strict upper-density bound.

Hence $z^N=y^{2q}$ for some $z\in F$, and integrality of both $z$ and its inverse follows from the unit property of $y$.
The chosen complex embedding gives $|z|>1$ and the degree is at most $a$.
Summing positive logarithmic parts over the embeddings of $F$ gives $[F:\mathbb Q(z)]m(z)=2q\,m(y)/N\le2m(P)/N$.
The square in descent supplies the factor two, and division by the subfield index preserves the upper bound.
Substitution of (6) gives (3).

### The full domain and the examples

Integrality and the strict size condition give $B_*\ge\log(D+1)/(2D^2N)$.
Thus $B_*\to0$ forces $DN\to\infty$ and (3) supplies positive total measures tending to zero.
Conversely, at each bounded degree the ceiling $M\le2$ bounds all coefficients by twice the corresponding binomial coefficients, including the leading coefficient.
The constant two supplies a competitor, so failure of the full gap gives infinitely many strict record decreases tending to zero.
Below $\log2$ the content and absolute leading coefficient are one.
Removing a zero root would violate strict decrease, and the absolute value of the nonzero constant term is bounded by $M<2$.
Additivity rules out reducibility by a lower-degree positive competitor.
After the sign choice, Smyth's strict threshold applies eventually to the monic irreducible minimizers, and positive measure excludes torsion roots.

For each fixed such $V$, the monic resultant gives integers, and even exponents and conjugate pairing give positivity.
Reduction preserves inversion and Frobenius stability with multiplicity at every prime.
The triangle inequality gives $B_*\le m(V)+d\log(2)/N$.
C931 v10 states (12) for $j$ in its interval.
The root calculation extends to $j=1$ because it uses only that $j$ is fixed and positive.
At $j=1$ a nontorsion circle root satisfies $u^{2N}\ne1$ and the Wus02 form with arguments $u,-1$ has coefficient height $O(\log(2N))$.
Thus $|1+u^N|\ge|1-u^{2N}|/2$ bounds its logarithm below by $-O_u(\log(2N))$, and the upper bound is $\log2$.
The off-circle terms give their positive logarithmic parts after division by $N$.
Hence $\log B_1/N\to m(V)>0$ for fixed $V$.
Choosing the dyadic level separately for each record enforces $B_1>D$, $N>d$ and $d/N\to0$, proving the converse even with all the extra restrictions together.

For the delayed examples, the reciprocal quadratic gives integral traces and the factor left after dividing by $\alpha^{Nj/2^{s_0}}$ lies between one and four.
This gives the stated uniform limit and eventual size.
At odd primes Frobenius fixes or inverts the reduced root, including the repeated root at five.
Taking the odd component and its unique $2^{s_0}$-th root there commutes with these actions.
When $2^{s-s_0}$ kills the other component this pair works simultaneously for every $j$.
Failure therefore requires one of the classes $\pm1$ modulo $r=2^{s-s_0+1}$ apart from the prime two.
For fixed sufficiently large $s$, the shifted cyclotomic polynomial is Eisenstein at two and reduction at odd primes preserves order $r$ since the half power equals $-1$.
Counting the two distinct Frobenius classes gives $2/\varphi(r)=2^{s_0+1}/N$ before varying $N$.

Rational units are torsion and a nonreal quadratic unit has norm one and trace $0$ or $\pm1$, giving roots of unity.
For a nontorsion real quadratic unit the larger modulus $x>1$ has $x+x^{-1}\ge3$ at norm one or $x-x^{-1}\ge1$ at norm minus one by integrality of the trace.
Thus every such measure is at least $\log\phi$.
The bound in (3) tends to $2^{2-s_0}\log\phi<\log\phi$ and so fails eventually.
For each sufficiently large level the contrapositive of the proved implication gives upper density of failures at least $1/(2N)$.
This leaves open which individual primes in the two classes actually fail.

### Source scope

I found the recorded source evidence sufficient at the interfaces below.
I used the probability integral and the centered Jensen calculation with boundary zeros, retaining the leading coefficient and all multiplicities without degree normalization.
I checked the local statements and specializations against the cited source inspections and accepted the established inputs within those scopes.
I did not re-audit the original external proofs.
The Wang comparison supplies historical context only.
The density estimate and the square in (8) follow from the candidate's group argument and the fixed-field count.
The earlier project findings served as checks on the scope of the inputs after my initial review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v11 statement](../../claims/Yin_C_G0931_v11.md#statement) | I checked all parameters, the common local multiset, the strict density threshold, (3), the variants and the order claim. |
| [Finding](#finding) | [C931 v11 context](../../claims/Yin_C_G0931_v11.md#origin) | I checked the distinction between a fixed level and the earlier shifted test and the scope of the Wang comparison. |
| [Finding](#finding) | [C931 v11 moments](../../claims/Yin_C_G0931_v11.md#moments) | I checked (4), the factorial denominator argument at every prime and the terminal moment used in (5). |
| [Finding](#finding) | [C931 v11 labels](../../claims/Yin_C_G0931_v11.md#labels) | I checked simultaneous separation, inverse multiplicities, torsion, independence of lifts, (6) and the degree one residue product in (7). |
| [Finding](#finding) | [C931 v11 power descent](../../claims/Yin_C_G0931_v11.md#power) | I checked (8), the count over a possibly nonnormal base, the square and the embedding index in (3). |
| [Finding](#finding) | [C931 v11 equivalence](../../claims/Yin_C_G0931_v11.md#equivalence) | I checked both directions for every stated restriction and the choice of a separate level for each polynomial. |
| [Finding](#finding) | [C931 v11 density](../../claims/Yin_C_G0931_v11.md#density) | I checked the delayed integers, simultaneous local construction, both bounds on the upper density and the quadratic obstruction. |
| [Finding](#finding) | [Joint problem](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the equivalence with the full polynomial domain and the total logarithmic normalization only. |
| [Finding](#finding) | [C931 v9 rigidity](../../claims/Yin_C_G0931_v9.md#rigidity) | I checked the grading from equality of subset multisets, odd torsion units, cancellation and inverse counts. |
| [Finding](#finding) | [C931 v10 interval](../../claims/Yin_C_G0931_v10.md#statement) | I checked the earlier shift and multiplier range for comparison. |
| [Finding](#finding) | [C931 v10 delayed readings](../../claims/Yin_C_G0931_v10.md#delay) | I checked the quadratic traces and odd component construction for all 32 multipliers. |
| [Finding](#finding) | [C931 v10 fixed polynomial](../../claims/Yin_C_G0931_v10.md#original) | I checked the derivation of (12) with the fixed multiplier one. |
| [Finding](#finding) | [C931 v10 cyclotomic action](../../claims/Yin_C_G0931_v10.md#shift) | I checked the odd-prime Frobenius calculation for the varying dyadic modulus held fixed during counting. |
| [Finding](#finding) | [C931 v1 coordinates](../../claims/Yin_C_G0931_v1.md#coordinates) | I checked the translation and the full dyadic degree over the rationals. |
| [Finding](#finding) | [C933 v5 orbits](../../claims/Yin_C_G0933_v5.md#orbits) | I checked the degree sum and decomposition group interpretation of residue Frobenius. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked bounded-degree attainment, strict decreases and the reduction to irreducible reciprocal units. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derived formula with leading term, zero roots and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary-zero qualification after removing monomial factors. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the division by the ramification index that normalizes the valuation of the rational prime to one. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked injectivity and integrality for lying over under Tag 00GQ. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic degree formula for an arbitrary positive order on pages 6–7. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tags 09EC and 09ED for residue actions and Tag 09E8 for the separable degree sum. |
| [Finding](#finding) | [KW22 U001](../literature/KW22/Yin_U001.md#kw22-u001) | I checked the Section 1 norm count for the splitting field over $F$, the trivial rational extension and each fixed cyclotomic field. |
| [Finding](#finding) | [Smy71 U001 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and the exclusions of zero and one. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded theorem inspection and the coefficient lemma endpoint qualification. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant product with repeated factors. |
| [Finding](#finding) | [Wus02 U001 form](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the two logarithms, nonvanishing and coefficient height in Section 5. |
| [Finding](#finding) | [Wus02 U001 distance](../literature/Wus02/Yin_U001.md#unit-circle) | I checked the distance bound at twice the level for each fixed nontorsion circle root. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic Eisenstein criterion in Theorem 4.1 used in C931 v1. |
| [Finding](#finding) | [Wan14 comparison](../literature/Wan14/readme.md#powers) | I checked the limited attribution of the exceptional square in the comparison with Proposition 2.1. |
| [Finding](#finding) | [R3181](Yin_R_G3181_v1.md#finding) | I compared the recorded C931 v9 check of the lowest component and cancellation with the rigidity argument used here. |
| [Finding](#finding) | [R3182](Yin_R_G3182_v1.md#finding) | I compared the C931 v9 check of orientation and multiplicities in the presence of torsion. |
| [Finding](#finding) | [R3189](Yin_R_G3189_v1.md#finding) | I compared the checks of C931 v10 on delayed labels and the fixed-root estimate in (12). |
| [Finding](#finding) | [R3190](Yin_R_G3190_v1.md#finding) | I compared the checks of C931 v10 on the exceptional classes and the logarithmic form with a fixed multiplier. |
| [Finding](#finding) | [R1797](Yin_R_G1797_v1.md#finding) | I checked the scope of the earlier C931 v1 verification of the translated binomial. |
| [Finding](#finding) | [R1819](Yin_R_G1819_v1.md#finding) | I checked the earlier C933 v5 coverage of the local degree and residue actions. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I compared the C933 v35 record argument through the reciprocity threshold with its recorded review. |
