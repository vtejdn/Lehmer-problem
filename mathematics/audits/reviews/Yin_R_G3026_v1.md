---
author: Yin
---

# Bounded rank multipliers and interpolation at coprime indices

## Finding

I found no mathematical gap in the two rank obstructions, the sufficient interpolation condition or the kernel example in C1009 v2.
I performed this initial independent review for Sheng Yin at 2026-12-31T03:20 UTC as a separate agent with no role in developing the proof.
I checked the entire working file at SHA-256 `278A99A2CBC8F23BAFCF2051D83F69F0D6086E183C627324F66237CBD1566DD2`, including its scope restrictions.
The delegation supplied project context and adoption identifiers.
I formed my findings from the candidate and the cited mathematical passages before consulting the pertinent dependency decisions and the cited passage of R3009.
I used no development dialogue, author defense or prior assessment of this candidate.

### Agreement and the multiplier

Since $j_L$ is a unit modulo each order of $Y$, powering by $j_L$ permutes each primitive class, and $j_0\le j$ keeps the required sample in range.
The primitive classes are disjoint, so their sizes add in the full rank.
The periodic restriction for a fixed $h$ has period $hL$ and the chosen $h$-th roots give the desired powers on $h\mid j$.
Off all the excluded prime power progressions, $h=j_L$ is the unique eligible divisor of $J$, which verifies the extension and the cost $sL\sum_{h\mid J}h$.

Each subset in the expansion of $H$ has a different product order by coprimality.
At the assumed coprime witness, multiplication by $H$ preserves a nonzero value of the nontorsion part of $G$, and all terms of $HY$ are torsion.
Thus $H(Y-G)$ is nonzero even if the witness is beyond $K$.
Its $K$ consecutive zeros force $K<2^k(r+s)$ because the initial powers of distinct nonzero bases scale the Vandermonde columns by nonzero factors.
Taking $W=H$ and $B_j=2^jH_j$ gives (3) at every index with both ranks exactly $2^k$.

For $h$ supported on the primes of $L$, the first $d+t$ samples on $h(a+Ln)$ end at most at $hL(d+t)$.
Equality of a base from each list would give $|\gamma_l/\beta_i|^{hL}=2^L$.
Each pair excludes at most one $h$, and for every nonexceptional $h$ in range uniqueness forces both collected sums to vanish separately on each progression.
This also covers $t=0$ and collisions within either list.
For fixed $p\mid L$ and exceptional $h=p^e i_L$, the possible $e=v_p(h)-v_p(i)$ with $1\le i\le d$ occupy at most $1+\lfloor\log_2 D\rfloor$ integers.
Hence (8) leaves a positive $e_p\le e_*$ for which all $p^{e_p}i_L$ avoid the exceptions and are at most $P^{e_*}D$.
The resulting first $d$ zeros suffice for the entire subsequence $W_{p^{e_p}i}$.
Only the number of exceptions enters the threshold, so the bases and the successful exponents may vary with $K$.

In each $\mathcal U_Q$ coset, collecting equal $p^{e_p}$-th powers gives exactly the zero sums along the $p$ coordinate.
A line through a nonzero entry forces two nonempty slices, each retaining the other line conditions.
Induction from a single entry gives at least $2^k$ entries, all in distinct $\Gamma$ cosets since $\Gamma\cap\mathcal U_Q=\{1\}$.
For $L=1$ the empty product and the single entry give the same conclusions.
Products with the spectrum of $Y$ stay in their respective $\Gamma$ cosets.

### The interpolation family and cancellation

Summing the complete classes for $m\mid d$ counts all $d$-th roots and gives $d\,\mathbf1_{d\mid j}$.
For $j\le K$ every divisor of $j_0$ occurs, so the inner Möbius sum in (10) retains exactly $e=j_0$.
The leading $2^d$ exceeds the sum of all smaller powers starting at exponent one, including the empty sum for $d=1$.
Thus every admissible order through $K$ has positive weight, and (11) gives $r\le K^2$.

The reciprocal weights of the integers supported on primes at most $A$ have total $Z$ and logarithmic first moment at most $ZF(A)$ by summing the nonnegative prime valuations.
At least $Z/2$ lies below or at $\exp(2F(A))$, where the harmonic sum is at most $1+2F(A)$.
This proves (12).
Only the additional primes of $L$ enter the factor $9/10$, even when $R$ has repeated prime factors.
For $K\ge4R$ there are at least $K/(4R)$ complete blocks, giving $3K/(80F(A))$ eligible orders above $K/2$.
The sum of their reciprocal prime divisor sums is at most $K/A$, so discarding at most $2K/A$ ensures $\varphi(m)\ge m/2$.

For a competing frequency with ratio order $v>1$, let $n\le K$ be the competing root order and $g=(m,v)$.
The common power preceding (13) has order dividing $g$, so $m/g$ and $v/g$ both divide $n$ and are coprime.
Thus $n\ge mv/g^2$.
For $v\le A$ one has $g=1$ and $mv>K$.
For $v>A$ one needs $g>\sqrt{v/2}$, so counting all multiples of such divisors of $v$ loses at most $K\sqrt{2/v}\,\tau(v)$ orders.
The prime power bound in (14) costs a fixed product of finite suprema for primes below $16$, giving a uniform $C_1KA^{-1/4}$ even for unbounded moving $v$.

