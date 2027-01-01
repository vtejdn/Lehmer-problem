---
author: Yin
---

# Cancellation at algebraic frequencies and the attained error in C1025 v9

## Finding

I found no mathematical gap in the full statement and argument of [C1025 v9](../../claims/Yin_C_G1025_v9.md#statement).
One subsequence and one sequence of lengths give (2) for each fixed admissible frequency.
For the specified partial fractions, every fixed error below $A$ forces both costs in (4) to diverge, and one fixed integral Laurent polynomial attains $A$ in (5).
This is an intermediate proof review with no Task verdict.

I completed this review at 2027-01-01T11:36 UTC as a separately delegated Codex reviewer for Sheng Yin, the human record author.
I worked in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed candidate, review questions, objective and delegation facts.
I formed my first findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and selectors withheld.
I then checked the applicable input decisions, earlier findings and local source evidence.
I received no proof development dialogue or author defense.
The SHA-256 digest `3A424CE77C30BB1E25CD36647DAD0877D371E5D1F761AE83CB11E5B3EE8DF4C0` covers all 18,123 bytes of the working file `mathematics/claims/Yin_C_G1025_v9.md`.

### The common subsequence

The finite coefficient maximum for $(F_l,1)$ is one at every prime by integrality.
Thus the uniform bound on the embedding mean of $I$ supplies exactly the hypothesis of C904 v284 (2) for nonzero $F_l$.
Its bounds on the number of terms and the joint projective height are independent of the field degree.
Shifting both lists by minus the order of the denominator leaves the numerator polynomial because it is the product of the shifted denominator and $F_l$.
After common scaling the list contains one, so each local maximum dominates the maximum of one and the modulus of any individual coefficient.
This bounds the absolute scalar heights, including the finite contributions of denominators introduced by scaling.

There are only finitely many possible pairs of term counts.
For each of the resulting finitely many ordered exponent positions, one can retain an infinitely repeated value if there is one.
Otherwise each bounded set of values occurs only finitely often and the exponent tends to infinity.
Each successive restriction preserves the earlier choices.
The minimum of the moving exponents and $m_l$ therefore tends to infinity, also when the only entry in the minimum is $m_l$.
Deleting the moving terms preserves the relation modulo $X^{M_l}$ because $F_l$ has no negative powers.
The retained denominator still has constant coefficient one, so its common divisor with the numerator is a unit modulo $X^{M_l}$.
A zero retained numerator gives $F_l\equiv0$ there and permits the pair $(0,1)$, which also handles $F_l=0$.

The retained degrees are bounded on this subsequence.
The degree drops in polynomial division bound the number of scalar operations in reduction and normalization in terms of these degrees alone.
The product formula gives $h(1/x)=h(x)$ for every nonzero divisor used, with each complex embedding counted once and finite logarithms weighted by $\log\mathrm N\mathfrak p$ times the negative order before division by the field degree.
The height inequalities thus survive cancellation.
The positive logarithm of each coefficient maximum is bounded by the sum of the individual positive logarithms.
On the circle (6) gives $|H_l|=|F_lV_l-U_l|$, so the product and sum bounds yield (7) even for an unbounded degree of $H_l$.
All these choices precede the choice of $\xi$.

### Nonvanishing and the embedding averages

For $|H(w)|\le1$ the left side of (8) vanishes.
Otherwise the transformed polynomial has nonzero constant term $H(w)$ and the factor $(1+\bar w X)^a$ has logarithmic mean zero.
The inverse circle map has arclength density $(1-|w|^2)/|1-\bar w z|^2$, bounded by $(1+|w|)/(1-|w|)$.
The centered root formula and discarding the negative part therefore give (8) with probability arclength and no degree factor.

Even one violating embedding at each of infinitely many indices would suffice for the contradiction.
After identification by that embedding and adjoining $\xi$, coprimality gives $u_l=U_l(\xi)\ne0$.
Fixed degree and fixed $\xi$ bound $h(u_l)$.
If $e=[\mathbb Q(\xi):\mathbb Q]$, exactly $1/e$ of the enlarged field's embeddings send $\xi$ to $\xi_0$, regardless of the intersection of the original field with $\mathbb Q(\xi)$.
At each such embedding $\tau$ we have $-\tau u_l=\xi_0^{M_l}H_l^\tau(\xi_0)$.
Every original embedding occurs equally often under restriction, so the mean in (7) is unchanged.
Nonnegativity of the other positive logarithms and (8) give
$$
h(1/u_l)\ \ge\ \frac{M_l}{e}\log(1/|\xi_0|)
 -\frac{1+|\xi_0|}{1-|\xi_0|}\,\mathbb E_\tau I(H_l^\tau).
$$
The right side diverges, contradicting $h(1/u_l)=h(u_l)$.
This establishes eventual nonvanishing for every embedding at the fixed frequency.

A zero of $V_l$ at any conjugate $\xi'$ would transport to a zero at $\xi$ under an extension of the embedding sending $\xi'$ to $\xi$.
In the compositum with the splitting field, every extension of $\sigma$ permutes the conjugates.
Consequently the sum of positive logarithms of the images of $1/V_l(\xi')$ contains the term at the same complex $\xi$ for that $\sigma$.
Its mean is bounded by the sum of the $e$ bounded heights, proving (9) without choosing a preferred extension for each $\sigma$.

For $M_l>b$ the error after truncation occupies at most $b$ indices starting at $M_l$.
At each index there are at most $b$ products involving the last $b$ retained coefficients and a positive-degree denominator coefficient.
If $B$ denotes the maximum in the numerator of the displayed bound after (9), this gives at most $b^2CB$ in total, and the numerator polynomial contributes at most $(b+1)B$.
Their sum is within the stated bound before division.
Conditioning a nonnegative logarithm on $\mathcal E_l$ costs at most $1/\eta$.
Dividing its bounded conditional mean by $\log(\epsilon M_l)$ for $\epsilon M_l>1$ proves (2).
A finite union controls every fixed finite list on the same selected sets, with exceptional proportions tending to zero.
The tail for nonvanishing and the constants may depend on the frequency.

### The two ends and the strict lower bound

I checked the trace quintic in C1025 v6 by expansion and recomputed all ten integer endpoint evaluations.
The five sign changes isolate four roots in $(-2,2)$ and one above two.
Modulo two neither linear factor divides the quintic and the remainder modulo the irreducible quadratic is $x$.
This gives degree five, and the negative images of $x_5^2-4$ at the four interior roots exclude a square in the totally real field.
Hence $P_0$ is irreducible of degree ten with the stated inverse pairs.
The first pair bounds $|1+\beta_1|<0.338$ and $|P_0'(\beta_1)|<4.1$ give $A>20000/13858>1$.
In the finite partial fractions $H(-1)=-1$ and both copies of the constant term of $B_n$ contribute to $g_0$.
At positive index $j$ the reflected interior term is $b_{\alpha^{-1}}\alpha^{-(j-1)}$.
This verifies reality, reflection and stability of each coefficient once included.

Here $s=p(n+5)$ and $2pn+d=\ell$, so $Y$ has degree at most $\ell$ and its coefficients are algebraic integers.
The roots of $P$ are distinct units and $Y^\sigma(\gamma)=\gamma^s$ at each root for every embedding.
Thus the monic resultant has modulus one since $P(0)=1$.
Adjoining the roots repeats each embedding equally and preserves the simultaneous choice of coefficients.
In C904 v343 take $D=P$ of degree $d$ and $N-d-\ell=\ell$.
The formal lower triangular matrix uses zero negative coefficients and the complex adjoint after embedding.
With the half logarithm of the determinant, the complementary minor estimate gives $Q_N\ge\ell H_2$ and the upper estimate gives $Q_N\le NH_2$.
Since $T\le H_2\le T+\tfrac12\log 2$, this is exactly (10).

If the first cost failed to diverge, a bounded subsequence would exist.
Factoring $|P|$ out of the maximum off its finite zero set and integrating gives $\mathbb E_\sigma I(Y^\sigma/P)=T(Y,P)-m(P)$.
The logarithmic singularities are integrable.
The power map preserves probability arclength, so division of (3) by $P$ bounds the mean of $I(t^nG_*^\sigma)$ by the right side in the proof.
The first $\min(m_p,\lfloor n/2\rfloor)$ coefficients are bounded on the same selected embeddings by the uniform bound on $g_j$ plus $R$.
These lengths diverge.
After applying (2), a further subsequence gives all four phase limits without changing the convergence in probability.
For $i<M_p$ we have $n-i\ge n/2$, and the uniform approximation error is bounded by
$$
O(\alpha^{-n/2})+2\sum_a |b_{\beta_a}|\,|\beta_a^{-n-1}-w_a|.
$$
No limiting embedding or convergence of the individual algebraic integer coefficients is required.

For $k_a\ne0$, transitivity sends $\beta_a$ to the real root giving modulus $\alpha^{-|k_a|}$ after powering.
The omitted inverse maps to the other real root, so every other selected root keeps modulus one.
Thus each nonconstant character has both the inward conjugate needed in (2) and a ratio different from one for the geometric average.
The phases realizing $\pm A$ and the kernel degree can now be fixed.
The single-coordinate factors of $K_\pm$ have constant coefficient one and coefficient at $-1$ equal to $\zeta_a^\pm m/(m+1)$ by binomial expansion.
The mean with $g_{i-n}$ therefore tends to $2mA/(m+1)$, using uniform approximation and boundedness of these fixed kernels.
At every selected embedding the modulus of the replacement error is at most $R$ times the mean of $K_++K_-$ by positivity, even for complex replacements.
For $m>R/(A-R)$ the replaced mean has modulus at least $2mA/(m+1)-2R-o(1)>0$ eventually.
The constant coefficients cancel in the difference of the kernels, so the finite simultaneous conclusion of (2) forces the same mean to tend to zero in probability.
This contradiction gives divergence of $T$, and (10) gives divergence of $Q_N/\ell$.
Reversing to $t^nG_*(1/t)$ puts $c_{n-i}$ first, preserves each circle integral and uses $g_{n-i}=g_{i-n}$, proving the last interval assertion.

### Attainment and scope

Differentiating $P_0(t)=t^{10}P_0(1/t)$ at a root gives $P_0'(r^{-1})=-r^{-8}P_0'(r)$.
For a neutral root this yields $\bar b_r=-b_r/r$, hence $u/\bar u=-r^{-2j-1}$ for $u=b_r r^{-j-1}$.
With $J=2j+1$, squaring the normalized real part gives $(1-\operatorname{Re}r^J)/2=1-|1+r^J|^2/4$.
The square root bound therefore saves $|b_r||1+r^J|^2/4$ from the pair's upper bound $2|b_r|$.

No root can be torsion since $P_0$ is irreducible with an exterior root.
The monic resultant with $1+t^J$ is a nonzero integer, as also follows by taking the norm of the algebraic integer $1+\alpha^J$.
The real factors contribute at most $4\alpha^J$, leaving four squared moduli with product at least $(4\alpha^J)^{-1}$.
Their maximum is at least $4^{-1/4}\alpha^{-1/4}\alpha^{-j/2}$.
Thus the saving in the sum is at least $c\alpha^{-j/2}$ with $c=4^{-5/4}\alpha^{-1/4}\min_a|b_{\beta_a}|>0$.
This dominates both real contributions of total size $O(\alpha^{-j})$ uniformly in $n$.
Reflection covers negative indices.
Nearest integers at the finitely many remaining indices, including zero, have error at most $1/2<A$ and can be fixed once.
Elsewhere the zero choice suffices.
The resulting fixed coefficient sum bounds that of $Y$ by $1+\|P_0\|_1\|G_*\|_1$, so $T$ and then $Q_N/\ell$ are bounded.

The tested coordinates are those of $G_*$, giving the positions $p(n+j)$ of $(X^s-Y)/P$.
The argument uses the explicit substitution in (3) and supplies no general extraction rule for progressions of growing step.
The fixed measure $m(P)=m(P_0)=\log\alpha>0$ leaves the question about shrinking measures open.

### Input qualifications

I checked the selected proved decisions and the applicable findings for C904 v284, v313, v343 and C1025 v6 at the interfaces below.
For each, the bytes before its assessment history through one final LF reproduce the candidate digest in its selected review or reviews.
I used this prior coverage for the fixed inputs only.
The earlier finite alphabet argument supplies context and imposes no bound on the degrees of the fields here.

The cited local inspections support the source uses at their stated scopes.
Den09 supplies the natural logarithm and probability measure.
Removing powers at zero and using the centered formula in Hay59 gives the total root sum with multiplicities and $\log|b|$, including integrable boundary zeros with zero correction.
The disputed height sentence in Den09 and the malformed general display in the electronic Hay59 are unused.
I accept the inspected splitting field statements in Mil22 for the separable irreducible $P_0$ over $\mathbb Q$ and the monic product convention recorded for JT26.
I found no unresolved source issue affecting these uses.
I did not reread the external originals or re-audit their proofs or the entire upstream project chain.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v9 statement](../../claims/Yin_C_G1025_v9.md#statement) | I checked all normalizations, coefficient and embedding hypotheses, quantifiers and conclusions in (1)–(5). |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1025_v9.md#origin) | I checked the motivation and the change in coefficient fields and error tolerance. |
| [Finding](#finding) | [Initial relation](../../claims/Yin_C_G1025_v9.md#initial) | I checked uniform sparsity, the common subsequence and lengths, zero cases, cancellation and (6)–(7). |
| [Finding](#finding) | [Inward conjugate](../../claims/Yin_C_G1025_v9.md#inward) | I checked (8), coprimality, the fraction of extensions and the height contradiction for a single violating embedding. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G1025_v9.md#averaging) | I checked the fixed complex evaluation in (9), the boundary terms, conditioning and finite simultaneous convergence. |
| [Finding](#finding) | [Strict lower bound](../../claims/Yin_C_G1025_v9.md#threshold) | I checked (10), transfer of height, uniform phase limits, conjugation, the kernel means and both ends in (4). |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G1025_v9.md#attainment) | I checked reciprocity, the odd exponent, the resultant saving, the fixed central coefficients and both costs in (5). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1025_v9.md#limits) | I checked the quotient coordinates, the restriction on extraction and the fixed positive measure. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the pair height in (1) and the uniform same-field conclusion of (2) with second entry one. |
| [Finding](#finding) | [Initial rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the common row selection and projective minor estimate used for the sparse pair. |
| [Finding](#finding) | [Common shifts](../../claims/Yin_C_G0904_v284.md#translates) | I checked how averaged energy gives a single relation with bounded term count and height. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the finite weights, product formula, extension multiplicities and the circle identity in (7). |
| [Finding](#finding) | [C904 v343](../../claims/Yin_C_G0904_v343.md#statement) | I checked (1)–(3) for the integral pair at degree $d$ and the prescribed length. |
| [Finding](#finding) | [Graph determinant](../../claims/Yin_C_G0904_v343.md#graph) | I checked the triangular factor, complex adjoint and half logarithm in (11). |
| [Finding](#finding) | [Upper comparison](../../claims/Yin_C_G0904_v343.md#upper) | I checked the contraction and determinant bound at the given length. |
| [Finding](#finding) | [Lower comparison](../../claims/Yin_C_G0904_v343.md#complement) | I checked the resultant block and the number of full shifts in (13). |
| [Finding](#finding) | [C1025 v6](../../claims/Yin_C_G1025_v6.md#statement) | I checked the lengths, cost conventions and the Laurent coefficients from (3)–(4). |
| [Finding](#finding) | [Roots and powers](../../claims/Yin_C_G1025_v6.md#roots) | I checked the trace reduction, isolations, irreducibility, inverse pairs and measure under substitution. |
| [Finding](#finding) | [Real representative](../../claims/Yin_C_G1025_v6.md#symmetry) | I checked the residue signs, reflection and truncation underlying the specified coefficients. |
| [Finding](#finding) | [Unit circle roots](../../claims/Yin_C_G1025_v6.md#oscillation) | I checked the phase formula, action on omitted inverses and first pair bound for the amplitude. |
| [Finding](#finding) | [Integral comparison](../../claims/Yin_C_G1025_v6.md#costs) | I checked (9) for algebraic integer lifts of the monomial residue. |
| [Finding](#finding) | [Earlier rational case](../../claims/Yin_C_G1025_v6.md#periodicity) | I checked the finite alphabet comparison as context only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the integral convention and logarithmic singularities in the inspection of arXiv 0905.0604v1, Section 1. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the one-variable formula after removing powers at zero. |
| [Finding](#finding) | [Height qualification](../literature/Den09/Yin_U001.md#height-normalization-finding) | I checked that the degree normalization issue on page 1 does not enter the total measure. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary terms in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the orbit and splitting field statements of Theorem 3.10 and Remark 3.14 in the 2022 edition, pages 44–46. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant product recorded for arXiv 2610.33631v1, Section 2. |
| [Finding](#finding) | [Sparse pair decision](../../claims/Yin_C_G0904_v284.md#decision-first-independent-rows) | I checked the selected support for (2) over the given number field. |
| [Finding](#finding) | [Height decision](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) | I checked the selection of the local height and extension argument. |
| [Finding](#finding) | [Determinant decision](../../claims/Yin_C_G0904_v343.md#decision-integral-taylor-completions) | I checked the selection of the two finite comparison estimates. |
| [Finding](#finding) | [Partial fraction decision](../../claims/Yin_C_G1025_v6.md#decision-three-remainders-and-rounding) | I checked the selection of the fixed family, real representative, phase and cost arguments. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the prior coverage of the averaged translate construction and minor bounds. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the prior coverage of the place weights and extension law. |
| [Finding](#finding) | [R2961](Yin_R_G2961_v1.md#finding) | I checked the prior coverage of the two determinant estimates and the surviving length. |
| [Finding](#finding) | [R3283](Yin_R_G3283_v1.md#finding) | I checked the prior coverage of the root data, partial fractions and phases. |
| [Finding](#finding) | [R3285](Yin_R_G3285_v1.md#finding) | I checked the prior coverage of the coefficient coordinates, amplitude and integral comparison. |
