---
author: Yin
---

# Independent review of the torsion grid and its exceptional cosets

## Finding

At 2026-12-30T13:47 UTC I found **no mathematical gap** in the [statement of C904 v324](../../claims/Yin_C_G0904_v324.md#statement) or its argument through the trace specialization.
The guaranteed exceptional set can contain roots of the retained multiplicity.
Requiring exactly the nonzeros can force arbitrarily many cosets.
This finding concerns the intermediate Claim alone and makes no Task assessment.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire 19,236-byte working file `mathematics/claims/Yin_C_G0904_v324.md` at SHA-256 `F26864035610A2FFB38DD346C03013E467916B472EA4B617D3B68E336836FBBD`.
The delegation supplied the problem scope, review questions and startup facts, including the adoption of v318.
I formed my initial findings from the candidate and the relevant mathematical bodies of its inputs with assessment histories withheld.
For C262 v2 the initial cut exposed the rational relation statement, and I then checked the cited proof located beyond its history.
I checked the relevant input decisions, source evidence and prior review coverage after forming the initial findings.
I used no development dialogue or author defense.

### Height and torsion equations

For the univariate pair $(V,1)$ the local maxima agree with those of $(1,V)$ at every place, with every embedding counted and the sums divided by $D$.
In particular $H\ge0$, and clearing negative exponents by a common monomial preserves the height.
In C904 v284 (2) the numerator is $A$ and the multiplying factor on $V$ is $B$.
Both are nonzero over $K$ and their total term count is bounded by the stated $s$, since $2/\epsilon$ in v284 (3) equals $2\exp(16(H+2))$.
In the one-variable argument division acts triangularly on the retained rows with diagonal $e^{-L_\sigma}$, so full rank would give a nonzero determinant with mean log modulus per transformed row at least $-(H+1)$ by the product formula.
The row norm bound gives at most $\tfrac18\log\epsilon+\tfrac12\log 2<-(H+1)$, forcing a relation over $K$ on at most $2|S|\le s$ terms before cancellation.

I accept the counting theorem at the statement and normalization depth recorded in Eve99 U001 for the author manuscript, (1.1) on p. 1, the theorem on p. 2 and (2.1) on pp. 2–3.
In a minimal block of size $b\ge2$ division by $-c_{j_I}z^{e_{j_I}}$ leaves $b-1$ torsion ratios with fixed nonzero complex coefficients $-c_j/c_{j_I}$.
A zero subsum among them violates minimality, and a proper zero subsum containing the base has a nonempty zero complement.
Thus the theorem counts at most $b^{3b^2}$ normalized tuples, including the case $b=2$.
It requires no uniform bound on the orders of the ratios.

The map to the least index in each block determines the partition, so at most $t^t$ partitions occur.
Since $\sum_I |I|^2\le t^2$, the product of the tuple counts is at most $t^{3t^2}$.
Each consistent list forces every block sum to vanish.
Distinct exponents give a nonzero difference, hence a torsion solution whenever the system is consistent, and division by one solution gives exactly the group for the positive gcd of the differences.
This proves the bound $C_t$, with the empty zero set for a monomial.
The same division gives the intersection rule even for translated grids.

Clearing all denominators together makes the values at any torsion point algebraic integers, since negative powers are units there.
For the last nonzero value $P_i(z)$ the product of all complex images is a nonzero integer, so one embedding of $K(z)$ gives modulus at least one.
The coefficient sum bound $U$ works for every earlier value at that same embedding.
The positive gap $M^i-U(M^i-1)/(M-1)>0$ also covers $i=0$.
This proves both directions of the simultaneous zero test with a single integer $M$ independent of $z$.
A nonzero member misses some torsion point, so the combination is nonzero and uses only the original support union.

### Orders and quantitative restriction

At nonzero points the triangular derivative matrix has diagonal $z^j$.
The operator isolating one exponent acts on its monomial by the product of the nonzero exponent differences, also for negative exponents.
Thus $a_z<s_A$ and $b_z<s_B$, and $A=VB$ gives the exact difference $a_z-b_z$ even at common zeros.
At most $s^2$ positive layers of weight less than $s$ account for $k$, so one exact pair occurs at least $k/s^3$ times.
Its lower order conditions include $A$ and allow the second list to be empty when $b=0$.
Euler derivatives introduce no exponents.
The simultaneous count therefore covers the lower order set by at most $C_s$ grids, one containing at least $k/(s^3C_s)$ points of the exact pair even with overlap.
Choosing $y$ among these points keeps both test derivatives nonzero there throughout.

For a divisor $h$ of $m$, the coefficients in (3) merge by residue modulo $h$, so neither count increases and both stay positive by evaluation at $y$.
Intersecting the sparse zero grids with $\mu_m$ and translating gives proper cosets because $y$ survives.
More than $\varepsilon m/2$ zeros force one coset of size $h>\varepsilon m/(2C_t)$ by the union bound.
The parallel coset through $y$ is disjoint from it.
On the discarded coset the degree below $h$ remainder vanishes at all $h$ distinct roots, forcing each weighted residue sum to vanish.
Every occupied class therefore uses at least two old nonzero coefficients.
On the retained coset even the unweighted sums have at most $t/2$ occupied classes.

Each derivative triggers at most $L$ steps, including when the other derivative also loses terms.
For the steps triggered by one derivative with initial bound $s_i$, the successive pre-step counts are at most $s_i2^{-j}$ for $j\ge0$.
Summing the two geometric series gives
$$
 \sum_{\mathrm{steps}}\log C_t
 \le \big(4(s_A^2+s_B^2)+2(s_A+s_B)\big)\log s
 \le 2\log C_s .
$$
Together with the initial grid this gives $n\ge k(\varepsilon/2)^{2L}/(s^3 C_s^3)$, also for zero steps.
At termination the two zero sets together cost at most $\varepsilon n$ points in at most $2C_s$ proper cosets.
Outside their union the order is $r=a-b$ with $1\le r<s$, so $k\ge r(1-\varepsilon)n$.
For $n=1$ the exceptional set is empty.

### Transport and growth

Ratios of grid points contain $\mu_n$, and each extension of the embedding permutes this group and each $\mu_h$ for $h\mid n$.
It transports the rotation, cosets and overlaps, and commutes with the Euler derivative tests.
Extension to the splitting field preserves torsion in both directions by injectivity, so the total $k$ agrees even for roots off the grid.
For a primitive cube root $\xi$, both $X^m-\xi$ and $X^m-\xi^{-1}$ have joint height with $1$ at most $\log 2$, since the finite maxima are one and each circle modulus is at most two.
Their disjoint zero sets cannot both occupy a strict majority of one numerical grid.

As $k$ grows under the stated height hypothesis, $\log s\le\exp(C(1+H))=(\log\log k)^{o(1)}=o(\log\log k)$.
Thus $s=(\log k)^{o(1)}$ and $\log C_s=o(\log k)$.
For fixed $\varepsilon$ the additional loss $3\log s+2L\log(2/\varepsilon)$ is also $o(\log k)$, giving both claimed asymptotics.

### Elementary count and exact exceptions

In C147 v126 the torsion evaluation rows span a space of dimension $\ell$ smaller than the number of terms.
An empty set needs no minors.
Otherwise the pivot minor determines membership by at most $s$ bordered determinants, each nonzero by its nonpivot exponent and each with at most $s!$ signed terms.
In C262 v2 a repeated prime factor of the ratio group order would give extension degree $p$, forcing separate vanishing in each residue class and contradicting minimality and normalization.
For square-free order the degree $p-1$ forces all $p$ grouped coefficients equal, including for $p=2$.
A common zero value would again force just the normalized residue class, so all $p$ classes occur and $p$ is bounded by the block length.
This covers repeated roots and signs before collection.

Each determinant therefore needs at most $\operatorname{Bell}(s!)P_{s!}^{s!}$ lists.
A consistent vanishing list with only zero exponent differences would make the determinant identically zero.
Intersecting the grids for the minors gives at most $U_s$ grids for distinct torsion zeros.
One factor $U_s$ in the initial cover and at most $2L$ further losses of $2U_s/\varepsilon$ give exactly the alternative lower bound and at most $2U_s$ final cosets.
The varying height conclusion uses the sharper theorem.

For the example, Hay59 U001 supports Jensen's centered formula in the TIFR electronic edition, Part I, §1.2, (1.2), printed pp. 1–4, including integrable boundary zeros.
The polynomial $X^p-1$ has center modulus one and no interior zero, so its boundary log mean is zero.
The maximum in the numerator is at most four and the finite terms vanish, giving a common height bound $\log4$.
The geometric sum is $q$ on $\mu_p$ and has simple zeros on $\mu_{pq}\setminus\mu_p$, so the extra factor restores just the simple root at one and $k=pq-p+1$.
A strict majority in $\mu_{pq}$ forces $\gcd(n,pq)>n/2$, hence $n\mid pq$ and containment of the grid.
For fixed $c>0$, $ck>\max(p,q)$ eventually, so any eligible grid of size at least $ck$ is all of $\mu_{pq}$.
Every coset contained in $\mu_p\setminus\{1\}$ has subgroup in $\mu_p$ by ratios and must be a singleton by primality.
Taking $H=\log4$ and fixed $\varepsilon<1/2$ makes the lower proportion in (2) fixed and positive while $p-1$ diverges.
Omitting $\mu_p$ itself costs $1/q$ and explains exactly why the permitted enlargement works.

### Trace input and evidence limits

In the setting of C904 v318 the triangular leading terms of $(X+X^{-1})^j$ preserve the finite coefficient maximum in both directions.
At primes where $\|A\|_{\mathfrak p}>1$ the square dominates by integrality of the shift, and otherwise a zero reduction of $G$ would require polynomial units with nonconstant sum.
Hence $J(G)=2J(A)$ and the height used here is $I(G)+2J(A)$, precisely the second quantity in (4) there.
Irreducibility and positive measure exclude torsion roots above $B$.
Each torsion trace root of $C$ of multiplicity $j$ contributes two reciprocal roots of multiplicity $j$ or one double fiber of order $2j$ at an endpoint.
A constant cofactor gives no such roots.
The specialization needs positive $k$ separately and gives no bound for a Wronskian.

I matched the mathematical bodies of v284 and v318 through their last prose newlines to the SHA-256 digests in R2221 and R2885 and checked their coverage of the cited interfaces.
I used C992 v9 only for the comparison with bounded gaps.
The two cited source units supply adequate statement and application evidence, including Hay59's clarification of the electronic display.
I did not re-audit the original external proofs.
C262 v2 records the Mann attribution at metadata depth only.
The elementary count uses the checked local proof, and I make no finding on the original Mann text or on subsequent applications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v324 origin](../../claims/Yin_C_G0904_v324.md#origin) | I distinguished the bounded gap comparison from the present density conclusion. |
| [Finding](#finding) | [C904 v324 statement](../../claims/Yin_C_G0904_v324.md#statement) | I checked the height normalization, constants, quantifiers, both bounds in (2) and the permitted exceptions. |
| [Finding](#finding) | [C904 v324 grids](../../claims/Yin_C_G0904_v324.md#grids) | I checked minimal partitions, normalized tuple counts, consistent systems and intersections. |
| [Finding](#finding) | [C904 v324 systems](../../claims/Yin_C_G0904_v324.md#systems) | I checked simultaneous clearing, embedding choice, strict integer domination and preservation of support. |
| [Finding](#finding) | [C904 v324 orders](../../claims/Yin_C_G0904_v324.md#orders) | I checked cancellation, both exact orders, the weighted count and the choice of a common surviving point. |
| [Finding](#finding) | [C904 v324 restriction](../../claims/Yin_C_G0904_v324.md#restriction) | I checked proper cosets, halving, interleaved steps, the product bound and both final counts. |
| [Finding](#finding) | [C904 v324 transport](../../claims/Yin_C_G0904_v324.md#transport) | I checked every extension, total multiplicity, the disjoint conjugate example and the varying height limit. |
| [Finding](#finding) | [C904 v324 alternative](../../claims/Yin_C_G0904_v324.md#alternative) | I verified the determinant count and the weaker quantitative bounds. |
| [Finding](#finding) | [C904 v324 holes](../../claims/Yin_C_G0904_v324.md#holes) | I checked the uniform height, simple roots, forced full grid and singleton obstruction. |
| [Finding](#finding) | [C904 v324 limits](../../claims/Yin_C_G0904_v324.md#limits) | I checked the trace height and the two possible fiber multiplicities, including the need for positive torsion count. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I used (1)–(3) for the original pair over its given field and the absolute growth bound. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the normalization and the retained row determinant estimates underlying the support bound. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the size of the common set, the rank contradiction and the relation over the same field. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the simultaneous monomial shift for one Laurent variable. |
| [Finding](#finding) | [C904 v313 places](../../claims/Yin_C_G0904_v313.md#places) | I used the field norm as the product of all complex images for a nonzero algebraic integer. |
| [Finding](#finding) | [C995 v2 grids](../../claims/Yin_C_G0995_v2.md#grids) | I checked the Euler derivative criterion and term bound for multiplicity at a nonzero point. |
| [Finding](#finding) | [C147 v126 torsion](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the distinct torsion zero count from evaluation rows before multiplicity layers. |
| [Finding](#finding) | [C262 v2 statement](../../claims/Yin_C_G0262_v2.md#statement) | I checked the rational relation statement for signs and repeated roots. |
| [Finding](#finding) | [C262 v2 minimal-vanishing-order](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the two cyclotomic degree steps for each minimal determinant block. |
| [Finding](#finding) | [C904 v318 statement](../../claims/Yin_C_G0904_v318.md#statement) | I checked the record hypotheses used to exclude torsion above the block. |
| [Finding](#finding) | [C904 v318 heights](../../claims/Yin_C_G0904_v318.md#heights) | I checked the factorization and finite norm identity in (3) after trace substitution. |
| [Finding](#finding) | [C904 v318 denominators](../../claims/Yin_C_G0904_v318.md#denominators) | I matched the joint height to the second bound of (4) with its original hypotheses. |
| [Finding](#finding) | [C992 v9 support](../../claims/Yin_C_G0992_v9.md#support) | I checked the rational denominator comparison as context only. |
| [Finding](#finding) | [Eve99 U001](../literature/Eve99/Yin_U001.md#eve99-u001) | I checked the author manuscript theorem and normalization as recorded on pp. 1–3 for arbitrary nonzero complex coefficients. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) and boundary zero convention on printed pp. 1–4. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked prior coverage of the v284 term bound and its uniformity as review evidence. |
| [Finding](#finding) | [R2885](Yin_R_G2885_v1.md#finding) | I checked prior coverage of v318 (3) and (4) as review evidence. |
