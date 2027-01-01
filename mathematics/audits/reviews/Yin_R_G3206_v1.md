---
author: Yin
---

# Independent review of the field and order height sums in C1023 v2

## Finding

At 2027-01-01T07:15 UTC I found no gap in the full argument of [C1023 v2](../../claims/Yin_C_G1023_v2.md#statement), including (1)–(6), the two comparisons for the expanding conjugates and both equivalences with the unrestricted gap.
The working file had SHA-256 `936206C03CB507DAD7FBD303C3FF443ECFAA2B3B9AEA69C4CE7D5276A99FB718`.
Sheng Yin (Yin) is the human record author.
I was the isolated reviewing agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the fixed candidate, the polynomial contract, the record argument and the mathematical content of the cited source units with assessment histories withheld.
I then checked the source inspection limits and the applicable C933 v35 decision and R1890 finding.
I received no proposer discussion or author defense and used no earlier verdict on C1023.
This finding covers the intermediate result only.
The existence of a uniform bound for either family of sums remains open here.

### Normalization and counting

For $x\ne0$ the BGH21 and Smy08 conventions give $\ell_K(x)=[K:\mathbb Q(x)]m(P_x)$, with the finite places accounting for the leading coefficient.
Reversing the primitive polynomial replaces its positive leading coefficient $a$ by the absolute constant coefficient $a\prod_\beta|\beta|$ after a possible sign change.
The change in its logarithm cancels the change in the sum of positive logarithms when the roots are inverted.
Subtracting the two local expressions for the equal lengths gives the product formula, which applies to every nonzero difference $x_i-x_j$.

In the product of projective distances each point occurs in $N-1$ pairs.
The global product with the local degrees as exponents is therefore $\exp(-(N-1)\sum_i\ell_K(x_i))$.
Every finite factor is at most one because the product of the two maxima dominates both absolute values.
At an infinite place dividing row $i$ by $\max(1,|x_i|_v)^{N-1}$ supplies exactly its share of the denominators and leaves each entry of modulus at most one.
Orthogonalizing the rows bounds the determinant by $N^{N/2}$.
The infinite places other than the chosen one have total weight $d-f$.
Consequently $N$ points in a cell would give
$$
 e^{-TN(N-1)}
 \le \eta^{fN(N-1)/2}N^{(d-f)N/2},
 \qquad
 \eta^f\ge e^{-2T-(d-f)\log N/(N-1)}\ge e^{-2T-1}.
$$
Indeed $N\le 4d\log(2d)+2\le(2d)^4$ and $N-1\ge4d\log(2d)$.
The chosen $\eta^f=e^{-2T-2}$ contradicts this inequality.
Inverting both points preserves their distance, so the two separate unit ball partitions each need at most $\lceil 2\sqrt f/\eta\rceil^f$ cells.
Since $f$ is one or two, the bound is absolute times $e^{2T}$, and each cell contributes at most $N-1$ points.
This proves (5) even at $T=0$ and for $d=1$.

### Separation and the field sum

The local formula for positive powers and inversion give $\ell_K(x^a)=|a|\ell_K(x)$ for every integer $a$.
Finiteness at zero forces a repetition among powers of each element of length zero, and the power identity gives length zero for every torsion element.
Finiteness up to $\ell_K(2)$ now ensures a positive attained minimum, and taking a power killing a torsion factor proves invariance under that factor.

For dependent $u,x$, the exponent of $x$ in a nontrivial relation cannot vanish.
Dividing by the common divisor of the exponents leaves $x^a=\zeta u^b$ with $a>0$, $\gcd(a,b)=1$ and $\zeta\in W_K$, since the quotient has a power equal to one.
For $br+at=1$ the element $x^ru^t$ lies in $K^\times$ and its $a$th power equals $\zeta^r u$.
Its length is $\lambda/a>0$, so $a=1$ by minimality.
This also covers $b=0$ and gives exactly the dependent set $W_Ku^{\mathbb Z}$, since raising a torsion multiple of a power to $w_K$ gives a relation.

For the other elements AD99, Theorem 1.6, applies to two multiplicatively independent nonzero coordinates with joint degree $D_0\le d$.
The product of their individual absolute logarithmic heights has logarithmic exponent $2\kappa(2)=2(3(3!)^2-2)=212$.
Multiplication by $d^2$ gives
$$
 \lambda\ell_K(x)\ge
 \frac{c_{\rm prod}(2)d^2}{D_0(\log(3D_0))^{212}}
 \ge \frac{c_{\rm prod}(2)d}{(\log(3d))^{212}}=V_d^2.
$$
This uses only the fixed rank constant and also holds when the two elements generate a proper subfield.
Combining with minimality gives the threshold $L$ in (1), including equality on the side allowed in the tail.

On the shell starting at $L+j$ the product of the count bound and the largest weight is at most an absolute constant times $e^2 d\log(2d)e^{-(p-2)(L+j)}$.
Summing gives (6) for fixed $p>2$ and proves convergence with the finite initial segment.
The disjoint cosets indexed by all integers contribute exactly $1+2\sum_{j\ge1}e^{-sj\lambda}$ after division by $w_K$.
Only the complement needs the upper bound (6) at $p=s$, so powers beyond the threshold cause no subtraction error in (2).
For every fixed $\delta>0$, $V_d/\log d\to\infty$ gives $d\log(2d)e^{-\delta L}\to0$ uniformly because $L\ge V_d$.

### Records and arbitrary orders

For $\deg P=j$ and $M(P)\le2$, expanding the root product bounds the coefficient of $X^{j-i}$ by $2\binom ji$ in absolute value.
Thus the constant polynomial $2$ supplies a ceiling under which the minimum positive logarithmic measure is attained at every degree bound.
Failure of the full gap forces infinitely many strict drops tending to zero at unbounded degrees.
At a drop below $\log\theta_0<\log 2$ the leading coefficient and content have modulus one.
Removing a zero root would preserve measure in smaller degree, and the remaining nonzero constant coefficient has modulus at most $M(P)<2$.
Additivity and nonnegativity on integer factors exclude reducibility, since a positive factor of smaller degree would contradict the drop.
Every root of the monic irreducible minimizer is an algebraic integer distinct from zero and one, and the polynomial satisfies $M(P)<\theta_0$, giving reciprocity by Smy71.
These are the only record properties needed from C933 v35.

For $K=\mathbb Q(\alpha)$, every nontorsion $x\in K^\times$ has $m(P_x)>0$ with $\deg P_x\le d$, including competitors of degree $d$ with denominators.
Thus $\ell_K(x)\ge\mu$ and equality holds at $\alpha$.
The unit constant coefficient gives $\alpha^{-1}\in\mathbb Z[\alpha]$, so multiplying by $\alpha^{-j}$ tests membership of $\zeta\alpha^j$ in any of the stated orders exactly by membership of $\zeta$.
Each power therefore contributes precisely $w_R$ terms before normalization, even when $w_R<w_K$.

All elements of the order are integral, so both members of each complex pair together give the correct weight in $\sum_\sigma\log^+|\sigma x|=\ell_K(x)$ for $x\ne0$.
The scalar inequality $e^{2a}-1\ge2a$ for $a\ge0$ gives $D(x)\ge2\ell_K(x)$.
Torsion preserves each modulus and reciprocity permutes the conjugates under inversion, so the two signs of $j>0$ give the same $F(j\mu)$.
The exponent zero gives the normalized term one.
Bounding the complement by the field tail at $p=2s$ and dividing by $w_R$ proves (3) for every fixed $s>1$ uniformly in the order.

### Integral and both gap implications

The weights $c_\sigma$ sum to one because $\alpha$ is integral and generates $K$.
The linear lower bound and the nonnegative cross terms in the product of exponentials give $2t\le F(t)\le e^{2t}-1$.
Thus $g=e^{-sF}$ decreases from one with integrable upper bound $e^{-2st}$, and integrating both bounds yields $0<2\int_0^\infty e^{-s(e^{2t}-1)}\,dt\le I_s(F)\le1/s$.
For $A=\mu\sum_{j\ge1}g(j\mu)$ the integral of $g$ lies in $[A,A+\mu]$.
Doubling the midpoint gives exactly $\mu+2A$, with error at most $\mu$ for the doubled integral.
Adding the scaled tail from (3) proves (4).
If just one embedding expands, its weight is one and $F(t)=e^{2t}-1$.
When the largest weight tends to zero, Taylor's remainder is bounded in sum by $2t^2e^{2t}\sum_\sigma c_\sigma^2\le2t^2e^{2t}\max_\sigma c_\sigma$.
The resulting compact convergence and the common exponential tail give the limit $1/s$ without requiring such a sequence to exist.

A full gap bounds $\lambda$ and $\mu$ away from zero, so the geometric term in (2) is bounded and $F(j\mu)\ge2j\mu$ gives a summable geometric majorant in (3).
The errors are uniformly bounded across degrees since $w_K,w_R\ge1$ and the degree factors times the exponentials tend to zero.
Conversely, on the strict records forced by failure of the gap, the field contribution diverges as $\lambda=\mu\to0$.
The nonnegative remainder in (3) and the midpoint bound give $Z_s(R)\ge I_s(F)/\mu-1$ for every such order.
This diverges even for $R=\mathbb Z[\alpha]$ alone.
Each equivalence uses one fixed parameter in its stated range and preserves the full polynomial class.

### Source scope

I accept the BGH21 and Smy08 height identities, the fixed rank product inequality of AD99 and the strict threshold of Smy71 at the cited statement and applicability scopes.
The local records identify the primary passages for these uses, and I found no unresolved issue in their application here.
This review includes no fresh inspection of the original papers or independent audit of their proofs.
For comparison with LM04, Theorem 1, the trivial multiplier and $H=\exp(T/d)$ give $H^{2d}=e^{2T}$, with the separate constant for degree one.
The projective convention gives $H(1/2)=2$ and avoids the ambiguity after (1.1).
LM04 supplies attribution for the comparison and determinant method.
The proof of (5) above requires no external counting bound.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1023 v2 statement](../../claims/Yin_C_G1023_v2.md#statement) | I checked the normalization, minimizer, strict threshold, field estimate and quantifiers in (1) and (2). |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1023_v2.md#orders) | I checked the record hypotheses, arbitrary order, embedding weights, torsion divisor and conclusions (3) and (4). |
| [Finding](#finding) | [Count](../../claims/Yin_C_G1023_v2.md#count) | I checked the projective product, determinant, real and complex partitions and uniform bound (5). |
| [Finding](#finding) | [Direction](../../claims/Yin_C_G1023_v2.md#direction) | I checked attainment, the exact dependent subgroup and the product bound for every independent pair with the chosen minimizer. |
| [Finding](#finding) | [Tails](../../claims/Yin_C_G1023_v2.md#tails) | I checked (6), both series decompositions and the order intersection for every integral power. |
| [Finding](#finding) | [Integral](../../claims/Yin_C_G1023_v2.md#integral) | I checked the midpoint error, both integral bounds and the limit under vanishing maximal weight. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G1023_v2.md#gap) | I checked both directions for each family and the restriction to the generated orders. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the target of the equivalences against all nonzero integer polynomials with total measure and unrestricted degree. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, strict drops, irreducibility, the unit property and reciprocity without using the later power descent. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the record argument and its Smyth input. |
| [Finding](#finding) | [R1890 v1 finding](Yin_R_G1890_v1.md#finding) | I checked the coverage of the record reduction in the selected review after my independent check. |
| [Finding](#finding) | [BGH21 source](../literature/BGH21/Yin_U001.md#bgh21-u001) | I checked the recorded edition and inspection of §2 on page 4 of arXiv:2108.09857v5. |
| [Finding](#finding) | [BGH21 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked the absolute values, local degrees and denominator contributions in any containing field. |
| [Finding](#finding) | [Smy08 source](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the recorded scope for the height identities in arXiv:math/0701397v2. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I matched the integral, full root product and primitive minimal polynomial formulas, including the leading coefficient. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the recorded inspection scope on published pages 169–175 and its qualification about the coefficient lemma. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 and the exclusions for the record root. |
| [Finding](#finding) | [AD99 inspection](../literature/AD99/Yin_U001.md#ad99-u001) | I checked the recorded primary reading of the published statements on pages 145–148 and its proof limits. |
| [Finding](#finding) | [AD99 conventions](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | I checked the individual heights and simultaneous field degree used in Theorem 1.6. |
| [Finding](#finding) | [AD99 product theorem](../literature/AD99/Yin_U001.md#exact-selected-statement) | I checked multiplicative independence, the rank two exponent and the absolute constant after scaling both heights. |
| [Finding](#finding) | [LM04 edition](../literature/LM04/readme.md#edition) | I matched the comparison to the recorded published edition on pages 277–297. |
| [Finding](#finding) | [LM04 Theorem 1](../literature/LM04/Yin_U001.md#lm04-u001) | I checked the multiplier and the height substitution for comparison with the bound on page 279. |
| [Finding](#finding) | [LM04 normalization](../literature/LM04/Yin_U001.md#rational) | I checked the rational example against the product convention on page 277. |
| [Finding](#finding) | [LM04 determinant](../literature/LM04/Yin_U001.md#vandermonde) | I checked the attribution on pages 284–285 and the local proof with projective denominators. |
