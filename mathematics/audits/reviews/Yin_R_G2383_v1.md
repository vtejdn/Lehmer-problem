---
author: Yin
---

# Independent review of the excess over the local differents

## Finding

I found no mathematical gap in [C901 v626](../../claims/Yin_C_G0901_v626.md#statement) under its stated hypotheses.
The bound (1) is uniform with constants depending only on $A$.
The repeated-prime conclusions concern the maximum at each embedding, and the example disproves (2) under the maximum budget alone for unbounded list lengths.

I performed this initial independent review for Sheng Yin at `2026-12-27T20:59` UTC as an isolated AI reviewer in a fresh context with no role in proof development.
I checked the entire working file `mathematics/claims/Yin_C_G0901_v626.md` with SHA-256 `1ACC8E52A86C25ED97D7162A0D6417BC66AA18E534FB53ACECEE26B6A704B80D`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories and earlier findings withheld.
I then checked the input decisions, the cited source records, the coverage of R2361 and R2376 and the comparison passage in C83 v1 that follows its assessment history.
I used no development dialogue or author defense.

### Real depths

For an integer $s$ between one and $k$, the unit $x^{p^{m-s}}$ meets v618 (1) at level $s$ with zero error.
Its first $s$ terms are precisely those indexed by $1\le a\le s$ in $T$.
At two the loss is $2+3$ and rounding down costs less than one, giving the constant six in (4).
The case $s=0$ follows from nonnegativity.
For odd $p$ and $k>0$, write $k=M-1+b$ with $0<b\le1$.
At $b\le1/(p-1)$ the level $M-1$ costs at most $3/(p-1)$, including equality at the threshold.

Above that threshold, the iteration in v618 gains at least $\min(b,(p-1)b-1)>0$ on differences at every extraction.
The successive depths end at $b$, and $\xi=X^p/y$ satisfies $\xi^{p^{M-1}}=1$.
For order $p^j$ with $j\ge1$, the shifted cyclotomic polynomial $g$ in v618 has degree at least two and derivative valuation $j-1/(p-1)$ at $\xi-1$.
The constant coefficient of its argument $P$ lies in the maximal ideal of the unramified base, so $v(g(P(0)))=1$.
Division of $g(P)$ by the uniformizer polynomial therefore gives a quotient that is a unit at $\pi$, justifying the exact derivative identity in v618 (4).

The derivative of $U^p-1-V$ has valuation at least $b-1/e$ since $b\le1$ and the representative of $\xi(y-1)$ loses at most $1/e$ under differentiation.
The strict inequality $v(P'(\pi))<\partial_F$ forces equality of the two derivative valuations by their congruence modulo $f'(\pi)$.
This checks the extension to $1-b\ge1/2$ without invoking v618 (5) outside its range.
Using $1/e\le1/(p-1)$ gives $\partial_F\ge j+b-2/(p-1)$.
The first $M-1-j$ terms each contribute one after killing $\xi$ and powering $y$ at least once, which suffices even for $j=M-1$.
For $j=0$ the residue of $X$ is one, so the term at $a=M$ and the different give at least $1/e+1-1/e=1$.
This suffices at $M=1$, and at $M\ge2$ the other indicated terms add at least $b+M-2$.
Exact equality of a power with one causes no problem after truncation.

### The compositum and the coset

I divided the logarithmic valuations of C345 v965 by $\log p$ throughout.
Interpolation gives the trace dual of the power basis by reversing columns in the pairing matrix.
Inclusion of the order in the full integers gives the upper bound on the different in (2) of that Claim, with equality for an integral basis.
Testing the relative trace against all integral base multiples gives the tower identity (3) there.

For $V=FE_0$, multiplication selects a field factor of the tensor product, so the unramified base change gives $e(V)=e(F)$ even for intersecting fields.
The trace proof in v623 reconstructs an element of the dual of the compositum by summing relative traces against the dual basis of the second field.
The embedding matrix identity singles out the embedding fixing both fields, which is the identity.
This gives $\partial_V\le\partial_F+\partial_{E_0}$, and the tower gives the reverse inequality with $\partial_{E_0}=0$ by the unimodular residue trace pairing.

Over any intermediate field containing $E_0$ the extension up to $E$ is totally ramified.
The powers of $\pi$ in the asserted range have distinct valuation classes modulo the base value group, so an integral sum requires integral coefficients.
The derivative product over the nonidentity elements of $H_V$ and subtraction from the corresponding product valuation for $I$ give the sum over $I\setminus H_V$.
Every term there is finite since $\pi$ generates $E$ over $E_0$.

When the complement of $H_1\cap H_2$ is nonempty, choose the maximizer $\sigma$ outside $H_1$ after relabeling.
Its entire coset $\sigma H_1$ stays outside $H_1$, so maximality prevents a valuation increase when the two summands in $\sigma h\pi-\pi$ have equal valuation.
This proves the minimum identity also for $h=1$ with $\ell(1)=+\infty$.
On $H_1\setminus H_2$ the minimum equals $\ell(h)$.
Applying $\sigma$ to the factors of $f(\sigma^{-1}\pi)$ verifies (6) with no normality assumption on $H_1$.
An empty complement gives three unramified fields.

The constant term $\pi_1$ has valuation $1/e_1$ and generates the integers of $V_1$ over the unramified base.
Thus $\sigma^{-1}$ moves $\pi_1$ and all coefficient differences are divisible by $\pi_1-\sigma^{-1}\pi_1$.
At $\sigma^{-1}\pi$ every positive degree term has strictly larger valuation than the constant term.
In the expansion of $g(\pi_1(1+Z))$ the nonzero summands of $b_1$ have distinct valuations modulo one, including the leading index $e_1$.
The binomial identity gives $v(b_r)\ge v(b_1)-v_p(r)$, so $v(Z)>1/(p-1)$ makes the linear term uniquely minimal for $Z\ne0$.
This proves the first bound of (5).
For a tame index the Eisenstein derivative gives $\partial_{F_i}+1/e_i=1$, covered by the lower bound at $e_*$.
For a wild index $1/e_i\le1/p$, proving the second bound with the stated total loss $2/(p-1)$.

### Pairs and the weighted integral

A common multiple $q$ of all torsion quotient orders is allowed by the hypothesis for every positive power.
A single fiber of restriction to $\mathbb Q(\beta^q)$ has size at most $d/D$, so the omitted ordered pairs including the diagonal have proportion at most $1/D$.
For the remaining pairs the first level $p^{a_0}>Y$, when present, depends only on the prime and its data.
The binomial inequality $r_{a-1}-r_a\ge\min(1,r_a)$ bounds the full tail by $2r_{a_0}$, including a one-term tail.
The product over all nontorsion pairs includes whole Galois orbits and is a nonzero rational integer since the quotients are units.
Its valuation uses one embedding of the splitting field at $p$.
The complex estimate extends both nonnegative sums to all $d^2$ pairs, giving $\log 2+2b_p h(\beta)$ after division by $d^2$ because the unit norm balances the two height averages.

For a quantitative check take $L\ge16$ and $Y=L/\sqrt{\log L}$.
If $s\ge\sqrt L$, then $\log(s!)\ge(s/8)\log L$, and otherwise $s\le L/\log L$.
Thus $s\le(1+8A)L/\log L$.
Each prime power in $(N,2N]$ contributes one to the factorial valuation difference at that level in the central binomial coefficient.
The dyadic sum costs at most $4(\log 2)Y$, and the tails cost at most $s(2\log 2+4AL/Y)$ including the telescoping factor.
In particular $2\mathcal T+8s$ is bounded by $c_A Y$ with $c_A=8\log 2+(1+8A)(4\log 2+8A+8)$.

For a positive overlap, subtraction eliminates the common center before entering the compositum.
The unit $\theta_{ij}^{n_p/p^{m_p}}$ meets (4) at the smaller right endpoint, so (5) leaves $1/e_*+8/(p-1)$ in addition to $T_p(i,j)$.
At each reduced exponent the two residues coincide by injectivity of Frobenius.
Subtracting the same lift in $E_0$ puts the two differences in the respective maximal ideals after unramified base change.
Their difference has valuation at least $1/e_*$, which survives truncation and absorbs the extra $1/e_*$ since $m_p\ge1$.
This proves (9) with arbitrary center degrees.

Assigning each positive depth to one maximizing center counts each interval once, even at ties.
Squaring the normalized counts gives the ordered intersection lengths divided by $d^2$.
Cauchy–Schwarz on the disjoint domains of total weighted length at most $BH$ costs this factor once.
The omitted pairs cost at most $H/D$ inside the parentheses, and $\log p/(p-1)\le1$ accounts for the $8s$ above.
This proves (1), including zero domains, empty center sets and $C=1$.
For fixed $A,B$ the error divided by $L$ tends to zero as $D,L\to\infty$ without a relative growth condition.

A place with index $e$, residue degree $f$ and integer different exponent $t_0$ contributes $ef$ embeddings of weight $t_0/e$ each.
Their sum $ft_0$ is its exponent in the norm of the different by completion of the trace pairing.
This gives (2) with the absolute field discriminant and one factor $1/d$.

### Repeated primes and the two applications

At fixed rank the budget is at most the sum of the primewise maxima.
Taking positive parts before summing the first $R$ rank estimates charges the different only once in the final depth bound.
Under (3) the remaining maximum is bounded prime by prime by the sum of the levels divided by $R+1$.
Its normalized weighted total is at most $AL/(R+1)$.
The upper limit at fixed $R$ followed by $R\to\infty$ is valid uniformly in the finite lists.

For the center one in an arbitrary containing number field, infinite order makes every reduced norm nonzero.
Counting repeated conjugates in the larger field preserves the height average and gives the tail bound $2\log 2+2AL/Y$ per prime.
Together with the small levels and $6s$ this gives $O_A(Y)$ without a power degree bound.
Doubling the exponents in v618 preserves divisibility and costs at most twice the height budget.
Each shortfall $m_p-k_{p,i}$ is bounded by the corresponding congruence error, so their weighted average is $o(L)$ under the hypothesis of v618 (2).

For the quartic, the choices $(u,b)$ on $\mathcal G_a$ and $(v,a)$ on $\mathcal G_b$ give unit coefficients $\lambda_p$, the required divisible exponents and total level weight $G_0\le2L$.
The term with the other coefficient vanishes modulo $p^{m_p}$ at every embedding.
The quadratic roots are units, and their distance has valuation $v_p(c^2-4\lambda_p^2)/2$ since $\lambda_p$ is a unit.
The larger depth before truncation is at least $m_p/2$ and, for distinct roots, at least $m_p-v_p(z_1-z_2)$.
The cap preserves the claimed lower bound even at two, at exact equality with a center and at a double root.

I checked the separate $\mathcal M$ contribution in v623.
The $q_2$ valuation gives $v_p(u+v)\ge k=m_p$, and the $q_1,q_0$ bounds force $v_p(d_1)\ge k-v_p(2)$ and then $v_p(c)\ge k$.
Factoring $a^2-b^2$ gives the sign with loss $2v_p(2)$.
The signed factorization and the nonzero norm of $\beta^{2w}-1$ give averaged error at most $3\log 2+2wh(\beta)=o(L)$.
The level product divides $u+v$, so v618 (2) applies.
Disjointness inside $\mathcal B$ justifies adding $M_0-o(L)$ to the refined contribution on $\mathcal G$.

### The unbounded list

Each allowed order contributes $\varphi(r)$ distinct roots by separability and divisor counting.
Inversion pairs all but one root, giving odd degree and constant term $-1$.
The odd prime-power inequality gives $d\gg p^3$ from the upper half of the interval, and $d\le p^4$ follows by bounding each count by $p^2$.
The extreme coefficients match both congruences, and the intervals of length $4p$ permit every required coefficient class.
The translate is monic with reduction $X^d+2X+2$ modulo four, so Eisenstein at two applies.

The circle bound gives $M(f)\le16pd$.
Division by $z^{d-1}$ gives $\lvert z\rvert\ge a-S\ge4pd$ for any root of modulus at least one.
The product of root moduli forces one such root, and two would exceed the measure bound.
Every embedding over the field of a positive power must therefore fix this root, giving degree $d$ for every power.
Here $h(\beta)=\log M(f)/d=O(L/d)$, so all $p r h(\beta)$ are $O(L)$ with the same constant.

Squarefree reduction makes the full derivative a unit at every local root.
The integral factorization over $\mathbb Q_p$ gives a unit minimal-polynomial derivative, so the derivative bound yields $\partial_{p,i}=0$ and the lower bound $1-1/e$ forces ramification index one.
At each embedding its own residue order $r$ supplies depth one at exponent $pr$.
Thus $\mathcal E=L$ and $\delta_{\{p\}}(K)=0$ with $D=d$, while the sum budget is $\lvert\mathcal R\rvert L$.
The comparison with C83 v1 concerns the use of multiple residue orders at one prime only.

### Source scope and limits

I accept the inputs below at the scopes documented in the cited local source inspections.
I did not reopen the original publications or independently audit their full proofs.
The trace convention comes from Conrad and the base change from the Stacks Project passages inspected on 27 December 2026 in ND26 U002.
The unverified Serre attribution in ND26 U002 and the separate resultant issue in Smy08 play no role.
The mathematical bodies through the last scope lines of v618 and v623 reproduce the respective hashes recorded in R2361 and R2376 when the blank separator before each history is omitted.
Those findings cover their earlier inputs only.

The estimates allow exceptional primes and embeddings and give no corresponding sum over repeated choices with a single different charge.
The quartic application retains the centered hypotheses of v623.
This review concerns only the intermediate Claim and gives no Task verdict on the unrestricted gap in total natural logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C901 v626 context](../../claims/Yin_C_G0901_v626.md#origin) | I separated the earlier problems and review references from the new mathematical argument. |
| [Finding](#finding) | [C901 v626 statement](../../claims/Yin_C_G0901_v626.md#statement) | I checked the quantifiers, normalizations, constants and both budget hypotheses. |
| [Finding](#finding) | [Real depth](../../claims/Yin_C_G0901_v626.md#fraction) | I checked (4) at both thresholds, all torsion orders and all endpoint levels. |
| [Finding](#finding) | [Compositum](../../claims/Yin_C_G0901_v626.md#fields) | I checked base change, the uniformizer basis and the subtraction of the different valuations. |
| [Finding](#finding) | [Extremal coset](../../claims/Yin_C_G0901_v626.md#coset) | I checked maximality in the equality case, (6) and the constant term comparison. |
| [Finding](#finding) | [Conjugate distances](../../claims/Yin_C_G0901_v626.md#distance) | I checked the coefficient valuations and both inequalities of (5). |
| [Finding](#finding) | [Quotient powers](../../claims/Yin_C_G0901_v626.md#ratios) | I checked the torsion count, full Galois products, cutoff and quantitative estimate (7). |
| [Finding](#finding) | [Overlaps](../../claims/Yin_C_G0901_v626.md#overlap) | I checked the cancellation of the center and the absorption of the ramification term in (8) and (9). |
| [Finding](#finding) | [Weighted integral](../../claims/Yin_C_G0901_v626.md#average) | I checked ordered intersections, the factor $BH$, the discarded mass and the discriminant weights. |
| [Finding](#finding) | [Multiple exponents](../../claims/Yin_C_G0901_v626.md#choices) | I checked fixed ranks, the tail under (3) and the order of limits. |
| [Finding](#finding) | [Applications](../../claims/Yin_C_G0901_v626.md#consequences) | I checked the single-unit assertion and the refined quartic estimate, including repeated roots. |
| [Finding](#finding) | [Unbounded lists](../../claims/Yin_C_G0901_v626.md#example) | I checked the construction, height, all power degrees, local fields and violation of (2). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0901_v626.md#limits) | I checked the restrictions on repeated choices, the prime sets and the degree hypothesis. |
| [Finding](#finding) | [C901 v618 statement](../../claims/Yin_C_G0901_v618.md#statement) | I checked (1) at zero error and the hypotheses of (2) with the doubled powers. |
| [Finding](#finding) | [C901 v618 basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the unramified subfield, trace pairing, Eisenstein derivative and integral representatives. |
| [Finding](#finding) | [C901 v618 derivative](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the root valuation and exact identity (4) used for odd primes. |
| [Finding](#finding) | [C901 v618 extraction](../../claims/Yin_C_G0901_v618.md#lifting) | I checked the contraction thresholds, the integer levels and the loss at two. |
| [Finding](#finding) | [C901 v618 summation](../../claims/Yin_C_G0901_v618.md#sum) | I checked prime-power weights, the norm bound and the multiplicities of local embeddings. |
| [Finding](#finding) | [C901 v618 decision](../../claims/Yin_C_G0901_v618.md#decision-reduced-powers-and-differents) | I checked the selected argument, source roles and review scope after the initial findings. |
| [Finding](#finding) | [C901 v623 statement](../../claims/Yin_C_G0901_v623.md#statement) | I checked the centered hypotheses, notation and prime sets for the quartic application. |
| [Finding](#finding) | [C901 v623 coefficients](../../claims/Yin_C_G0901_v623.md#size) | I checked the expansion and the content identity used off the coefficient primes. |
| [Finding](#finding) | [C901 v623 content](../../claims/Yin_C_G0901_v623.md#content) | I checked the level divisibility, parity and sign estimate on the primes in the separate contribution. |
| [Finding](#finding) | [C901 v623 single unit](../../claims/Yin_C_G0901_v623.md#unit) | I checked the factorization, averaged loss and the lower bound on the disjoint set. |
| [Finding](#finding) | [C901 v623 trace dual](../../claims/Yin_C_G0901_v623.md#local) | I checked the reconstruction for intersecting fields used when adjoining the unramified subfield. |
| [Finding](#finding) | [C901 v623 pairs](../../claims/Yin_C_G0901_v623.md#pairs) | I checked the restriction fibers and the choices of exponent, coefficient and level on both prime sets. |
| [Finding](#finding) | [C901 v623 powers](../../claims/Yin_C_G0901_v623.md#powers) | I checked the product argument as adapted to quotients alone and the full level range. |
| [Finding](#finding) | [C901 v623 weights](../../claims/Yin_C_G0901_v623.md#total) | I checked the embedding count, discriminant contribution and disjointness. |
| [Finding](#finding) | [C901 v623 decision](../../claims/Yin_C_G0901_v623.md#decision-content-at-two-prime-sets) | I checked the selected proof and inputs for the cited local and quartic results. |
| [Finding](#finding) | [C345 v965 normalization](../../claims/Yin_C_G0345_v965.md#normalization) | I checked the valuation conversion and the decomposition of the trace pairing at a prime. |
| [Finding](#finding) | [C345 v965 local degree](../../claims/Yin_C_G0345_v965.md#local) | I checked the lattice filtration giving the degree as the product of the index and residue degree. |
| [Finding](#finding) | [C345 v965 duality](../../claims/Yin_C_G0345_v965.md#dual) | I checked (2) and (3), including the derivative inequality for a possibly proper order. |
| [Finding](#finding) | [C345 v965 ramification](../../claims/Yin_C_G0345_v965.md#hilbert) | I checked the derivative product in (5) at the totally ramified local interface. |
| [Finding](#finding) | [C345 v965 decision](../../claims/Yin_C_G0345_v965.md#decision-truncated-differents-in-normal-closures) | I identified the selected local arguments independently of the conditional height application. |
| [Finding](#finding) | [C147 v230 odd orders](../../claims/Yin_C_G0147_v230.md#orbit) | I checked the elementary totient bound for odd prime powers used in the example. |
| [Finding](#finding) | [C83 v1 statement](../../claims/Yin_C_G0083_v1.md#statement) | I checked the fixed-prime setting of the comparison. |
| [Finding](#finding) | [C83 v1 comparison](../../claims/Yin_C_G0083_v1.md#pairwise-complete-family-and-theorem) | I identified the prescribed odd orders at two as context only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the Mahler formula and absolute height in math/0701397v2, including equations (3)–(5) and extension of the conjugate average. |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the inverse trace-dual convention from Con26g Definitions 3.2 and 4.1 and its localization. |
| [Finding](#finding) | [ND26 U002 base change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the recorded The26b tags 04GM, 04GG part (4), 0EXY part (1), 09E8, 09E9 and 0BRL for lifting, field factors, degrees and indices. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked Theorem 4.8 on page 11 of the author edition for the field discriminant and the residue-degree factors. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic scope of Theorem 4.1 on pages 3–4 of the author edition for the translate at two. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I matched the reviewed v618 body and checked the recorded scope of the single-unit finding. |
| [Finding](#finding) | [R2376](Yin_R_G2376_v1.md#finding) | I matched the reviewed v623 body and checked the recorded scope of the quartic and local findings. |