With $A=A_0u^8$, the union over competitors costs at most $C_1KA^{-1/8}$ and (15) supplies the block length for every $u\le D$.
The choice of $A_0$ is absolute since $F(A)A^{-1/8}$ tends to zero.
At least $3K/(160F(A))$ orders remain, each contributing more than $K/4$ distinct products for the chosen frequency.
The exclusions test every competing order through $K$, so products retained for different frequencies cannot overlap even when their retained lists differ.
Each has one representation with nonzero coefficient.
The factor $u$ from summation absorbs $F(A_0u^8)\le(17+\log A_0)^2u$, yielding the stated absolute $cK^2$ per coset.
Applying the count with $u=1$ and no competitors gives $r\ge cK^2$ independently of (3).
Summing over at least $2^k$ cosets and allowing $B$ to cancel at most $T$ frequencies proves (6).

### Shifts, the kernel and the limits

The monic annihilator of degree $Ls$ uses only shifts divisible by $L$, even if some $\beta^L$ coincide.
For $K>Ls$ each row indexed by $1\le j\le K-Ls$ with $(j,L)=1$ uses only observed values.
When the proposed rank hypothesis applies there, all $a_{\operatorname{ord}(\lambda)}f(\lambda)$ vanish, so $r\le Ls$ by the degree bound.
The binomial estimate then gives $K<2^k(L+1)s$.
In the remaining cases $K\le Ls$ or $K<C(2-\eta)^k r+Ls$, so $C_L=2^k(L+1)$ works with strict inequality since $s\ge1$.
This includes empty $\Lambda$.

The simultaneous congruences give $1\le a\le L<M$, so precisely $a+iM$ for $0\le i<k$ represent that residue in the interval.
Each is missing, and the geometric sum with coefficients $\lambda^{-a}/M$ gives a nonzero kernel vector on the allowed columns since $(M,L)=1$.
This obstruction at $N=kM$ allows variation within a primitive class and leaves the proposed exponential threshold undecided.

For any proposed $C,\eta$, choosing $k$ first and then $k$ primes above $10k$ gives admissible $L$ and $c2^k>C(2-\eta)^k$.
With $L,D,T,C_L$ now fixed, the excess times $r$ eventually exceeds $T+C_L$ for the family with $s=1$.
This rules out the proposed uniform rank bound for conversions by (3) on every input.
Since $K/r\le1/(cK)$ here, the small $r/K$ regime and (2) remain open.
This finding concerns the intermediate claim only.

### Source scope

I checked the primitive class and Vandermonde calculations directly and confirmed the matching scope in R3009.
The divisor identity also follows by inclusion and exclusion in the cited C345 passage.
The squarefree decomposition and the earlier translation mask provide context only.
I found no additional substantive external theorem or literature audit invoked by this proof.

### Byte-level confirmation

At 2026-12-31T03:23 UTC I verified that C1009 v2 with a final LF has SHA-256 `10287123C809330E6EE47D6F5D0CB0C72775C874062F673B411F4DBD43DC3B62`.
Replacing only that final LF with CRLF in memory reproduced the original SHA-256 `278A99A2CBC8F23BAFCF2051D83F69F0D6086E183C627324F66237CBD1566DD2`.
The finding covers both byte sequences with all scope limits unchanged.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1009_v2.md#origin) | I checked how the two earlier constructions motivate the question. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1009_v2.md#statement) | I checked the quantifiers, full ranks, survival condition, two bounds and conditional interpolation assertion. |
| [Finding](#finding) | [Extension](../../claims/Yin_C_G1009_v2.md#extension) | I checked the equivalence, the strict length bound, sharp multiplier and higher prime powers. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G1009_v2.md#powers) | I checked separation, the exceptional count and uniform subsequence vanishing. |
| [Finding](#finding) | [Classes](../../claims/Yin_C_G1009_v2.md#classes) | I checked the slice induction and separation under multiplication. |
| [Finding](#finding) | [Family](../../claims/Yin_C_G1009_v2.md#example) | I checked inversion, positive weights and the exact spectrum. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G1009_v2.md#density) | I checked the harmonic bound, interval count and totient exclusions. |
| [Finding](#finding) | [Collisions](../../claims/Yin_C_G1009_v2.md#collisions) | I checked all competing orders, uniform constants, disjoint counting and subtraction of the second sum. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1009_v2.md#interpolation) | I checked the shift range, degree argument and strict bound in every case. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G1009_v2.md#boundary) | I checked the missing residue, the complete column family and the Fourier coefficients. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1009_v2.md#limits) | I checked the order of choices and the scope of both obstructions. |
| [Finding](#finding) | [C1004 v22 formulas](../../claims/Yin_C_G1004_v22.md#sums) | I checked coprime powering, uniqueness for nonzero bases and periodic restriction. |
| [Finding](#finding) | [C1004 v22 observations](../../claims/Yin_C_G1004_v22.md#patterns) | I checked the coprime observation model in (13) and (14) as context. |
| [Finding](#finding) | [C1004 v31 translations](../../claims/Yin_C_G1004_v31.md#translations) | I checked the product of binomials as the cited precedent. |
| [Finding](#finding) | [C345 v140 divisor formula](../../claims/Yin_C_G0345_v140.md#divisors) | I checked the inclusion and exclusion identity cited in C1004 v22. |
| [Finding](#finding) | [R3009 on finite agreement](Yin_R_G3009_v1.md#finite-agreement-and-the-two-primes) | I confirmed the cited review coverage of powering, periodic restriction and uniqueness. |
