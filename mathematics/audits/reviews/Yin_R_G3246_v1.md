---
author: Yin
---

# Independent review of affine degree reductions at denominator at most the trace degree

## Finding

At 2027-01-01T09:20 UTC I found no mathematical gap in the full statement and proof of [C904 v349](../../claims/Yin_C_G0904_v349.md#statement).
For all sufficiently large $g$, the cube condition and the common denominator bound $D\le g$ leave exactly the constant rules allowed by the hypotheses and the two stated families at $D=g$.
For monic integral $S_c$ with $m(P_c)<\log(3/2)$, every monic integral divisor of (2) over $\mathbb Q$ has measure zero even if the full output has nonintegral coefficients.
At a strict record of positive measure the same conclusion holds throughout the class.

I reviewed the working file `mathematics/claims/Yin_C_G0904_v349.md` with SHA-256 `A6B37214664DB36DE23C09F37006CBD63E74EC99D5BCAC5BE52503D559E6A992`.
I worked for Sheng Yin as a separate Codex agent in a fresh context and had no role in developing the proof.
I received the fixed target, the review requirements and the mathematical scope without proof discussions, author defenses or a prior verdict.
I formed my initial findings from the candidate and the mathematical passages of its inputs with Claim assessment histories withheld.
I then compared the relevant input decisions, earlier findings and source evidence with the uses identified below.
This review concerns the intermediate Claim alone.

### The degree bound in the two applications of v348

I checked v348 with $C=1$ and distinguished the original degree $h$ from the auxiliary degree $d=h+1$.
Up to the factorization in v348 (11), the following estimates work uniformly for $d\le 2g-1$.

At the least index $q$ of maximal ratio $s/q$, the highest homogeneous term of the power sum is $-q a_{qs}e_s$ by the formal logarithm.
Alternation of the monic $2T_s(t/2)$ at $s+1$ extrema bounds the diagonal leading coefficient by $d/2$.
Averaging against a product of $s$ independent signs at the vertices isolates the specified squarefree coefficient with multiplier $2^s$.
Thus $2^s q\le dD$ and $q\binom gs\le dD/2$, forcing $s=O(\log g)$ and then $s\le2$.
For $s=2$ the quantities $U,V$ of v348 satisfy $(g-1)/2\le |U|\le g$ and $q|U^2-2V|\le g$.
This forces a nonzero $V$ of size $O(g^2)$, impossible on the grid of spacing $\binom g4/D$ even when index $2q$ is missing.
Hence $s=1$ and $q=j'$ is the first varying index.

At every order $rj'$ the leading diagonal coefficient gives $|\sum_i\lambda_i^r|\le d/(2j')$.
The generating function has a genuine pole at each reciprocal of a distinct nonzero parameter, since its residue is minus the multiplicity.
Bounded sums therefore put every parameter in the closed disk.

I checked the uniformity of the shift by the nearest integer $k$ in v348 (6).
Expansion over retained subsets preserves $DN_r\in\mathbb Z$.
On a putative sequence with $g|\beta|^2\to\infty$, the first $n$ with $D|\beta|^n<1/2$ is $O(\log g)$ and satisfies $n^2/(g|\beta|^2)\to0$.
For $n\ge4$ this follows from $|\beta|^2\ge(2g)^{-2/3}$, and for $n=2,3$ it follows directly from the sequence assumption.
The factorial ratio for terms of total order $v$ is at most $n^v$, so the exponent in (7) is $O(n^2/(g|\beta|^2))$.
The resulting $N_n=\beta^n(1+o(1))$ contradicts the grid.

