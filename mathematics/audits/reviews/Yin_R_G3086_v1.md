---
author: Yin
---

# Independent review of the lower bound for equations of two modular units

## Finding

I find the proof of [C1013 v6](../../claims/Yin_C_G1013_v6.md#statement) mathematically sound for the full integral Laurent equation, including arbitrary nonzero complex rescalings in the two independent cases.
I found one incorrect theorem number in the source attribution for conjugation.
The required theorem is verified in the same cited source and the mathematical input is resolved.

**Source correction.**
At line 116 of the [disk argument](../../claims/Yin_C_G1013_v6.md#disk), the citation for existence of a complex root should read Sha23, Theorem 6.33, p. 54.
I checked the printed statements in the 14 May 2023 notes against the [linked polynomial entry](../literature/Sha23/readme.md#polynomials).
Corollary 7.52 on p. 88 states the maximum modulus principle.
The transported minimal polynomial is nonconstant over a subfield of \(\mathbb C\), so Theorem 6.33 applies directly.
Corollary 6.34 on p. 54 also gives the factorization used to take the product of the conjugates.
The citation in the reviewed file remains unchanged.

**Scope and independence.**
At 2026-12-31T09:23 UTC a separate Codex agent for Sheng Yin performed this initial independent review in a fresh context, with no role in the development of the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1013_v6.md` at SHA-256 `EF1ECCE5E59AF8EB4D00C376114FB00D6806F2A196235D77F145A92E93B86348`.
The delegation identified the fixed versions and reported adoption metadata for earlier inputs.
I formed my initial findings from the candidate and the needed mathematical bodies of v1 through v5 with the assessment histories excluded.
I then checked the relevant input selections, source records and printed passages.
I used no development dialogue, author defense or earlier review verdict to establish a step.
This finding concerns an intermediate result and makes no Task assessment.

### Orders and algebraic constants

The two exponent rows for \(Z,W\) have determinant \(-(Ar+Bu_0)/d_0=-1\), also when one order is zero or an order is negative.
The inverse matrix gives a Laurent ring automorphism and a torus automorphism preserving probability Haar measure.
Clearing a monomial leaves that integral unchanged.
The limit \(W\to0\) with \(Z\to Z_0\ne0\) gives \(a_0(Z_0)=0\).
Reversing in \(W\) keeps the integral and gives \(m(P)\ge m(a_0)\), with equality for \(b=0\).
After removing initial powers of \(Z\), the two orientations of \(a_0\) retain their respective leading coefficient costs and include the roots \(Z_0\) and \(Z_0^{-1}\).
This bounds \(|\log|Z_0||\) by \(m(a_0)\) and forces the extreme coefficients to be signs below \(\log 2\).

The primitive integer vectors perpendicular to two independent order rows are themselves independent.
After removing the root of unity factors, the adjugate gives powers of \(C,D\) with exponent the nonzero determinant.
Inversion handles a negative determinant and composition of monic equations with a positive power handles extraction.
The list of products used for closure need only span, since its column of values is a nonzero eigenvector for the matrix of the multiplication identities.
These steps impose algebraicity only after testing the equation.

### Conjugation and the disk

Gauss's lemma over \(\mathbb Z\) makes the monic minimal polynomials of \(\xi\) and \(\xi^{-1}\) integral.
Each is the monic normalization of the reversal of the other, so their constant terms are integers with product one.
The product of conjugate moduli gives an embedding with \(|\xi|\le1\).
Extending that embedding by a root of the transported irreducible polynomial respects all relations between the two constants.
Each Laurent coefficient of the substituted equation is a finite expression over their field because \(P\) is finite and \(U,V\) have rational coefficients and zero constant terms.
Only the constants change under the embedding.
Convergence and continuation from the germ give the same equation throughout the punctured disk, and (3) applies to the new \(Z_0\).

For \(|s|<R'\) the strict comparison \(|s|<b'\exp(-M/A)\le |t\exp(U/A)|\) on \(|t|=b'<R\) holds for every sufficiently large \(b'<R\).
Rouché gives exactly one simple preimage, and the inverse is holomorphic with derivative one at zero.
It preserves the initial coefficient of \(J\).
Equality of first coordinates forces an \(A\)-th root rotation, and equality of second coordinates cancels \(\eta\).
Equality throughout the disk forces \(\omega^B=1\) at zero and the difference of the two values of \(H\) to be a constant in \(2\pi i A\mathbb Z\), hence zero.
The remaining rotations yield only countably many exceptional images, even for \(B=0\) or \(B<0\).
Thus the generic count satisfies \(h\le d_0\) without any global degree hypothesis.

On \(|Z|=1\) the inverse monomial \(X=Z^{-u_0}W^{A/d_0}\) gives \(\log|W|=(d_0/A)\log|\xi|+d_0\log|s|\).
No bound on \(|\eta|\) is needed.
Nonconstancy of \(Z\) excludes \(b=0\) here.
Outside the indicated exceptional projections, critical values, center and zeros of \(a_0a_b\), each parameter root is simple and each distinct \(W\) costs at most \(h\) repetitions.
Since \(d_0\log(\rho/|s|)\le-\log|W|\), the reversed root sum with multiplicities gives exactly the upper bound in (6), including for reducible equations.

For \(\zeta\ne Z_0\), Jensen applies to \(Z-\zeta\) on a neighborhood of the smaller closed disk.
Boundary zeros contribute zero and have integrable logarithms.
The positive part of the logarithm on the two circles is bounded and its mean in \(\zeta\) dominates the mean of the negative part by the linear root formula.
Tonelli on the two parts therefore justifies averaging and gives the measurable counting function up to the excluded center.
Subtracting the center mean \(\delta^+=\max(\delta,0)\) and using the zero mean of \(\Re H\) gives
\[
  2d_0\int N_\rho\,d\lambda
     =\int |d_0\delta+\Re H(\rho z)|\,d\lambda(z)-d_0|\delta|.
\]
The positive frequency \(j\) of the shifted real part has coefficient \(c_j\rho^j/2\).
Consequently \(|c_j|\rho^j/4\le h(m(P)-m(a_0))+d_0|\delta|/2\le d_0m(P)\) by (3) and nonnegativity of both costs.
The numerical limit \(\rho\uparrow R'\) proves (4) without boundary regularity at \(R'\).

### The order matrix and the first coefficient

I checked Str23, pp. 96–97 and 102–104, including (1.2)–(1.4), Lemma 2.13 and (2.7).
The definition on p. 102 excludes \(\mathbb Z^2\) from \(\mathbb Q^2\), while the lemma heading prints \(\mathbb Q^2\setminus\mathbb Z\).
The row \((s/p,0)\) multiplied on the right by a determinant one matrix with first row \((a,p)\) has nonintegral first entry and integral second entry.
Sign and translation bring it to \((d(as)/p,0)\) with first entry strictly between zero and \(1/2\), within the expansion range in part (1).
Parts (2), (3), (5)–(7) leave only roots of unity, including the twelfth root from the transformation.
Each positive index coprime to \(p\) occurs once in the classes \(\pm as\) for its unique label.
This gives (7) for arbitrary integral powers of the individual functions.
The parameter \(T_0\) multiplies the orders by \(12p\), giving exactly the integral coefficients \(6d^2-6pd+p^2\).

Removing \(b(0)\) from \(1/(6p)\) and multiplying by \(p/4\) gives the constant eigenvalue \(-(p-1)/24\).
It is nonzero and the matrix is symmetric.
At every nonzero frequency the periodic second difference has coefficient \(-2/p^2\), giving the stated positive \(\widehat b(j)\).
The input extension doubles its squared norm, the unnormalized Fourier transform multiplies that norm squared by \(p\), and the output extension doubles its squared norm.
The two equal terms at \(\pm1\) therefore leave a lower multiplier of at least \((2/\pi^2-1/6)p^{3/2}/4\) on mean zero inputs.
This proves injectivity on the full space and supplies the large norm estimate exactly where needed.

I checked the uniformity of v4 (2) for arbitrary subsets of labels, moving lines and zero vectors.
In its counting proof the triangle and covering bounds give the product cost and the additive cost \(K^5D(t)D(u)\) by the minimizing subset estimate for three and two summands.
After the size reduction the smaller side is at most \(\sqrt p\) and \(Q\) increases by at most a factor two.
The kernel estimate confines the differences of pairs with at least \(\tau|B|\) common neighbors to \(O(p/(\tau^2|B|))\) possibilities.
The intermediate vertices give distinct representations, giving \(|X-X|\le Q^{O(1)}|X|\).
The first moment for the same kernel and the second moment over the field give a common spectrum of size at most \(Q^{O(1)}|X|\) and at least \(T|X|Q^{-O(1)}\) incidences.
Cauchy–Schwarz then supplies a fixed dilation meeting many others in large sets.
The collision argument gives all digits through \(\lfloor |E|^2/(3T)\rfloor\) because differences of distinct integers in \([1,T]\) remain nonzero modulo \(p\).
Both logarithmic divergences in v4 (4) survive the polynomial losses in \(Q\).
Thus the digit cost is \(|X|^{o(1)}\), contradicted by a missing ratio or by the field average when \(|X|^4+1\ge p\).

For each dyadic \(H\) the split into disjoint direction classes makes at least one group of size \(\ge m_{\ast}/3\) avoid the short interval.
The normalized interval difference kernel has total Fourier mass one, giving \(O(p^3/(m_{\ast}H^2))\) possible rows by the squared norm estimate.
With support at most \(m_{\ast}\), the small product count absorbs the squared logarithm near zero and the exponential tail, leaving the summable factor \((H/p)^c\).
This checks the absolute constant in the inequality used for selection.

When \(m_{\ast}\le n/2\), annihilating the largest nonzero class leaves support exactly \(m_{\ast}\) and removes at most half the squared norm in the projection onto constants.
Otherwise the row perpendicular to the sum gives mean zero and support at most \(n<2m_{\ast}\), also when the sum vanishes.
The rank condition keeps the combination nonzero.
A unimodular completion permutes the lines and preserves incidences.
Splitting only the scalar array leaves the original vectors, lines and first indices fixed, so the two applications of v4 (2) cost at most a factor two after squaring.
Comparing the sums of squares gives (10) on a row with nonzero first order, whose sign can be chosen positive.

For \(L=12p\), the logarithms converge normally on compact subdisks by geometric majorization.
All terms with \(l<j\) cancel at every multiple, and \(1\le j\le n<p\) leaves exactly the \(l=j,r=1\) contribution at degree \(Lj\).
Its value is \(Bx_{j/a}-Az_{j/a}\), and its absolute value is at least \(d_0\).
At \(R=\exp(-1/(Lj))\) the absolute double sum is \(Z_a(x)\).
The factor \(L\) cancels from \(LjM/A\), so the bound is at least \(\exp(-1-K)/4\) for an absolute constant \(K\) in (10) whenever \(m(P)<\log 2\).
This includes both endpoints \(j=1\) and \(j=n\), common factors of the two orders and arrays with unbounded coefficients.

### The two applications and source scope

In the model with upper right entry zero modulo \(p\) and point \(\tau/p\), Str23, Theorem 4.8 on p. 112 gives unique \(c\in\mathbb Q^\times\) and integral exponents with \(\sum_s x_s\in12\mathbb Z\) and \(\sum_s s^2x_s\in p\mathbb Z\), since \(p\) is odd.
The printed \(-i\) in the proof leaves the order unchanged and agrees in the product with the \(i\) of (1.4) because the sum is a multiple of twelve.
The theorem supplies the lists for rational units, and independence of the functions modulo constants forces independence of the lists.
Conversely a constant product has zero orders, so injectivity of \(A\) forces the zero list.
In rank one a primitive relation and its unimodular completion therefore give a rational constant \(a/b\) and a nonconstant second function.
The latter has infinite image, forcing every coefficient after clearing monomials to vanish at \(a/b\).
Gauss's lemma gives divisibility by the primitive \(bX-a\) over \(\mathbb Z\).
Irreducibility in the Laurent ring leaves a signed monomial factor, giving \(\log\max(|a|,|b|)\) and the stated dichotomy before complex rescaling.

For the direct derivative argument I checked the width \(p\) chart of v1 and its theta quotient against the marked lattice.
The common scaling of the derivatives cancels.
The elliptic quotient has the same triple pole and three simple nonzero two-torsion zeros as \(\wp'\), so its constant ratio to \(\wp'\) cancels as well.
Oddness gives the leading signs and the \(t\)-orders are \(S_a^{\ast}(x)\).
Changing a representative to \(ks\) sends \(H_s\) to \(-H_s^{-1}\) and negates its order column.
Thus the convention \(1\in T\) in v1 and v2 imposes no restriction here.
In v1 (8) the even, \(k\)-antisymmetric extension has norm \(2\|x\|_2\), the Fourier multiplier difference is at least \((4/\pi^2-1/4)p\), and the full left side has norm \(4\|Mx\|_2\).
This gives independent columns, with twice the squared order sum on \(G\) as on \(T\).

The two progressions in v2 give the analytic logarithm after removing the leading term by expanding each factor at zero.
At label \(s\) the denominator contributes \(4(Ex)_s\) and the numerator contributes \(-(Ex)_{s/2}\).
The resulting \(J\) is four times the identity minus a permutation, with norm bounds three and five, and \(E\) doubles the squared norm.
Thus v4 (10) applies to these independent transformed arrays, with its first row supported on exactly the required number of labels after applying \(JE\).
The first coefficient is \(A(JEz)_{j/a}-B(JEx)_{j/a}\), a nonzero multiple of \(d_0\).
The bound \(jZ_a(JEx)\ll A\) is on the required radius with \(L=1\).
The convergent products continue the germ identity to that disk without any requirement of disjoint chart images.

I accepted the cited external results at statement and applicability depth.
I checked the printed Gauss lemma in Hun74, pp. 162–163, the Haar convention and Laurent integrability in Den09, the centered formula (1.2) and boundary treatment in Hay59, pp. 3–4, the strict disk comparison in Sha23, p. 83, and both integration orders in Tao11, Theorem 1.7.15, pp. 200–201.
The two probability circles satisfy the latter theorem's \(\sigma\)-finiteness and product measurability assumptions for the nonnegative parts.
I used the linked Mil97 inspection for the standard surface and derivative facts.
I did not re-audit the full external proofs, including the generation theorem.
The argument establishes no lower bound for individual factors after specialization and no assertion about generation over arbitrary complex constants.

<a id="clarified-inputs"></a>
### Confirmation of the two clarifications

At 2026-12-31T09:27 UTC I independently checked the two specified changes to [C1013 v6](../../claims/Yin_C_G1013_v6.md#statement) at SHA-256 `4026FB189D7E34DE4E34CCD175894677DD677137909608AE6864F3F8B6F47554`.
Each replacement occurred once and reversing both in memory reproduced the original reviewed SHA-256 `EF1ECCE5E59AF8EB4D00C376114FB00D6806F2A196235D77F145A92E93B86348`.
The [disk argument](../../claims/Yin_C_G1013_v6.md#disk) now cites [Sha23, Theorem 6.33 and Corollary 6.34, p. 54](../literature/Sha23/readme.md#polynomials) for existence of a complex root and factorization with multiplicities.
This resolves the citation error recorded above.
The [row selection](../../claims/Yin_C_G1013_v6.md#selection) now restricts the leading constant assertion to the width \(p\) cusps in [equation (7)](../../claims/Yin_C_G1013_v6.md#matrix).
At those cusps the leading constants are products of the algebraic units \(C,D\) and roots of unity raised to integer powers, so the unimodular change preserves their unit property.
Only these cusps enter the order comparison and the selected disk.
I confirm the original [finding](#finding) for the clarified input at the same mathematical scope, with no further locator or correction needed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1013 v6 origin](../../claims/Yin_C_G1013_v6.md#origin) | I checked how the two earlier estimates enter the new argument. |
| [Finding](#finding) | [C1013 v6 statement](../../claims/Yin_C_G1013_v6.md#statement) | I checked the quantifiers, measure convention, unrestricted powers, rescalings and two applications. |
| [Finding](#finding) | [C1013 v6 orders](../../claims/Yin_C_G1013_v6.md#orders) | I checked the limiting root, both reversals and extraction of the two algebraic units. |
| [Finding](#finding) | [C1013 v6 disk](../../claims/Yin_C_G1013_v6.md#disk) | I checked conjugation, the inverse disk, repetitions, shifted Jensen average and the constant in (4). |
| [Finding](#finding) | [C1013 v6 matrix](../../claims/Yin_C_G1013_v6.md#matrix) | I checked the transformed rows, order denominators and the two invariant subspaces in (8). |
| [Finding](#finding) | [C1013 v6 selection](../../claims/Yin_C_G1013_v6.md#selection) | I checked both choices of primitive row and the split into two scalar supports. |
| [Finding](#finding) | [C1013 v6 comparison](../../claims/Yin_C_G1013_v6.md#comparison) | I checked the first surviving coefficient, divisibility and the uniform exponent at the chosen radius. |
| [Finding](#finding) | [C1013 v6 applications](../../claims/Yin_C_G1013_v6.md#applications) | I checked the rational model, the rank one equation and the direct derivative argument. |
| [Finding](#finding) | [C1013 v6 limits](../../claims/Yin_C_G1013_v6.md#limits) | I checked the scope for whole equations and the limits on generation and specialization. |
| [Finding](#finding) | [C1013 v5 statement](../../claims/Yin_C_G1013_v5.md#statement) | I checked the modulus one hypotheses that change in v6. |
| [Finding](#finding) | [C1013 v5 inverse](../../claims/Yin_C_G1013_v5.md#inverse) | I verified the simple inverse and preservation of the first coefficient on the smaller disk. |
| [Finding](#finding) | [C1013 v5 fibers](../../claims/Yin_C_G1013_v5.md#fibers) | I checked the rotations and the countable exceptional set after changing both constants. |
| [Finding](#finding) | [C1013 v5 roots](../../claims/Yin_C_G1013_v5.md#roots) | I checked the monomial bijection and the interior root identity with its extreme coefficient cost. |
| [Finding](#finding) | [C1013 v5 average](../../claims/Yin_C_G1013_v5.md#average) | I checked multiplicities, boundary zeros, integrability and the changed center mean. |
| [Finding](#finding) | [C1013 v5 coefficient](../../claims/Yin_C_G1013_v5.md#coefficient) | I checked the nonzero frequency and the numerical limit in the radius. |
| [Finding](#finding) | [C1013 v4 statement](../../claims/Yin_C_G1013_v4.md#statement) | I checked the hypotheses of (2) with arbitrary lines, a subset of rows and a separately supported scalar array. |
| [Finding](#finding) | [C1013 v4 sums](../../claims/Yin_C_G1013_v4.md#sums) | I checked the two dilation bounds and the fivefold sum and difference cost. |
| [Finding](#finding) | [C1013 v4 digits](../../claims/Yin_C_G1013_v4.md#digits) | I checked the collision interval, base expansion and both contradictions for the size of the difference set. |
| [Finding](#finding) | [C1013 v4 spectrum](../../claims/Yin_C_G1013_v4.md#spectrum) | I checked the size reduction and the moment bounds with a common frequency range. |
| [Finding](#finding) | [C1013 v4 neighbors](../../claims/Yin_C_G1013_v4.md#neighbors) | I checked the common neighbors and the intersection bound for dilations of the same subset. |
| [Finding](#finding) | [C1013 v4 waiting](../../claims/Yin_C_G1013_v4.md#waiting) | I checked the direction partition and interval avoidance with zero vectors allowed. |
| [Finding](#finding) | [C1013 v4 logs](../../claims/Yin_C_G1013_v4.md#logs) | I checked both progression tails and summability over dyadic indices for (2). |
| [Finding](#finding) | [C1013 v4 selection](../../claims/Yin_C_G1013_v4.md#selection) | I checked (10) for the signed order and the first determinant of the derivative arrays. |
| [Finding](#finding) | [C1013 v4 scope](../../claims/Yin_C_G1013_v4.md#scope) | I checked the radius to which the logarithmic majorant applies. |
| [Finding](#finding) | [C1013 v3 cylinders](../../claims/Yin_C_G1013_v3.md#cylinders) | I compared the unscaled order convention used by v4. |
| [Finding](#finding) | [C1013 v3 arrays](../../claims/Yin_C_G1013_v3.md#arrays) | I verified the definitions of E and J used by v4. |
| [Finding](#finding) | [C1013 v2 chart](../../claims/Yin_C_G1013_v2.md#chart) | I checked the polynomial reversal and angle normalization underlying v5. |
| [Finding](#finding) | [C1013 v2 products](../../claims/Yin_C_G1013_v2.md#products) | I checked the individual theta progressions used for integral powers of each ratio. |
| [Finding](#finding) | [C1013 v1 statement](../../claims/Yin_C_G1013_v1.md#statement) | I checked the marked derivative ratio and the domain of the order map. |
| [Finding](#finding) | [C1013 v1 charts](../../claims/Yin_C_G1013_v1.md#charts) | I checked the action on the marked point and the width p parameter. |
| [Finding](#finding) | [C1013 v1 products](../../claims/Yin_C_G1013_v1.md#products) | I checked the divisor comparison, leading signs and order at each selected cusp. |
| [Finding](#finding) | [C1013 v1 matrix](../../claims/Yin_C_G1013_v1.md#matrix) | I checked the singular value bound and its invariance under changing representatives. |
| [Finding](#finding) | [Str23 units](../literature/Str23/Yin_U001.md#units) | I verified (1.4) and the precise rational units, uniqueness and congruences in Theorem 4.8. |
| [Finding](#finding) | [Str23 expansion](../literature/Str23/Yin_U001.md#expansion) | I checked the row domain, normalization and multiplier in Lemma 2.13 and (2.7). |
| [Finding](#finding) | [Str23 scope](../literature/Str23/Yin_U001.md#scope) | I checked the sign issue and the accepted depth of the transformation and generation statements. |
| [Finding](#finding) | [Str23 marked](../literature/Str23/readme.md#marked) | I checked the subgroup and point in (1.2) and (1.3) used for the derivative charts. |
| [Finding](#finding) | [Den09 mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability Haar measure and integrability of the logarithm for nonzero Laurent polynomials. |
| [Finding](#finding) | [Den09 root formula scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient after removing monomials. |
| [Finding](#finding) | [Hay59 hay59 u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the center restriction, signs and boundary zeros in the electronic edition. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked primitive multiplication over the integers for both minimal polynomials and divisibility. |
| [Finding](#finding) | [Sha23 polynomials](../literature/Sha23/readme.md#polynomials) | I verified Theorem 6.33 and Corollary 6.34 and identified the erroneous reference to Corollary 7.52. |
| [Finding](#finding) | [Sha23 rouche disk](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict comparison with multiplicity used for the inverse in v5. |
| [Finding](#finding) | [Tao11 fubini](../literature/Tao11/Yin_U001.md#fubini) | I checked the nonnegative product theorem for the two parts of the logarithm. |
| [Finding](#finding) | [Mil97 cusps](../literature/Mil97/Yin_U001.md#cusps) | I checked the finite index and effective translation period used in the derivative chart. |
| [Finding](#finding) | [Mil97 derivative](../literature/Mil97/Yin_U001.md#derivative) | I checked the derivative scaling and divisor used in the theta quotient. |
| [Finding](#finding) | [Mil97 surface](../literature/Mil97/Yin_U001.md#surface) | I checked constancy of the holomorphic ratio on the compact torus. |
| [Finding](#finding) | [Tao08 triangle](../literature/Tao08/readme.md#triangle) | I matched the finite additive triangle inequality in the dilation proof. |
| [Finding](#finding) | [Tao08 covering](../literature/Tao08/readme.md#covering) | I checked the covering by translates of a difference set used in v4. |
| [Finding](#finding) | [Pet12 edition](../literature/Pet12/readme.md#edition) | I checked the minimizing subset hypothesis for the finite additive growth estimate in v4. |
