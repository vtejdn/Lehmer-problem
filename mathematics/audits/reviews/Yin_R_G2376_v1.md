---
author: Yin
---

# Independent review of the reciprocal quartic and the two discriminant contributions

## Finding

I found no mathematical gap in (11)–(15) of [C901 v623](../../claims/Yin_C_G0901_v623.md#statement) under its stated hypotheses.
The separate lower bounds are $M_0-o(L)$ on $\mathcal M$ and $G_0/6-o(L)$ on $\mathcal G$, where each contribution is $1/d$ times the logarithm of the corresponding part of the absolute field discriminant.

I performed this review for Sheng Yin at `2026-12-27T20:10` UTC as an isolated AI reviewer in a fresh context with no role in proof development.
I checked the entire working file `mathematics/claims/Yin_C_G0901_v623.md` with SHA-256 `EB1AF30D450FFDB836FFA8648DAC3487DD2A588C5550A8423E94492EC6785C72`.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the v618 decision, the cited earlier review and the specific source records below.
I used no development dialogue or author defense.

### Coefficients and size

In $PB+P^*A$ the coefficients of $X$ and $X^{-1}$ both equal $(u+v)ab$ and the constant is $2d_1$.
In $PP^*$ the corresponding coefficients are $uvab$ and the constant is $d_2$.
Squaring and subtracting gives the three coefficients in (11), and $(u+v)d_2-uvd_1=d_3$ gives the elimination identity.
Replacing the middle coefficient $q_0+2q_2$ of the quartic by $q_0$ preserves the gcd, even at two.
Since $q_2>0$, the content is positive and $N=\|X^2Q\|_\infty$ bounds $|q_1|$ and $|q_0|/3$.

With $H=e^T$ and $u\ge v/2$, the larger coefficient in absolute value supplies $d_i\ge(v/2)^iH^2$, and both terms together give $d_i\le2v^iH^2$.
Thus $v^4H^4/4\le4d_1d_3\le(2v^2H^2/|ab|+3v^2)N\le5v^2H^2N/|ab|$.
For $|c|\le16H$, the resulting bound $N\ge v^2|ab|H^2/20$ and $e^L\le16H$ give $N\ge v^2|ab|He^L/320$.
For $|c|>16H$, the bound $4d_1^2\le16v^2H^4\le d_2c^2/4$ gives $N\ge d_2c^2/4\ge v^2H^2c^2/16$.
Here $H|c|\ge|ab|$ and $e^L=|c|$, so $|ab|H=e^{S+2T}$ gives (12) throughout.

### Valuation bounds and parity

Write $N_p=v_p(C_Q)$ and $s=v_p(2)$.
For $p\mid a$ put $\alpha=v_p(a)$ and $m=v_p(u)$.
If $\alpha\le2m$, then $p\mid u$ and $p\nmid vb$, so $v_p(q_2)=2\alpha$.
If $\alpha>2m$, then $2\alpha>im$ for $i=1,2,3$, giving $v_p(d_i)=im$ even for $m=0$.
In (11) the two terms on the left of the elimination identity have valuations at least $2m+N_p-\alpha$ and $m+v_p(v)+N_p$.
The former lower bound is smaller, so $2s+4m\ge2m+N_p-\alpha$.
This also covers a vanishing $q_0$ or $q_1$.
Swapping $(a,v)$ with $(b,u)$ gives precisely the other case of (13).

For $p\in\mathcal M$ put $k=\lceil N_p/2\rceil$, $n=v_p(u+v)$ and $r=v_p(d_1)$.
The leading coefficient gives $2n\ge N_p\ge2k-1$, hence $n\ge k\ge1$ and both exponents are units at $p$.
Isolating $uvc^2$ in $q_1/(ab)$ gives $2v_p(c)\ge\min(N_p,2s+n+r)$.
If $r<k-s$, both entries exceed $2s+2r$ by integrality and $r<n$.
Then $v_p(d_2c^2)>2s+2r$ forces $v_p(q_0)=2s+2r<N_p$.
Thus $r\ge k-s$, so $2v_p(c)\ge N_p$ and $v_p(c)\ge k$.
Now the terms of $q_0,q_1,q_2$ all have valuation at least $2k$, proving $N_p=2k$.

The identity for $d_1$ modulo $p^n$ gives $v_p(a^2-b^2)\ge k-s$.
The sum of $a-b$ and $a+b$ has valuation $s$, so one factor has valuation at most $s$ and the other at least $k-2s$.
This includes a zero factor for $a=\pm b$ and allows a nonpositive bound at two.
Over $p\mid ab$ the weighted sums of $\alpha$ and $\min(\alpha,m)$ are $Z_0$ and $G_0$ with the corresponding choices on each side.
The sum for $\min(\alpha,2m)$ is at most both $Z_0$ and $2G_0$.
Only the prime two can contribute the extra $2s$, at most once by coprimality.
Adding at most $2\log 2$ and the exact $2M_0$ from $\mathcal M$ proves (14).

### The single unit

Eventually $D>1$ excludes torsion and $w>0$ ensures $x^2-1\ne0$.
Since $xy=\beta^v$, adding $\sigma a(xy^2+x)$ to the expression for $a(x^2y^2+1)$ gives the exact factorization with $(x+\sigma)(xy^2+\sigma)$.
For the sign just obtained, multiplying by $(x-\sigma)(xy^2-\sigma)$ costs no valuation at any embedding over $p\in\mathcal M$.
The coefficient $a$ is a unit here and $xy^2=\beta^{u+v}$, giving the required congruence with loss $2s+v_p(\tau(x^2-1))$.

The sum over embeddings of the latter valuation is the valuation of the nonzero integer norm.
The logarithm of the absolute norm divided by $d$ is at most $\log 2+2wh(\beta)$ by the archimedean product.
Including the dyadic loss gives at most $3\log 2+2wh(\beta)=o(L)$.
In v618 (2), $K=E_0$, $n_p=u+v$ and $C=\prod_{p\in\mathcal M}p^{m_p}$ satisfy $C\mid u+v$, $\log C=M_0\le\log(2v)=O(L)$ and $n_p h(\beta)\le2vh(\beta)=O(L)$.
This proves the asserted contribution of $\mathcal M$, including the empty product.

### Differents and the local input

I used $v_p(p)=1$ in all embedded fields.
The embedding matrices for the integral basis and its trace dual in $F_2$ satisfy $U^{\mathsf T}V=I$ over the algebraic closure, so $V^{\mathsf T}=U^{-1}$.
The inclusion column of $UV^{\mathsf T}$ has entry one for the given inclusion of $F_2$ and zero for every other embedding.
For $z\in\mathcal O_F^\vee$, testing $za_1b_\ell$ for every $a_1\in\mathcal O_{F_1}$ gives $z_\ell=\operatorname{Tr}_{F/F_1}(zb_\ell)\in\mathcal O_{F_1}^\vee$ by trace transitivity.
Expanding $\sum_\ell z_\ell b_\ell^\vee$ over the $F_1$-embeddings of $F$ leaves just $z$, since fixing both fields fixes their compositum.
Each summand has valuation at least $-\partial_{F_1}-\partial_{F_2}$, so the minimum $-\partial_F$ has the same lower bound.
This proves the required direction even when the fields coincide or intersect nontrivially.

The comparison by derivatives also has the correct ideal direction.
For an integral field generator of $F_2$ the polynomial over $F_1$ divides its original monic polynomial with integral quotient, since the new coefficients are integral and monic division stays integral.
Evaluation of the derivative at the generator puts the old derivative in the relative different.
The stated generation and tower formulas therefore give $\mathfrak D_{F_1/\mathbb Q_p}\mathfrak D_{F_2/\mathbb Q_p}\mathcal O_F\subseteq\mathfrak D_{F/\mathbb Q_p}$.

I checked the local proof of (1) and (3) in v618.
Lifting the separable residue generator by Hensel’s lemma gives the unramified subfield with unimodular trace pairing by reduction.
Distinct valuations modulo one in the uniformizer basis give integral coordinates and a derivative loss of at most $1/e$.
Pairing the power basis with its multiples by $1/f'(\pi)$ gives a triangular matrix with unit diagonal after column reversal by interpolation.
Self-duality of the unramified base identifies the resulting dual with the absolute trace dual.
Differentiating the Eisenstein polynomial gives $\partial_F=v_p(f'(\pi))\ge1-1/e$, including $e=1$.
Monic division makes the derivative independent of the chosen representative modulo the different.

For a root of order $p^j$, differentiating the cyclotomic product gives $v_p(g'(w))=j-1/(p-1)$ in the notation of v618.
In degree at least two the constant term of $g(B)$ has valuation one, so the quotient by the Eisenstein polynomial is a unit at the uniformizer.
For odd $p$ the strict inequality $v_p(B'(\pi))<\partial_F$ transfers the bound $1-c-1/e$ from the representative of $X^p-1-\xi(y-1)$.
This gives v618 (5) since $1/e\le1/(p-1)$.
The linear case at two only needs $\partial_F\ge0$.

In v618 the extraction gains at least $\min(b,(p-1)b-1)>0$ in the valuation of differences.
For odd $p$ the discarded count is at most $2a$, and when $M>0$ the residual $c<1/2$ allows $M-1$ extractions even at three.
For $j\ge1$ the $M-1-j$ full terms and (5) give at least $M-c-2/(p-1)$.
For $j=0$ the first terms give at least $M-1-c$, and the last residue term and (3) give at least one together.
At two the discard is at most $a+3$, and for $M>0$ the $M-j$ full terms and $\partial_F\ge j-1$ leave a deficit at most $a+4\le3a+5$.
When $M=0$ the discarded count equals the whole left side in each case.
These checks preserve the coefficient one of $\partial_F$ and the stated $3a$ error.

### Ordered pairs and the choice of sign

At each index a common multiple $q$ of the finitely many torsion orders suffices.
An excluded partner lies over $\gamma_i^q$ or $\gamma_i^{-q}$.
Each nonempty fiber has size $[E_0:\mathbb Q(\beta^q)]\le d/D$ by separability and the bound for every power, which allows $q$ to vary with the index.
Thus the retained proportion is at least $1-2/D$ and the set of retained ordered pairs is Galois invariant.

At $p\mid\gcd(|a|,u)$ the surviving term has exponent $u$ and coefficient $b$, and at $p\mid\gcd(|b|,v)$ these are $v$ and $a$.
The surviving coefficient is a unit and the omitted term has valuation at least the corresponding minimum $m$.
Subtracting the two congruences cancels $c$.
The factorization $(Y-Z)(YZ-1)/(YZ)$ gives the two valuations with sum at least $m$ since $Y,Z$ are units.
For the favorable sign the valuation is at least $m/2$.

For $m\ge2$ the level $j=\lfloor m/2\rfloor$ lies between $m/3$ and $m/2$, with equality at the lower end for $m=3$.
Since $p^j\mid n$, v618 (1) applies to $\theta^{n/p^j}$ in $F_iF_k$ with zero error parameter and lower powers exactly $\theta^{n/p^h}$.
For $m=1$ the positive valuation gives residue one for the $p$-th power of $\theta^{n/p}$, hence also for the unit itself.
Its truncated valuation of the difference from one is at least $1/e$, which together with (3) covers $j=1$.
The compositum bound and addition of the other nonnegative sign terms now give the pair inequality for every retained pair, with a single $\eta_p$.

### Truncated sums and the discriminant

The distinct prime count $s_0$ satisfies $\log(s_0!)\le G_0\le Z_0\le2L$.
The last half of the factors when $s_0\ge\sqrt L$ give $s_0=O(L/\log L)$, which also holds below this threshold.
Thus $\sum_{p\in\mathcal G}\eta_p\log p\le2s_0+3\log 2=o(L)$.
For $Y=L/\sqrt{\log L}$ the two signs together cost at most $2\sum_{p^h\le Y}\log p=O(Y)$ on the first levels after division by $d^2$.
In the factorial formula for $\binom{2A}{A}$ the floor difference is one for each power in $(A,2A]$ and nonnegative elsewhere.
Summing $2A\log 2$ over dyadic intervals gives the asserted bound.

For each remaining prime, $h_0$ depends only on the prime and the data at this index.
All $r_h$ are finite by the two torsion exclusions and nonnegative by the unit hypothesis.
Expansion gives $r_{h-1}-r_h\ge\min(1,(p-1)r_h)\ge\min(1,r_h)$ for $h>h_0$.
Including $h_0$ therefore costs at most $2r_{h_0}$ even when $h_0=j$.

For each fixed sign the product over the entire retained set consists of nonzero algebraic integers, including for the inverse sign since every conjugate is a unit.
Galois invariance makes it a rational integer, so in the chosen embedding at $p$ the sum of the valuations times $\log p$ is at most $\log|U_{p,\epsilon}|$.
This step would require separate justification for a product restricted to pairs choosing a particular sign.
Extending the archimedean upper bounds to all ordered pairs gives $d$ copies of each coordinate sum.
For either sign the mean of $\log^+|\gamma_k^\epsilon|$ equals $h(\beta)$ because the norm of the unit has absolute value one.
For $b_p=n/p^{h_0}$ the total for both signs after telescoping and division by $d^2$ is at most $4\log 2+8b_p h(\beta)$ per prime.
Since $b_p h(\beta)\le vh(\beta)/Y$, the total error is $O(Y+(1+L/Y)L/\log L)=o(L)$.
In v618 (2) the same calculation uses $2n_p/p^{h_0}$ and the integer norm over $K$, with $\log C=O(L)$ bounding the prime count and the averaged $3a$ loss already $o(L)$.

Completion separates the integral trace pairing into the local pairings, so the inverse trace dual gives the local factors of the field different.
The list of conjugates in a splitting field embedded at $p$ enumerates the embeddings of $E_0$ once each.
By separability and the local degree formula, a place of index $e$, residue degree $f_0$ and different exponent $t_0$ contributes $ef_0$ copies of $t_0/e$, giving the discriminant weight $f_0t_0$.
Extending the nonnegative different terms to all pairs gives $2d$ copies of the sum over embeddings.
Division by $d^2$ and weighting by $\log p$ yield
$$
(1-2/D)G_0/3 \le 2\delta_{\mathcal G}(E_0)+o(L).
$$
Here the sum of $m\log p$ is $G_0$ because the two gcds have disjoint prime supports.
The loss $G_0/(3D)$ is $o(L)$ since $G_0\le2L$ and $D\to\infty$, so disjointness of $\mathcal G$ and $\mathcal M$ inside $\mathcal B$ proves (15), also for empty prime sets.

### Evidence and limits

The v618 bytes through the final line of its proof and scope, omitting the blank separator before the assessment history, reproduce the SHA-256 recorded by R2361.
That finding covers the single-unit estimates.
The selected v618 decision supplies the subsequent attribution references for the power basis and prime-power bound, both proved locally.
I accept the height, trace, local degree, lifting and discriminant inputs at the inspected scopes specified below.
For the comparison in v623 I used the candidate's recorded check of Sutherland's Lecture 12 of 16 October 2019, Definition 12.2 on page 1 and Definition 12.24 and Propositions 12.25 and 12.27 on page 9.
The overview identifies the edition, and the trace argument establishes the compositum inequality independently.
I did not reopen the original sources or audit their proofs.

The proof uses $u\ge v/2$ eventually, $\log v=O(L)$, the given height bounds and the growing degree bound for all powers.
No step uses $R\ne0$.
Only the primes outside $\mathcal B$ remain after subtracting its contribution from the total normalized logarithmic discriminant.
This intermediate review leaves the derivative comparison and the unrestricted gap in total natural logarithmic Mahler measure open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C901 v623 context](../../claims/Yin_C_G0901_v623.md#origin) | I distinguished the motivating comparisons from the single-unit estimates used in the proof. |
| [Finding](#finding) | [C901 v623 statement](../../claims/Yin_C_G0901_v623.md#statement) | I checked the sequence hypotheses, quantifiers, normalizations and all conclusions (11)–(15). |
| [Finding](#finding) | [Quartic size](../../claims/Yin_C_G0901_v623.md#size) | I checked the elimination, coefficient norm and both ranges giving the constant 320. |
| [Finding](#finding) | [Content](../../claims/Yin_C_G0901_v623.md#content) | I checked (13), parity off the coefficient primes, the sign loss and summation in (14). |
| [Finding](#finding) | [Single-unit congruence](../../claims/Yin_C_G0901_v623.md#unit) | I checked the signed factorization, norm error and all hypotheses of v618 (2). |
| [Finding](#finding) | [Two embedded fields](../../claims/Yin_C_G0901_v623.md#local) | I checked the trace reconstruction for arbitrary intersections and the derivative comparison. |
| [Finding](#finding) | [Conjugate pairs](../../claims/Yin_C_G0901_v623.md#pairs) | I checked the two excluded fibers, congruences, variable sign and both ranges of the valuation level. |
| [Finding](#finding) | [Smaller powers](../../claims/Yin_C_G0901_v623.md#powers) | I checked the cutoff, telescoping, integer products and total weighted error for both signs. |
| [Finding](#finding) | [Discriminant sum](../../claims/Yin_C_G0901_v623.md#total) | I checked the local weights, ordered multiplicities, loss from excluded pairs and disjoint addition in (15). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0901_v623.md#limits) | I checked the growth assumptions used, the redundancy of derivative nonvanishing and the restriction to the indicated primes. |
| [Finding](#finding) | [C901 v618 statement](../../claims/Yin_C_G0901_v618.md#statement) | I checked (1) for the local pair unit and (2) for the global unit with exponent parameter $u+v$. |
| [Finding](#finding) | [C901 v618 basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the integral bases, inverse trace dual, bound (3) and derivative congruence. |
| [Finding](#finding) | [C901 v618 derivative](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the cyclotomic valuation, unit quotient and the strict derivative comparison in (4) and (5). |
| [Finding](#finding) | [C901 v618 lifting](../../claims/Yin_C_G0901_v618.md#lifting) | I checked the extraction thresholds, rounding losses and count of available levels at odd primes and at two. |
| [Finding](#finding) | [C901 v618 sum](../../claims/Yin_C_G0901_v618.md#sum) | I checked the embedding weights, binomial prime-power bound and smaller-power norm estimate. |
| [Finding](#finding) | [C901 v618 limits](../../claims/Yin_C_G0901_v618.md#limits) | I checked that (2) charges precisely the primes of the chosen divisor. |
| [Finding](#finding) | [C901 v618 decision](../../claims/Yin_C_G0901_v618.md#decision-reduced-powers-and-differents) | I checked the selected proof, source inputs and attribution references after my initial findings. |
| [Finding](#finding) | [R2361](Yin_R_G2361_v1.md#finding) | I matched the reviewed v618 body and checked the earlier coverage of (1) and (2) and its source limits. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I used math/0701397v2, equations (3)–(5), for the absolute height and the conjugate average of a unit. |
| [Finding](#finding) | [ND26 U002 trace dual](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the inverse dual convention from Conrad's Definitions 3.2 and 4.1 and its passage to completions. |
| [Finding](#finding) | [ND26 U002 local degrees](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I used the recorded Stacks Project tags 04GM, 04GG part (4), 09E8 and 09E9 for Hensel lifting and local degree over complete discretely valued fields. |
| [Finding](#finding) | [Con26g U001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the application of Theorem 4.8 on page 11 of the author edition to the full ring of integers and the residue-degree weights. |
| [Finding](#finding) | [Sut19 comparison](../literature/Sut19/readme.md#overview) | I matched the lecture and tower formula to the attribution in v623 and checked its ideal inclusion. |
| [Finding](#finding) | [Sut19 power basis](../literature/Sut19/readme.md#power-basis) | I checked the scope of Proposition 12.23 on page 9 as attribution for v618. |
| [Finding](#finding) | [Dus10 prime powers](../literature/Dus10/readme.md#prime-powers) | I checked the recorded implication of Propositions 3.2 and 5.1 on page 4 for the bound proved in v618. |
| [Finding](#finding) | [C944 v7](../../claims/Yin_C_G0944_v7.md#statement) | I read the span bound for nondegenerate short relations as context only. |
| [Finding](#finding) | [C901 v620](../../claims/Yin_C_G0901_v620.md#statement) | I checked the four-term scope of the motivating gap statement only. |
| [Finding](#finding) | [C901 v619](../../claims/Yin_C_G0901_v619.md#divisor) | I compared the earlier use of a smaller-power norm as motivation for the single-unit congruence. |
