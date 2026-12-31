---
author: Yin
---

# Simultaneous modular zeros and the first nonintegral coefficient in C1011 v11

## Finding

I found no unresolved gap in the statement or proof of [C1011 v11](../../claims/Yin_C_G1011_v11.md#statement), including (1)–(8) and the conclusion for the whole reciprocal lift.
The prescribed zero sets give a contribution of order $k^2$ at the selected primes.
The estimate for the sum over all primes in C1011 v9, (23), remains open here.

At 2026-12-31T08:11 UTC I reviewed the entire working file `Yin_C_G1011_v11.md` for Sheng Yin as a separate Codex agent in a fresh isolated context.
Its whole-file SHA-256 was `C99918C10070F9B9E24A56D4C9B977366FC73270A4BBB78ABB3A3525395B84A3`.
I took no part in developing or repairing the proof.
The assignment supplied the target, scope, questions to test and adoption metadata for other materials.
I formed my initial findings from the proof and the cited mathematical passages with assessment histories excluded.
I then checked the relevant input decisions, selected review passages, source coverage and context.
I used no development dialogue, author defense, private guidance or draft.

The [individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) and the [weighted zero test](../../strategies/Yin_S_G0075.md#exceptions) identify the context.
For the ordered inputs of C1011 v9, (2) and (4) require a positive lower limit of $\mathcal H/(k^2\log N)$ under the stated rank, spectral and integrality hypotheses.
The proposed upper estimate concerns the input and spectral conditions before imposing output integrality.
This intermediate review makes no Task determination.

### A single integer array for all primes

Translation gives $u_k=(-1)^kW(1)\ne0$ and $\sum_j|u_j|\le\prod_\ell(1+|\alpha_\ell-1|)\le(1+H)^k$.
In $[z^i]z^j(1+z)^{s-j}$ only $s<j\le i$ can contribute for $i>s$.
The coefficient there is $(-1)^{i-j}\binom{i-s-1}{j-s-1}$, giving both expressions in (9).
For $p>4k$ dividing $\binom nk$, the unique numerator multiple is $n-t_p$ and the denominator is a unit.
Thus $t_p<k$ and $e_p=v_p(n-t_p)$.
Modulo $p$ the factor $(1+z)^{n-t_p}$ has no terms of positive degree through $J<p$, giving the row $s=t_p$.
The leading coefficient of $D_t$ is $(-1)^{k-t-1}u_k/(k-t-1)!$.
When $p\nmid u_k$, distinct evaluation points give (10), including the nonzero constant case $t=k-1$.

The binomial logarithm is $k\log N+O(k)$.
The factorial floor difference is zero or one at each prime power, so $\lambda_p\le\log n$.
The dyadic central binomial estimate bounds the number of primes through $4k$ by $O(k/\log k)$.
Their loss relative to $k\log N$ is $O(1/\log k+1/\log N)$, independently of any product hypothesis.
For $p\mid u_k$ the sum of distinct prime logarithms is at most $\log|u_k|=O_H(k)$.
Using $h_p\le J$ and $e_p\le\log n/\log(4k)$ gives (11) with the same vanishing relative bound at scale $k^2\log N$.

For the polynomial $g$ in the triangle argument the adjacent entries are $g_i$ and $g_{i+1}-g_i$.
Its degree is $k+i-s-1$ since $u_k\ne0$, even with repeated roots or zero values of $\alpha_\ell$.
At degree $i$ the first entry is nonzero, and at degree $i+1$ the leading coefficient precludes $g_i=g_{i+1}=0$.
In higher degree those two zeros would give a multiple zero at the origin of $g^{(i)}$.
For a real-rooted polynomial the inherited multiplicities and one root in each open gap exhaust the derivative degree.
Iterating the inheritance of multiple zeros contradicts $g(0)=1$.

Multiplication by $1+z$ in (9) gives the adjacent sum recurrence.
A run of length $L$ yields lengths $L,L-1,\ldots,1$ because the left endpoint advances with the row and $t+L-1\le k-2$ by (10).
At least $\sum_{j=1}^L\lfloor j/2\rfloor=\lfloor L^2/4\rfloor\ge L(L-1)/4$ cells are nonzero integers.
The shrinking column intervals for distinct runs at one prime are disjoint.
For each nonzero cell the product of the distinct primes whose triangles contain it divides $C_{s,i}$, so their logarithms sum to at most $\log|C_{s,i}|$.
There are at most $kJ$ cells of modulus at most $2^J(1+H)^k$, giving (1) simultaneously.
For $L\ge\delta k\ge2$ the factor $2\log n/(\delta k\log(4k))$ converts the bound to $O_{H,\delta}(k^2\log n/\log k)$ for the weighted lengths.
Together with (11) this proves (2), allowing singletons to contribute zero in (1).

### What the block count fixes

In units of $k^2\log N$ the losses from $p\mid u_k$ and $h_p<r$ are eventually at most $\epsilon/8$ and $3\epsilon/8$ respectively, since $r\le\epsilon k/4$.
The remaining primes have $h_p\le k$ and $t_p\le k-r-1$, so their weight is at least $(\epsilon/2)k\log N$.
The $B=O_\epsilon(1)$ intervals cover these residues since $k-r\le Bd<k-r+d$.
Also $T+d\le Bd-1+d<k$ by $4d\le r$.
Averaging gives (3).

Fix $n,k,T$ and exactly the tail $u_{T+d+1},\ldots,u_k$.
At $T-d+1\le t\le T$, cancellation of that tail gives degree at most $T+d-t-1\le2d-2<r$ for a nonzero difference of the two $D_t$.
The $r$ common zeros force equality modulo $p$ in the binomial basis since the arguments are distinct and the factorials are units.
This recovers congruences from $u_{t+1}$ through $u_{T+d}$, covering the whole block even at $t=T$.
The entries through $u_T$ may vary.

For $L=\lceil(\log(1+H)+2)k/\log k\rceil$ the relative weight removed in any $L$ draws is $O_H(1/\log k+1/\log N)$.
Every representative therefore retains qualifying weight at least $\epsilon k\log N/(4B)$ against total weight at most $2k\log N$ before each draw.
Multiplication of conditional probabilities gives the lower bound $(\epsilon/(8B))^L$ for that representative.
For a fixed sample the first $r$ indices at each prime give at most $2^{JL}$ assignments.
A collision forces block equality because the distinct prime product exceeds $(4k)^L>2(1+H)^k$.
Linearity of expectation bounds the number of blocks by $2^{JL}(8B/\epsilon)^L$, giving (4).
The bound is conditional on the specified tail and allows individual compatible polynomials.

### Simultaneous prescription and real roots

For $8\mid k$ and $n=k^8$, the numerator interval of $\binom{n-k/4}{k/4}$ picks out exactly $k/4\le t_p<k/2$ among $p>4k$.
Each valuation is the same $e_p\le8$ as for $\binom nk$.
The lower bound $(k/4)\log(4k^7-1)$ loses $O(k)$ at small primes, leaving a sum of distinct prime logarithms at least $(7/32)k\log k-O(k)$.
Stopping before exceeding $(k/8)\log2$ loses at most $8\log k$, proving (5) before the sets are chosen.

For $m=k-t$ the polynomial (12) is monic of degree $m-1$ with $m>k/2$.
The extra root $-1$ lies outside $0,\ldots,J-t-1$ modulo $p$.
The chosen roots give exactly $S_p$ even at either endpoint, and the leading term forces $u_k=(-1)^{m-1}(m-1)!$ modulo $p$.
These conditions fix precisely the degrees below $m$ in $W(1+Y)$.
The variation $c(X-1)^m$ preserves them and the nonzero value at one.
Every multiple root over the algebraic closure must annihilate $(X-1)W_0'-mW_0$, of degree $k$ with leading coefficient $t\ne0$ modulo $p$.
Each possible root different from one excludes at most one parameter, and $W_c(0)=0$ excludes one more.
Since $p>4k$, each prime admits a parameter giving squarefree reduction of $W$ and both unit conditions in (6).

The corrections have degree at most $3k/4$.
The monic basis $1,R_1,\ldots,R_{3k/4}$ gives an invertible triangular change over every residue ring.
The moduli $4$ and the selected primes are pairwise coprime, so each basis coefficient has a simultaneous representative in $[0,4M-1]$.
The recurrence gives $R_j\equiv X^j\bmod4$ for $j\ge1$.
Thus $W\equiv X^k+2\bmod4$ meets monic Eisenstein at two.
On $[0,8]$ the perturbation has modulus at most $(4M-1)(2^{3k/4+2}-3)<16\cdot2^{7k/8}$ by the cosine identity.
This is eventually smaller than $2^{k+1}$ uniformly in all choices.
The alternating signs at the $k+1$ extrema force exactly one simple root in each open gap.
The largest exceeds $4+4\cos(\pi/k)$ and tends to eight, and irreducibility excludes one.
Choosing every second index starting at $t+1$ gives $k/8$ isolated zeros ending at $t+k/4-1\le J$.
For any prescribed sets, $(k/8)\log M\le\sum_{p\in\mathcal S}\lambda_p h_p\le k\log M$ proves (7).

### A common second input and the spectral bounds

The exponents in $Q$ give degree $n$ and $T_k(X-2)$ has $k$ distinct roots in $(0,4)$, none at one since $2\cos(2k\pi/3)$ is either $2$ or $-1$.
The ranks are $n$ and $n/4-k-3$, with at least $k$ distinct roots in each list.
The recurrence gives zero centered sums and centered square sums $2k$ and $8k$ for $T_k$ and $W(4+Y)$ respectively, since $3k/4<k-2$ eventually.
Translation gives the exceptional power sums $(4k,24k)$ and $(2k,6k)$ for $W$ and $T_k(X-2)$.
Restoring the other entries yields (13) for every construction with this same $Q$.
I obtain $l=3n/4+2k+4$, $\mu=1/4$ and $V=3/16+(4k+12)/n$, hence $k=o(l)$ and $nV/k\to\infty$.
The value $7/12$ uses the limiting law with masses $3/4,1/4$ at zero and one, without passing a singular integral through weak convergence.

Uniform permutation gives the single divisor $\binom ni$ at each index.
For an upper half-plane spectral variable, zero entries in the fixed nonnegative list give nonzero constant factors in the diagonal polynomial.
In the specialization equation of v7 a nonconstant diagonal gives an average of reciprocal differences $q$ satisfying $\Im q>(-\Im z)|q|^2$ even after padding the average with zeros, by convexity of the squared modulus.
The reciprocal difference for a specializing coordinate in the closed lower half-plane satisfies the opposite weak inequality, and a constant diagonal persists.
Successive specialization and conjugation therefore give real roots, and the common sign at negative arguments excludes negative roots.
For a varied coordinate $w$ the vanishing increment $1/R_w$ in v7 must lie in the open upper half-plane whenever $R_w\ne0$ there.
Thus $\Im R_w\le0$, forcing simple real poles with positive residues by the angular sign of the principal part.
For a coordinate increase the resulting sum of simple fractions decreases strictly between poles when the sum is nonempty.
The positive level given by the reciprocal increment moves one copy at each pole into the following open gap or final ray and leaves all other copies fixed.
Thus at most one copy crosses any strict threshold, including when a root starts at four.
An empty pole set changes nothing, and a decrease reverses the comparison.
This works at length $n$ with both lists in either order.

Keeping only the entry four of the second list gives $\rho\ge4(1+3k/n)>4$ by monotonicity.
Raising the first exceptions to eight bounds $\rho$ from above by the largest root of $F_8$.
For $X>4$ division by $Q(X)>0$ leaves the uniform average over the $k$ changed positions, namely $e_k(y)/\binom nk$.
For $X\ge4+k^{-3}$ the loss from the entries equal to one is at most $7n/12$ and the other positive entries cost at most $28(k+1)k^3$.
Thus $s_1\ge n/3$ eventually and $|s_q|\le nD^q$ for $D=1+28k^3$.
Starting with $e_0=1$, the induction bound through $j-1$ gives $e_{j-q}/e_{j-1}\le(6k/n)^{q-1}$.
In the logarithmic derivative identity the relative error against $s_1e_{j-1}$ is at most $18kD^2/(n(1-6kD/n))=O(k^{-1})$ uniformly through $j=k$.
This is eventually below one half, so $e_j\ge ne_{j-1}/(6j)>0$ and $F_8$ has no root on that ray.
Starting from $Q$, the $k$ changes permit at most $k$ roots above four.
Since $\cosh u\ge1+u^2/2$, each costs at most $k^{-3/2}$, proving (8).

### Denominators and scope

The coefficient of $X^{n-1}$ is $-(n+3k)/4\in\mathbb Z$.
Using $2e_2=e_1^2-\sum x_i^2$ twice gives the displayed numerator at $X^{n-2}$ over $2n(n-1)$.
Multiplying that numerator by sixteen and reducing modulo $n$ gives $16(9k^2-23k)(-4k-12)$.
Its absolute value lies strictly between zero and $n=k^8$ eventually.
This necessary divisibility test involves no cancellation of sixteen modulo $n$.
Some prime dividing $n$, hence at most $k$, already witnesses the failure at index two.

In the lift each coefficient at index $i$ multiplies $z^i(1+z)^{2(n-i)}$.
The unit triangular recovery preserves the first failure at $z^2$ and forces every nonzero clearing scalar to be an integer of modulus at least two.
The lifted quadratic has a double circle root at either endpoint, a circle pair in the interior and a single exterior root for $x>4$.
The logarithmic boundary singularities are integrable, and the centered Jensen formula gives $m(c\mathcal L_F)=\log|c|+\mathcal E(F)$ with multiplicities and no degree normalization.
Every integral clearing of the whole lift therefore costs at least $\log2$.
This gives no bound on a separately extracted integral factor.
Since $\log N=7\log k$, the contribution in (7) divided by $k^2\log N$ tends to zero and the remaining primes are uncontrolled.

### Evidence used

I checked the cited input sections against the relevant passages of [R2966](Yin_R_G2966_v1.md#finding), [R3051](Yin_R_G3051_v1.md#finding), [R3056](Yin_R_G3056_v1.md#finding), [R3057](Yin_R_G3057_v1.md#finding), [R3062](Yin_R_G3062_v1.md#finding), [R3063](Yin_R_G3063_v1.md#finding), [R3066](Yin_R_G3066_v1.md#finding) and [R3069](Yin_R_G3069_v1.md#finding).
I checked the direct source uses against the local units below and found their recorded coverage sufficient.
I relied on the recorded source inspections and did not independently reread the original publications or re-audit the full earlier Claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1011 v11 statement](../../claims/Yin_C_G1011_v11.md#statement) | I checked all hypotheses, quantifiers and conclusions in (1)–(8), including the common choice of the second input. |
| [Finding](#finding) | [C1011 v11 context](../../claims/Yin_C_G1011_v11.md#origin) | I checked the distinction between the necessary lower bound for integral products and the proposed opposing estimate. |
| [Finding](#finding) | [Integer coefficients](../../claims/Yin_C_G1011_v11.md#table) | I checked translation, both expansions in (9), reduction, degree and the weights in (10)–(11). |
| [Finding](#finding) | [Consecutive zeros](../../claims/Yin_C_G1011_v11.md#triangles) | I checked all possible adjacent degeneracies, divisibility propagation, simultaneous counting and the conversion to long runs. |
| [Finding](#finding) | [Conditional count](../../claims/Yin_C_G1011_v11.md#blocks) | I checked the interval selection, exact tail, common zero interpolation, sampling probabilities and injection. |
| [Finding](#finding) | [Prime selection](../../claims/Yin_C_G1011_v11.md#primes) | I verified the numerator interval, valuation bounds, available logarithmic weight and stopping loss. |
| [Finding](#finding) | [Prescribed reductions](../../claims/Yin_C_G1011_v11.md#residues) | I checked both endpoints, the free coefficient and the exclusions for multiple roots and zero values. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G1011_v11.md#roots) | I checked the simultaneous congruences, irreducibility, uniform perturbation, true root locations and weighted contribution. |
| [Finding](#finding) | [Second input](../../claims/Yin_C_G1011_v11.md#inputs) | I checked the degrees, rank fractions, distinct roots, power sums, variance and limiting comparison. |
| [Finding](#finding) | [Extremal roots](../../claims/Yin_C_G1011_v11.md#spectrum) | I verified the permutation ratio, uniform positivity induction, strict threshold count and total exterior bound. |
| [Finding](#finding) | [Clearing the lift](../../claims/Yin_C_G1011_v11.md#cost) | I checked both coefficients, the divisibility failure at index two, triangular recovery and the leading coefficient cost. |
| [Finding](#finding) | [Limits of the result](../../claims/Yin_C_G1011_v11.md#limits) | I checked the fixed-tail restriction, the missing prime contribution and the scope for factors and the full question. |
| [Finding](#finding) | [C1011 v9 statement](../../claims/Yin_C_G1011_v9.md#statement) | I compared the ordering, ranks, variance, limiting law and integrality hypotheses in (2)–(4). |
| [Finding](#finding) | [C1011 v9 prime weights](../../claims/Yin_C_G1011_v9.md#matrix) | I verified that (8) needs only growth of both parameters for the present use. |
| [Finding](#finding) | [C1011 v9 remaining estimate](../../claims/Yin_C_G1011_v9.md#limits) | I checked the normalization and the scope of (23) before imposing integrality. |
| [Finding](#finding) | [C1003 v4 derivatives](../../claims/Yin_C_G1003_v4.md#mean) | I checked the inheritance of multiple roots using the degree count for real-rooted polynomials. |
| [Finding](#finding) | [C1003 v4 prime count](../../claims/Yin_C_G1003_v4.md#large) | I used the factorial floor bound and the dyadic estimate with cutoff four times the exceptional count. |
| [Finding](#finding) | [C1011 v10 recurrence](../../claims/Yin_C_G1011_v10.md#moments) | I checked the monic cosine recurrence and its normalization for the two intervals. |
| [Finding](#finding) | [C1011 v10 coefficient identity](../../claims/Yin_C_G1011_v10.md#means) | I checked the logarithmic derivative identity for signed entries at every order needed. |
| [Finding](#finding) | [C1011 v10 thresholds](../../claims/Yin_C_G1011_v10.md#cost) | I checked the fixed zero factors and reversal for decreasing coordinates. |
| [Finding](#finding) | [C1011 v4 permutation bounds](../../claims/Yin_C_G1011_v4.md#bounds) | I checked the permutation formula, specialization with zero entries, monotonicity and the lower bound in (5). |
| [Finding](#finding) | [C1011 v7 polarization](../../claims/Yin_C_G1011_v7.md#slots) | I checked the length convention in (6) and half-plane specialization when the diagonal degree drops. |
| [Finding](#finding) | [C1011 v7 interlacing](../../claims/Yin_C_G1011_v7.md#interlace) | I checked the pole expansion (7), retained multiplicities and the number of roots crossing four. |
| [Finding](#finding) | [C1011 v1 recovery](../../claims/Yin_C_G1011_v1.md#lift) | I checked the triangular system at full degree with an arbitrary nonzero scalar. |
| [Finding](#finding) | [MSS15 source scope](../literature/MSS15/Yin_U001.md#mss15-u001) | I checked the recorded inspection of arXiv v2, pages 1–4, and the limits of the theorem coverage. |
| [Finding](#finding) | [MSS15 definition](../literature/MSS15/Yin_U001.md#finite-free-definitions) | I checked Definition 1.4, page 3, (4), for the signs and the single binomial divisor at dimension $n$. |
| [Finding](#finding) | [MSS15 unit on divisibility](../literature/MSS15/Yin_U001.md#rationality-divisibility-and-denominators) | I checked the unit's deduction (3) at indices one and two. |
| [Finding](#finding) | [Con26d monic criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the recorded monic Theorem 4.1 on pages 3–4 against the congruence modulo four. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability convention of arXiv v1, section 1, pages 1–2. |
| [Finding](#finding) | [Den09 unit on the root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the unit's deduction of the one-variable formula including the scalar and multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition record for Part I, section 1.2, pages 3–4, (1.2), including boundary zeros. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope and total logarithmic normalization only, leaving completion outside this review. |
