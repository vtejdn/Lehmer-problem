---
author: Yin
---

# Independent review of the trace bound for signed paths with periodic block lengths

<a id="finding"></a>
## The multiplicity bounds and their exceptions

At 2026-12-29T22:53 UTC I found all statements and proofs in [C989 v5](../../claims/Yin_C_G0989_v5.md#statement) supported at their stated scope.
I reviewed the whole file before assessment at SHA-256 `BE455A4D052BE3664637BE428088B5A23214535ECDC9E5588C154DC98192A4CC` as an isolated agent for Sheng Yin with no role in its development or repair.
I reported initial findings from the fixed text before consulting dependency decisions or prior reviews.
I then checked the relevant arguments, source records and the scope of the selected findings on those inputs.
I found no unresolved mathematical premise or missing substantive attribution.

### Traces and measure

The blocks agree with v2 even at length two and on both sides of a join.
I checked the endpoint determinants by restoring the last diagonal in the recurrence, which adds \(h_m q_{m-1}\) and leaves \(t u_{m-1}\).
For \(|t|\ge2\) consecutive moduli of the \(u_k\) increase by at least one.
Thus both endpoint rows have absolute sum at most one and nonzero left coefficient, making either output strictly smaller than the positive endpoint maximum on the leftmost block attaining it.
This excludes the boundary too.
Distinct traces have disjoint lifts and each pair has two distinct members.
The inequality \(\big||\alpha|-|\alpha|^{-1}\big|<2\) gives the required radius bound.

The internal contribution of a block to \(\operatorname{tr}(J^2)\) is \(2m-4\), and each join adds \(2b\).
Subtracting \(2d\) therefore gives (4) with algebraic multiplicities even for a defective matrix.
Gauss's lemma makes the primitive integral factors of a monic polynomial monic up to sign, so reduction preserves the degree of the factor carrying \(K_0\).
Each squarefree layer has positive degree, and its distinct roots allow the ordered distance calculation in C147 v225 (21) across different irreducibles as in v259 (12).
For damping \(\exp(-2/N_i)\) the diagonal contributes at most \(N_i\log(2N_i)\) and the ordered pairs incur a total damping loss of \(N_i-1\).
The second term has weight \(\exp(-4/N_i)/2\), and the negative logarithm of the absolute discriminant is nonpositive even in degree one.
Reflection back to \(\alpha^2\) costs at most \(4(1+\sqrt2)^2\log^+|\alpha|\) per root.
The layer degrees sum to \(2d\), giving the coefficient \(2\mathrm e^2\) by Cauchy–Schwarz.
Concavity and monotonicity justify every real \(K_0\le L\le d\), and the split at \(24\mu=r\) yields the second bound in (1).

If \(d/r\) stays bounded and \(\mu=o(d)\), dividing (1) by \(d\) excludes any subsequence with \(K_0/d\to0\).
An irreducible factor of multiplicity \(K_0\) has degree at most \(2d/K_0\) and logarithmic measure at most \(\mu/K_0\).
Bounded roots give finitely many possible monic integral factors.
A recurring one has logarithmic measure zero by \(\mu/K_0\to0\) and nonzero constant term by \(P(0)=1\), so Kronecker applies.

### The two ranges of the power of two

In characteristic two the continuant recurrence gives the four entries with the stated deletion order, and division recovers the last letter even for a singleton.
Both surrounding matrices remain fixed as the number of periods varies.
The quadratic for \(\lambda\) has no rational root by integrality of a root and its inverse.
The Laurent iteration lowers the degree of successive differences by \(2p\), and the leading terms of \(a_1^2\) and \(Ta_0a_1\) cancel.
Thus \(0<h\le2B\), and the two initial values give (5), also when \(s=0\) or \(n=0\).

For maximal \(q\), the derivative criterion follows by writing \(y\lambda=(yT)(\lambda/T)\) in the basis \(1,\lambda\), since \(\lambda/T\) is a square.
With \(S_j=\lambda^j+\lambda^{-j}\), the numerator for \(U^q\) is \(a_1^2 S_c+a_0^2 S_{c-2}\).
Its degree is at most \(2B+cp\) even at \(c=0,1\), and \(h+cp>0\) prevents vanishing.
Taking \(q\)-th roots after cancellation bounds both degrees of \(U\) by \(3B\).
The logarithmic derivative is therefore rational and nonzero with numerator degree at most \(p+6B\).

At each monic irreducible the order identity is \(qw=2m+2\operatorname{ord} T-\operatorname{ord} N\).
For \(w>2p\) the norm forces \(x\) to be a unit and the two terms in \((x+1)^2\) have orders at least \(w\).
Since \(x'=Yx\), this gives \(w\le14B+2\), which covers \(w\le2p\) as well.
Hence \(m\le B+q(7B+1)\le17B^2\) for \(q\le2B\).
Separability turns these orders into root multiplicities over the algebraic closure.

For \(q>2B\) any nonconstant reduced denominator of the rational \(q\)-th power in (5) would have degree at least \(q\).
The monic equations and finite module argument thus give integral units.
The trace of \(R^p\lambda^{-h}\) is polynomial and vanishes at infinity, forcing (7) in characteristic two.
The degree divisibility gives even \(h\) and odd \(\ell\), since even \(\ell\) would give \(q\le2g\).
The multiplicative group of the Laurent field has no nontrivial torsion, so the Bézout construction gives both powers of \(y\) and a monic \(H\) of degree \(g\).
Equation (8) follows by squaring, and \(\gcd(k,\ell)=1\) excludes a common zero of \(U_0,U_1\) over nonzero values of \(H\).
At \(H=0\) the two indices have opposite parity.
This proves polynomiality of \(F\) without dividing at any special value.

### Matrices and words

The reduced denominators of \(V_i/U_i\) have strictly increasing degree on each parity, so coefficient comparison in (9) works even on the required subsequence.
The determinant identity compares three coefficients.
Direct multiplication gives \(C L_\delta+L_\delta C\) with zero diagonal and both other entries \(t+1+\delta\).
The product rule removes internal terms and each complete block supplies two ones.
For even \(j_i\), the derivative of \(V_i\) vanishes and that of \(U_i\) is proportional to \(U_i\) with coefficient independent of \(i\).
The upper left equation forces equal off-diagonals of \(X\).
Their product is one, so each equals one and the upper right equation gives (11).
Coprimality now clears all denominators of \(W\).
Its off-diagonal degrees are below \(f\), so the trace fixes \(f\) and the matrix recurrence gives (12).

After removing the final \(f\) letters, the lower entry of the term involving \(V_i\) reaches degree \(\deg U_i\) precisely for \(f=g\).
This gives exactly the claimed first column, including the empty suffix for \(f=0\).
Unimodularity makes the column primitive, and the upper degree restriction rules out any nonzero polynomial shear of the second column.
Inserting a zero between copies contradicts the different required parities of an outer and an interior run of ones, or gives only zeros.
Consequently \(u=s>0\), and \(q\mid 2d\) with \(q>2B\) implies \(2^{v_2(d)}>B\).

For the remaining matrix the two facing letters toggle.
At \(g=1\) interior letters toggle twice and only a single block could result, contrary to growth in the number of blocks as \(i\) increases.
For \(g\ge2\) the untouched outer runs and interior runs recover complete blocks, with even \(g\) forced for an all-ones word.
A single block is again impossible.
The toggles merge exactly the stated neighboring blocks, and (8) supplies the polynomial identity.
These are necessary conditions for violation of (3).

### Truncation, examples and evidence limits

For a complete-block prefix the inverse of the remaining matrix has upper left degree \(p-s-2>s-p\), including a remainder of two vertices.
Thus \(\deg N=2p-2\), incompatible with \(h=2s\).
This proves (2) with arbitrary signs and any starting phase.
For \(K=o(d)\) and bounded \(d/r\), the correction in (1) is \(o(d)\).
This gives the positive lower limit for \(p=o(\sqrt d)\).
For \(B=o(\sqrt d)\), an infinite subsequence of nonexceptional paths would also satisfy \(\liminf\mu/d>0\) along that subsequence, contradicting \(\mu=o(d)\).
Bounded \(p\) leaves only finitely many shorter paths, giving a gap for positive measures while allowing zero.
Without bounded \(d/r\), the estimate \(r\ge d/p\) gives the stated comparison for \(p^4\log d=o(d)\).

For \(4,2,4\) both endpoint cofactors are \(t^3-t^2-2t+1\).
The central determinant after elimination is \((t-c/a)^2\) for either sign, giving the displayed factors and second moment \(-8\).
For \(101101\) the central split gives \(F=(t^3+t)^2+(t^2+t+1)^2\).
Symmetry and (12) then give \(Fu_n(F)\), and \(u_{2a+1}(x)=xu_a(x)^2\) shows that doubling the copy count squares this polynomial over the binary field.
This example establishes high multiplicity after reduction only.

I accepted the source statements at the passages recorded below after checking applicability, without reopening the original books or papers or auditing Kronecker's original proof.
The prior reviews confirm the selected scopes of the dependencies.
The research history, unrestricted mixed lengths beyond the stated conclusions and Task completion lie outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0989_v5.md#origin) | Connection between the second moment and multiplicity, with the research narrative used only for context. |
| [Finding](#finding) | [Trace bound](../../claims/Yin_C_G0989_v5.md#statement) | Every positive finite block count, lengths at least two, independent signs, full range of L in (1) and the fixed cyclotomic factor on a subsequence. |
| [Finding](#finding) | [Periodic lengths](../../claims/Yin_C_G0989_v5.md#periodic) | Consecutive complete blocks in any phase, (2), both regimes for growing periods and the positive gap for bounded period size. |
| [Finding](#finding) | [Arbitrary ends](../../claims/Yin_C_G0989_v5.md#ends) | Every nonnegative repeat count with positive total length, (3), all three necessary conditions and eventual necessity for the specified sequences. |
| [Finding](#finding) | [Second moment](../../claims/Yin_C_G0989_v5.md#trace) | Multiplicities, (4), squarefree layers, reflection, constants, concavity and the finite choice of a recurring factor. |
| [Finding](#finding) | [Period matrix](../../claims/Yin_C_G0989_v5.md#transfer) | Word uniqueness, two fixed ends, Laurent embedding, conjugation, degrees and (5). |
| [Finding](#finding) | [Small powers](../../claims/Yin_C_G0989_v5.md#power) | Maximal power, derivative kernel, rational degree and order estimates at every irreducible, and (6). |
| [Finding](#finding) | [Common powers](../../claims/Yin_C_G0989_v5.md#dependence) | Integrality, (7), parity, construction of H, coprimality including zero and (8). |
| [Finding](#finding) | [Matrix recovery](../../claims/Yin_C_G0989_v5.md#differentiation) | Independence on either parity, determinant comparison, product differentiation, polynomial entries, degrees and (9)–(12). |
| [Finding](#finding) | [Word recovery](../../claims/Yin_C_G0989_v5.md#words) | Suffix division, empty word, both join matrices, singleton and all-ones cases, merged lengths and exceptional factorization. |
| [Finding](#finding) | [Truncation](../../claims/Yin_C_G0989_v5.md#truncation) | Backward recurrence, degree contradiction, both constants in (2)–(3) and asymptotic implications of (1). |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0989_v5.md#examples) | Both choices of central sign, lifts, binary palindrome and multiplicity for a power of two copies. |
| [Finding](#finding) | [C989 v2 paths](../../claims/Yin_C_G0989_v2.md#statement) | Same path convention and strict complex spectral bound. |
| [Finding](#finding) | [C989 v2 minors](../../claims/Yin_C_G0989_v2.md#endpoints) | Endpoint restoration and inverse entries, including the two length-four eliminations. |
| [Finding](#finding) | [C989 v2 maximum](../../claims/Yin_C_G0989_v2.md#maximum) | Strict contradiction for modulus at least two with arbitrary signs. |
| [Finding](#finding) | [C147 v259 energy](../../claims/Yin_C_G0147_v259.md#statement) | Positive Fourier modes with weight reciprocal to the index only. |
| [Finding](#finding) | [C147 v259 root measure](../../claims/Yin_C_G0147_v259.md#rank) | Definition after (8) of the sum of reflected Poisson probabilities including boundary atoms. |
| [Finding](#finding) | [C147 v259 product](../../claims/Yin_C_G0147_v259.md#product) | Equation (12) for a squarefree product at smoothing parameter reciprocal to its degree. |
| [Finding](#finding) | [C147 v225 reflection](../../claims/Yin_C_G0147_v225.md#smoothing) | Reflected parameter in (17) and the Poisson coefficients. |
| [Finding](#finding) | [C147 v225 discriminant](../../claims/Yin_C_G0147_v225.md#discriminant) | Pairwise proof of (21), damping, distinct roots across factors, integral discriminant and degree one. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, p. 322, total logarithmic measure and Kronecker for a monic irreducible with nonzero constant term. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, applied to primitive integer factors after clearing denominators. |
| [Finding](#finding) | [R2772](Yin_R_G2772_v1.md#finding) | Prior coverage of the v2 path convention, minors and maximum argument. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Prior coverage of v259 (12) for the full squarefree product and its use of v225 (21). |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Prior coverage of the reflected distance calculation and discriminant in v225 (21). |
