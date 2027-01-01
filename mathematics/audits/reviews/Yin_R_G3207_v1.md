---
author: Yin
---

# Independent review of the contribution of powers to height sums

## Finding

At 2027-01-01T07:15 UTC I found no gap in the full argument of [C1023 v2](../../claims/Yin_C_G1023_v2.md#statement) for (1)–(6), the limiting comparisons and both equivalences.
The reviewed working file has SHA-256 `936206C03CB507DAD7FBD303C3FF443ECFAA2B3B9AEA69C4CE7D5276A99FB718`.
The estimates isolate the contribution of the powers of one minimizer modulo torsion.
The uniform boundedness of either family remains open in this argument.
This finding concerns the intermediate claim alone.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I formed my first findings from the fixed candidate, the common polynomial contract and the mathematical passages of the cited inputs.
I then checked the source evidence, the selected C933 v35 decision and the corresponding part of R1890.
I received no proposer discussion or defense and used no earlier verdict to establish a mathematical step.

### Height and counting

For $x\ne0$ of degree $n$ in $K$, the primitive minimal polynomial contributes its full $\log a$ at the finite places of the minimal field.
The local degrees in $K$ replicate the total measure by $d/n$, including that term.
In particular $\ell_{\mathbb Q}(a/b)=\log\max(|a|,b)$ for a reduced fraction with $b>0$.
Reversing the primitive polynomial preserves primitivity and replaces the leading coefficient by the absolute constant coefficient after adjusting the sign.
The latter is $a\prod_\beta|\beta|$, so the change cancels the effect of replacing every root by its inverse.
Subtracting the local height sums for $z$ and $z^{-1}$ gives $\sum_v d_v\log|z|_v=0$.
Taking $z=x-y$ gives exactly the normalized distance product for distinct points, with each finite factor at most one.

Over the unordered pairs of $N$ points this product is $\exp(-(N-1)\sum_i\ell_K(x_i))$.
At an infinite place each normalized Vandermonde row has $N$ entries of modulus at most one, since each point occurs in $N-1$ differences.
The other infinite places have total weight $d-f$, so a cell of diameter $\eta$ at the chosen place would force
$$
\eta^f\ge e^{-2T}N^{-(d-f)/(N-1)}\ge e^{-2T-1}.
$$
Indeed $N\le 4d\log(2d)+2\le 8d^2+2\le(2d)^4$ and $N-1\ge4d\log(2d)$.
The choice $\eta^f=e^{-2T-2}$ rules out such a cell containing $N$ points even for $d=f=1$ or $d=f=2$.
Inverting the exterior points preserves pairwise normalized distances within that set.
The two sets in the unit ball need at most $2\lceil2\sqrt f/\eta\rceil^f$ cells in total, so (5) holds with an absolute constant for $T\ge0$.

### Separation and the field sum

The power law follows from the local formula for positive exponents and inversion for negative ones.
Finiteness at height zero forces repetition of positive powers, and every torsion element has height zero.
Finiteness up to $\ell_K(2)$ gives a positive attained minimum, and raising to the order of a torsion factor proves invariance under that factor.
For an independent pair the joint degree $D_0$ lies between one and $d$.
The product of two absolute heights in AD99 has logarithmic exponent $2(3(3!)^2-2)=212$.
Multiplication by $d^2$ and the bound $D_0\le d$ give $\lambda\ell_K(x)\ge c_{\rm prod}(2)d/\log^{212}(3d)=V_d^2$.
Together with minimality this gives the maximum defining $L$, including the case $\lambda>V_d$.
For a dependent pair division by the gcd of the exponents leaves a root of unity in $K$.
Writing $x^a=\zeta u^b$ with $a>0$ and $br+at=1$ gives $(x^ru^t)^a=\zeta^r u$.
Its base has length $\lambda/a$, forcing $a=1$ even when $b=0$.

The shell starting at $L+j$ contributes at most an absolute constant times $e^2 d\log(2d)e^{-(p-2)(L+j)}$.
Summing for $p>2$ yields (6) including points at the threshold.
The disjoint cosets have cardinality $w_K$ and lengths $|j|\lambda$.
Their full normalized sum is $(1+e^{-s\lambda})/(1-e^{-s\lambda})$, and (6) bounds the nonnegative remainder after division by $w_K$.
Since $L\ge V_d$ and $V_d/\log(2d)\to\infty$, the error tends uniformly to zero in growing degree for each fixed $s>2$.

### Records and orders

At measure $M\le2$ the coefficient bound $2\binom ji$ in degree $j$ gives finiteness at each bounded degree, with the constant two available throughout.
Consequently failure of the full gap forces strict decreases to zero in unbounded degrees.
Below $\theta_0<2$ in multiplicative measure, content and leading coefficient have absolute value one.
Removing a zero root would preserve measure in lower degree, and the remaining nonzero constant coefficient has modulus at most $M<2$.
A proper factorization would yield a positive lower-degree competitor by additivity and nonnegativity.
Smyth's strict inequality therefore applies to the monic irreducible minimizer, whose positive measure excludes roots of unity.
It gives reciprocal pairing and the unit constant term gives $\alpha^{-1}\in\mathbb Z[\alpha]$.

Every nontorsion field element has a primitive integer minimal polynomial of degree at most $d$ and positive measure at least $\mu$, including elements with denominators.
Thus $\ell_K(x)\ge\mu$, with equality at $\alpha$.
In any order containing $\alpha$, multiplication by $\alpha^{-j}$ recovers $\zeta$ from $\zeta\alpha^j$.
Each power coset consequently contributes exactly $w_R$ elements, even when $w_R<w_K$.
All order elements are integral, so finite height terms vanish and summing over both members of each complex pair gives $D(x)\ge2\ell_K(x)$ for $x\ne0$.
Reciprocity exchanges the multisets for opposite exponents, and torsion leaves every modulus unchanged.
The two cosets at exponents $\pm j$ for $j>0$ thus contribute $2e^{-sF(j\mu)}$ after normalization.
The complement lies above or at $L$, so (6) at $p=2s$ gives (3) with exponent $-2(s-1)L$ and divisor $w_R$ for every fixed $s>1$.

### Integral and equivalences

The expanding logarithms sum to $\mu$, so the nonnegative $c_\sigma$ sum to one.
The linear lower bound and repeated combination of exponentials give $2t\le F(t)\le e^{2t}-1$.
These give the positive field-independent lower integral and the upper bound $1/s$.
For $g=e^{-sF}$ the two rectangle sums of mesh $\mu$ differ by $\mu g(0)=\mu$.
Doubling their midpoint gives precisely $\mu(1+2\sum_{j\ge1}g(j\mu))$, within $\mu$ of $I_s(F)$.
Adding $\mu$ times the remainder in (3) yields (4).
One expanding embedding gives the upper envelope for $F$ exactly.
Taylor's remainder summed over embeddings is at most $2t^2e^{2t}\max_\sigma c_\sigma$, and $e^{-2st}$ dominates the integrands on the entire half-line.
This proves the limit as $\max_\sigma c_\sigma\to0$ without assuming existence of either type of sequence.

A positive gap bounds $\lambda$ and every record measure away from zero.
The resulting geometric majorants and the bounded error factors give both uniform upper bounds, since each torsion divisor is at least one.
Conversely, along the strict records forced by failure of the gap, the field term diverges as $\lambda=\mu\to0$.
The nonnegative remainder in (3) and the rectangle estimate give $Z_s(R)\ge I_s(F)/\mu-1$ for every eligible order.
The same divergence therefore occurs already for $\mathbb Z[\alpha]$.
Each implication uses one fixed parameter in the indicated open range.

### Source evidence and limits

I found the cited evidence sufficient for the mathematical uses and attribution.
I used the local source inspections for the height normalizations, the published AD99 Theorem 1.6 at rank two and the published Smy71 theorem under its strict threshold.
The qualification about the constant case in Smy71's coefficient lemma does not affect that theorem.
I checked the Loher and Masser comparison with $\theta=1$ and $H=\exp(T/d)$, so $H^{2d}=e^{2T}$, including the separate degree-one prefactor.
The local determinant proof supplies the count independently of their numerical constants and of the sentence about positive rationals on page 277.
I checked the cited source interfaces from the recorded primary inspections and did not re-audit the original papers.
My use of C933 v35 ends with strict records and reciprocity.
The additional assertions there concerning degrees of powers play no role.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1023 v2, field statement](../../claims/Yin_C_G1023_v2.md#statement) | I checked the length, the minimum, (1) and (2) over every degree and the fixed parameter in the field equivalence. |
| [Finding](#finding) | [C1023 v2, orders](../../claims/Yin_C_G1023_v2.md#orders) | I checked the record hypothesis, all orders containing the root, both embedding weights and (3)–(4). |
| [Finding](#finding) | [C1023 v2, count](../../claims/Yin_C_G1023_v2.md#count) | I verified (5) with finite places, inversion, the cell diameter and the absolute constant. |
| [Finding](#finding) | [C1023 v2, direction](../../claims/Yin_C_G1023_v2.md#direction) | I checked attainment, the independent product bound and the coprime exponent argument for (1). |
| [Finding](#finding) | [C1023 v2, tails](../../claims/Yin_C_G1023_v2.md#tails) | I verified (6), the whole power series, the two torsion divisors and the error exponents. |
| [Finding](#finding) | [C1023 v2, integral](../../claims/Yin_C_G1023_v2.md#integral) | I checked both integral bounds, the mesh error and both limiting comparisons. |
| [Finding](#finding) | [C1023 v2, gap](../../claims/Yin_C_G1023_v2.md#gap) | I checked both directions for fields, all eligible orders and the restriction to the generated orders. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the unrestricted domain and total logarithmic measure used in both equivalences. |
| [Finding](#finding) | [C933 v35, records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, strict decreases in (9), all same-degree competitors, unit reduction and reciprocity. |
| [Finding](#finding) | [C933 v35, decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selected status and its identification of the record argument and review. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of (9) through the reciprocal reduction against the same physical version. |
| [Finding](#finding) | [BGH21, edition](../literature/BGH21/Yin_U001.md#bgh21-u001) | I checked the scope of the recorded inspection of arXiv:2108.09857v5. |
| [Finding](#finding) | [BGH21, height](../literature/BGH21/Yin_U001.md#normalization) | I checked §2 on page 4 for local degrees, extension fields, denominators and the primitive minimum. |
| [Finding](#finding) | [Smy08, source](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the normalization evidence for arXiv:math/0701397v2, pages 322–327. |
| [Finding](#finding) | [Smy08, measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the integral, multiplicity, leading coefficient, additivity and the height conversion. |
| [Finding](#finding) | [AD99, scope](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the recorded inspection of the published statements on pages 145–148. |
| [Finding](#finding) | [AD99, heights](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | I checked the individual absolute heights and joint degree in the product inequality. |
| [Finding](#finding) | [AD99, Theorem 1.6](../literature/AD99/Yin_U001.md#exact-selected-statement) | I checked independence, the rank-two constant and the exponent 212. |
| [Finding](#finding) | [Smy71, source](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the recorded inspection of the published proof on pages 169–175. |
| [Finding](#finding) | [Smy71, theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the monic irreducible hypotheses and the strict multiplicative threshold on page 169. |
| [Finding](#finding) | [Smy71, qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked the scope of the coefficient lemma endpoint in the main theorem. |
| [Finding](#finding) | [LM04, edition](../literature/LM04/readme.md#edition) | I checked the identity and pagination of the published comparison source. |
| [Finding](#finding) | [LM04, Theorem 1](../literature/LM04/Yin_U001.md#lm04-u001) | I checked the trivial multiplier, height substitution and degree-one case on page 279. |
| [Finding](#finding) | [LM04, normalization](../literature/LM04/Yin_U001.md#rational) | I checked the qualification about positive rationals after (1.1) on page 277. |
| [Finding](#finding) | [LM04, determinant](../literature/LM04/Yin_U001.md#vandermonde) | I checked the attribution of the determinant method on pages 284–285 and the local change of row normalization. |
