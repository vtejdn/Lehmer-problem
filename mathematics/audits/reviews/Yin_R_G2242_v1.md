---
author: Yin
---

# Integral interpolation under reflection on the roots of a reciprocal polynomial

## Finding

At 2026-12-26T21:45 UTC I independently reviewed the entire [working candidate C904 v299](../../claims/Yin_C_G0904_v299.md#statement) for Sheng Yin.
The SHA-256 of the full file was `AFD7D3E3D9B41C69EE2EE7339B26FB51CCCA1721C6FEEBE1A836A3669DCD8469`.
I was a separate Codex reviewer in a fresh context and took no part in developing the statement or proof.
I formed my first findings from the candidate and the mathematical passages of its inputs before checking which reviews were selected for the fixed inputs and comparing the relevant findings and source evidence.
I used no development dialogue, author defense or prior verdict to derive the conclusions.

**I find the proposition, both converses, the unrestricted square-root lemma and the applications (13)–(16) valid at their stated scopes.**
I found no missing mathematical premise.
Under the hypotheses of (3), at every \(b\) with \(F(b)\ne0\) and \(F(b)F^*(b)\ne1\) one has \(h(F(b))\ge f(p)\) and \(h(F(b))>g(p)\).
For the classification I use \(p>0\), the totally real or CM field hypothesis, \(F\ne0\), (4), the height cutoff and the strict record condition.
The extension to other factors in the products section retains \(F\ne0\), as detailed below.
This is an intermediate proof review and makes no Task decision.

### Reflection and the two height bounds

I use the notation of v299, in particular \(y=F(b)\ne0\) and \(y'=F^*(b)\).
Monicity and the constant term give units, and a torsion root would force measure zero by irreducibility.
Thus all roots have height \(\mu/d\) with the absolute normalization, counting each complex pair twice.
Reciprocity makes substitution of \(x^{-1}\) well defined since \(P(x^{-1})=x^{-d}P(x)=0\).
It commutes with the coefficient involution, and reducing modulo the monic \(P\) allows equality to be tested at the \(d\) distinct roots even if \(P\) splits over \(E\).

For totally real \(E\) every image of a coefficient is real.
For CM \(E\), the restriction of \(\tau\) to the totally real base has exactly two extensions.
Both \(\tau j\) and \(\overline{\tau}\) differ from \(\tau\), so they coincide.
This justifies (7) for a single automorphism \(s\) acting on both \(b\) and the coefficients, with no assertion of disjointness.
In the Galois field \(L\) exactly the fraction \(p\) of automorphisms take \(b\) to neutral roots.
For any one of these, \(s(y')=\overline{s(y)}\) gives \(y'=s^{-1}cs(y)\).
In particular \(y\ne0\) implies \(y'\ne0\) and \(h(y')=h(y)\).
A torsion \(yy'\) then has a positive real image, necessarily one, and injectivity gives \(yy'=1\).
This also covers torsion \(y\).

In the remaining case let \(w\) be either square root of \(yy'\).
It is nontorsion and \(2h(w)=h(yy')\le 2h(y)\).
All extensions of each indicated \(s\) to \(L(w)\) take \(w\) to a real square root of \(|s(y)|^2\).
Every embedding of \(L\) has \([L(w):L]\) extensions, and every embedding of \(\mathbb Q(w)\) has \([L(w):\mathbb Q(w)]\) extensions.
Hence the fraction \(q\) of distinct real conjugates of \(w\) satisfies \(q\ge p\), including when taking the product or a square root changes degree.

I checked the Gar07 calculation using \(h=h(w)\).
Dividing \(|1-w^2|_v\) by \(\max(1,|w|_v^2)\) gives a weighted product \(e^{-2h}\), with factors at most one at finite places and at most two at the nonreal places.
At a real image \(u\) the factor is \(1-\exp(-2t_u)\) with \(t_u=\lvert\log|u|\rvert\).
The mean of \(t_u\) on this subset is at most \(2h/q\) by the height of \(w\) and its inverse.
Arithmetic and geometric means give
\[
 e^{-2h}\le 2^{1-q}(1-e^{-4h/q})^q,\qquad
 Y^2-2^{1-1/q}Y-1\ge0,\quad Y=e^{2h/q}.
\]
The positive root gives \(h\ge f(q)\).
This matches the proof on printed p. 388 and accounts for the extra logarithm on p. 385.

For the strict bound I checked C901 v65 with \(z=w^2\), \(H_z=2h\) and positive real fraction \(R_+\ge p\).
The auxiliary polynomial has degree \(B_N J\) for \(B_N=N(N-1)/2\) and \(J=(N+1)/3\).
The Vandermonde estimate \(N^{N/2}\) on the circle extends to the normalized polynomial by the maximum principle inside and reversal outside.
At finite places normalization by \(\max(1,|z|_v)^{B_NJ}\) leaves a bound of one.
At a positive real image \(v\), the normalized factors satisfy \(1-e^{-j|\log v|}\le\min(1,j|\log v|)\).
The weights \((N-j)/B_N\) average \(j\) to \(J\), and the mean of \(|\log v|\) over the positive images is at most \(2H_z/R_+\).
Applying concavity of \(\log\min(1,t)\) in both averages and using the product formula gives
\[
 R_+\log^+\!\left(\frac{R_+}{2JH_z}\right)
 \le (1-R_+)\frac{\log N}{N-1}+JH_z .
\]
Nontorsion ensures a nonzero product.
For \(L_0=\log(8/p)\) and \(N=\lceil16L_0/p\rceil\) one has \(N-1\ge15L_0/p\), \(J\le6L_0/p\) and \(\log N\le2L_0\) since \(17pL_0\le17\log8<64\).
Even \(h\le g(p)\) would give \(JH_z\le 0.12p\), making the left side at least \(p\log(25/6)\) and the right side at most \((2/15+0.12)p\).
Thus \(h>g(p)\).

Both functions increase, and \(f(p)\le p\,2^{-1/p}/2\) gives \(g(p)/f(p)\to\infty\) at zero.
Together these estimates give (3) and justify using the maximum \(H(p)\) with a strict smallness assumption.
The alternatives can overlap, since \(F=x^k\) has reflected product one and heights \(|k|\mu/d\) unbounded as \(|k|\) grows.

### Integral tensors and zeros

I checked the common sign space in C904 v296 for a general monic irreducible polynomial.
The unique reduced sign interpolant has coefficients in the splitting field by the Vandermonde system and is integral by monic reduction.
Products of translates remain realizable.
For two roots in distinct blocks of the translate partition, exactly half the members of the generated sign group separate the roots.
The product of differences from a fixed root to all roots of opposite sign divides two by monic division.
Averaging its logarithmic norm, with zero contribution from the identity, bounds the sum across blocks strictly below \(2\log 2\) per root in the normalization of v296.

For \(m\) blocks the stabilizer of the block of \(a\) fixes a field \(J_0\) of degree \(m\) in \(K\).
The conjugates of \(a\) over \(J_0\) form that block.
By the product basis of the larger order, removing the within-block discriminant factors from \(\lvert\operatorname{disc}P\rvert\) leaves \(\lvert\operatorname{disc}J_0\rvert^{d/m}[\mathcal O_{J_0}[a]:R]^2\).
All cross differences divide two, so the field discriminant in absolute value is a power of two at most \(2^{2m-1}\).
The half-sized body in v296 gives the stated Minkowski bound with a factor \(\pi/4\) per complex pair for the square root of the discriminant.
With \(157/200<\pi/4\) I checked the strict lower bounds \(405,821,2130,4355\) for \(m=9,10,11,12\) by integer comparison.
Their squares exceed \(2^{2m-1}\), and from degree twelve the successive ratios of \((157/200)^m(m^m/m!)^2/4^m\) exceed \(1413/1250\).
Thus \(m\le8\), and rows within a block coincide in the sign table.

In (8) the independent pairs \((\sigma,\tau)\) act on the two tensor factors over \(\mathbb Z\).
They need not define a joint embedding of the compositum.
The invertible embedding matrices preserve the rank of the integral coefficient matrix, by the nonzero minors criterion.
The weighted form is real by conjugate pairing and positive definite by invertibility.
Expanding a sum of pure tensors gives (9) with all \(de\) pairs.
For \(0\ne u\in R\) the geometric mean of \(t_\sigma|\sigma u|^2\) is \(|N_{K/\mathbb Q}u|^{2/d}\ge1\) because the weights multiply to one.
The same minimum bound holds on \(\mathcal O_E\).

The integral column subgroup gives an integral decomposition into \(r\) pure summands with each list independent.
In each generated lattice, projection perpendicular to a shortest vector of length \(\lambda\) leaves minimum at least \(\sqrt3\,\lambda/2\), by rounding the coefficient along that vector.
The covolume recursion gives Gram determinants at least \((3/4)^{r(r-1)/2}\).
Taking the arithmetic and geometric means of the eigenvalues of \(A^{1/2}BA^{1/2}\) for the two Gram matrices gives (10).
On \(2\le r\le8\) the minimum of \(r(3/4)^{r-1}\) is at an endpoint since successive ratios decrease.
Both endpoint values \(3/2\) and \(2187/2048\) exceed one.
Thus the norm-one sign tensor of v296 is pure.
The two normalized traces applied to its square give reciprocal rational algebraic integers, hence both \(1\) or both \(-1\).
In the negative case its first factor is \(\pm i\) in \(R\), and a nonzero integral power coefficient recovers the second factor \(\pm i\) in the prescribed coefficient field.
This gives precisely the common span of the constant vector and, when available, \((\sigma(i)/i)_\sigma\).

For \(D^2=D\), the signs of \(2D^\tau-1\) place all columns of \(T(D)\) in this same span since it contains the constant vector.
A nontrivial idempotent would have both zero and one in the inclusion column and only zeros and ones throughout, giving rank at most two and squared norm strictly between zero and one with unit weights.
This contradicts (10) in either rank.
Under the height hypothesis \(D=FF^*\) equals one at the nonzero entries and zero at all others.
Evaluation detects \(D^2=D\), and \(F\ne0\) rules out \(D=0\).
Hence \(FF^*=1\) in the order, so every value is a unit.
No quotient or record hypothesis entered this step.

### Square roots for any algebraic unit

Here \(P\) need only be the monic minimal polynomial of a unit \(a\), so \(P(0)=\pm1\), and \(E\) is arbitrary.
From \(B^2=x\) one gets the integral inverse \(x^{-1}B\).
Applying \(\tau\) to the coefficients alone preserves the equation because \(P\) has integer coefficients.
Both classes map into the order over \(E\,\tau(E)\), where \(B^\tau B^{-1}\) squares to one.
Consequently every column of \(T(B)\) is a realizable sign vector multiplied entrywise by the same nonvanishing vector \((B(\sigma a))_\sigma\).
Even with \(i\in R\) the rank is at most two.

Each squared modulus in row \(\sigma\) equals \(|\sigma a|\).
The ordinary squared norm is \(d^{-1}\sum_\sigma|\sigma a|\le\exp(m(P))\) since each modulus is at most the product of the expanding moduli.
That estimate suffices for \(m(P)<\log(3/2)\).
For the unrestricted assertion the weights \(|\sigma a|^{-1}\) agree on conjugate pairs and their product is \(1/|N_{K/\mathbb Q}a|=1\).
Every summand in the weighted average is now one.
Rank two would require squared norm at least \(3/2\), so the integral column decomposition gives \(B=u\otimes v\) with \(u\in R\) and \(v\in\mathcal O_E\).

In \((u^2/a)\otimes v^2=1\otimes1\) the normalized trace of \(v^2\) cannot vanish, since applying it on the second factor gives one.
Thus \(\delta=u^2/a\) is rational, and tracing on the first factor gives \(v^2=\delta^{-1}\).
Both are integral, using \(a^{-1}\in R\), so \(\delta=\pm1\).
Every pair in (11) squares to \(x\), with \(v=\pm1\) in the positive case and \(v=\pm i\) in the negative case.
The latter requires \(i\in E\) for the prescribed field.
For variable fields one may choose \(v=1\) or \(v=i\) according to the given square in \(R\).
A finite list of algebraic integer coefficients lies in a single ring of integers.
The power basis preserves the equality on restriction to that ring.
This proves the assertion over \(\overline{\mathbb Z}\) as well, including torsion units, degree one and nonreciprocal units.
For example \(a=-1\) gives \(R=\mathbb Z\) and requires the negative choice.

For a positive strict record, \(a=\delta u^2\) and \(u\in K\) give both field inclusions and hence degree \(d\) for \(u\).
Its minimal polynomial has positive total measure \(d h(u)=\mu/2\).
The same-degree competitors in C933 v35 (9) exclude this even without neutral embeddings.

### Scalar, parity and converse

Multiplying (4) by \(F\) gives (12) at every root.
The remainders for \(x^{-n}F^2\) and its inverse over \(\mathcal O_E\) must be the constants \(\eta,\eta^{-1}\) by interpolation over \(\mathbb C\).
Multiplying (12) by its reflection gives \(\eta j(\eta)=(FF^*)^2=1\).
The embedding identity for \(j\) gives modulus one under every embedding, and Kronecker applies to the nonzero algebraic integer \(\eta\).

Either square root \(\gamma\) of \(\eta\) is torsion and hence invertible in \(\mathcal O_{E'}\) for \(E'=E(\gamma)\).
The decomposition \(n=2k+\epsilon\), \(\epsilon\in\{0,1\}\), includes negative \(n\).
The class \(\gamma^{-1}x^{-k}F\) squares to \(x^\epsilon\), so (11) and minimality force \(\epsilon=0\).
The sign theorem over \(E'\) gives the values \(s\) or \(s\,\sigma(i)/i\) with a single \(s\in\{1,-1\}\).
In the constant case the remainder of \(x^{-k}F\) gives \(\rho=s\gamma\in E\) with \(\rho^2=\eta\).
In the nonconstant case \(i\in R\) and \(i\in E'\).
Write \(Q(a)=i\) with \(Q\in\mathbb Z[X]\) of degree less than \(d\).
Comparing a nonzero coefficient in \(x^{-k}F=(s\gamma/i)Q(x)\) gives \(\rho=s\gamma/i\in E\).
This is torsion with \(-\rho^2=\eta\).
The normalized signs use \(i\in E'\).
Formula (6) itself uses \(Q\) over \(\mathbb Z\) and only requires \(\rho\) in the original coefficient field.
The order condition on \(i\) cannot be weakened to membership in \(K\) in the sign argument.

For the converse, at a neutral embedding \(\sigma_0\) the two maps \(\sigma_0\iota\) and \(\overline{\sigma_0}\) agree on \(a\), so they agree on \(i\) whenever \(i\in R\).
Thus \(\iota(i)=-i\), giving \(Q(x^{-1})=-Q(x)\) and \(Q(x)^2=-1\).
Together with \(j(\rho)=\rho^{-1}\), this gives \(FF^*=1\) and \(F^2=-\rho^2x^{2k}\) in (6).
In (5) direct reflection gives \(FF^*=1\) and \(F^2=\rho^2x^{2k}\).
Both give (4), and the torsion factors have no effect on any height, including at \(k=0\).
The precise cutoff is \(|k|\mu/d<H(p)\).

### Products, inverses and the limit

The set of roots is stable under \(b\mapsto1/\bar b\), so simultaneous agreement of values gives agreement of the reflections there even for coefficients of \(W\) outside \(E\).
For \(r\ne0\) neither binomial in the quotient vanishes, and
\[
 X^{-r}-\zeta^{-1}=-\zeta^{-1}X^{-r}(X^r-\zeta).
\]
Thus the scalar is \(c/\bar c\) times \(\prod_j(-\zeta_j)^{m_j}\), and the exponent is \(2\ell+\sum_jr_jm_j\), also for negative powers.
A Laurent divisor contributes only a scalar, a monomial and linear factors with torsion roots.
Only the simultaneous interpolant needs to be integral.
An odd sum excludes the small-height branch.
For the extension to other factors, pointwise defined quotients of the required form suffice.
When zeros occur, (4) still suffices for a nonzero interpolant by the idempotent argument.
A cancelled rational quotient alone cannot dispense with \(F\ne0\).
Indeed \(P/P^*=X^d\) after cancellation while \(P\bmod P=0\).
This issue cannot arise in (13).

The determinant of multiplication by \(x-\zeta\) in the free power basis is \((-1)^d P(\zeta)\) by evaluation after extending scalars.
The adjugate gives the converse unit test, and the absolute norm from \(E\) is the absolute cyclotomic norm raised to \([E:\mathbb Q(\zeta)]\).
For \(q=\operatorname{ord}(\zeta)\) that cyclotomic norm in absolute value equals \(|\operatorname{Res}(\Phi_q,P)|\).
Multiplication of the displayed inverse by \(X-\zeta\) gives \(1-P(X)/P(\zeta)\).
For \(z=b^r/\zeta\), the reflected product \(2-z-z^{-1}\) could equal one only if \(z^2-z+1=0\), impossible since \(z\) is nontorsion.
Thus \(h((b^r-\zeta)^m)=|m|h(b^r-\zeta)\ge |m|H(p)\) for \(p>0\) by (3), including the finite places of an inverse without a unit resultant.
In \(E[X]/(P)\) the reflected denominator is invertible since it vanishes at no root.
The quotient for \(x^r-\zeta\) is \(-\zeta x^r\), giving \(-\zeta x\) for the linear factor.

For (16) the moving \(z\) are nontorsion units of height \(|r|\mu/d\to0\).
This ensures strictness in dimension one, and \(1-z\) is integral, with \(\mathbb Q(1-z)=\mathbb Q(z)\).
Inversion and torsion invariance give the first equality in (16).
Bil97 applies to the fixed bounded truncation, continuous also at \(u=1\) where it is locally zero.
Above \(\log 3\) the discarded part is at most \(\log^+|u|\), by \(|1-u|\le2\max(1,|u|)\).
Its orbit average is at most \(h(z)\).
On the circle there is no truncation and the integrand is positive near \(-1\).
This proves the stated limit for any moving choices, including \(p=0\).

### Shrinking records and source scope

At each fixed degree \(j\), the coefficient bounds \(2\binom ji\) for polynomials of logarithmic measure at most \(\log2\) give finiteness.
Failure of the gap therefore supplies infinitely many strict drops tending to zero.
Below \(\log2\) a minimizer at a drop has unit extreme coefficients up to sign, with a removable zero root excluded by minimality.
Additivity rules out a proper factorization, and Smy71 gives reciprocity once the multiplicative measure is below the real root greater than one of \(X^3-X-1\).
These facts supply no uniform positive lower bound on \(p\).

On Salem records the real embedding excludes \(i\in K\), and \(p=1-2/d\) gives \(H(p)\to\tfrac12\log((1+\sqrt5)/2)\) since \(g(1)=1/(100\log8)<f(1)\).
Thus uniform decay of the nonzero heights in the classification leaves only (5) eventually.
For Del09 the two values of \(A_n\) are \(16,108\), giving \(\kappa_2(1)=48\) and \(\kappa_2(2)=69984\).
The one-coordinate point \(a\) avoids every proper torsion subvariety since it is nontorsion.
With \(D=[\mathbb Q^{\rm ab}(a):\mathbb Q^{\rm ab}]\le d\), the strict contrapositive gives
\[
 \mu>\frac{d}{c_2(1)D(\log(3D))^{48}}
 \ge\frac{1}{c_2(1)(\log(3d))^{48}}.
\]
Substitution yields \(B(d,\mu)<(c_2(1)/c_2(2))(\log(3d))^{-69936}\).
For \(p\ge p_0>0\) this is eventually below \(H(p_0)\), uniformly in the remaining data.
For \(p\to0\) the asserted use requires the actual comparison, and at \(p=0\) the neutral-embedding argument does not apply.
The budget is only a numerical comparison.

I found the source evidence adequate for these uses.
I used the recorded edition and passage checks for Smy08, Gar07, Bil97, Del09 and the Smy71 input to the record reduction.
I checked the Gar07 derivation above and accepted the other established statements at the indicated interfaces without a new audit of the original proofs.
The ILR12 comparison identifies the Gram inequality, while the length estimate here follows from the separate factor minima.
I compared R2236 and R2237 with the current v296 argument after my own check.
Their working hash differs from the present full file, so I relied on the actual mathematical passages and checked the current Sut18 locator for the discriminant attribution they flagged.
The cited first inequality agrees with the locally proved constant.
I also compared the relevant parts of R562 v1122 and R1890 with the strict estimate and record reduction.
The interpolation, trace, relative independence and resultant examples cited for context impose no extra hypotheses on this proof.
This proof leaves unrestricted interpolation, nonvanishing and energy after descent, and both original Lehmer alternatives open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v299 context](../../claims/Yin_C_G0904_v299.md#origin) | Mathematical comparisons and the distinction between sign and power data. |
| [Finding](#finding) | [C904 v299 statement](../../claims/Yin_C_G0904_v299.md#statement) | All hypotheses, (1)–(6), pointwise and simultaneous conclusions, order conditions and converses. |
| [Finding](#finding) | [Neutral embeddings](../../claims/Yin_C_G0904_v299.md#neutral) | Conjugation, nonvanishing, torsion exception, real fraction and both height estimates. |
| [Finding](#finding) | [Integral tensors](../../claims/Yin_C_G0904_v299.md#tensor) | Independent embeddings, matrix rank, weighted metric, minimum lengths and (8)–(10). |
| [Finding](#finding) | [Zero entries](../../claims/Yin_C_G0904_v299.md#zeros) | Common sign space, all idempotents and the nonzero-class implication. |
| [Finding](#finding) | [Square roots](../../claims/Yin_C_G0904_v299.md#square-root) | Full equivalence (11) for any unit and coefficient field, algebraic integer coefficients and record exclusion. |
| [Finding](#finding) | [Scalar and parity](../../claims/Yin_C_G0904_v299.md#parity) | Scalar descent, odd exponents, signs over the extension, descent to the original field and both converse calculations. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0904_v299.md#products) | Reflection at all roots, arbitrary powers and factors in (13)–(14), parity and the nonvanishing qualification. |
| [Finding](#finding) | [Linear inverse](../../claims/Yin_C_G0904_v299.md#inverse) | Determinant, norm, resultant, explicit inverse, (15) and the uniform sequential limit (16). |
| [Finding](#finding) | [Shrinking records](../../claims/Yin_C_G0904_v299.md#scope) | Record reduction, Salem specialization, budget exponents, uniformity and limits. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, finite contributions, natural logarithms and the irreducible Kronecker criterion on p. 322. |
| [Finding](#finding) | [Gar07 U001](../literature/Gar07/Yin_U001.md#real-conjugates) | Theorem 1 at the conclusion on p. 388, real conjugate fraction and the p. 385 discrepancy. |
| [Finding](#finding) | [Gar07 derivation](../literature/Gar07/Yin_U001.md#proof) | Normalized product formula, real-place factors and the positive quadratic root. |
| [Finding](#finding) | [C901 v65 bound](../../claims/Yin_C_G0901_v65.md#statement) | Strict inequality (1) for nonzero nontorsion input. |
| [Finding](#finding) | [C901 v65 proof](../../claims/Yin_C_G0901_v65.md#powers) | Positive images, finite and archimedean factors, both averages and strict constants. |
| [Finding](#finding) | [C901 v65 conjugation](../../claims/Yin_C_G0901_v65.md#action) | Comparison with the positive real product and the torsion exception only. |
| [Finding](#finding) | [C345 v730](../../claims/Yin_C_G0345_v730.md#auxiliary) | Vandermonde product, degree and complex bound used in C901 v65. |
| [Finding](#finding) | [C904 v296 signs](../../claims/Yin_C_G0904_v296.md#statement) | All realizable signs, free and prescribed fields, any monic irreducible polynomial. |
| [Finding](#finding) | [C904 v296 translates](../../claims/Yin_C_G0904_v296.md#products) | Integral translates, separation and the strict average. |
| [Finding](#finding) | [C904 v296 partition](../../claims/Yin_C_G0904_v296.md#cross) | Block field and discriminant identity with the order index. |
| [Finding](#finding) | [C904 v296 cutoff](../../claims/Yin_C_G0904_v296.md#degree) | Dyadic discriminant restriction, volume comparison and cutoff at eight. |
| [Finding](#finding) | [C904 v296 metric](../../claims/Yin_C_G0904_v296.md#tensor) | Embedding product and ordinary metric in (7)–(8), extended to weights in v299. |
| [Finding](#finding) | [C904 v296 lattice](../../claims/Yin_C_G0904_v296.md#lattice) | Integral column decomposition and Euclidean estimate (9) with separate minima. |
| [Finding](#finding) | [C904 v296 descent](../../claims/Yin_C_G0904_v296.md#rank-one) | Reciprocal rational squares and exact order and field conditions. |
| [Finding](#finding) | [ILR12 source note](../literature/ILR12/readme.md#tensors) | Attribution of the Gram inequality in arXiv:1211.1356v1, pp. 3–4, and distinction from the tensor minimum. |
| [Finding](#finding) | [Sut18 source note](../literature/Sut18/readme.md#discriminant) | Corollary 14.20, p. 8, first inequality and complex-pair convention in v296. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Minimum in all degrees up to the bound, (9), strict drops and eventual reciprocal units. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection of the 1971 edition for the record reduction. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 for the monic irreducible minimizer. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Theorem 1.1, pp. 465–467, strictness, orbit multiplicity and bounded continuous tests in one variable. |
| [Finding](#finding) | [Del09 U001](../literature/Del09/Yin_U001.md#relative-obstruction-and-torsion-conventions) | Theorem 1.6, pp. 983–984, relative degree, strict product bound and constants in dimensions one and two. |
| [Finding](#finding) | [C904 v295 power data](../../claims/Yin_C_G0904_v295.md#statement) | Comparison with specified powers and permutations only. |
| [Finding](#finding) | [C904 v295 moments](../../claims/Yin_C_G0904_v295.md#moments) | Unique integral remainder for simultaneous interpolation, without imposing its data field on v299. |
| [Finding](#finding) | [C904 v295 application](../../claims/Yin_C_G0904_v295.md#periodic) | Limits of the comparison concerning descent, nonvanishing and energy. |
| [Finding](#finding) | [C904 v119](../../claims/Yin_C_G0904_v119.md#statement) | Comparison with signed trace quotients and their radial restriction. |
| [Finding](#finding) | [C904 v282](../../claims/Yin_C_G0904_v282.md#evaluation) | Comparison with the relative independence premise of (14)–(15). |
| [Finding](#finding) | [C147 v13](../../claims/Yin_C_G0147_v13.md#prefix) | Example of consecutive unit resultants, small absolute height and growing total measure. |
| [Finding](#finding) | [R2236 v1](Yin_R_G2236_v1.md#finding) | Sign classification, rank cutoff, integral factors and attribution limits for v296. |
| [Finding](#finding) | [R2237 v1](Yin_R_G2237_v1.md#finding) | Realizability, independent embeddings, lattice estimate, order and coefficient field in v296. |
| [Finding](#finding) | [R562 v1122](Yin_R_G0562_v1122.md#finding) | C901 v65 positive real images, strict height estimate and torsion exception. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Only the verification of C933 v35 (9) and the shrinking-record reduction. |
