---
author: Yin
---

# Cyclotomic orders and degrees in a coprime polynomial sum

<a id="finding"></a>
## Scope and conclusion

On 2026-12-29T06:56 UTC I completed an independent review for Sheng Yin of the [statement](../../claims/Yin_C_G0933_v221.md#statement) and full argument of C933 v221.
The estimates and the separate effective test hold for pairwise coprime nonzero integer polynomials \(A+B=C\) with each logarithmic measure at most \(M\) and \(t\ge1\) distinct nonzero nontorsion roots in the product.
All constants in (1) and (2) may depend on \(M\) and the chosen positive exponent loss.
The effective test also works for \(1\le t\le t_0\) with \(t_0\) fixed.
At \(t=0\) the displayed monomial example has unbounded degree.

I was an isolated reviewing agent with no role in the proof's development.
I first read the fixed proof and necessary mathematical inputs, then reported my initial finding before consulting dependency decisions and the detailed external evidence for the relative theorem.
The initial file had SHA-256 `F9B59D7EE4A299EBC5FAD4E6DD657943230FE3B9A469C29A97D0C1D01F45578D`.
I rechecked the file with SHA-256 `9D69BB1D1019A49CC38EE987D79E15BA466A9340DF97A6973CAF9CD3B4EAE85C` and verified that reversing the clarification in the [scope paragraph](../../claims/Yin_C_G0933_v221.md#limits) recovers the first digest.
It makes explicit the positivity already required in the statement and effective argument.

### The valuation estimate

For \(r=\deg F_0\), the finite pole sum of \(\alpha\) multiplied by \(r\) equals \(r\log a\), the leading coefficient term in the logarithmic resultant formula.
At each pole \(v(F_0(\alpha))\ge r v(\alpha)\).
At unit places the monomials disappear from the valuation of \(B/C\), so the remaining difference costs at most the sum of the two nonnegative valuations of the residual parts.
Coprimality gives \(\lvert b_n-c_n\rvert=b_n+c_n\).
In the squarefree product \(W\) all discarded discriminants and resultants have absolute value at least one.
The factor from its leading coefficient restores the full measure in Hadamard's bound, even for unequal degrees.
The resulting \(O_M(t\log(3t))\) bound for the unweighted resultant sum costs at most two further factors of \(\log^3(3t)\), one for multiplicities and one for \(1/\mu\).
The content contributes at most \(2Md\) before division by \(\mu\), which suffices alone for constant residual parts.

For nonunits the positive weights of cyclotomic values come only from unit places.
The modified basis elements are integral also at poles by dividing \(P(\alpha)=0\) by \(\alpha^{d-i}\).
The triangular determinant factor squared is \(a^{2(d-1)l}\), exactly the missing contribution to \(\exp(2l(d-1)\mu)\).
This includes \(d=1\), where the basis needs no modification and \(\mu\ge\log 2\).
For the triple with \(x=\xi^{-1}\alpha^k\) the height is at least \(kh\), and the combined support of zeros and poles costs at most \(2h\) per twist by the product formula for \(\alpha\).
The contacts away from primes over \(q\) are disjoint, and the sum of residue degrees above a prime of \(K\) is at most \(l\).
Thus the new relative error is \(O(1/k)\).
The field cost divided by \(\varphi(N)h\) is at most \(N^{-5\rho/8+o(1)}\) for each fixed theorem tolerance, using \(d\le N^{1-\rho}\) and the lower bound on \(\mu\).

The unwanted divisors have total degree \(k\varphi(q)-\varphi(N)=o(\varphi(N))\), and their aggregate length error \(N^{o(1)}\) is negligible against \(\varphi(N)h\).
Taking the lower limit before sending the tolerance to zero gives the stated uniform equivalence.
The weight of simple primes of exact order \(N\) is at least \(2R_K^+-L_K^+-\log N\) for the value \(\Phi_N(\alpha)\).
Retaining those disjoint sets and subtracting the discarded mass gives (3) simultaneously for every finite signed sequence, since the relative errors are uniformly small for all \(N\ge T\).
Smaller indices have no support there.

### Sampling and degree

The Fourier tail is bounded by \(2/((N^2+1)\lvert1-\xi^j\rvert)\le1/N\) throughout \(1\le j\le J<N\).
The only exact zero frequencies at positive \(k\) have \(jm=k\).
For either sign a nonzero frequency divisible by \(q\) in the block starting at \(H\) forces \(q\le3JH\).
This absorbs the extra one in the count \(2JH/q+1\), and \(jm\le N^3\) justifies the divisor maximum.
The two signs cancel the factor \(1/2\) in this error bound.
The average at \(k=0\) bounds the constant by \(E\), giving the bound \(4kE\) before inversion and (7) after dividing by \(L>0\).
The bracket is \(N^{o(1)}\), so moving a sufficiently small power of \(N\) to the left gives every claimed positive exponent loss.

When just one term has nontorsion roots, (5) with constant residual parts and \(\varphi(n)=n^{1-o(1)}\) gives \(J\ll_{M,\eta}d^{1+\eta}\) if a cyclotomic factor occurs in the other two terms.
Its highest index has nonzero exponent after divisor inversion by coprimality.
Their quotient is one on each higher primitive orbit in the first term.
If both are monomials, equality at a torsion point forces a signed monomial quotient and precludes a nonzero nontorsion root of their nonzero difference.
With nontorsion factors in two terms, the two applications of (5) cover every high index and give \(n^{1-o(1)}\ll_M t\log^7(3t)\) there.
The derivative determinant is nonzero by coprimality and nonconstancy in characteristic zero, and vanishes to order at least \(r-1\) at each root of multiplicity \(r\).
Hence \(D\le R-1\), allowing one zero root.
Taking \(\eta\) so small that \(2(1+\eta)^2\le2+\varepsilon\) suffices for both degree estimates, with the factor \(t\log^7(3t)\) retained in (2).
The strict record in the special case is irreducible by minimality, so its multiplicity leaves \(t=d\).

### Effectivity and sources

Principalizing the denominator by a root of a generator of its principal power gives coprime integral numerator and denominator in the extension.
Stewart's degree remains the degree of their ratio.
At the primitive prime both are units, and the injection of residue fields preserves the order of the reduced ratio.
No smaller cyclotomic index can contribute at that prime, so equality of \(B(\alpha)\) and \(C(\alpha)\) forces a positive valuation of \((B_0C_0)(\alpha)\) there.
This proves (8) since \(J\) divides \(\mathrm N\mathfrak p-1\) and (4) bounds the norm by the absolute resultant.
Voutier's bound and the degree-one estimate give the stated finite lists, and the explicit divisor bound makes the bracket in (7) grow at most as \(O(\sqrt N\log(2N))\).
Thus (8), (7) and the derivative argument yield a finite search independently of the relative theorem, with exact comparisons available for an algebraic multiplicative cutoff.

I checked the cited mathematical interfaces and attributions against the source records and compared the retained Lean theorem declaration, height inequality, radical and field terms with the equal-field specialization.
Taking both fields equal to the twist field gives relative degree one, zero ramification charge and exceptional polynomial one for triples.
The constant precedes the field choice.
I use the recorded external verification of this theorem and the other cited external statements at their specified scopes.
I did not replay Lean, reprove the external theorems, run the finite search or repeat the author's literature search.
This review establishes no novelty, construction for shrinking records, or completion of the Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v221.md#statement) | All hypotheses, (1), (2), strict record specialization and zero exception. |
| [Finding](#finding) | [Valuations](../../claims/Yin_C_G0933_v221.md#valuation) | (3)–(5), signs, nonmonic resultants, multiplicities and constant cases. |
| [Finding](#finding) | [Nonunits](../../claims/Yin_C_G0933_v221.md#nonunits) | Integral lattice, poles, twist sum, error uniformity and simple orders. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v221.md#sampling) | (6)–(7), every frequency, truncation, constants and inversion for all orders. |
| [Finding](#finding) | [Orders and degree](../../claims/Yin_C_G0933_v221.md#orders) | Both root distributions, monomials, derivative proof and exponent choices. |
| [Finding](#finding) | [Effective test](../../claims/Yin_C_G0933_v221.md#effective) | (8), extension, descent, finite cutoffs and exact test. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0933_v221.md#limits) | Positive bounded root counts, prior method and limitations. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), positive measure, irreducibility and root count. |
| [Finding](#finding) | [Unit theorem](../../claims/Yin_C_G0933_v2.md#statement) | Normalizations and uniform assertion (1). |
| [Finding](#finding) | [Unit inputs](../../claims/Yin_C_G0933_v2.md#inputs) | Triple inequality and constant in (3). |
| [Finding](#finding) | [Size bounds](../../claims/Yin_C_G0933_v2.md#size) | Divisor growth, lengths and aggregate errors. |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0933_v2.md#twists) | Prime split, degree ratio, integral lattice and disjoint contacts. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Unwanted factors, uniform estimates and order of limits. |
| [Finding](#finding) | [Simple orders](../../claims/Yin_C_G0933_v2.md#simple) | Valuation one, bad primes and exact residue order. |
| [Finding](#finding) | [Unit comparison](../../claims/Yin_C_G0933_v3.md#statement) | Variation and largest-index consequence for a unit. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0933_v3.md#orders) | Disjoint supports and relative error for arbitrary signed exponents. |
| [Finding](#finding) | [Largest index](../../claims/Yin_C_G0933_v3.md#maximal) | Exclusion of high indices for a unit value. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0345_v707.md#resultants) | Product identity and Hadamard argument adapted to distinct nonmonic factors. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, finite part and absolute height. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 in degrees at least two, including nonintegral numbers. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic factorization, integrality, irreducibility and degrees. |
| [Finding](#finding) | [Relative theorem](../literature/Ope26u/readme.md#edition) | Family 383, specified revision and solution entry. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Triples, degree one over the base, uniform constants and zero charge. |
| [Finding](#finding) | [Projective conventions](../literature/Ope26u/Yin_U001.md#normalization) | Height and radical including zeros and poles of the twist. |
| [Finding](#finding) | [External verification](../literature/Ope26u/Yin_U001.md#evidence) | Recorded basis of acceptance and replay limits. |
| [Finding](#finding) | [Stewart](../literature/Ste77/Yin_U001.md#ste77-theorem-one) | Theorem 1, exact threshold, primitive ideals and ratio degree. |
| [Finding](#finding) | [Sutherland](../literature/Sut18/readme.md#discriminant) | Corollary 14.18 on finiteness of the ideal class group. |
| [Finding](#finding) | [Eberl](../literature/Ebe17/readme.md#edition) | Attribution of Mason–Stothers and derivative hypothesis. |
