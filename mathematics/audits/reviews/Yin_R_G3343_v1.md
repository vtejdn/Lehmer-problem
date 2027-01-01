---
author: Yin
---

# Independent review of primitive residues and the degree of a factor in C1030 v2

## Finding

I found no mathematical gap in (A) through (F) or in the stated consequences for the least real root greater than one.
The conclusion concerns individual noncyclotomic irreducible factors of the specified products.
The bound in (E) decays with $h$, and the result leaves the unrestricted total Mahler measure problem open.

I conducted this review at 2027-01-01T14:29 UTC as an isolated agent for Sheng Yin, the record author.
I had no role in developing the proof.
I checked the entire working version of [C1030 v2](../../claims/Yin_C_G1030_v2.md#statement) with SHA-256 `E447D65119F9E76265AFD5A08FD93F372F02A7F74322831118D47671F15C69F5`.
I formed my initial findings from the candidate and the relevant mathematical bodies of the fixed inputs with assessment histories withheld.
I then checked the applicable input decisions, source units and the relevant findings in R1086 and R1255.
I received no development dialogue or author defense.

### Normalization and the radial estimate

Den09, preprint 0905.0604v1, §1, pp. 1–2, supplies the natural logarithm and Haar probability convention.
The root sum follows from Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2).
Removing powers of $X$ preserves the boundary modulus and gives a nonzero center value.
Adding the interior corrections $\log(1/|\alpha|)$ with multiplicity to the log modulus at the center leaves $\log|c|+\sum_\alpha\log\max(1,|\alpha|)$.
Boundary zeros give integrable logarithms and zero correction.
The centered formula and boundary argument recorded in Hay59 cover this use despite the defects in the electronic Theorem 1 display.
The normalized height issue recorded in Den09 has no bearing on this total measure.

The entry at $(u_{j-1},u_j)$ is $(-1)^{u_{j-1}u_j}t_j^{u_j}$, and the trace imposes $u_0=u_{2h}$ in (1).
All exponents are positive, so each extreme coefficient comes from a single word.
The leading sign is $(-1)^{2h}(-1)^4=1$.
Complementation changes the adjacency count by $2h-2\sum u_j$ and preserves the sign from the four negative positions.
Thus $P$ is reciprocal, and the two exponent sums are $5h^2$ and at most $3h^2$.
Since $T(1)^2=2I_2$ and $T(-1)^4=-4I_2$, the product at one is $2^{h-2}(-4)I_2$, giving trace $-2^{h+1}$ even for $h=4$.
The sign change from $P(0)=1$ gives a root in $(0,1)$, reciprocity supplies a real root above one and finiteness supplies the least such root.
Its irreducible factor is noncyclotomic.

For $0<|X|<6^{-1/h}$ the determinants $-2t_j$ are nonzero and $|t_jw|<1/3$ for $|w|\le2$.
Thus $|(1-t_jw)/(1+t_jw)|\le(1+|t_jw|)/(1-|t_jw|)<2$, and the squared product also maps the closed disk strictly inside.
Trace zero would make that square a nonzero scalar fixing the boundary.
Reciprocity therefore gives the closed annulus in the candidate.

The monic rational factors are integral by integrality of their roots, and their constant terms divide one.
Every root of $Q$ is a nontorsion unit by irreducibility.
For $u_\alpha=\log|\alpha|$ the unit product gives $\sum u_\alpha=0$ and $\sum |u_\alpha|=2\mu$.
C855 v2, part A and (SC17), counts both embeddings at every complex place and requires no power stability of $Q$.
It gives $1/10\le d\sum u_\alpha^2\le 2d\mu\log(6)/h$, proving (2) and positivity.

### Residue multiplicities and truncation

Modulo two both signs disappear, giving (3).
Every residue has odd order $q$, so the separable polynomial $X^q-1$ gives a unique lift $\zeta$ of the same order among its roots.
For $a_j=2^{e_j}c_j$ with $c_j$ odd, $1+X^{a_j}=(1+X^{c_j})^{2^{e_j}}$ modulo two gives multiplicity $2^{e_j}$ exactly when $q\mid a_j$.
Monic factorization and reduction count the roots above $\xi$ even if $P$ has repeated factors.
Taking the $U$ entries first among the zeros assigns exactly $\min(k,\operatorname{mult}_\xi H_U)$ of them.
Summing this quantity over geometric residues gives the gcd degree, so the assigned interval count is $E_U$.

