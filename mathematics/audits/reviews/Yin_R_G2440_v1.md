---
author: Yin
---

# Independent review of the sum of edge contributions in C954 v4

<a id="finding"></a>
## Finding on the width bound and the first differing coefficient

At 2026-12-28T06:12 UTC I found no mathematical gap in the full argument of [C954 v4](../../claims/Yin_C_G0954_v4.md#statement) for Sheng Yin.
I checked the undecided text with SHA-256 `2C44871E18A25ABBDFA3234550F4060C94BCFE0521E7D70612ED91DB8481FD23`.
I was an isolated Codex reviewer with no role in developing the proof.
I formed and reported my first findings from that text and the necessary mathematical passages before consulting the input decisions, earlier findings or source records.
I received no development discussion or author defense.
The bound holds for every positive integral width in rank at least two under the stated irreducibility and lattice hypotheses.
The separate first-difference test needs neither irreducibility nor a full difference lattice once the difference exists.

### Height and translation average

The local weights in the height formula apply to a single polynomial independently of the list theorem.
Above each finite prime, the minimum valuation scales by the relative ramification index and the log norm by the residue degree.
Summing the products of these indices gives the extension degree, as does counting the repetitions of each complex embedding.
Reduction after local normalization proves multiplicativity in the Laurent domain.
The product formula applied to any vertex coefficient then gives nonnegativity by Jensen.
Homogeneity over the integers and the finite unit norms of the translating roots of unity give the stated signs of both arithmetic costs, even for fractional coefficients.

The Laurent change of variables carries a prime to a prime.
Widths add in products because the product of the two extremal forms in either direction is nonzero.
Thus no nonzero polynomial in \(X\) alone belongs to the prime of positive \(T\)-width, and contraction recovers that prime after localization.
The nonzero constant term allows passage from Laurent to ordinary irreducibility over \(K(X)\).
Association of translated primes would force the translating character to kill the full difference lattice.
This proves nonvanishing of every required cross-resultant and, by separability, of the discriminant, including the convention at \(W=1\).

Induction on the variables bounds the negative logarithmic integral by using an end coefficient and the bounded positive part.
The induction starts at a nonzero complex scalar, so it applies to the fibers and resultants here.
At \(n>0\) the slice coefficient is \(-\overline{p_n}/(2n)\), including boundary roots by radial convergence in \(L^1\).
Its \(X\)-frequencies satisfy \(u\cdot a=n\), also for nonprimitive \(u\).
It is bounded by \(W/(2n)\), so Parseval applies to the slice.
Averaging its translated correlations removes all frequencies outside \(q\mathbb Z^r\) and leaves the factor \(4n\) after the weight \(1/n\).
The damped series is dominated by \(W^2 L(\tau)\), and field embeddings permute the translation group.

The reflected pair estimate is pointwise before averaging and applies to these dependent fibers.
The \(W^2\) cross pairs cost \(W^2\tau/2\) in smoothing.
For the identity translation there are \(W(W-1)\) ordered distinct pairs, so every root normalization occurs \(2W-2\) times, matching the power of the leading coefficient in the discriminant.
The remaining \(W\) terms cost at most \(WL(\tau)\).
The finite corrections therefore give \(2Wh-C_B\) and \((2W-2)h-C_\Delta\) respectively before smoothing.
Enlarging the latter height contribution by \(2h\) proves (2).

### Lower bound on each line

Completing the primitive edge vector to a basis leaves an exposed coefficient in the other variables.
Conditional Jensen gives \(D_\sigma\ge0\).
After averaging over embeddings, the two endpoint product formulas bound the integral of the remainder by \(h\) and the sum of absolute root logarithms by \(2h\).
Summing over the \(q\) preimages multiplies the integral by \(q\) and gives \(\widehat{V^{[q]}}(k)=q\widehat V(qk)\).
The transformed polynomial has the same number \(g\) of roots with multiplicity even when powers coincide.

The minimization uses only the phases and nonnegative radial constraints, so it works separately at every embedding with \(M=8\).
The diagonal divergence excludes \(t_i=0\) and the linear penalty bounds the minimizing set.
The partial derivatives of the objective are \(8-f_i\) in the notation of C954 v1.
The diagonal gives \(gt_i\ge1/8\), and comparison with the nearest selected point bounds the density by \(32\).
Along dilation by factors from one to two the Poisson kernels retain at least half their values.
The free coordinates have weight at least \(S-Y_\sigma\), giving \(B\ge3S-4Y_\sigma\).
Increasing all \(t_i\) together gives the right derivative \(7g-(2/g)\sum_{k\ge1}|\sum_i z_i^k|^2\ge0\).
Hence the additional smoothing costs at most \(7g\delta/2\), while moving the reflected roots costs at most \(S/2\).

Subtracting the uniform mean charges the nonnegative remainder at most \(31qh\).
Substituting \(S\le(B+4Y_\sigma)/3\) leaves the coefficient \(-5/6\) of the mean energy.
Even for the general sublattice, the other terms are bounded by
\[
 (31+4/3)/1024+7/256<1/9\le\langle B\rangle/3 .
\]
This proves (4) throughout the required range, including the identity power map.
The two Fourier signs give the factor two in Cauchy–Schwarz, and the density contributes \(\langle B\rangle/g\) to the first squared norm.
The other squared norm is therefore at least \(g\langle B\rangle/16\ge g/48\).
Multiplication by \(4d/q\) gives (3) with the required exponential weight.

### Geometry, consequences and limits

For a triple with nonconstant first coordinate the collinearity determinant is a nonzero linear form in the second functional by affine independence.
Every face of dimension at least two and positive projected width contains such a triple.
The generic upper path thus lifts edge by edge, and its distinct slopes exclude parallel lifts.
Their horizontal increments sum to \(W\), while their positive frequency sets are disjoint.
This proves (6) without any face symmetry assumption.
Under \(qh\le1/1024\), the loss \(2Wh\) leaves more than \(W/(13q)\).
After rescaling, \(r\log q\le2\log x\) for \(x=q^{r-1}\).
The difference \(x/13-x/128-2\log x-1/128\) is positive and increasing from \(700\) onward, so the proposed ceiling forces the strict bound (1).

For an index \(N\) sublattice \(L\), the character group of \(\mathbb Z^r/L\) selects precisely \(L\) and has size \(N\).
On each line the first surviving positive multiple of \(v_i\) is \(q_i v_i\), where \(q_i\le N\) is its order in the quotient, giving \(g_i\delta\le1/128\).
This yields (7), with the sum restricted to eligible lines.
When \(h\to0\) and \(N/\log(2W)\to\infty\), all orders bounded by a fixed \(Q\) are eventually eligible.
Division by \(W\) bounds their relative width by \(12Q\) times a quantity tending to zero since \(\log(128WN)/N\to0\).

In the example, the \(2k+1\) nonparallel segments give \(4k+2\) vertices and binomial edges.
The extreme sums at both central abscissae put every change strictly inside, and the surviving \(X^kY\) together with the horizontal difference gives the full lattice.
Reflection negates both the product and the added pair.
After shifting \(X\), the leading coefficient is a unit, the reduction at \(Y=1\) is \(-Z^{2k+1}\) and the constant \(Y-Y^{-1}\) has a simple zero at one.
Thus Eisenstein applies in the Laurent coefficient domain.
Pairing opposite indices gives both width estimates, and no line contains three vertices.
For the horizontal width all orders are one, so (7) excludes \(m(H_k)\le1/1024\) eventually.
The same inference for modified interiors concerns absolute height in general and gives the stated measure bound for integral coefficients with the fixed unit vertices.

Restriction to the difference lattice preserves Haar probability since every nontrivial character pulls back to a nontrivial character.
The injection preserves nonunits in any proposed factorization.
For rational irreducibles, normalization removes Laurent units and makes Galois action permute the factors exactly.
An orbit product descends to a rational divisor, forcing a single orbit with multiplicity one.
Equal supports, additivity of widths and heights, and primitivity give \(W_u(F)/s\) and \(m(F)/s\) on every factor.
The ceiling in (1) gives the claimed rank-two growth and the uniform gap in the indicated growing-rank regime.
Rank one loses the power saving, and finite transfer requires separation for the actual support and an error below the available bound.

### The first differing coefficient

For integral \(F\) with \(0<\mu<\log 2\), exposing a vertex forces its coefficient to be a unit.
Conditioning on a chosen edge character kills all other centered terms by joint Haar distribution for two nonparallel characters.
In every remaining primitive direction the annihilator admits an integral functional avoiding all edge ties.
It exposes a single vertex, so the conditional mean is again nonnegative.
Each mean has integral \(\mu\), proving (8).

Since \(u\) separates the vertices, the extreme terms are signed monomials.
Normalization therefore preserves integrality and makes the fiber measure \(D\) continuous and nonnegative.
Agreement below degree \(n\) cancels every lower-degree contribution to the logarithm difference at \(n\).
Equality in all degrees would make \(F\) associate to a product of at least two nonunits.
At a nonzero integer coefficient of the difference the corresponding frequency satisfies \(u\cdot a=n\).
Only interior roots contribute to the reflection error, and their negative log moduli sum to \(D(X)\) by Jensen at the unit constant.
Superadditivity of \(\sinh\) bounds this error by \(2\sinh(nD(X))/n\).
For the product, at most one edge line contains \(a\), and the corresponding edge polynomial has measure at most \(\mu\).
Combining both errors with twice (8) proves the lower inequality in (9).
The upper one uses \(\int D=\mu\le\max D\) and \(\sinh t\le te^t\) for nonnegative \(t\).
Concentration on shrinking arcs verifies the stated limitation of a first moment alone.

### Sources and scope

I checked the input assessments and their selected review scopes after the first findings.
I verified the needed local arguments directly, including the use of (3) in C345 v331 before its independent averaging and the use of the minimizer in C954 v1 without its resultant hypothesis.
The recorded source inspections support the normalizations, Jensen with boundary zeros and Eisenstein over a unique factorization domain.
The square Smith form suffices for the finite quotient, and the character argument above also handles embeddings of lattices of unequal ranks.
I found no unresolved source issue for these uses.
I checked the comparisons at their stated interfaces without re-auditing the original publications or the full proofs behind comparison theorems.
I did not inspect the working draft, verify the development history or assess completion of either Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0954_v4.md#origin) | Combining distinct lines and testing the first difference. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0954_v4.md#statement) | Height normalization, all fields, ranks, support conditions and widths in (1). |
| [Finding](#finding) | [Translation](../../claims/Yin_C_G0954_v4.md#translation) | Nonvanishing, finite costs, Fourier restriction and both pair counts in (2). |
| [Finding](#finding) | [Edge](../../claims/Yin_C_G0954_v4.md#edge) | Conditional means, powers, radii, smoothing and constants in (3)–(4). |
| [Finding](#finding) | [Sum](../../claims/Yin_C_G0954_v4.md#sum) | Projection, disjoint lines, (5)–(6) and strict contradiction. |
| [Finding](#finding) | [Sublattice](../../claims/Yin_C_G0954_v4.md#sublattice) | All finite indices at least two, varying orders, (7), limit and example. |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0954_v4.md#lattice) | Intrinsic widths, geometric descent, rank dependence and transfer limits. |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G0954_v4.md#first-difference) | Separate hypotheses, (8)–(9), single-frequency error and moment limitation. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0904_v279.md#statement) | Local weights in (1) only. |
| [Finding](#finding) | [Local degrees](../../claims/Yin_C_G0904_v275.md#layers) | Embedding counts and valuation scales in (16). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0345_v331.md#energy) | Reflected distances and pointwise (3) for coprime fibers. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_G0345_v331.md#logarithms) | Boundary convergence, sign and Fourier factors. |
| [Finding](#finding) | [Integrability](../../claims/Yin_C_G0345_v156.md#grid) | Iterated Jensen with a complex scalar at the last step. |
| [Finding](#finding) | [Exposure](../../claims/Yin_C_G0954_v1.md#width) | Primitive coordinates and the conditional lower bound alone. |
| [Finding](#finding) | [Comparison setup](../../claims/Yin_C_G0954_v1.md#comparison) | Radial constraints and the probability functional only. |
| [Finding](#finding) | [Radii](../../claims/Yin_C_G0954_v1.md#radii) | Free and constrained coordinates, density and dilation at \(M=8\). |
| [Finding](#finding) | [Averages](../../claims/Yin_C_G0954_v1.md#averages) | (10)–(11) with the extra Poisson factor. |
| [Finding](#finding) | [Poisson formula](../../claims/Yin_C_G0954_v1.md#smoothing) | Radial limit for unit roots. |
| [Finding](#finding) | [Zonotope](../../claims/Yin_C_G0901_v78.md#zonotope) | Comparison with the symmetric-face hypothesis only. |
| [Finding](#finding) | [Partial degree](../../claims/Yin_C_G0345_v156.md#statement) | Comparison with the integral partial-degree alternative. |
| [Finding](#finding) | [Projected terms](../../claims/Yin_C_G0345_v338.md#statement) | Comparison with the gap above the common factor for bounded projected support. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0954_v1.md#transfer) | Separation and error for the whole specialization. |
| [Finding](#finding) | [Finite approximation](../../claims/Yin_C_G0901_v61.md#transfer) | Dependence of separation on support and error. |
| [Finding](#finding) | [BGMP24](../literature/BGMP24/Yin_U001.md#bgmp24-u001) | Proposition 4.10 in the transfer comparison only. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Finite prime orders and ideal norms. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Logarithmic measure and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, including boundary zeros. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#eisenstein) | Theorem III.6.15 for the prime at \(Y=1\). |
| [Finding](#finding) | [Sta16b](../literature/Sta16b/readme.md#smith) | Square integer matrices for finite index. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the question only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Distinction from an unrestricted univariate gap. |
