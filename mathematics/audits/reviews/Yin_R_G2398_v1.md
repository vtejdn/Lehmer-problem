---
author: Yin
---

# Independent review of twisted powers above the local different

## Finding

I found no mathematical gap in (1) or (2) of [C901 v627](../../claims/Yin_C_G0901_v627.md#statement) under the stated hypotheses.
The argument permits a different root of unity at each prime and uses all embeddings of the given field $K$.
It charges the extra levels to $H_0$ and counts each center once in the domain of integration.

I completed this initial independent review for Sheng Yin at `2026-12-27T21:46` UTC as an isolated AI reviewer in a fresh context with no role in proof development.
I checked the entire working file `mathematics/claims/Yin_C_G0901_v627.md` with SHA-256 `3947D2FD638954BF6E93C464792230803341C16F948E2F108157936B883CD749`.
I formed my initial findings from the candidate and the relevant mathematical arguments of its cited Claims before consulting assessment histories, source inspections or earlier findings.
I then checked the selected input decisions, the relevant source evidence and the scope of the earlier reviews.
I used no development dialogue or author defense.

### Embeddings and phases

Composing the $d$ embeddings of $K$ into its normal closure with a fixed embedding of that closure into $\overline{\mathbb Q}_p$ gives all $d$ embeddings at $p$.
For a common multiple $q$ of all torsion quotient orders, the omitted pairs are exactly the pairs agreeing on $\mathbb Q(\beta^q)$.
Each restriction has $[K:\mathbb Q(\beta^q)]\le d/D$ extensions by separability, so at most $d^2/D$ ordered pairs are lost, including the diagonal.
This uses the degree bound at an exponent chosen from the whole list and includes repetitions of the image of $\beta$.

Fix $p$ and abbreviate its data by $m,n,r,\xi$.
The order of $\omega=\xi^{p^r}$ is prime to $p$, so raising to $p^{m+r}$ permutes $\langle\omega\rangle$, including the trivial group.
Choosing $\epsilon_p$ in that group with $\epsilon_p^{p^{m+r}}=\omega$ keeps $u_p=\epsilon_p\beta^{n/p^m}$ in $K$.
The divisibility $p^m\mid n$ suffices for all the integral exponents below.
In particular
$$
 u_p^{p^{m+r}}=\xi^{p^r}\beta^{np^r},
 \qquad
 u_p^{p^{m+r-(r+s)}}=\epsilon_p^{p^{m-s}}\beta^{n/p^s}
 \quad(1\le s\le m).
$$
Both equalities persist under each embedding with its own image of the phase.
On $\mathcal I$ the quotient of two images of $u_p$ has infinite order since its torsion factor multiplies a positive power of a nontorsion quotient.
All the $R_a$ are therefore finite and nonnegative.
The first $r$ truncated terms contribute at most $r$ per pair, giving at most $H_0$ after weighting and division by $d^2$.
This also covers $r=0$ and $r>m$.
If all orders divide $T$, then $\prod_{p\in\mathcal P}p^{r_p}\mid T$, which gives the asserted sufficient condition.

### The remaining levels

For $Y=L/\sqrt{\log L}$ the levels $p^s\le Y$ contribute at most $\sum_{p^s\le Y}\log p=O(Y)$.
On each dyadic interval $(N,2N]$ each such prime power contributes one at its level to the factorial valuation difference for $\binom{2N}{N}$, whose logarithm is at most $2N\log 2$.
For the first remaining level $s_0$ at a prime, put $a_0=r+s_0$.
The binomial expansion gives $R_{a-1}\ge\min(1+R_a,pR_a)\ge R_a+\min(1,R_a)$ for $a>a_0$.
The tail including its first term is at most $\min(1,R_{a_0})+R_{a_0}-R_{m+r}\le2R_{a_0}$, also when $s_0=m$.

For $z=u_p^{p^{m-s_0}}$ the product $P_p$ of $\sigma_i(z)/\sigma_j(z)-1$ over all of $\mathcal I$ is a nonzero algebraic integer because the images are units and the quotients have infinite order.
The Galois action permutes these ordered pairs, carrying both images of the same $z$ along with them, so $P_p$ is a rational integer.
The product is formed before selecting any overlaps and can be evaluated separately for each prime.
At infinity, extending the two nonnegative logarithmic sums to all pairs gives $d$ copies of the sum in each coordinate.
The averages over $K$ count each conjugate equally often, the phase has modulus one, and the unit norm balances the averages for $z$ and $z^{-1}$.
Thus
$$
 \frac{\log p}{d^2}\sum_{\mathcal I} R_{a_0}
 =\frac{v_p(P_p)\log p}{d^2}
 \le\frac{\log|P_p|}{d^2}
 \le\log 2+2(n/p^{s_0})h(\beta)
 \le\log 2+2AL/Y .
$$
For $N=|\mathcal P|$ we have $\log(N!)\le H$ since $m_p\ge1$.
For $N\ge\sqrt L$ the last half of the factors give $\log(N!)\ge(N/2)\log(N/2)$, and smaller $N$ already satisfy $N=O_A(L/\log L)$.
Hence the contribution beyond the first $r_p$ levels is $O_A(Y+N(1+L/Y))=O_A(L/\sqrt{\log L})$, proving (2).

### Local inputs from C901 v626

I checked (4) of v626 for a unit in any finite extension of $\mathbb Q_p$ with $v_p(p)=1$.
For $0\le k\le M$ and $v_p(x^{p^M}-1)\ge k$, the integer step $1\le s\le k$ uses v618 (1) on $x^{p^{M-s}}$ at level $s$ with zero error, retaining the first $s$ terms.
The zero step follows by nonnegativity.
At two, for $s>2$, extracting $s-2$ square roots at final depth two leaves torsion of order $2^l$ with $0\le l\le s-2$.
The $s-2-l$ full terms and $\partial_F\ge l-1$ suffice, and $s\le2$ is immediate.
The loss of five allowed in v618 plus the rounding error is at most six.
For odd $p$ and $k>0$ write $k=b+j-1$ with $j=\lceil k\rceil$ and $0<b\le1$.
At $b\le1/(p-1)$ level $j-1$ suffices with loss at most $3/(p-1)$.

For larger $b$ the extraction in v618 gains at least $\min(b,(p-1)b-1)>0$ on differences at each iteration.
It yields $y^{p^{j-1}}=x^{p^M}$ with $v_p(y-1)\ge b$.
For $X=x^{p^{M-j}}$ the order of $X^p/y$ is $p^l$ with $0\le l\le j-1$.
If $l=0$, the residue of $X$ is one, so the term at $j$ and the different give at least $1/e+1-1/e=1$.
This suffices at $j=1$, and the preceding terms supply at least $b+j-2$ for $j\ge2$.
If $l>0$, v618 (4) gives $\partial_F=l-1/(p-1)+v_p(P'(\pi))$ for the representative $P$ of $X^p/y-1$.
Indeed the shifted cyclotomic polynomial has derivative valuation $l-1/(p-1)$ there and its composition with $P$ has constant term of valuation one, making the quotient by the uniformizer polynomial a unit at $\pi$.
The representative obtained from $X^p-1-(X^p/y)(y-1)$ has derivative valuation at least $b-1/e$ by divisibility by $p$ and the distinct valuations in the power basis.
The derivatives agree modulo the different and $v_p(P'(\pi))<\partial_F$, so their valuations agree.
Since $1/e\le1/(p-1)$, this gives $\partial_F\ge l+b-2/(p-1)$.
The first $j-1-l$ terms each contribute one after the torsion is killed, which proves the required estimate throughout this fractional range.

For v626 (5) let $E$ be a finite Galois extension of $\mathbb Q_p$ containing $W=F_iF_j$ and let $E_0$ be its unramified subfield with the same residue field.
Multiplication selects a field factor of the unramified base change, so $e(FE_0)=e(F)$ for $F=F_i,F_j,W$.
The trace-dual calculation of v623 recovers each dual element of the compositum by summing relative traces against the dual basis of the second field.
Only the embedding fixing both fields survives by the inverse embedding matrices, so $\partial_{FE_0}\le\partial_F+\partial_{E_0}$ even for intersecting fields.
The tower identity gives the reverse bound $\partial_{FE_0}\ge\partial_F$, and $\partial_{E_0}=0$ by the unimodular residue trace pairing.

Over each intermediate field containing $E_0$, the powers of a uniformizer $\pi$ of $E$ form an integral basis through degree one below the relative degree by total ramification and distinct valuation classes.
Interpolation gives the dual basis lattice by division by the minimal polynomial derivative, and testing all integral base multiples under relative trace gives the tower identity.
These are C345 v965 (2) and (3) with the logarithmic valuations divided by $\log p$.
Writing $I=\operatorname{Gal}(E/E_0)$, $H_i=\operatorname{Gal}(E/F_iE_0)$ and $\ell(g)=v_p(g\pi-\pi)$, the derivative product and tower subtraction give $\partial_{F_i}=\sum_{g\in I\setminus H_i}\ell(g)$.
The subgroup for $WE_0$ is $H_i\cap H_j$.

If the complement is empty all three differents have valuation zero.
Otherwise choose $\sigma$ maximizing $\ell$ on that complement, with $\sigma\notin H_i$ after relabeling.
For $h\in H_i$ the coset stays outside $H_i$, so maximality in the equal-valuation case gives $\ell(\sigma h)=\min(\ell(\sigma),\ell(h))$.
The difference $\partial_W-\partial_{F_i}$ is the sum of $\ell$ over $H_i\setminus H_j$ and is thus bounded by $v_p(f(\sigma^{-1}\pi))$ for the minimal polynomial $f$ of $\pi$ over $F_iE_0$.
Its constant term $\pi_i$ is a uniformizer generating the integers of $F_iE_0$ over $\mathcal O_{E_0}$.
In $f-\sigma^{-1}f$ every coefficient is divisible by $\pi_i-\sigma^{-1}\pi_i$, and the constant term attains this valuation uniquely at $\sigma^{-1}\pi$.
For the minimal polynomial $g$ of $\pi_i$ over $E_0$, the coefficients $b_a$ of $g(\pi_i(1+Z))$ for $a\ge1$ satisfy $v_p(b_a)\ge v_p(b_1)-v_p(a)$ by the binomial identity and distinct valuations modulo one in $b_1$.
Since $v_p(a)\le(a-1)/(p-1)$, the nonzero root $\sigma^{-1}\pi_i/\pi_i-1$ has valuation at most $1/(p-1)$.
This bounds the excess over $\partial_{F_i}$ by $1/e_i+1/(p-1)$.
For a tame index the Eisenstein derivative gives $\partial_{F_i}+1/e_i=1\le\max(\partial_{F_i},\partial_{F_j})+1/e_*$, and for a wild index $1/e_i\le1/p$.
This verifies the second bound of (5) with $e_*=\max(e_i,e_j)$.

### Matching centers and summation

For a positive intersection at a common maximizing center set $t=\min(k_{p,i},k_{p,j})$.
Subtracting the two approximations and dividing by the second unit gives valuation at least $t$ for the quotient of the tested units minus one.
The center can lie outside $W$.
Raising the quotient to $p^r$ preserves depth at least $t$, and the resulting quotient is $x^{p^{m+r}}$ for $x=u_{p,i}/u_{p,j}\in\mathcal O_W^\times$.
Thus v626 (4) applies at $M=m+r$ and $0<t\le m\le M$ with exactly the sum $T_p(i,j)$.
Subtracting the larger original different and using (5) leaves $T_p(i,j)+1/e_*+8/(p-1)$.

Frobenius is injective on the common residue field, so the images of $u_p$ have equal residue.
Subtracting one lift from $E_0$ puts each difference in the maximal ideal of its own unramified base change.
The valuation of their difference is at least $\min(1/e_i,1/e_j)=1/e_*$.
Division by a unit and truncation at one preserve this bound in the term $a=m+r$, absorbing the extra $1/e_*$.
The resulting bound $\lambda_{p,ij}\le2T_p(i,j)+8/(p-1)$ also holds for zero intersections on $\mathcal I$.

The interval lengths are $(k_{p,i}-\partial_{p,i})_+$ even at exact equality with a center, where the depth is clipped to $m_p$.
Assigning one maximizer at ties counts each nonempty interval once.
Integrating the counts divided by $d$ with weight $\log p$ gives $\mathcal E$.
Integrating their squares gives the weighted sum of ordered intersection lengths divided by $d^2$.
Their total domain measure is at most $BH$ since the original intervals lie in $[0,m_p]$.
Cauchy–Schwarz and the bound $m_p$ per omitted pair therefore give
$$
 \mathcal E^2\le BH\left(H/D+2H_0+O_A(L/\sqrt{\log L})+8N\right)
 =o(L^2),
$$
using $\log p\le p-1$, fixed $A,B$, $H\le AL$, $H_0=o(L)$ and $D\to\infty$.
Empty sets of primes or centers contribute zero.
No rate relating $D$ and $L$ is required.

Completion splits the integral trace pairing into the local pairings.
Each place with ramification index $e$, residue degree $f$ and integer different exponent $c$ has $ef$ embeddings by separability and the local degree formula.
Each contributes $c/e$, so their sum $fc$ is the exponent contributed to the norm of the different.
Summing gives $v_p(|\operatorname{Disc}K|)$ for the actual field $K$.
The inequality $k_{p,i}\le\partial_{p,i}+(k_{p,i}-\partial_{p,i})_+$ gives the second assertion of (1) after division by $d$.

### Source evidence and limits

I found the source attributions sufficient for the uses below and accept the cited external inputs within the scopes of the local inspections.
I checked the formulas and hypotheses against those records without reopening the original publications or auditing their full proofs.
The unramified extension result is the Stacks Project statement recorded in ND26 U002.
Conrad supplies the trace and discriminant conventions independently of the unverified Serre attribution there.
Only the height normalization enters from Smy08.
The later references in the v618 decision identify the monogenic different formula and the prime-power estimate, both proved locally.

For C901 v626, v618 and v623, hashing each body before its assessment history through the last text line with one final LF reproduces the respective digest in R2383, R2361 and R2376.
The analogous digest for C345 v965 differs from the one in R2186, and the selected decision records a subsequent clarification about the final construction.
I verified the current local formulas directly and use no conclusion about that construction.
The earlier findings concern their own inputs.

The estimate controls a weighted average for phases in $K$ and bounded shared center sets.
The displayed bound leaves an error of order $L$ possible when $H_0$ has order $L$.
This review makes no assertion of failure outside the hypotheses and gives no Task verdict on the unrestricted gap in total natural logarithmic Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0901_v627.md#origin) | I checked the motivation for retaining the centers and distinguished the untwisted comparison from the new proof. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0901_v627.md#statement) | I checked both assertions of (1), the common order condition, the varying data and the field used for every embedding. |
| [Finding](#finding) | [Twisted powers](../../claims/Yin_C_G0901_v627.md#powers) | I checked the omitted fibers, conjugated phases, integral exponents and the split after the first $r_p$ levels. |
| [Finding](#finding) | [Norm estimate](../../claims/Yin_C_G0901_v627.md#norm) | I checked (2), including the cutoff, telescoping, integer product, multiplicities and uniform constants. |
| [Finding](#finding) | [Local intersections](../../claims/Yin_C_G0901_v627.md#intersection) | I checked the unit in the compositum, the real depth, the two local losses and their absorption by the final term and prime sum. |
| [Finding](#finding) | [Weighted average](../../claims/Yin_C_G0901_v627.md#average) | I checked the ordered pairs, the single factor $BH$, the asymptotic error and the field discriminant. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0901_v627.md#limits) | I checked which restrictions on the phases and centers enter the estimate. |
| [Finding](#finding) | [Untwisted comparison](../../claims/Yin_C_G0901_v626.md#statement) | I identified the original generator assumption and the common-center convention in the comparison. |
| [Finding](#finding) | [Real depth](../../claims/Yin_C_G0901_v626.md#fraction) | I checked (4) in the full compositum at level $m_p+r_p$, including the rounding and extraction thresholds. |
| [Finding](#finding) | [Compositum](../../claims/Yin_C_G0901_v626.md#fields) | I checked the common unramified base and the displacement formula used in (5). |
| [Finding](#finding) | [Coset calculation](../../claims/Yin_C_G0901_v626.md#coset) | I checked the extremal choice, equality of valuations in the tie case and the constant term in (6). |
| [Finding](#finding) | [Conjugate uniformizers](../../claims/Yin_C_G0901_v626.md#distance) | I checked the coefficient bound and the tame and wild cases in (5). |
| [Finding](#finding) | [Ordered quotients](../../claims/Yin_C_G0901_v626.md#ratios) | I checked how the fiber count, prime-power sum and norm argument of (7) extend to the twisted list with repetitions. |
| [Finding](#finding) | [Overlap estimate](../../claims/Yin_C_G0901_v626.md#overlap) | I checked the cancellation of the center and the use of a common residue lift in the two embedded fields. |
| [Finding](#finding) | [Integrated counts](../../claims/Yin_C_G0901_v626.md#average) | I checked the squared-count identity, discarded mass and local weights as used in v627. |
| [Finding](#finding) | [Selected v626 decision](../../claims/Yin_C_G0901_v626.md#decision-different-at-arbitrary-centers) | I checked the selected proof of (4), (5) and the averaging estimates and its link to R2383. |
| [Finding](#finding) | [Integer levels](../../claims/Yin_C_G0901_v618.md#statement) | I checked the zero-error specialization of (1) for a local unit. |
| [Finding](#finding) | [Local coordinates](../../claims/Yin_C_G0901_v618.md#basis) | I checked the unramified field, integral power basis, derivative congruence and lower bound (3). |
| [Finding](#finding) | [Cyclotomic derivative](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the derivative identity (4) and its linear exception at two. |
| [Finding](#finding) | [Extraction](../../claims/Yin_C_G0901_v618.md#lifting) | I checked the contraction and count of full terms, including the zero-error case at two. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0901_v618.md#sum) | I checked the dyadic factorial argument and the normalization over embeddings. |
| [Finding](#finding) | [Selected v618 decision](../../claims/Yin_C_G0901_v618.md#decision-reduced-powers-and-differents) | I checked the local proof selection and its later attribution references. |
| [Finding](#finding) | [Trace duals](../../claims/Yin_C_G0901_v623.md#local) | I checked the dual reconstruction for arbitrary intersections used to preserve the different under unramified extension. |
| [Finding](#finding) | [Restriction fibers](../../claims/Yin_C_G0901_v623.md#pairs) | I checked the fiber count for the quotient condition alone. |
| [Finding](#finding) | [Orbit products](../../claims/Yin_C_G0901_v623.md#powers) | I checked the origin of the product estimate over complete orbits of ordered pairs. |
| [Finding](#finding) | [Place weights](../../claims/Yin_C_G0901_v623.md#total) | I checked the multiplicity and local normalization used in v626. |
| [Finding](#finding) | [Selected v623 decision](../../claims/Yin_C_G0901_v623.md#decision-content-at-two-prime-sets) | I checked the selection of the local and pair arguments used by v626. |
| [Finding](#finding) | [Embedding multiplicities](../../claims/Yin_C_G0345_v965.md#normalization) | I checked completion of the trace pairing and the count of embeddings of a given number field. |
| [Finding](#finding) | [Local degrees](../../claims/Yin_C_G0345_v965.md#local) | I checked the filtration of the integer lattice giving the local degree formula. |
| [Finding](#finding) | [Different identities](../../claims/Yin_C_G0345_v965.md#dual) | I checked the derivative and tower identities (2) and (3) after conversion to the valuation giving $p$ value one. |
| [Finding](#finding) | [Derivative product](../../claims/Yin_C_G0345_v965.md#hilbert) | I checked the displacement sum in (5) as used over the common unramified field. |
| [Finding](#finding) | [Selected C345 v965 decision](../../claims/Yin_C_G0345_v965.md#decision-truncated-differents-in-normal-closures) | I checked the selection of the local arguments and the scope of the recorded clarification. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked equations (3)–(5) of math/0701397v2 for the absolute logarithmic height of a unit and extension of the average to $K$. |
| [Finding](#finding) | [ND26 U002 local fields](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the Stacks Project tags 04GM, 04GG part (4), 0EXY part (1), 09E8, 09E9 and 0BRL as recorded on 27 December 2026 for lifting, field factors, degrees and indices. |
| [Finding](#finding) | [ND26 U002 trace convention](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the inverse trace-dual convention from Con26g Definitions 3.2 and 4.1 and its localization. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the norm identity in Theorem 4.8 on page 11 of the author edition and the residue-degree factors for the full integer ring. |
| [Finding](#finding) | [Sut19 attribution](../literature/Sut19/readme.md#power-basis) | I checked the recorded match to Proposition 12.23 on page 9 of Lecture 12 of 16 October 2019 for the monogenic different formula. |
| [Finding](#finding) | [Dus10 attribution](../literature/Dus10/readme.md#prime-powers) | I checked the recorded definition on page 1 and Propositions 3.2 and 5.1 on page 4 of arXiv 1002.0442v1 for the weighted prime-power upper bound. |
| [Finding](#finding) | [R2383](Yin_R_G2383_v1.md#finding) | I matched the v626 digest and checked coverage of the local and averaging inputs. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I matched the v618 digest and checked the attribution questions against the later references. |
| [Finding](#finding) | [R2376](Yin_R_G2376_v1.md#finding) | I matched the v623 digest and checked the scope of the trace-dual finding. |
| [Finding](#finding) | [R2186](Yin_R_G2186_v1.md#finding) | I compared the prior local checks with the present C345 v965 argument and distinguished the two file digests. |
