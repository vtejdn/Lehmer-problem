---
author: Yin
---

# Exact recurrence intervals in periodic trace lifts

## Finding

At 2026-12-30T19:34 UTC I found **no mathematical gap** in the [statement of C992 v26](../../claims/Yin_C_G0992_v26.md#statement) or its proof of (1)–(8).
I reviewed all 15,215 bytes of the working file `mathematics/claims/Yin_C_G0992_v26.md` at SHA-256 `D114835A004768B5FB28D68518BC30E9E133921574BF2BF32822E83F2B973729`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the review questions, the Task setting and the main agent's startup and batch information, including notices of earlier adoptions.
I formed my initial findings from the candidate and the mathematical bodies of its inputs with assessment histories and selectors withheld.
I then checked the relevant decisions, earlier findings and source evidence.
I used no development dialogue, author defense or argument from C992 v25.

### The full modulus and the ends of the interval

Irreducibility in characteristic zero gives simple roots, and one torsion root would force all conjugates to have modulus one and $\mu=0$.
Monicity and $P(0)=1$ give units, and reciprocity gives both $P(X)=\prod_\alpha(1-\alpha X)$ and $P(\alpha^{-1})=0$.
Taking the logarithmic derivative gives $R/P=\sum_\alpha(1-\alpha X)^{-1}$.
The difference $E/G-R/P$ has every coefficient in $a\mathcal O_K$ at zero, so multiplication by $PG$ proves integrality of $Y$ for the entire ideal, including repeated prime factors.
Cancellation of the leading term in $R$ gives $\deg Y<T+d$, and $aY(\alpha)=(1-\alpha^T)\alpha P'(\alpha)$ never vanishes.

Each $b<j<c$ satisfies $d\le j<T$, so both parts of $GR$ have zero coefficient there and the convolution uses only the given entries, proving (5).
The $d$ entries from $j_0=b+1-d$ through $b$ determine the weights over $K$ because the evaluation matrix is Vandermonde with nonzero column factors $\alpha^{j_0}$.
Each exponential satisfies (5) at all indices by $P(\alpha^{-1})=0$.
When $c=b+1$ these initial entries are the entire segment and no equation inside the gap is needed.
Otherwise (5) determines the remaining entries through $c-1$.
The endpoint coefficients of $P$ are both one, so the recurrence propagates integrality of $u$ and the congruence $u\equiv t$ in both directions from the initial block.
This proves $n\ge1$ by the nonzero trace hypothesis and requires no agreement of $u$ with $E$ outside the segment.

The polynomial $U$ is integral and congruent to $R$ by its formal expansion.
An omitted $\beta$ forces $U(\beta^{-1})=0$, so $a$ divides the nonzero element $-\beta^{-1}P'(\beta^{-1})$ in $\mathcal O_K$.
Taking absolute norms removes the unit and bounds $b_a$ by the mean logarithm of the derivative modulus.
Every conjugate of $\beta^{-1}$ occurs equally often among all embeddings of $K$, since each embedding of its degree $d$ field has $[K:\mathbb Q]/d$ extensions.
The product of the derivative moduli is $|\operatorname{disc}P|$, proving the strict test (2).

For a boundary check take $P=X^2-3X+1$, $\alpha=(3+\sqrt5)/2$, $K=\mathbb Q(\sqrt5)$ and $a=\sqrt5$.
Here $0<\log\alpha<1$, both roots reduce to $-1$ modulo $a$, and $t_0=2$ survives.
Repeat the four entries $2\alpha^j$ for $0\le j<4$ periodically.
They meet the congruence for every integer $j$, and (5) holds at $j=2,3$, so $b=1,c=4$ is admissible.
Only $\alpha$ occurs even though $b_a=(\log 5)/2=d^{-1}\log|\operatorname{disc}P|$.
The two successive real rows here are proportional, illustrating why the rational independence argument in the opening comparison needs its field hypothesis.

### Rank, integrality and the gap bound

For $l=\lfloor(N+1)/2\rfloor\ge n$, the last Hankel index is $j_0+2l-2\le c-1$.
Use the distinct nodes of $S$ and residues $r_\alpha=w_\alpha\alpha^{j_0}$ in C904 v331.
The expansion of $B/D$ at infinity begins with the shifted moments, so multiplication by monic integral $D$ gives integral coefficients of $B$ even if individual residues have denominators.
Every $B(\alpha)=r_\alpha D'(\alpha)$ on $S$ is nonzero.
In each embedding the matrix is $V^{\mathsf T}\operatorname{diag}(\sigma r_\alpha)V$ with $V$ the $n$ by $l$ evaluation matrix at the embedded nodes.
The first $n$ columns of $V$ form an invertible square matrix, so $V$ is onto and its ordinary transpose is injective.
This gives rank exactly $n$.
The product of the positive singular values in C904 v331 (2) is $D_l(D^\sigma)|\sigma(\prod_{\alpha\in S}B(\alpha))|$.
The second factor has nonnegative mean logarithm by its nonzero integral norm.

The shift Gram identity of C904 v331 applies to every monic $D^\sigma$.
C933 v181 starts with $|P(0)|=1$, which can fail for $D^\sigma$.
After projecting a shift off the span of the later shifts, the residual has the form $X^jD^\sigma W$ with $W(0)=1$.
Thus $m(W)\ge0$ by the centered Jensen formula, including boundary zeros, and the squared coefficient norm is at least $\exp(2m(D^\sigma))$ by circle orthogonality and the logarithmic mean inequality.
This gives the required prediction bound directly for every subset under consideration, including the empty product when $l=n$.
Each selected root has uniform image in $\Omega$, so linearity gives $\mathbb E_\sigma m(D^\sigma)=n\mu/d$ even for nonnormal $K$ and $l<d$.
Multiplication over the $l-n$ shifts proves (6).

Writing $M_{E,\sigma}=\max_{0\le j<T}|\sigma E_j|$, the sum of the $n$ positive squared singular values is at most $l^2 M_{E,\sigma}^2$.
The arithmetic and geometric mean inequality and division of (6) by $n$ give the upper comparison in (7).
The lower comparison follows from $2l\ge g+d-1$ and $n\le d$.
If $l<n$, then $g+d-1\le 2n-2$ already gives $g\le d-1$, covering the small degrees too.
A fixed nonzero entry of $E$ and its absolute norm imply $L_E\ge0$.
For $l\ge n$ set $u=g\mu/d$ and use $l/\sqrt n\le g+d\le(d/\mu)(1+u)$ and $(1+1/d)\mu\le2$.
Absorbing $\log(1+u)\le u/2+1$ proves the gap estimate in (1).

### Coefficient bounds at every embedding

For $0\le j<T$, averaging $E^\sigma(\xi)\xi^{-j}$ over all complex $T$-th roots recovers $\sigma E_j$ by geometric summation.
This works for $T=1$ and does not require $K$ to contain all $T$-th roots of unity.
Taking absolute values and factoring out $|\sigma a|$ before taking logarithms gives $L_E\le b_a+V_E$.
The norm of $a$ gives $0\le b_a\le h(a)$, with both complex embeddings counted in each pair.

At finite places integrality and monicity give joint maximum one for $Y,P$.
Factoring $|P|$ out of the circle maximum almost everywhere gives joint height $\mu+I(Y/P)$, with integrable logarithmic singularities.
C904 v284 (1)–(3) therefore supply the same pair $U_0,V_0$ over $K$ with the three required bounds.
Every difference of original exponents has magnitude at most $T+d$, so every new Laurent exponent has magnitude at most $s(T+d)$.
In $h_{\rm coeff}(U_0,V_0)-h_{\rm coeff}(V_0)$ the archimedean contribution is exactly $\mathbb E_\sigma\log B_\sigma$ and every finite contribution is nonnegative.
The product formula applied to any nonzero denominator coefficient gives $h_{\rm coeff}(V_0)\ge0$, proving (8) without choosing a common integral scaling.

At a fixed embedding the angular derivative is bounded by $T(T-1)M_\sigma/2$ from the coefficient integrals.
The stated arc stays above $M_\sigma/2$, and the deletions leave at least $0.08/T^2$ radians distributed among at most $d+1$ pieces.
One piece has length at least $1/(100dT^2)$ even if a phase repeats or the arc crosses the angle origin.
Minimizing distance to each ray gives $|z-\alpha|\gg1/(dT^2)$ there and hence $|R/P|\ll d^2T^2$.
The roots of $P$ are permuted at each embedding.

The $m$ samples fit since $(m-1)\theta<1/(100dT^2)$.
For two distinct exponents the absolute phase difference lies between $\theta$ and $2s(T+d)\theta<1$, giving chord distance at least $\theta/2$ even for negative exponents.
The sum of the absolute values of the coefficients of each interpolation factor is at most $4/\theta$.
Applying the product polynomial's coefficients to the samples isolates $c_i z_0^{l_i}$, so choosing a largest coefficient gives the stated lower bound on one denominator value, also for $m=1$.
At this point both denominators are nonzero and $|G|\le2$.
In the embedded identity $E=GR/P+aU_0/V_0$ the numerator $U_0$ has modulus at most $s B_\sigma\max_i|c_i|$, giving the bound for $M_\sigma/2$.
Since $B_\sigma\ge1$, the logarithm costs at most $\log^+|\sigma a|+\log B_\sigma+O(s\log(sdT))$ using $T+d\le 2dT$.
Averaging and applying (8) gives the second coefficient estimate in (1), with coefficient one on $h(a)$.

### Counting the intervals and taking limits

For $T\ge d$ the segment has $T-d+2$ indices.
At most $kd$ are covered and at most $k+1$ uncovered runs remain, even with overlapping intervals.
A run of length $r\ge2$ gives $g=r-1$ and singletons cost at most one each.
Together with the trivial range $T<d$ this gives the preliminary period bound and the first line of (3).
For the second line take the stated $A=C_1(k+1)ds/\mu$ and divide by $A$.
Substituting $T=Au$ leaves $u\le h(a)/s+H+1+\log(sd/\mu)+\log A+\log u$.
The inequality $\log u\le u/2$ holds for every $u>0$, and $\log A=\log C_1+\log(s(k+1)d/\mu)$.
Multiplying back gives exactly the dependence in (3), including the term involving $h(a)$ outside the factor $s$.

On shrinking strict records C933 v233 (1) gives a deficit $\log d-d^{-1}\log|\operatorname{disc}P|\ge C\mu^{-1/3}\log(1/\mu)$ eventually.
This exceeds every fixed $C_0$, proving the stated uniform consequence of (2).
The deficit is at most $\log d$ by the nonzero integer discriminant, so $\mu^{-1}\ll(\log d)^3$.
For $H=o(\log\log d)$, the explicit double exponential gives $\log s\le\exp(O(1+H))=(\log d)^{o(1)}=o(\log d)$.
The second line of (3) now gives (4), and the first gives the alternative under the two hypotheses on $k$ and $b_a+V_E$ alone.
The discriminant input uses an established count of primes and adds no conjectural distribution hypothesis.

### Evidence and limits

I checked the selected proved decisions and the applicable passages and bindings of [R2221](Yin_R_G2221_v1.md#finding), [R2913](Yin_R_G2913_v1.md#finding), [R2306](Yin_R_G2306_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding) and [R2817](Yin_R_G2817_v1.md#finding).
The respective mathematical bodies of C904 v284, C904 v331, C933 v181, C933 v35 and C933 v233 through the final prose newline before assessment match the digests in those findings.
I used this coverage at the stated interfaces and checked the substitutions above.
I found no missing substantive source input.
I used the five local source inspections below for their specified formulas and conventions, including the centered formula (1.2) in Hay59 and the degree normalization in BGH21.
I did not re-audit the original source proofs or the entire transitive proof chain.

These tests apply to the given period and the support after clearing all of $1-X^T$.
For example, repeating just the first two entries of the quadratic example gives a lift with periods two and four.
Clearing the denominator for period four multiplies the nonzero numerator for period two by $1+X^2$, changing its degree and support.
The proof supplies no lift with the required small cost and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v26, setting](../../claims/Yin_C_G0992_v26.md#origin) | I checked the distinction between rational independence and the surviving nodes over a number field. |
| [Finding](#finding) | [C992 v26, statement](../../claims/Yin_C_G0992_v26.md#statement) | I checked the polynomial, field, full ideal, trace, height and support hypotheses and all conclusions (1)–(4). |
| [Finding](#finding) | [C992 v26, recurrence](../../claims/Yin_C_G0992_v26.md#recurrence) | I checked integrality, nonvanishing, (5), the shortest segment, propagation and the discriminant test. |
| [Finding](#finding) | [C992 v26, determinant](../../claims/Yin_C_G0992_v26.md#hankel) | I checked the shifted residues, rank, integral product, residuals, embedding mean, (6)–(7) and the short lengths. |
| [Finding](#finding) | [C992 v26, coefficients](../../claims/Yin_C_G0992_v26.md#coefficient) | I checked both estimates in (1), the place comparison (8), the common arc and the interpolation constants. |
| [Finding](#finding) | [C992 v26, period](../../claims/Yin_C_G0992_v26.md#period) | I checked run counts, inversion of the logarithm, both asymptotic ranges and the full denominator restriction. |
| [Finding](#finding) | [C986 v5, rational comparison](../../claims/Yin_C_G0986_v5.md#single) | I checked where rationality enters the independence argument as context for the rank example. |
| [Finding](#finding) | [C933 v35, records](../../claims/Yin_C_G0933_v35.md#records) | I checked minimality through the given degree and strict improvement over all smaller degrees in (9) for the shrinking records. |
| [Finding](#finding) | [C933 v233, discriminant](../../claims/Yin_C_G0933_v233.md#statement) | I used (1) for irreducible unit polynomials of sufficiently small positive total measure in (2) and (4). |
| [Finding](#finding) | [C904 v331, statement](../../claims/Yin_C_G0904_v331.md#statement) | I matched the unit nodes, nonzero residues, first moments and allowed matrix sizes in (1)–(2). |
| [Finding](#finding) | [C904 v331, moments](../../claims/Yin_C_G0904_v331.md#moments) | I checked the triangular coefficient identity (8) on the moments shifted by the initial index. |
| [Finding](#finding) | [C904 v331, singular values](../../claims/Yin_C_G0904_v331.md#hankel) | I checked the ordinary transpose, rank, evaluation product and shift Gram normalization at every length at least the subset size. |
| [Finding](#finding) | [C904 v331, subset mean](../../claims/Yin_C_G0904_v331.md#subset) | I checked the equal extension counts and mean measure of the selected roots independently of the longer matrix comparison. |
| [Finding](#finding) | [C933 v181, setup](../../claims/Yin_C_G0933_v181.md#statement) | I checked the coefficient norm, empty determinant and the restriction on the constant coefficient in the ambient statement. |
| [Finding](#finding) | [C933 v181, prediction](../../claims/Yin_C_G0933_v181.md#shifts) | I checked the projection argument in (9) and the direct residual estimate for the actual subset polynomials. |
| [Finding](#finding) | [C904 v284, sparse pair](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint height in (1), all three simultaneous bounds in (2) and the growth of the explicit integer in (3). |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the probability integral and total root formula including the leading coefficient in the v1 preprint convention. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute logarithmic height over any containing field in v5, Section 2, page 4, for integral elements. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I used the Section 9 discriminant product for a monic polynomial with simple roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula in Part I, Section 1.2, for polynomial multipliers equal to one at zero, allowing circle zeros. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | I checked the normalized finite transform in v5, Section 1, for a complex function on the cyclic group. |
