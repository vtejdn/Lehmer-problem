---
author: Yin
---

# Independent review of the simultaneous integrality tests in C910 v23

## Finding

I find the entire argument valid for the stated complex reciprocal inputs, including both bounds in (3) and the uniform cutoff in (2).
This is an intermediate integrality criterion.
It gives no estimate on the total logarithmic Mahler measure of an integer polynomial and makes no Task determination.

At 2027-01-01T20:43 UTC I completed this review as a separate agent for Sheng Yin in a fresh context with no role in developing the proof.
I checked the entire working [candidate](../../claims/Yin_C_G0910_v23.md#statement) with SHA-256 `C2E9BCE5C4004A0E08AC98687CD89703EBE86E113CB1D985300AB1F6CECEAACC`.
I first read the candidate and the relevant mathematical arguments in its dependencies with assessment histories excluded.
I formed my initial findings before inspecting the selected input decisions, source evidence and relevant earlier findings.
I received no proof discussion or author defense.

### From complex coefficients to a denominator

For $0\le i\le s$, the term $X^s(X+X^{-1})^{s-i}$ has highest power $X^{2s-i}$ with coefficient one.
Successive subtraction recovers the coefficients of $F$ over the same ring and reciprocity determines the lower half of $P$.
This also transfers every initial integral prefix in either direction.
Each occurrence of a root $y$ of $F$ supplies the quadratic $X^2-yX+1$, including a double root when $y=\pm2$.
Changing any representative reindexes the signs, and relabelling the pairs reindexes the permutations.
For integral coefficients both roots of every pair are algebraic integers by monicity and transitivity of integrality, so even negative exponents preserve integrality.

With the single nonzero exponent fixed at a given label and with its sign fixed, there are $2^{s-1}(s-1)!$ choices left.
Both signs count even when the two roots coincide.
The unrepeated product equals the primitive reading since exchanging roots in the linear factors gives the sign $(-1)^{2s\varphi(j)}=1$.
If a positive power satisfies a monic integer equation, substitution gives one for its base, including zero.
Pairing the primitive roots therefore gives integral unsquared products of $F$ on distinct traces, with the singleton values at orders one and two carrying only the signs $1$ and $(-1)^s$.

The algebraicity step of C910 v22 needs only $s$ distinct groups here, available since $H\ge 9d/10$.
In particular it works before any count of groups after reduction.
Over $\overline{\mathbb Q}$ the leading homogeneous products split into linear evaluations of polynomials of degree below $s$.
Keeping the other relations in $I$, multiplication by $U$ maps $S/(I,V)$ onto the kernel of $S/(I,UV)\to S/(I,U)$ in the coefficient polynomial ring $S$.
Thus splitting bounds the quotient dimension by the sum of the final dimensions.
Each is one by Vandermonde since different trace groups are disjoint.
Replacing each leading relation by the full relation with its algebraic observation lowers the remaining degree, so the same finite spanning set suffices even for zero observations.
Evaluation makes the powers of each coefficient linearly dependent over $\overline{\mathbb Q}$.
This puts all coefficients in a number field.

### Reduction and the selected labels

A nonintegral coefficient has a negative order at some finite prime by factorization of its principal fractional ideal.
At any such prime above $p$, scaling $F$ by the inverse of a coefficient of least valuation gives nonzero reduction of degree at most $s-L-1$.
The monic term and the next $L$ coefficients vanish on reduction.
Each scaled product on a nonempty trace group has positive valuation or is zero, and every individual evaluation is locally integral.
Thus some evaluation reduces to zero in each group.
Reduction preserves orders prime to $p$ by separability of $X^t-1$ for $p\nmid t$ and kills the $p$-part.
Equal traces give the same quadratic, hence the same order even in characteristic two.
The degree is therefore at least $H-\lfloor H/p\rfloor$ without any assumption on residue degrees.
For $p\ge3$ this is at least $2H/3>s$, leaving only $p=2$ and giving $m=s-\lceil H/2\rceil\ge L+1$.

Fix one extension of this prime to a common field of the roots and nodes.
For $v(x_i)\ne0$ the two summands in $y_i$ have different valuations, so $v(y_i)=-|v(x_i)|$.
For $v(x_i)=0$ both are units and $v(y_i)\ge0$, allowing $y_i=0$.
There must be a negative trace valuation since otherwise $F$ is locally integral.
Replacing each factor with negative trace valuation by $1-Y/y_i$ leaves a product reducing to the monic product of the remaining factors.
Its scaling differs from the preceding normalization by a unit.
For each required odd order $t$ at least one of the vanishing trace nodes therefore equals the reduced trace of a unit pair.
Both reductions solve the quadratic of a primitive $t$-th root and its inverse, so each has order exactly $t$.
At $t=1$ the reduced trace is zero and the quadratic is $(X-1)^2$ in characteristic two.
Distinct odd orders require distinct labels, and repeated roots only add available occurrences.

### The common place and the signed assignments

Every entry in the second test is positive.
Orienting each pair to have nonpositive valuation makes at least one summand strictly negative in the valuation of the monomial $M$.
Then $v(M-1)=v(M)<0$.
For a nonzero integral product some other factor must have positive valuation.
For a zero product one can choose a vanishing factor.
In either case the monomial $M'$ at the chosen factor is a unit reducing to one, with $M'=1$ in the vanishing case.
With $e=\operatorname{ord}(2)$ we have $\sum_i\epsilon_i a_{\sigma(i)}\operatorname{ord}(x_i)=e v(M')=0$.
Thus the uniformizer powers cancel exactly in (4), including at ramified primes and for negative orders.

For large $H$ every prime $q$ in $(H/3,H]$ is odd and $3q>H$.
Among the selected labels only the label for $q$ has order divisible by $q$.
After the signed values on all $m$ other labels are fixed, their contributions cancel in the quotient of two solutions of (4), regardless of their orders.
The quotient at the label for $q$ has order dividing $q$ and its inverse has order prime to $q$ from the remaining selected labels.
It is one, so the exact order $q$ forces the two signed values to agree modulo $q$ and hence exactly since $2B<q$.
Each permutation uses distinct input positions for all $k$ such labels, requiring the full multiset even when several absolute values agree.

### Uniformity of the count

The central binomial lower estimate and the dyadic upper estimate give $\vartheta(H)-\vartheta(H/3)\ge H(\log 2)/3-o(H)$.
Each prime contributes at most $\log H$, giving the required absolute lower bound on $k$.
For fixed multiplicities the multinomial count gives the displayed coefficient in the candidate.
Evaluating the nonnegative series at $\lambda=s/B$ bounds the probability by the product of the Poisson tails times $s!e^s/s^s\le es$, using the integral bound on $\log((s-1)!)$.
The floor in $B$ gives $\lambda\le s/(9s/40-1)\le6$ eventually.
For $1\le r\le17$ the tail is at most $1-e^{-6}$, and for $r\ge18$ it is at most $e^6 2^{-r}\le2^{-r/2}$.
Taking $\rho=\max\{(1-e^{-6})^{1/17},2^{-1/2}\}<1$ bounds every tail by $\rho^r$, including at $r=0$.
The product is at most $\rho^k$ for every distribution of the required multiplicities.

Allowing all $(2B)^m$ signed lists covers every possible input, including lists with repeated entries, and any infeasible list contributes zero.
The union bound gives $m\log(2B)\ge k\log(1/\rho)-\log(es)$, hence $m\ge A H/\log^2 H$ for an absolute $A>0$ and all sufficiently large $H$.
This and $m\ge L+1$ hold separately.
For the finitely many smaller admissible $H$, the latter inequality gives $m\ge1$, so decreasing $A$ suffices.
For $H\le d$ satisfying (2) and large $d$, we have $H\ge9d/10$ and $m\le(d-H)/2\le cd/(2\log^2 d)$, a contradiction for $0<c<9A/5$.
Larger cutoffs contain both tests at $H=d$, and the full test with $j\|a\|_\infty\le H$ contains both required families.

### Input evidence and limits

I checked the cited steps directly and found the recorded sources adequate for these uses.
Bell's 2017 notes, p. 3 and Theorem 7 on p. 6, give the monic product and integer coefficients, including $\Phi_1(Z)=Z-1$.
The Stacks Project, Tag 00GQ, applies because the inclusion of integer rings in the finite extension is injective and integral.
Tag 09E8 and BGH21 v5, Section 2, p. 4, supply the local conventions used here.
I used the local source inspections at these passages and did not re-audit the original proofs.

Each of the six earlier Claim versions in the bindings selects a proved decision.
I checked the corresponding pre-assessment body hashes and relevant passages in [R3448](Yin_R_G3448_v1.md#finding) and [R3449](Yin_R_G3449_v1.md#finding) for primitive readings, [R3424](Yin_R_G3424_v1.md#finding) for triangularity and [R3417](Yin_R_G3417_v1.md#finding) for orders.
I also checked [R3434](Yin_R_G3434_v1.md#finding) for the finite quotient and [R3427](Yin_R_G3427_v1.md#finding) and [R3394](Yin_R_G3394_v1.md#finding) for the prime estimates.
The sharp primitive cutoff $2s-1$ in C910 v22 provides the comparison in the opening paragraph.
This review covers only the indicated interfaces of those earlier claims.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C910 v23 comparison](../../claims/Yin_C_G0910_v23.md#origin) | I checked the primitive threshold comparison and the role of signed permutations as indices. |
| [Finding](#finding) | [C910 v23 statement](../../claims/Yin_C_G0910_v23.md#statement) | I checked representative independence, integrality, both tests, the cutoff, the full test implication and both prefix bounds. |
| [Finding](#finding) | [C910 v23 orders](../../claims/Yin_C_G0910_v23.md#orders) | I checked multiplicities, arbitrary complex inputs, all denominator primes and selection of the odd orders at one place. |
| [Finding](#finding) | [C910 v23 residues](../../claims/Yin_C_G0910_v23.md#residues) | I checked negative and infinite valuations, unit parts and the exponent multiset forced by each fixed assignment. |
| [Finding](#finding) | [C910 v23 count](../../claims/Yin_C_G0910_v23.md#count) | I checked the multinomial identity, uniform tails, union bound and absolute constants through the final implication. |
| [Finding](#finding) | [C1038 v3 local coordinates](../../claims/Yin_C_G1038_v3.md#local) | I checked the integral triangular change of coefficients and its use for repeated inverse pairs. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I matched the cyclotomic definition and integrality at every positive index. |
| [Finding](#finding) | [C910 v22 statement](../../claims/Yin_C_G0910_v22.md#statement) | I matched the reciprocal class, the integral prefix and the unrestricted primitive cutoff with either or both signs. |
| [Finding](#finding) | [C910 v22 nodes](../../claims/Yin_C_G0910_v22.md#nodes) | I checked the unsquared trace readings, endpoint signs and disjoint reduced orders. |
| [Finding](#finding) | [C910 v22 necessity](../../claims/Yin_C_G0910_v22.md#necessity) | I checked algebraicity using only the number of groups before reduction and the separate degree cost at a denominator. |
| [Finding](#finding) | [C910 v19 algebra](../../claims/Yin_C_G0910_v19.md#algebra) | I checked the quotient dimension inequality and specialization used in C910 v22. |
| [Finding](#finding) | [C1036 v7 places](../../claims/Yin_C_G1036_v7.md#places) | I checked the conversion between normalized valuation and integer order in the common field. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked lying over for the prime extended to the field of roots and nodes. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the discrete valuation setting for the finite separable number fields in use. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I matched the fractional ideal order and ramification factor underlying C1036 v7. |
| [Finding](#finding) | [C910 v18 small primes](../../claims/Yin_C_G0910_v18.md#small) | I checked the lower bound for the number of primes in the required interval with the upper endpoint set to $H$. |
| [Finding](#finding) | [C1036 v3 primes](../../claims/Yin_C_G1036_v3.md#primes) | I checked the central binomial estimates used for the prime interval in C910 v18. |
