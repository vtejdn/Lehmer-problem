---
author: Yin
---

# Gaps between corrections in periodic trace lifts

## Finding

At 2026-12-30T19:31 UTC I found **no mathematical gap** in the [statement and proof of C992 v25](../../claims/Yin_C_G0992_v25.md#statement), including both examples and the conditional comparison on strict records.
The gap estimates apply to the numerator obtained with the full period factor.
The coefficient bound gives a finite set of integer candidates, and the approximation alone need not decide equality with the cost ceiling.
This intermediate review makes no Task assessment.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I checked the entire 27,357-byte working file `mathematics/claims/Yin_C_G0992_v25.md` at SHA-256 `9FE791ACCEE9D463D594F151886B263989FDE95B8B42DD8E7C1BC209041FDDF2`.
The assignment supplied the fixed file, review questions, Task and startup context and a list of earlier adoptions.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then checked the applicable decisions, earlier findings and local source inspections.
I used no development dialogue or author defenses.

### Traces, integrality and common factors

Reciprocity identifies the roots with their inverses, and the two unit end coefficients make every root a unit.
Irreducibility in characteristic zero gives simplicity, and one torsion root would force $\mu=0$.
Logarithmic differentiation of $\prod_\alpha(1-\alpha X)$ gives $R/P=\sum_{n\ge0}t_nX^n$.
Since $P$ has constant coefficient one, multiplication and division by $P$ preserve series with coefficients in $a\mathcal O_K$.
Together with $t_{-n}=t_n$ this proves the equivalence in the nonzero class hypothesis for every nonzero algebraic integer $a$ in $K$.
It also gives integral traces and, on multiplying the congruence of the two series by $PG$, an integral $Y$.
This uses no condition at primes dividing $T$ or $a$ and requires no minimal period.

The factor $d-j$ on coefficient $j$ of $P$ gives $\deg R<d$, whence $\deg Y<T+d$.
In the range $d\le n<T$ both parts of $GR$ have zero coefficient, giving the asserted recurrence on a gap.
At every $\alpha$ we have $aY(\alpha)=G(\alpha)\alpha P'(\alpha)\ne0$, so the residue of $f$ is $\alpha/a$.
At each finite prime the two integral pairs have coefficient maximum one.
For $Q=P,PG$ the circle log maximum has mean $\mu+I(Y/Q)$ after averaging embeddings, since $m(G)=0$.
The positive and negative parts of $\log|G|$ have the same integral, at most $\log 2$.
Applying subadditivity of the positive logarithm to $Gf$ and to $(Y/P)/G$ gives (2).

Any monic common divisor $B$ of $Y$ and $PG$ divides $G$ since $Y$ survives at every root of $P$.
It has integral coefficients, unit constant term and zero measure at every embedding because its roots are roots of unity.
The quotient pair stays integral by monic division, with a unit constant term in the denominator, and has the same joint height.
Also $B$ divides $E$ by coprimality with $P$, so the new identity is $P(E/B)=a(Y/B)+(G/B)R$.
The two separated terms of $GR=R-X^TR$ are essential for the original cut.

### A cut and the period

For a nonzero polynomial $B$ with $q$ occupied exponents the ordered coefficient bounds sum to $2^{q-1}e^{m(B)}$, also for a monomial.
For $Y^\sigma$ there are at most $kd$ terms and $m(Y^\sigma)\le H_\sigma$ by the pointwise maximum.
For $P$ there are at most $d+1$ terms.
Hence $\|R\|_1\le d\,2^d e^\mu$, and since $k\ge1$ and $H_\sigma\ge\mu$, the coefficient factor in (8) is at most $(d+1)2^{kd}e^{H_\sigma}\max(1,|\sigma a|)$.

If $R+aY_{\le b}$ vanished at all $d$ roots, its remainder would give $R=-a\operatorname{rem}_P Y_{\le b}$ over $\mathcal O_K$.
The nonzero class therefore gives one root for this cut at which the value is nonzero.
Use that same root at all places.
After division by $\alpha^b$ the low expression has exponents at most zero by $b\ge d-1$.
The expression $\alpha^TR(\alpha)-aY_{\ge c}(\alpha)$ after the same division has exponents at least $c-b$ since $c\le T$.
These give (8) outside and inside the circle respectively, with either estimate at modulus one.
The scaled value is a nonzero algebraic integer, hence has nonnegative mean log modulus.
Every conjugate of $\alpha$ occurs $[K:\mathbb Q]/d$ times and the unit norm gives mean log modulus zero, so the negative part contributes $(c-b)\mu/d$ in (A).
Taking the positive part separately at each embedding costs $h(a)$ once.

Intersecting the covering intervals with $[d-1,T]$ costs at most $k(d-1)$ in real length and leaves at most $k+1$ open gaps with integral endpoints.
Adding the initial length $d-1$ proves (B) with room to spare, including the direct case $T\le d-1$.

### Separation at a common spacing

C904 v284 applies to $(F,G)=(Y,P)$ with joint height $H$ before any cancellation.
The same pair $U,V$ over $K$ satisfies $PU=YV$, has total term count at most $s=N(H)$ and projective coefficient height at most $s(H+1)$, and has support in the prescribed sum of $s$ differences.
Including the exponent $d$ of $P$, each input exponent has offset between zero and $d$.
Each difference therefore has absolute offset at most $d$ and each sum has absolute offset at most $sd$.
Failure of (C) gives $L>2(s+1)d$.
This gives uniqueness for the offsets in $U,V$ and injectivity even on the union of the two product supports, since two offsets there differ by at most $2(s+1)d$.
Thus (10) holds with $Z$ independent of $X$, including for negative block indices.

In (11) a cut between distinct indices separates exponents by at least $L-2sd$.
If its scaled prefix $w$ is nonzero, its finite absolute value is at most the joint maximum $B_{\mathfrak p}$ because the multipliers are integral and $\alpha$ is a unit.
This retains every negative $\log B_{\mathfrak p}$.
At infinity use the prefix for modulus at least one and the opposite tail for modulus at most one.
Counting occurrences before collection costs at most $2s$ and the integer factors cost at most $(2sd)^s$.
The product formula with the norm of the prime ideal and division by $[K:\mathbb Q]$ gives
$$
0\le s(H+1)+h(a)+s\log(2sd)+\log(2s)-(L-2sd)\mu/d<0.
$$
The strict sign follows from the failure of (C), since $2(s+1)d-2sd=2d$ and $\log(2s^2)\ge\log(2s)$.
A common scalar rescaling changes the two parts of the coefficient height by opposite amounts.
All prefixes at these cuts vanish, so their differences and the total relation separate every block, even with repetitions or just one block.

### Multiplicity and the independent variable

At a fixed root $\alpha$, simplicity of $P$ and (6) imply $\operatorname{ord}_\alpha V=r\ge1$ and $\operatorname{ord}_\alpha U=r-1$.
Euler derivatives detect the order at a nonzero point because the coefficient of the highest ordinary derivative of order $u$ is $X^u$.
For $q_V$ distinct Laurent exponents the first $q_V$ Euler evaluations use a Vandermonde matrix on those integers with nonzero column factors.
Thus $r<q_V\le s$ even when $U,V$ have a common factor.

For either polynomial, expand $(jL+\mathcal D)^u$ in each block.
Induction below its vanishing order kills all lower derivatives separately in every block before using (11) at order $u$.
Only the offset powers $e^u$ remain, with $e^0=1$ also at zero.
Their magnitudes are at most $(2sd)^s$.
Separation then kills the derivative of each block at order $u$.
At the first nonvanishing order the same removal of lower terms proves (15), including order zero for $U$ when $r=1$.
In particular $\mathcal D^r\widetilde V(\alpha,Z)$ is nonzero at $Z=\alpha^L$.

The order $r$ product rule for $PU=YV$ leaves $r\alpha P'(\alpha)\mathcal D^{r-1}U(\alpha)$ and $Y(\alpha)\mathcal D^r V(\alpha)$.
Substitution of (6) gives precisely (16).
The two occurrences from $V$ lie in blocks $j$ and $j+m$ with opposite signs.
There are at most $2s$ terms in all, and the integer factors $r e^{r-1}$ and $e^r$ satisfy the same bound since $r<s$ and $|e|\le sd$.
The factor $a$ occurs only on the $U$ side.
No power of $jL$ enters this application of (11), so (17) holds as an identity in $Z$.

Taking the same derivative in (10) with $Z$ fixed uses the lower vanishing already proved in each block.
Combining with (17) cancels the nonzero derivative of $\widetilde V$ in the Laurent domain and yields $a\widetilde Y(\alpha,Z)=\alpha P'(\alpha)(1-Z^m)$.
Since $m\ge1$, the constant coefficient gives $aF_0(\alpha)=-R(\alpha)$ at every root, allowing different $r$ at different roots.
Since $aF_0+R$ has degree below $d$, this gives $aF_0=-R$ even when the initial block is allowed to be empty.
This contradicts the nonzero class hypothesis and establishes (C) uniformly in $m$.

### Integer realizability and cost

For integer $a\ge2$ the contraction $a\mathcal O_K\cap\mathbb Z=a\mathbb Z$ follows from $\mathcal O_K\cap\mathbb Q=\mathbb Z$.
A period allows the initial traces as representatives, and reduction of (1) gives (4) with the indicated minus sign.
The remainder of $GR$ is nonzero by evaluation at a root, so its coefficient gcd is positive.
Conversely (4) allows $Y=W$.
For every such remainder lift of degree below $T+d$, monic division gives the unique integer polynomial $E=(aY+GR)/P$ of degree below $T$.
Since $P(0)G(0)=1$, the series for $1/(PG)$ is integral, so $E/G-R/P$ proves the congruence for nonnegative indices.
The differences $t_{n+T}-t_n$ satisfy the recurrence for all integers and its constant coefficient one propagates zero classes backwards.
Periodicity now gives the bilateral congruence for $E_n$ as well.

The quotient map modulo $P$ sends $X^{b_i}A_i$ to $M_i A_i$ in the ascending basis.
Assigning each occupied exponent to one covering interval proves surjectivity of the description in (D).
Repeated starts and overlaps allow nonunique columns, while a zero start supplies the identity matrix.
The degree restriction concerns the collected polynomial.
For fixed starts the possible exponents lie in the prescribed union intersected with $[0,T+d-1]$.
For either denominator a cost at most $H_0$ bounds $m(Y)$ by $H_0$ and every collected coefficient by $2^{kd-1}e^{H_0}$ in modulus.
This gives a finite enumeration regardless of the sizes of possible column decompositions.

Since $Y,Q$ are real, the Laurent sum in (5) lies between $\max(|Y|,|Q|)^{2\ell}$ and twice that quantity on the circle.
Its logarithm is integrable even at common zeros, and $m(Q)=\mu$.
Division by $2\ell$ gives the one-sided error $\log 2/(2\ell)$.
A strict separation from a ceiling can be detected with sufficient accuracy, while this bound alone need not settle equality.

### Boundary cases and strict records

The two discriminants are $12$ and $5$, and both monic quadratics have a real root above one.
For $X^2-4X+1$, $R=2-4X$ vanishes modulo two and $E=0$ gives $Y=-(1-X^T)(1-2X)$.
Here $|P|\ge2$ gives $|Y/P|\le3$.
With $k=2$, $L=T$ and $m=1$ the gap from $1$ to $T$ grows while $H$ and $N(H)$ stay bounded.
Thus dropping the nonzero class would invalidate all three bounds.

For $X^2-3X+1$ the traces start at $2,3$ and $2(-1)^n$ satisfies the recurrence modulo five in both directions.
For even $T$ the alternating representatives give $E/G=2/(1+X)$.
The identity $2P-(1+X)R=-5X(1-X)$ gives the reduced numerator $Y_0=-X(1-X)$, coprime to $P(1+X)$.
Multiplying by $G/(1+X)$ gives coefficients of magnitude one at $1,T+1$ and two at every intervening exponent.
Writing $u=|1-z|$ on the circle gives $|P|=1+u^2$, hence $|Y_0/P|\le1/2$ and $|Y/P|\le1/|1+z|$ almost everywhere.
Since $m(1+X)=0$, this gives $I(Y/P)\le\log 2$.
Using $Y_0$ with $b=2$, $c=T$ and $k=1$ would violate (A) as $T$ grows.

For shrinking strict records the minimization includes all integer competitors through degree $d$.
Strict decrease excludes removable zeros and proper factorizations, and eventually $e^\mu<2$ forces unit end coefficients.
Smyth's strict threshold gives reciprocity on a tail.
A drop to $L'=\mathbb Q(\alpha^j)\subsetneq\mathbb Q(\alpha)$ would give the lower degree unit $\gamma=N_{\mathbb Q(\alpha)/L'}\alpha$ with $[L':\mathbb Q(\gamma)]m(\gamma)=\mu$ by equal moduli above each embedding of $L'$.
Here $m(\gamma)$ means the total measure of its minimal polynomial.
This contradicts strict decrease and verifies the power hypothesis for the determinant estimate.

Use $D=P$, $h=2d$ and $r=n=d$ in C904 v338 with all roots retained by (6).
A monomial translation preserves the circle cost and the cover lengths.
The enlarged support has size $M\le k(3d-1)$ and the Gram term is $\log D_{2d}(P)=dG_P+2d\mu$.
Equation (9) there and $\log(3ek)\ll k$ give $k(1+I(Y/P))\gg G_P\gg\mu^{-1/3}$.
By (2) this already excludes $k(1+I(f))=o(G_P)$ even for zero classes.
For nonzero classes with $a\asymp d$ the logarithms in (B) are absorbed by $kd$, giving $T\ll(d/\mu)k(kd+1+I(f))$.
After division by $d^2G_P^2/\mu$ the bound is of order $(k/G_P)^2+k(1+I(f))/(dG_P^2)$.
Consequently the asserted $T=o(d^2G_P^2/\mu)$ follows from the period inequality under a premise the determinant bound already excludes.
The estimates leave the choice of a low-cost lift with a growing cover unresolved.

### Evidence and limits

I matched the mathematical texts before assessment history, with LF line endings and a single final newline, to the digests in the selected findings for [C904 v284](Yin_R_G2221_v1.md#finding), [C904 v313](Yin_R_G2875_v1.md#finding), [C904 v338](Yin_R_G2946_v1.md#finding), [C933 v35](Yin_R_G1890_v1.md#finding) and [C933 v226](Yin_R_G2806_v1.md#finding).
I checked their relevant hypotheses, arguments and review coverage at the uses above.
The same comparison for [C992 v14](Yin_R_G2906_v1.md#finding), [C992 v24](Yin_R_G2944_v1.md#finding) and [C962 v1](Yin_R_G2491_v1.md#finding) supports the contextual comparisons.
C992 v25 proves the series calculation and the independent-variable identity directly without importing a prime support condition, a centering assumption or a bound from the square decomposition.

I checked each cited edition and passage through the local inspections at their recorded depths and found the evidence adequate.
Den09 supplies the total measure including the leading coefficient, and Smy08 supplies the division by degree for absolute height.
Hay59's centered formula after removing a zero at the origin includes integrable boundary zeros.
AV19 gives the complex coefficient estimate by position in the ordered support, with the historical derivative inequality accepted at the recorded scope.
AD22 supplies the method of cutting a relation, and the proof here derives its own inequalities without invoking the Galois degree conclusion.
I did not re-audit the original publications or the entire ancestry of the reviewed inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v25 statement](../../claims/Yin_C_G0992_v25.md#statement) | I checked all hypotheses, fields, quantifiers, normalizations, bounds (A)–(D) and the scope of (5). |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0992_v25.md#origin) | I checked the roles of the power windows, centered lists, sparse presentations and occupied intervals. |
| [Finding](#finding) | [Periodic representative](../../claims/Yin_C_G0992_v25.md#trace) | I checked the bilateral traces, divisibility for arbitrary algebraic integer moduli, degree, residues, recurrence and both heights. |
| [Finding](#finding) | [Gap and period](../../claims/Yin_C_G0992_v25.md#gap) | I checked (7)–(8), the root chosen at each cut, the norm, the single height cost and the interval count. |
| [Finding](#finding) | [Offsets](../../claims/Yin_C_G0992_v25.md#offsets) | I checked (9), offset uniqueness and injectivity on both products giving (10). |
| [Finding](#finding) | [Separation at all places](../../claims/Yin_C_G0992_v25.md#places) | I checked (11)–(13) with fractional coefficients, repeated terms, signed logarithms and the strict inequality. |
| [Finding](#finding) | [Multiplicities](../../claims/Yin_C_G0992_v25.md#orders) | I checked arbitrary vanishing order, (14)–(17), the offset multipliers and cancellation in the Laurent domain. |
| [Finding](#finding) | [Integral lifts](../../claims/Yin_C_G0992_v25.md#remainder) | I checked the period criterion, backwards recurrence, quotient matrices, overlaps and uniqueness after collection. |
| [Finding](#finding) | [Cost ceiling](../../claims/Yin_C_G0992_v25.md#cost) | I checked finite enumeration and both cost approximations including common zeros and the limitation at equality with the ceiling. |
| [Finding](#finding) | [Boundary tests](../../claims/Yin_C_G0992_v25.md#examples) | I checked both quadratics, all allowed periods, the circle bounds and the change of support on common division. |
| [Finding](#finding) | [Record comparison](../../claims/Yin_C_G0992_v25.md#limits) | I checked the Gram normalization, both asymptotic implications and the obstruction already present on the whole orbit. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1)–(3) for one unreduced pair over the given field and the same integer $N(H)$ in all three bounds. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the joint minor height from the retained rows and the finite maxima. |
| [Finding](#finding) | [C904 v284 common shifts](../../claims/Yin_C_G0904_v284.md#translates) | I checked the uniform term count and the joint coefficient estimate for the cofactor relation. |
| [Finding](#finding) | [C904 v284 support](../../claims/Yin_C_G0904_v284.md#lifting) | I checked the component translation and the bound by sums of support differences for that same relation. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the prime norm weights, extension, the scalar product formula and the effect of common division on pair height. |
| [Finding](#finding) | [C904 v338 finite bound](../../claims/Yin_C_G0904_v338.md#statement) | I matched integrality, nonvanishing at every root in the chosen set, translated support, embedding averages and the Gram determinant. |
| [Finding](#finding) | [C904 v338 whole orbit](../../claims/Yin_C_G0904_v338.md#record) | I checked (9) with dilation length $2d$ and the resulting estimate for an arbitrary cover. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strictness among all integer competitors, the reciprocal unit reduction and preservation of degree under powers. |
| [Finding](#finding) | [C933 v226](../../claims/Yin_C_G0933_v226.md#records) | I checked the determinant at twice the degree and the scale $G_P\gg\mu^{-1/3}$ in (3) used by C904 v338. |
| [Finding](#finding) | [C992 v14 trace identity](../../claims/Yin_C_G0992_v14.md#circle) | I compared the integral series and pole evaluation and checked their direct extension to arbitrary nonzero integral moduli. |
| [Finding](#finding) | [C992 v14 power window](../../claims/Yin_C_G0992_v14.md#window) | I checked the single window as context for the unrestricted representatives. |
| [Finding](#finding) | [C992 v24](../../claims/Yin_C_G0992_v24.md#limits) | I checked the restriction of the earlier argument to centered lists and its limitation under integral corrections. |
| [Finding](#finding) | [C962 v1](../../claims/Yin_C_G0962_v1.md#lifting) | I compared preservation of exponent coincidences in an exact identity with the injectivity proof of (10). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked arXiv v1, Section 1, pages 1–2 for Haar probability, the leading coefficient and monomial shifts. |
| [Finding](#finding) | [Den09 U001 height caveat](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the normalization issue in the source is avoided by using $\mu/d$ for a root. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the TIFR electronic edition, Part I, Section 1.2, (1.2) and the boundary-zero qualification on pages 1–4. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked arXiv v2, Section 1 for the absolute height, including complex weights and enlargement of the field. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | I matched the preprint of 29 October 2018, Theorem 1.1, page 2, (1.4)–(1.6) and the recorded proof scope on pages 4–5. |
| [Finding](#finding) | [AD22 U001](../literature/AD22/Yin_U001.md#lacunary) | I checked the cut in the proof of Proposition 3.3 on page 8 of the author manuscript of 5 July 2023 as attribution for the method. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I matched the strict threshold on printed page 169 to the reciprocal reduction used through C933 v35. |