Both steps $2$ and $-2$ are invertible modulo odd $q>1$, so consecutive centers in an interval are $q$ apart.
The radius cap and the endpoint distances keep all blocks disjoint.
At $q=1$ every block has radius zero.
All interval signs are positive, the center argument is one, and symmetric delays sum to $2a_j$, so their arguments multiply to one.
Multiplication gives $T(A)T(1)T(B)=2T(AB)$, so each outward pair contributes a factor two and restores the center matrix.
At $X=\zeta+\pi Y$ with $\nu(\pi)=t>0$ the block constant has valuation at least $w$ entrywise, and every positive degree coefficient contains $\pi$.
Such $\pi$ exist for rational $t$ by taking roots of powers of two.
The entrywise lower bounds $\min(t,w)$ add under multiplication and survive taking the trace.

Dividing each polynomial by a coefficient of minimum valuation leaves nonzero reductions with nonzero product.
Thus the exact coefficient minimum adds on the linear factors $\zeta-\alpha+\pi Y$, giving $\min(t,x_\alpha)$ above $\xi$ and zero elsewhere.
For $k>0$ truncate at $t'=\min(t,w_k)$.
The omitted $s-k$ roots cost at most $(s-k)t'$, exactly the contribution of the omitted weights.
The first $k$ truncated weights are unchanged on returning to $t$, and the root sum can only increase.
This proves (5) for any selected submultiset, including $k=s$, $w_k=0$ and omitted roots equal to $\zeta$.
The cases $k=0$ and $t=0$ are immediate.

### One primitive orbit and the discriminant

For $i\in I$ the delay $a_i$ is odd, so separability of $X^{a_i}-1$ and its divisor factorization identify the roots of the reduced cyclotomic factor with exact order $a_i$.
No other delay is a multiple of $a_i$, since the initial delays are distinct and below $2a_i$ and the tail lies below $a_i$.
Thus every selected residue is simple and the orders distinguish the sets.
Both $h-i$ and $(a_i-1)/2$ are at least $i-1$, giving weight $i-1$ and hence $x_\alpha\ge i-1$ by (5).

Suppose $B(Q)>0$.
If two distinct conjugates collide under raising to $2^r$, transitivity sends the first to the root above a selected residue.
The transported equality forces equal reductions at the fixed place by injectivity of Frobenius, contradicting simplicity.
This argument needs no invariance of the place under the transporting automorphism.
The powered roots form one orbit of size $d$, giving monic integral irreducible $Q_r$ with $m(Q_r)=2^r\mu$ by the root formula.
Positivity of $\mu$ makes the measures distinct, so the product is squarefree.
Frobenius permutes the selected residues of each order, and raising a lift to $2^r$ gives the unique lift of the corresponding image.
Factoring the difference of powers preserves the lower valuation bound, so each unordered pair of indices supplies $B(Q)$ distinct root pairs whose differences have valuation at least $h/4-1$.

For a squarefree monic integer polynomial $F$ of degree $N\ge2$, the Vandermonde row norms are at most $\sqrt N\max(1,|z|)^{N-1}$.
The squared determinant modulus equals the absolute polynomial discriminant, which is at least $2^{\nu(\operatorname{disc} F)}$ by integrality and nonvanishing.
Taking half the logarithm gives (6) with upper bound $(N/2)\log N+(N-1)m(F)$ from Smy08, preprint math/0701397v2, §9, (33).
Each pair enters the valuation twice and all other terms are nonnegative.
Using $N=Kd$ and measure $(2^K-1)\mu$ gives the lower term $\binom K2(h/4-1)B(Q)\log2$ in (7) against this upper bound.
For large $h$, the stated $K$ has $2^K\le\log h$ and $K\asymp\log\log h$.
Since $d\le8h^2$ and $\mu\le1$, the upper bound is $O(Kd\log h)$, and division by a quantity of order $K^2h$ gives (A).
One selected orbit has length $f$ with $a_i\mid 2^f-1$, so $B(Q)\ge f\ge\log(a_i+1)/\log 2$ gives (B).
The zero count satisfies (A) directly, and $B(Q)\le d$, $d\ge1$ and $\log\log h>0$ cover the bounded range by adjustment of constants.

### Total weight and the count in one range

The roots of $Q(X^2)$ are simple because those of $Q$ are simple and nonzero.
A common root would admit a splitting field automorphism sending it to its square.
Iterating through the finite order of this automorphism would make the root torsion.
Thus the product is squarefree without assuming $B(Q)>0$.

