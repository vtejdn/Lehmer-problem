---
author: Yin
---

# Independent review of unrestricted approximation on a Fourier rectangle

## Finding

At 2027-01-01T04:53 UTC I found no mathematical gap in the full conditional statement and proof of [C931 v4](../../claims/Yin_C_G0931_v4.md#statement).
I reviewed the working file with SHA-256 `A938558AEDC6E6F0D9F78C19D0A3B5F22F1DC196030D8FEDAEC6DD6841318C9C`, including the weaker hypotheses for the unweighted phase at infinity, the finite-place input, sharpness and both grid applications.
Sheng Yin is the human author of this record.
I was the delegated agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical bodies of its inputs before checking decisions, source evidence or earlier findings.
I used no development dialogue or author defense.
I checked the required arguments of C931 v2 and v3 directly.
Neither working file contained a selected assessment at inspection.
The subsequent comparison with earlier reviews concerned only the normalization of absolute values.

### The two circuits and the price assumptions

Write $Q$ for the matrix with entries $\zeta^{-x\cdot y}$ on $G$.
For any nonzero difference of labels there is a coordinate on which the geometric character sum vanishes, also for composite $N$.
Thus $Q^*Q=qI$.
The unnormalized first circuit is $q^{ns/2}$ times the normalized one, including for every word with replacements because the $ns$ transforms are unchanged.
The exact inverse transpose acquires the reciprocal factor.
Using $Q$ and $Q^{-\mathsf T}$ therefore gives the same doubled array over $F$ even if $\sqrt q$ lies outside $F$.
In entry coordinates the output at $(i,j)$ is $\sum_{u,v}B_{iu}W_{uv}(B^{-1})_{vj}$.
The inverse transpose respects the order of composition, and negating one label at both ends implements each inverse diagonal phase.

Between the shear and its inverse, the first register at column one and the second at column $n$ travel on ordinary wires.
Each other register occurs in exactly one neighboring gate per layer.
All gates have the original orientation and all intervening contractions pair legs at coincident sites.
This gives (6) by translation, local maps, wire prices and additivity.
Moving a leg uses one further wire and contraction.
The sum rule gives $H(E)\le H(C)+w\log 2$ for the fixed four-site width $w$.
These operations and the assumed upper bound suffice for the geometric part at infinity.
The triangle construction in v2 supplies the upper bound under the full axioms.
The circuit uses the straight-wire rule even for movement, dispensing with convexity in positions and the matched-label copying inequality.

### Motion and exact extraction

Translating the exponent in (5) adds the linear coefficients $v_{i-1}+v_{i+1}+u_{i-1}-u_i$ and $v_{i+1}-v_i$ at an interior column.
Conjugation by $Q$ sends a translation to the negative character and a character to the positive translation.
The local shear takes translations and characters to translations and characters by its matrix and inverse transpose, respectively.
Conjugating such a product by any of the random maps multiplies it by a root of unity.
This proves (7) with the stated signs.
Substitution gives first components $Sf,S^{-1}f,f,0$ for the four families, using $(S-I)(S^{-1}-I)=2I-S-S^{-1}$ for $K$.
Its last component gains $(S^{-1}-I)f$ at each step.
The resulting shear on the two stationary families is invertible for every residue of $s$.
In the kernel of the combined label map the third component forces period one for $h$, so finite support gives $h=0$.
The first two components then force $g=-f$ and period two for $f$, giving $f=g=0$ and finally $t=0$.
This argument needs no cancellation by a nonunit.

The extreme centers are $s+2$ and $n-s-1$.
Before step $j+1$ for $0\le j<s$, the support lies between $s+1-j$ and $n-s+j$, so the finite endpoints cannot affect (8).
Each of the $(n-2s)/b$ retained blocks supplies $b-2$ centers.
The margins of one column and divisibility of $s$ by $b$ keep each final factor inside its assigned block.

In multiplying two basis matrices the scalar from changing their order can be nontrivial.
For example $Z(w)X(v')=\zeta^{w\cdot v'}X(v')Z(w)$.
Conjugation preserves the ordered product exactly.
Each factor carries its entire scalar into its own destination block, and grouping the output by block interchanges only factors of disjoint support.
Within a block the induced order retains every scalar, including those from $K$ and $V$.
Factors from distinct input blocks commute exactly even when their images share an output block, since conjugation preserves commutators.
Holding all other coordinates fixed turns any repeated block label into a collision of the full label map.
This proves orthogonality also for the output lists.

Each block product is unitary on a space of dimension $q^{2b}$, including the identity for an empty list.
Its squared entry norm is $q^{2b}$.
The input inclusions have norm $q^b$ per block and the divided output adjoints have norm $q^{-b}$ per block.
Their global factors cancel in the entry norm estimate.
The adjoints use only inversion of roots of unity and rational scaling.
The ideal restricted operator has coefficient one on each of $q^{4d}$ matches.
The stationary shear is already included in the output lists.
The block origins differ horizontally by $s$ on the two moving families and by zero on the others, with vertical separation $sL$ throughout.
Additivity gives $H(P)=2sd(L+D)\log q$.
Counting the matches gives $\ell_v(P)=h(P)=2d\log q$ at infinity, since every finite norm is one and the infinite weights sum to one.

### Error estimates and order of choices

In a kept word at least $m/2$ phases save $\delta k$ each.
The other phases incur bounded excess from (4).
Moving $8n$ legs by less than $b$ and summing at most $2^m$ tensors on the fixed sites gives (10).
For an omitted word let $A$ be the operator up to the next independent random pair.
Averaging characters removes off-diagonal entries of the conjugated Gram matrix, and uniform translations replace its diagonal by the mean.
Taking the trace against $AA^*$ therefore multiplies the conditional squared entry norm by $\|W\|_v^2/q^2$, even with other registers present.
Starting at $q^{2n}$, the multipliers are at most $4$ for $Z$ and $e^{-2ak}$ for $E$.
More than half the letters are errors.
The resulting second moment is at most $q^{2n}4^m e^{-akm}$.
For every realization the exact dual circuit has entry norm $q^n$ and the extraction is contractive.
Taking square roots and summing expectations gives (11) for a single common realization, without any independence between words or between the two circuits.
The strict count of errors even leaves a factor at most $e^{-ak/2}$ in this first moment bound, so the probability of exceeding (11) tends to zero.

With $s=b^2$ and $n=b^4$ the excess in the displayed quotient before (12) is $O_L((s/n+1/b+b/s)\log N)$.
At $k=1$ any strict deficit in $H(C_U)$ would save that deficit on all $2m$ exact phases and eventually violate the extracted wire price.
This lower bound uses no height implication.
Since $m/n$ diverges, both strict inequalities in (12) and the required geometric excess hold simultaneously for one fixed geometry.
Then (10) saves at least $\delta km/4$ on a tail, and (11) is at most $e^{-akm/4}$ even in absolute norm after absorbing $4^m$.
If $J_0=0$ the price saving is already impossible.

Fix one sufficiently large $k$ from the given set before varying $j$.
The sum rule gives $H(J_0)\le H(P)+O_{n,s,L}(1)$.
A kept word of length $j$ saves at least $j\delta km/8$ up to bounded cost per letter, including the sum over at most $2^j$ words.
Using $\|Y\|_v\le2\|P\|_v$ on the omitted words gives relative error at most $4^j e^{-akmj/8}$.
By (12) the fixed positive rate $akm/8-\log4$ multiplied by $n_v$ exceeds $2dk\log N=h(P)$ for this choice of $k$.
Only the one-place implication for a fixed permutation tensor with arbitrary $F$-approximants enters this contradiction.

### Finite places and the exact price input

For v2 (9), the exact opposite wires have normalized price four, so a maximizing supporting vector saturates all four unit bounds.
Separation lifts the external vector through the contraction because the sum of input prices dominates the output on every placement of the common internal sites.
The grouped three-leg rank bounds put the two internal vectors in the disk of radius $1/2$ about $p/2$.
Their midpoint $(p+r)/2$ is on its boundary, forcing equality.
Subtracting the copying costs with the two crossed unit directions gives $L+D$.
The exact doubled circuit above also recovers this lower bound directly.
Invertible input scalings preserve it for every allowed $M$.

In v3 (7) the prescribed degree forces $g=h+u'-u$ over the integers.
After this restriction the local weight sum in (8) becomes a sum of squares on matched inputs, giving exactly the moved label and free equal wire labels.
The group interpolation costs $\log q+O(\sqrt k)$ in log label size and the final Laurent coefficient uses $\exp(o(k))$ evaluations.
The two exact coefficient extractions impose indicator functions and each output determines at most one old entry.
Thus no interpolation denominator enters the final maximum norm estimate.
An unmatched group with $h=0,h'=1,g=u=u'=0$ can coexist with arbitrarily many matched groups with free wire labels, explaining the possible repetition of an error.

Integral pivot operations and their integral inverses give single-letter diagonal logarithms of mean $-\lambda_v$ for $U$ since $U^2$ is $N$ times a permutation.
The variance bound retains rank $q(1-o(1))$ in the output projection, with inverse transform cost at most $e^{k(\lambda_v+\epsilon)}$.
Reduction of the projection has the same rank, giving a unit minor.
The injection through that minor and the output selection recover $y$ on the first output and $x+y$ on the second.
The forward transform is integral and the exact subtraction with negation is a permutation on arbitrary entries.
The estimate thus holds on every auxiliary slice with exponent $a-\lambda_v-\epsilon>0$.

In the four-direction array the sum of the four indices decreases along every connection.
Each family gives $s^3$ straight wires of $s$ times its original displacement length.
Fourier changes on the external first wires alone turn the accumulated translations into removable crossing characters for the price.
The original permutation has height at most $2s^3\log q$ while the all-error contraction gains $\gamma k s^4$ in negative log norm by ultrametricity.
Choosing $s$ first and then fixing large $k$ gives the contradiction in v3 (4) by retaining words with at least half the letters equal to the approximation.
The two pairs of triangles cost $(4R+L-D+o(1))\log q$ to leading order since $A'-O=Dp/2$ and $B'-O=Dr/2$.
Subtracting from $(4R+2L)\log q$ after the limit in $k$ at fixed $R$, then sending $R$ to infinity, recovers $L+D$.
This checks v3 for unrestricted finite-place arrays without using its coloring hypothesis at infinity.

### Weights, totals and scope

The determinant contributes $B_v+C_v+\tfrac12\log|N|_v$ per letter.
At infinity, restriction on all four legs and division on the two inputs give relative error at most $\exp(k(A_v-a+2\epsilon))$.
The typical sets have density tending to one by finite variance.
For density at least one half, $\lceil\log_2 q\rceil+1$ random translates leave fewer than one uncovered point in expectation.
Refining both covers gives disjoint parts.
Bilinearity separates each translation correction into two characters and a constant.
Requiring both copies of each index in its assigned part restores every exact entry once and permits arbitrary errors inside the blocks.
The $O(k^2)$ terms lose only $O_L(\log(k+1))$ in price and a polynomial factor in norm.
At a finite place a violation of (2) would give an unweighted rate above $\lambda_v$ by the same restriction with the maximum norm, as in v3.

The squared-modulus arithmetic-geometric mean inequality at infinity and the two maximum norms at finite places give $A_v\ge0$, with finite support.
The factor $ef$ in local degree cancels the denominator $e$ in the normalized valuation and yields the ideal norm exponent.
Thus the product formula cancels the determinant contribution and the infinite places contribute the single half-logarithm in (3).
The sum counts each place once and the upper bounds allow separate power sets.

For $\lambda_v=0$ the exponential moment estimate in v2 bounds the fraction of exceptional rows or columns by an exponentially decreasing function of $k$, so each retained rectangle saves a positive multiple of $k$ by the triangle bound.
The omitted entries cost at most $e^{k(B_v+C_v+2\epsilon)}$ each with at most a factor $q$ at infinity.
For $\lambda_v>0$ the analogous diagonal truncation above the mean plus $\epsilon$ has rank at most $q e^{-\eta k}$ and reversing integral changes preserves the maximum error bound.
The rank saving at height zero absorbs $2L\log q$ at a sufficiently small fixed positive $L$.
A finite set allows a common height, positive discount and tail of powers for strict subthreshold rates.
This proves the stated supremum without claiming endpoint attainment.

For either sign the nonvanishing hypothesis provides invertible row weights and the column weights are roots of unity.
Degree below $N$ gives orthogonality of distinct coefficient powers on each conjugate grid.
Hence $\|M\|_v=N\|Q_0\|_2$ at infinity and integrality gives $\|M\|_v\le1$ at finite places.
This proves the coefficient bound in the splitting field.

### Source evidence and limits

The local account of Ope26af, Paper I of 30 December 2026, Theorem 2.2 on pages 14–15 gives the stated implication on taking a singleton set of places for an extension of an admissible price.
Multiplication by $\log 2$ converts the base-two prices of Ope26o to the units used here.
I found no missing source premise for the conditional deduction.
The review assumes the listed properties for a single price and leaves their simultaneous realization unproved.
GUWZ10, version 2, Definition II.6 on page 7 supplies the comparison with translation of observables only.
I used the cited local source records and did not re-audit the original papers.
The conclusion concerns the specified four-site tests over the given field.
Field descent changing the tensor, joint tests and the unrestricted gap for total logarithmic Mahler measure including the leading coefficient remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v4 context](../../claims/Yin_C_G0931_v4.md#origin) | I checked the repetition issue motivating the Euclidean argument. |
| [Finding](#finding) | [C931 v4 statement](../../claims/Yin_C_G0931_v4.md#statement) | I checked all quantifiers, the weaker unweighted assumptions, the rates and the supremum. |
| [Finding](#finding) | [Neighboring phases](../../claims/Yin_C_G0931_v4.md#circuit) | I checked the shear, end wires, inverse transpose, field scalars and costs (4)–(6). |
| [Finding](#finding) | [Four families](../../claims/Yin_C_G0931_v4.md#motion) | I verified (7)–(8), the phases and injectivity for every modulus. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0931_v4.md#boundary) | I checked support margins, exact ordered products, projection norms, wire lengths and (9). |
| [Finding](#finding) | [Errors](../../claims/Yin_C_G0931_v4.md#error) | I checked the common random choice and the word bounds (10)–(11). |
| [Finding](#finding) | [Fixed tensor](../../claims/Yin_C_G0931_v4.md#choice) | I checked the reverse price bound, (12), both truncations and the fixed input to the height test. |
| [Finding](#finding) | [Weighted conclusion](../../claims/Yin_C_G0931_v4.md#weights) | I checked the four-leg restriction, totals, supremum and both grid applications. |
| [Finding](#finding) | [C931 v2 conventions](../../claims/Yin_C_G0931_v2.md#statement) | I checked the field, entry norms, place weights and diagonal subclass. |
| [Finding](#finding) | [Price hypotheses](../../claims/Yin_C_G0931_v2.md#axioms) | I checked the rules used for movement, summation, triangles and the one-place implication. |
| [Finding](#finding) | [Crossing](../../claims/Yin_C_G0931_v2.md#grid) | I checked the opposite wires and the finite-place amplification used in v3. |
| [Finding](#finding) | [Inverse transform](../../claims/Yin_C_G0931_v2.md#inverse) | I checked the addition signs, one inverse, projection and unit minor in (6)–(7). |
| [Finding](#finding) | [Exact price](../../claims/Yin_C_G0931_v2.md#forces) | I checked the supporting vectors and (9) for the phase and its invertible weights. |
| [Finding](#finding) | [Weight removal](../../claims/Yin_C_G0931_v2.md#weights) | I checked (10), the translation cover, nonnegativity and summation over distinct places. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0931_v2.md#sharp) | I checked both constructions for strict rates with common powers and discount. |
| [Finding](#finding) | [Two grids](../../claims/Yin_C_G0931_v2.md#grids) | I checked the nonvanishing, degree, splitting field and coefficient norm in (12). |
| [Finding](#finding) | [C931 v3 statement](../../claims/Yin_C_G0931_v3.md#statement) | I checked (2) with the full finite-place quantifiers. |
| [Finding](#finding) | [Auxiliary wires](../../claims/Yin_C_G0931_v3.md#extra) | I checked the four-direction array, height and price lower bound (4). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0931_v3.md#transfer) | I checked (6)–(8) on matched and unmatched entries and the limit of the norm estimate. |
| [Finding](#finding) | [Positions](../../claims/Yin_C_G0931_v3.md#positions) | I checked the inverse on auxiliary slices and the two successive limits for (9)–(10). |
| [Finding](#finding) | [Finite weights](../../claims/Yin_C_G0931_v3.md#weights) | I checked the maximum norm and price after partitioning both pairs of legs. |
| [Finding](#finding) | [C931 v1 triangles](../../claims/Yin_C_G0931_v1.md#prices) | I compared the shared-label construction at the center. |
| [Finding](#finding) | [C931 v1 evaluation](../../claims/Yin_C_G0931_v1.md#argument) | I checked the unnormalized evaluation convention in (1). |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the scalar product formula with the local degree convention. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the embedding count and ideal norm identity in (16). |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I compared the scalar normalization underlying (1). |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the conversion from integer orders to normalized local valuations. |
| [Finding](#finding) | [Ope26o](../literature/Ope26o/Yin_U001.md#ope26o-u001) | I checked the logarithm convention and the exact character-table comparison in Section 2. |
| [Finding](#finding) | [Ope26af](../literature/Ope26af/readme.md#price) | I matched the singleton implication, field, norms and unbounded powers for a fixed tensor to the recorded Theorem 2.2. |
| [Finding](#finding) | [GUWZ10](../literature/GUWZ10/readme.md#motion) | I checked the scope of the glider attribution in Definition II.6. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the objective of the cited continuation as context only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the scope with the unrestricted polynomial question without assessing completion. |
| [Finding](#finding) | [Four-corner test](../../strategies/Yin_S_G0018.md#target-and-mechanism) | I identified the original placement and the distinction from a change of field. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I compared only the recorded scalar product formula check after my initial finding. |
| [Finding](#finding) | [R2203](Yin_R_G2203_v1.md#finding) | I compared only the local degree count in (16). |
| [Finding](#finding) | [R2213](Yin_R_G2213_v1.md#finding) | I compared only the scalar cancellation and fractional ideal normalization. |
| [Finding](#finding) | [R2214](Yin_R_G2214_v1.md#finding) | I compared only the ramification factor in the height convention. |
