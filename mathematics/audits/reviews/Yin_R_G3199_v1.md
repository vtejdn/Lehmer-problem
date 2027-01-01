---
author: Yin
---

# Bounded representatives at dyadic levels in C931 v13

## Finding

At 2027-01-01T06:52 UTC I independently reviewed the entire working version of [C931 v13](../../claims/Yin_C_G0931_v13.md#statement) for Sheng Yin.
The SHA-256 of the complete file was `3AB27CE83E005F90E7AB72BA846B832C1E89815366C2694C228FB6CF5628BC45`.
I was the delegated agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the cited mathematical inputs before consulting prior decisions or review findings.
I then checked the retained grid argument, its selected self-review at the cell count, the scope of the earlier image calculation and the source evidence for the integral formula.
I used no proposer discussion or defense.

I find all four conclusions justified for the same retained levels.
For each input and each allowed interval the selection works simultaneously for every admissible $U$, $n$ and $E$.
The constants and the proportion are uniform across inputs and starting indices.
The selected indices may depend on the input and the interval.

### Measure and quotient order

I accept the Haar probability convention of Den09, arXiv:0905.0604v1, §1, pp. 1–2, and the centered Jensen formula of Hay59, TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2), on the evidence of the cited source units.
The root sum is a deduction in the Den09 unit.
The Hay59 unit identifies the boundary argument and the centered formula independently of the defective general display.
I checked the application using those records without reauditing the original proofs.
After removing any monomial at zero, the polynomial is analytic across the closed unit disk with nonzero center value.
Adding the interior corrections $\log(1/|x_i|)$ to the logarithm of its absolute center value cancels the negative root logarithms.
The circle singularities are integrable and give zero correction.
The leading term contributes $\log|a|=0$ by monicity, giving total natural logarithmic measure $\mu$ with no division by $d$.

The monic minimal polynomial gives a free integral basis $1,\alpha,\ldots,\alpha^{d-1}$ of $A$.
Evaluation at its distinct roots is invertible over $\mathbb C$ by the Vandermonde determinant.
In these coordinates multiplication by $1+\alpha^N$ has diagonal entries $1+x_i^N$, all nonzero since a vanishing entry would imply $\alpha^{2N}=1$.
Its image is the defining ideal, so its absolute determinant gives the finite additive index even when some powers of conjugates coincide.
Writing $H_i=\max(1,|x_i|)$ gives $|1+x_i^N|=H_i^N|1+z_i^N|$.
The product of the first factors is $e^{N\mu}$ and every second factor is at most two.

### Choice of levels

For successive positive losses at $s$ and $s+r$ in one coordinate, put $z=z_i^{2^s}$.
The later loss gives $|1-z^{2^r}|\ge 2-|1+z^{2^r}|>1$.
Factoring out $1+z$ leaves $1-z$ and the $r-1$ factors $1+z^{2^j}$ for $1\le j<r$, each of modulus at most two.
Thus the earlier loss is strictly less than $r\log 2$, also for $r=1$.

After deleting the union of the last positive positions, every surviving positive term can still use its successor in the original interval.
For each coordinate the corresponding gaps sum to at most $L-1$, including the case of at most one positive position where the sum is empty.
Consequently the remaining total loss is at most $d(L-1)\log 2$.
At most $(L-1)/4$ remaining positions can exceed $4d\log 2$.
The count left is at least $L-d-(L-1)/4\ge (L+1)/4$, which is strictly greater than $L/4$ even at $L=2d$.
The product of the second factors is at least $e^{-\Lambda(s)}\ge 2^{-4d}$ there, proving (1).
All gaps were measured inside the given interval, so the argument needs no initial waiting time.

### Fibers, injectivity and loss

Fixing $v_0$ in a nonempty fiber gives an injective map from its values to $A$ by $v\mapsto w=(v-v_0)/(1+\alpha^N)$.
Membership follows from equality of residues and uniqueness from the fact that $1+\alpha^N$ is nonzero in the field.
Choose any one word for each value.
Digit differences have absolute value at most $U$, so the numerator at $x_i$ has modulus at most $UNH_i^{N-1}$.
Division gives a bound of $UNH_i^{-1}e^{\lambda_i(s)}\le R_i$.

