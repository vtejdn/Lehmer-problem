---
author: Yin
---

# Independent review of inward dilation and the volume of shifts in C1004 v24

## Finding

At 2026-12-31T01:42 UTC I found no mathematical gap in (1) through (9), the auxiliary bound (10) or the stated implications of [C1004 v24](../../claims/Yin_C_G1004_v24.md#statement).
I reviewed the entire working file with SHA-256 `8AD2CDE61A0D45BED14A831233B9E94123E2EB38D0E7BAF915ABE69249E39E19`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
The assignment identified the candidate, the intermediate scope, earlier input adoptions and the checks requested.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant input selections, the v20 review evidence and the cited local source records.
I received no proof development discussion or author defense.
This finding covers the fixed intermediate argument only and makes no Task determination.

### Integral congruence and normalization

Since $q<n$, the low coefficients of $PD$ give all of $A$, including $A(0)=P(0)D(0)$.
Every common factor of the coefficients of $D$ divides those of $A$, so $D$ is primitive.
If $B=0$ then $D$ divides $A$, contrary to coprimality since $e\ge1$.
Thus $n\le d+e$.
All the roots used in the two resultant sums are nonzero.
For fixed $V,D$ only the finitely many ratios $y/x$ in $(0,1)$ can cause a forbidden dilation.

For $r=\deg H$, reconstructing the output of the Sylvester map from quotient and remainder on division by $V$ contributes $|\operatorname{lc}V|^r$.
Multiplication by $H$ modulo $V$ has diagonal $H(x)$ repeated according to the multiplicity at each root in the corresponding local power basis.
This verifies the absolute resultant with the actual degrees, including $r=0$.

In the additive group $\mathbb Z[z]/(z^n,V)$ the triangular multiplication matrix modulo $z^n$ gives order $|V(0)|^n$.
For every prime $\ell$ the first surviving coefficient of $V$ modulo $\ell$ occurs at some $j\le v$ by primitivity.
Reduction of the group thus requires only the first $\min(j,n)$ monomials, all present among the $q+v$ coefficient positions even when $q=0$.
A nonzero finite cokernel would have a prime order quotient, so these positions surject integrally.
Both Sylvester blocks for $V,A$ map to zero since $A=PD-z^n B$ and $V$ divides $D$ integrally.
Coprimality makes their column index finite, and the induced surjection of the lattice quotient proves divisibility of $|\operatorname{Res}(V,A)|$ by $|V(0)|^n$.
Consequently $C_V\ge(n-2L)\log|V(0)|$, retaining one full logarithm for odd $n$.

In (4) the leading coefficients in the first product have exponents $q,v$.
In the second product each $tx-y$ contributes a factor $t$ on passing to $x-y/t$, giving $t^{ev}$ in total, exactly the change in the leading coefficient of $D$ raised to power $v$.
The remaining correction is $v(m(D)-m(D_t))$.
The constant coefficient formula subtracts $\min(s,\log^+(1/|y|))$ per root under dilation.
For points on the same strict side of the circle the normalized distance is the distance of the reflected points.
The difference of the squared comparison moduli in (5) is $(1-|w(x)|^2)(1-|w(y)|^2)$.
On opposite sides and at a boundary point the normalized distance equals $|1-\overline{w(x)}w(y)|$, including coincident reflections of distinct points.
Thus both Green sums enter $R_V-C_V$ positively, with the second root evaluated at $y/t$ in the dilated sum.

### Dilation and the compressed form

Cancellation of the factors with $|\beta_i|\le1$ leaves $I$ holomorphic across the closed disk with unit boundary modulus and $|I(0)|=|P(0)|e^{-m(P)}$.
Integrating on increasing circles and keeping the initial coefficients bounds the section norms of $I,I_t$ by one.
For each reflected factor the squared modulus inequality gives a ratio at most $t^{-1/2}$ in modulus, hence a bound $t^{-d/2}$ for the section of the outer quotient.
Every singular value of the inverse section of $I_t$ is at least one.
Their full product is $|I(0)|^{-2L}$ by triangularity, so this bounds the product of the largest $v$ as well.
Submultiplicativity on exterior powers gives (6) with $vds/2$ and a single determinant cost.
Only invertibility at zero is needed for the formal inverse.

I checked the exact quotient before truncation.
$$
\frac{P}{P_t}
=\frac{(A+z^nB)D_t}{D(A_t+t^n z^n B_t)}
\equiv\frac{N}{W}\pmod {z^{2L}} .
$$
Both denominator series are units at zero and $2L\le n$.
Multiplying by $Qf$ therefore gives (7) even if $N$ and $Q$ have common factors.
Row reversal and restriction take coefficient $2L-1-i$ in row $i$, and the second basis is isometric for the inherited coefficient norm.
The transpose on the first input is correct for a complex bilinear form because the transpose of a unitary basis change is unitary.
Thus the compression bounds the exterior norm without a dimension factor.

With $u$ divisible by $V$ the product in (7) has degree at most $p+(L-v-1)+(K+v-1)=2L-2$ after cancellation.
With $f$ divisible by $V$ the corresponding bound is $p+(L-1)+(K-1)=2L-2$.
Each assertion is automatic for an empty kernel block.
The remaining monomials require coefficient $2L-1-(L-v+i)-(K+j)=p+v-1-i-j$ of $N/V$.
Left multiplication of the size $p+v$ Sylvester matrix by the section of $1/V$ costs $V(0)^{-(p+v)}$ and leaves the first $p$ coordinate columns.
The bottom block has indices $p+i-j$ before row reversal.
This proves (8) with nonzero determinant by coprimality with $A$ and admissibility for $D_t$.
The rank is exactly $v$ and the kernel dimensions are $L-v$ and $K$ in the spaces of dimensions $L$ and $K+v$.

### Projected volumes and the logarithmic identity

The full first basis has absolute determinant $|V(0)|^{L-v}$ by the low triangular block.
Dividing by the kernel volume gives the projected volume $|V(0)|^{L-v}/V_{L-v}(V)$.
On the second side $M_{K+v}(Q)$ has $L$ rows and full column rank.
The square change of columns has determinant of modulus $|V(0)|^K$ by its first $K$ rows.
Taking the square root of the Gram determinant and removing the kernel gives $|V(0)|^K V_{K+v}(Q)/V_K(W)$.
The projected vectors have unchanged pairings, and the two orthonormal kernel bases contribute only zero rows and columns.
Dividing (8) by both projected volumes therefore gives $\Pi_v$ with denominator exponent $p+v+(L-v)+K=2L$.
The calculation permits $K=0$ and $L=v$ with empty volumes one.

The two resultants after subtracting the constant term cost give $C_V+e\,m(V)+v\,m(D)-R_V$.
The three volumes contribute measure terms $(2L-p)m(V)-v\,m(D)-v\,m(A_t)$ and excess terms $J_{L-v}(V)+J_K(W)-J_{K+v}(Q)$.
Thus the coefficient of $m(V)$ is $2L-q$, the combined correction is $-\Delta_V(s)$, and (6) gives (1).

As a check with a nonunit constant and a nonmonic factor, take $D=V=2+3z$, $A=32$ and $P=16-24z+36z^2-54z^3+81z^4$.
Then $PD=32+243z^5$, $n=5$, $L=2$, $K=1$ and $C_V=\log 2$.
With $c=3/2$ the monomial pairing matrix is $-c(1-t)(c,-1)^{\mathsf T}(c,-1)$, since the second space is all of $\mathcal P_2$.
Its unique nonzero singular value is $39(1-t)/8$.
Formula (2) gives the same value from $32\cdot6(1-t)/2^4$ times $\sqrt{13}\cdot32\sqrt{13}/32^2$.

### Uniform estimate and its scope

For the factor containing every positive measure irreducible with full multiplicity, primitivity and Gauss's lemma give $m(V)=M$ and $m(D/V)=0$.
Since $M\to\infty$ we have $1\le v\le e=o(d)$ eventually.
The initial block estimate of v20 applies to $X=PD$ of degree $d+e$ at proportion $\delta/2$, since $X(0)\ne0$, $n\ge\delta d$ and $q=o(d+e)$.
For $q>0$ its relative error is $O_\delta(1/\sqrt{\log(2(d+e)/q)})$ against $1+m(X)$, and for $q=0$ the constant term suffices.
As $m(X)=M+O(1)$, this gives $m(A_t)\le m(A)\le M+o(M)$ for every $s>0$.

In (1) we have $2L-q\ge\delta d-1-q$, and the polynomial term is at most $d+e$ since $|P(0)|\ge1$.
The two costs $d+e$ and $v\,m(A_t)$ are $o(dM)$ uniformly.
The prescribed upper endpoint gives $vds/2\le\delta dM/8$, proving (3) with the common error claimed even near excluded scales.
The proposed further estimate would bound $\Delta_V$ by $\delta dM/2+O_\delta(d)$ on a subsequence and hence contradict (3).
The v20 lower bound concerns $J_d(V)$ and leaves the required joint upper estimate at a selected scale unresolved.

### Repeated factors at the same scale

For large even $h$ the parameters give $2L=d$, $K=d/2-a-b\ge0$ and $1/2<t<1$, excluding all root coincidences under dilation.
The reciprocal series has integral nonnegative coefficients and one factor $(1-2z)^{-1}$ already supplies $2^{d-1}$ at degree $d-1$.
Adding $z^d$ to the truncation gives the claimed completion.
For any degree $d$ completion the next coefficient below the leading one has modulus at most $d e^{m(P)}$ by the sum of roots with the leading coefficient retained.
Thus these prefixes require unbounded completion measure.

The two equal-root pairs in the full resultant contribute $(1-t)^{b^2}$ and $(2(1-t))^{a^2}$.
The two ordered mixed pairs contribute $|1-2t|^{ab}$ and $(2-t)^{ab}$.
This gives $R_D\ge2b^2\log h-O(ab)$.
The bound $|F|\le3^a$ on the circle multiplies a $K$-volume by at most $3^{aK}$, giving (10) after subtracting $Ka\log2$.

For $U=(1-z)^b$, the divided derivative rows at one annihilate every shift and the first $b$ columns of $H$ have determinant one.
The last $K$ rows of $M_K(U)$ have diagonal $(-1)^b$ and form a triangular block.
Expansion along the selector rows therefore identifies complementary absolute minors without a factorial or discriminant multiplier.
Cauchy–Binet gives $V_K(U)^2=\det(HH^*)$.
Row $j$ has norm at most $\sqrt d\,d^j/j!$ since $K+b\le d$.
Using $\log j!\ge j\log j-j$ for $j\ge1$ and $\sum_{j=1}^{b-1}j\log(b/j)\le b^2$ gives $2\log V_K(U)\le b\log d+b(b-1)\log(d/b)+O(b^2)$.
Hence the two subtracted copies of $J_K(D)$ cost at most $b^2\log h+O(b^2+ad)$.
This leaves $\Delta_D\ge(1-o(1))h^6\log h$ and $dM=h^5\log2$.

With $V=F$, only $(2-t)^{ab}$ and $(2(1-t))^{a^2}$ remain, giving $R_F=O(ab+a^2\log h)$.
Since $|F|\ge1$ on the circle, multiplication expands every norm on the shift span of $U$, giving $V_K(D)\ge V_K(U)$.
The extra $a$ columns of $U$ cost at most $2^{ab}$ in volume, hence $J_{K+a}(U)-J_K(D)\le ab\log2+KM$.
Each successive distance for the shifts of $F$ minimizes the norm of $Ff$ over monic $f$ of the corresponding degree.
The logarithmic circle mean and the arithmetic and geometric mean inequality give a lower bound $e^{m(F)+m(f)}\ge e^{m(F)}$, so $J_{L-a}(F)\ge0$.
Both constant term costs vanish, and $ab+a^2\log h=o(dM)$ proves the second bound of (9).
Since $as=h^{-1}$ and $K/d\to1/2$, (1) then excludes all degree $d$ completions with $m(P)\le1$ for sufficiently large even $h$.
This comparison concerns the specified integral data at one common scale.

### Source evidence and limits

I checked the six local source passages listed below at their recorded editions and found adequate evidence for the stated uses.
Hay59's centered corollary supplies the boundary formula with integrable circle zeros despite the documented display issue.
A zero at the origin of a monic test polynomial can be removed as a power of $z$ without changing its circle modulus or measure.
The resultant calculation uses the actual leading coefficients, and the binomial rows use derivatives divided by the row factorial.
I used the local source inspections without a new audit of the original publications.

I confirmed that the first 37,084 bytes of v20 cover its mathematical body and have the SHA-256 recorded in [R3001](Yin_R_G3001_v1.md#finding).
I used that accepted input for the initial block estimate and checked the substitution and error above.
The earlier index, reflection, singular value and complementary minor arguments supply methods whose applications I checked directly here.
The review leaves the general denominator bound and the existence of the required approximations for unrestricted shrinking records open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v24 setting](../../claims/Yin_C_G1004_v24.md#origin) | I checked the role of the two radii and the distinction between the selected factor and the full denominator. |
| [Finding](#finding) | [C1004 v24 statement](../../claims/Yin_C_G1004_v24.md#statement) | I checked the hypotheses, admissible scales, full measure convention, equations (1) to (3) and scope of the example. |
| [Finding](#finding) | [C1004 v24 finite places](../../claims/Yin_C_G1004_v24.md#places) | I checked the Sylvester index and the integral surjection for every prime, including nonunit constant terms. |
| [Finding](#finding) | [C1004 v24 root identities](../../claims/Yin_C_G1004_v24.md#green) | I checked (4) and (5) with both leading coefficients, all root positions and the signs of both sums. |
| [Finding](#finding) | [C1004 v24 dilation](../../claims/Yin_C_G1004_v24.md#dilation) | I checked boundary cancellation, the inverse section determinant and the exterior norm in (6). |
| [Finding](#finding) | [C1004 v24 restriction](../../claims/Yin_C_G1004_v24.md#corner) | I checked the quotient modulo the required power, the two kernels and the nonzero minor in (7) and (8). |
| [Finding](#finding) | [C1004 v24 projections](../../claims/Yin_C_G1004_v24.md#volume) | I checked both projected volumes, the total exponent and the logarithmic terms in (2) and (1). |
| [Finding](#finding) | [C1004 v24 uniformity](../../claims/Yin_C_G1004_v24.md#scales) | I checked the factor choice, the block estimate at degree $d+e$ and the uniform error in (3). |
| [Finding](#finding) | [C1004 v24 integral prefixes](../../claims/Yin_C_G1004_v24.md#boundary) | I checked admissibility, integral completion and the coefficient obstruction for the family in (9). |
| [Finding](#finding) | [C1004 v24 full denominator](../../claims/Yin_C_G1004_v24.md#whole) | I checked the four resultant contributions, (10), complementary minors and the logarithmic loss for $D$. |
| [Finding](#finding) | [C1004 v24 selected factor](../../claims/Yin_C_G1004_v24.md#factor) | I checked the remaining pair contributions, the volume ratio and the contradiction for bounded completions. |
| [Finding](#finding) | [C1004 v24 remaining estimate](../../claims/Yin_C_G1004_v24.md#limits) | I checked the conditional contradiction and the scope left unresolved by the example. |
| [Finding](#finding) | [C1004 v20 estimates](../../claims/Yin_C_G1004_v20.md#statement) | I used (1) for the initial block of $PD$ and checked the context of (3) for the factor carrying all the measure. |
| [Finding](#finding) | [C1004 v20 block](../../claims/Yin_C_G1004_v20.md#block) | I checked the one-sided relative error for growing measure and the constant block case. |
| [Finding](#finding) | [C1004 v20 index argument](../../claims/Yin_C_G1004_v20.md#places) | I compared the lattice surjection with its direct use for the constant coefficient in v24. |
| [Finding](#finding) | [C1004 v20 volume comparison](../../claims/Yin_C_G1004_v20.md#absorb) | I checked the scope of the earlier lower bound for $J_d(V)$ cited in the final discussion. |
| [Finding](#finding) | [C345 v983 shift volumes](../../claims/Yin_C_G0345_v983.md#statement) | I checked the coefficient order, padding and square root of the Gram determinant. |
| [Finding](#finding) | [C926 v18 distance comparison](../../claims/Yin_C_G0926_v18.md#distances) | I checked the undamped pointwise comparison used to separate the Green contribution. |
| [Finding](#finding) | [C917 v77 finite sections](../../claims/Yin_C_G0917_v77.md#statement) | I checked the bases and the convention for truncated multiplication. |
| [Finding](#finding) | [C917 v77 exterior power](../../claims/Yin_C_G0917_v77.md#singular) | I checked the product of the largest singular values and its compression bound. |
| [Finding](#finding) | [C917 v77 inverse bound](../../claims/Yin_C_G0917_v77.md#bounded) | I checked the contraction hypothesis and the inverse determinant cost at length $2L$. |
| [Finding](#finding) | [C917 v87 reflection](../../claims/Yin_C_G0917_v87.md#statement) | I checked the reflected factors, positive constant normalization and equality of boundary moduli. |
| [Finding](#finding) | [C147 v228 complementary minors](../../claims/Yin_C_G0147_v228.md#proof) | I checked the selector identity and the recomputation of its determinant factor for unequal block sizes. |
| [Finding](#finding) | [Den09 v1, Section 1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, natural logarithms and the total root formula including the leading coefficient. |
| [Finding](#finding) | [Hay59, Part I, Section 1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the hypotheses of the centered corollary (1.2) and the treatment of boundary zeros. |
| [Finding](#finding) | [JT26 v1, Section 2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant convention with the degree of the second polynomial and root multiplicities. |
| [Finding](#finding) | [Hun74, Lemma III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked content multiplicativity over the integers for the full primitive factorization. |
| [Finding](#finding) | [Mat96, p. 416](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked the divided derivative rows at one and their binomial entries. |
| [Finding](#finding) | [Kni14 v3, p. 1, (1)](../literature/Kni14/readme.md#edition) | I checked the Cauchy–Binet expansion of both Gram determinants with conjugation. |
| [Finding](#finding) | [R3001 input evidence](Yin_R_G3001_v1.md#finding) | I checked the v20 body hash, review relationship and coverage of the initial block and comparison estimates. |
