---
author: Yin
---

# Independent review of the linear rank bound in C1004 v34

## Finding

At 2026-12-31T03:27 UTC I found no mathematical gap in (1) through (5) or in the auxiliary assertions of [C1004 v34](../../claims/Yin_C_G1004_v34.md#statement).
This finding covers the complete working file with SHA-256 `297DC9A72324C14463863A9CFC1337B35A170B67F7B3B8CE165D079218B73A80`.
I reviewed it as a separate Codex agent for Sheng Yin in a fresh context with no role in developing the argument.
The assignment supplied the scope, earlier adoption metadata and the fixed candidate.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
I then checked the source evidence, the fixed decisions for v22, v31 and v32 and the pertinent portions of R3009, R3018 and R3021.
I checked the new argument directly and used no earlier verdict on it.

### Support and size of the lift

In the two Chinese remainder coordinates, subtracting adjacent slices retains exactly the divisors with the indicated exponent of $q$.
For the last nonzero difference $G_i$ with $i>0$, induction gives at least $M_1q^i/B_*$ positions where the two slices differ.
At each such position the value on all lifts divisible by $q^i$ is $F_i$, since every later difference vanishes.
If this value is zero, the preceding slice contributes $(q-1)q^{a-i}$ nonzero lifts.
Either count supplies at least $q^{a-i}$, also for $q=2$ and $i=a$.
For $i=0$ the first coordinate is free.
This proves the support bound over either group, with the singleton as base case and only zero possible for $B_*<1$.

Write $w_i=q^{a-i}$ and set $w_{a+1}=0$.
In the triangle inequality for $\sum_i w_i\|G_i\|_1$ the coefficient of $\|F_i\|_1$ is $w_i+w_{i+1}$.
Dividing by the actual slice count gives $(q+1)/(q-1)$ for $i<a$ and one for $i=a$.
When $G_i$ is the only nonzero child, it replicates exactly $w_i$ times, preserving normalized mass.
Every nonzero child has mass at least one by support and $s_i=s/w_i$.
While $q>4A_*+1$ and $A\le A_*$, the excess over $A$ in the upper bound for $\sum_i A_i$ is at most $2A/(q-1)<1/2$.
On a split each continuing mass therefore drops by at least $1/2$.
Processing those primes first makes the bound $A\le A_*$ inductive throughout that stage.

For the stronger estimate let $T$ be the sum of absolute leaf values with all replications counted below the current node.
Then $T=\sum_i w_iT_i$, and $(T/s)/A$ is at most the largest nonzero child ratio times $\sum_i A_i/A$.
The ratio starts at one at a nonzero leaf, and zero subtrees contribute nothing.
Each path costs at most $(1+1/(2A_*))^{2A_*}\le e$ at the large primes.
For the other primes each full prime power is processed once.
For $n=\lfloor x\rfloor\ge2$ the factorial count gives $\sum_{q\le x}\log q/(q-1)\le4\log(n!)/n\le4\log x$ over primes.
Under the normalized reciprocal weights this is the mean of the logarithm by geometric summation.
At least half the weight therefore lies through $x^8$, where the harmonic sum is $O(\log(2x))$.
Squaring the reciprocal Euler product bound at $x=4A_*+1$ bounds the product of the remaining factors in (9).
Each nonzero leaf corresponds to a unique divisor $t\le B_*$ and replicates $M/t$ times.
Thus the estimate controls $\sum_t(M/t)|\widetilde u_t|$ before cancellation and implies (8), even with ties for least representatives.

### The initial interval in Fourier inversion

Grouping the inverse transform by the order $t$ gives (11) since negation preserves primitive classes and $Y_j$ depends only on the gcd.
The order classes have sizes $\varphi(m)$, giving exactly $d_0$ for the unnormalized norm.
As $p\nmid M$, division by $M$ is valid modulo $p$.
The surviving terms have $M/t\ge L+1$, and the Ramanujan formula uses only divisors of those $t$.
This gives $s=L+1$ and $A_*\le d_0/(L+1)$.
The Fourier sum on multiples of each allowed divisor $b$ vanishes through $L$ because $M/b\ge L+1$.
Every nonzero entry of $U-\widetilde F$ costs at least $p$ in absolute value, proving (10) with distinct frequencies.
For empty input or $L\ge M$ the residue function is zero, so the same bound holds.

Dividing the replicated bound by $L+1$ bounds $\sum_t|\widetilde u_t|$ by an absolute constant times $(d_0/L)\log^2(2+d_0/L)$.
The stated large prime condition makes this strictly less than $p/2$.
The lift is then centered everywhere, vanishes wherever $U$ vanishes and has norm at most $d_0$.
The residual support has size at most $2d_0/p$.
On the $H_0$ grid the residue is identically one for the displayed example, and subtracting one leaves weight $-p$ at frequency zero alone for $p>2$.

### Normalization and one prime layer

The binomial bounds in v32 give positive linear lower and upper bounds for $\vartheta$ at large arguments.
Choosing the endpoint ratio larger than the ratio of the upper to lower constants and increasing $C_3$ gives (12) throughout $x\ge1$.
There is some nonzero $V_j$ through $r$ by the Vandermonde determinant.
I read the index sentence after the definition of $h$ in this sense.
The minimum valuation is taken over all positive indices where the infinite sequence is nonzero.

The stronger reading that a minimizer must occur through $r$ does not follow from Vandermonde uniqueness.
For a test of that step alone take $r=p$ and bases $2,\ldots,p+1$.
Solve the Vandermonde system over the rationals with $V_1=\cdots=V_{p-1}=0$ and $V_p=1$, then clear denominators.
Every weight is nonzero since deleting any node leaves an invertible system on the first $p-1$ indices.
The characteristic polynomial gives $V_{p+1}=(\sum_i\lambda_i)V_p\ne0$, so the minimum is attained later.
The proof only needs a nonempty set of indices and its global minimum valuation.

All nonzero terms have index divisible by $h$, so rotation by $\zeta_h$ preserves the coefficients by uniqueness.
Each orbit has size $h$ and gives one distinct nontorsion $h$-th power with its original signed integral weight after division by $h$.
In particular $h\mid r$, and any minimizing index $j$ gives $V'_{j/h}\ne0$ with $p\nmid j/h$.
For (14) the orders $l,pl$ with $p\nmid l$ supply the difference $v_l-v_{pl}$, and the higher powers contribute only on multiples of $p$.
At every stage before $a$, stripping powers of $p$ keeps the index in the current interval and forces the first sum to vanish throughout it.
Thus iteration gives exactly $a_{hm}$ through $\lfloor N/h\rfloor$, including the identity when $a=0$.
The totient ratio is at least $h(1-1/p)$, so (13) and $h\le r$ give all three bounds in (15).

Each nonzero signed weight at $p^il$ with $i\ge1$ contributes to at most two differences, with cost ratio at most $(p+1)/(p-1)\le3$.
Averaging gives $p^kL_k\le12xN'/K\le N'/16$.
At $p\nmid j$ the two changing prime power indicators give $+p^k$ and $-p^k$ at exponents $k$ and $k+1$.
Multiplication by $1-\zeta_p^j$ includes the omitted indices with both sides zero.
The number of bases is at most $4r'+2L_k\le N'/(4p^k)$, hence at most the available integer length.
Powers, mergers and rotations preserve separation of torsion from nontorsion, so uniqueness yields (16) globally on the indicated indices.

### Reduction at a prime above $p$

Work in the finite extension generated by the bases and $\zeta_p$.
The ideal generated by $p$ in its ring of integers is proper since $1/p$ is not integral, so a prime above $p$ exists.
Powering multiplies valuations by a positive integer and rotation preserves them.
Consequently the masked identity splits by valuation sign in characteristic zero, before any reduction.

For the nonnegative part collect equal bases in $W_j=Y^+_{p^{k-1}j}$ and discard cancellations.
For each remaining class $A$ modulo roots of unity, projection gives $D_A(j)=W_A(j)-\sum_{C^p=A}W_C(pj)$ supported on multiples of $p$.
Rotation stays within a class, and uniqueness forces each surviving orbit in $D_A$ to have $p$ terms of equal integer weight.
Its value is zero off multiples of $p$ and a multiple of $p$ in $\mathcal O$ on them.
A cycle of length $t$ would make the $(p^t-1)$-st power of a base torsion.
Thus one can process every class after its predecessors, obtaining $W_A(j)\in p\mathcal O$ at every positive $j$ since the predecessor values are already controlled at $pj$.
Only the chosen prime and the single equality (16) are used.
This also covers complete cancellation of $W$.
Signed integer coefficients reduce to the prime field and are fixed by Frobenius.
Hence $\overline{W_j}=(\overline{Y^+_j})^{p^{k-1}}=0$ implies $Y^+_j\in\mathfrak m$ even with ramification.

For the negative part, $Y^-_j=S'_j-Y^+_j$ is integral at this place through $N'$.
Each reciprocal base lies in $\mathfrak m$, so every nonconstant coefficient of the displayed annihilator lies there.
The constant coefficient is one and all shifted values used for $j\le N'-s$ lie in the integral interval.
This gives $Y^-_j\in\mathfrak m$ throughout that range, including the empty case.
Since $s\le r'$ and $\mathfrak m\cap\mathbb Z=p\mathbb Z$, every congruence in (17) follows, including indices divisible by $p$.

### Return to rank

For the normalized weights, the first sum of (14) agrees with $S'_j$ when $p\nmid j$ and is invariant under multiplying the index by $p$.
Stripping powers of $p$ transfers divisibility to all its first $L$ values.
The triangle inequality and $\varphi(pl)=(p-1)\varphi(l)$ give $d_0\le D'$.
Thus $L\ge N'/2$ gives $d_0/L\le8x$, and (10) costs at most $4C_2 xN'\log^2(2+8x)/p$ bases.
The ratio $\log(2+8x)/\log(2x)$ is bounded for $x\ge1$, so one absolute choice of $C_3$ gives rank at most $N'/16$.
The final masked difference uses at most $2r'+N'/8\le3N'/16\le L$ bases.
Uniqueness separates the two types again and forces $V'$ to vanish at every positive index prime to $p$, contradicting the global minimum.
Excluding (13) gives (2) since $K=O(x)$ and $\log p=O(\log(2x))$.
For $D=0$ the first $N$ values already force $r>N$ by uniqueness.

### Rational agreement and boundary examples

All constant terms are nonzero and $PB/A$ belongs to $1+z^{N+1}\mathbb Q[[z]]$.
The operator $z\,d/dz$ preserves the truncation ideal and a root $y$ contributes $z/(y-z)$ to the negative logarithmic derivative with that operator.
Thus $\sum_y w_y y^{-j}=0$ through $N$.
Cyclotomic irreducibility makes the signed weights constant on each primitive class, which inversion permutes.
Moving these terms gives exactly $a_m=-w_\zeta$.
The remaining inverse roots are distinct nonzero algebraic bases after collection, so (2) gives (3) whenever any such weight survives.

If they all vanish, coprimality excludes every nontorsion root of $B$ and fixes the multiplicities in $A$ to those of $Q$.
The products $QA_0$ and $B_0$ are primitive over $\mathbb Z$, so rational scalars $\alpha,\beta$ multiplying them in $A,B$ are integers by clearing denominators.
The cyclotomic constant terms are units by the factorization of $z^m-1$.
Cancelling $Q(0)\ne0$ gives $|\alpha|=|c|\,|\beta|$, and joint content one gives $|\beta|=1$.
This proves (4) with $m(A)=\log|c|+m(Q)=m(P)$, including empty products and constant inputs.

For (5) take $c_\delta\le1$ so $D\le2d$.
With $X=1+2/\delta$ the nonempty alternative would have at least $\delta d\exp(-CX\log(2X))$ distinct roots.
The left side of (5) bounds their number even for repeated roots, so half this coefficient of $d$ suffices for $c_\delta$.
For primitive cyclotomic input both measures then vanish.
In the example $PB-A=2z^{2s}$, and the simple roots of $A$ and $B$ form disjoint sets of size $s$ with moduli $3^{-1/s}$ and $2^{-1/s}$.
The signed inverse powers give $s(3^{j/s}-2^{j/s})$ on multiples of $s$ and zero otherwise, matching $S_j$ through $2s-1$.
Here $D=s$ and $r=2s$, establishing sharpness in order of growth.

### Sources and limits

I checked the cited local source records at their stated inspection depth.
BGH21 v5, pages 2–4, supplies the prime ideal convention and residue characteristic.
Bel17, pages 3 and 6–7, supplies factorization and integrality with irreducibility accepted at statement level.
Hun74, Lemma III.6.11, applies to nonzero polynomials over the unique factorization domain $\mathbb Z$.
Den09 v1, Section 1, gives the natural logarithmic root formula with leading coefficient, multiplicities and unit circle zeros.
The separate normalized height issue has no bearing on this formula.
I found no missing mathematical premise at these interfaces and did not recheck original source proofs.
The binomial proof in v32 and the elementary reciprocal product calculation in v34 supply the needed prime estimates directly.
I recognize the reciprocal product bound as the upper estimate associated with Mertens' product theorem.
A separate source locator for this attribution remains to be checked by the main agent, with no mathematical reliance on the stronger theorem.

The example establishes no optimal constant.
The argument uses integral weights in the orbit and reduction steps and leaves arbitrary complex weights open.
An irreducible nontorsion input of degree $d$ already contributes $d$ distinct roots of $Q$, so (5) supplies no approximation for such an input.
This finding concerns the intermediate Claim alone.

### Confirmation of the clarified version

At 2026-12-31T03:30 UTC I verified the full working SHA-256 `E2DA628243F9E20D755528ECC7645C773C67677B344AF83AF63011DE4F592BD3` for C1004 v34.
Reversing only the two supplied replacements in memory reproduced the original SHA-256 `297DC9A72324C14463863A9CFC1337B35A170B67F7B3B8CE165D079218B73A80`.
The revised wording correctly separates nonvanishing among the first $r$ terms from the minimum valuation over all positive indices with nonzero values.
A later minimizing index still gives the required nonzero term of $V'$ at an index prime to $p$.

I checked the [Ford comparison](../literature/For23/readme.md#primes) against §1.7.1 on pages 5–6 of the retained For23 PDF, including the rendered display on page 6.
Putting $x^2$ in place of Ford's argument changes the prime cutoff to $x$ and gives $\prod_{q\le x}(1-1/q)\sim e^{-\gamma}/\log x$ after division by $x^2$ since $\log(x^2)=2\log x$.
Taking the reciprocal square gives the required $O(\log^2(2+A_*))$ at $x=4A_*+1$, with bounded arguments covered by increasing the constant.
This resolves the attribution question above.
Ford provides a comparison only, and the direct proof of the bound remains unchanged.
My independent finding extends to the clarified version at the same scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rank and rational conclusions](../../claims/Yin_C_G1004_v34.md#statement) | I checked the quantifiers, signs, uniform constant and all alternatives in (1) through (5). |
| [Finding](#finding) | [Divisibility functions](../../claims/Yin_C_G1004_v34.md#spaces) | I checked the slice expansion and the induction for minimum support. |
| [Finding](#finding) | [Integral lift](../../claims/Yin_C_G1004_v34.md#lift) | I checked the loss on each path and the bound on all replicated coefficients. |
| [Finding](#finding) | [Periodic representation](../../claims/Yin_C_G1004_v34.md#visible) | I checked inversion, the observation cutoff, the centered lift and the grid example. |
| [Finding](#finding) | [Prime and normalization](../../claims/Yin_C_G1004_v34.md#prime) | I checked the prime interval, the global minimum, rotation orbits, (14) and the floors in (15). |
| [Finding](#finding) | [Single layer and reduction](../../claims/Yin_C_G1004_v34.md#divisibility) | I checked the weighted count, masked identity, class induction, Frobenius and negative valuations through (17). |
| [Finding](#finding) | [Rank contradiction](../../claims/Yin_C_G1004_v34.md#conclusion) | I checked the complete initial congruence interval, both frequency counts and the absolute exponent. |
| [Finding](#finding) | [Polynomial application](../../claims/Yin_C_G1004_v34.md#rational) | I checked the signed logarithmic derivatives, primitive factors, contents and measure including scalars. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G1004_v34.md#limits) | I checked sharpness in order and the restrictions on weights and irreducible inputs. |
| [Finding](#finding) | [Context of the lift](../../claims/Yin_C_G1004_v34.md#origin) | I distinguished the earlier prime method from the new argument proved here. |
| [Finding](#finding) | [C1004 v22 power sums](../../claims/Yin_C_G1004_v22.md#sums) | I checked the divisor identity, multiplicativity and invariance under coprime powering. |
| [Finding](#finding) | [C1004 v22 signed sums](../../claims/Yin_C_G1004_v22.md#prefix) | I checked the truncation calculation underlying v31 at precision $N+1$. |
| [Finding](#finding) | [C1004 v31 minimum support](../../claims/Yin_C_G1004_v31.md#support) | I checked the additive group estimate (8) for the permitted divisor periods. |
| [Finding](#finding) | [C1004 v31 uniqueness](../../claims/Yin_C_G1004_v31.md#rank) | I checked the consecutive Vandermonde determinant and the Fourier description of gcd classes. |
| [Finding](#finding) | [C1004 v31 rational identity](../../claims/Yin_C_G1004_v31.md#integral) | I checked the sign and range of (11) and the use of inversion on a whole primitive class. |
| [Finding](#finding) | [C1004 v31 period example](../../claims/Yin_C_G1004_v31.md#limits) | I checked the polynomial identity and the two disjoint sets of roots. |
| [Finding](#finding) | [C1004 v32 prime layers](../../claims/Yin_C_G1004_v32.md#statement) | I checked the earlier layer criterion as context for the signed calculation. |
| [Finding](#finding) | [C1004 v32 prime bounds](../../claims/Yin_C_G1004_v32.md#growth) | I checked both binomial estimates giving a prime in a fixed ratio interval. |
| [Finding](#finding) | [C1004 v32 adjacent valuations](../../claims/Yin_C_G1004_v32.md#layers) | I checked the two indicator changes and the extension after multiplication by the periodic factor. |
| [Finding](#finding) | [C1004 v32 torsion classes](../../claims/Yin_C_G1004_v32.md#orbits) | I checked acyclicity and projection under rotation, including cancellations under powering. |
| [Finding](#finding) | [C345 v140 divisor identity](../../claims/Yin_C_G0345_v140.md#divisors) | I checked the inclusion and exclusion formula underlying v22 and v32. |
| [Finding](#finding) | [BGH21 U001 valuation](../literature/BGH21/Yin_U001.md#normalization) | I checked the ideal valuation, residue characteristic and possible ramification at the chosen prime. |
| [Finding](#finding) | [Bel17 U001 cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the factorization, integrality and irreducibility statements for every order. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma over the integers for the scalar comparison. |
| [Finding](#finding) | [Den09 U001 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the total natural logarithmic measure with multiplicities and leading coefficient. |