At $\xi$ and $\xi^2$ the orders and multiplicities agree, giving identical assigned lists and lifts related by squaring.
For each $\alpha,\beta$ above these respective residues, factoring $\alpha^2-\zeta^2$ gives $\nu(\alpha^2-\beta)\ge\min(x_\alpha,x_\beta)$.
The $x_\alpha$ are finite rational numbers since the roots are algebraic and nontorsion.
Applying (5) first in $\beta$ at $x_\alpha$ gives $\sum_j\min(x_\alpha,w_j)$ as a lower bound for each $\alpha$.
Applying (5) in $\alpha$ at each $w_j$ then gives $\sum_{i,j}\min(w_i,w_j)$ in (8).
Its diagonal supplies the weight sum, also for $\xi=1$ where the resultant counts ordered pairs including $\alpha=\beta$.
Each pair used occurs once in $\prod_\alpha Q(\alpha^2)$, with any remaining valuations nonnegative.
The product discriminant contains the squared resultant times two nonzero integer discriminants.
For each pair of square roots of $\alpha$ the two contributions sum to $\log\max(1,|\alpha|)$, so (6) at degree $3d$ and measure $2\mu$ gives (9).

If $r\le w<2r$, then $r\le h$ by the interval lengths and either $q\le4r$ or the position lies within distance less than $2r$ of an endpoint.
A single $n\in N_r$ divisible by $q$ works for the entire class since $\zeta^n=1$.
Factoring $\alpha^n-1$ gives $\nu(\alpha^n-1)\ge x_\alpha$, so (5) at $2r$ gives a class sum at least $r$ times the number of counted entries.
Distinct classes use disjoint roots even for the same $n$, proving (11).

At each endpoint at most $2r$ delays of step $\pm2$ span at most $4r$ consecutive integers.
Adding the shifts from zero to $r-1$ uses at most $5r$ integers there, and the initial differences with the zero block use another $5r$.
Hence $s_r\le(5+10J)r$ and $\max A_r\le 6h+r\le7h$.
Each $n$ has at least $r$ distinct pairs $(a,a+n)$, and different differences use different pairs.
For each root the nodes $\alpha^a$ are distinct by nontorsion.
The product of absolute Vandermonde determinants over all embeddings equals $\prod_{a<b} R_{b-a}$ since the factors $\alpha^a$ disappear by the unit norm.
Every $R_n$ is a positive integer because $Q$ is integral and its roots are nontorsion, so $\log R_n\ge\nu(R_n)\log 2\ge0$.
The row at $a$ has norm at most $\sqrt{s_r}\max(1,|\alpha|)^{(s_r-1)a}$.
Taking logarithms therefore gives
$$
r^2 M_r\log 2\ \le\ r\sum_{n\in N_r}\log R_n
\ \le\ \frac{ds_r}{2}\log s_r+(s_r-1)\mu\sum_{a\in A_r}a .
$$
The second factor of $r$ on the left comes from the difference count applied to (11).
Using $\sum a\le7hs_r$ gives (10) uniformly, including $r=1$.

### Summation and unrestricted tails

Below $R$ the endpoint positions contribute at most $2JR\cdot6h$ interval entries.
For each other possible order $q\le\min(2R,6h)$, the spacing gives at most $(2h/q+J)q=O_J(h)$ entries.
This includes the zero weights from the intervals and gives $O_J(hR)$ before assignment.
At the other end (9) gives $W\ll d(\log(3d)+\mu)$, so the chosen $H$ makes $W/H\le\eta d/2$.
The dyadic tail of $\log(2r)/r$ converges, allowing $R_0$ to absorb the first terms of (10) within $\eta d/2$.
Rounding $\max(R_0,\mu)$ up to a power of two gives $R\ll_{J,\eta}1+\mu$ and $H/R\ll_\eta 1+\log(3d)$.
There are at most $O_\eta(\lambda_h)$ middle ranges by $d\le8h^2$, including the possibility of none.
Their second terms cost $O_{J,\eta}(h\mu\lambda_h)$.
Since $\lambda_h\ge\log\log12>0$, these estimates give (D) for every $\mu$, with $\eta\ge1$ immediate from $E_U\le d$.

If $\mu\to0$, (2) forces $d/h\to\infty$ and the degree ceiling forces $h\to\infty$.
Along a sequence with $B(Q)>0$, eventually $\mu\le1$ and (B) gives $h(1+\mu\lambda_h)/d\ll(1+\mu\lambda_h)/\log\log h\to0$.
Taking the upper limit in (D) for fixed $\eta$ before decreasing $\eta$ gives $E_U=o(d)$.
For $J=1$ the product $H_U$ uses the entire tail.

### Bounded alphabets and the final implications

