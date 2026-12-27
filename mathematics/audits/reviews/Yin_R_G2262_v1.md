---
author: Yin
---

# Independent review of the complement bound and radicals of units in a fixed field

## Finding

I found no mathematical gap in the full statement and argument of [C938 v3](../../claims/Yin_C_G0938_v3.md#statement).
The complement bound is uniform in the block and the partition, and the exceptional prime count holds for each fixed field and fixed measure budget coefficient.
The result gives no absolute gap for the measure of an individual factor.

I reviewed the working file for Sheng Yin at 2026-12-27T05:14 UTC as an isolated agent with no role in proof development.
The SHA-256 digest of the entire file was `0076C7028DAE5C6653815039D1D7BC66E972704E48CE0FC78A0E88F33D7A6EDD`.
The assignment identified the checks and mentioned the adoption and updated attributions of v2.
I formed my initial findings from the candidate and the relevant mathematical statements and arguments with assessment histories excluded.
I checked the determinant independently from its general statement before reading the proof stored after the history in C230 v1.
I then compared the relevant fixed decisions, review findings and source evidence.
I received no proof development discussion or author defense.
This review covers the intermediate claim at the specified digest and makes no Task decision.

### The determinant and its leading constant

Monicity preserves the degrees of factors on reduction, so the simple nonzero roots modulo $p$ exclude repeated and zero roots in characteristic zero.
For $p\nmid d$, reduction of $\Phi_{dp^a}$ gives $\bar\Phi_d^{\varphi(p^a)}$ by cyclotomic factorization and Frobenius.
Positive $a$ would force repetition since $p$ is odd.
For $a=0$, separability of $T^d-1$ gives exact order $d$, which must divide $N$.
Thus $E$ divides $T^N-1$, equality holds when $s=0$, and cancellation gives $\bar C=\bar U\bar R$ for $C=(T^N-1)/E$.
Every order represented in $\bar C$ occurs there in full.

Assume $s>0$.
The case $r=0$ gives $m(R)=0$ directly.
For $r>0$, evaluation of $C-UR=pH$ at the roots of $R$ gives the factor $p^r$ times the nonzero integer $\operatorname{Res}(R,H)$ because $R$ and $C$ are coprime.
For the indices $d$ of the cyclotomic factors of $C$, the degrees $\varphi(d)$ sum to $s$.
The cyclotomic discriminant formula subtracts at most $\sum_{q\mid N,\ q\ {\rm prime}}\log q/(q-1)$ per degree from $\log d$, including zero loss at $d=1$.
Cross resultants have absolute value at least one.
Convexity of $x\log x$ on at most $\tau(N)$ summands and $d\ge\varphi(d)$ give (4).
For each $\epsilon>0$, the bounds $a+1\le q^{\epsilon a}$ and $1/(q-1)\le\epsilon$ hold for every sufficiently large prime $q$ and all $a\ge0$.
The finitely many smaller primes contribute bounded errors to both logarithmic estimates since $\sup_a(a+1)q^{-\epsilon a}<\infty$.
This proves $D_N=o(\log p)$ independently of the chosen indices.

At each node the column of index $j$ evaluates the coefficient of degree $j$ in the Taylor expansion.
In the ordinary Vandermonde with the copies separated by offsets $0,\varepsilon,\ldots,(b-1)\varepsilon$, the lowest possible total degree in the offsets uses the distinct indices $0,\ldots,b-1$.
The within-node Vandermonde factors cancel on the two sides, leaving each cross difference to the product of the multiplicities with no factorial.
The three exponents on the absolute discriminants of $C,R$ and the absolute resultant are therefore $k^2/2,1/2,k$.
The $C$ columns contribute at most $sk^2\log n/2$ to the log of the product of norms because $\sum_{j<k}(j+1/2)=k^2/2$.
The simple $R$ columns contribute at most $r\log n/2+(n-1)m(R)$.
Since $|\operatorname{disc}R|\ge1$, Hadamard's inequality gives
$$
\frac{n-1}{ks}m(R)\ge
\frac rs\log p-\frac k2\left(D_N+\log\frac ns\right)
-\frac{r}{2ks}\log n .
$$
Increasing the left coefficient to $1+1/k$ preserves the inequality since $m(R)\ge0$.
Using $r\le s$ and $n/s\le k+1$ now gives (5).
The stated floor tends to infinity and satisfies $kD_N/\log p\le\sqrt{D_N/\log p}$ and $k\le\sqrt{\log p}$.
Thus $k\log(k+1)$ and $\log n/k$ are $o(\log p)$ since $n\le(k+1)p$.
Dividing by $1+1/k$ costs at most another $\log p/k$ on the main term.
This proves (1) even for bounded $s$ or vanishing $r/s$.
With $U=1$, additivity gives $m(Q)=m(R)$, and $T^N+p-1$ has every root outside the unit circle and measure $\log(p-1)$.

### The reduced radical and its torsion

In the logarithmic unit lattice of $L$, the complex weight two counts both embeddings of a pair.
The sum of positive coordinates equals $[L:\mathbb Q(u)]m(u)$, and the sum of all coordinates vanishes.
The box of radius $DM$ therefore contains all the required vectors.
Separation and the kernel of size $w_L$ give (6) since $r_1+r_2\le D$ and $M\ge1$.
Taking the minimum of one and the positive measures at most one among units of $L$ gives a positive $\delta_L$.
If there is no nontorsion unit, a power in the unit group forces torsion, so $U=1$ and the exceptional set is empty.

For an eligible root $z$, integrality of a power and of its inverse gives integrality of $z$ and $z^{-1}$.
The removal of $E$ excludes torsion.
Minimizing the degree among admissible powers gives $\mathbb Q(z^{vn})=K$ for every $n\ge1$ by inclusion and minimality.
The unit $z^v$ belongs to $\mathcal O_K^\times$.
Dividing its nonzero integral coordinate vector modulo torsion by the positive gcd $g$ gives a primitive class with a coordinate functional taking value one on it.
For a representative $\alpha$ we have $z^v=\xi\alpha^g$ with $\xi\in\mu(K)$.
Since $(\alpha^n)^{gw_K}=z^{vnw_K}$, every $\alpha^n$ generates $K$.
A torsion quotient of distinct conjugates would contradict this by identifying two embeddings on such a generator.

Dividing $v,g$ by $f=\gcd(v,g)$ gives coprime $b,a$ and $\zeta=z^b/\alpha^a$ with $\zeta^f=\xi$.
The twist may lie outside $L$.
Writing $H=\mathbb Q(z)$ and $c=\operatorname{ord}\zeta$, the equality $z^{bc}=\alpha^{ac}$ gives $K\subset H$.
The norm to $K$ modulo torsion gives $b[N_{H/K}z]=a[H:K][\alpha]$ in additive unit coordinates.
The primitive coordinate forces $[H:K]=bj$.
Summing positive logarithms over embeddings of $H$ gives $b\,m(z)=a[H:K]m(\alpha)$, hence $m(z)=ajm(\alpha)$.

Over $K_c=K\mathbb Q^{\rm ab}$ the splitting group of the binomial acts on $z$ by the subgroup $\mu_\ell$ of $\mu_b$ with $\ell=[K_c(z):K_c]$.
Consequently $\gamma=z^\ell$ belongs to $K_c$, and for $h=b/\ell$ its power $\gamma^{hc}=\alpha^{ac}$ generates $K$.
The degree of $z$ over $\mathbb Q(\gamma)$ is at least $\ell$ by base extension to $K_c$ and at most $\ell$ by its binomial.
This proves the exact substitution and $e=[K:\mathbb Q]hj$.

For the remaining denominator, remove an $h$th root of $\zeta$ from $\gamma$ in $K_c$ and apply Bézout to $a,h$ to obtain $w\in K_c$ with $w^h=\alpha$.
For $\sigma$ over $K$ put $z_\sigma=\sigma(w)/w$ and let $c_\sigma$ describe its action on $\mu_h$ by exponentiation.
Commutativity gives $z_\tau^{c_\sigma-1}=z_\sigma^{c_\tau-1}$, so $w^{c_\sigma-1}/z_\sigma$ is fixed by every $\tau$.
Its $h$th power is $\alpha^{c_\sigma-1}$, and the primitive coordinate in $K$ forces $h\mid c_\sigma-1$.
Hence $\mu_h\subset K$ and $h\mid w_K$, including the trivial case $h=1$.
It follows that $e\le Dw_Lm(z)/\delta_L$ and $u=\alpha^a$ has measure $a m(\alpha)=m(z)/j$ by preservation of degree.
Finally $\zeta=\gamma^h/u$ lies in $\mathbb Q(\gamma)$, so $\varphi(c)\le e$.
In $\varphi(n)^2/n$ the only prime power contribution below one is $1/2$ from $2^1$, giving $c\le2e^2$.

### Residual orders and the uniform count

The ring generated over $\mathbb Z$ by $z$ and the conjugates of $u$ is finite as a module by integrality.
It cannot contain $1/p$, so a maximal ideal above $p$ gives a common reduction into a finite field.
All the units remain nonzero.
The positive-degree divisor $\overline{P_z}$ of $\bar C$ is squarefree, so its expression as $\overline{P_\gamma}(T^\ell)$ forces $p\nmid\ell$.
If $y^\ell$ has order $t=\operatorname{ord}\bar\gamma$, then it and $\bar\gamma$ each generate the full group of $t$th roots because each supplies $t$ distinct powers.
An exponent taking $y^\ell$ to $\bar\gamma$ is a unit modulo $t$, with exponent one available for $t=1$.
The Chinese remainder theorem preserves this choice modulo $t$ while imposing residue one at every prime divisor of $\operatorname{ord}y$ coprime to $t$.
The resulting power of $y$ has the same order as $y$ and belongs to the roots of $\overline{P_z}$.
The complete orders in $\bar C$ therefore include $y$ itself even when first chosen in the algebraic closure.
The $\varphi(t)$ disjoint fibers each have $\ell$ distinct roots, regardless of common factors of $\ell$ and $t$.
Thus $\ell\varphi(t)\le s$ and $t\le2(s/\ell)^2=2(e/\theta_z)^2$.

Reducing $u^c=\gamma^{hc}$ gives $\bar u^{ct}=1$ even if $p\mid c$.
One factor of the integer norm vanishes modulo $p$ in the common reduction, and the norm is nonzero in characteristic zero by nontorsion.
This works for arbitrary $L$ without a splitting assumption.
The bounds on $c,t$ give $q=ct\le4e^4/\theta_z^2$.
Since $\sum_z m(z)\le M$ and $\sum_z\theta_z\ge\eta>0$, some factor has $\theta_z\ge\eta m(z)/M$.
For that factor the bound becomes $4A_L^4M^2m(z)^2/\eta^2\le4A_L^4M^4/\eta^2$.

In the norm of $u^q-1$, each conjugate of $u$ contributes $[L:\mathbb Q(u)]$ factors, even if powering identifies distinct conjugates.
The logarithmic cost per norm is at most $D\log2+q[L:\mathbb Q(u)]m(u)$.
With the cutoff $Y$ in the proof, summing over all eligible units and exponents costs $O_L(M^D(Y+MY^2))=O_L(M^{D+9}\eta^{-4})$.
A positive integer with this logarithmic bound has at most that order of distinct prime divisors.
For $X\ge3$, $M=\max(1,B\log X)$ and $\eta=1/\log X$ cover every witness for every exceptional prime up to $X$ in a single product.
The exponent is $D+9+4=D+13$.
Outside this set at the stated budget, $r/s>1-1/\log p$ yields (3).

### Splitting and source scope

BV19b U001 records the correction of Lemma 6 on page 4 of arXiv:1810.13363v2 for a fixed finite Galois extension and a fixed nonzero nontorsion algebraic integer.
Its zero-density assertion concerns primes admitting a degree-one prime above them with nonzero reduction of order at most $\sqrt{p/\log p}$.
The proof here adapts the product argument directly, excludes torsion and includes the embedding multiplicity.
It needs no uniform version of that lemma.
The separate inputs in the discussion of Theorem 4(b) implying (a) are positive natural density among primes for complete splitting in the fixed Galois closure and $\pi(X)\gg X/\log X$.
I accept those inputs at that scope.
The polynomial $P$ fixes precisely this closure, and (2) removes $o(\pi(X))$ primes for fixed $L,B$.
Excluding two and the prime divisors of the discriminant preserves infinitude.
The distinct nonzero reductions give $\bar P\mid T^N-1$, and lifting the monic quotient works also for quotient one.
A common denominator followed by the order of the torsion multiplier puts the specified products of rational powers in the unit group of $L$ after powering.
The constants can vary with $L$, so this argument leaves the case of varying record fields open.

I checked the source statements and attributions against the local evidence listed below without reauditing the original external proofs.
The attribution issue in [R2258](Yin_R_G2258_v1.md#finding) concerned the earlier reviewed bytes of v2.
Mil22, Theorem 5.1 and Remark 5.2, and Wal05, §4, Propositions 1 and 2, identify the results in the current text.
The integral parameter in v2 avoids finitely many zeros of the differences of embedding polynomials.
The elementary prime divisor argument and specialization there give infinitude, with the density input supplied separately above.
I found no remaining source issue affecting these uses.
I compared the [self-review of C230](Yin_R_G0515_v1.md#current-finite-confluent-finding), the [review of the descent](Yin_R_G0562_v336.md#cyclotomic-radical-compression-review) and the [review of the minimal field comparison](Yin_R_G0562_v912.md#finding) only at the interfaces checked here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C938 v3 statement](../../claims/Yin_C_G0938_v3.md#statement) | I checked the total measure, both uniform bounds, sharpness and the fixed-field quantifiers. |
| [Finding](#finding) | [Reverse comparison](../../claims/Yin_C_G0938_v3.md#origin) | I checked the comparison with the earlier block and factor-count bounds and the scope of the original question. |
| [Finding](#finding) | [Cyclotomic multiplicities](../../claims/Yin_C_G0938_v3.md#confluent) | I checked the complete orders, resultant, discriminant, determinant, constants and uniform choice of multiplicity. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0938_v3.md#compression) | I checked the lattice count, minimal field, primitive unit, reduced exponents, arbitrary torsion and (7). |
| [Finding](#finding) | [Residual orders](../../claims/Yin_C_G0938_v3.md#orders) | I checked common reduction, all fibers, order preservation and the nonzero norm in (8) and (9). |
| [Finding](#finding) | [Exceptional primes](../../claims/Yin_C_G0938_v3.md#exceptions) | I checked the choice of factor, cutoff, embedding counts, simultaneous product and exponent in (2). |
| [Finding](#finding) | [Splitting primes](../../claims/Yin_C_G0938_v3.md#splitting) | I checked the fixed closure, density comparison, lift and limits for varying fields. |
| [Finding](#finding) | [C938 v2 statement](../../claims/Yin_C_G0938_v2.md#statement) | The coefficient parametrization gives exactly the monic blocks used here. |
| [Finding](#finding) | [C938 v2 divisors](../../claims/Yin_C_G0938_v2.md#cyclotomic) | I checked squarefreeness, nonvanishing, exact orders and the conclusion $E\mid T^N-1$. |
| [Finding](#finding) | [C938 v2 block bound](../../claims/Yin_C_G0938_v2.md#block) | I checked (6), the estimates following (7) and the earlier leading constant for comparison. |
| [Finding](#finding) | [C938 v2 individual factors](../../claims/Yin_C_G0938_v2.md#universality) | I checked the reduction criterion, elementary infinitude argument and monic lift for the prescribed factor. |
| [Finding](#finding) | [C230 v1 equation (2)](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | I checked the general identity for distinct nodes and arbitrary positive multiplicities with divided derivatives. |
| [Finding](#finding) | [C345 v336 equation (1)](../../claims/Yin_C_G0345_v336.md#statement) | I checked the input hypotheses and the translation of its substitution exponent to $\ell$. |
| [Finding](#finding) | [C345 v336 relative norm](../../claims/Yin_C_G0345_v336.md#norm) | I checked the field inclusion, primitive coordinate, divisibility and total measure ratio for the external twist. |
| [Finding](#finding) | [C345 v336 abelian descent](../../claims/Yin_C_G0345_v336.md#descent) | I checked the degree equalities, exact polynomial identity and the proof that $h\mid w_K$ by the action on roots of unity. |
| [Finding](#finding) | [C345 v336 order estimate](../../claims/Yin_C_G0345_v336.md#finite) | I checked the field containing the twist and the totient inequality including orders one and two. |
| [Finding](#finding) | [C345 v771 minimal field](../../claims/Yin_C_G0345_v771.md#prior) | I compared the choice of a primitive direction and the reduced fraction with the local unit construction. |
| [Finding](#finding) | [L450 v1 unit direction](../../ledger/Yin_L_G0450_v1.md#unit-ray-saturation) | I checked the fixed-seed factor count and the relative norm convention used for comparison. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the logarithm, leading coefficient, multiplicities, height conversion and zero-measure characterization. |
| [Finding](#finding) | [Con26 U002](../literature/Con26/Yin_U002.md#con26-u002) | I checked the full rings of integers of $L$ and $K$, complex weights, discrete image and torsion kernel. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic factorization, irreducibility and degree of the field generated by the twist. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | I checked the absolute polynomial discriminant used in C938 v2 via the power basis and the corrected source attribution. |
| [Finding](#finding) | [BV19b U001 Lemma 6](../literature/BV19b/Yin_U001.md#corrected-lemma-6-and-its-proof) | I checked the fixed field and element, nontorsion correction and repeated embeddings in the product of norms. |
| [Finding](#finding) | [BV19b U001 Theorem 4](../literature/BV19b/Yin_U001.md#theorem-4b-implies-a) | I checked precisely the fixed-closure splitting density and the lower bound for the number of primes. |
| [Finding](#finding) | [Mil22 simple extension](../literature/Mil22/readme.md#simple-extension) | I checked the attribution on printed page 78 and the separate local choice of an integral parameter. |
| [Finding](#finding) | [Wal05 splitting](../literature/Wal05/readme.md#splitting) | I checked the attribution of the prime divisor and complete splitting statements on printed pages 387–388. |
| [Finding](#finding) | [Mat96 U001 Lemma 4](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the source convention for the divided derivatives in C230 v1 after transposition. |
| [Finding](#finding) | [C904 v19 reduction](../../claims/Yin_C_G0904_v19.md#progression) | I compared the cyclotomic reduction identity used in C938 v2 with the direct Frobenius calculation. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the ordinary Vandermonde bound in the earlier whole-block comparison. |
| [Finding](#finding) | [Con26c U001](../literature/Con26c/Yin_U001.md#con26c-u001) | I checked the prime-field cyclicity scope against the direct count of roots of unity used here. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the logarithmic normalization and unrestricted degree in the polynomial question. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the original unrestricted positive-gap question with the fixed-field conclusion. |
