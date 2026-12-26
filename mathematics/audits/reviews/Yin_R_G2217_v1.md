---
author: Yin
---

# Independent review of rational interpolation of products of conjugate units

## Finding

At 2026-12-26T19:23 UTC I found **no mathematical gap** in the two bounds of [C904 v281](../../claims/Yin_C_G0904_v281.md#statement) or their height applications under the stated hypotheses.
The example at lines 382–384 illustrates the general finite inequality outside the asymptotic range (15).
I give the precise distinction below.
The result restricts representations of a specified product of conjugates and gives no existence assertion for such representations on shrinking records.
This is an intermediate proof review with no Task verdict.

I reviewed the entire 420-line, 27,046-byte working candidate for Sheng Yin, SHA-256 `369232DF70B04BF4726541128A1C429B70111C1A8F355CAF4A9F398AB5103403`.
I was the Codex reviewer in an isolated context with no role in developing or repairing the proof.
I received the fixed input, scope, review questions, startup facts and original objective.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs with assessment histories withheld.
Only then did I check selected input decision metadata, source inspection evidence and earlier findings at the interfaces below.
I received no proof-development discussion or author defense.

### Supported actions and the relative evaluation matrix

A torsion quotient of distinct conjugates would identify two images of a positive power, contrary to its degree.
A torsion product likewise forces the two conjugates to be inverses, by comparing one with the inverse of the other.
Thus compression changes neither degree nor measure and the applicable bound in C345 v270 and v274 is the fixed \(M_0\).
The partition, the individual alternating factors and the restriction on relations modulo torsion apply with \(d=2ub\) and \(b\ge9\).
In particular there is no nonzero relation modulo torsion on one representative from each of three labels.
The argument uses the action on a single block with all other **labels** fixed, then accounts for possible inversions on the **roots**.

In the oriented case the supported lifts in C345 v274 preserve both canonical halves.
Reversing a representative changes its exponent's sign and leaves \(E,A,q\) unchanged.
In the other case a lift \(g\) in the splitting group has \(g^6=1\) since \(g^3\) is in the sign kernel.
Then \(g^4\) projects to the same cycle and has order three, so it fixes each root over every fixed label.
The product of its three transport signs is positive by cubing.
Flipping the negative targets on the left therefore requires zero or two flips in this block and removes precisely those signs.
All these actions extend to the common normal field \(\Omega\).
Their support and order on \(L\) suffice throughout.

For each \(K\)-embedding of \(K(t)\) the row determines the embedding, and an extension sends the chosen expression for \(y\) to one with exponents in \(E\).
Nonvanishing follows from (2) and is preserved on these rows.
The coordinate matrix of the box in a \(K\)-basis has a nonzero minor of full column size over \(K\), which survives scalar extension.
The square matrix of embeddings on the basis is invertible by changing to powers of an element separating the embeddings, available by avoiding finitely many proper subspaces over the infinite field \(K\).
The determinant in the power basis is a nonzero Vandermonde determinant.
Multiplying the coordinate matrix on the left by the embedding matrix proves injectivity for polynomials in the box over \(\Omega\) evaluated on **all** the rows.

### A multiplier for each lift and the two-row comparison

For a fixed extension \(\gamma\), every row avoiding the moved labels is fixed coordinatewise.
Thus the quotient of the two evaluations preceding (7) comes from the moved factors alone.
For a pure cycle the product of the three transport ratios is one, so two differences in \([-2A,2A]\) suffice, in addition to the count \(|E|^3\).
For a double flip there are at most \(|E|^2\) choices.
Both give the stated minimum \(q\), including \(q=1\) when \(A=0\).
For \(A=1\) even the coarser cubic count gives \(54a_i+6\).

Multiplication by the first product of (7) takes a polynomial of coordinate degrees at most \(2qa_i\) vanishing on the avoiding rows to one vanishing on every row in the box \(2qa_i+6\).
The product used for multiplication is nonzero, so injectivity forces the original polynomial to vanish identically.
Taking the constant polynomial one in this test rules out the absence of avoiding rows.
No density or compatibility of a chosen set of avoiding rows across lifts is needed.
Applying this to the product over \(\Lambda_\gamma\) gives one zero factor in a domain, and the multiplier in (8) is unique since \(R\ne0\).

A common nonconstant factor over \(\Omega\) would yield, on multiplying its images over \(\operatorname{Gal}(\Omega/K)\), a nonconstant divisor of both \(F^{[\Omega:K]}\) and \(G^{[\Omega:K]}\) with invariant quotients.
This contradicts coprimality over \(K\).
Reduced pairs in (8) therefore give separate proportionalities with scalar ratio \(\lambda_\gamma\).
Evaluating them at \(\gamma w\) proves both nonvanishing and (9) even if \(\gamma K\ne K\) and \(\gamma w\) is outside the row set.

When \(A=0\), (2) applied to \(F-G\) settles (3) even if \(B<3\).
Otherwise the first bound guarantees \(B\ge3\), as does the second for every \(A\).
For each \(p=p_i\), the nonzero polynomial in lines 183–186 has degree two in each variable and guarantees a row missing \(p\).
Fix one extension for this row and keep its signed exponents throughout the comparison.
At least \(b-2r=B\) positions in the block are unused by both tuples.
Each pure cycle on three unused positions fixes both tuples, so (9) cancels the same multiplier in \(\eta=y/y_s\).
The differences of the three cyclically permuted coefficients of \(\eta\) give a relation supported on that triple and hence vanish.
This forces a common \(D\) on the unused positions even when there are exactly three.

For \((p\,j\,l)\) with \(j,l\) unused, only the \(i\)-th coordinate of \(t\) changes and \(s\) stays fixed.
The quotient \(\gamma\eta/\eta\) is \((\alpha_j/\alpha_p)^{d_p-D}\), since both new positions had coefficient \(D\).
Replacing the representative ratio by \(z/x_i\) gives \(k_i=\epsilon_i(d_p-D)\) and \(|k_i|\le4A\).
Thus the same integer works on all of \(T_i\), with no choice of a common row for different \(i\).

### Interpolation, separation and the two fields of definition

In (11) both specialized polynomials are nonzero at \(x_i\).
Clearing a power with negative exponent multiplies the numerator by \(Z^{|k_i|}\), and for positive exponent the denominator receives the power.
The degree bound is \(a_i+|k_i|\) in either case.
The \(B+1\) or more nonzero points under the magnitude hypothesis exceed this bound, so the reduced degree is \(|k_i|\le a_i\).

Under the second hypothesis each generator moves at most three points of \(T_i\) because the set uses one root per represented label.
On \(T_i\cap\gamma T_i\) the two rational functions agree with the same power since its exponent is an integer.
There are at least \(B-2>2a_i\) points, and the difference after cross multiplication has degree at most \(2a_i\), independently of \(|k_i|\).
Therefore \(\Gamma\) fixes \(W_i\).
Its orbit of \(x_i\) is the containing half in the oriented case and the entire block of roots in the other case, using a spare label for a double flip.
With a reduced monic denominator, invariance transports both regularity and the value identity to that orbit.

The full setwise stabilizer also fixes \(W_i\) by the same uniqueness test on \(D_i>2a_i\) points.
It contains the kernel of restriction to \(L\) and maps onto the corresponding stabilizer there, giving precisely the fixed field \(J_i\).
Transitivity gives \([J_i(x_i):J_i]=D_i\).
Counting zeros on this full set proves (5), including the possibility of equality in the degree bound.
A scalar monomial agreeing with the power at two distinct roots has the same exponent by the nontorsion quotient condition, then scalar one.

For the first bound the power functions and \(F,G\) are over \(K\), and (2) includes all degrees \(2a_j\).
For the second, dividing each of \(F,G\) by one of its own nonzero coefficients makes it invariant under every generator by the two separate proportionalities.
The normalized pair and the \(W_i\) are thus over \(H=\Omega^\Gamma\).
One cannot simply extend (2) to this field.
In \(\Gamma\) the subgroup fixing the preceding roots can still send \(x_j\) to each remaining label in its block by a pure cycle with a spare position.
There are at least \(b-r+1>2a_j\) choices counting the original label.
The orbit gives the relative degree over \(H(x_1,\ldots,x_{j-1})\), so grouping by the last variable and descending the tower proves the needed independence over \(H\).

The two columns for \(F_0Q_i\) and \(G_0P_i\) are proportional at \(t_{-i}\) by (11), with a nonzero proportionality constant.
Their minors have degree at most \(2a_j\) in each other variable and vanish identically by that independence.
This includes \(r=1\), where the minors are constants.
Over the fraction field of the other variables this gives proportionality of the nonzero columns.
Removing all the \(W_i\) leaves a function independent of each coordinate, hence a constant by specialization away from the finite list of denominator zero sets.

For the second bound one can also specialize the other variables in \(K\), since a nonzero polynomial over \(\Omega\) cannot vanish on an entire Cartesian power of an infinite subfield.
Avoid the zeros and poles of the other factors and retain a nonzero coefficient in each specialized polynomial.
Reduction gives a \(K\)-rational function proportional to \(W_i\).
Making numerator and denominator monic **separately** removes this proportionality and gives the same two polynomials over \(K\) and \(J_i\).
Only these monic parts are asserted to descend to \(K\cap J_i\).
The remaining scalar in (4) is \(y/\prod_i x_i^{k_i}\in L^\times\), and lies in \(K^\times\) in the power case.

### Heights and the constant in (14)

Each conjugate has absolute logarithmic height \(\mu/d\).
Subadditivity and inversion for units give (12) with \(v=d/2\).
In (3) coprimality leaves the positive and negative exponent parts up to a common scalar, which cancels by the product formula.
The torus moduli and the finite coefficient minima then give exactly \(h(c)\).
The triangle inequality for \(y/\prod_i x_i^{k_i}\) gives (13) and also \(h(c)\le(A/2+4Ar/d)\mu\).
A rational unit here is a sign.
A bounded \(|E|\) alone allows a single exponent \(\lceil1/h(x)\rceil\) of output height at least one before imposing interpolation.

In (10) the height of \(\gamma\eta/\eta\) is at most \(2h(\eta)\le4h(y)\).
In the inversion case a double flip changes \(z\) to \(z^{-1}\) and fixes \(x_i\) by using a third label.
The two quotients of equal height multiply to \(x_i^{-2}\), giving \(h(z/x_i)\ge h(x)\).
In the oriented case the half product has degree at most \(2u<d\) and total measure at most \(2ub h(x)=\mu\).
Strict decrease excludes even equality at positive measure in smaller degree, so this unit is torsion.
Supported cycles fixing \(x_i\) are transitive on the other \(b-1\) roots of its half.
The product of their quotients by \(x_i\) equals the half product times \(x_i^{-b}\), whence \((b-1)h(z/x_i)\ge b h(x)\).
This proves (6) for the actual integers from (10) and gives uniform smallness of \(h(W_i(x_i))\) when \(h(y)\to0\).

When \(W_i\ne Z^{k_i}\) and \(K\cap J_i=\mathbb Q\), separate primitive integral representatives \(P,Q\) leave a scalar \(\lambda\in J_i^\times\).
Their quotient is outside all scalar Laurent monomials.
I checked the integral bound in C904 v276 independently of its sparse sequence hypotheses.
Jensen gives the joint integral as \(m(P+TQ)\).
If this pencil is reciprocal up to a unit, its two layers are exchanged and the integral equals \(m(P)\), with \(P\) necessarily nonreciprocal up to a unit.
In the other case the bound applies to the pencil.
Specialization separates the support and its pair sums eventually, hence would lift a reversal pairing with its sign.
Character convergence and the sublevel estimate give convergence of the log integrals after truncation and removal of the tails for each fixed polynomial.
A nonunit endpoint costs at least \(\log 2\) in one variable, and with unit endpoints a nonreciprocal irreducible factor gives at least \(\log\theta\) by Smy71.
This proves the same constant for every pair without a uniform support bound.

At each prime of \(J_i\) over \(p\), each primitive list has minimum order zero since it has a coefficient prime to \(p\).
Write \(s\) for the average archimedean log modulus of \(\lambda\).
The finite term for \((\lambda P,Q)\) is the normalized sum of negative parts of the orders weighted by log ideal norms, at least \(\max(0,-s)\) by the product formula.
Averaging the two pointwise lower bounds on the log maximum gives at worst the change \(\min(s,0)\) at infinity.
Coprimality prevents simultaneous zeros.
Thus the joint height remains at least \(\log\theta\) even for a nonrational scalar.

Apply C904 v279 (4) over \(J_i\) with \(D_i=[J_i(x_i):J_i]\) and actual degree \(a'_i=\deg W_i\).
The two-point test excludes a constant \(W_i\) here, so \(1\le a'_i\le a_i\).
On any subsequence violating (14) by a fixed \(\delta>0\), \(a_i/D_i\to0\) since \(B'_i\ge\log(2D_i)\to\infty\).
Then \(\ell=\lfloor D_i/(4a_i)\rfloor\) gives \(2\ell a'_i\le D_i/2\) and the subtracted term is bounded above by
\[
 \frac{\log(2D_i)+2D_i h(x)}{2\ell}
    =(2+o(1))\frac{a_i B'_i}{D_i}.
\]
The resulting lower limit for \(h(W_i(x_i))\) is at least \(2\delta\), contradicting (6) since \(h(y)\to0\).
This verifies the factor \(1/4\) with no bound on \(A\) and with the index allowed to vary.

### Growing tuples and the finite example

The record reduction in C933 v35 uses minima over all degrees up to a bound.
The coefficient bounds at multiplicative measure at most two give attainment.
Failure of the unrestricted gap forces strict drops to zero, eventually at irreducible monic units by additivity and the endpoint bounds, and reciprocal by Smy71.
A drop of degree under a power \(x^n\) would give a norm of smaller degree with positive measure at most the record measure, since all extensions of an embedding of \(\mathbb Q(x^n)\) have equal modulus on \(x\).
This verifies the conditional sequence used here.

For active variables write \(S_a=\sum_i a_i\ge r\).
Condition (15) separates \(r\log(3b)\) from \(b/S_a\), so rounding their geometric mean works for \(\ell\).
With \(n_i=\lfloor b/2\rfloor\) we get \(n_i>\ell a_i\) and \(n_i+\ell a_i-1\le b-r\) eventually.
The tower over \(\mathbb Q\) suffices for these degrees.
For other \(K\) the required independence is over \(K\) itself.
The inclusive upper endpoint gives (16) exactly for box containment.
It suffices that \(qa=o(b)\) with these \(n_i\), or that \(\ell\ge q+3\) for any admissible \(n_i\), since \(n_i+\ell a_i-1\ge2\ell a_i\) and \(a_i\ge1\).

The example with \(a=\lfloor d/4\rfloor\) has \(n_1>a\), \(q=27\) eventually and a power basis through degree \(d-1\), while \(54a+6\ge d\).
It tests the finite box implication alone.
Indeed \(b\le d/2\) precludes (15) for this choice, and over \(\mathbb Q\) bounded \(q\) and (15) already give (2) by the tower.
As a separate boundary check, for a moved root of a pure three-cycle in \(L\) take \(K\) to be the fixed field of that cycle.
The relative degree is three.
For \(R=X\) and the one nonzero exponent \(1\), \(\ell=1,\ n_1=2\) give the independent powers \(1,x_1,x_1^2\), whereas \(q=25\) and (2) includes degree three.
This test has \(r=a=1\), compatible with (15) along any such growing sequence.
Neither example enters the proof of the asymptotic implications.

For a pair in C904 v279 (3) both cost coefficients are \(2N-M\) and the projective height is \(h(y)\).
Division by \(\ell M\) gives the displayed upper bound, since the two logarithmic costs sum to \(\tfrac12\log(2N)\).
Here \(1-M/N\le\ell S_a/\lfloor b/2\rfloor=o(1)\), \(S=O(r)\) and \(\log N\le r\log b\), so the additive cost tends to zero.
Under (2) and (15), \(r,a=o(b)\) and \(A=o(b)\) suffice for (3).
Equation (13) gives vanishing joint height when \(h(y)\to0\), with the weighted sum in (12) giving the stated sufficient condition.

For unrestricted \(A\) retain \(h(y)\to0\) on the shrinking records.
The quantity in (14) is uniformly \(O(a(\log(4b)+2\mu)/b)=o(1)\) since \(D_i\le d\).
Infinitely many failures of power identity at rational intersections would select a contradicting subsequence.
At nonrational intersections the same relative inequality gives vanishing joint height for any remaining \(W_i\ne Z^{k_i}\), by (6) and the same uniform error estimate with coefficient at least \(1/2\).
No positive lower bound there has been assumed.
If every factor is a power, reduced degrees and (10) recover both exponent bounds in (3).
For the weighted test, \(u\ll_{M_0}\log^{212}(3d)\) gives \(w=1+\lceil\sqrt u\rceil=o(b)\) and \(h(y)\le(w+1)\mu/d\to0\).
The exponents \(w,1,0\) give at most five signed values and \(q\le125\).
The union of at most \(r+2<b\) labels misses a position in every block, so a rational sign in the resulting relation forces equality of the signed exponents and then sign \(+1\).
For general \(K\) the scalar may contain a missing root, and (13) still bounds its height.

### Evidence and limits

I checked the selected proved inputs at the uses below.
The mathematical body of C904 v279 through its last prose newline matches the digest in R2213 and R2214.
In particular its embedding rank, finite coefficient minimum, complementary minors and two row costs apply to pairs over varying fields.
For C904 v276 the digest in R2209 and R2210 is recovered on excluding only the two attribution sentences at lines 337–338 from the comparison.
The local specialization proof supplies the limit, and R2214 addresses the earlier attribution question.
The present pre-assessment body of C904 v274 through the last prose newline has 35,751 bytes versus 35,696 in R2192.
R2203 also records this difference and identifies an added reference in the graph argument.
I checked the inverse-pair identification directly above and use no exchange limit or assumption of whole-file identity.

I found the recorded source evidence sufficient for the mathematical uses checked here.
I used the local edition and passage inspections, including the corrected centered modulus convention in Hay59, the adjoint in the Gram identity and the strict multiplicative threshold in Smy71.
I did not inspect private originals or re-audit external proofs.
I take the established block theorem at its fixed measure hypotheses and did not repeat the underlying classification.
The sparse substitution comparison supplies no premise.
The review covers the indicated project deductions and their interfaces, without a new full-chain review of the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and comparison](../../claims/Yin_C_G0904_v281.md#origin) | Role of the product restriction and comparison with sparse substitution. |
| [Finding](#finding) | [Two bounds](../../claims/Yin_C_G0904_v281.md#statement) | Exact box, fixed measure, both strict degree conditions and conclusions (3)–(6). |
| [Finding](#finding) | [Actions and embeddings](../../claims/Yin_C_G0904_v281.md#action) | Root support, extensions and rank over the common normal field. |
| [Finding](#finding) | [Multipliers](../../claims/Yin_C_G0904_v281.md#multipliers) | Counts for cycles and flips, full-row vanishing test and (8)–(9). |
| [Finding](#finding) | [Row comparison](../../claims/Yin_C_G0904_v281.md#comparison) | Avoidance for one label, equality on unused labels and the signed exponent in (10)–(11). |
| [Finding](#finding) | [Block interpolation](../../claims/Yin_C_G0904_v281.md#powers) | Both degree counts, transport of regularity, stabilizer field and orbit degree. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0904_v281.md#separation) | Normalized coefficients, tower independence, vanishing minors and monic descent. |
| [Finding](#finding) | [Unit heights](../../claims/Yin_C_G0904_v281.md#height) | Scalar cost, strict-record norm and both lower bounds for quotient heights. |
| [Finding](#finding) | [Relative threshold](../../claims/Yin_C_G0904_v281.md#threshold) | Primitive parts, scalar compensation and the constant in (14) for varying indices. |
| [Finding](#finding) | [Growing tuples](../../claims/Yin_C_G0904_v281.md#many) | Box containment, finite example scope, uniform errors, both regimes and the weighted test. |
| [Finding](#finding) | [C345 v264 Compression](../../claims/Yin_C_G0345_v264.md#labels) | Torsion classes and pair labels before applying the block theorem. |
| [Finding](#finding) | [C345 v270 Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | Uniform hypotheses, size bound and independence modulo torsion. |
| [Finding](#finding) | [C345 v270 Block kernel](../../claims/Yin_C_G0345_v270.md#partition) | Alternating action supported on one label block. |
| [Finding](#finding) | [C345 v270 Relations](../../claims/Yin_C_G0345_v270.md#rank) | Whole-block support for relations on representatives. |
| [Finding](#finding) | [C345 v274 Sign alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Even flips within one block or two canonical inverse selections. |
| [Finding](#finding) | [C345 v274 Supported cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Simultaneous pure action on both halves and support on roots. |
| [Finding](#finding) | [C345 v274 Half products](../../claims/Yin_C_G0345_v274.md#fields) | Degree and total measure bounds for the relative norm. |
| [Finding](#finding) | [C345 v277 Block fields](../../claims/Yin_C_G0345_v277.md#lattice) | Transitivity of the setwise stabilizer and the fixed-field interpretation. |
| [Finding](#finding) | [C345 v967 Weighted pair](../../claims/Yin_C_G0345_v967.md#weighted) | Allowed representatives and two unequal exponents on one block. |
| [Finding](#finding) | [C345 v967 Unit estimates](../../claims/Yin_C_G0345_v967.md#normalization) | Height under products, inversion and powers, and choice of the weight. |
| [Finding](#finding) | [C904 v271 Coefficient subfield](../../claims/Yin_C_G0904_v271.md#lines) | Earlier choice of a proper subfield for the comparison only. |
| [Finding](#finding) | [C904 v271 Sparse substitution](../../claims/Yin_C_G0904_v271.md#sparse) | Earlier term-count and height restrictions, comparison only. |
| [Finding](#finding) | [C904 v274 Inverse pairs](../../claims/Yin_C_G0904_v274.md#orbit) | Power stability and trivial compression, checked directly. |
| [Finding](#finding) | [C904 v275 Local degree](../../claims/Yin_C_G0904_v275.md#layers) | Equation (16) and the conversion from local valuations to ideal orders. |
| [Finding](#finding) | [C904 v276 Joint integral](../../claims/Yin_C_G0904_v276.md#statement) | Probability Haar convention and primitive Laurent lists. |
| [Finding](#finding) | [C904 v276 Embedding matrix](../../claims/Yin_C_G0904_v276.md#coefficients) | Separating element and Vandermonde change of basis. |
| [Finding](#finding) | [C904 v276 Logarithmic tails](../../claims/Yin_C_G0904_v276.md#sublevel) | Integrability and truncation for each fixed polynomial. |
| [Finding](#finding) | [C904 v276 Character argument](../../claims/Yin_C_G0904_v276.md#moving) | Convergence of truncated torus integrals and removal of the tails. |
| [Finding](#finding) | [C904 v276 Integral bound](../../claims/Yin_C_G0904_v276.md#threshold) | Pencil, reversal and nonreciprocal gap without a sparse sequence hypothesis. |
| [Finding](#finding) | [C904 v279 Finite inequalities](../../claims/Yin_C_G0904_v279.md#statement) | Joint height (1), box (2), pair specialization of (3) and relative inequality (4). |
| [Finding](#finding) | [C904 v279 Relative rows](../../claims/Yin_C_G0904_v279.md#linear) | All embeddings fixing the coefficient field and preservation of column rank. |
| [Finding](#finding) | [C904 v279 Exterior norms](../../claims/Yin_C_G0904_v279.md#volume) | Complementary minors, finite minima and the archimedean lower bound. |
| [Finding](#finding) | [C904 v279 Costs](../../claims/Yin_C_G0904_v279.md#rows) | Two coefficients in (3) at list length two. |
| [Finding](#finding) | [C904 v279 One variable](../../claims/Yin_C_G0904_v279.md#one) | Power basis, rounding and relative error with the actual reduced degree. |
| [Finding](#finding) | [C904 v279 Many conjugates](../../claims/Yin_C_G0904_v279.md#many) | Independence tower, side lengths, growth assumption and costs. |
| [Finding](#finding) | [C904 v279 Input selection](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | Selected status and the two cited findings only. |
| [Finding](#finding) | [C933 v35 Strict records](../../claims/Yin_C_G0933_v35.md#records) | Minimum through degree d, smaller-degree competitors and conditional power-stable sequence. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and total natural logarithmic measure, for scope only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive minimal polynomial, total measure, absolute height and the torsion case. |
| [Finding](#finding) | [Smy71 U001 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, pp. 169–175 and the limit of the coefficient-lemma qualification. |
| [Finding](#finding) | [Smy71 U001 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict bound on p. 169 for the record and nonreciprocal factor. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Prime ideal order and log norm weights, including ramification. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and boundary zeros in the integral estimates. |
| [Finding](#finding) | [Kni14](../literature/Kni14/readme.md#edition) | Cauchy–Binet with conjugation for the Gram identity in the finite inequality. |
| [Finding](#finding) | [R562 v264](Yin_R_G0562_v264.md#finding) | Class-product interpretation and labels only. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | Uniform partition, individual alternating factors and support modulo torsion at the established primitive-action inputs. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | Supported lifts, coherent orientations and the norm of the selected half. |
| [Finding](#finding) | [R562 v277](Yin_R_G0562_v277.md#finding) | Stabilizers and inverse or oriented blocks of roots. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Strict records and exclusion of degree loss under powers. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | Earlier sparse test over the specified subfield, comparison only. |
| [Finding](#finding) | [R2190 v1](Yin_R_G2190_v1.md#finding) | Admissible weighted pair and the unit height inequalities. |
| [Finding](#finding) | [R2192 v1](Yin_R_G2192_v1.md#finding) | Inverse-pair reasoning only, with the byte-scope qualification above. |
| [Finding](#finding) | [R2203 v1](Yin_R_G2203_v1.md#finding) | Local embedding count for valuation weights and the recorded difference in the scope of R2192. |
| [Finding](#finding) | [R2209 v1](Yin_R_G2209_v1.md#finding) | Vandermonde argument and integral bound on a primitive pair. |
| [Finding](#finding) | [R2210 v1](Yin_R_G2210_v1.md#finding) | Embedding rank, pencil argument and scope of the specialization attribution question. |
| [Finding](#finding) | [R2213 v1](Yin_R_G2213_v1.md#finding) | C904 v279 evaluation rank, finite height inequality and its one-variable and growing-tuple applications. |
| [Finding](#finding) | [R2214 v1](Yin_R_G2214_v1.md#finding) | C904 v279 pair costs, relative degree, growing tuple and specialization evidence. |