Consequently $S_1=O(\sqrt g)$, and the bounds $E_3=O(g^{3/2})$ and $E_4=O(g^2)$ force both to vanish.
The two normalized moment identities then force $E_2=o(g)$, since a nonzero limiting first coordinate $u$ would give $-u^4/9=0$ and $u=0$ forces the second coordinate to vanish.
The grid forces $E_2=0$, and the increasing ratio $\binom gr/2^r$ through $\lfloor g/4\rfloor$ makes the Newton bound $O(g^{3/2}2^r)$ smaller than the first possible nonzero size for every remaining order in that range.
This gives $|\beta|\le5/(2g)$.
In the logarithm for $r>g/4$, ordered disjoint supports contribute exactly $r!/\prod_i s_i!$ choices.
After shifting, $D|N_r|$ is bounded at each induction step by $2g^2/(rj'2^r)+ge(5/(2e))^r$, which tends uniformly to zero.
This proves the induction through $g$ and leaves at most one shifted parameter nonzero.

For the original rule the branch $k=\pm1$ uses $g-1+\theta^2\le h/(2j')\le g-1$ with real exceptional parameter $\theta$.
This forces $h=2g-2$, $j'=1$ and $\theta=0$.
The first power sum saturates both endpoints, where all roots therefore coincide at a sign.
These two values of the second power sum and its leading coefficient give the quadratic $(g-1)(t^2-2)$.
Equality in the real-part estimate forces unit moduli and common real part $-kt/2$.
Conjugate pairing and the endpoint multiplicities yield $(X^2+ktX+1)^{g-1}$.
The diagonal determines the affine rule since $e_s(t,\ldots,t)=\binom gs t^s$.
Counting the $g-s$ omitted indices outside each chosen subset recovers (1) with $\epsilon=-k$ and verifies its grid.
Rolle's theorem between distinct traces together with retained multiplicities gives its disk property for either sign.
For $k=0$ the nonzero integer $D\theta/g$ has absolute value at most one, giving $D=g$ and $\theta=\pm1$.
This yields (3) of v349 with $j=j'$ and $\lambda=\theta$.

### Exclusion of the two highest coordinates

For $j\ge2$ the only possible index for $e_{g-1}$ is the equality case $j=2$, $q=2g-2$, already zero by (3), and $jg>h$.
For $j=1$ the polynomials $K_\pm$ are monic of degree $d$ and preserve the common grid.
Real coefficients pair each root with its conjugate, so multiplication of the stated modulus inequalities bounds the reversed term by $|H_c(X)|$ outside the disk.
The extra factor $X$ gives strict dominance there, including for roots of modulus one.

Reciprocity reflects an index $q$ to $d-q$, so any varying coordinate occurs by index $\lfloor d/2\rfloor\le g-1$.
The ratio bound excludes $e_g$ and gives $M_g=0$ when $j'=1$.
In (5) this forces $\theta=0$ for $k=\pm1$.
For $k=0$ the grid forces $\theta=\pm1$.
Including constant rules and $j'>1$, the possible first coefficients of $e_1$ multiplied by $g$ are $0,\pm1,\pm(g-1)$.
For $g\ge5$ two such values sum to $2\lambda$ only as $\lambda+\lambda$.
The reversed terms cancel in the sum of the first coefficients, giving exactly this required total after scaling.
Both auxiliary rules thus have $j'=1$ and $k=0$.
Their coefficients $M_{g-1}$ vanish, excluding the last possible reflected index for $e_{g-1}$.
Addition recovers $2XH_c$ and proves (4).

### Complex traces and divisibility

For each $n\ge1$ the logarithm gives $\deg_t p_n\le\lfloor n/j\rfloor$ even when $n>h$.
Multiplication by $u^{j\lfloor n/j\rfloor}$ clears every negative power after substituting $t=u^j+u^{-j}$.
On the unit circle this trace is real in $[-2,2]$, so the disk maximum principle bounds the polynomial by $h$.
For each fixed $0<|u|<1$ this gives $|u^np_n(t)|\le h$ simultaneously for all $n$.
The same pole argument applied to the multiset of scaled roots gives $|u\alpha|\le1$.

Each substituted term of $W$ has powers of $u$ between $n-js$ and $n+js\le2h$.
Equality at the lower end with exponent zero leaves exactly $1+\lambda z^j$ by (3).
The scaled root bound excludes zeros for $|u|,|z|<1$ with $u\ne0$, and the constant term handles $u=0$.
For fixed interior $z$, factoring in $u$ bounds each coefficient by $2^{2h}|1+\lambda z^j|$ even if the degree drops.
Continuity at each of the $j$ boundary zeros forces every coefficient to vanish there.
This polynomial identity holds for all $u$, so evaluation at both $u$ and $1/u$ for real $0<u<1$ gives two simple root sets of radii $u$ and $1/u$ at the same trace.
The product $(1+\lambda u^{-j}Z^j)(1+\lambda u^jZ^j)=1+\lambda tZ^j+Z^{2j}$ divides $A$, so $2j\le h$.
Division by this monic polynomial leaves remainder coefficients in $\mathbb Q[t]$ that vanish for infinitely many distinct traces.
Reversal at the prescribed degrees yields (6) with a monic quotient even if $A$ has degree below $h$.
The quotient inherits the disk bound on the full real interval, including repeated roots at the endpoints.

### The remaining coefficients

The weight $n-js$ is additive, and the weight zero series of the inverse factor cancels $1+\lambda tZ^j$ exactly.
Thus each varying term of $G^*$ has $n>js$.
At the maximal ratio with least $n$, no product of two or more positive indices can contribute at that ratio and order.
The power sum of $G$ therefore has leading coefficient $-nU$, giving $n|U|\le(h-2j)/2\le g-1-j$.

Both $(s+1)/(n+j)$ and $(s+1)/(n-j)$ exceed $s/n$ because $n>js\ge j$.
Hence $[Z^{n+j}t^{s+1}]A=\lambda U\ne0$.
By (4) the diagonal degree of $A$ in $t$ is at most $g-2$, so $2\le s+1\le g-2$ before applying the grid.
The corresponding binomial coefficient is at least $\binom g2$, giving $n|U|\ge g-1$ since $n\ge2$.
This contradiction leaves a fixed $B$, including $B=1$ when $h=2j$.
Diagonal uniqueness gives (2) with $\epsilon=-\lambda$, and the coefficient of $e_1$ multiplied by $g$ is $\lambda X^j B(X)$, proving integrality of $B$.
Conversely the average lies in $[-2,2]$, so both possible values of $X^j$ have modulus one and the claimed grid follows by multiplication.

### Monic integral factors and strict records

The sum of the $2g$ lifted roots is $e_1$.
Expanding the product of one plus each nonnegative radial excess bounds their total excess by $\exp(\mu)-1$.
Thus $|e_1/g|\le2+(\exp(\mu)-1)/g<5/2$ under the stated strict threshold.

A root $\alpha$ of a monic integer divisor is an algebraic integer, and so is $z=\alpha^j$, since it is an eigenvalue of the $j$-th power of the divisor's integral companion matrix.
For a root of the varying factor, $z\ne0$ and $z+z^{-1}=\epsilon e_1/g$.
A rational $z$ is an integer, and $|z|\ge2$ would give $|z+z^{-1}|\ge5/2$.
For irrational $z$ the rational quadratic is its minimal polynomial.
Clearing denominators and removing contents in that polynomial and its monic complementary factor in a monic integral annihilator gives two primitive integer factors up to rational scalars.
Their product is primitive by Gauss's lemma, so the product of the scalars is $\pm1$ and both integer leading coefficients have absolute value one.
The trace is therefore integral of absolute value at most two, giving $|z|=1$ in this case as well.
Roots inherited from $B$ lie in the disk, so the entire monic divisor has zero measure regardless of integrality of the output.

For (1) I checked C904 v28 with $m=g$ and $k=1$ for arbitrary complex traces.
In its scaled lift the regularized circle means are subharmonic separately since the Laplacian of $\tfrac12\log(|f|^2+\delta^2)$ in a holomorphic parameter is $2\delta^2|f'|^2/(|f|^2+\delta^2)^2$.
The decreasing limit gives the submean inequality by monotone convergence after subtraction from a local upper bound.
The circle formula gives $\log M$, with value $-\infty$ at the zero polynomial.
The normalized homogeneous factors have product norm bounded away from zero by compactness, justifying continuity of $M$ through degree loss.
Rolle's theorem on the distinguished boundary gives $M=1$, and successive disk bounds give $M\le1$ throughout.
When $\mu>0$ at least one inverse root coordinate is interior.
Setting it to zero introduces the factor $-X(g-1)/g$ times the lower degree scaled lift, so the bound there is strictly below one.
The strong maximum principle gives strictness at the chosen point and division by the product of the inverse root moduli gives $m(F_1)<\mu$.

Replacing $X$ by $-X$ preserves this estimate.
A monic rational complementary factor has nonnegative logarithmic measure, so any positive monic integral divisor would have measure at most $m(F_1)$ and degree at most $2g-2$.
This violates (9) of C933 v35 at a strict record of degree $2g$.
A constant rule has disk roots at every input.
The review makes no assertion for larger denominators or about the unrestricted measure problem.

### Source evidence and limits

I found the local source evidence sufficient for the external inputs used here.
I accepted the polynomial factorization and maximum principle in the 14 May 2023 Sha23 notes, Theorem 6.33 and Corollaries 6.34 and 7.52, at the recorded statement scope.
I checked the primitive product argument over $\mathbb Z$ recorded for Hun74, Lemma III.6.11, and used Smy08, arXiv math/0701397v2, Sections 1–4, for the normalized circle integral and total natural logarithm including the leading coefficient and multiplicities.
I relied on these local source inspections without reviewing the original external proofs.
The Chebyshev recurrence and the sign changes in v348 prove the required interval estimate directly.
The earlier reviews cover their indicated inputs at the original degree bounds.
I checked the additional degree in v349 separately.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0904_v349.md#origin) | I checked which coefficients remained undetermined in the second alternative of v348. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v349.md#statement) | I checked the quantifiers, both families, their converses, the constant case and the two factor assertions. |
| [Finding](#finding) | [Reciprocal polynomials](../../claims/Yin_C_G0904_v349.md#symmetric) | I checked the degree extension, reflection, enumeration of first coefficients and exclusion of both highest coordinates. |
| [Finding](#finding) | [Diagonal factor](../../claims/Yin_C_G0904_v349.md#factor) | I checked the complex trace estimate at all orders, the boundary zeros and division in the polynomial ring. |
| [Finding](#finding) | [Next ratio](../../claims/Yin_C_G0904_v349.md#second) | I checked the strict weight inequality, unique coefficient contribution, grid contradiction and reconstruction of the fixed integral factor. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G0904_v349.md#measure) | I checked the strict numerical threshold, individual integral roots, signed contraction and comparison with all lower degree competitors. |
| [Finding](#finding) | [C904 v348 statement](../../claims/Yin_C_G0904_v348.md#statement) | I applied the two alternatives with the denominator cap equal to the trace degree. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0904_v348.md#power) | I checked the formal logarithm and the bounds from alternation and sign averaging. |
| [Finding](#finding) | [First ratio](../../claims/Yin_C_G0904_v348.md#slope) | I checked the first attaining index and the exclusions for sizes two and above at both degree bounds. |
| [Finding](#finding) | [Diagonal parameters](../../claims/Yin_C_G0904_v348.md#diagonal) | I checked the leading coefficient identity and the pole argument with repeated and zero parameters. |
| [Finding](#finding) | [Centering](../../claims/Yin_C_G0904_v348.md#centering) | I checked the shifted grid, the uniform relative error and the moment identities through order four. |
| [Finding](#finding) | [Middle orders](../../claims/Yin_C_G0904_v348.md#middle) | I checked the Newton induction through the integer cutoff and the bound on the shifted mean. |
| [Finding](#finding) | [Final orders](../../claims/Yin_C_G0904_v348.md#last) | I checked the disjoint subset count and uniform decay of both errors through the last coefficient. |
| [Finding](#finding) | [Equality](../../claims/Yin_C_G0904_v348.md#equality) | I checked (11) in the extra degree and the saturated moments only in the original range. |
| [Finding](#finding) | [Derivative example](../../claims/Yin_C_G0904_v348.md#controls) | I checked both signs, the coefficient count and Rolle interlacing with multiplicities. |
| [Finding](#finding) | [C904 v28 statement](../../claims/Yin_C_G0904_v28.md#statement) | I identified the normalized first derivative lift and the positive measure hypothesis. |
| [Finding](#finding) | [Strict contraction](../../claims/Yin_C_G0904_v28.md#contraction) | I checked the scaled polynomial, circle means, strict interior inequality and return to the full root product. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I used the attained minimum and strict comparison in (9) over all nonzero integer polynomials of bounded degree. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, natural logarithm, integrable circle zeros and multiplicativity for nonzero polynomials. |
| [Finding](#finding) | [Sha23 polynomials](../literature/Sha23/readme.md#polynomials) | I checked the use of factorization with multiplicities and the closed disk bound for the cleared power sums. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked the content identity over the integers for the monic minimal polynomial of the powered root. |
| [Finding](#finding) | [C1010 v2 coordinates](../../claims/Yin_C_G1010_v2.md#statement) | I checked the trace lift and the cube convention used by v348. |
| [Finding](#finding) | [Chebyshev recurrence](../../claims/Yin_C_G1010_v2.md#powers) | I checked monicity and the values at successive extrema on the trace interval. |
| [Finding](#finding) | [C934 v9 comparison](../../claims/Yin_C_G0934_v9.md#classification) | I distinguished its alternating Laurent samples from the direct interval argument in v348. |
| [Finding](#finding) | [Extremal property](../../claims/Yin_C_G0934_v9.md#origin) | I located the comparison with the monic Chebyshev bound in DLMF Section 18.38(i). |
| [Finding](#finding) | [R3242](Yin_R_G3242_v1.md#finding) | I compared the fixed v348 proof bytes and the reviewed degree and source scope with the present invocation. |
| [Finding](#finding) | [R3243](Yin_R_G3243_v1.md#finding) | I checked the original scope of the second moment equality and the input bindings for v348. |
| [Finding](#finding) | [R562 v1645](Yin_R_G0562_v1645.md#trace-derivative-contraction) | I checked the recorded submean and strictness arguments for the contraction in v28. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the scope of the earlier review of the minimum and strict decreases used in (9). |
