---
author: Yin
---

# Simultaneous denominator bounds for divided power sums in C1006 v9

## Finding

At 2026-12-31T01:39 UTC I found **no mathematical gap** in the entire working [C1006 v9](../../claims/Yin_C_G1006_v9.md#statement), including (1) through (10) and the stated limits.
The SHA-256 of the full file was `F28866F30ACE44EDDE012FF0167A034AD2E3A1C40D94D9E98B18FFE4B8BB965C`.
I worked for Sheng Yin as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
The assignment identified earlier adoptions and requested checks of specific interfaces.
I formed my initial findings from v9 and the relevant mathematical texts with assessment histories excluded.
I then compared the fixed input decisions, the relevant portions of R1890, R2835, R2983 and R2992, and the recorded source inspections.
I used established inputs at the scopes below without reauditing the entire upstream chain or the original publications.
This finding covers an intermediate argument and gives no Task verdict.

### Records and comparator height

For each degree bound, expanding the root product bounds all integer coefficients when $m(P)\le\log 2$, so $\mu\to0^+$ forces $d\to\infty$.
On a strict record below that threshold, deleting a zero root or selecting a proper factor of positive measure would give a forbidden competitor of lower degree.
The end coefficients are units, and the strict reciprocity threshold in C933 v35 applies eventually.
The inverse pairs have no fixed points, giving $P(0)=1$.
If $E=\mathbb Q(\alpha^n)$ were a proper subfield of $K=\mathbb Q(\alpha)$, all extensions of any one embedding of $E$ would give the same modulus on $\alpha$.
For $\gamma=\mathrm N_{K/E}\alpha$, summing the positive logarithms over each fiber therefore gives $m(P)=[E:\mathbb Q(\gamma)]m(\gamma)$, contradicting strict decrease even at equality.

The determinant in C993 v2 uses the same $d$ columns in length $2d$, and $G$ is its logarithm divided by $d$ minus $2\mu$.
For $B=1$ the inverse root list is empty and the height is zero.
For $0<\deg B<d$ irreducibility excludes common roots, and at degree $d$ divisibility would force $B=P$ by the constant terms.
In every case the reduced degree in C993 v2 is $d$ and $2d\ge d+\deg B$, including equality.
The resultant is a nonzero integer, equal to one for $B=1$.
The coefficient maximum at each finite place equals one, and the only archimedean cost over $\mathbb Q$ is the total $m(B)$, including any nonunit leading coefficient.
At $N=r$ agreement through degree $r-1$ makes the lower Taylor energy zero, including the empty sum at $r=1$.
Thus $rG/d\ll 1+\mu+m(B)$ and $G\gg\mu^{-1/3}$ yield (5) uniformly up to $m(B)=1$.

The normalization at zero gives $nc_n$ as the difference of the power sums of the inverse roots with multiplicities and $a=-[z^r](P-B)\ne0$.
Expanding $W=\theta(P-B)B-(P-B)\theta B$ gives the leading term $-ra z^r$.
Jensen on $z^{-r}W$ gives $\log(r|a|)\le m(W)$, with integrable logarithms even at boundary zeros or poles in the factorization $W=PBT$.
The quotient $P/B$ has degree at most $d$ and at most $2d$ finite zeros and poles counted with multiplicity.
In C1007 v1 the bounded fraction $J/(u+J)$ permits passage to the boundary, and for $u>4d$ one of four signed groups must exceed $u/8$ in modulus if $|T|>u$.
The resulting tail at $u=d e^s$ is $O(e^{-s})$ for $s\ge0$, using the probability bound for small $s$.
Integration gives $m(W)\le\mu+m(B)+\log d+O(1)$ and hence $|a|\ll d/r$.

### Prime block and index

Successive division in $1+z\mathbb Z[[z]]$ preserves integrality even for negative Euler exponents.
The negative logarithm contributes $a_{n/q}/q$ for each $q\mid n$, with first nonzero exponent $a_r=a$.
For $d+1\le n\le d+3h-1<2d$ every contributing denominator satisfies $q\le n/r<2t$, proving integrality after multiplication by $D$ for $H$ and by $L$ for $A$.
Since $p>t$, a contributing $q$ divisible by $p$ must equal $p$, even if $p^2\mid n$ or $p\mid r$.
Also $pR$ vanishes modulo $p$ since $p\nmid b$.
This proves (7) for any clearing denominator $b$.

The open lower and closed upper endpoints give $1\le pr-d-h\le h$.
The last selected row is at most $2h-1$, also for $h=1$.
At index $pr+1-h+s+j$ the residue vanishes for $s+j<h-1$ and equals $a$ for $s+j=h-1$.
Column reversal gives a lower triangular block with determinant $a^h$ modulo $p$, so the original determinant has the stated reversal sign.
A single such minor of $pA$ gives full rank of $A$ over every characteristic zero field.

Reducing $(pA)x$ forces $x$ into $p\mathbb Z_{(p)}^h$ when $Ax$ is integral there, and writing $x=py$ proves the converse.
The same $x$ works for all primes despite the changing row sets.
The inclusions in (3) give both index divisibilities, and $p\le 2t<2p\le p^2$ with $p\nmid b$ gives $v_p(L)=1$.
Thus the selected valuations of the index equal $h$ exactly.
The full index is the image size of $LA$ modulo $L$ because the kernel is $\Lambda_R/L\mathbb Z^h$.
Other primes may contribute.
An empty block gives $M_b=1$ and supplies no rank test.

Ked07 with modulus one and exponent two gives endpoint errors $O(t/\log^2 t)$, and deleting higher powers costs $O(\sqrt t\log t)$.
The interval length is $h/r$ and excluded primes cost at most $\log|a|+\log b=o(t)$ when $\log b=o(t)$.
This gives $\log M_b\sim t/3$, and $\log D=\psi(2t)\sim2t$ gives $\log L\sim2t$ since $D\le L\le Db$.
Both $b\Lambda_0\subseteq\Lambda_R$ and $b\Lambda_R\subseteq\Lambda_0$ follow by adding or subtracting $bRx$.
Each scaled lattice gains a factor $b^h$ in its index, proving the bound $\log b$ on the change after logarithmic normalization by $h$.
The identity $M_b=M_1/\gcd(M_1,b)$ forces $M_1\mid b$ for rank loss.
Taking $R=H$ with $b=D$ verifies the asserted order of magnitude for a denominator allowing rank zero.

### Multipliers and the real approximation

Subtracting $h-1-j$ from $d+h+i$ gives $d+1+i+j$, so (8) tests precisely $d+h$ through $d+3h-1$ with $x$ integral.
Every corrected entry lies in $L^{-1}\mathbb Z$, whose nonintegral points have distance at least $1/L$ from the integers.
This proves both directions of the strict test (9).
For a nonzero solution, divisibility of every coefficient gives $m(U_x)=\log M_b+m(V)\ge\log M_b$, including constant polynomials and zero roots.
The vector $L e_{h-1}$ gives the constant $L$.
For $m(U_x)\le\log L$ expansion of the root product bounds every coefficient by $2^{h-1}L$, so the minimum is attained and is of order $t$ under (4).

The cyclotomic product has $m(P)=0$, $r=1$, $a=-1$ and $t=d$.
Only $d+1$ contributes from $-\log(1-z^{d+1})$ in the observed interval, giving $H=E_{00}-C$ with $C_{ij}=1/(d+1+i+j)$.
For $R=E_{00}$ the separated geometric sum has rank at most $k$ and the absolute remainder is $(j/(d+1+i))^k C_{ij}$.
The ratio is below $1/3$, with the zeroth power one even at $j=0$.
Summing squares over $2h^2$ entries gives the operator bound in (10).
The kernel of $V^{(k)}$ has dimension at least $h-k$ and meets the span of the first $k+1$ right singular vectors nontrivially, proving the singular value bound through $k=h-1$.

Here (3) holds for all rational corrections and (4) holds whenever $\log b=o(d)$.
The decay in (10) concerns the specified correction.
For example, take the integral isometry $Jx=(x,0)$ from $\mathbb R^h$ into $\mathbb R^{2h}$.
The integral correction $R=E_{00}-J$ gives $A=J-C$ and $\sigma_h(A)\ge1-\sqrt 2 h/(d+1)>0$ uniformly by the same norm estimate at $k=0$.
Thus even corrections preserving the lattice can change the real decay.
Multiplication of $c_n$ by $n$ clears its denominator by (6).
For $R=0$ and $b=1$ the threshold is exactly $1/D$, and a nonzero multiplier of measure $o(t)$ meeting the strict test on a shrinking subsequence would contradict the lower bound.
The example has measure zero and supplies no construction of this multiplier on shrinking records.

### Source scope

I found the recorded source evidence adequate for these uses.
Den09 supplies the root formula with the leading coefficient, and its disputed identification with normalized height plays no role.
Hay59 supplies the centered log modulus formula (1.2), which avoids the electronic display issue in Theorem 1.
I used Ked07 at the inspected statement level with the prime power weights of Vau77.
The lecture omits the full proof, and the argument needs no effective threshold.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1006 v9 context](../../claims/Yin_C_G1006_v9.md#origin) | I checked the passage from one prime multiple to a common vector across the columns. |
| [Finding](#finding) | [C1006 v9 statement](../../claims/Yin_C_G1006_v9.md#statement) | I checked (1) through (4), the finite and asymptotic quantifiers and the denominator allowed for each correction. |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G1006_v9.md#first) | I checked (5), the full comparator range, the initial sign and the integrated estimate. |
| [Finding](#finding) | [Prime minor](../../claims/Yin_C_G1006_v9.md#minor) | I checked (6) and (7), the row endpoints and the reversed determinant. |
| [Finding](#finding) | [Index](../../claims/Yin_C_G1006_v9.md#index) | I checked the local equivalence, exact valuations, full image size, prime asymptotics and rank loss. |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G1006_v9.md#multipliers) | I checked (8) and (9), the strict distance threshold and both bounds on the attained minimum. |
| [Finding](#finding) | [Cauchy matrix](../../claims/Yin_C_G1006_v9.md#cauchy) | I checked the one exceptional entry, the geometric remainder and every singular value bound in (10). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1006_v9.md#limits) | I checked the role of division by the index and the missing small multiplier on records. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and unrestricted objective solely to delimit this intermediate result. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the use of (9), eventual reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C993 v2](../../claims/Yin_C_G0993_v2.md#statement) | I matched (1) and (3) with the Gram determinant, coefficient field and first disagreement in v9. |
| [Finding](#finding) | [C993 v2 finite places](../../claims/Yin_C_G0993_v2.md#resultant) | I checked common division and the resultant for integral comparators including the constant one. |
| [Finding](#finding) | [C993 v2 transfer](../../claims/Yin_C_G0993_v2.md#transfer) | I checked the degree allowance and zero lower Taylor energy at the first discrepancy. |
| [Finding](#finding) | [C1006 v3 comparison](../../claims/Yin_C_G1006_v3.md#comparison) | I checked which restrictions on degree and measure require the new application of C993 v2. |
| [Finding](#finding) | [C1006 v3 primes](../../claims/Yin_C_G1006_v3.md#primes) | I checked the Euler exponents and the conversion from power sums to divided coefficients. |
| [Finding](#finding) | [C1007 v1 normalization](../../claims/Yin_C_G1007_v1.md#statement) | I matched the positive logarithm and probability arclength. |
| [Finding](#finding) | [C1007 v1 derivative](../../claims/Yin_C_G1007_v1.md#derivative) | I checked (2), its boundary argument and the integrated bound with degree parameter d. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I used the one-variable formula in arXiv v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the height issue on page 1 does not affect the total measure. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the recorded circle zero and center value conventions from the TIFR electronic edition, Part I, Section 1.2, (1.2), pages 1–4. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I used the inspected Spring 2007 Theorem 4 on page 3 for the weighted count at modulus one. |
| [Finding](#finding) | [Vau77](../literature/Vau77/Yin_U001.md#prime-exponential-sum) | I used only the von Mangoldt convention recorded with Theorem 1 on printed page 136. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the coverage of the record reduction in C933 v35. |
| [Finding](#finding) | [R2835](Yin_R_G2835_v1.md#finding) | I checked the coverage of (1) and (3) in C993 v2 including constant comparisons. |
| [Finding](#finding) | [R2983](Yin_R_G2983_v1.md#finding) | I compared the review of the signed groups and tail integration in C1007 v1. |
| [Finding](#finding) | [R2992](Yin_R_G2992_v1.md#finding) | I compared the first coefficient and Euler expansion checks at their original scope in C1006 v3. |