Expanding the edge factors $1-2u_{j-1}u_j$ forces the bits in $V(S)$ to one.
Each incident vertex supplies $t_j$ once even for two selected edges, and each other bit supplies $1+t_j$ after summation.
All $t_j$ are units.
If all $\nu(1+t_j)<1/2$, the valuation increase over the empty term for any nonempty $S$ is $|S|-\sum_{j\in V(S)}\nu(1+t_j)>0$ by $|V(S)|\le2|S|$.
A unique minimum precludes cancellation.
Some position therefore satisfies $\nu(1+t_j)\ge1/2$, which gives $\nu(1-\alpha^{a_j})\ge1/2$ directly for a negative sign and by subtraction from two for a positive sign.

If $H_U(\xi)=0$, a witness in $U$ already supplies the required delay.
For a witness in a progression, $q\mid a_j$ and the difference quotient at the lift reduces to $a_j\xi^{a_j-1}\ne0$ by oddness.
Thus $x_\alpha\ge1/2$ and any $b$ in the outside alphabet divisible by $q$ works by factoring $\alpha^b-\zeta^b$.
The assumption $H_U(\xi)=0$ supplies such a $b$, and the argument allows even and repeated values.
The number of roots in these classes dominates the sum of the gcd multiplicities $d-E_U$.
Counting each such root once gives the lower side of (14) with the factor $(\log 2)/2$.

For the upper side I checked C147 v6, (1), at $M=1$, $a=b$ and every $K\ge2$.
On the unit circle the Vandermonde determinant on $1,z,\ldots,z^{K-1}$ gives $\prod_{j<K}|1-z^j|^{K-j}\le K^{K/2}$ with $j$ starting at one.
The polynomial with these factors has degree $D_K=K(K^2-1)/6$.
Applying the maximum principle to it and its reversal gives the extra factor $\max(1,|z|)^{D_K}$ everywhere.
Multiplication at $z=\sigma(\alpha^b)$ over the original $d$ embeddings costs $(dK/2)\log K+D_K b\mu$ in logarithms.
The factor $\Phi_1$ has weight $\sum_{j=1}^{K-1}(K-j)\ge K^2/8$, and all other absolute cyclotomic norms are positive integers.
This gives $\log R_b\le4d\log K/K+(4/3)b\mu K$ even when $[\mathbb Q(\alpha^b):\mathbb Q]<d$, since every smaller-field embedding occurs with its full multiplicity.
Summing over at most $B_0$ distinct $b\le3h$ proves (14).

Taking $8B_0\log K/(K\log2)\le1/4$ gives $d-E_U\le d/4+O_{B_0}(h\mu)$.
Adding (D) at $\eta=1/4$ absorbs half the degree and proves (C).
Only the interval counts depend on $J$.
The proof permits either direction, singleton intervals, adjacent disjoint intervals, and arbitrary ordering on $U$ with the four negative positions retained there.
At $h=4$ the tail consists of those four positions alone.

Together (2) and (C) imply $1\ll_{J,B_0}\mu+\mu^2\lambda_h$, yielding (E) by considering which term is larger and using the positive lower bound on $\lambda_h$.
For fixed $J,B_0$ and $\mu\to0$, division of (C) by $h\log\log h$ gives a vanishing upper bound since $\lambda_h/\log\log h\to1$.
Now (B) excludes even one primitive orbit eventually, proving (F).
The hypothetical count $B(Q)\gg h\sqrt{\log h}$ in (A) would require $d\gg h^2\log\log h/\sqrt{\log h}$.
The condition $d/h\to\infty$ alone has no such numerical implication.
Whether the distinguished factor must receive a primitive residue in that regime remains open in this argument, even for a constant tail.

### Scope of the supporting evidence

I checked the cited local source records for the precise conventions, statements and passages used above.
I found no unresolved source issue affecting these uses.
C1030 v1 supplies the construction at $L=h$, and C985 v1 supplies the projective method.
The present proof verifies its own matrix hypotheses.
The Gauss norm argument in C147 v322 uses only the integral domain property of the residue polynomial ring.
R1255 records the attribution of the underlying determinant estimate to the discussion in Dubickas, Section 3, printed p. 283.

