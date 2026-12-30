---
author: Yin
---

# Evaluation heights at distinct arguments and the degree of an auxiliary denominator

## Finding

At 2026-12-30T14:49 UTC I found **no mathematical gap** in the full statement and proof of [C904 v330](../../claims/Yin_C_G0904_v330.md#statement), including (1)–(9), the sharpness example and both applications of (3).
I inspected the entire 13,685-byte working file at SHA-256 `0C4ED26B4ED10852B6AE93D38F692117C0800D22240ADD8E5C0CBC9FF7940638`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, questions to test, Task context and startup facts.
I formed my first findings from the candidate and the mathematical content of the cited inputs with Claim assessment histories and selectors excluded.
I then checked the relevant decisions, earlier findings and source evidence at the interfaces used below.
I used no development dialogue or author defenses.
This review concerns the intermediate Claim alone and makes no Task assessment.

### Heights and the common zeros

For $v$ over $p$ with ramification index $a$ and residue degree $b$, the finite logarithm in the statement is $ab$ times the logarithm normalized by $\lvert p\rvert_p=p^{-1}$.
The relative products of ramification indices and residue degrees sum to the extension degree above each prime.
Each complex embedding has that many extensions, counting the two members of a complex pair separately.
This proves invariance after division by the field degree for the scalar height, joint height and finite cost, since a positive power commutes with maxima and division.
The ideal norm formula gives the scalar product formula with exactly these weights.
Dividing by a maximal coefficient gives nonzero reduction, and the residue Laurent polynomial ring is a domain.
This proves multiplicativity of the finite norm, including its extension to fractions.

A nonzero constant $Q$ gives $h(Q(y))=T(1,Q)$, including the case $H=0$.
For $e\ge1$ the support differences of $Q,1$ lie in $[-e,e]$.
C904 v284 (2) gives one pair over the coefficient field for all embeddings, with support in $[-se,se]$, term count at most $s=N(H)$ and the asserted joint coefficient height.
The least exponent of $A=QB$ is the least exponent of $B$ plus the order of $Q$ at zero.
Thus the common shift makes $B(0)$ nonzero even when $Q(0)=0$ and gives degrees at most $2se$.
Scaling to $B(0)=1$ preserves projective height and makes every joint maximum at least one.
In particular $\mathbb E_\sigma\log M_\sigma\le s(H+1)$ holds uniformly in the field.

For $B(y)\ne0$ the product formula removes $\log\lvert B(y)\rvert$ from the sum of local logarithms of the pair maxima.
The triangle inequality costs at most $\log s$ after averaging at infinity and the finite ultrametric inequality costs no such term.
Together with the degree bound this proves (5), even when $A(y)=0$.
At every remaining argument both entries vanish, so (5) is used only on the complementary set.

### The circle integral and Poisson extension

At a fixed embedding the circular supremum of $\lvert B\rvert$ is at least $\lvert B(0)\rvert=1$.
For $m\ge2$ nonzero terms, BS13 Theorem 2.1 applies on $[0,2\pi]$ to complex coefficients with distinct purely imaginary frequencies.
The exponential factor is one.
On the measurable sublevel set at $\exp(-v)$ the theorem bounds the relative length by $A_0\exp(-v/(m-1))\le A_0\exp(-v/s)$ for $v\ge0$, with the null case immediate.
For $\gamma=1/(2s)$ integration of the tail of $\max(0,-\log\lvert B\rvert)$ gives
$$
 \int \lvert B\rvert^{-\gamma}\,d\nu
 \le 1+A_0\frac{\gamma}{1/s-\gamma}=1+A_0.
$$
The one-term case gives $B=1$.
The bound $\lvert A\rvert\le sM_\sigma$ therefore proves (6) off a finite null set, with $G$ defined everywhere by the polynomial $Q$.
This step requires no lower bound for $B$ at a cancelled zero.

Put $t=\exp(-1/e)$ and $x=\exp(\mathrm i\theta)$.
C904 v317 (9) with its parameter $a=1-t$ gives the mean of $\log\lvert X-v\rvert$ as $\log\max(\lvert tx-v\rvert,\lvert x-tv\rvert)$.
For $\lvert v\rvert\le1$ the second modulus dominates, and for $\lvert v\rvert>1$ the first dominates.
Factoring out $\max(1,\lvert v\rvert)$ gives the modulus in the candidate with $u=v/\max(1,\lvert v\rvert)^2$.
For $\lvert z\rvert\le1$ the identity
$$
 \lvert 1-tz\rvert^2-t\lvert 1-z\rvert^2
 =(1-t)(1-t\lvert z\rvert^2)\ge0
$$
costs at most $1/(2e)$ per factor at $z=u/x$.
Circle zeros have integrable logarithms, and at a zero of $Q$ the positive part is zero.
The leading constant is unchanged and the sum of the losses is at most $1/2$.
Positivity of the kernel gives the boundary estimate with $g$.

For $0<\lvert y\rvert<1$ the same maximum with $t=\lvert y\rvert$ includes the actual distance $\lvert y-v\rvert$.
Thus $\mathcal P_{L_y}g$ dominates the positive logarithm there.
Applying the boundary bound to $g$ inside this average adds the two depths because the Fourier multipliers are $\exp(-a\lvert j\rvert)$.
For $\lvert y\rvert>1$ the reversed polynomial has degree at most $e$, so the same boundary loss works even if its degree drops to zero.
Its boundary function is $g(-\theta)$, so convolution at $-\theta_y$ gives the original convolution at $\theta_y$ by evenness of the kernel.
Restoring the factor $\lvert y\rvert^e$ costs $e\log\lvert y\rvert$.
This proves (7) in all three regions.

### Summation at the cancelled arguments

For $a\ge s_0=1/e$ put $q=\exp(-a)$ and $t=\exp(-s_0)$.
The derivative of $P_a/P_{s_0}$ with respect to $\cos\theta$ has the sign of $(q-t)(1-qt)$.
The maximum at $\pi$ is $(1-q)(1+t)/((1+q)(1-t))\ll a/s_0$, since $s_0\le1$.
Jensen's inequality gives $\gamma\mathcal P_a g\le\log\mathcal P_aG$.
Using the ratio at $a=s_0+L_y$ proves (8) even for arbitrarily large radial displacement.

Each embedding preserves the distinctness of the $r$ cancelled points and sends them to roots of the same $B^\sigma$.
The sector estimate in C879 v1 counts multiplicity and includes boundary rays by outward perturbation.
The ray argument uses at most $s$ intervals of constant sign of a rotated real part, so it applies to complex coefficients.
An interval of length $1/e$ therefore contains $O(s)$ of these points by (4), even if several have the same angle.
Each distance range $[j/e,(j+1)/e]$ on the circle uses at most two such intervals, with the final range truncated at $\pi$.
The denominator of $P_{s_0}$ is $(1-t)^2+2t(1-\cos\theta)$, giving $O(e/(1+j^2))$ there.
Summing and then integrating against $G$ gives $\sum_{i\in I}\mathcal P_{s_0}G(\theta_{\sigma\beta_i})\le C_H e M_\sigma^\gamma$.
Concavity of the logarithm proves (9), with $r\le\deg B\le 2se$ allowing one constant even when $r>e$.

For each nonzero $\beta_i$ the mean absolute logarithmic radius is at most $h(\beta_i)+h(\beta_i^{-1})=2h(\beta_i)$.
Thus the radial logarithm in (8) contributes at most $2\gamma^{-1}e\mathcal H$ in the sum.
The main radial term contributes at most $e\mathcal H$, and the coefficient term from (9) contributes at most $rs(H+1)$.
The finite evaluations cost at most $rH+e\mathcal H$ since the archimedean part of $T(1,Q)$ is nonnegative.
All constants depend only on $H$.
For $r>0$ use $\log^+(e/r)\le\log^+(e/n)+\log(n/r)$ and $r\log(n/r)\le n$.
Adding (5) proves (1), with (5) alone sufficient for $r=0$.

For the geometric sum the quotient of binomials holds almost everywhere and each binomial has mean logarithm zero and positive log integral at most $\log 2$.
The negative log integral of the denominator is therefore at most $\log 2$ as well.
There is no finite cost, yet the $n$ distinct torsion arguments give total height $n\log k$ with $e/n=k-1$.
This verifies the need for the logarithmic term at fixed height bound as $k$ grows.

### Finite costs and the discriminant

The Laurent numerator $F=DQf$ is regular at every nonzero $\beta_i$, with value $D'(\beta_i)Q(\beta_i)r_i\ne0$ by simplicity.
All integer powers of $\beta_i$ have finite modulus one and the monic integral $D$ has finite norm one at every prime.
Consequently the finite log modulus of each value is bounded by $\log^+\|Q\|_v+\log^+\|f\|_v$, independently of the range of Laurent exponents.
The product formula applied to these values gives
$$
 -\frac1n\mathbb E_\sigma\log\lvert\sigma\operatorname{disc}D\rvert
 \le \Lambda(f)+\frac1l\sum_v\log^+\|Q\|_v
 +\frac1n\sum_i\mathbb E_\sigma\log\lvert\sigma(Q(\beta_i)r_i)\rvert .
$$
Here the ordered derivative product contributes exactly one absolute discriminant.
Adding $\log n$ gives the factor $n$ inside the residue logarithm.
Bounding the finite sum by $H$ and the remaining evaluation logarithms by their heights proves (2) using (1).
The arithmetic and geometric mean inequality applies separately at each embedding.
For a common scalar the individual unit identities $\mathbb E_\sigma\log\lvert\sigma\beta_i\rvert=0$ remove every exponent, including negative exponents.
For $Q=1$ the evaluation and finite correction terms both vanish exactly.

### Full root lists

For both choices of $D$ the discriminant is a nonzero rational integer and each embedding permutes the full root list.
All finite root contributions vanish, so $\mathcal H=\sum_i\log^+\lvert\beta_i\rvert=\mu$ in the chosen complex realization.
C933 v233 (1) applies to every monic irreducible integer unit polynomial of sufficiently small positive measure, allowing losses of degree under powering.

For the product in C933 v231, a shared root of two substitutions with exponents $m,k$ would give $\alpha^k=\beta^m$ on the base roots.
Condition (1) there forces the same base root and exponent, hence the same factor.
The $m$ radicals of a base root $\alpha$ are simple units and contribute $m\log^+(\lvert\alpha\rvert^{1/m})=\log^+\lvert\alpha\rvert$ in total.
The second inequality of v231 (2) applies with $T=D$, degree $n$, $\lambda=\mu$ and the coprime test polynomial $1$.
It uses the entire product with a uniform error even for varying substitution data.
For its parameter $r$ the denominator in $K(r)$ is positive for $0<r\le1/2$ since $\theta-\sin\theta\cos\theta$ has derivative $2\sin^2\theta$.
At zero, $\theta\sim2\sqrt r$ and $\theta-\sin\theta\cos\theta\sim 2\theta^3/3$ give $K(0)=12^{-1/3}$.
Continuity on the closed interval gives a positive minimum.
Thus both inputs yield $E_D\gg\mu^{-1/3}\log(1/\mu)$, with reducibility allowed in the product case.

If $e/n<E_D/\mu$, then eventually $\log^+(e/n)\le\log E_D+\log(1/\mu)=o(E_D)$ by this lower bound.
The upper bound on $C_r$ and the constant term can be absorbed as well, so (2) forces $e\mu/n\gg_H E_D$.
The complementary case gives the same conclusion directly.
The threshold can depend on the upper bound for $C_r$, while the implied constants in (3) depend only on $H$.
A bound on Mahler measure alone leaves the joint height uncontrolled, as $(1-X)^e$ has logarithmic measure zero and its positive log integral grows linearly.
The estimate leaves arbitrarily large auxiliary degrees possible.

### Evidence and limits

I checked the selected decisions and the corresponding findings on [local heights](Yin_R_G2875_v1.md#finding), [sparse pairs](Yin_R_G2221_v1.md#finding), [imaginary frequencies](Yin_R_G2895_v1.md#finding), [linear factors](Yin_R_G2883_v1.md#finding), [sector counts](Yin_R_G1104_v1.md#fixed-template-whole), [irreducible units](Yin_R_G2817_v1.md#finding) and [substitution products](Yin_R_G2818_v1.md#finding).
For the four C904 inputs and both C933 inputs the text preceding assessment, with one final line feed, matched the hashes recorded in those findings.
I used C904 v327 only for the comparison of the sublevel estimate.
I checked the mathematical distinction between prescribed and additional poles in the opening section, leaving strategy history and authorization outside the review.

I used the retained inspections of Smy08 and Den09 for their respective height and measure conventions.
In particular the height of a root of a monic irreducible polynomial uses division by its degree, and the total logarithmic measure retains the leading coefficient.
I accepted the established Turán–Nazarov inequality at the statement scope of BS13, Theorem 2.1, printed page 556.
I checked its hypotheses and the deduction of (6) using the recorded source evidence.
I did not recheck original source proofs or recursively audit the earlier Claims beyond the interfaces used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v330 opening](../../claims/Yin_C_G0904_v330.md#origin) | I checked how an auxiliary denominator changes the evaluation at a prescribed pole and why a short quotient can fail there. |
| [Finding](#finding) | [C904 v330 statement](../../claims/Yin_C_G0904_v330.md#statement) | I checked the quantifiers, normalizations, degree ranges, uniformity, sharpness and both versions of (3). |
| [Finding](#finding) | [Regular evaluations](../../claims/Yin_C_G0904_v330.md#regular) | I checked the constant case, common shift, scaling, coefficient heights, (4) and (5). |
| [Finding](#finding) | [Circle integral](../../claims/Yin_C_G0904_v330.md#circle) | I checked the one-term case, the uniform sublevel estimate and the negative moment used in (6). |
| [Finding](#finding) | [Cancelled arguments](../../claims/Yin_C_G0904_v330.md#sample) | I checked (7)–(9), the three radial regimes, angular multiplicities, averaging at all places, (1) and the example. |
| [Finding](#finding) | [Residues](../../claims/Yin_C_G0904_v330.md#residues) | I checked the Laurent evaluation, discriminant sign and normalization, finite costs, (2) and the two residue specializations. |
| [Finding](#finding) | [Full discriminant](../../claims/Yin_C_G0904_v330.md#entire) | I checked both applications, the uniform positive minimum, absorption in (3) and the limits of the obstruction. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the scalar product formula, invariance under field extension and multiplicativity for Laurent polynomials and fractions. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I applied (2) to the pair consisting of the polynomial and one, keeping simultaneous bounds on supports, term count and coefficient height. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the common row selection and the joint minor height bound over the coefficient field. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the use of one averaged mass and the cofactor relation for all embeddings. |
| [Finding](#finding) | [C904 v284 lifting](../../claims/Yin_C_G0904_v284.md#lifting) | I checked how retaining a component controls exponents without increasing projective height. |
| [Finding](#finding) | [C904 v327](../../claims/Yin_C_G0904_v327.md#sparse) | I compared the imaginary frequencies and dependence of the relative sublevel bound on the number of terms. |
| [Finding](#finding) | [C904 v317](../../claims/Yin_C_G0904_v317.md#poisson) | I matched the radius and angle in (9) for interior, exterior and circle zeros of a linear factor. |
| [Finding](#finding) | [C879 v1](../../claims/Yin_C_G0879_v1.md#angular-count) | I checked the general sector estimate with complex coefficients, multiplicities and boundary rays. |
| [Finding](#finding) | [C933 v233](../../claims/Yin_C_G0933_v233.md#statement) | I matched (1) to the full irreducible unit case with no restriction on power degrees. |
| [Finding](#finding) | [C933 v233 induction](../../claims/Yin_C_G0933_v233.md#induction) | I checked the coverage of the prime cases and the uniform scope of the small-measure threshold. |
| [Finding](#finding) | [C933 v231](../../claims/Yin_C_G0933_v231.md#statement) | I checked separation in (1), the full product, measure, simplicity and the discriminant part of (2). |
| [Finding](#finding) | [C933 v231 limit](../../claims/Yin_C_G0933_v231.md#limit) | I checked the uniformity of the error and the domain of the limiting coefficient for varying substitution data. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height, local weights and zero convention in the normalization for Sections 1–4 of arXiv math/0701397v2. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the integral, linear factors, leading coefficient and circle zeros in the convention of Section 1 of arXiv 0905.0604v1. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | I checked Theorem 2.1 on printed page 556 of the author-hosted journal edition for complex coefficients, measurable subsets and the absolute constant. |
