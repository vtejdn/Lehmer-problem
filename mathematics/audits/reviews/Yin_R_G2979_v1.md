---
author: Yin
---

# Total multiplicity of a reciprocal sum at the L-th roots of unity

## Finding

At 2026-12-30T23:19 UTC I completed an isolated independent proof review for Sheng Yin of the entire working version of [C980 v16](../../claims/Yin_C_G0980_v16.md#statement), including (1)–(14) and the scope of the conclusion.
The SHA-256 of the full file was `B466AF74D2A177C6AEFC6FDFF1DEF3FA7BBA78011CD18C82E3E7AC571EE00C4A`.
I was the reviewing agent under author Yin and took no part in developing the proof.
The assignment supplied the fixed candidate, the research context, earlier adoption information and the issues to test.
I formed my initial findings from the candidate and the mathematical passages of its cited inputs before consulting their assessment records, prior review findings or source inspection accounts.
I received no prior verdict on this candidate or defense of its proof.

I find the proof complete for the stated absolute constants and all admissible data.
The large delay argument bounds each order by seven in its range.
The signed count controls the sum in the complementary range.
This finding covers the intermediate estimate only.

### The circle count and the two ranges

Since every parameter is nonzero and strictly inside the disk, $A$ has degree $D$ and has no zero on the closed disk, also for the empty product.
With $N=D+k+\ell$ and $Q=(1-\lambda z^k)A$, the reversal at degree $N$ is $z^\ell(z^k-\lambda)A^*$.
Thus $P$ has degree $N$, leading and constant coefficients one, and real coefficients.
The quotient of the reversal by $Q$ maps the circle to itself with winding number $D+\ell-k=N-2k$.
The numerator contributes the $D$ parameters with multiplicity and $\ell$ zeros at zero, and $Q$ contributes the $k$ roots of $z^k=1/\lambda$.
Common interior zeros cancel equally in the two counts.

At a circle zero $\xi$ of order $j$, the coefficient of $t^j$ in $P(\xi e^{it})/Q(\xi e^{it})$ is $(i\xi)^jP^{(j)}(\xi)/(j!Q(\xi))=-ia_\xi$ in the notation of C980 v2 (5).
Locally a nearby regular argument has one preimage of sign $\operatorname{sgn} a_\xi$ for odd $j$, and zero or two oppositely oriented preimages for even $j$.
These contributions sum to the winding number and each is at most one.
The specified roots account for at most $L$ distinct zeros and consume $M$ degrees, leaving at most $N-M$ other distinct circle zeros.
This proves $M\le L+2k$ even for nonpositive winding.
For $L=1$, the sole value $2(1-\lambda)A(1)$ is nonzero.

Failure of the simultaneous assertion for every positive integer $K$ gives one example per $K$ with $k\ge KL^2$, $1<\lambda<1+1/K$ and one order at least eight.
Consequently $L\ge2$, $k/L^2\to\infty$ and $s=\log\lambda\to0^+$, with no restriction on the growth of $D,\ell$ or the product $ks$.
I checked the following estimates along this sequence.

### Contact and the derivative bounds

Reality of $A$ pairs the parameters with their conjugates including multiplicities, so the denominators of the disk factors multiply to $A$.
Writing $w=z^k$ gives $-B_{1/\lambda}(w)=(\lambda w-1)/(w-\lambda)$, which verifies the sign of $v-u$ in the factorization.
At $z=\omega e^{it}$ the prefactor and $u$ are nonzero near zero and $z-\omega$ has derivative $i\omega$ there.
The analytic quotient $v/u$ is therefore $1+O(t^8)$, and its logarithmic derivative is $i(V-U)=O(t^7)$.
This gives all seven equalities for orders zero through six, including the odd orders.

Direct differentiation gives $zB_a'(z)/B_a(z)=(1-|a|^2)/|z-a|^2$ since $(z-a)(1-\bar a z)=z|z-a|^2$ on the circle.
The distance from $\omega e^{it}$ to $a_i$ gives the angle $t+\theta_i$.
The minus sign in $u$ contributes a constant phase, so $U^{(j)}(0)=k^{j+1}H_s^{(j)}(\phi)$.
The factor $z^\ell$ contributes $\ell$ to $V$.
Both angular grids in (6) follow from $\omega^L=1$ and $a_i^L>0$.

For $d=d_b$ and $y=1-\cos\theta$, the first ratio in (7) is $-\sin\theta/(d+y)$.
The second has numerator $2y(2-y)-(1-y)(d+y)=(3-y)y-(1-y)d$ over $(d+y)^2$.
For $y\ge2d$ the numerator is at least $y/2$ and the denominator at most $9y^2/4$.
At zero the first ratio vanishes and the second is $-1/d$.
At any nonidentity $q$-th root, $y\ge2\sin^2(\pi/q)\ge8/q^2$ gives $|y'|/(d+y)\le q/2$ and $|y^{(r)}|/(d+y)\le q^2/8$ for $r\ge2$.
Applying the product rule to $(d+y)H_b$ at order $j$ thus bounds every term with $r\ge1$ derivatives on $y$ by a constant times $q^r q^{j-r}H_b$ after division by $d+y$ and induction.
This proves (8) through order six with constants independent of $b$.
Positivity and the sign at zero give exactly the one-sided second derivative bound in (9).

If $\phi\ne0$ and $y(\phi)\ge2d_s$, then $U''(0)/U(0)\ge k^2/9$ since $y\le2$.
In the remaining nonzero case, eventually $y<1$ and $d_s+y<1$, so $|\sin\phi|\ge\sqrt y\ge\sqrt8/L$ and $|U'(0)|/U(0)\ge\sqrt8\,k/L$.
The first case contradicts (9) by $k/L\to\infty$ and the second by $k/L^2\to\infty$, using (5) and $V(0)=U(0)>0$ in both.
Hence eventually $\omega^k=1$.

### The remainder and the centered terms

For $h=s/k$ the product preceding (10) has numerator $z^k-e^{-s}$ and denominator $1-e^{-s}z^k$ before taking argument derivatives.
Rotation by $\omega$ permutes the factors' centers and changing the sign of the grid index preserves their sum.
The centered term has value $p_0=\coth(h/2)\sim2k/s$.
Subtracting the two expansions of the hyperbolic cotangent gives $R_0=s(k-1/k)/6+O(ks^3)\sim ks/6$ and $R_0/p_0\sim s^2/12$.
These are relative estimates even if $ks\to0$.

For each remaining term $d_h=O(s^2/k^2)\le y/2$ eventually, by $y\ge8/k^2$.
All their second derivatives are positive and (8) gives the upper bounds in (11).
For the first term $y\le2\pi^2/k^2$, hence $H_h(2\pi/k)\ge hk^2/(3\pi^2)=ks/(3\pi^2)\ge R_0/\pi^2$ eventually.
Its second derivative is at least $k^2/(9\pi^2)$ times its value by (7).
Thus $R''(0)\ge k^2R_0/(9\pi^4)$ eventually.

The even average defining $S_j$ removes all odd powers without imposing symmetry on $E$.
Writing $G_r=G^{(r)}(0)$, I obtain from $t^2=4x+4x^2/3+32x^3/45+O(x^4)$ the coefficients
$$
 S_0=G_0,\qquad S_1=-2G_2,\qquad
 S_2=\tfrac23(G_2+G_4),\qquad
 S_3=-\tfrac{16}{45}G_2-\tfrac49 G_4-\tfrac4{45}G_6 .
$$
This verifies (12) and equality of all four coefficients by (5).
Since $y(t)=2x$ and $p^2-1=2/d_b$ for $p=\coth(b/2)$, each centered term contributes $p(p^2-1)^j$, with the constant term represented by $\ell$ copies of $p=1$.

The mass identity gives $E_0\le p_0+R_0$ and $\sum p\le p_0+R_0$.
As $k/p_0,L/p_0\to0$, the error $O(k^2R_0+L^2E_0)$ in the first moment is $o(p_0^3)$.
Adding back $\sum p$ gives $\sum p^3\sim p_0^3$.
The maximum exists because $\ell\ge1$, and $\sum p^3\le p_1^2(p_0+R_0)$ together with $p_1\le p_0+R_0$ forces $p_1/p_0\to1$.
Removing one occurrence leaves total mass $o(p_0)$ including $E_0$, so all remaining $p$ are at most $p_0/2$ eventually.
This also rules out persistent examples with only the constant terms centered at zero.

### The two tests and the quantifiers

In $F=1-\alpha Y+\beta Y^2$, the two denominators are asymptotic to $p_0^2$, giving $\alpha=O(p_0^{-2})$ and $\beta=O(p_0^{-4})$.
Both tests vanish at the two selected parameters even if they coincide.
Each remaining $Y_p$ lies between zero and $p_0^2/4$, so each factor of $F(Y_p)$ is at least $1/2$ eventually.
For $(G,q)=(E,L),(R,k)$, the correction to $S_0$ is $-\alpha S_1+\beta S_2$ and the correction to $S_1$ is $-\alpha S_2+\beta S_3$.
By (12) these are $o(1)G(0)$ and $o(1)q^2G(0)$ respectively, including $E=0$.
The first test bounds $E_0/2$ by $2R_0$.
The second has nonnegative contributions from the remaining centered terms, so its value on $V$ is at least $-C_*L^2R_0$ by (8).
Its equal value on $U$ is $-2R''(0)+o(k^2R_0)\le-c_*k^2R_0$ for an absolute $c_*>0$.
This contradicts $R_0>0$ and $k/L\to\infty$.

It follows that one absolute integer $K$ works simultaneously for the delay and parameter thresholds.
Taking $\eta=1/K$, the range $k\ge KL^2$ gives $M\le7L$ and the entire range $1\le k<KL^2$ gives $M\le L+2k\le(1+2K)L^2$.
Thus $C=\max\{7,1+2K\}$ works independently of every input, including repetitions, arbitrary positive delays and growing $L$.
Only the implication $\omega^k=1$ at a putative high contact was needed, with no divisibility assumption relating $L$ and $k$.

### Input evidence and limits

I checked the signed count directly at the real summand in C980 v2 and traced the local degree calculation through C961 v1 and C147 v142.
The special root counts of those examples play no role here.
C980 v1 supplies the construction, v9 illustrates the single factor derivative and v15 provides the comparison at minus one.
I checked the earlier findings listed below only for those interfaces.
The strategy and Task references in the origin section identify the motivation.

For source completeness I checked the GMR18 unit's recorded readings of Garcia, Mashreghi and Ross, arXiv:1512.05444v2, printed page 14, (7.2)–(7.3).
They confirm the conjugate in the denominator, multiplicities of interior zeros and the positive boundary sum, which is invariant under a constant phase.
I verified the formula locally and used the recorded passage evidence for attribution without a fresh inspection of the original paper.
I found no unresolved source issue for this proof.

The estimate concerns exact zeros on the specified grid.
The proof uses the angle grid for its uniform bound independent of $k$.
It leaves open the corresponding uniform estimate for unrestricted angles, separation of $\lambda$ from one for integral outputs and a Mahler measure gap.
This review makes no Task determination and covers no subsequent integral test or later revision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0980_v16.md#origin) | I distinguished the construction and earlier endpoint comparison from the present inputs. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0980_v16.md#statement) | I checked all hypotheses of (1) and the uniform total order bound (2). |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0980_v16.md#crossing) | I checked the winding count, (3), the case of one grid point and the quantifiers in (4). |
| [Finding](#finding) | [Angular derivatives](../../claims/Yin_C_G0980_v16.md#angles) | I checked the complex factors, signs, multiplicity and derivatives through order six in (5)–(6). |
| [Finding](#finding) | [Derivative bounds](../../claims/Yin_C_G0980_v16.md#bounds) | I checked (7)–(9) and the exclusion of both ranges of nonzero image angle. |
| [Finding](#finding) | [Remainder](../../claims/Yin_C_G0980_v16.md#remainder) | I checked the factorization, mass asymptotics and derivative constants in (10)–(11). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0980_v16.md#moments) | I checked the even coefficients, (12)–(13) and concentration in one centered term. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0980_v16.md#tests) | I checked both cancellations, (14), positivity and the contradiction with the same absolute thresholds. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0980_v16.md#limits) | I checked the role of the angle grid and the restriction to exact orders. |
| [Finding](#finding) | [C980 v1](../../claims/Yin_C_G0980_v1.md#construction) | I compared the reciprocal sum and the two delays in (1). |
| [Finding](#finding) | [C980 v2 notation](../../claims/Yin_C_G0980_v2.md#minimum) | I checked the degree convention for reversal and the real reciprocal target. |
| [Finding](#finding) | [C980 v2 crossing](../../claims/Yin_C_G0980_v2.md#crossing) | I checked (5)–(6) for arbitrary contact orders and the summand without circle zeros. |
| [Finding](#finding) | [C961 v1](../../claims/Yin_C_G0961_v1.md#crossings) | I checked the local degree argument used in C980 v2. |
| [Finding](#finding) | [C147 v142](../../claims/Yin_C_G0147_v142.md#sign) | I checked the regular value displacement underlying the signed count. |
| [Finding](#finding) | [C980 v9](../../claims/Yin_C_G0980_v9.md#rational) | I checked the positive argument derivative of one disk factor. |
| [Finding](#finding) | [C980 v15](../../claims/Yin_C_G0980_v15.md#crossing) | I compared the real endpoint argument and its different order threshold. |
| [Finding](#finding) | [GMR18 unit](../literature/GMR18/Yin_U001.md#gmr18-u001) | I checked the recorded arXiv v2 normalization and page 14 formulas (7.2)–(7.3). |
| [Finding](#finding) | [GMR18 formula](../literature/GMR18/Yin_U001.md#original-blaschke-author-reading) | I checked the phase convention, multiplicity and Poisson sum. |
| [Finding](#finding) | [GMR18 passage check](../literature/GMR18/Yin_U001.md#original-blaschke-reviewer-reading) | I checked the recorded edition and conjugate denominator inspection. |
| [Finding](#finding) | [R2682](Yin_R_G2682_v1.md#finding) | I checked the coverage of the original construction. |
| [Finding](#finding) | [R2683](Yin_R_G2683_v1.md#finding) | I checked the earlier verification of the signed count in C980 v2. |
| [Finding](#finding) | [R2481](Yin_R_G2481_v1.md#finding) | I checked the scope of the local degree calculation in C961 v1. |
| [Finding](#finding) | [R1396](Yin_R_G1396_v1.md#finding) | I checked the earlier inspection of the critical value in C147 v142. |
| [Finding](#finding) | [R2690](Yin_R_G2690_v1.md#finding) | I checked the earlier use of the positive angular derivative in C980 v9. |
| [Finding](#finding) | [R2976](Yin_R_G2976_v1.md#finding) | I checked the earlier scope at minus one in C980 v15. |
