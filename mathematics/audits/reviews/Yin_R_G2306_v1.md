---
author: Yin
---

# Independent review of the projection, length and prediction estimates in C933 v181

## Finding

At 2026-12-27T11:53 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0933_v181.md#statement), the proof of (1) through (8) or the stated application to strict records.
I reviewed the entire working file `mathematics/claims/Yin_C_G0933_v181.md` at SHA-256 `1CB2EF23E96764466B526E2BB16BC5515FFD74F16271B5BD93B1CD3309959B2D`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical arguments of C933 v178, C917 v80, C916 v1 and C933 v35 with assessment histories withheld.
I then checked the relevant decisions, earlier findings, source evidence and the arithmetic congruence at the interfaces below.
This review concerns an intermediate result and makes no Task determination.

### Shift determinants and projection

I used the total natural logarithmic measure with Haar probability, counting every root with its multiplicity.
Write the remainder matrix as $[I_d\ C]$ and the lower square block of the shift matrix as $V$.
Monicity makes $V$ unit upper triangular, and the zero remainders of the shifts give the upper block $-CV$.
Thus the two Gram determinants agree by $\det(I+C^*C)=\det(I+CC^*)$, including the empty determinant at $s=d$.
This argument needs no simplicity of roots.

Removing the first shift at length $d+j+1$ leaves an isometric translate of the shifts at length $d+j$.
The squared distance of the first shift to their span is the minimum squared product norm over complex multipliers of degree at most $j$ with constant term one, proving the ratio in (9) also at $j=0$.
The shifts are independent, so the determinants are positive and their ratios and logarithms are continuous at fixed degree and indices.
The root formula gives $m(U)\ge\log|U(0)|$ for the admissible multipliers.
The integrable logarithms at circle zeros allow the logarithmic mean inequality, giving $\log E_j(P)\ge2\mu$.
Nesting makes these logarithms nonincreasing, so the next excess $q$ lies between zero and the average $G$ of the first $d$ excesses.

Expanding the squared distance gives the scalar $e^{\lambda_i}$ and the nonnegative addition $2\cosh\lambda_i-2$ even at a projected zero.
The scalars multiply to one and $\sum_i|\lambda_i|=2\mu$ by monicity and $|P(0)|=1$.
This proves the pointwise lower comparison and its consequences for all the minima and their products.
For the upper comparison the other factors are squared moduli of linear polynomials with the indicated rescaling, so $Y$ has $s-d$ independent columns in dimension $s-1$.
The form for the remaining factor is positive definite since multiplication by $X-z$ is injective.
Its upper adjacent entry is $\int w|w-z|^2\,d\nu(w)=-z$ and the lower one is its conjugate.

