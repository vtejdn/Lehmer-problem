---
author: Yin
---

# Independent review of the interval rank and volume theorem

## Finding

I found no mathematical gap in (1), its recurrence variant, the sequence consequence or the determinant and discriminant assertions in (9).
I reviewed the entire working version of [C345 v983](../../claims/Yin_C_G0345_v983.md#statement) for Sheng Yin at 2026-12-27T07:30 UTC.
The SHA-256 of the complete file was `E6A5437B2642694E60CCE08D840E12583DD1E29B1ED1E1CBA98A47666AD2F428`.
I was the delegated agent in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical inputs before consulting the fixed input decisions, earlier findings and source inspection records for the interfaces used below.
I received no proof development discussion or author defense.

### From the interval to the integral kernel

The initial restriction on \(c\) gives \(cd/\log(2d)\le\delta d/16\le M/16<k\).
The dependence on columns \(l,\ldots,t\) becomes (2) at indices \(a+t,\ldots,a+M-k+t\) with coefficients proportional to \(e_{t-j}\).
Since \(t<k\), the interval stays in \([a,b]\) and its length is \(M-k+1+t-l\ge M/2\).
A given rational recurrence can be cleared and made primitive on its original interval.
In both cases minimizing the order gives \(s\le M/16\), \(j_0\le\lceil(d+1)/2\rceil\le d\) and \(w\ge M/4-M/16\ge\delta d/8\).

Each selected product coefficient uses only indices in \([u,v]\).
For positive order each endpoint of \(D\) is invertible over \(\mathbb Q\), so the given consistent block extends uniquely in both directions.
Convolution with \(R\) commutes with the recurrence and the projected zeros contain \(m_0-j_0+1\ge s\) consecutive values.
Those zeros propagate both ways.
The remainder of \(R\) modulo \(D\) therefore annihilates the extension, and removing any initial power preserves annihilation by translation.
A nonzero remainder would contradict minimality on the same interval.
Primitivity gives an integral quotient by Gauss's lemma even for nonunit endpoints.
Conversely shifting (2) by \(0\le h<w\) covers the selected positions since \(u+j_0-1-h\ge u+s\) and \(v-h\le v\).
In order zero the interval is zero, \(D=\pm1\), and every multiplier qualifies.

### Lattice projection and the two blocks

Multiplication by \(P\) is injective, so the kernel basis in the image lattice is exactly the \(w\) shifts of \(PD\).
The coordinate image is free abelian by successive first-coordinate elimination.
Lifts of its integral basis together with the kernel basis generate by subtraction and are independent by projection.
Thus the basis change is unimodular even when the image has index greater than one in its saturation.
Removing the orthogonal components along the kernel leaves the projections of the lifts unchanged.
The projected volume is at most the residual volume by coordinate contraction and is at least one by an integral nonzero maximal minor and Cauchy–Binet.
The empty image basis contributes one.
Each later shift of \(P\) has a fresh leading coordinate one, proving both inequalities of (3).

The zero range \([u+s,v]\) is nonempty and avoids both surviving extreme terms of \(PD\).
Consequently \(u+s>0\), \(v<d+s\), \(\deg A<d\) and \(0\le\deg B=d+s-v-1<d\).
Also \(g\ge m_0-s+1\ge\delta d/4\) and \(g\ge w\), so the shifted lower block ends before the upper block starts.
For a monic multiplier \(R\) of degree \(i<w\), orthogonality gives the squared norm \(\int |R|^2(|A|^2+|B|^2)\,d\nu\).
The integral of the logarithm of the integrand is at least \(2m(R)+2h(A,B)\ge2h(A,B)\) by the root formula, including \(i=0\).
The logarithms are integrable even at common circle zeros by comparison with a nonzero polynomial and a constant upper bound.
The arithmetic mean thus bounds every squared distance below by \(\exp(2h(A,B))\).
Multiplication gives \(w h(A,B)\le\log V_d(P)\) and (4).

### Common factors and control before multiplication

Disjoint support and primitivity of \(PD\) give joint content one.
The primitive gcd \(G\) divides \(D\) since it divides \(PD\) and cannot contain \(P\) by degree.
Thus \(D_1\) is primitive with nonzero constant term, and \(A_0,B_0\) are coprime over the integers and have no common complex zero.
Subtracting \(m(G)\ge0\) proves (5).

C147 v199 (2) applies with \(8H/\delta\) to these two nonzero integer polynomials.
Its separation uses the first nonzero integer coefficient divided by the analytic denominator's value at zero.
The low-energy band and shift set bound the entropy of the rounded output strictly below the input entropy, and the discarded tails plus rounding cost less than the separation.
Both differences in the resulting relation are nonzero and their lengths are bounded independently of the degrees.

I checked the descent in C934 v12 starting at the short pair.
The reduced pair stays coprime on inverting \(z\), and this part of the proof uses no normalization of either constant term.
Lifting the support gives finitely many starting pairs with at most twice the presentation length in variables.
After division by the lifted gcd, the images are nonzero and a geometric common hypersurface would yield a rational common factor by multiplying distinct normalized conjugates.
A primitive common image factor of positive measure has a nonzero nontorsion root after a monomial shift, since an all-torsion primitive polynomial has measure zero.
The projection in the target dimension one is the identity.
The resulting common point lies on a component of codimension at least two, so BMZ07, Theorem 4.1, gives a nonzero character taking value one at that point with a norm bound depending only on the component.
Infinite order gives an exact relation in the kernel of the exponent map.
Passing the original lifted pair through the quotient by the primitive relation preserves both images and decreases rank with finitely many choices.
Hence the terminal gcd quotients have uniformly bounded lengths after substitution.
Integral coprimality forces the same Laurent multiplier of \(A_0,B_0\), including at integer primes.
Removing its content and signed monomial leaves a univariate monic cyclotomic product by the measure-zero characterization, with both lengths still bounded.

The countably many roots of unity each exclude at most one scalar \(\tau\), leaving a choice for which the full torsion divisor of \(C(A_0+\tau B_0)\) is \(C/C(0)\), with multiplicities.
The two integral lengths in (6) bound the support of the combination by \(2L\).
C147 v126 applies to complex coefficients by the pivot minors on torsion rows, the rational minimal-relation bound on their signed expansions and inclusion–exclusion on the successive multiplicity layers.
The resulting \(J_{2L}\) bounds the number of signed binomials even when terms cancel.
Both signs in the inverse cost at most \(d+1\) per factor modulo \(z^{d+1}\) because the rotations have modulus one and the exponents are positive.
Since \(|C(0)|=1\) and both reduced degrees are below \(d\), truncation recovers all coefficients and proves (7).

### The extra factor and the uniform gap

For every root \(x\) of \(D_1\), the nonzero constant term gives \(x\ne0\) and the equation with coprime entries gives \(B_0(x)\ne0\).
At places with \(|x|_v>1\), division by \(x^n\) gains \(n-\deg A_0=g+\deg G\ge g\).
At other places direct evaluation of \(B_0\) suffices.
Hence
\[
 \log |B_0(x)|_v \le {\bf 1}_{v\mid\infty}\log Y-g\log^+|x|_v .
\]
Finite places use integrality and the ultrametric inequality, including every place above a divisor of the leading coefficient.
With local degree weights divided by the field degree, the left side sums to zero and the infinite weights sum to one.
Thus \(g h(x)\le\log Y\).
For a primitive irreducible factor of degree \(q\), the \(q\) conjugate heights sum to its total logarithmic measure including the leading coefficient.
Counting each occurrence uses at most \(s\) roots, and a primitive constant costs zero.
This proves (8) with no scalar or multiplicity left over.

The nonzero integer polynomial \(CPD_1\) has at most \(2L\) terms even if the multiplied blocks overlap.
Its measure is \(m(P)+m(D_1)\), positive whenever \(m(P)>0\).
DS17, Theorem 2, therefore supplies a gap for this entire product.
All bounds through \(L,J_{2L},\epsilon_L\) depend only on \(\delta,H\) under the initial cutoff on \(c\).
Since \(\log(d+1)\le\log(2d)\) and \(\log(2d)\ge\log 2\), the final positive choice of \(c\) makes (8) at most \(\epsilon_L/2\) for every \(d\ge1\).
This gives the claimed \(\eta\) and excludes every qualifying interval eventually on the stated shrinking sequence by the same uniform constants.

### Determinant, sources and limits

For \(B=M_d(P)\) the last \(d\) rows form a unit triangular block and the first \(d\) columns of \(W\) form an invertible Vandermonde block by separability.
For a right inverse \(S\) of \(W\), multiplying the stack of \(W\) and a row selector \(E_J\) by \([S\ B]\) gives diagonal blocks \(I,E_JB\) and upper right block zero.
The last-row choice therefore gives \(|\det[S\ B]|^2=1/|\operatorname{disc}P|\).
Summing squared complementary minors with complex conjugation proves the identity in (9), including degree one.
Bounding each row by \(\sqrt{2d}\max(1,|\alpha_i|)^{2d-1}\) gives the displayed upper bound without an annulus assumption.
After division by \(d\) this costs at most \(\tfrac12\log 2+\tfrac12(\log d-d^{-1}\log|\operatorname{disc}P|)+(2-1/d)m(P)\).
The dual determinant comparison supplies context only.

I found the cited source evidence adequate for these uses.
I checked the interfaces against the recorded editions and the relevant earlier checks, including [R1948](Yin_R_G1948_v1.md#finding) on Gauss's lemma, the bounded character and Boyd's factorization and [R0562](Yin_R_G0562_v236.md#finding) on the field and dimension hypotheses.
I used Den09 for the circle integral and Smy08 for the absolute height normalization.
I accepted the established external statements at the recorded scope without independently auditing their original proofs.
The elementary discriminant lower bound still allows a term \(\tfrac12\log d\) in the normalized upper bound.
The theorem supplies neither a uniform volume bound nor a suitable interval for unrestricted inputs.
This finding covers the intermediate claim only and makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question and method](../../claims/Yin_C_G0345_v983.md#origin) | I checked the roles of the two separated blocks and of the additional factor. |
| [Finding](#finding) | [Interval theorem](../../claims/Yin_C_G0345_v983.md#statement) | I checked the hypotheses, both alternatives in (1), the recurrence version, the uniform sequence consequence and the sufficient discriminant condition. |
| [Finding](#finding) | [Recurrence and kernel](../../claims/Yin_C_G0345_v983.md#kernel) | I checked the reversed dependence, interval endpoints, least order, bilateral propagation, zero order and integral divisibility. |
| [Finding](#finding) | [Lattice and block volumes](../../claims/Yin_C_G0345_v983.md#volume) | I checked the basis change, projection, block separation, integrability and the distance bounds (3) and (4). |
| [Finding](#finding) | [Common factors and length](../../claims/Yin_C_G0345_v983.md#length) | I checked primitive reduction, descent from a short presentation, the full torsion divisor and the truncation in (5) through (7). |
| [Finding](#finding) | [Cost of the extra factor](../../claims/Yin_C_G0345_v983.md#factor) | I checked (8) at all places, conjugates, multiplicities, the whole sparse product and the order of the constants. |
| [Finding](#finding) | [Exact determinant](../../claims/Yin_C_G0345_v983.md#roots) | I checked the identity, the row bound in (9), degree one and the scope of the discriminant estimate. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I used the record for Section 1 of the v1 preprint for Haar probability, integrable logarithms and the one-variable root formula. |
| [Finding](#finding) | [C934 v1](../../claims/Yin_C_G0934_v1.md#identity) | I used Gauss's lemma and localization for integral quotients, primitive products and Laurent coprimality. |
| [Finding](#finding) | [Kni14 edition](../literature/Kni14/readme.md#edition) | I checked the recorded convention of v3, equation (1), for integer lattice volumes and complex Gram matrices with the first factor conjugated. |
| [Finding](#finding) | [C147 v199 pair estimate](../../claims/Yin_C_G0147_v199.md#height) | I checked (2) for arbitrary nonzero integral entries of joint height at most \(8H/\delta\). |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked the coefficient separation with real Taylor coefficients and unrestricted initial zeros. |
| [Finding](#finding) | [Digit estimates](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the second and fourth moment bounds and the choice of digit range before the energy tolerance. |
| [Finding](#finding) | [Shift set](../../claims/Yin_C_G0147_v199.md#supports) | I checked the finite growth and low-energy band estimates independently of the exponents. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | I checked the entropy deficit and the restored tail bound that force a short presentation. |
| [Finding](#finding) | [C934 v12 common factors](../../claims/Yin_C_G0934_v12.md#proof) | I checked the entry to the descent with an existing short pair and coprimality in the integral Laurent ring. |
| [Finding](#finding) | [Detection of a root](../../claims/Yin_C_G0934_v12.md#projection) | I checked the identity projection in one variable and the primitive positive-measure condition. |
| [Finding](#finding) | [Bounded relation](../../claims/Yin_C_G0934_v12.md#relation) | I checked the lifted gcd, geometric codimension and the character relation for the presenting pair. |
| [Finding](#finding) | [C345 v236 character input](../../claims/Yin_C_G0345_v236.md#source) | I checked the untwisted specialization of BMZ07, Theorem 4.1, for each geometric component. |
| [Finding](#finding) | [Termination and normalization](../../claims/Yin_C_G0934_v12.md#termination) | I checked finite branching, the rank drop, the integral common multiplier and the removal of its content and Laurent unit. |
| [Finding](#finding) | [C147 v126 constants](../../claims/Yin_C_G0147_v126.md#coefficient) | I checked the nondecreasing choice of the bounds indexed by support size. |
| [Finding](#finding) | [C147 v126 torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | I checked the complex sparse input, signed binomials and all multiplicity layers of the normalized divisor. |
| [Finding](#finding) | [C262 v2 rational relations](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the prime-power and square-free grouping argument for the signed determinant blocks, including repeated roots. |
| [Finding](#finding) | [C904 v279 conventions](../../claims/Yin_C_G0904_v279.md#statement) | I checked the field degree, complex embeddings and finite prime weights for the scalar height and product formula. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the v2 normalization for primitive nonmonic minimal polynomials and the sum over conjugates. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | I checked the audited statement of Theorem 2 of the v2 preprint for the entire nonzero integer product with at most \(2L\) terms. |
| [Finding](#finding) | [C147 v228 determinant](../../claims/Yin_C_G0147_v228.md#proof) | I used the selector argument for (5) with monicity and distinct roots and checked its discriminant normalization. |
| [Finding](#finding) | [C904 v283 comparison](../../claims/Yin_C_G0904_v283.md#statement) | I checked the comparison with the discriminant term of (2) under its recovery hypothesis solely as context. |