I relied on the adopted C855 v2 unit bound at the scope of R1086.
At a reciprocal endpoint of degree $D$, let $E_2$ sum the squared positive parts of the logarithmic moduli.
Taking $s=1$ and $t=1/D$ in (SC14) and using (SC9) gives $0\le10E_2-1/(2D)$.
The squared logarithms sum to $2E_2$, giving (SC15).
In a descent step from $K=\mathbb Q(\alpha)$ to $L=\mathbb Q(\alpha^n)$ write $e=[K:L]$ and $f=[L:\mathbb Q(N_{K/L}\alpha)]$.
Each embedding of $L$ extends to $e$ embeddings with equal moduli of $\alpha$, and each conjugate of the norm occurs $f$ times over $L$.
Thus the square sum is multiplied by $e/f$ and the degree by $1/(ef)$, so the raw squared quantity is multiplied by $1/f^2\le1$.
At the nonreciprocal endpoint Cauchy–Schwarz and the accepted Smyth bound give $\mathcal M_2\ge2m\ge2\log\theta_0>1/\sqrt{10}$ for the real root $\theta_0>5/4$ of $x^3-x-1$.
This covers degree loss and both endpoint types without any concentration assumption.
I retained the earlier limits on the capacity identities, shifted Hankel criterion and Smyth input.
I did not re-audit the underlying analytic proofs, the 1971 proof or the original source editions.
This finding addresses the intermediate proof alone and selects no assessment or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1030 v2 construction](../../claims/Yin_C_G1030_v2.md#origin) | I checked the specialization and the scope of the question about the least real root greater than one. |
| [Finding](#finding) | [C1030 v2 statement](../../claims/Yin_C_G1030_v2.md#statement) | I checked all hypotheses, multiplicities, quantifiers and conclusions (A) through (F). |
| [Finding](#finding) | [Cyclic trace and annulus](../../claims/Yin_C_G1030_v2.md#roots) | I checked both extreme terms, reciprocity, the value at one, the disk exclusion and (2). |
| [Finding](#finding) | [Dyadic weights](../../claims/Yin_C_G1030_v2.md#weights) | I checked (3), the lift, even delays, the multiplicity list (4) and the gcd count. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G1030_v2.md#truncation) | I checked the two progression directions, block evaluation, coefficient valuations and passage to any factor in (5). |
| [Finding](#finding) | [Primitive orbits](../../claims/Yin_C_G1030_v2.md#powers) | I checked simplicity, degree preservation, differences of powered roots, (6), (7) and the orbit lower bound. |
| [Finding](#finding) | [Total weight](../../claims/Yin_C_G1030_v2.md#total) | I checked squarefreeness, both truncations, the resultant and the degree and measure in (8) and (9). |
| [Finding](#finding) | [One range of weights](../../claims/Yin_C_G1030_v2.md#scale) | I checked the choice of differences, disjoint counting and both determinant bounds in (10) through (12). |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G1030_v2.md#sum) | I checked the low and high weights, the dyadic count, uniformity in (D) and the order of the limits. |
| [Finding](#finding) | [Bounded alphabets](../../claims/Yin_C_G1030_v2.md#alphabet) | I checked (13), both signs, repeated and even delays, (14), absorption and the progression extension of (C), (E) and (F). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1030_v2.md#limits) | I checked the numerical implication of (A) and the remaining question for the distinguished factor. |
| [Finding](#finding) | [C1030 v1 construction](../../claims/Yin_C_G1030_v1.md#statement) | I compared the notation, signs and product order at full initial length. |
| [Finding](#finding) | [C985 v1 disk argument](../../claims/Yin_C_G0985_v1.md#product) | I checked the projective trace obstruction adapted to the new matrices. |
| [Finding](#finding) | [C855 v2 part A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the applicability of the universal raw bound to a nontorsion algebraic unit of the original degree. |
| [Finding](#finding) | [C855 v2 unit normalization](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17), the degree factors in norm descent and the scope of the two endpoint cases. |
| [Finding](#finding) | [C855 v2 argument](../../claims/Yin_C_G0855_v2.md#argument) | I checked how (SC9) and (SC14) give the reciprocal constant in (SC15) at the scope of R1086. |
| [Finding](#finding) | [C147 v322 finite Gauss norm](../../claims/Yin_C_G0147_v322.md#places) | I checked multiplicativity by reduction after scaling each polynomial. |
| [Finding](#finding) | [C147 v6 harmonic estimate](../../claims/Yin_C_G0147_v6.md#harmonic) | I reconstructed (1) at the first cyclotomic index with every original embedding retained. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded probability integral and natural logarithm for the cited preprint. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, monomial removal and boundary zeros. |
| [Finding](#finding) | [Hay59 U001 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded positive correction and boundary argument for (1.2) in the electronic edition. |
| [Finding](#finding) | [Smy08 U003 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant inequality (33) and its determinant proof for the two squarefree products. |
| [Finding](#finding) | [R1086 unit bound](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the scope and source limits of the independent finding supporting C855 v2 part A. |
| [Finding](#finding) | [R1255 determinant estimate](Yin_R_G1255_v1.md#finding) | I checked the original degree convention and the scope of the recorded Dubickas attribution for C147 v6. |