In the eigenbasis I applied Cauchy–Binet to the pair $\overline{Y'}$ and $\operatorname{diag}(v_j+x)Y'$ with the transpose convention.
Each nonzero contribution increases by the product of $1+c/v_j$ over its selected rows, bounded by the product over all rows.
Zero minors stay zero.
The adjacent entries have product one, giving the recurrence in (10) with diagonal $2\cosh u$.
Its solution at size $s-1$ is the sum of the $s$ exponentials with exponents $(s-1-2i)u$ for $0\le i<s$.
The denominator at $u=0$ is $s$, so the ratio equals one there and is at most $e^{(s-1)u}$ throughout.
Summation costs at most $2(s-1)\mu$ in log determinant, leaving $2(d-1)\mu$ after normalization.
The empty case and $d=1$ satisfy (1) directly.

### One partition at all comparison lengths

For $d\ge1$ the leading and constant terms of the rotation polynomial together contribute two to its mean square.
Thus one can impose the strict product inequality, even for coincident labels.
At $h\ge2d$ an unused predecessor remains available during every assignment.
A label assigned to position $p$ in its run must lie strictly between this predecessor and position $p$ in the forward lift.
Successive runs are separated by an unused point, so these half-open arcs are disjoint even across the cut.
The run sizes partition $d$, giving $d\le K_h\le d^2$.

For distinct nodes evaluation gives $V_t=V_d R_t(P^\circ)$, so the common factor $\Delta_d$ cancels in comparing any two lengths.
In the grid lower bound of C917 v80 the unused rows cost at most $h^{(h-d)/2}$ against the full grid determinant of modulus $h^{h/2}$.
The disjoint spans put each pair from different runs in the cyclic order required for the chord product inequality.
For positions $p<q$ in a run of size $r$, the grid chord is at least $4(q-p)/h$ while the two cross distances are at most $2\pi r/h$.
After extracting the factors of $W$, the losses in logarithms from $r/(q-p)$, the powers of $\pi$ and the single denominators are bounded by $r^2,2r^2,2r^2$ respectively.
The numerator product is controlled globally.
This verifies the cost $5K_h$ in (11).

The divided differences use original rows throughout, so the triangular determinant removes each within-run distance once from the square root of the Gram determinant.
At order $j$ the geometric series has zero coefficient below $j$ and at most $\binom nj$ unit terms in column $n\ge j$.
Hence the norm bound $\sqrt t\binom tj$ holds for every $t\ge d$, including $j=r-1$ at $t=d$.
The factorial product is $\prod_{p<q}(q-p)$ and $\sum_{p<q}\log(r/(q-p))\le r^2$ by the decreasing integral bound.
Restoring the distances gives the same $W$ and the factor $(t/h)^{(K_h-d)/2}$ in (12).
Division by (11) thus gives coefficient $K_h$ on $\log(t/h)$ and additive cost $2(1+5)K_h$ after squaring.
Taking $t=d$ in $A_t-A_h\le K_h(\log(t/h)+12)$ gives $K_h L_h\le A_h$ with $L_h=\log(h/d)-12$ because $D_d(P^\circ)=1$.
For $t\ge h>e^{12}d$ both the coefficient multiplying $K_h$ and $L_h$ are positive, yielding (3).

I checked the arc bound in C917 v80 at $r=N=d$ and $M=2d$.
Its polynomial differs from $P^\circ$ by a unit scalar, and each disjoint arc has length $r_C/(128M)$ with $r_C$ distinct nodes.
In the translated disk calculation the selected zeros have distance at most $2\pi r_C/(128M)$ from a center on this arc, inside radius $r_C/M$.
The squared translation cost is at most $e^{2r_C}$, so damping by $e^{-3r_C}$ and integrating once per count costs at most $2\log X/(e-1)$ for the nonconstant part at squared norm $X$.
The constant part costs at most $2e^{-3}$ times the union length, which is at most $\sum_C r_C^2/(128M)$.
The loss coefficient $2\log(128/(2\pi))-3-2e^{-3}$ exceeds $1+2/(e-1)$.
This gives (13) with $128M=256d$.

For a fixed grid and label order, moving every label within its open cell preserves the ordered list of grid points it encounters.
Induction preserves every assignment, hence the runs and $K_h$.
Distinct approximations can also preserve the strict product inequality by continuity.
Both cancellations involving $W$ and $\Delta_d$ occur before passage to the limit.
The positive shift determinants and $E_d$ then pass to the limit for each fixed index.
The approximating partition is independent of $t$, so the resulting single $K_h$ works simultaneously for every $t\ge d$ and also in (13) at $h=256d$.

### Arithmetic transfer and growth

Preservation of degree makes $\mathbb Q(\alpha^p)=\mathbb Q(\alpha)$, so $P_p$ is the minimal polynomial with measure $p\mu$.
Substitution of $X^p$ descends to the indicated integral quotients since $P$ is monic and divides $P_p(X^p)$.
The powered basis is a rational basis, giving a nonzero integer determinant of absolute value at least one.
The selected columns end at exponent $p(N-1)$ inclusive, and the omitted columns add a positive semidefinite matrix to the row Gram matrix.
The correction in (14) follows from $t_p-d-p(N-d)=(p-1)(d-1)$.
Applying (1) at $t_p$ adds the remaining $2(1-1/d)\mu$, giving exactly the weighted error $\rho$ after including $b$.

I checked the second bound of (A) in C933 v178 at the stated arithmetic hypotheses, which allow circle roots.
Distinct exponents give coprime minimal polynomials by their different positive measures.
The successive monic blocks in the remainder determinant give an identity block for $P^k$ and multiplication determinants on the simple powered roots.
Frobenius on the elementary symmetric functions gives $P_p\equiv P\bmod p$ also for $p=2$, so the absolute base resultant is at least $p^d$.
The squared minor and successive block projections give the first inequality of (C).
For the repeated block, the Fourier expansion has $n=N-kd=k\ell$ shifts and $N^{-n}\binom Nn\le1/n!$.
Sampling one point from each consecutive group gives weights $1/k$ on single points and $1/k^2$ on pairs from different groups.
The omitted squared distances contribute at most $n(k-1)\log(2\pi/\ell)$ in logarithms by the sum of the angular spans.
Together with $nk\log(d+\ell)-\log(n!)$ this is at most
$$
 n\bigl(k\log(1+2/k)+(k-1)\log(2\pi)-\log k+1\bigr).
$$
Thus the error in (D) is $O(dk^3)$ with an absolute constant.

With $\mu\to0^+$ and even $k\sim(2/\mu)^{1/3}$ we have $\mu k^3\to2$.
The bounded-degree coefficient bound forces $d\to\infty$ and the estimates need no further relation between $d$ and $k$.
The modulus-one prime count gives $p_S\sim S\log S\sim k^2\log k$.
Partial summation gives $\sum_{p\in\mathcal P}\log p\sim k^2\log k$ and $\sum_{p\in\mathcal P}p\sim k^4\log k/4$.
In (10) of C933 v178 the left side for all primes is asymptotic to $2k^3\log k$ and the two measure costs are $\mu k^3$ and $2\mu(k+S-1)\sum p\sim k^3\log k/2$.
The error $O(k^3)$ is lower order, so division by $k^2=2S$ yields $J\ge(3/2-o(1))\tau$.

All lengths in (15) refer to the projected roots of $P$ after transfer.
Their weights sum to $3/2$ and (2) applies even when $b<h$ or $t_p<h$.
For $L_h>0$, the nonnegative terms $A_h-K_hL_h$ and $K_hL_h$ sum to $A_h$ and receive coefficients $3/2$ and $\Lambda/L_h$ before division by $d$.
This proves the maximum in (4) with either sign of $\Lambda-3L_h/2$, using $A_h/d\le\gamma_h(P)+2(h-d)\mu/d$.

Here $\mu p_S=O(\log k/k)$ controls $\rho$ and the individual transfer errors uniformly.
The correction to $\log(pN/d)$ in $\log(t_p/d)$ is $O(1/N)$ uniformly since $0\le(1-1/p)/N\le1/N$.
Thus $\Lambda/\log k\to1+(2+2)/2=3$.
Eventually $e^{12}d<b\le t_p\le H$, and $H/d\sim k^4\log k/2$ gives $\log(H/d)/L_b\to4$.
This bounds every corresponding ratio at $t_p$ and $k\mu=o(1)$ absorbs the projection cost at $b$, proving (5) with the multiplicative error retained.
For fixed $0<a\le1$ and $h/d\sim k^a$, the maximum in (4) tends to $3/a$ and the projection cost is $O(k^a\mu)=o(1)$.
The joint lower estimate therefore gives the coefficient $a/2$.
Separately, $b/d=1+k/2$ yields $L_b\sim\log k$ and the coefficient $1/2$.
This excludes the short determinant hypothesis of C933 v178 (1) even on subsequences.

### Prediction and the real multiplier criterion

At $h_0=256d$, (13) gives $K_{h_0}/d\le256(q+2\mu)$ by the pointwise comparison.
The $254d$ projected increments from $2d$ to $h_0$ have predictor indices $d$ through $255d-1$, so each is at most $\log E_d(P^\circ)\le q+2\mu$.
Together with $A_{2d}/d\le G+2\mu$ this proves the bound for $A_{h_0}/d$.
For $t\ge h_0$ the multiplier $\log(t/h_0)+12$ is positive and the two radial errors sum to at most $4\mu$, giving (17).

Here $L_{h_0}=\log256-12<0$, so the first line of (15) gives a positive coefficient on $K_{h_0}$.
The resulting coefficient on $q+2\mu$ is $381+256(\Lambda-3L_{h_0}/2)$ since $3\cdot254/2=381$.
It is $(768+o(1))\log k$ and its product with $2\mu$ tends to zero.
Division by $3/2$ gives (7) with coefficient $512$ and leaves the error multiplying $q\log k$.
Using $q\le G$ yields $G\ge(1/512-o(1))k$.
When $q=o(k)$ its contribution is $o(\tau)$, giving $G\ge(1-o(1))\tau$.
When $G=o(\tau)$ division by the eventually positive coefficient gives $q\ge(1/512-o(1))k$.

The $d$ terms for $G$ admit the constant competitor on the first $r$ indices and the chosen real $U$ on the remaining $d-r$ indices.
The same $U$ is admissible at index $d$ for $q$, including $r=d$ when the second block is empty and $r=0$ when $U$ is constant.
Thus (18) and nonnegativity force $G=o(\tau)$ and $q=o(k)$ on any common subsequence satisfying (8), contradicting (7).
No integrality of $U$ enters this test.

For completeness I checked the strict record reduction against all nonzero integer polynomials.
The ceiling $\log 2$ from the constant two bounds the degree-$j$ coefficients by $2\binom ji$ at each position $i$, so the positive minima are attained.
Failure of the gap forces infinitely many strict decreases to zero.
Below this ceiling the leading coefficient has modulus one and removal of any zero root would contradict strictness.
The nonzero constant coefficient then has modulus one by the root product.
A proper factorization would give a lower-degree positive competitor by additivity.
After choosing the monic sign, Smyth's strict threshold applies eventually since $e^\mu\to1$ and a root is neither zero nor one.
Reciprocity gives constant term one and inverse pairing gives even degree since neither fixed point can occur.
For any $e\ge1$, the extensions of an embedding of $L=\mathbb Q(\alpha^e)$ to $K=\mathbb Q(\alpha)$ have equal modulus on $\alpha$.
The sum of $\log^+$ of those moduli equals $\log^+$ of the modulus of the norm image.
The unit $\beta=\mathrm N_{K/L}\alpha$ thus has total measure $\mu/[L:\mathbb Q(\beta)]$ in its minimal polynomial.
A proper subfield $L$ would yield a lower-degree competitor of positive measure at most $\mu$, contradicting strictness.
Hence the arithmetic hypotheses hold on a tail for all exponents.
A construction meeting both bounds on one subsequence of every shrinking record sequence would suffice for the gap.
The construction remains open and (7) alone does not identify which term supplies the growth.

### Source evidence and scope

I found the source evidence sufficient for the uses above.
I checked Knill's arXiv v3 equation (1) on page 1 directly for the rectangular product with $s-1\ge s-d$.
I used the recorded statements of Deninger's preprint v1 on pages 1–2 for total measure, Kedlaya's Spring 2007 Theorem 4 on page 3 at modulus one with exponent greater than one, and Smyth's 1971 theorem on page 169 at the strict multiplicative threshold.
The centered Jensen formula in Hay59 agrees with the local polynomial calculation, including integrable boundary zeros.
The cited determinant and divided difference attributions in C917 v80 match the calculations used here.
I checked the current input arguments directly and used the earlier findings only to confirm their recorded scope.
In particular R1613 treats distinct nodes and doubling, and the arbitrary length and coincidence arguments were checked here.
I did not independently audit the original external proofs or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v181.md#origin) | I checked the formulation of the shorter determinant question and the role of the proposed test. |
| [Finding](#finding) | [C933 v181 statement](../../claims/Yin_C_G0933_v181.md#statement) | I checked the finite and asymptotic hypotheses, normalizations, quantifiers and conclusions (1) through (8). |
| [Finding](#finding) | [Prediction minima](../../claims/Yin_C_G0933_v181.md#shifts) | I checked the remainder identity, the first column distance, positivity, nesting and continuity in (9). |
| [Finding](#finding) | [Individual radii](../../claims/Yin_C_G0933_v181.md#radii) | I checked scalar cancellation, the tridiagonal form, the minor comparison and the zero parameter in (10). |
| [Finding](#finding) | [Common grid](../../claims/Yin_C_G0933_v181.md#grid) | I checked the strict rotation, the runs, the Vandermonde quotient and the lower bound (11). |
| [Finding](#finding) | [All comparison lengths](../../claims/Yin_C_G0933_v181.md#rows) | I checked (12), cancellation at every length down to the degree and both signs of the logarithmic change. |
| [Finding](#finding) | [Coincident projections](../../claims/Yin_C_G0933_v181.md#repeats) | I checked (13), preservation of each assignment and continuity after cancellation at every fixed length. |
| [Finding](#finding) | [Joint comparison](../../claims/Yin_C_G0933_v181.md#joint) | I checked the integral substitution, the index, both errors in (14) and the common partition in (15). |
| [Finding](#finding) | [Growing lengths](../../claims/Yin_C_G0933_v181.md#scale) | I checked the uniform estimates in (5), the prime weights in (16) and both coefficients in (6). |
| [Finding](#finding) | [Twice the degree](../../claims/Yin_C_G0933_v181.md#linear) | I checked the increment count, (17), the sign in (15), the coefficient 512 and all three consequences of (7). |
| [Finding](#finding) | [Real competitors](../../claims/Yin_C_G0933_v181.md#trial) | I checked both end values of the degree bound and the use of one multiplier in both inequalities of (18). |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v181.md#limits) | I checked the sufficiency of the construction on a common subsequence and its unresolved existence. |
| [Finding](#finding) | [C916 v1 projection](../../claims/Yin_C_G0916_v1.md#projection) | I checked the exact squared distance identity for each radius and cancellation of the scalar product. |
| [Finding](#finding) | [C916 v1 decision](../../claims/Yin_C_G0916_v1.md#decision-angular-displacement) | I checked the selection of the projection argument at the elementary identity used here. |
| [Finding](#finding) | [C917 v80 setting](../../claims/Yin_C_G0917_v80.md#statement) | I checked that the original comparison starts with distinct circle nodes. |
| [Finding](#finding) | [C917 v80 prediction](../../claims/Yin_C_G0917_v80.md#energy) | I checked the complex constant term constraint and the distinction between multiplier and total degrees. |
| [Finding](#finding) | [C917 v80 node matrix](../../claims/Yin_C_G0917_v80.md#vandermonde) | I checked the row orientation and the exponents beginning at zero. |
| [Finding](#finding) | [C917 v80 arcs](../../claims/Yin_C_G0917_v80.md#occupancy) | I checked the half-open arc convention in turns and the required counts. |
| [Finding](#finding) | [C917 v80 bound](../../claims/Yin_C_G0917_v80.md#comparison) | I checked (1) at total degree twice the node count and parameter 256 times that count. |
| [Finding](#finding) | [C917 v80 normalization](../../claims/Yin_C_G0917_v80.md#determinant) | I checked the Toeplitz determinant and invariance under the unit scalar relating the two polynomials. |
| [Finding](#finding) | [C917 v80 arc proof](../../claims/Yin_C_G0917_v80.md#lower) | I checked the disk radii, translation bound, disjoint integration and constants in the prediction lower bound. |
| [Finding](#finding) | [C917 v80 grid](../../claims/Yin_C_G0917_v80.md#grid) | I checked (6) through (8), including the cross distances, the factorial estimate and the logarithmic loss of five times the sum of squares. |
| [Finding](#finding) | [C917 v80 recursion](../../claims/Yin_C_G0917_v80.md#divided-differences) | I checked the recursion on original distinct evaluations including order zero. |
| [Finding](#finding) | [C917 v80 rows](../../claims/Yin_C_G0917_v80.md#differences) | I checked the triangular determinant and monomial series before changing the length. |
| [Finding](#finding) | [C917 v80 decision](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | I checked the selected distinct node estimates and the extent of the earlier doubling result. |
| [Finding](#finding) | [C933 v178 statement](../../claims/Yin_C_G0933_v178.md#statement) | I checked the parameters, the joint part of (A), the antecedent of (1) and the finite comparisons (C) and (D). |
| [Finding](#finding) | [C933 v178 normalization](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the power measures and the shift and remainder determinants for complex monic polynomials. |
| [Finding](#finding) | [C933 v178 arithmetic](../../claims/Yin_C_G0933_v178.md#powers) | I checked the resultant bound for the stacked blocks and the transfer at the last sampled exponent plus one. |
| [Finding](#finding) | [C933 v178 sampling](../../claims/Yin_C_G0933_v178.md#sample) | I checked the Fourier normalization, sampling probabilities and uniform error in (D) supporting (A). |
| [Finding](#finding) | [C933 v178 prime sums](../../claims/Yin_C_G0933_v178.md#primes) | I checked (9) and the weights and measure terms in (10) leading to the joint lower estimate. |
| [Finding](#finding) | [C933 v178 proposed estimates](../../claims/Yin_C_G0933_v178.md#limits) | I checked which short determinant hypothesis is excluded by (6). |
| [Finding](#finding) | [C933 v178 decision](../../claims/Yin_C_G0933_v178.md#decision-finite-prime-determinants) | I checked the selected arithmetic comparison and its applicability with circle roots. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), finite attainment, strict decrease, reciprocity and the relative norm argument at every positive exponent. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict record reduction and its threshold hypothesis. |
| [Finding](#finding) | [C911 v1 congruence](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at base exponent one for the resultant used in C933 v178. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | I checked the prior coverage of the distinct node arc, grid and doubling arguments and the classical attributions. |
| [Finding](#finding) | [R2303](Yin_R_G2303_v1.md#finding) | I checked the prior coverage of the arithmetic determinants, sampling error and prime asymptotics. |
| [Finding](#finding) | [R1142](Yin_R_G1142_v1.md#finding) | I checked the earlier scope for the squared distance identity and cancellation. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of strict records and all positive powers. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded one-variable root formula, Haar probability and circle singularities on pages 1–2 of v1. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | I checked equation (1) on page 1 of v3 and the conjugation needed for the compressed Hermitian form. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked the recorded statement of Theorem 4 on printed page 3 at modulus one for the prime sums. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) on printed page 4 for the translated polynomial disks in C917 v80. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic absolute resultant convention in the arithmetic lower estimate. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-finite-multiprime-formula) | I checked the prime factors in the comparison with printed page 417 at the degree-preserving exponents. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative inequality on printed page 169 and positive reciprocity. |
| [Finding](#finding) | [Smy71 evidence](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the retained inspection of printed pages 169–175. |
| [Finding](#finding) | [Smy71 applicability](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the unit reduction and the exclusion of the constant endpoint in the recorded proof. |
