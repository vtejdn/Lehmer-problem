---
author: Yin
---

# Independent review of mixed tensor powers in C928 v30

## Finding

I found the full argument of [C928 v30](../../claims/Yin_C_G0928_v30.md#statement) valid at its stated scope, including the two separate comparisons and their source interfaces.
I reviewed the working file for Sheng Yin at 2027-01-01T18:34 UTC under SHA-256 `7061724FCB99C3044B2140108A5DDEFB06FCE8A236B1154646EB6809BC971A05`.
I worked as a separate reviewing agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate, the cited mathematical arguments with assessment sections withheld and the relevant primary passages.
I then checked the relevant fixed input decisions and source inspections.
For C1036 v4, C1036 v6 and C928 v29 I compared the corresponding bindings in R3395 and R3397, R3402 and R3403, and R3163 and R3164 respectively, all at v1.
I checked the mathematical inputs used here directly.
This finding concerns the intermediate claim only and makes no Task assessment.

### Arithmetic inputs and the graph

Deninger's Haar probability convention and Hayman's centered formula give the stated total with natural logarithms.
After removing the monomial at zero to obtain $P_0$, I checked that the interior terms $\log(1/|x_i|)$ cancel the negative root logarithms in $\log|P_0(0)|$.
Boundary zeros have integrable logarithmic singularities and zero correction.
The leading coefficient and multiplicities remain, with no division by the degree.

In C1036 v4, a polynomial in the rectangle vanishing on the orbit first vanishes as a polynomial of degree below $m$ in the second coordinate at each fixed first root.
Its coefficient polynomials of degree below $d$ then vanish at all $d$ first roots.
Squarefree reduction preserves the two distinctness tests, so the inverse evaluation matrix is integral at every place above a selected prime.
In the single-prime construction the powered differences tend to zero on the graph and to one elsewhere, by residue Frobenius and the binomial valuation bound.
The complementary projector thus has rank $|J_p|$ over $\mathbb Z_p$ and gives index $p^{t|J_p|}$ by splitting image and kernel modulo $p^t$.
At $n\mid t$ the integer box has more points than this index.
The nonzero difference has no zero orbit value by rationality, transitivity and injectivity.

I checked why the same $s$ works for every subset.
The integral orbit product divided in absolute value by $p^{t|J_p|}$ is bounded above independently of $t$ by the fixed root and box bounds.
The normalized factors are also bounded away from zero since their product has modulus at least one.
There are finitely many surplus patterns because the prime support is bounded and the orders have denominators at most $n$ by the tying terms in the orbit polynomial.
Matching the coefficients modulo the squared determinant times the surplus integer leaves each quotient congruent to one at determinant primes even after division.
Products preserve this condition, so the equivariant tuples have integral interpolants by the cofactor bound.
Matching normalized values in a sufficiently fine complex grid simultaneously for all primes makes all the normalized products approach one.
The fixed inverse matrix transfers this to coefficient convergence.
Increasing the spacing of the starting multiples of $n$ gives arbitrarily large differences as the tolerance decreases.

In C1036 v6 the square evaluation matrix $V_0$ on the original rectangle has invertible ordinary transpose over $L$.
Each entry of $V_0^t V_{\mathcal S}$ is an algebraic integer fixed by conjugate permutation, including for negative exponents since the roots are units.
Rational elimination therefore gives an integer coefficient basis over $L$, also when the kernel is zero.
The rational orthogonal projection onto the row space preserves evaluation, and its trace $n$ gives a column of squared length at most $n/(UV)$.
Shifting by the inverse monomial gives value one, and any fixed power retains that value on suitable fixed support.
The torus comparison follows by bounding the $k$th root of the modulus of the perturbed power by the projected modulus plus the $k$th root of the uniform error, then using the quadratic mean.
Only the representatives, kernel and fixed rational choices enter the two tests.

### Prices and limiting exponents

Paper I, §2.1, pp. 13–14 gives precisely the operations needed on the fixed set of at least two sites.
Grouping includes the inserted unit legs, and the same positive width applies to all products and full sums there.
Invertible maps at each site implement the permutations and nonzero scalings.
Extraction of an entry and the reverse maps for simple tensors give price zero on nonzero simple tensors.
Folding the two blocks at every site sends the full sum to the ordinary sum because every mixed block is zero.
Thus $\phi$ is subadditive and the price of a sum of $l$ terms costs at most $w\log l$ above their maximum.
The entry expansion gives $0\le H\le w\log N$ on a nonzero array of $N$ entries.
These arguments use only the stated price axioms at fixed placement.

The nonzero polynomial has a nonzero evaluation on a sufficiently large nonzero rational grid.
Interpolation of its $k$th power and evaluation in the opposite direction each use at most $N_k=(kD+1)^q$ summands.
This proves (8) even with a supremum over points.
The bounded exponent box gives a cluster point of maximizing indices, and a diagonal choice with increasing powers proves closedness of $E$.
Failure of a uniform discount on a closed set disjoint from $E$ would give another such limit there by (8).

For sharpness I checked the passage from a subsequence to every large power.
Convolution, multiplicativity and the sum inequality give $U_{k+l}\le U_kU_l$ at fixed $t>0$.
The bound $e_i\le kD$ and (8) give a finite lower bound per copy, so division into fixed length blocks yields a limit for $w\log U_k/k$.
The sequence realizing $\alpha$ bounds that limit below by $C-t\alpha$.
The largest weighted term loses at most $w\log N_k/k$ per copy, forcing $e_i/k\le\alpha+o(1)/t$ and price per copy at least $C-tD-o(1)$.
Choosing $t$ before $k$ proves the assertion for every $a>\alpha$.
The boundary $a=\alpha$ is left unspecified.

Each orbit index occurs in $|G|j_p$ translates counted with multiplicity.
In every contributing term the block $T$ uses $kr_T-\sum_i e^b_{T,i}$ interpolation factors.
Collecting equal exponents preserves the resulting linear identities even when other coefficients cancel.
For each $x\in E$ the weighted sum of its excesses above the minima plus $\sum_T W_1(T)\sum_i x^b_{T,i}$ equals $B-\Lambda$.
All terms are nonnegative, giving (3) and forcing (4) at equality, also for unused primes and degree zero blocks.
If the weighted sum of the group minima is $B$, it equals the weighted sum of the group averages, so at each prime every coordinate minimum equals its group average.
Conjugation sends the indicator column at $\lambda$ to the one at $\sigma\lambda$, and left multiplication of the variable labels has the same effect on its monomial.
The rational kernel basis and map thus give the claimed permutation of coefficient arrays.
The stated additional price symmetry suffices to make the minima constant.

### Taylor recovery and the same powers

Under (4) every index outside the retained box is at distance at least $\eta$ from $\gamma$ after normalization.
The factor $Z^m$ divides the retained part, leaving degree at most $J$, and $m_i=0$ whenever $\gamma_i=0$.
In particular no kernel parameter is divided out.
On the line through the endpoints, division by $Z(t)^m$ introduces $\xi^{-m}$ times the reciprocal series and restoring the monomial at one introduces $\zeta^m$.
Summing through order $J$ therefore gives (9) exactly on the retained part.
This is a formal computation at zero even if a coordinate vanishes elsewhere on the line.
Each discarded coefficient contributes just one scalar multiple to $Q_k$, giving the uniform price bound with the polynomial factor $N_k$.

Every word has at most $J\le\theta k$ nonconstant factors for large $k$.
Weighting each such factor by $z=\sqrt\theta$ bounds the count by $z^{-J}(1+Dz)^k$.
If $Y(\xi)=0$, every word vanishes since $J<k$.
Otherwise their combined price per copy is at most $H(Y(\xi))+\theta M+w f(\theta)$.
A strict shortfall at $\xi$ would thus give a uniform shortfall at all $\zeta$ by fixing sufficiently small $\eta$ and using the separate positive discount of $Q_k$.
This proves price $C$ everywhere, including the case $C=0$.

Choosing the coordinates of the same entry $y\ne0$ in the $j'$ replaced positions defines one map on each grouped site.
After scaling by $y^{-j'}$ this leaves exactly $k-j'$ constant copies on the target.
Tensoring with the specified $Y_a$ and reordering adds at most $JM$ to the approximant price.
Subarray extraction is contractive in both entry norms, and grouped tensor products multiply them, so the error grows by at most $U_v^J$.
All the maps, scalar coefficients and $Q_k$ are defined over the stipulated $K$.

For $|m|_1>0$, weak compositions bound the order $a$ scalar by $\binom{|m|_1+a-1}{a}R_v^a$ even at finite places.
For $a\le J$ the binomial theorem gives the common bound $z^{-J}(1+z)^{Dk+J}R_v^J$, also valid for the constant series when $m=0$.
The partial sum costs at most another factor $J+1$.
Including $Q_k$ exactly leaves only the word errors.
Their excess per copy over the signed translation is bounded in the limit by
\[
 \eta\sum_{\gamma_i>0}\big|\log|\zeta_i/\xi_i|_v\big|
 +f(\theta)+\theta\log(U_vR_v)+\theta\log(1/z)+(D+\theta)\log(1+z).
\]
Here the first term accounts for the direction of rounding for either sign of the logarithm.
This tends to zero simultaneously on fixed finite $V$.
For each relaxation choose $\eta$ first with $\theta M+w f(\theta)<\delta$.
The upper limit of the price per copy is at most $\max\{C-\delta_\eta,C-\delta+\theta M+w f(\theta)\}$, leaving a common positive discount on a tail of the given powers.
Closure and interchange of the endpoints prove (5), allowing that discount to shrink with the relaxation.

### Specialization and local normalization

Rational coefficients give $g^{-1}\rho_{p,\lambda,s}=\rho_{p,g^{-1}\lambda,s}$, so applying $v_q$ gives (10).
The orbit product is Galois fixed and integral with absolute value $p^{s|J_p|}$.
For any integer relation in the kernel of $A_p$, averaging gives exponent sum zero since $j_p>0$.
The corresponding product of singleton values is a unit at every $v_{q,g}$ and tends to one at every embedding.
The norm of its difference from one is a rational integer tending to zero, forcing equality eventually.
A finite generating set makes this simultaneous.
The resulting homomorphism on the column lattice extends one coordinate at a time because a nonzero algebraic value has every required root and the relations of a new generator modulo the subgroup are cyclic.
This supplies one specialization for all subsets by multiplication and interpolation.

The monomial order at $v_{p,g}$ is at least $s e^u_{p,g}$ by its expression in the singleton values and integral kernel parameters, even for an extension with some negative individual parameter orders.
A common denominator $a_0^k$ clears the coefficient denominators locally by the inverse matrix calculation.
The ultrametric inequality consequently bounds the log norm of the sum with $e^u_{p,g}\ge ka$ by $k(v_p(a_0)-sa)\log p$.
The other sum retains a strict discount after the $w\log N_k$ allowance.

Passing to a subsequence of normalized occurrence counts gives $\gamma^u_{p,g}=\sum_{\lambda\in gJ_p}a_{p,\lambda}$ and $\sum_\lambda a_{p,\lambda}=R_p$ because all kernel frequencies vanish.
The shift therefore uses the logarithms of the realized singleton values independently of the chosen roots in the extension.
Rescaling each approximant by $c_s^{-k}$ gives the negative scalar term in (6).
At a place extending $v_{p,g}$ the shift is $s(j_pR_p-\gamma^u_{p,g})\log p$ since $|p|_v=p^{-1}$.

Each orbit index occurs $|G|/n$ times in the norm of a singleton value, giving absolute norm $p^{s j_p|G|}$.
At a prime of ramification index $e$ and residue degree $f$ the additive valuation is ideal order divided by $e$, and the local degree $ef$ leaves the multiplier $f/[L:\mathbb Q]$ on the negative ideal order times $\log p$.
The principal ideal norm gives the finite sum over that rational prime.
The infinite sum counts the two embeddings of each complex pair.
Relative degree sums at finite primes and extension counts at infinity preserve these weights in $K$.
Thus each rational place separately gives $\log|C_s(\{p\})|_{v_0}$ for the weighted singleton logarithm, proving the cancellation after summing with $R_p$.
The individual infinite errors are $o(1)$ uniformly because there are only finitely many original evaluations.
For constant minima the product over $\lambda$ counts each $u_{p,g}$ exactly $|J_p|$ times, giving pointwise cancellation even at infinity.
Here $s$ and the comparison field are fixed before the tensor powers grow.

### Fixed matrices and cancellation

I checked Xiao's arXiv v3, Definition 1.2, §2.1, Theorem 2.1 and Lemma 2.11.
I accept the two established statements for (11) at statement and applicability depth without auditing their original proofs.
The comparison with C345 v436 concerns the fixed forms argument.
From any fixed relation on an infinite subsequence one can select a minimal vanishing subsum and pass to a further subsequence with its index set fixed.
Dividing by the negative of one term gives $a$ nonzero coordinates summing to one with no vanishing proper subsum.
Enlarging $S$ once for the constants makes the outside sum zero for each coordinate separately, satisfying the lemma for $0<\delta<1/(a(a+1))$.
Finiteness contradicts the nonzero linear valuation slope of a quotient.
For $a=1$ the coordinate equals one directly.
Taking the relation with all coefficients one rules out infinitely many zero sums.

For $l\ge2$ the coordinate forms have total proximity $l h([x])$ by the product formula for units outside $S$ using Xiao's absolute values $|\cdot|_v^{n_v}$ in $L$.
A valuation excess at least $\epsilon s$ on a subsequence allows one fixed minimizing index.
Replacing its form at that place by the coordinate sum preserves independence and increases proximity by at least $\epsilon s n_v\log p$.
Since $h([x])=O(s)$, this dominates a fixed positive multiple of the height with unbounded slack for the additive constant.
Theorem 2.1 in dimension $l-1$ now forces a fixed relation on an infinite subsequence, proving (11).
A single summand needs no theorem.

The coordinates of $A_T-1$ in the rational basis are rational.
Since $n\mid s$, each $C_s(T)$ is an integer and the bounded rounding errors have bounded denominators, including at ties.
There are finitely many patterns, and on each infinite pattern (12) gives convergence to $A_T$ and a fixed polynomial expression over $L$ for each normalized minor by multihomogeneity.
Each normalized singleton has bounded archimedean contribution and finite height contribution at most $\log C_s(\{p\})$ by integrality of its numerator.
The reciprocal rational factors have height $W_s(T)$.
Thus the monomials have height $O(s)$ and are units outside a fixed set.

Averaging (13) for two identical arrays gives equal sums of the exponents $f_T$ over $T\ni p$ for every $p$.
Their rational scale factors cancel exactly in the quotient.
The quotient of the remaining products tends to one at all embeddings and has zero orders, so the same integer norm argument gives eventual equality.
Grouping these terms before absorbing the surviving fixed coefficients supplies precisely the distinct slopes required by (11).
The field here remains $L$ regardless of the roots chosen for the formal test.

For each nonempty group sum, rationality of the normalized minor forces its limiting minimum $h_p$ to be independent of $g$.
It is at most every surviving monomial's average at $p$, hence nonpositive.
Every minor separately satisfies the lower bound obtained from the minima in (7).
Subtracting $r\sum_p v_p(c_s)\log p=rsB$ and dividing by $s$ gives $\sum_p h_p\log p\ge0$, so all these minima vanish.
Each remaining array is then nonnegative with nonpositive averages, hence zero.
Its monomial is eventually one, and an empty sum is zero.
Convergence in (12) identifies the resulting constants with the minors of $M_*$ across the finitely many patterns.
The equality on the tail forces a nonzero limiting exterior array by the rank hypothesis, and larger minors vanish by continuity, giving rank exactly $r$.

### Absolute endpoints and limits of reliance

I checked the two-site calculation in C928 v29 separately, with $\rho=\log r-\delta/w$ for a price discount $\delta$.
Row and column operations and zero padding give restrictions in both directions between a rank $r$ matrix and the full diagonal of size $r$, hence price $w\log r$.
Integral invertible pivot operations at finite places and orthonormal changes from Axler's singular value decomposition at infinity preserve the entry norms and the increasing exterior bases' norms.
Consequently the top exterior norm is the product of the $r$ positive diagonal moduli, with no factorial.
At rank budget $\lfloor e^{k\rho}\rfloor$ with $0<\rho<\log r$, truncation below entropy $\rho-\varepsilon$ fits for large $k$ by the polynomial number of types and the multinomial estimate.
Approximating both factors over the original field at infinity preserves the rank bound because the factorization uses only the budget dimension.
For a type above $\rho$ of size $N$ and modulus $t$, the restricted approximant has kernel dimension at least $N-\lfloor e^{k\rho}\rfloor$.
This forces at least $t$ in maximum entry norm at a finite place and at least $(N-\lfloor e^{k\rho}\rfloor)t^2$ in squared Euclidean error at infinity.
Approaching the entropy boundary by mixing with the uniform distribution matches the truncation bound.
At budget one the positive entropy argument reaches the unrestricted maximum for $r>1$, and below one only zero is available.

As the discount decreases to zero the admissible entropy region shrinks to the uniform vector.
The closed absolute lower endpoint is therefore $\mathbf1_{v\mid\infty}\log(r)/2+\ell_v(\wedge^r M)/r$.
Strict approximations at the positive relative rates use one small discount on any fixed finite list.
Zero realizes the other endpoints, including rank one.
Thus (7) gives equal absolute endpoints after scaling, with the finite sign and factor $1/r$ as stated.

I found the source identifications sufficient for these uses.
I checked the listed primary passages for conventions, hypotheses and application, with the comparisons to the Newton cuts and the dyadic height theorem confined to their stated context.
I used no global tensor price inequality, construction of prices or formal verification.
The coefficient test leaves open other approximations after specialization, and the matrix implication keeps its field, prime set, polynomial map and rational choices fixed.
Neither comparison supplies a uniform conclusion for unrestricted integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C928 v30 statement](../../claims/Yin_C_G0928_v30.md#statement) | I checked the quantifiers, normalizations, independent hypotheses and conclusions (3) through (7). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0928_v30.md#origin) | I checked the two tests and the motivating comparison with the torus integral. |
| [Finding](#finding) | [Limiting exponents](../../claims/Yin_C_G0928_v30.md#coefficients) | I checked (8), compactness, uniform discount and sharpness on every large power. |
| [Finding](#finding) | [Graph counts](../../claims/Yin_C_G0928_v30.md#orders) | I checked conjugate multiplicities, multidegrees, equality and both symmetry conditions. |
| [Finding](#finding) | [Taylor recovery](../../claims/Yin_C_G0928_v30.md#taylor) | I checked the box, formal division, remainder, word count and attainment of the supremum. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0928_v30.md#transfer) | I checked the contractions, word prices, scalar bounds, common powers and closure in (5). |
| [Finding](#finding) | [Singleton values](../../claims/Yin_C_G0928_v30.md#values) | I checked (10), simultaneous lattice relations, extension, interpolation and the finite error bound. |
| [Finding](#finding) | [Placewise shifts](../../claims/Yin_C_G0928_v30.md#shifts) | I checked the occurrence counts, signs, field weights, mean and pointwise conclusions of (6). |
| [Finding](#finding) | [Unit sums](../../claims/Yin_C_G0928_v30.md#units) | I checked (11) including fixed relations, moving values, independence of forms and the height excess. |
| [Finding](#finding) | [Maximal minors](../../claims/Yin_C_G0928_v30.md#minors) | I checked (12), (13), grouping, cancellation, rationality, eventual equality and rank in (7). |
| [Finding](#finding) | [Absolute endpoints](../../claims/Yin_C_G0928_v30.md#bounds) | I checked the matrix interpretation, comparison sources and scope limits. |
| [Finding](#finding) | [C1036 v4](../../claims/Yin_C_G1036_v4.md#statement) | I checked (2) for common arbitrarily large multiples of the orbit size and multiplicative choices. |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G1036_v4.md#matrix) | I checked invertibility before and after reduction, descent and integrality. |
| [Finding](#finding) | [Prime projector](../../claims/Yin_C_G1036_v4.md#single) | I checked the index and box argument for the starting representatives. |
| [Finding](#finding) | [Surplus valuations](../../claims/Yin_C_G1036_v4.md#finite) | I checked matching and the bad determinant primes in the quotient. |
| [Finding](#finding) | [Common differences](../../claims/Yin_C_G1036_v4.md#infinite) | I checked simultaneous products and convergence in coefficient norm. |
| [Finding](#finding) | [C1036 v6](../../claims/Yin_C_G1036_v6.md#statement) | I checked the support and positive weight conditions used for the fixed examples. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G1036_v6.md#approximation) | I checked the integer matrix over the splitting field and exact preservation under rounding. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1036_v6.md#projection) | I checked rationality and evaluation one after the Laurent shift. |
| [Finding](#finding) | [Powers of the projection](../../claims/Yin_C_G1036_v6.md#powers) | I checked the fixed powers and logarithmic comparison used for context. |
| [Finding](#finding) | [C928 v29](../../claims/Yin_C_G0928_v29.md#statement) | I checked the matrix rates and conversion from positive relative rates to absolute errors. |
| [Finding](#finding) | [Norms and bases](../../claims/Yin_C_G0928_v29.md#norms) | I checked all place weights, extension, entry norms and the rank exterior norm. |
| [Finding](#finding) | [Rank budgets](../../claims/Yin_C_G0928_v29.md#rates) | I checked type truncation, density, kernel lower bounds and endpoint budgets. |
| [Finding](#finding) | [Common discount](../../claims/Yin_C_G0928_v29.md#limit) | I checked the uniform type limit, simultaneous strict rates and rank one. |
| [Finding](#finding) | [C345 v436](../../claims/Yin_C_G0345_v436.md#small-coefficients) | I compared the fixed forms method and the different hypothesis on quotients in (11). |
| [Finding](#finding) | [C933 v4](../../claims/Yin_C_G0933_v4.md#weights) | I checked only the extension of ideal valuations and norm weights in the matrix input. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithmic integral. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient, multiplicities and roots at zero. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and the boundary correction. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked conjugacy and the fixed field used for rational products and coordinates. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked ideal orders, absolute values and the degree factors used in heights. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the degree sum at all primes over a base prime in Tag 09E8. |
| [Finding](#finding) | [Xia24 edition](../literature/Xia24/readme.md#edition) | I matched the cited statements to the retained arXiv v3. |
| [Finding](#finding) | [Xia24 conventions](../literature/Xia24/Yin_U001.md#almost) | I checked the normalized absolute values and the outside sum. |
| [Finding](#finding) | [Xia24 statements](../literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | I checked the dimension, fixed forms and individual unit conditions in (11). |
| [Finding](#finding) | [Paper I conventions](../literature/Ope26af/Yin_U001.md#ope26af-u001) | I compared the price operations and the separate height implication. |
| [Finding](#finding) | [Paper I limits](../literature/Ope26af/Yin_U001.md#limits) | I checked the boundaries on existence and the local laws. |
| [Finding](#finding) | [Newton cuts](../literature/Ope26v/Yin_U001.md#newton-cuts) | I compared the motivation for the coefficient cuts. |
| [Finding](#finding) | [Newton cut inspection](../literature/Ope26v/Yin_U001.md#audit-scope) | I checked the limits of the recorded comparison. |
| [Finding](#finding) | [Paper I, §2.1](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) | I verified the operations on placed tensors, rank and ordinary sum bound on pages 13–14. |
| [Finding](#finding) | [Xiao, Definition 1.2](../../literature/pdf/Xia24--arxiv-v3.pdf#page=1) | I checked the condition on a single almost unit. |
| [Finding](#finding) | [Xiao, §2.1](../../literature/pdf/Xia24--arxiv-v3.pdf#page=7) | I checked the place exponents and projective height. |
| [Finding](#finding) | [Xiao, Theorem 2.1](../../literature/pdf/Xia24--arxiv-v3.pdf#page=8) | I checked the fixed basis inequality including its bounded additive term. |
| [Finding](#finding) | [Xiao, Lemma 2.11](../../literature/pdf/Xia24--arxiv-v3.pdf#page=11) | I checked the coordinate count, numerical range and subsum restriction. |
| [Finding](#finding) | [Axler, 7.70](../../literature/pdf/Axl24--fourth.pdf#page=287) | I checked the two orthonormal lists for a rectangular real or complex map. |
| [Finding](#finding) | [Sutherland, Lecture 6](../../literature/pdf/Sut21c.pdf#page=4) | I checked principal and prime ideal norms and multiplicativity on pages 4–5. |
| [Finding](#finding) | [BGH21, §2](../../literature/pdf/BGH21.pdf#page=4) | I checked the local degree convention in the original height formula. |
| [Finding](#finding) | [Milne, Theorem 3.10](../../literature/pdf/Mil22.pdf#page=54) | I checked the fixed field conclusion on printed pages 44–45. |
| [Finding](#finding) | [Deninger, §1](../../literature/pdf/Den09.pdf#page=1) | I checked the definition in the retained preprint. |
| [Finding](#finding) | [Hayman, (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked the boundary argument and the centered signs on printed pages 3–4. |
| [Finding](#finding) | [Ope26v, Proposition 2.5](../../literature/pdf/Ope26v.pdf#page=15) | I checked the comparison with the weighted maximum over coefficients. |
| [Finding](#finding) | [Ope26v, Theorem 2.11](../../literature/pdf/Ope26v.pdf#page=19) | I checked the role of the Newton cuts in the cited motivation. |
