---
author: Yin
---

# Occupied intervals and the determinant bound in C904 v338

## Finding

At 2026-12-30T19:05 UTC I found no mathematical gap in (1) through (9) or in the resulting bound on the number of covering intervals under the stated hypotheses.
I reviewed the entire working version of [C904 v338](../../claims/Yin_C_G0904_v338.md#statement) with SHA-256 AC4AA0DF303A2B1EBA6EE53A763266DD57BACFDC64BD4F25257A7E4EC5B265DD.
I was the delegated AI reviewer for Sheng Yin in a fresh isolated context and took no part in developing the proof.
The assignment supplied the fixed target, review questions and background on earlier adoptions.
I formed my initial findings from the candidate and the mathematical passages of its inputs with assessment histories withheld.
I then checked the relevant decisions, source evidence and prior findings for the interfaces below.
This review concerns an intermediate estimate and makes no Task assessment.

### Height and compression

Put $u=h+r-n$, so $u\ge\max(h,r)$.
Each translate of $[0,u-1]$ by a support exponent belongs to one component of $W$, which therefore runs from $a_i$ to $b_i+u-1$ without omissions.
In particular $M\ge n$.
The monomial shift preserves absolute values on the circle and preserves nonvanishing at every node.
At each embedding the log maximum equals $\log|D|+\log^+|Y/D|$ almost everywhere.
The first term is integrable even at circle roots and the log maximum is continuous by coprimality, so the averaged integral is $H$.
At every finite place the maximum coefficient norm of the pair is one by integrality and monicity.

Fix a real $t>0$ independently of the embeddings.
The analytic exponential has no zeros in the disk and its modulus on circles of radius $\rho$ tends uniformly to the positive function $e^p$ as $\rho\uparrow1$.
Thus the ratio $(|D|^2+t^2|Y|^2)/|O|^2$ tends uniformly to one there.
Cauchy–Schwarz bounds the squared quotient by that ratio times $|A|^2+|Z|^2$.
Integration and orthogonality give the sum of squared Taylor coefficients weighted by $\rho^{2j}$ on the left, which increases to the full squared norm.
The input restrictions and output projection preserve contractivity.
In increasing order on any $W$, multiplication by $D/O$ is triangular with diagonal $D(0)/O(0)$.
Taking determinants in $C(I_M+t^2TT^*)C^*\le I_M$ now gives (3).

### Recovery across gaps

Fix $i$ and let $Z$ vanish on the earlier groups.
For $j<i$, each node either kills $Z$ or was assigned after $j$ and kills $Y_j$.
Distinctness gives $D\mid Y_jZ$, and the nonzero quotient has order at least $a_j$ since $D(0)\ne0$ and degree at most $b_j+h-1-n$.
An empty degree range forces the quotient to vanish.
These quotients lie in the domain indexed by $W$ and subtracting their full $C$ images removes even their tails after gaps.
The residual right hand side is zero before $a_i$ and agrees with $Y_iZ/O$ throughout $W_i$, since every later component starts beyond its endpoint.
The residual triangular solution is zero at all preceding retained indices.
The full series $Y_iZ/D$ also vanishes before $a_i$, so every omitted earlier index has zero coefficient in this solution.
Successive substitution through the consecutive indices of $W_i$ gives exact equality there, and the subtracted quotients have no support there.

The first of the final $r$ rows is $b_i+u-r=b_i+h-n=l_i\ge a_i$.
The quotient in polynomial division has degree at most $l_i-1$ when nonzero.
The remaining poles lie in $S_i$, and the coefficient of $X^l$ in $(X-\alpha)^{-1}$ is $-\alpha^{-l-1}$, proving (5) including $l_i=0$.
Subtracting the indicated diagonal term leaves a row annihilating the kernel of earlier evaluation, hence a linear combination of those evaluation rows.
This proves (4) also when $n_i=0$, in which case the whole row factors through earlier evaluation.
The argument only recovers ordinary Taylor coefficients on the specified subspace.

### Volumes and finite places

In the Gram expansion for $tT^*$ each size $n$ minor of $T$ contributes its squared modulus times $t^{2n}$.
Selecting $n_i$ rows in each final block and $n$ columns is possible since $r\ge n_i$ and $h\ge n$.
The selected square part of $L$ is block lower triangular, so the row choices separate from the column choices and from each other.
Summing the squared products gives (6), with one empty choice of determinant one for every empty group.
For $R=[I_s\ F]$ the shift columns have blocks $-FU,U$ with $U$ unit triangular by monicity.
Their Gram determinant is $\det(I+F^*F)=\det(I+FF^*)=D_j(Q)$, including $j=s$.
The identity block gives $D_j(Q)\ge1$, and $Q=1$ gives the identity shift matrix.
Evaluation factors as $V_sR$, giving (7) by the squared absolute Vandermonde determinant.
The transpose in (4) conjugates the row Gram matrix when forming the column Gram matrix and preserves its real determinant.
Reversing the powers contributes the row factors $\alpha^{1-r}$, which have mean log modulus zero as do $\alpha^{-l_i-1}$ and $D(0)$.

Write $R_{ij}=\prod_{\alpha\in S_i}D_j(\alpha)$ for $i<j$.
The derivative product counts each unordered difference twice, giving $\Delta(D)=\prod_i\Delta(D_i)\prod_{i<j}|R_{ij}|^2$.
Consequently the two Vandermonde volumes divided by the derivative product leave exactly $\prod_{i<j}|R_{ij}|^{-1}$ outside the remainder determinants.
For each $i$, the product of later monic factors divides $Y_i$ over the field by distinctness and the first assignment.
Monic division keeps the quotient in the ring of integers.
Thus (8) supplies exactly one copy of each $R_{ij}$ from the numerator, up to absolute values.
This cancellation holds at every finite prime too, including primes dividing several cross-resultants, since the underlying products of differences agree up to sign.
The remaining $Z_i(\alpha)$ are nonzero algebraic integers, so each contributes the logarithm of its absolute norm divided by the field degree to $B$.
Their finite valuations can be positive.
All assignments persist under embeddings, and counting both complex embeddings gives precisely these norm averages.

### Scaling and the record consequence

The bound on $p$ leaves the cost $\frac M2\log(1+t^2)-n\log t$ after averaging (3) and (6).
Any dependence of the strictly lower blocks on $t$ drops out of the selected determinants.
The derivative of the cost is $((M-n)t^2-n)/(t(1+t^2))$, giving (2) at $t^2=n/(M-n)$ for $M>n$, including values below one.
For $M=n$ the cost is $\frac n2\log(1+t^{-2})$ and tends to zero.
Only this scalar inequality needs a limit.
The bound $\log(1+x)\le x$ gives (1).

Strict decrease excludes zero roots and proper factorizations by removal and additivity, and $e^\mu<2$ forces unit extreme coefficients.
Eventually Smyth's strict threshold gives reciprocity with constant term one, and inversion pairs the roots without fixed points.
For a root $\alpha$, a proper field $L=\mathbb Q(\alpha^j)\subsetneq K=\mathbb Q(\alpha)$ would give the lower degree unit $\gamma=N_{K/L}\alpha$.
Equal moduli over each embedding of $L$ give $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)>0$, contradicting strict decrease.
Thus the hypotheses for C933 v226 (3) hold, with the same shift determinant and total logarithmic measure.
In C933 v181 (7), $q\le G$ yields $G\ge(1/512-o(1))k_0$ for the even parameter $k_0\sim(2/\mu)^{1/3}$.

