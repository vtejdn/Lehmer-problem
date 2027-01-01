---
author: Yin
---

# Independent review of heights on growing sets of powers

## Finding

I found no gap in the statement or proof of [C904 v345](../../claims/Yin_C_G0904_v345.md#statement) on the stated tail of shrinking strict records.
The lower bound retains the reduced joint integral even when it diverges.
The obstruction in (12) requires the fixed positive margin in (11) and uses no global spectral inequality.
This is an intermediate proof review and gives no Task verdict.

I completed this review for Sheng Yin at 2027-01-01T09:04 UTC as a separate Codex agent in a fresh context with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0904_v345.md` at SHA-256 `5D61EE48D29A32F7C4C71A8E44505F605843DAB76F7B559036B325F61FAEF313`.
I formed my initial findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories and selectors withheld.
I then checked the applicable fixed input decisions, review passages and local source evidence.
I used no development dialogue or author defenses.

### Uniform independence

The record minimum includes the leading coefficient and all smaller degrees.
At the ceiling $\log 2$ the coefficient bounds give finiteness at each degree, so shrinking positive minima force unbounded degrees.
Strict decrease excludes zero roots and proper factorizations on this tail, and the endpoint coefficients have modulus one.
Smyth gives reciprocity below $\log\theta$, and the absence of fixed points of inversion gives even degree.
If $L'=\mathbb Q(\alpha^q)$ were proper for positive $q$, the conjugates over each embedding of $L'$ would have equal modulus.
The norm $a=N_{K/L'}\alpha$ would then have total measure $\mu/[L':\mathbb Q(a)]>0$ in smaller degree, contradicting strict decrease.
Inversion handles negative powers.

The shift and positive row divisor preserve the vanishing of every rational relation, including for arbitrarily negative exponents.
For each conjugate the two factors in a Gram entry have moduli at most one, so replacing both by their phases costs at most $2W|\log\rho|$.
The unit norm gives mean cost at most $4W\mu/d$.
For every nonzero difference $q$ the phase estimate (6) of v344 applies at degree $d$ and height $|q|\mu/d$.
Its first harmonic estimate permits growing $|q|$.
Voutier gives $\log(2d)/d=o(\mu)$, so $W\le kCd$ and $k\mu\le1$ give the claimed entry bound with a constant depending only on $C$.
The quadratic form error is at most $A_C B\sqrt{k\mu}$ times the squared norm.
With the stated choice of $b_C$ this leaves eigenvalues at least $1/2$ on $kS$.
Translation inside $kS$ covers every smaller sum, including $0S$, and a singleton causes no off-diagonal condition.

### The full kernel and its lattice

Shifting and cancelling a polynomial gcd leaves degrees at most $D$, and joint primitive scaling removes the remaining rational ambiguity up to sign.
Independence gives nonzero original evaluations and hence $U(\alpha)\ne0$.
The cross product uses the original supports and vanishes coefficientwise on $(m+\ell)S$.
After cancellation, multiplying $Q=a_1P_1+a_2P_2$ by each of $f^\ell,g^\ell$ and using the cross identity and Bézout gives exactly $P_1,P_2$.
The support condition concerns the products, so holes in $A$ and dense reduced factors are harmless.
Projection to the first coordinate is injective.
A relation among the translates indexed by $(m-\ell)S$ would multiply a Laurent polynomial by $F^\ell$ to give zero, proving the lower rank bound even at $m=\ell$.

Clearing denominators gives the intersection lattice rank $R$.
If an integral basis combination belongs to $p\mathbb Z^{2N}$, division by $p$ stays in the rational space and in the lattice.
Thus its basis coefficients vanish modulo $p$, giving a unit maximal minor at each prime.
Separately, a prime dividing the least denominator of a multiplier leaves its cleared reduction nonzero.
Joint primitivity leaves at least one of the two polynomial powers nonzero modulo that prime.
Multiplying that power by the cleared multiplier in the residue Laurent domain gives a nonzero reduction, contradicting divisibility of the cleared coordinate.
This proves integrality even if neither individual coefficient list is primitive.

Integer gcd operations preserve the full lattice and remove one pivot at a time from the remaining columns.
In decreasing order of least exponents, every complex orthogonalization residual retains its own nonzero integral lowest coefficient.
After shifting, Jensen gives mean logarithm at least zero, with boundary zeros integrable.
Orthogonality counts all coefficients on $A$ and the coprime pair has positive continuous maximum on the circle.
Concavity applied to the squared norm therefore gives log distance at least $\ell T$.
Cauchy–Binet with the adjoint makes the product of the distances the Euclidean norm of the maximal minors.
The primitive minors give zero finite contribution, proving (8).

### The opposite bound and choice of scale

Expanding the equation over the power basis and then passing to the distinct embeddings uses an invertible Vandermonde matrix.
Shifting the exponents multiplies each row by a nonzero scalar.
The resulting rank is $2N-R$ and the pairing defining the annihilator is bilinear.
In complementary coordinates the bases have blocks $\binom{I}{C_1}$ and $(-C_1\ I)$, so complementary minors agree up to signs and a common change of basis factor.
The product formula cancels this factor.
At a prime of ramification index $e$ and residue degree $f_0$, the $ef_0$ embeddings with valuation divided by $e$ give the weight $f_0\log p$ per integer order.
This verifies invariance under extension to the splitting field.

Projection bounds the archimedean volume by the product of row norms, and ultrametric expansion bounds every finite minor by the product of row maxima.
Both endpoints $0,mD$ occur and both blocks contain the entire exponent set.
Thus the local maximum factors exactly as in the candidate, including at a denominator prime of $y$.
Summing costs at most $\ell H+mD h(\alpha)+\tfrac12\log(2N)$ per row, which with (8) gives (6).

On the tail $L\to\infty$ we have $u\ge1$.
The $u$ successive size ratios telescope to $|u^2S|$, so one is at most $B^{1/u}$ and its $m$ satisfies $m+u\le k$.
Then $N/R\le B^{1/u}$ gives $R/(2N-R)\ge B^{-2/u}$ by $(B^{1/u}-1)^2\ge0$.
Using $T\ge0$, $m/u\le u$ and $N\le B$ gives exactly (4).
Since $\log B\le L/2$, the relative loss and logarithmic additive error are $O(1/\log L)$ and $Cu\mu=o(1)$.
No coefficient bound enters these errors.

Counting multiplicities gives (9), including $s=1$.
Assigning overlapping positions once gives at most $kw+1$ integers per interval multiplicity vector, even for real endpoints and $w=0$.
For $t>0$ the derivative of $t\log(e(1+k/t))$ is $\log(1+k/t)+t/(k+t)>0$.
At $t=cL/\log L$ the logarithmic factor is $\log L+3\log\log L+O_c(1)$.
The zero separator case contributes no logarithmic cost.
This gives a strict saving below $L/2$ in both ranges of (1) and also for $c+\gamma<1/2$ in the varying cover.
The extra $\tfrac12\log k=o(L)$ preserves that saving.

### Bounded heights and the exception

Equation (4) forces bounded $T$ for bounded $H$.
For the reverse direction the reduced list has two members and no common nonunit in the integral Laurent ring.
Its one input is nontorsion and every monomial height is at most $D\mu/d\le C\mu$.
For any fixed bound on $T$, v280 gives the required upper comparison and convergence, with projective height equal to the quotient height by the product formula.
This applies even when cancellation increases the term count.

The integral argument of v276 applies separately to each fixed pair.
Jensen in the extra variable identifies $T$ with the measure of $f+Yg$.
In the nonreciprocal case the specialization preserves nonreciprocity by eventual injectivity on pairwise sums, and the logarithmic tails need control only for this fixed polynomial.
In the reciprocal case $g=\pm X^v f(X^{-1})$ and $T=m(f)$, so reciprocity of $f$ would force a signed monomial quotient.
Smyth therefore gives the stated threshold outside the exception without a moving support cap.
For a signed monomial quotient the reduced entries are signed monomials, and translation of the original supports gives $|j|\le D$.
This verifies (5), the fixed deficit implication and $H=|j|\mu/d$ in the exceptional case.
Nontorsion makes the sign and exponent unique.

### Charge and quantifiers over presentations

The integral chart and the local degree weights agree with C1022 v9.
In the proposed spectral inequality the local term equals $-j_v$ when the truncated valuation is negative and is nonnegative otherwise.
Thus $h_2\le h+\tfrac12\log 2$ gives the stated strict inequality for $2h+J_0$ conditional on that premise.
The local comparison and the nonnegativity of $J_0$ are independent of this premise.

For (12), every quotient outside the signed Laurent monomials satisfies (4) with $T\ge\log\theta$, including monomials with a rational coefficient other than $\pm1$.
For a nonrational signed power, $j\ne0$, the sign lies in the permitted base field and the remaining unit is nontorsion.
One representative with exponent $j$ or $-j$ and radical degree one satisfies C995 v3 (A) in either orientation.
The trace has exactly $d/2$ conjugates since the quadratic with a prescribed trace determines the inverse pair.
The odd primes counted in (11) thus give exactly $S(T)$ of that input for the trace polynomial.
By monotonicity one may replace this sum by the fixed lower bound $\kappa+\eta$ before taking $\rho_b\to1$ and $(\log G_d)/n\to0$.
This avoids any upper bound on the sum or on the moving exponent.
The elementary logarithm estimates and $\theta>5/4$ give $\kappa<1/5<\min(\log\theta,\tfrac14\log3)$.

Fix any nonrational $x\in K$ with $2h(x)+J_0(x)\le\kappa$, so $h(x)+J_0(x)\le\kappa$ by nonnegativity of height.
Even one presentation satisfying (3) on the uniform tail under (11) would contradict (12).
Hence every presentation with the prescribed span violates (3), and applying (1) for each fixed $\varepsilon$ gives the claimed lower limit for $s\log L/L$.
The power basis represents $1/x$ or $xG(\alpha)$ as needed.
The example $XG=1-P$ gives the specified value without formal equality, and $F=G=X-2$ loses exactly $\log2$ by reduction.
The rational value $1/2$ illustrates why a general quotient need not be a unit.

For any nonzero algebraic value, C1022 v10 gives the attained minimum of the critical presentation cost over the allowed fields and data.
For a covered nonrational $x$, this minimum equals $J_0(x)$ and the cost is the normalized log norm of the common ideal.
The lower bound holds for every such cost by the direction of the minimum.
Attainment may use an extension and gives no bound on a support in powers of $\alpha$.
The proof supplies neither the margin (11) on all records nor a violation of the proposed inequality.

### Evidence and limits

After the mathematical check I compared the fixed input selections and relevant passages in [R1890](Yin_R_G1890_v1.md#finding), [R2203](Yin_R_G2203_v1.md#finding), [R2210](Yin_R_G2210_v1.md#finding), [R2214](Yin_R_G2214_v1.md#finding), [R2216](Yin_R_G2216_v1.md#finding) and [R3231](Yin_R_G3231_v1.md#finding) for the records, valuations, integral threshold, exterior norms, bounded comparison and phase estimate respectively.
I checked the same interfaces for the conditional implication in [R3216](Yin_R_G3216_v1.md#finding), the attained minimum in [R3223](Yin_R_G3223_v1.md#finding) and the simple-prime estimate in [R3229](Yin_R_G3229_v1.md#finding).
I used the established inputs at their fixed scopes without repeating the full reviews of their dependencies.

The cited local source inspections support the statements and conventions used here.
In particular the root sum follows from the centered formula in Hay59, and the degree factor in BGH21 gives $m(P)=d h(\alpha)$, avoiding the [height normalization issue](../literature/Den09/Yin_U001.md#height-normalization-finding).
I accepted the established source inputs at the scopes below without reopening the original proofs.
The global comparison behind the first inequality of Ope26w remains unverified in this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the comparison](../../claims/Yin_C_G0904_v345.md#origin) | I distinguished the earlier bounded comparisons and the provenance of the method from the new estimate. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0904_v345.md#statement) | I checked the moving data, reduction, normalizations, quantifiers and conclusions (1) through (5). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0904_v345.md#powers) | I checked the scaled Gram matrix, the uniform choice of the constant and translation of every smaller sumset. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0904_v345.md#kernel) | I checked both directions of (7), the original support constraint and both rank bounds in (6). |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0904_v345.md#lattice) | I checked saturation, integral multipliers, elimination, residual norms and the determinant lower bound (8). |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G0904_v345.md#rows) | I checked the full annihilator, complementary minors and every local contribution to the upper bound in (6). |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G0904_v345.md#scales) | I checked the telescoping ratios, admissible sumsets and the constants and errors in (4). |
| [Finding](#finding) | [Covers](../../claims/Yin_C_G0904_v345.md#covers) | I checked (9) and (10) for arbitrary positions, overlapping intervals and the fixed and growing parameter ranges. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G0904_v345.md#gap) | I checked boundedness in both directions, the upper comparison and the uniform signed monomial exception. |
| [Finding](#finding) | [Height test](../../claims/Yin_C_G0904_v345.md#test) | I checked the conditional implication separately from (11) and the uniform unconditional deduction of (12) under that margin. |
| [Finding](#finding) | [Presentations](../../claims/Yin_C_G0904_v345.md#limits) | I checked every denominator quantifier, the examples and the implication for critical costs. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared normalization and unrestricted scope solely to identify the limits of the intermediate result. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment, irreducibility, inversion and the norm descent for every power. |
| [Finding](#finding) | [C904 v344 comparison](../../claims/Yin_C_G0904_v344.md#statement) | I compared the interval and cardinality tests and their small quotient height hypothesis. |
| [Finding](#finding) | [C904 v344 cardinalities](../../claims/Yin_C_G0904_v344.md#count) | I checked the role of the earlier counting argument as motivation for the enlarged set. |
| [Finding](#finding) | [C904 v344 phases](../../claims/Yin_C_G0904_v344.md#harmonics) | I checked (6) at full degree with the actual moving height and no fixed frequency cap. |
| [Finding](#finding) | [C345 v987 energy](../../claims/Yin_C_G0345_v987.md#layers) | I checked the first frequency of (1) for the primitive minimal polynomial with multiplicity one. |
| [Finding](#finding) | [C904 v275 local weights](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local embedding count and valuation scaling used for field extension. |
| [Finding](#finding) | [C904 v279 equations](../../claims/Yin_C_G0904_v279.md#linear) | I checked the conjugate rank argument and the change from boxes to arbitrary products on a finite set. |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | I checked the exterior norm definition and the signed complementary minor identity for a bilinear annihilator. |
| [Finding](#finding) | [C904 v279 rows](../../claims/Yin_C_G0904_v279.md#rows) | I checked subadditivity of the height for independent rows at archimedean and finite places. |
| [Finding](#finding) | [C904 v279 comparison](../../claims/Yin_C_G0904_v279.md#relative) | I checked the fixed support cap in the comparison with (13). |
| [Finding](#finding) | [C904 v283 comparison](../../claims/Yin_C_G0904_v283.md#statement) | I compared the exact interval recovery hypothesis with the kernel used here. |
| [Finding](#finding) | [C904 v284 comparison](../../claims/Yin_C_G0904_v284.md#statement) | I checked the dependence of the alternative presentation size on a given joint height bound. |
| [Finding](#finding) | [C904 v280 dense lists](../../claims/Yin_C_G0904_v280.md#statement) | I checked (1) and (2) for the primitive reduced pair and small monomial heights. |
| [Finding](#finding) | [C904 v280 short lists](../../claims/Yin_C_G0904_v280.md#lift) | I checked how the short presentation retains control by differences of the original exponents. |
| [Finding](#finding) | [C147 v203 length estimate](../../claims/Yin_C_G0147_v203.md#estimate) | I checked the hypotheses of (1) as used in the short presentation input of v280. |
| [Finding](#finding) | [C904 v280 evaluation](../../claims/Yin_C_G0904_v280.md#comparison) | I checked the common scalar and the two evaluations in the convergence argument for bounded integral. |
| [Finding](#finding) | [C904 v276 conventions](../../claims/Yin_C_G0904_v276.md#statement) | I checked projective height and the separate support hypothesis of its moving list theorem. |
| [Finding](#finding) | [C904 v276 logarithmic tails](../../claims/Yin_C_G0904_v276.md#sublevel) | I checked integrability and tail control for a fixed specialization pattern. |
| [Finding](#finding) | [C904 v276 specialization](../../claims/Yin_C_G0904_v276.md#moving) | I checked convergence of the character averages after truncation for the fixed torus polynomial. |
| [Finding](#finding) | [C904 v276 torus threshold](../../claims/Yin_C_G0904_v276.md#threshold) | I checked (8), the extra variable and the reciprocal alternative for each pair separately. |
| [Finding](#finding) | [C1022 v9 charge](../../claims/Yin_C_G1022_v9.md#charge) | I checked the chart, weights, sign of each local term and conditional deduction of (3). |
| [Finding](#finding) | [C995 v3 simple primes](../../claims/Yin_C_G0995_v3.md#statement) | I checked all hypotheses of (A) for a single signed power and its uniform constants. |
| [Finding](#finding) | [C995 v3 local charge](../../claims/Yin_C_G0995_v3.md#local) | I checked the derivative and normalization shared with the critical presentation minimum. |
| [Finding](#finding) | [C995 v3 trace collisions](../../claims/Yin_C_G0995_v3.md#simple) | I checked the simple-prime contribution and the loss term in (A) with the polynomial discriminant. |
| [Finding](#finding) | [C1022 v10 critical points](../../claims/Yin_C_G1022_v10.md#statement) | I checked the field, gradient and common ideal conditions of (1) through (4). |
| [Finding](#finding) | [C1022 v10 ideals](../../claims/Yin_C_G1022_v10.md#local) | I checked the normalized ideal exponents and the identification with the charge. |
| [Finding](#finding) | [C1022 v10 minimum](../../claims/Yin_C_G1022_v10.md#minimum) | I checked the inclusion giving the lower bound and attainment over a finite extension. |
| [Finding](#finding) | [Den09 v1 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithms of §1, pp. 1–2. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient, multiplicities and zero roots. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, §1.2, (1.2), pp. 3–4, for nonzero constant terms and boundary zeros. |
| [Finding](#finding) | [BGH21 v5 normalization](../literature/BGH21/Yin_U001.md#normalization) | I checked §2, p. 4, for absolute height, integer prime orders and finite norm weights. |
| [Finding](#finding) | [Vou96 author edition v1](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2, p. 4, at statement scope for a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [Hun74 polynomial ideals](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | I checked III.3.9 and III.3.11, pp. 139–140, for Bézout coefficients over the rationals. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the attribution to III.6.11, pp. 162–163, and the separate argument prime by prime. |
| [Finding](#finding) | [Kni14 v3 minors](../literature/Kni14/readme.md#edition) | I checked (1) and Corollary 8, pp. 1 and 16, with conjugation for the Gram determinant. |
| [Finding](#finding) | [Smy71 reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the published theorem on p. 169 for the records and the nonreciprocal irreducible factors. |
| [Finding](#finding) | [Smy08 v2 discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the polynomial discriminant convention in §9 for the monic trace polynomial. |
| [Finding](#finding) | [Ope26w integral lifts](../literature/Ope26w/Yin_U001.md#first-order-ring) | I checked the conventions on pp. 1, 8 and 10 of the 14 December 2026 edition for the derivative modulo integral elements. |
| [Finding](#finding) | [Ope26w conditional premise](../literature/Ope26w/Yin_U001.md#unrestricted-weights-and-opening) | I checked the first inequality of Theorem 1.1, p. 1, for nonrational points as a hypothesis. |
| [Finding](#finding) | [Ope26w scope](../literature/Ope26w/Yin_U001.md#audit-scope) | I checked where the local inspection leaves the global comparison open. |
| [Finding](#finding) | [JT26b v1 local valuation](../literature/JT26b/Yin_U001.md#jt26b-u001) | I checked the differential convention in Lemmas 3.1 through 3.3, p. 7, behind the two charge inputs. |
| [Finding](#finding) | [JT26b v1 comparison](../literature/JT26b/Yin_U001.md#comparison) | I checked the local identification of the negative valuation part in Lemma 4.2, p. 9. |
| [Finding](#finding) | [JT26b v1 weights](../literature/JT26b/Yin_U001.md#global) | I checked the extension invariant weights of §3.2, p. 8, for the two charts. |