Each real coordinate requires at most $\lceil 4R_i\rceil\le 5R_i$ intervals since $R_i\ge1$.
The two members of a complex pair have equal radii and use two real coordinates in total.
Within one box the real differences have modulus at most $1/2$ and the complex differences at most $\sqrt{2}/2$, including endpoints.
A nonzero difference in $A$ would have absolute field norm both strictly below one and a positive integer.
This proves the needed separation directly, with one factor $5R_i$ per embedding.
The product is at most $(5UN)^d 2^{4d}=(80UN)^d$, giving (2) also for the maximum over fibers.

For two distinct values from $T_n(U)$ in one fiber the nonzero difference has absolute norm at least $|Q_N|$ by multiplicativity and integrality of the quotient.
The upper bound from the $n$ digits is $(Un)^d e^{(n-1)\mu}$.
Together with (1) these imply $(N-n+1)\mu\le d\log(16Un)$, contradicting the strict hypothesis (3).
This covers $n=1$ and $n=N$ and makes no inference at equality.
For example, at $\alpha=2$, $U=2$, $n=2$ and $N=8$ all losses vanish and (3) holds since $7\log 2>6\log 2$.
The words $(2,0)$ and $(0,1)$ still give the same value.
The injectivity and the fiber count both concern distinct values.

For every nonempty $E$ the fiber count gives $|\pi_N(E)|\le |E|\le (80UN)^d|\pi_N(E)|$.
Taking logarithms and dividing by $N$ proves both sides of (4).
For fixed $U$, the ratio $\log(80UN)/\log(2N)$ is bounded by $\log(80U)/\log 2$ for all $N\ge1$.
Thus the stated growth condition makes the loss tend to zero uniformly in $E$ even along varying inputs.
For a given degree, $2^s/(d(s+1)\log 2)$ is nondecreasing and unbounded, so a sufficiently late start works throughout the next $2d$ levels.
That threshold may depend on the degree and is separate from the validity of (1)–(4) in every interval.
The estimates supply no positive lower growth rate for the original support.
This finding covers the intermediate claim only and makes no Task assessment.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v13 statement](../../claims/Yin_C_G0931_v13.md#statement) | I checked the domain, total measure, common choice of levels and all four conclusions for distinct values. |
| [Finding](#finding) | [C931 v13 levels](../../claims/Yin_C_G0931_v13.md#levels) | I checked the successive losses, deletion count, strict proportion and determinant bounds for every start. |
| [Finding](#finding) | [C931 v13 division](../../claims/Yin_C_G0931_v13.md#division) | I checked the integral quotients, embedding radii, strict separation, short-block norm comparison and summation over fibers. |
| [Finding](#finding) | [C931 v13 scope](../../claims/Yin_C_G0931_v13.md#scope) | I checked the fixed alphabet limit for varying inputs and the distinction between reduction loss and growth of support. |
| [Finding](#finding) | [C931 v13 motivation](../../claims/Yin_C_G0931_v13.md#origin) | I distinguished the motivating image problem from the counting method used here. |
| [Finding](#finding) | [C931 v12 setup](../../claims/Yin_C_G0931_v12.md#statement) | I compared the single quotient with the factor at $j=1$ and identified the extra hypotheses of the joint problem. |
| [Finding](#finding) | [C931 v12 simultaneous images](../../claims/Yin_C_G0931_v12.md#image) | The image result supplies context only and contributes no unit, power-degree or starting-level requirement. |
| [Finding](#finding) | [C281 v1 norm grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | I checked the separation method and its application to divided differences with new radii and cells of side length $1/2$. |
| [Finding](#finding) | [R535 v1 grid check](Yin_R_G0535_v1.md#current-effective-height-one-finding) | I compared the earlier self-review of strict cells and complex multiplicities after forming my own finding. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability normalization. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the one-variable sum and its specialization to the monic minimal polynomial. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked analyticity, the center value, the signs of the interior contributions and the treatment of circle zeros. |
