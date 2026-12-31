---
author: Yin
---

# Independent review of the coefficient test for an integer trace recurrence

## Finding

I found no mathematical gap in (3)–(5) of [C1004 v5](../../claims/Yin_C_G1004_v5.md#statement) under the stated hypotheses.
The prefix in (3) is uniform in the finite order $r$, and the exact equation in (4) uses the additional condition $r=o(m)$.
The circle bound (5) uses only the polynomial hypotheses.
This is an intermediate proof review and gives no Task verdict.

I reviewed the entire working file for Sheng Yin at 2026-12-30T22:57 UTC as an isolated Codex reviewer with no role in proof development.
Its SHA-256 was `335DE1318AF9B17C4FDE1FC597FB4B91AD3E12C80221B1B25A9BECDBB7ACB6AD`.
The assignment supplied the research scope, the adoption of v2 and the points to test.
I formed my initial findings from v5, the mathematical body of v2 and the cited calculations in C904 v341 and C999 v11 before consulting the input decisions, source evidence and R2968.
I used no development dialogue, author defense or other C1004 candidate.
The origin section supplies motivation.

### Roots and logarithmic derivatives

The Den09 audit for arXiv v1, Section 1, uses the total natural logarithmic convention with the leading term $\log|a|=0$ here.
The unit product of the root moduli makes the positive and negative logarithmic masses equal, so inversion preserves $\mu$ and $g\le\mu$.
For the proposed length, the minimum tends to infinity and $m\le(\log N)^2$, while $mg/\log N\le\sqrt g$ for $g>0$ and the product vanishes for $g=0$.

The reverse $z^N P(1/z)$ is monic integral.
By the content rule of Hun74, Lemma III.6.11, clearing denominators and taking primitive factors leaves a primitive product, whose scalar is a unit by primitivity of the reverse.
Taking positive leading coefficients makes each factor monic, and separability gives constant multiplicity on each irreducible root set.
Thus a nonempty layer of size $n$ has an integral nonzero discriminant, including the empty product for $n=1$.
Only distinct roots within that layer enter the ordered off-diagonal product.

For $w=w_\beta\overline{w_\gamma}$ the smoothing difference $|1-\rho w|^2-\rho|1-w|^2$ equals $(1-\rho)(1-\rho|w|^2)$.
On opposite sides reflection gives the normalized distance exactly, and on the same side the squared excess before smoothing is $(1-|w_\beta|^2)(1-|w_\gamma|^2)$.
Consequently the off-diagonal loss is at most $n(n-1)|\log\rho|/2+2(n-1)\mu$ by the discriminant, and the diagonal adds at most $n\log N$.
Absolute convergence at $\rho<1$ gives the sum of squared moments, and Cauchy–Schwarz across at most $l$ layers costs at most a factor $l$ on their sum.
This handles repetitions even when reflected points coincide.

On the unit circle each exterior $\beta$ satisfies $|1-\beta z|=|\beta|\,|1-w_\beta z|$.
Smoothing the resulting product over all roots and applying Cauchy–Schwarz with $\sum_{j\ge1}\rho^j/j=\log N$ gives (5), with zeros allowed by the upper bound.
These calculations verify the uses of C904 v341 and C999 v11 directly, without their record or reciprocity assumptions.
Since $P(0)=1$, formal division gives integral $t_j=-\sum_\beta\beta^j$ with multiplicities.
The exterior depths sum to $\mu$, so replacing reflected powers costs at most $2j\mu e^{jg}$.
Summing (6) costs $O_l(m^{3/2}\sqrt{N\log N}\,\rho^{-m/2}+m^2\mu e^{mg})$.
Here $\rho^{-m/2}=1+o(1)$ and $e^{mg}=N^{o(1)}$, giving the required $N^{1/2+o(1)}$ bound and $O_{j,l}(\sqrt{N\log N})$ at fixed indices.

### Uniform expansion and minors

In the quotient modulo $z^{m+1}$, the truncated coefficient norm is submultiplicative and $\theta$ has norm at most $m$.
The product rule gives $F_{i+1}=(\theta F_i+TF_i)/N$ with $F_0=1$, using the original degree $N$ at every step.
With $q=(m+\|T\|_m)/N\le N^{-1/2+o(1)}$, the tail after multiplication by $N$ costs at most $Nq^3/(1-q)$ since every $\|a_i\|\le1$.
This bound is independent of $r$.
The remaining derivative term costs at most $m\|T\|_m/N$, so both errors are at most $N^{-1/2+o(1)}$.

Put $A=a_1T$ and $B=Na_0$.
The quadratic term has norm at most $\|T\|_m^2/N\le N^{o(1)}$, whence $\|A+B\|_m\le N^{o(1)}$ and $\|B\|=\|B\|_m\le N^{1/2+o(1)}$ once $m\ge h$.
Factoring $A^2-B^2$ therefore bounds $\|a_2(A^2-B^2)/N\|_m$ by $N^{-1/2+o(1)}$.
After multiplication by $a_1^2$ this gives exactly the plus sign and the factor $N a_2a_0^2$ in (7), also for $r=1$ with $a_2=0$.
The polynomial part has degree at most $3h\le e$.

Each shifted column combination reads coefficient $i+e+b$ of $WT$ between $e+1$ and $m$.
Dividing by $\|a_1\|^3$ loses at most $N^{1/(4(e+1))}$.
The reversed polynomial $z^eW(1/z)$ is nonzero even when its degree drops, so its first $e+1$ translates are independent by cancellation in the polynomial ring.
Coordinate vectors span the ambient space, hence some completion works at each normalized $a_1$.
The maximum absolute determinant over the finite set of completions is continuous and strictly positive on the compact complex coefficient sphere in fixed degree, giving a uniform lower bound.

There are $e+1$ small columns and $e$ original columns in each transformed minor.
The exponent is $(e+1)(-1/2+1/(4(e+1)))+e/2=-1/4$, with a uniform $o(1)$ over row choices.
Dividing by the completion determinant still gives modulus below one eventually, so every original integer minor vanishes.
The rational column relation with last index $b$ gives $D(0)=1$ and zero coefficients of $DT$ from $b+1$ through $m-2e+b$.
Truncating $DT$ at $b$ and dividing by $D$ gives degrees at most $b\le2e$ and matches through $m-2e$, including the zero approximation for $b=0$.

### Fixed input and source scope

For v2 take $s=2e$, $M=m-2e$ and $X=N$.
We have $M/\log N\to\infty$ and $\max_{j\le M}|t_j|\le N$ eventually, with $s$ fixed even for $h=0$.
The adopted v2 argument and R2968 cover this rational approximation, including a possible polynomial part.
The pre-assessment body of v2 with its terminal newline matches the SHA-256 recorded in R2968.

One constant in the shift argument deserves precision.
The direct cofactor estimate gives $b!\,X^b$ per entry of $H_0^{-1}H_j$ and $b\,b!\,X^b$ for its row sum, as used in R2968, where $b$ here is the reduced denominator degree.
This latter bound suffices since $b\le s$ and $j/\log X\to\infty$.
Primitivity of the multiplication determinant modulo every prime forces $a^j\mid\det H_0$, including when the characteristic divides $j$.
Thus $a=1$ eventually, and the finite integral coefficient box then forces all root moduli to be at most one, which also implies the sharper root bound written in v2 eventually.
The extra factor has no effect on the input used here.

The bounded power argument in v2 establishes the root of unity conclusion locally, consistent with Smy08, arXiv v2, p. 322.
For the prime step I checked Sut21, Section 18.4, p. 8, for the relative count in each fixed reduced class and Ked07, Theorem 4, p. 3, at modulus one for $\pi(x)\sim x/\log x$.
At $x=M/J$ and $x/2$ with $J=s+(s+1)L_s$, the difference is asymptotic to $M/(2J\varphi(L_s)\log M)$.
The logarithm of their product is $\gg_s M$, so it eventually exceeds the logarithm of the $O_s(N)$ bound on every cleared difference.
The congruences include the initial indices as well as enough tail nodes to force constant class polynomials, and the unit orbits give dependence only on the gcd with $L_s$.
The triangular divisor equations then recover integer exponents and the prefix of $P$, with $\sum_{b\mid L_s}b|u_b|$ controlled by the first $L_s$ traces.
Since $L_s$ depends only on $h$, the fixed-index estimate gives (3) with the stated dependence on $h,l$.
I found the recorded source evidence sufficient for these uses and accepted the cited statements at that scope without reauditing the original source proofs.

### Exact rational solution

Write $L=L_s$, $E=1-z^L$ and $B=E\theta U/U$.
Each divisor $b\mid L$ contributes $-b u_b z^b E/(1-z^b)$ to $B$, a polynomial of degree at most $L$ even for negative exponents.
For $Q_i=E^i((\theta/N)^iU)/U$ the identity $NQ_{i+1}=E\theta Q_i-i(\theta E)Q_i+BQ_i$ gives $\deg Q_i\le iL$ from $Q_0=1$.
Consequently $E^r\mathcal L U/U=\sum_i a_i E^{r-i}Q_i$ has degree at most $h+rL$.
The operator preserves vanishing through $M$ and both $E$ and $U$ are units at zero, so this polynomial vanishes through $M$.
For $r=o(m)$ its degree is eventually less than $M$, proving (4) in the rational function field.

The lower bound on $\|a_1\|$ remains a hypothesis.
For example, with $h=0$, $l=1$ and $m=\lfloor(\log N)^2\rfloor$, both $1+z^N$ and $1-z^N$ have $\mu=g=0$ and solve $((\theta/N)^2-\theta/N)P=0$ with the same rational solution $U=1$ matching both through the tested prefix.
Thus even the exact equation can leave the original polynomial undetermined.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G1004_v5.md#origin) | I separated the motivation from the mathematical inputs. |
| [Finding](#finding) | [Coefficient test](../../claims/Yin_C_G1004_v5.md#statement) | I checked the normalizations, sequence hypotheses, quantifiers and conclusions (3)–(5). |
| [Finding](#finding) | [Layers and moments](../../claims/Yin_C_G1004_v5.md#moments) | I checked reflection, layer discriminants, the circle bound, integrality and the full range of (6). |
| [Finding](#finding) | [Quadratic error](../../claims/Yin_C_G1004_v5.md#expansion) | I checked the uniform tail, degree scaling, square substitution and polynomial degree in (7). |
| [Finding](#finding) | [Minors](../../claims/Yin_C_G1004_v5.md#minors) | I checked all column indices, compactness, the determinant exponent and the rational prefix including zero. |
| [Finding](#finding) | [Exact equation](../../claims/Yin_C_G1004_v5.md#solution) | I checked the specialization of v2, the exponent bound, denominator clearing and the extra order restriction. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked total natural log measure including the leading coefficient and unit circle zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content argument for integral monic factors in each squarefree layer. |
| [Finding](#finding) | [C904 v341](../../claims/Yin_C_G0904_v341.md#arcs) | I checked the reflected pair inequality and the smoothing identity used within a layer. |
| [Finding](#finding) | [C999 v11](../../claims/Yin_C_G0999_v11.md#bounds) | I checked the circle estimate and exterior power correction with the radius and multiplicities of v5. |
| [Finding](#finding) | [C1004 v2](../../claims/Yin_C_G1004_v2.md#statement) | I checked (1)–(3) with $s=2e$, prefix length $m-2e$ and height bound $N$. |
| [Finding](#finding) | [Shift in v2](../../claims/Yin_C_G1004_v2.md#shift) | I checked reduced tails, primitive powering, the row sum constant and bounded torsion orders. |
| [Finding](#finding) | [Classes in v2](../../claims/Yin_C_G1004_v2.md#classes) | I checked the two prime counts, congruences, fixed interpolation nodes and initial exceptions. |
| [Finding](#finding) | [Product in v2](../../claims/Yin_C_G1004_v2.md#product) | I checked recovery of integral exponents, their weighted bound and the exact length of agreement. |
| [Finding](#finding) | [Adoption of v2](../../claims/Yin_C_G1004_v2.md#decision-finite-cyclotomic-recovery) | I checked the selected arguments and the absolute prime count supporting the adopted implication. |
| [Finding](#finding) | [R2968](Yin_R_G2968_v1.md#finding) | I compared the prior independent coverage and the bound used there with the matching v2 body. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the attribution of the root of unity conclusion proved by powers in v2. |
| [Finding](#finding) | [Sut21](../literature/Sut21/Yin_U001.md#fixed-progression-pnt) | I checked the relative count for the fixed reduced residue classes in v2. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the absolute prime count at modulus one used at both endpoints in v2. |
