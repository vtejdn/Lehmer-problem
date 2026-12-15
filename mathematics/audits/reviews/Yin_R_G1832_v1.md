---
author: Yin
---

# Independent review of the sampled radical and universal divisibility in the original coefficients

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T08:47 UTC I found the full [C0917 v188 statement and proof](../../claims/Yin_C_G0917_v188.md#statement) supported at the stated scope.
In particular, divisibility by \(D_S\) follows even from the test restricted to the specified simple inverse pairs, provided the test applies to **all admissible inputs without a measure cap**.
The size obstruction concerns nonzero evaluations of such universal integral polynomials.
It gives no upper estimate for the radical and no shrinking sequence.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion, defense or earlier verdict on this candidate.
Before inspecting it I verified SHA-256 `F5668A459B3861ED4C4329974091655F8042011B2F7D9086A9EC92CE261A7518` of the working file, 28,543 bytes through line 437 before any decision append.
I read the assignment, rules, selected Task, joint contract and allocation, then the candidate, necessary mathematical passages and source statements.
I formed my first findings before consulting dependency assessments and earlier project review findings.
I then compared the selected findings and their bindings with the current arguments and completed the source checks below.
I found no `mathematics/erratum.md` or applicable outstanding issue in the maintenance list.
This review makes no Claim or Task decision.

### The two orientations, radical and size

The polynomials \(X^g(X+X^{-1})^i\), \(0\le i<g\), have successive leading degrees \(g,\ldots,2g-1\) and leading coefficients one.
After subtracting the monic term of trace degree \(g\), comparison from the highest remaining degree down recovers all \(g\) free integral coefficients by reciprocity.
Thus the argument keeps the full coefficient space of C0910 v16.
No assertion of injectivity of the scalar \(D_S\) is needed.

For a fixed root \(\beta\), the product of \(1-\beta y\) over \(y^e=X\) is \(1-\beta^e X\).
The product of the preimages is \((-1)^{e+1}X\), giving exactly the sign and phase in (5).
The resultant is integral, and the full root list, including multiplicities, gives monic reciprocal \(F_e\), \(m(F_e)=e\mu\) and \(B(z)B(-z)=A(z^2)\).
The two exponents used in the reductions are powers of two, including \(j/2=1\) when \(j=2\).
Centering gives inversion invariance and the product of the grid points is one, proving (6) and \(D_{-k}=D_k\).
On the complex grid neither evaluation vanishes, and the fourth power of the real ratio cannot equal a nonreal odd power of a grid point.
On a finite grid inversion preserves the domain and quotient and exchanges the distinct shifts \(k,-k\).
This explains both the square for all shifts and the exact equality of the distinct-prime weights after repetitions and signs are discarded.

For \(p>n^2j\), a zero of a selected factor over \(\overline{\mathbb F}_p\) with \(B(a)\ne0\) gives a quotient of order \(8n\), since its fourth power has order \(2n\) and \(8n\) is dyadic.
The translate of \(X^n+1\) is Eisenstein at two.
The power-basis discriminant has absolute value \(n^n\), and distinct valuation classes of \((\zeta-1)^i\), \(0\le i<n\), exclude a dyadic index by C0917 v42.
Thus evaluation defines a prime of the full integer ring.
For the least \(f>0\) with \(p^f\equiv\pm1\bmod 2n\), the \(p^f\)-power map fixes the reduced real quotient, so \(8n\mid p^f-1\).
If \(f>1\), it is even and one of \(p^{f/2}\pm1\) has dyadic order one, forcing the other to be divisible by \(4n\), contrary to minimality.
Hence \(p\equiv1\bmod 8n\), and the grid splits over \(\mathbb F_p\).
Conversely an occurrence in either orientation supplies a zero for the selected positive representative.
Every excess prime has a simultaneous zero and divides the single nonzero norm of \(B(\zeta)\).
Charging each rational prime once and using \(|1+\gamma^n|\le2\max(1,|\gamma|)^n\) for each root of \(B\) proves (1), with no factor \(|S|\).

For (7), the local exponent of \(\mathfrak g\) is the smaller order of the two evaluations, so \((B(\zeta))=\mathfrak g\mathfrak b(x)\).
The poles of \(x^4-\zeta^k\) cancel exactly the fourth power of the denominator ideal in the norm.
At the prime over two a local unit has fourth power congruent to one modulo the square of that prime, whereas \(1-\zeta^k\) has order one.
A nonunit contributes no dyadic numerator.
Thus the remaining factors are \((N\mathfrak g)^4\), \(2^\epsilon\) and the odd numerator norm as asserted.
For \(s=(\sigma x)^4\) and \(\sigma\zeta^k=e^{i\theta}\), the ratio \(|s-e^{i\theta}|/\max(1,s)\) lies between \(|\sin\theta|\) and two.
The product of the lower bounds is \(2^{2-n}\) by evaluation at both signs of one.
Including the dyadic subtraction leaves absolute log error at most \(n\log2\) about \(4nh\) for the odd numerator.
Now \(0\le\log N\mathfrak g\le n j\mu/2+d\log2\) and \(d/n<1/2\), giving (2) uniformly and the stated lower bound per shift.

### Squarefreeness and the separate derivative in the grid variable

Each \(Q_{a,\omega}\) has \(t\)-degree \(j\) and leading coefficient \((-1)^{g(j+1)}\), since \(V(a)\) has degree \(j/2\).
The four choices of \(\omega\) cancel the leading sign.
There are \(n\) grid points and \(n/2\) positive representatives, giving monic degrees \(4jn|S|\) and \(2jn^2\).
This uses one orientation per class throughout.

The specialization \(c_1=R,\ c_i=0\) for \(i>1\), \(t=Ru\), is available already for \(g=2\).
Each preimage \(y^e=a\) has order \(2ne\) for \(e=j,j/2\).
Equality of traces forces equality or inversion by the quadratic with constant term one.
There is no inverse pair over a single \(a\).
Consequently the limiting polynomials have simple roots, with disjoint root sets for distinct unordered grid pairs at the same level and for the two different levels.
The scaled polynomials retain their leading coefficients.
Continuity of discriminants and resultants gives simplicity of each \(Q\), separation across different pairs and coprimality of \(U(a),V(a)\) for one sufficiently large \(R\), since the index set is finite for fixed parameters.
Within one unordered pair the limiting \(Q\)'s coincide.
Here the exponents in \(\mathcal K\) and \(-\mathcal K\) give distinct powers of the primitive \(a\), so distinct factors have distinct \(\omega\).
Subtracting two equations forces a common zero of \(U(a),V(a)\), already excluded.
This verifies squarefreeness without assuming that coincident limits separate automatically.

Differentiating after \(X=Z^e\) gives \(eX\,d/dX\), and the derivative of each trace under \(Z\,d/dZ\) is \(y-y^{-1}\).
At \(u=-s_y\) the surviving summand of (10) is proportional to \((y-y^{-1})\prod_{z\ne y}(s_z-s_y)\ne0\) over the same fiber.
Thus \(4M_{j,a}\) is nonzero at every root of \(L_{j,a}\).
All terms from \(V\) disappear after scaling by \(R^{-j}\), including the term with the actual integer \(k\).
Taking the product over the roots of the normalized monic first polynomial is continuous even if the second polynomial loses degree.
The change \(t=Ru\) is invertible for nonzero \(R\).
These facts give all the required nonzero resultants at the same specialization.
Direct differentiation at \(U(a)=\omega V(a)\) gives the factor \(\omega^3V(a)^3\) in (9).

The factors in (11) have algebraic integer coefficients after normalization by a sign.
Conjugation by each Galois automorphism permutes the triples with \(k\) fixed, so \(\Delta\in\mathbb Z[\mathbf b]\) and the specialization proves it is nonzero.
In particular the generic discriminant is nonzero.
In odd characteristic the factorization of \(X^{8n}-1\) remains separable, preserving all the indices after reduction.
Monicity preserves the discriminant test in \(t\) and the product test for \(E\) at the roots of \(Q\).
These are logically separate from prescribing valuation one.

### From a specialized factor to admissible inputs

Fix an integral \(\mathbf b\) off \(\Delta=0\) before choosing a monic irreducible factor \(f\) of \(D_S(t,\mathbf b)\).
Con26d, Theorem 2.1 gives integral factors up to scalars, which for monic rational factors must be signs because the integral leading coefficients multiply to one.
The case of cofactor one is immediate.
I verified the attribution and the elementary proof in [MT06, Theorem 2, printed p. 251](../../literature/pdf/MT06.pdf#page=3).
After translation to \(f(w)\ne0\), the displayed quotient in v188 is a nonconstant integral polynomial in \(l\) with constant term one and every other coefficient divisible by \(B_0\).
An absolute value greater than one produces a prime outside the proposed finite list, including when that list is empty.
Discarding the finite cutoff and the divisors of the fixed nonzero \(\Delta(\mathbf b)\) leaves infinitely many distinct primes for **each** \(f\).
No distribution or prescribed splitting theorem for these primes is used.

A root \(t_0\) of \(f\bmod p\) is a root of \(D_S\) and a simple root of \(D_{\mathcal K}\).
Two vanishing indexed factors over the algebraic closure would give multiplicity at least two in \(t\).
Thus the unique vanishing triple has \(k\in S\).
A common zero of \(U,V\) anywhere on the grid would annihilate all four factors there for each shift, so in particular \(V(a)\ne0\).
Frobenius permutes the triples and fixes \(t_0,\mathbf b\), so it fixes the unique triple, including both \(a\) and \(\omega\).
Their orders are \(2n\) and \(8n\) respectively, whence \(p\equiv1\bmod8n\).
At this point \(A(a)/B(a)=\omega\), and (11) gives \(E_{a,\omega,k}\ne0\).
The positive product has only this grid zero, simple by (9) since every other positive factor is nonzero there.
Inversion has nonzero derivative there, so the negative product has only the simple inverse zero.
Every occurrence contributes to one of these products, giving exactly the required pair.

Since the \(t\)-derivative is nonzero modulo \(p\), the expansion modulo \(p^2\) has exactly one digit for which \(D_{\mathcal K}\) vanishes modulo \(p^2\).
Every other digit gives \(v_p(D_{\mathcal K})=1\), and preserving **all** coefficients modulo \(p^2\) preserves this valuation.
The moduli \(p^2,\ell^2\) are coprime, so [Hun74, Corollary III.2.26, p. 132](../../literature/pdf/Hun74.pdf#page=158) applies coefficientwise.
Since \(X(X+X^{-1}-2)=(X-1)^2\), the translate \(P(X+1)\) reduces to \(X^{2g}\) modulo \(\ell\), with constant term \(\ell\bmod\ell^2\).
This is precisely the monic case of Con26d, Theorem 4.1.
It differs from the irreducible reduction used in C0910 v8.

The perturbation by \(-MJ\) preserves both congruences and monicity.
The cosine formula gives \(g-1\) distinct interior roots of \(J\), including the single zero of \(T\) for \(g=2\).
Endpoint signs give as many bounded real roots of \(H\), and the real linear factor left over has root \(M+O(1)\) by the coefficient of degree \(g-1\).
Therefore the reciprocal lift has precisely one exterior root, positive and unbounded.
Any embedding over its \(b\)-th power fixes it by modulus, so separability gives full degree for every \(b\ge1\) simultaneously.
These are admissible lifts with unbounded measure.

In the split prime norm, all local contributions of the integral \(G_k(\zeta)\) are nonnegative and have residue degree one.
The known zero at \(a\) accounts for the entire order one of \(D_{\mathcal K}\).
Dividing by the local unit \(V(\zeta)^4\) gives order one for \(x^4-\zeta^k\).
The remaining factors in C0917 v185 (4) at \(T=4\) are units there by distinctness of the odd powers of \(a\).
Conjugation fixes \(x\) and interchanges the two primes, so both valuations of \(x^{4n}+1\) are one.
They come from opposite orientations and do not give two contributions to \(D_{\mathcal K}\).

### Divisibility and the principal subresultant

The integral lift can change with \(p\) while its reduction remains \((t_0,\mathbf b)\).
The restricted hypothesis therefore forces a common root modulo each such prime for the same two integer polynomials \(f\) and \(C(t,\mathbf b)\).
The resultant with monic first entry is the determinant of multiplication by the second entry modulo the first.
It specializes even if the second degree drops.
If the second polynomial is nonzero and \(f\) does not divide it, this gives a nonzero integer divisible by infinitely many primes.
The identically zero specialization is already divisible.
Squarefreeness now gives the whole specialized product.
Monic division over \(\mathbb Z[\mathbf b]\) commutes with specialization.
Multiplication of each remainder coefficient by \(\Delta\) gives a polynomial zero on the whole integer lattice, hence identically zero by repeated univariate root counting.
Cancellation of the nonzero \(\Delta\) proves (3).
At a nonzero evaluation the integral quotient has absolute value at least one, proving (4).
The argument allows \(C=0\) and special zeros of nonzero \(C\), which yield no size certificate.

The clearings of both orientations are by monomials invertible on the grid, with resulting leading coefficients \((-1)^{|S|}\) and one.
Since \(p\) is odd, \(X^n+1\) is separable.
The two individual gcd degrees at the constructed primes are one, and their combined degree is two for either \(S\) or \(\mathcal K\).
The displayed subresultant map is square of size \(n+e-2\).
With a positive-degree gcd, a constant divisible by it is zero.
The generating syzygy has degrees \(e-\deg D,n-\deg D\), so it fits the two strict bounds exactly for \(\deg D\ge2\).
This uses only the kernel argument of C0901 v393.
At every represented prime the two distinct inverse roots already force that inequality for the combined product.
Its determinant thus satisfies (3), with no need for either multiplicity or a nonvanishing assertion after specialization.

### The shrinking sequence and the sampled test

For the unrestricted reduction in C0911 v1, a positive logarithmic measure below \(\log 2\) allows removal of content and zero roots and selection of a unit factor of positive logarithmic measure.
Both the leading and nonzero constant coefficient moduli of each factor are bounded by the original multiplicative measure.
In C0231 v1, a norm to a proper power subfield preserves the unit property and lowers degree.
The extensions of each embedding of that subfield give equal moduli, so the positive log measure is divided by the index of the field generated by the norm in the subfield.
This proves the existence descent directly, retaining R0515's self-review classification.
Smyth's strict threshold then gives positive reversal symmetry at the endpoint and inversion has no fixed root.
Bounded degree and bounded measure would bound all integral coefficients by the binomial estimates, so \(d\to\infty\).

For fixed \(0<M_0<(\log2)/8\), maximality gives \(M_0/3<j\mu\le2M_0/3\), hence \(j\to\infty\).
In C0917 v111 the uncorrected pair at prime two has scale \(b'=j/2\), empty selected prime subset and zero omitted harmonic term.
The signed exterior list has total depth \(3j\mu/2\), each negative occurrence squares to a positive one, and signed depth \(j\mu/2>0\) leaves a pole in the exterior generating function after multiplying coefficients by their indices.
Finite Euler support would give bounded harmonic sums and bounded reflected coefficients, excluding that pole.
At the \(T\)-th occupied index \(N\), a bounded \(m(A-B)/b'\) would bound the single interpolation cost through \(2N\) by
\[
 O\left(\frac{m(A-B)+(1+M_0)(1+T)^2+M_0}{b'}\right)
\]
by v24 (1) and v26 (2)–(3).
One bound works eventually for each fixed \(T\).
The trimmed range in v110 (2) then includes \(N\) for large \(b'\).
Choosing \(T\) above its uniform mass bound contradicts integrality.
The fixed ratio \(j/b'=2\) gives \(m(A-B)/j\to\infty\).
R1693's earlier-mass qualification concerns the omitted terms, which vanish here.

The two-sided grid comparison of C0147 v202 applies since the signed grid means of the nonvanishing integral polynomials are nonnegative.
The near-root interpolation error integrates to \(O(1/n)\) per root by rescaling the logarithm.
For angular distance \(\theta\ge4\pi/n\), integrating the bound \(O(n^{-2}\theta^{-2})\) gives the same cost.
Convexity of the maximum gives the reverse comparison after adding the signed differences.
The normalized common ideal costs at most \(m(B)+(d/n)\log2\).
Consequently \(m(A-B)\le H(A,B)+\log2\le h+O_{M_0}(1)\), consistent with v183 (7)–(8) and the error \(\log2/(4j)\) at \(T=4\) there after division by \(j\).
Thus \(h/j\to\infty\) for every choice of grid.
By (2) and (4), whenever \(C(\mathbf c)\ne0\),
\[
 \frac{\log|C(\mathbf c)|}{nj}
 \ge |S|\left(\frac{4h}{j}-O_{M_0}(1/j)\right).
\]
The right side diverges even with one represented class.
The universal polynomial may vary with \(d,j,n,S\).
This does not exclude using the small-measure condition or the arithmetic of specialized prime factors.

For \(m=\lceil\sqrt n\rceil\) independent uniform draws with replacement, a pair agrees up to sign with probability \(2/n\).
Each class hit \(r\ge1\) times contributes \(r-1\le\binom r2\) repetitions, hence \(\mathbb E(m-|S|)=O(1)\).
Markov's inequality gives \(|S|/\sqrt n\to1\) in probability.
Independently of this limit, (1) bounds the normalized radical excess by \((M_0/3+(d/n)\log2)/j\) for **every** outcome.
Either positive-probability upper test therefore implies the other on the same subsequence with a fixed enlargement of the bound if needed.

Only the sufficiency for the gap uses v187 (5).
I checked the application of Ope26u at the accepted equal-field scope of its source unit and R1820.
Relative degree one gives zero relative charge, with one absolute degree divisor each in the height and radical.
The triple has no exceptional equation.
For four terms the fixed homogeneous equation pulls back to a nonzero polynomial by the projective inverse in v186.
The fixed-curve argument applies before decreasing the tolerance.
In particular its missing point in a fiber gives dimension at most \(l(s-1)\) and hence a coefficient \(\rho<1\) in the triple estimate, with field error \(O_f(\sqrt n(1+\log n))\).
The equal-level independence and corrected real height floor apply also to fractions.
Thus the error is negligible compared with \(nh\).
At repetition parameter one the common positive valuation costs one copy in the height and saves two in the radical.
This yields the uniform \(o(nh)\) estimate for the normalized common weight, hence \(\sum_p r_p^2\log p=o(n^3h)\) by counting the ordered pairs and adding the diagonal and inverses.

The full simple mass is asymptotic to \(4n^2h\) by v185 and v186.
For the cutoff \(n^2h\), MV73 with modulus \(8n\) gives \(O(nh)\) distinct-prime weight at or below the cutoff in the reduced class one, since \(nh/8\to\infty\) and the logarithm ratio stays bounded.
Cauchy–Schwarz with the preceding second moment removes only \(o(n^2h)\) point weight.
In v187 the equal-shift bound uses one short congruence per relative exponent, with independence excluding a zero difference and each first point charged once for that exponent.
The bounded normalized one-draw weight gives concentration of the average, while the diagonal and independent cross terms give \(\mathbb E J\le C_1mn^{3/2}h+o(m^2nh)\).
The support inequality \(Y^2\le Z_mJ\) there uses distinct primes even for repeated draws.
Eventually \(h>j\), so the retained sample is included in \(Z_m^*\).
For fixed \(A_0,R>0\), eventually \(A_0nj<Rnh\), giving upper limit at most \(RC_1/4\) for the probability of \(Z_m^*\le A_0nj\).
Sending \(R\) to zero last verifies the implication without a rate assumption.

For fixed \(M_0\), negation of the proposed test requires one genuine shrinking sequence for which, for every \(A_0>0\),
\[
 \sup_{\substack{n>2d\\ n\ \mathrm{dyadic}}}
 \mathbb P\!\left(Z_{\lceil\sqrt n\rceil}^*\le A_0nj\right)\longrightarrow0 .
\]
A positive upper limit would give a common smaller positive probability and one grid per term on a subsequence, even if the supremum is never attained.
The converse follows immediately from the same quantifiers.
Failure of the universal size argument supplies no such sequence.
The competitor in C0933 v6 has degree at most the input degree and a fixed measure cap, while the modifications in C0147 v215 increase the representing degree.
Both references serve only as comparisons.
The review leaves both alternatives of the joint Task open.

### Source completeness and limits of reuse

I found the mathematical inputs adequately identified and applicable.
I checked the local MT06 article against the bibliography and the printed theorem and proof, Con26d at the two monic statements and their uses, and the rendered integer congruence statement in Hun74.
The precise Chinese remainder locator above supplies the attribution for the named step in the lift.
The candidate identifies MT06 by authors, title and theorem, with the canonical key now registered.
I used the remaining source statements at their recorded scopes without a new full review of external proofs.
I did not investigate Lean or independently verify the external proof of higher \(abc\).

For C0917 v185, v186 and v187 the proof texts through lines 294, 506 and 207 with LF endings and a final newline match the digests in R1810, R1814 and R1820 respectively.
The first two findings cover conditional implications.
The Ope26u unit matches the digest recorded in R1820.
For v24, v26, v110 and v111 the corresponding texts through lines 246, 612, 211 and 283 match R1543, R1545, the selected v110 check in R1693 and the v111 check in R1763.
I reused the deeper interpolation estimates only within those scopes.
The current v42, v183 and C0147 v202 proof texts differ in digest from the candidates in R1565, R1801 and R1478.
I checked the field, valuation, height and grid arguments in the current passages directly and compared the applicable earlier reasoning.
No whole-file identity or coverage of subsequent changes is assumed.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Fixed candidate](../../claims/Yin_C_G0917_v188.md) | All 437 lines at the verified working-file digest before any assessment. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v188.md#statement) | Full admissibility, grid, shifts, thresholds, (1)–(4), degrees, generic squarefreeness and all three restrictions. |
| [Finding](#finding) | [Provenance and inputs](../../claims/Yin_C_G0917_v188.md#source) | Origin, uses of earlier calculations and boundary of dependence on the sampled test. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0917_v188.md#products) | Full coordinates, signs, multiplicities, (5)–(6), opposite shifts and distinct-prime counting. |
| [Finding](#finding) | [Radical](../../claims/Yin_C_G0917_v188.md#radical) | Both implications, nonvanishing, splitting, common zeros and one error for the union in (1). |
| [Finding](#finding) | [Size](../../claims/Yin_C_G0917_v188.md#size) | Denominator cancellation, dyadic exponent, (7), per-shift lower bound and uniformity in (2). |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0917_v188.md#separation) | Degrees, monicity, (8)–(9), the specialization in two coefficients and all pairs of factors. |
| [Finding](#finding) | [Grid derivative](../../claims/Yin_C_G0917_v188.md#derivatives) | Differentiated limits (10), possible degree drop, integrality, nonvanishing and reduction of (11). |
| [Finding](#finding) | [Prime specialization](../../claims/Yin_C_G0917_v188.md#specialization) | Each irreducible factor, Schur's theorem, unique triple, Frobenius, full grid and both simple zeros. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0917_v188.md#lift) | Excluded digit, both moduli, translated Eisenstein condition, real roots, degrees of all powers and both local orders. |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G0917_v188.md#divisibility) | Fixed specialization with varying lifts, resultant, squarefree product, lattice argument and zero-value restriction. |
| [Finding](#finding) | [Subresultant](../../claims/Yin_C_G0917_v188.md#subresultant) | Monomial clearings, two gcd degrees, syzygies, determinant divisibility and scope of the conclusion. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0917_v188.md#application) | All limits, grids, samples, upper tests, cost of nonzero values, comparisons and exact negation. |
| [Finding](#finding) | [C0917 v42 field](../../claims/Yin_C_G0917_v42.md#field) | Dyadic power basis, embeddings, real involution, discriminant and ramification. |
| [Finding](#finding) | [v42 decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Field input and review selection only. |
| [Finding](#finding) | [v183 statement](../../claims/Yin_C_G0917_v183.md#statement) | Nonzero real ratio, absolute height, odd numerator, splitting and (1) at \(T=4\). |
| [Finding](#finding) | [v183 finite places](../../claims/Yin_C_G0917_v183.md#valuations) | Fractional denominators, dyadic exponent, (4) and least exponent modulo signs. |
| [Finding](#finding) | [v183 height](../../claims/Yin_C_G0917_v183.md#height) | Sine product and uniform error after taking the absolute norm. |
| [Finding](#finding) | [v183 pair](../../claims/Yin_C_G0917_v183.md#pair) | Common ideal, centered ratio, (7) and the uniform divergence in (8) with both degrees \(d<n\). |
| [Finding](#finding) | [v183 decision](../../claims/Yin_C_G0917_v183.md#decision-reconstruction-at-split-primes) | Selection of the finite and archimedean arguments and pair test after convention clarifications. |
| [Finding](#finding) | [v185 statement](../../claims/Yin_C_G0917_v185.md#statement) | Actual reductions and simple valuations at \(T=4\), mass estimates (1)–(2). |
| [Finding](#finding) | [v185 valuations](../../claims/Yin_C_G0917_v185.md#valuations) | Factorization (4), unique positive factor, local orders and inequality for simple points. |
| [Finding](#finding) | [v185 triple](../../claims/Yin_C_G0917_v185.md#hypothesis) | Field conventions and uniform triple hypothesis used through v187. |
| [Finding](#finding) | [v185 field and pair](../../claims/Yin_C_G0917_v185.md#proof) | Powered polynomials and split degree-one ideals. |
| [Finding](#finding) | [v185 mass](../../claims/Yin_C_G0917_v185.md#mass) | Full odd numerator and dyadic subtraction. |
| [Finding](#finding) | [v185 radical](../../claims/Yin_C_G0917_v185.md#radical) | Triple bound and common evaluation losses in the full-grid mass. |
| [Finding](#finding) | [v185 decision](../../claims/Yin_C_G0917_v185.md#decision-distinct-grid-reductions) | Conditional assessment and adopted valuation argument. |
| [Finding](#finding) | [v187 statement](../../claims/Yin_C_G0917_v187.md#statement) | Occurrence, shift and valuation conventions, sampling and the cutoff for the auxiliary simple sample. |
| [Finding](#finding) | [v187 inputs](../../claims/Yin_C_G0917_v187.md#source) | Equal-field specializations for triples and quadruples and limits of reliance. |
| [Finding](#finding) | [v187 common shifts](../../claims/Yin_C_G0917_v187.md#moment) | One relation per exponent, exclusions and the same-shift second moment. |
| [Finding](#finding) | [v187 large primes](../../claims/Yin_C_G0917_v187.md#large) | Simple mass, (4), progression estimate and omission at cutoff constant one. |
| [Finding](#finding) | [v187 sample](../../claims/Yin_C_G0917_v187.md#sample) | Support, variance, diagonal and independent cross terms and the lower-tail inequality only. |
| [Finding](#finding) | [v187 test](../../claims/Yin_C_G0917_v187.md#test) | All points above \(n^2j\), (5), maximal dyadic choice, positive probability and quantifier order. |
| [Finding](#finding) | [v187 decision](../../claims/Yin_C_G0917_v187.md#decision-recovery-at-sampled-shifts) | Adopted sampling proof, external input and outstanding upper test. |
| [Finding](#finding) | [C0147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | One-polynomial inequality, signed integral norms and two-sided comparison. |
| [Finding](#finding) | [C0147 v202 reverse comparison](../../claims/Yin_C_G0147_v202.md#interpolation) | Integrated error, possible circle zeros and convexity. |
| [Finding](#finding) | [Grid decision](../../claims/Yin_C_G0147_v202.md#decision-single-grid) | Selection of (1)–(2) and the corresponding finding. |
| [Finding](#finding) | [C0910 v16 convention](../../claims/Yin_C_G0910_v16.md#statement) | Positive reversal and full-degree domain. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and full coefficient rank only. |
| [Finding](#finding) | [Rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the full-rank comparison. |
| [Finding](#finding) | [C0910 v8 prime divisors](../../claims/Yin_C_G0910_v8.md#sparse) | Earlier elementary argument for infinitely many primes of nonzero polynomial values. |
| [Finding](#finding) | [C0910 v8 realization](../../claims/Yin_C_G0910_v8.md#realization) | Trace coordinates, prescribed local class, exterior root and full power degrees, with changed irreducibility argument. |
| [Finding](#finding) | [Realization decision](../../claims/Yin_C_G0910_v8.md#decision-optimal-trace-sampling) | Selected earlier methods and review only. |
| [Finding](#finding) | [C0901 v393 determinant](../../claims/Yin_C_G0901_v393.md#subresultant) | Polynomial syzygy criterion for positive gcd degree only. |
| [Finding](#finding) | [Subresultant decision](../../claims/Yin_C_G0901_v393.md#decision-coordinate-moments-and-subresultant) | Selection of the determinant argument without the depth estimates. |
| [Finding](#finding) | [C0911 v1 reduction](../../claims/Yin_C_G0911_v1.md#digits) | Extraction of a unit factor, norm descent and strict reciprocity threshold. |
| [Finding](#finding) | [Reduction decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Adopted argument for existence of shrinking degree-preserving minima. |
| [Finding](#finding) | [C0231 v1 descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Formulas (17)–(19), degree decrease, unit and positive measure preservation. |
| [Finding](#finding) | [Descent decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Selected existence descent and self-review status. |
| [Finding](#finding) | [C0933 v6 comparison](../../claims/Yin_C_G0933_v6.md#labels) | Degree and measure caps, order growth and agreement on a fixed weight fraction only. |
| [Finding](#finding) | [Trace-label decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selected comparison scope only. |
| [Finding](#finding) | [C0147 v215 comparison](../../claims/Yin_C_G0147_v215.md#degree) | Larger representing degree and restriction to sufficiently large grids. |
| [Finding](#finding) | [Unit comparison decision](../../claims/Yin_C_G0147_v215.md#decision-compatible-cyclic-units) | Degree qualification only. |
| [Finding](#finding) | [C0917 v111 divergence](../../claims/Yin_C_G0917_v111.md#statement) | Condition (1) and first limit of (2) at prime two without corrections. |
| [Finding](#finding) | [v111 specialization data](../../claims/Yin_C_G0917_v111.md#data) | Empty selected subset, first assertion of (5), \(b'=j/2\) and fixed depth cap. |
| [Finding](#finding) | [v111 Euler list](../../claims/Yin_C_G0917_v111.md#identity) | Integral coefficients, squaring of negative occurrences and surviving exterior term. |
| [Finding](#finding) | [v111 omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) | Identically zero omitted term at the empty subset. |
| [Finding](#finding) | [v111 radial argument](../../claims/Yin_C_G0917_v111.md#radial) | Occupied ranks, common cost through twice the endpoint and order of choices. |
| [Finding](#finding) | [v111 fixed prime](../../claims/Yin_C_G0917_v111.md#prime) | Return to normalization by \(j\) for the uncorrected pair. |
| [Finding](#finding) | [v111 decision](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Adopted difference estimate and qualification on earlier mass. |
| [Finding](#finding) | [v24 radial input](../../claims/Yin_C_G0917_v24.md#statement) | Integer case of (1) at the occupied index with absolute constant. |
| [Finding](#finding) | [v24 decision](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Selection of the integer estimate. |
| [Finding](#finding) | [v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Signed reflection and single-measure interpolation in (2)–(3) only. |
| [Finding](#finding) | [v26 decision](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | Selection of reflection without a concentration hypothesis. |
| [Finding](#finding) | [v110 list](../../claims/Yin_C_G0917_v110.md#statement) | Signed conjugation-invariant exterior list with absolute depth restriction. |
| [Finding](#finding) | [v110 estimate](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime set, squaring, uniform constants and endpoint of (2). |
| [Finding](#finding) | [v110 single measure](../../claims/Yin_C_G0917_v110.md#single) | Scope of the reviewed single-measure implication and absence of an additional list. |
| [Finding](#finding) | [v110 decision](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selection of (2) only. |
| [Finding](#finding) | [v184 domain](../../claims/Yin_C_G0917_v184.md#statement) | Family (II) with \(a_0=j/2\), \(n_0=n\) and one prescribed level. |
| [Finding](#finding) | [v184 norm calculation](../../claims/Yin_C_G0917_v184.md#norms) | Degree cutoffs, signs and exclusion of equality and inversion under the involution. |
| [Finding](#finding) | [v184 conjugates](../../claims/Yin_C_G0917_v184.md#independence) | Equal-height argument and independence within that level. |
| [Finding](#finding) | [v184 decision](../../claims/Yin_C_G0917_v184.md#decision-tower-intersections) | Selection of these passages after the proof heading edit. |
| [Finding](#finding) | [v186 numerical inputs](../../claims/Yin_C_G0917_v186.md#hypothesis) | Two tuple lengths, constants and fixed exceptional equation. |
| [Finding](#finding) | [v186 reductions](../../claims/Yin_C_G0917_v186.md#statement) | Uniformity over the relative exponent and first assertion of (2) in v187's use. |
| [Finding](#finding) | [v186 conjugates](../../claims/Yin_C_G0917_v186.md#inputs) | Common height and the corrected real height bound for every nontrivial monomial. |
| [Finding](#finding) | [v186 total mass](../../claims/Yin_C_G0917_v186.md#grid-mass) | Prescribed full power and order of limits in (4). |
| [Finding](#finding) | [v186 fixed curves](../../claims/Yin_C_G0917_v186.md#curves) | Uniform nonvanishing for each fixed equation at repetition parameter one. |
| [Finding](#finding) | [v186 coordinates](../../claims/Yin_C_G0917_v186.md#coordinates) | Edge root, Laurent change and inverse height bounds. |
| [Finding](#finding) | [v186 fiber](../../claims/Yin_C_G0917_v186.md#interpolation) | Dimension, strict saving, lower degree of the auxiliary polynomial and nonvanishing. |
| [Finding](#finding) | [v186 triple application](../../claims/Yin_C_G0917_v186.md#triple) | Discriminant bound, excluded places and contradiction from (14). |
| [Finding](#finding) | [v186 four terms](../../claims/Yin_C_G0917_v186.md#intersection) | Nonzero coordinates, projective inverse and nonvanishing at the moving point. |
| [Finding](#finding) | [v186 common valuations](../../claims/Yin_C_G0917_v186.md#local) | One height loss and two radical savings, fixed tolerance before the limit. |
| [Finding](#finding) | [v186 counting](../../claims/Yin_C_G0917_v186.md#labels) | Distinct split ideals at the first point and the second order condition. |
| [Finding](#finding) | [v186 second moment](../../claims/Yin_C_G0917_v186.md#signs) | Ordered choices apart from equality and inversion. |
| [Finding](#finding) | [v186 decision](../../claims/Yin_C_G0917_v186.md#decision-repetitions-at-a-moving-grid) | Conditional coverage through the ordered second moment. |
| [Finding](#finding) | [Smy08 measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Full root product, height, Kronecker convention and bounded-degree finiteness. |
| [Finding](#finding) | [Smy08 nonreciprocal input](../literature/Smy08/Yin_U002.md#smy08-u002) | Scope of the survey statement invoked in the reduction. |
| [Finding](#finding) | [Smy08 threshold](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Section 5.1 (15), strict use and reversal convention. |
| [Finding](#finding) | [Smy71 original](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Theorem on p. 169 for the nonzero nontorsion endpoint. |
| [Finding](#finding) | [Con26d](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic factorization and monic Eisenstein criterion with the recorded correction. |
| [Finding](#finding) | [Con26d Theorem 2.1](../../literature/pdf/Con26d--author.pdf#page=2) | Printed pp. 2–3, scalar multiples and the leading coefficient argument. |
| [Finding](#finding) | [Con26d Theorem 4.1](../../literature/pdf/Con26d--author.pdf#page=3) | Printed pp. 3–4, monic translation and constant term condition. |
| [Finding](#finding) | [MT06 Theorem 2](../../literature/pdf/MT06.pdf#page=3) | Article identification and Schur's theorem with its elementary proof on printed p. 251. |
| [Finding](#finding) | [Hun74 Corollary III.2.26](../../literature/pdf/Hun74.pdf#page=158) | Rendered p. 132, simultaneous integer congruences for the two coprime squares. |
| [Finding](#finding) | [Hun74 finite fields](../literature/Hun74/Yin_U006.md#hun74-u006) | Arithmetic Frobenius and its fixed field. |
| [Finding](#finding) | [Sut21c](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Lecture 6, Theorem 6.14, p. 9, integral basis, split prime ideals and residue degrees. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Absolute height on extensions and integer ideal valuations with norm weights. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, boundary zeros and integrable logarithms for the grid comparison. |
| [Finding](#finding) | [Sch73 with Sch75](../literature/Sch73/Yin_U001.md#theorem-2) | Theorem 2, first case and corrected exponents. |
| [Finding](#finding) | [Sch73 linear case](../literature/Sch73/Yin_U001.md#linear-height) | Positive height floor for nonzero real monomials different from both signs of one. |
| [Finding](#finding) | [MV73](../literature/MV73/readme.md#edition) | Recorded statement of Theorem 2 (1.10), printed pp. 120–121, applied at length \(n^2h\). |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Revision of relative Theorem B in family 383 as identified by the source unit. |
| [Finding](#finding) | [Ope26u equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Unrestricted absolute degree, relative bound one, exceptional equation and uniform constants. |
| [Finding](#finding) | [Ope26u normalization](../literature/Ope26u/Yin_U001.md#normalization) | Projective height, unequal integer orders and a single degree divisor. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | Existing external acceptance and limits, without further verification of the external proof. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | MT06 article identity and keys for the cited classical and external sources. |
| [Finding](#finding) | [R1801](Yin_R_G1801_v1.md#finding) | Independent finite-place, archimedean and pair arguments for v183, compared with the current text. |
| [Finding](#finding) | [R1810](Yin_R_G1810_v1.md#finding) | Independent review of the factorization and mass estimates under the recorded conditional scope. |
| [Finding](#finding) | [R1814](Yin_R_G1814_v1.md#finding) | Independent review of v186 through the second moment under the stated numerical hypotheses. |
| [Finding](#finding) | [R1820](Yin_R_G1820_v1.md#finding) | Independent review of v187, both external specializations, sampling, fixed-prime limits and test (5). |
| [Finding](#finding) | [R1565](Yin_R_G1565_v1.md#finding) | Earlier field calculation and Mil20b v3.08, Propositions 3.53 and 6.2, at prime two and conductor \(2n\). |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Earlier independent grid inequalities and interpolation estimate checked against current uses. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation space and boundary of the rank comparison. |
| [Finding](#finding) | [R1245](Yin_R_G1245_v1.md#finding) | Prime-divisor argument and original realization, excluding the new choice of translated Eisenstein condition. |
| [Finding](#finding) | [R0562 v1510](Yin_R_G0562_v1510.md#finding) | Independent polynomial kernel argument for the first principal subresultant. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent reduction to reciprocal degree-preserving units below the strict threshold. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the existence descent, checked directly here. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | Scope of the single-order uniqueness comparison. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | Degree of the modified representative and limitation to the enlarged class. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Fixed-prime case of v111, earlier-mass qualification and digest of the selected v110 proof. |
| [Finding](#finding) | [R1763](Yin_R_G1763_v1.md#finding) | Later v111 proof digest and specialization with trivial corrections. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Reviewed integer radial inequality at a finite endpoint. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | Reviewed signed reflection and interpolation with the \(1/b'\) normalization. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Earlier single-measure result (2), with the separate-measure branch unused. |
| [Finding](#finding) | [R1803](Yin_R_G1803_v1.md#finding) | Equal-level multiplicative independence and the two involution exclusions only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and contract for context. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted gap and limits of a test of one method. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives, without a completion review. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common objective only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope of the full arithmetic observations. |
| [Finding](#finding) | [S8](../../strategies/Yin_S_G0008.md#signed-frobenius) | Original pair, sampled upper estimate and limits of the method for context. |
