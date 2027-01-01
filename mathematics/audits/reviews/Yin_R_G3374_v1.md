---
author: Yin
---

# Independent review of area bounds for integral inverse branches

## Finding

I found no mathematical gap in the [whole working candidate](../../claims/Yin_C_G1032_v5.md#statement), including the powered orbit specialization and the consequences of (4).
The two tests are necessary conditions on inverse branches of one map.
The argument supplies no construction of these branches from arbitrarily small positive measures and yields no Task verdict.

I completed this review for Sheng Yin at 2027-01-01T16:35 UTC as an isolated Codex agent with no role in developing the proof.
The SHA-256 of the entire working file Yin_C_G1032_v5.md was `E190FF19EDFD41C9E6F3C2672F122569D1CBC0AD57E593A85A451362CB4E6827`.
I first read the fixed mathematical texts with assessments withheld and formed my findings before consulting the selected input decisions, relevant passages of their reviews and the source evidence.
I used no development dialogue, defense or parallel proof.
I checked the arguments below directly, including the particular steps used from C1032 v1, C855 v2 and C933 v35.

### Normalization and extraction of integral coefficients

At each simple point, including infinity in a reciprocal coordinate, the formal inverse has coefficients in the field of definition and nonzero derivative in a local parameter.
A fractional linear change acts inside the fraction field in (1) because a nonconstant germ cannot make the denominator identically zero.
After prescribing the zero and pole of the coordinate, the derivative condition fixes its one remaining scalar.
A finite extension \(L/K\) containing an auxiliary point preserves (1) by inclusion of the series rings.
Each embedding of \(K\) has exactly \([L:K]\) extensions, so pulling back the domains and radii preserves both logarithmic means.
The normalized coefficients in (6) belong to the integers of the field then in use.

In the coordinate with \(q\) at infinity, coprimality gives \(\deg U=n>\deg V\) for a pole and \(\deg V=n>\deg U\) for a zero.
Scaling at a finite place therefore leaves a leading term \(A=cX^\epsilon\) with \(\epsilon=0\) or \(1\), respectively.
Multiplication by \(A^{n-1}\) turns each lower term \(p_k g^k\) into \(p_k A^{n-1-k}(Ag)^k\), giving the asserted monic recurrence.
Consequently one denominator \(D\) for powers zero through \(n-1\) works for every nonnegative power of \(W=Ag\).

If \(D\) starts with \(dX^t\), the coefficient at degree \(t\) of \(DW^m\) is \(dW(0)^m\).
Its integrality for unbounded \(m\) forces \(W(0)\) integral.
The binomial expansion gives integral \(D(W-W(0))^m\) of order at least \(m\), so division by \(X^m\) keeps the same denominator for the next series.
Induction proves coefficientwise integrality of \(W\) even if \(D(0)=0\).
Removing the shift and scalar now bounds the valuations of the coefficients of \(g\) below by \(-v(c)\).

Discreteness gives the minimum attained at \(b\), and \(\bar h\) for \(h=g/b\) has positive finite order \(k\).
Joint scaling of the two polynomials leaves at least one nonzero reduction.
Evaluation at \(\bar h\) takes a nonzero polynomial of initial degree \(e\) to a series of order \(ek\), since higher powers have strictly greater order.
The reduced equation forces both evaluations nonzero with orders differing by one, hence \(k=1\).
The coefficient \(1/b\) is therefore a unit, giving (6) at every finite place without assuming good reduction.

### The two coordinates and the pair product

A pole of the map is distinct from both zeros even in degree two.
Writing \(S=T_{ij}\) and \(u=S(q)\), the new coordinate \(S/(1-S/u)\) has the prescribed pole and derivative.
Since \(S(f_i)=X+O(X^2)\), its quadratic coefficient increases by exactly \(1/u\).
Both coefficients are integral by (6).
Switching \(i,j\) and keeping the same pole gives the other integral reciprocal.
The divisors of \(T_{ij}\) and \(T_{ji}\) cancel, so the product of those reciprocals equals \(C_{ij}^{-1}\) and descends by \(\mathcal O_L\cap K=\mathcal O_K\).
In a coordinate sending \(z_j\) to infinity, the linear term at \(i\) gives \(T_{ij}=(T-b_i)/c_i\), while the simple pole at \(j\) gives \(T_{ji}=c/(T-b_i)\).
Thus the nonzero algebraic integer in (8) is \(c_i/c\), with the orientation needed in the area estimate.

### Disjoint images and the signed area

Over each finite regular value the \(n\) local inverse charts exhaust the fiber throughout a sufficiently small disk by the degree count.
Simple connectivity trivializes this covering.
Applying the original map recovers the parameter, and uniqueness of continuation back to zero separates different labels even if two images were first compared at different parameters.
This gives injectivity and disjointness on the entire domain.
The designated point over zero is reached only by its own sheet at zero, which accounts for exactly one simple pole after the coordinate change.

On the circle of radius \(v<r\) with \(v>0\), the argument principle subtracts one pole from either zero or one preimage.
The winding number is \(-1\) throughout the other images and nonpositive elsewhere off the curve.
For an enclosing disk of radius \(M\), the integral of the absolute kernel in \(z\) is at most \(\int_{|y|<2M}|y|^{-1}\,dA(y)=4\pi M\), uniformly for \(w\) on the rectifiable curve.
This justifies interchange, and circle averaging gives \(\pi|w|^2/w=\pi\bar w\) for \(w\ne0\) and zero at zero.
Absolute convergence on the interior circle permits Laurent integration, with mode \(-1\) contributing \(-\pi|a|^2/v^2\) and each positive mode contributing \(\pi j|a_j|^2v^{2j}\).
Integrating each \(|g_i'|^2\) gives the same positive weights for its Taylor coefficients.
Disjointness bounds the sum of those areas by the negative signed integral.
Multiplication by \(v^2/\pi\) and monotone convergence give (9) including the empty list, with no boundary regularity required at radius \(r\).

For a disk parametrization with derivative \(\lambda\), the pole coefficient becomes \(\sigma(c)/\lambda\) and the other first coefficients become \(\lambda\sigma(c_i)\).
The resulting sum of squared ratios is bounded by \(r_\sigma^{-4}\).
For \(s>1\), the arithmetic and geometric mean comparison followed by the uniform embedding average uses \(\mathbb E_\sigma\log|\sigma(x)|=\log|N_{K/\mathbb Q}(x)|/[K:\mathbb Q]\ge0\) for each nonzero algebraic integer in (8).
This proves (2), whose left side is zero for \(s=1\).

### The single branch and its degree range

The series \(g/X\) is an integral unit with constant term one, so the reciprocal Laurent coefficients are integral.
If all \(a_2,\ldots,a_{2n-1}\) vanished, substitution of \(R_0(T)\) into the remainder would preserve order at least \(2n\) since \(R_0'(0)=1\).
The multiplier \(TUV\) has order two.
The resulting numerator \(UV-T(V^2+a_0UV+a_1U^2)\) has degree at most \(2n+1\) and order at least \(2n+2\), forcing the zero polynomial.
Then \(1/T=1/R_0+a_0+a_1R_0\) would make \(1/T\) constant on a generic fiber, contradicting \(n\ge2\).
This also checks the first range \(j=2,3\) for \(n=2\).
One nonzero index works at every embedding.
The reciprocal coordinate has a single pole of coefficient one at zero, so (9) gives \(j|\sigma(a_j)|^2\rho_\sigma^{2j+2}\le1\).
The same norm calculation over the enlarged field gives (3) with the original mean.

### Critical values and constants

The powered root multisets are stable under conjugation, and conjugation preserves the local degrees in the fibers.
The allowed critical values are reciprocals of the points \(\beta^N=x^l\) with \(l=2,4\).
Their moduli are at least \(\exp(-4B/N)\), so equality on the boundary causes no problem for the open disk.
Equation (2) gives the exponent \(16B/N\), and (3) gives \(4B/N\ge\log j/(2j+2)\).
The derivative of the last quotient has the sign of the decreasing function \(1+1/j-\log j\), so a minimum lies at an endpoint.
At \(2\) the quotient is \(\log 2/6\ge\log(2n)/(8n)\) by decrease of \(\log(2n)/n\) from \(n=2\).
At \(2n-1\) the denominator is \(4n\) and \(2n-1\ge\sqrt{2n}\).
These estimates give \(32nB\ge N\log(2n)\), and \(n=Nd+1\) gives \(n/N\le2d\).

Inversion turns the exterior of the disk with the added segments into a domain star-shaped about zero that omits every allowed value.
If the normalized exterior map starts with \(az\), inversion in both variables gives derivative \(1/a\) at zero.
The simply connected exterior identity gives \(a=\operatorname{cap}H\).
For (SC1) the Joukowski image removes an interval of length \(2+e^v+e^{-v}=4\cosh^2(v/2)\) in the unit normalization.
For (SC2) each Green function is bounded above by the disk Green function on its exterior by harmonic comparison across infinity.
At every boundary point of the union at least one individual Green function vanishes there, and the other differences are nonnegative.
The finite radial slits have regular boundary points, including tips by the local square root coordinate.
The common comparison therefore has nonnegative value at infinity, with the sign giving the claimed upper bound for the logarithmic capacity.

Each \(x,l\) supplies \(N\) endpoints of logarithmic excess \(v=l\log^+|x|/N\).
The bound \(2\log\cosh(v/2)\le v^2/4\) gives total cost at most \((4+16)E/(4N)=5E/N\), including repetitions as an overcount.
Equation (2) yields \(20E/N\) in the exponent, so taking the smaller bound proves (4).
For \(s\ge3\), \(\log 2\le20E/N\le20\mu^2/N\) gives (5) and the uniform eventual exclusion since \(N\ge1\).

### Scope of the inputs

I checked the selected decisions in C1032 v1, C855 v2 and C933 v35 and compared the corresponding passages in R3357 v1, R3360 v1, R1086 v1 and R1890 v1 after forming my initial findings.
Only the coefficient induction, capacity convention, common disk comparison and elementary strict record consequences enter here.
Below \(\log 2\), the strict degree minimum forces leading coefficient of modulus one, excludes a removable zero and forces constant term of modulus one by the root product.
Additivity and nonnegativity on integer factors then force irreducibility after sign normalization, as any factor of positive measure in a proper factorization would contradict strict decrease.
No reciprocity or preservation of degrees under powers is needed.

I accept the recorded Den09 v1 Haar probability normalization and Hay59 centered Jensen formula at the cited scopes.
Removing a monomial leaves the circle integral unchanged, and the interior zero corrections cancel the negative logarithms in the constant term.
Boundary zeros are integrable and contribute zero correction, giving the total natural logarithmic measure with \(\log|b|\) retained.
Under the BGH21 v5 convention the valuations are prime ideal exponents, so nonnegativity at all finite places makes the principal fractional ideal integral.
I used these three source units at their recorded inspection depth.
I also checked the cited Dim19 v1 PDF directly, where Section 3 on pages 12–13 gives inverse conformal radius for the simply connected complement.
I accept that identity at statement and applicability scope.
I did not re-audit the original source proofs.
The empty-list case of (9) is the classical area theorem after scaling and inversion.
A precise reference for that attribution remains to be verified outside the supplied inputs.
I verified the complete local proof of (9), so the argument needs no external area inequality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1032_v5.md#origin) | I checked how the two tests use one map and treated the proposed construction as motivation only. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1032_v5.md#statement) | I checked the regular fiber, fraction field condition, embedding averages and quantifiers in (1) through (3). |
| [Finding](#finding) | [Powered orbits](../../claims/Yin_C_G1032_v5.md#powers) | I checked the polynomial hypotheses, (4), (5), the prescribed degree and the uniform sequence assertion. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G1032_v5.md#normalization) | I checked extension of scalars, both possibilities for the leading coefficient, the monic recurrence and reduction proving (6). |
| [Finding](#finding) | [Pair product](../../claims/Yin_C_G1032_v5.md#pair) | I checked both coordinate changes, quadratic differences, descent of the product and the ratio in (7) and (8). |
| [Finding](#finding) | [Area](../../claims/Yin_C_G1032_v5.md#area) | I checked the winding sign, absolute integrability, coefficient weights, disjoint areas and radial limit in (9). |
| [Finding](#finding) | [Branch count](../../claims/Yin_C_G1032_v5.md#count) | I checked continuation, disjointness, scaling of the pole and linear terms, and averaging for (2). |
| [Finding](#finding) | [Single branch](../../claims/Yin_C_G1032_v5.md#single) | I checked formal inversion, the order and degree contradiction, the common nonzero index and the norm estimate for (3). |
| [Finding](#finding) | [Uniform domains](../../claims/Yin_C_G1032_v5.md#slits) | I checked conjugation, the disk and slit choices, both endpoint estimates and all constants in the final bounds. |
| [Finding](#finding) | [Coefficient induction](../../claims/Yin_C_G1032_v1.md#characters) | I checked the single denominator argument for a local valuation ring and its use after the monic recurrence. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G1032_v1.md#capacity) | I checked the identification of the leading exterior coefficient with capacity. |
| [Finding](#finding) | [Source scope](../../claims/Yin_C_G1032_v1.md#limits) | I checked the extent of the recorded Dim19 capacity input used in the inversion. |
| [Finding](#finding) | [Common disk](../../claims/Yin_C_G0855_v2.md#argument) | I checked (SC1) and (SC2) for arbitrary finite radial slits on the same disk, including repeated directions and zero lengths. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked the consequences of (9) below \(\log 2\) needed for the polynomial hypotheses. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded logarithm and probability measure from Section 1 of the preprint. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the use of (1.2) with zeros at the center removed and boundary zeros allowed. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the prime ideal exponent convention for the local valuation argument. |
| [Finding](#finding) | [Dim19](../../literature/pdf/Dim19.pdf#page=12) | I checked the capacity identity across pages 12–13 of Section 3 in arXiv 1912.12545v1 for this simply connected exterior. |
