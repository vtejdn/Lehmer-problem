---
author: Yin
---

# Recovery from a short recurrence for an arbitrary period

## Finding

At 2026-12-31T02:51 UTC I found no mathematical gap in the full working candidate [C1004 v31](../../claims/Yin_C_G1004_v31.md#statement), including (1) through (11), the rate claims and the boundary examples.
The SHA-256 digest of the entire candidate file as reviewed is `FB857073B50BBB5FFB219F55940C44DD76917F06410252968E7ACBD4F3CA94E8`.
This is an intermediate proof review for Sheng Yin.
I was the isolated reviewing agent in a fresh context and took no part in developing the proof.
The assignment identified the fixed target, the mathematical questions, the project scope and the adoption status of earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical passages before consulting any earlier decision text, review findings or source assessments.
I then checked the cited local source evidence and compared the selected passages in [v22](../../claims/Yin_C_G1004_v22.md#decision-cyclotomic-inputs-and-periods) and [v28](../../claims/Yin_C_G1004_v28.md#decision-squarefree-period) with their earlier review coverage.
I used no earlier verdict to establish a step of v31.

### Rank and threshold

The shift on bilateral sequences is invertible.
In a first linear dependence of successive forward shifts, a zero constant coefficient would give an earlier dependence after cancellation of one shift.
The resulting recurrence propagates a block of zeros of its degree in both directions, with rank zero already forcing the zero sequence.
Conversely, for a recurrence of positive degree $k$ with both end coefficients nonzero, solving at either end places all translates in the span of shifts $0,\ldots,k-1$.
Multiplication by $\lambda^j$ for $\lambda\ne0$ acts by an invertible diagonal map on the sequences and rescales each translated vector by a nonzero constant.

The geometric sum gives the inverse Fourier formula with factor $1/M$.
For $s$ distinct nonzero nodes the determinant on $s$ consecutive indices starting at $l$ is the Vandermonde product times the product of the $l$-th powers of the nodes.
Thus a periodic sequence has rank equal to its Fourier support size, also for negative starting indices.
On each prime power, residues of equal truncated valuation are related by a unit after cancelling the common prime power, with the zero class fixed.
Combining these units gives the gcd classes, and multiplication by a unit permutes the Fourier indices by the inverse unit.
Grouping by the order of the character gives exactly the stated $c_m$ expansion, including $M=1$.

For $0<\lambda<1$, the primes below $4^{1/\lambda}$ cost only a fixed factor in $4^{\omega(v)}\ll_\lambda v^\lambda$.
The defining set for $B$ contains $64$ and is bounded, with $B\ll_\lambda D^{1/(1-\lambda)}$.
Hence $K\ll_\lambda D^{2\lambda/(1-\lambda)}$ and $M/(4B)\gg_\lambda H D^{-\lambda/(1-\lambda)}$.
Since $D\ge1$, taking $2\lambda/(1-\lambda)\le\epsilon$ proves (2) for the minimum.

### Translation on the original interval

For $t>B$, taking the first partial product of prime factors of $t$ exceeding $B$ works when all factors are at most $B$, including repetitions.
A single larger prime has $J=4\le K$ even when it exceeds $B^2$.
In both cases $k>B$ implies $k>64D J$, so $Jh_0<H/64$.
For $p^c\Vert k$ and $p^a\Vert M$, goodness means valuation at most $a-c$.
Adding a multiple of $h_0$ preserves every lower valuation, and at the boundary goodness of both endpoints forces equality there too.
All other prime powers in $M$ divide $h_0$.

For $1\le l\le J$ the overlap of a block of length $H-r$ with its translate has length $H-r-lh_0$.
This exceeds $59H/64$ since $r\le H/(16K)$, while $2rJ\le H/8$.
Every overlap index kills (7) by a zero mask factor or equal observed values.
The two masks together expand into at most $4^{\omega(k)}=J$ exponentials, each preserving the rank bound $2r$ for the difference.
Consequently (7) vanishes on the whole line without any periodicity hypothesis on $T$.

The divisibility $k\mid t$ makes $j$ good.
Along $j+sh_0$ a prime excludes no parameter when $p^{a-c}\nmid j$ and excludes one residue modulo $p$ otherwise, since $h_0/p^{a-c}$ is a unit modulo $p$.
For $v$ active primes, each nonempty intersection counts one residue class modulo their corresponding product with error less than one in a block of $J$ parameters.
The resulting lower bound by inclusion and exclusion is $J2^{-v}-(2^v-1)\ge1$ for the number of allowed parameters.
Successive good parameters in either direction therefore differ by at most $J$.
An interval of $H-r>Jh_0$ integers contains at least $\lfloor(H-r)/h_0\rfloor\ge J$ consecutive progression parameters.
The equalities (7) connect parameter zero to a good observed point, and the gcd stays fixed along this path.
This proves (3).

### Support over an additive group and periodicity

For (8) the case $M=1$ follows from $B_0\ge1$.
In the coordinates modulo $p^a$ and $M'$, a summand of period $k$ depends only on the residues modulo $p^{v_p(k)}$ and $k/p^{v_p(k)}$ respectively.
If $i=0$ the same nonzero function of the second coordinate occurs $p^a$ times, so induction gives the bound.
For $i>0$ minimality gives two slices agreeing in the first coordinate modulo $p^{i-1}$ whose difference is nonzero as a function of the second coordinate.
All summands with $v_p(k)<i$ cancel there.
At least one summand survives, so $B_0/p^i\ge1$, and the remaining periods in the second coordinate are at most $B_0/p^i$.
Induction gives at least $M'p^i/B_0$ nonzero differences, each contributing at least $p^{a-i}$ nonzero values of the original function by its dependence modulo $p^i$.
The product is $M/B_0$ and the argument uses only addition and subtraction in the group.

For (9) every shift by a multiple of $M$ preserves the support restriction.
For $U\ne0$ the span of $E^{lM}U$ over all integers $l$ is nonzero, finite dimensional and invariant under both $E^M$ and $E^{-M}$.
A complex eigenvector $Y$ for $E^M$ there has eigenvalue $\lambda^M\ne0$, and all translates of $Y$ lie in the full translate space of $U$.
Thus $\lambda^{-j}Y_j$ is nonzero and periodic of period $M$ with rank at most that of $U$, even if $U$ is nonperiodic.
In its Fourier coefficient function each contributing index $j$ gives a summand of period $M/(j,M)\le B_0$.
Applying (8) gives the claimed rank bound.

By (3) and periodicity of $S$, the difference $E^MT-T$ has the required support and rank at most $r$ since it lies in the translate space of $T$.
It vanishes because $r\le M/(4B)$.
Now unit dilation permutes frequencies, so its difference from $T$ has rank at most $2r<M/B$ and the same support restriction by (3).
A second application of (9) gives the asserted gcd invariance and hence the exact exponential count.

### The initial list and the removed coefficients

After factoring $X^u$ the recurrence on the tail has exactly $N-r$ available positions and degree $r-u\le N-u$.
The nonzero end coefficients extend the tail in both directions, with the zero extension when $g=1$.
Its rank may be smaller than $r$.
The overlap, propagation and support arguments used only a rank upper bound $r$ and an observed length at least $H-r$, which the tail supplies.
For each omitted $1\le j\le u$, the order is at least $M/j\ge4B$, so (3) restores the entire prefix.

A nonzero value of $J=S-T$ would also occur at the positive index $(j,M)$, forcing $(j,M)>N$.
Its order then divides both $M$ and the lcm defining $b$, so $M/b\mid j$.
For $N\ge M$ this forces $J=0$ directly by the gcd test.
The Fourier coefficients of $J$ are periodic modulo $b$, and units modulo $b$ lift by choosing units at the missing primes.
At a prime with exponents $a$ in $M$ and $d$ in $b$, the exponent of $u(m)$ for frequency $x$ is $\max(d-v_p(x),0)$, including zero for $x=0$.
Every order dividing $b$ occurs.
Summation over the $M/b$ lifts of a frequency modulo $b$ gives zero off multiples of $M/b$ and the factor $M/b$ on those multiples.
This verifies (10), including the exact test $1\le i\le\lfloor Nb/M\rfloor$ and the empty lcm convention.

The Fourier coefficients of $J$ are sums of functions with periods at most $B$ by (3).
The division by $M$ in Fourier inversion occurs in $\mathbb C$ before passage to the quotient by the additive subgroup generated by the $a_m$.
Each summand retains its period there, and the image of the sum is supported on at most the $h$ frequencies of $T$ because all coefficients of $S$ map to zero.
As $h\le R<M/B$, (8) kills that image and places each $z_u$ in the subgroup, with no division inside the quotient.

Conversely (10) makes any choice in (4) invisible on the observed list.
Applying a recurrence of degree at most $h$ to the remaining sum yields at least $N-h\ge h$ consecutive equations on its distinct nonzero nodes.
Vandermonde inversion forces each node to be a root of the recurrence, proving (5) and uniqueness by monicity, including the empty product for $h=0$.
The difference for two choices has at most $2R\le N$ nodes, so the same inversion and occurrence of every order modulo $b$ give uniqueness of the removed weights.

### Integral approximation and the sources used

The cited local records supply the external statements needed for (6) and the measure identities.
I checked the interfaces against those records and did not independently inspect the original source proofs.
Bel17, notes of 12 April 2017, page 3 and Theorem 7 on page 6, give the monic integral primitive-root factors of $X^M-1$.
Their integer constant terms multiply to $-1$, so each is a unit, including at order one.

The prefix argument in v22 applies algebraically with $D=V$ and $n=N+1$.
The calculation only requires units at zero and the congruence, so it remains valid for constant $P$ and unrestricted $\deg A$.
Indeed $PV/A$ lies in $1+z^{N+1}\mathbb C[[z]]$, and $z\,d/dz$ preserves the ideal $(z^{N+1})$.
A root $x\ne0$ contributes $z/(x-z)=\sum_{j\ge1}x^{-j}z^j$ with the negative sign on the logarithmic derivative.
Inversion permutes each primitive class, giving exactly the signs and range in (11).

The number of distinct zeros of $AVQ$ bounds the number of nodes even after cancellations, so their monic annihilator has degree at most $R$.
Comparing (11) with (5) uses at most $2R\le N$ distinct nonzero nodes.
Vandermonde inversion identifies every signed multiplicity, assigning zero to missing coefficients.
Off the $M$-th roots, $\operatorname{ord}_x A=\operatorname{ord}_x V+\operatorname{ord}_x Q$ and coprimality forces $\operatorname{ord}_x V=0$.
On those roots $Q$ is nonvanishing, so coprimality gives exactly the two parts of $e_m$.

Hun74, Lemma III.6.11, pages 162–163, applies over $\mathbb Z$ to the primitive $Q$ and the monic factors, making both displayed products primitive.
Comparing leading coefficients gives rational scalars, and any reduced denominator would divide every coefficient of a primitive product.
The equality at zero cancels the nonzero $Q(0)$ and gives equal absolute values of the integer scalars.
Their common absolute value is the joint content, hence one.
Den09, arXiv 0905.0604v1, Section 1, pages 1–2, gives the natural logarithmic root formula including the leading coefficient, multiplicities and unit-circle zeros.
The signs and monic cyclotomic factors contribute zero, giving $m(V)=0$ and $m(A)=m(Q)=m(P)$.

### Rates and limits

For fixed $\rho>0$, $N\ge\rho M$ implies $H/M\ge\min(1,\rho)$, so (2) gives $R\gg_\rho M$.
For $N\le M\le N^C$ we have $R\gg_\epsilon N^{1-(C-1)\epsilon}$.
For fixed $C\ge1$ and $\delta>0$ the choice $(C-1)\epsilon<\delta$ makes the asserted zero count $o(R)$, including $C=1$.
The threshold can even tend to zero if $M$ is $N$ times the product of the first $N$ primes, since $B\ge D$, $K\ge4^N$ and $R\le N/(16\cdot4^N)$.

For integer $s\ge2$ the sole nonzero entry through $2s-1$ is $s$ at position $s$.
The test at $s-r$ excludes all $r<s$, while both degree $s$ recurrences compare zero entries at each available position.
The roots of $X^s-2$ have modulus $2^{1/s}>1$.
The identity $(1-z^s)(1-2z^s)=1-3z^s+2z^{2s}$ gives the required precision, and the two polynomials in the pair have constant term one and disjoint simple root sets of size $s$ each.
The denominator has measure $\log 2$ and simultaneous sign reversal of $P,A$ preserves the congruence.
These examples demonstrate failure at linear size without claiming an optimal constant.

I read the final period caveat as a limitation on obtaining a period useful for (1) from degree alone.
A chosen common multiple can be enlarged arbitrarily.
A crude bound for an available period does exist, since $m/\varphi(m)^2=\prod_{p^a\Vert m}p^{2-a}/(p-1)^2\le2$ and every present order in degree $d\ge1$ therefore divides $\operatorname{lcm}(1,\ldots,2d^2)$.
This estimate gives no general assurance that the required rank or zero count is at most $R$.
The candidate supplies no representation of shrinking strict records meeting these hypotheses.
This finding gives no Task verdict.

### Coverage after the wording clarification

At 2026-12-31T02:54 UTC I verified that the working C1004 v31 file has SHA-256 `4A1794160A5A3FB74EB9D4BFBD617485E638CDF722199F9DA395B844647F5A29`.
Reversing the single sentence change in the final limitations in memory reproduced the original SHA-256 recorded above.
The revised caveat concerns only whether a degree bound on a common period ensures that the threshold in (1) is useful for all cyclotomic inputs.
This agrees with the interpretation checked above.
My independent finding covers the full clarified version with the same mathematical conclusion, source scope and limitations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v31 context](../../claims/Yin_C_G1004_v31.md#origin) | I distinguished the motivating squarefree comparison from the new argument for arbitrary periods. |
| [Finding](#finding) | [C1004 v31 statement](../../claims/Yin_C_G1004_v31.md#statement) | I checked the threshold, both recovery assertions, the subgroup conclusion and integral approximation with the stated rates. |
| [Finding](#finding) | [Rank and estimates](../../claims/Yin_C_G1004_v31.md#rank) | I checked bilateral propagation, the Fourier description of gcd classes and both terms in the lower bound. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G1004_v31.md#translations) | I checked the prime powers, mask rank, overlap length, gap count and path into the observed interval. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G1004_v31.md#support) | I checked the additive group induction, the eigenvector argument and the deductions of periodicity and unit invariance. |
| [Finding](#finding) | [Initial list](../../claims/Yin_C_G1004_v31.md#initial) | I checked the lost prefix, lift multiplicities, subgroup reduction and uniqueness in both directions. |
| [Finding](#finding) | [Integral approximation](../../claims/Yin_C_G1004_v31.md#integral) | I checked the truncation, signed multiplicities, scalar contents, measure and asymptotic hypotheses. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1004_v31.md#limits) | I checked both linear examples and the scope of the period restriction. |
| [Finding](#finding) | [C1004 v28 statement](../../claims/Yin_C_G1004_v28.md#statement) | I compared the earlier squarefree and bounded-weight hypotheses as context only. |
| [Finding](#finding) | [C1004 v28 translation](../../claims/Yin_C_G1004_v28.md#residues) | I compared the prime cycle with the new argument on the full integer progression. |
| [Finding](#finding) | [C1004 v22 hypotheses](../../claims/Yin_C_G1004_v22.md#statement) | I identified the degree restrictions of the earlier theorem that the local series calculation can omit. |
| [Finding](#finding) | [C1004 v22 prefix](../../claims/Yin_C_G1004_v22.md#prefix) | I checked the negative logarithmic derivative with the residual factor and precision through index $N$. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the definition, factorization and integrality used to obtain monic factors with unit constant term. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma over the integers for both products in (6). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total one-variable measure and its normalization for all four polynomials. |
| [Finding](#finding) | [R3009 v1](Yin_R_G3009_v1.md#finding) | I compared only the recorded v22 prefix calculation and its review scope after forming my findings. |
| [Finding](#finding) | [R3016 v1](Yin_R_G3016_v1.md#finding) | I compared the earlier cycle and prefix checks after forming my findings. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the measure and unrestricted polynomial domain solely to delimit the intermediate conclusion. |