With $h=2d$ and $r=n=d$, the dilation has length $2d$ and $\mathcal L_{2d}(P)=dG+2d\mu$ since $P$ is rational.
Dropping $B$ and the nonnegative group terms in (1) and dividing by $d$ gives (9).
Each covering interval of length at most $d$ adds at most $3d-1$ indices after dilation.
Using $M\le3kd$, $\mu\le1$ eventually and $\log(3ek)\ll k$ proves $k(1+I)\gg G$ independently of the gaps.
After cancellation the reduced numerator is integral by monic division and the test requires at least one remaining pole.
Complete cancellation gives $n=0$ outside (1).
The argument supplies no upper bound on the covering number of an arbitrary lift.

### Source scope

I found the source evidence adequate for these uses.
I used Den09 for the total measure and integrability, Smy71 for the strict reciprocity threshold, Smy08 for the discriminant convention and Kni14 for the rectangular expansion with conjugation in the first factor.
I checked the cited project interfaces and their selected review scopes without reauditing the original publications or the complete upstream proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v338 statement](../../claims/Yin_C_G0904_v338.md#statement) | I checked the integral pair, support components, empty groups, heights and both bounds (1) and (2). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0904_v338.md#compression) | I checked radial convergence, contractivity and the triangular determinant in (3) on arbitrary occupied indices. |
| [Finding](#finding) | [First nonzero component](../../claims/Yin_C_G0904_v338.md#first) | I checked subtraction across gaps, the exact row range, residues and factorization (4) and (5). |
| [Finding](#finding) | [Block minors](../../claims/Yin_C_G0904_v338.md#minors) | I checked the row selections, both Gram conventions, unit factors and cancellation in (6) through (8). |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0904_v338.md#scale) | I checked the embedding average and optimization over all positive real scales including the endpoint case. |
| [Finding](#finding) | [Full orbit](../../claims/Yin_C_G0904_v338.md#record) | I checked (9), the covering estimate and the scope after cancellation. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the retained inspection of Section 1 in v1 for Haar probability, total measure and circle zeros. |
| [Finding](#finding) | [C904 v331 definitions](../../claims/Yin_C_G0904_v331.md#statement) | I matched the ascending remainder columns and Hermitian determinant. |
| [Finding](#finding) | [C904 v331 evaluation](../../claims/Yin_C_G0904_v331.md#hankel) | I checked (9) there and the shift Gram identity including the empty shift list. |
| [Finding](#finding) | [C904 v284 normalization](../../claims/Yin_C_G0904_v284.md#rows) | I compared the analytic exponential with the Euclidean boundary norm used here and checked the new joint contraction directly. |
| [Finding](#finding) | [C939 v3 convention](../../claims/Yin_C_G0939_v3.md#statement) | I matched the adjoint and the dimensions in the definition of graph volume. |
| [Finding](#finding) | [C939 v3 expansion](../../claims/Yin_C_G0939_v3.md#graphs) | I used (4) for a complex rectangular matrix independently of the arithmetic hypotheses for signed relations. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minimality among all integer competitors, the algebraic unit property of the roots, reciprocity and preservation of degree under powers. |
| [Finding](#finding) | [C933 v226 setting](../../claims/Yin_C_G0933_v226.md#statement) | I matched monicity, irreducibility and positive total measure. |
| [Finding](#finding) | [C933 v226 records](../../claims/Yin_C_G0933_v226.md#records) | I matched $G=(\log D_{2d}(P)-2d\mu)/d$ and its lower bound in (3). |
| [Finding](#finding) | [C933 v226 comparison](../../claims/Yin_C_G0933_v226.md#lengths) | I traced the lower bound for $G$ to the estimate at twice the degree. |
| [Finding](#finding) | [C933 v181 hypotheses](../../claims/Yin_C_G0933_v181.md#statement) | I checked the reciprocal even degree assumptions, all powers and the even parameter in (7). |
| [Finding](#finding) | [C933 v181 lower bound](../../claims/Yin_C_G0933_v181.md#linear) | I checked the deduction from (7) using the bound on the next increment. |
| [Finding](#finding) | [Smy71 statement](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169 for the monic irreducible record. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection of pages 169 through 175 and the exclusion of the constant endpoint in the theorem proof. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I matched the monic discriminant product in Section 9 for degrees at least two. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | I checked the recorded transpose convention in v3, Theorem 7 and Corollary 8 on page 16. |
| [Finding](#finding) | [R2913](Yin_R_G2913_v1.md#finding) | I confirmed coverage of the v331 evaluation and shift identities. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I confirmed coverage of the analytic denominator in v284. |
| [Finding](#finding) | [R2936](Yin_R_G2936_v1.md#finding) | I confirmed coverage of the complex expansion in C939 v3. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I confirmed coverage of the record threshold and relative norm descent. |
| [Finding](#finding) | [R2806](Yin_R_G2806_v1.md#finding) | I confirmed coverage of the v226 record hypotheses and determinant input. |
| [Finding](#finding) | [R2306](Yin_R_G2306_v1.md#finding) | I confirmed coverage of the coefficient and lower bound in v181 (7). |
