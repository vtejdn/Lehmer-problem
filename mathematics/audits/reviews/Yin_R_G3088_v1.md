---
author: Yin
---

# Independent review of the common prime average in C1014 v2

## Finding

At 2026-12-31T09:32 UTC I found the full argument of [C1014 v2](../../claims/Yin_C_G1014_v2.md#statement) sound for both (1) and (2) under the stated hypotheses.
The working file had SHA-256 `48BA3D491C340471617590EAA53993996BB892CAD86FFCA59982B97496336769`.
The constants are absolute even when the coefficient field, the separate degree bound and the number of variables vary together.
In (2) the condition \(t\ge1\) requires vanishing on the unchanged grid.
This intermediate estimate gives no upper bound on the length of a multiple and makes no decision on the Lehmer problem.

Sheng Yin is the human record author.
I acted as a separate reviewing agent in a fresh context and had no role in developing the proof.
The delegation supplied the research scope, startup facts and a list of earlier adoptions.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld.
I then checked the applicable input decisions, earlier findings, the older proof passage following the decisions in C231 v1 and the source evidence at the interfaces used below.
I used no proposer dialogue, author defense, private material or earlier verdict on this candidate.

### Absolute constants and the reflected moments

The normalized integral in Den09 v1, §1, pp. 1–2 and the centered formula in Hay59, Part I, §1.2, pp. 3–4, (1.2) give the stated total measure.
The interior corrections cancel the negative logarithms in the constant term, and boundary zeros have integrable logarithms and zero correction.
The contribution \(\log|a|\) of the leading coefficient vanishes here by monicity.
The absolute logarithmic height is \(\mu/d\), as in Smy08.
The nontorsion unit of degree \(d\ge2\) meets the hypotheses of Vou96, author edition v1, p. 4, Corollary 2.
Consequently
\[
 N\le 1/u\le1/\mu<\tfrac12\log^3(3d).
\]
Thus \(N\to\infty\) forces \(d\to\infty\) and \(N\log(8N)/d\to0\) uniformly.

JY22, p. 2, Theorem 1.1, (1.3) gives \(\psi(2N)-\psi(N)=N+o(N)\).
The contribution of powers of exponent at least two is \(O(\sqrt N\log^2 N)\), since there are at most \(\sqrt{2N}\) possible bases and \(O(\log N)\) exponents per base.
Each remaining prime contributes at most \(\log(2N)\).
Choose \(u_0\le1/8\) sufficiently small to ensure \(N\log(8N)/d\le1\) and
\[
 q\ge \frac{N}{2\log(2N)}\ge\frac{1}{8u\log(1/u)} .
\]
Here \(N\ge1/(2u)\) and \(\log(2N)\le2\log(1/u)\).
Taking \(c_0=1/16\) gives \(L/d\le q/2\), which suffices for the deletion bound.

For \(1\le n\le L\), preservation of degree gives \(d\) distinct images \(y_\beta=\beta^n\).
The product of distances over ordered unequal pairs is the absolute discriminant of their monic integral minimal polynomial and is at least one.
Reflection outside the disk sends \(y\) to \(1/\bar y\).
For two exterior points the reflected distance is the original distance divided by the product of their moduli.
For a mixed pair the normalized distance equals the modulus of the kernel factor \(1-z_\beta^n\overline{z_\gamma^n}\).
The disk identity in the candidate handles both points on the same side, including equality on the boundary.
This argument also allows coincident reflected points when the original points are distinct.

With \(r=e^{-1/(4N)}\), the difference \(|1-rv|^2-r|1-v|^2=(1-r)(1-r|v|^2)\) is nonnegative.
The logarithm series converges absolutely even for boundary roots after this damping.
In the ordered sum the two radius terms contribute \(2(d-1)n\mu/d^2\), and the factor \(\sqrt r\) costs \((d-1)/(8Nd)\).
The diagonal costs at most \(\log(8N)/d\) since \(1-r\ge1/(8N)\).
Together these bound the weighted series by \(4/N\), using \(n\mu/d\le u\le1/N\).
The first \(4N\) weights are at least \(1/(4\mathrm e N)\), and the first weight itself is \(r\).
Thus the left side of (3) is at most \(16\mathrm e\) and the modulus in (4) is at most \(3/\sqrt N\).
The reflection in C904 v271 supplies context for this calculation.
The estimate here uses the whole damped series at the indicated radius.

### Masks and the one-variable estimate

The boundary square has Fourier coefficients \(1-|j|/(4N)\) for \(|j|<4N\).
The normalized Poisson kernel has coefficients \(r_0^{|j|}\) by the two convergent geometric series.
Convolving the boundary square with this kernel gives the claimed nonnegative function in the open disk, with the original square at radius one.
For independent roots the masked kernel mean equals
\[
 (\mathbb E b)^2+
 2\sum_{j=1}^{4N-1}(1-j/(4N))|\mathbb E b_\beta z_\beta^{nj}|^2 .
\]
Pointwise multiplication by \(b_\beta b_\gamma\in[0,1]\) can only decrease the kernel.
The unmasked mean is at most \(B=1+32\mathrm e\), and the combined weights through \(2N\) are at least one.
This proves (5) with bound \(B\).
For each \(y\) the indicator of \(\lambda_\beta\le y\) is a single mask shared by all frequencies.
The norm of the resulting vector after multiplication by \(j e^{-jy}\) is at most \(2N e^{-Ny}\sqrt B\) on \([N,2N]\).
Integrating gives \(2\sqrt B\) in norm, hence \(4B\) for (6), including \(\lambda_\beta=0\).

To test whether a pointwise masked estimate could be inferred, I took the uniform law on the \(M\)-th roots of unity with \(M>4N\) and \(n=1\).
The unmasked moments through \(4N\) all vanish.
Expanding \(b=(1+\Re z^N)/2\) gives \(\mathbb E b z^N=1/4\) from its constant contribution after multiplication by \(z^N\).
The proof uses only the square sum for such masks.

For \(a>b\) the logarithm of the modulus of \(D_a\overline{D_b}\) divided by \(j\) is \((a+b-2L)\ell_\beta\) outside and \((a+b)\ell_\beta\) inside.
Subtracting the radial logarithm of \(z_\beta^{a-b}\) gives exactly \(-\lambda_\beta\) in both cases.
Reversing the indices conjugates the product.
The unit norm gives \(\sum|\ell_\beta|=2\mu\), so the average error at \(j=1\) is at most \(2L\mathbb E|\ell_\beta|=4u\), also for a diagonal term compared with one.
The diagonal means are at least \(1/2\) and the off-diagonal moduli at most \(7/\sqrt N\).
Expanding the identically zero normalized evaluation of a complex multiple \(Y\) therefore gives
\[
 \sum_a |c_a|^2\le14N^{-1/2}\|Y\|_1^2 .
\]
For the prime average, Cauchy–Schwarz on the subset of \(q\) frequencies in (6) bounds each off-diagonal modulus by \(2\sqrt{B/q}\).
The diagonals are at most one.
Since \(q\le2N\), (8) holds with \(C=7\), as \(14\sqrt2+2\sqrt B<49\).
All sums over cross terms here are over ordered pairs, with total absolute coefficient weight at most \(\|Y\|_1^2\).

### Iteration, zeros and the field norm

Under the unrestricted product law, fixing the last \(t-1\) pairs and their normalizations leaves a multiple of \(P(X_1)\), possibly zero.
Each coefficient \(G_a\) before evaluation contains \(\prod_{i>1}P(X_i)\), with all remaining cofactor degrees at most \(L-d\), by taking the coefficient of \(X_1^a\) in \(P(X_1)H\).
After applying (8) conditionally, the triangle inequality in the remaining \(L^2\) space and \(\sum_a\|G_a\|_1=\|G\|_1\) give exactly \((7q^{-1/4})^t\) in (9).
This uses independence only for the unrestricted law and includes zero slices and \(L=d\).

Take a finite normal closure \(E\) over \(\mathbb Q\) containing \(K\) and all the roots.
The characteristic-zero splitting field facts in Mil22 apply to the product of \(P\) and defining polynomials for generators of \(K\).
Counting distinct roots at each successive adjunction gives \([E:K]\) extensions per embedding of \(K\), so the coefficient mean is unchanged even for nonnormal \(K\).
Every power orbit has \(d\) elements, and two intersecting orbits would agree.
Their sums of positive logarithms are \(p\mu\) for the respective exponents \(p\), so all \(qd\) samples are distinct and avoid the original roots.

At any surviving prefix one nonzero coefficient of the residual \(H\) in the later variables is a polynomial of degree at most \(L-d\) in the next variable.
Every excluded choice is a zero of that coefficient.
This bound can be attained by taking a product of \(L-d\) distinct linear factors at sampled points over \(E\), whose coefficients are integral.
The cofactor \(X_1-X_2\) when \(L>d\) also tests exclusions depending on the first choice, since the matching second point must be deleted.
The conditional bound applies in both cases.
It retains a proportion at least \(1/2\) at each step and ends with a nonzero scalar cofactor.
The other factors cannot vanish because the grids avoid the original orbit.

The conditional densities multiply to at most \(2^t\).
For a fixed embedding of \(E\), the coordinate permutation on roots transports every prefix and its allowed next choices bijectively.
The unrestricted mean of \(p L\log^+|\beta|\) is at most \(2Nu\), so each transported conditional mean is at most \(4Nu\le4\).
This gives a total radial cost of at most \(4t\) even if the choices are strongly dependent.

For each retained tuple, reduction in \(\mathcal O_E/p_i\mathcal O_E\) gives the claimed Frobenius identity since the coefficients of \(P\) are rational integers.
Dividing each factor separately by \(p_i\) gives an integral quotient even with repeated or ramified primes.
For each retained \(x=(\beta_i^{p_i})_{i=1}^t\) we therefore have
\[
  \left|N_{E/\mathbb Q}\left(\frac{G(x)}{\prod_i p_i}\right)\right|\ge1 .
\]
For each tuple, taking logarithms and dividing by \([E:\mathbb Q]\) gives
\[
  \mathbb E_\sigma\log|G^\sigma(\sigma x)|
        \ge \sum_i\log p_i\ge t\log N .
\]
Each summand in the embedding average uses the same embedding on all the entries and coefficients.
Integrating in the original law and subtracting the radial cost gives (11).
This avoids taking logarithms at deleted zeros or assuming that the normalization commutes with field embeddings.

Concavity applied on the transported support followed by the density bound and (9) costs \(2^{t/2}\) in norm.
Consequently
\[
 \mathcal L_K(G)^{1/t}\ge \frac{e^{-4}}{7\sqrt2}Nq^{1/4}
 \ge \frac{e^{-4}}{14\sqrt2\,8^{1/4}}\,
       \frac1{u^{5/4}(\log(1/u))^{1/4}} .
\]
This choice of \(c\) has no dependence on \(K,t,L\) or any coefficient degree.

### First restriction and the comparison

In C1014 v1 the monic division basis gives the integral expansion by sets of changed variables.
For a minimal set \(S\) of size \(t\) with \(A_S\ne0\), only its own summand can survive after fixing the unchanged variables on their original grids.
Indeed any other surviving set would be a proper subset with zero coefficient polynomial.
As \(L-d<d\), successive interpolation on grids of size \(d\) detects \(A_S\), and the changed factors are everywhere nonzero there.
Using the unchanged entries of a nonzero witness therefore produces the required nonzero integral cofactor over a splitting field.
The triangle inequality followed by equal multiplicities of the conjugates charges \(L\mu/d=u\) for each of the \(k-t\) unchanged entries.
The case \(k=t\) has zero cost.
The constant \(F=1\) has \(t=0\) and lies outside (2).

Now \(u<2\mu\) and \(L/d<2\), so both size conditions hold uniformly for sufficiently small \(\mu\).
This proves (2).
Taking \(t=1\) in (1) gives the scalar bound over every allowed field without reciprocity, and \(K=\mathbb Q\) gives it for \(\lambda_L(P)\).
The maximum of \(xe^{-ux}\) for \(x>0\) occurs at \(1/u\), so the ratio to the best single prime factor is at least \(c\mathrm e(u\log(1/u))^{-1/4}\).
It tends to infinity uniformly in this range of \(L\).

For the conditional application of C933 v35, bounded degree and \(M\le2\) give finitely many integer coefficient lists by the binomial bounds.
A strict decrease in the positive minimum at degree \(d\) below \(\log 2\) forces degree \(d\), a unit leading coefficient and, after excluding a removable zero root, a unit constant coefficient.
Additivity and nonnegativity exclude a proper factorization, and Smy71, p. 169 gives reciprocity eventually since \(e^\mu\) tends to one.
If \(A=\mathbb Q(\alpha^n)\) were a proper subfield of \(\mathbb Q(\alpha)\), all extensions of a fixed embedding of \(A\) would give the same modulus on \(\alpha\).
For the relative norm \(\gamma\), counting these extensions gives \(\mu=[A:\mathbb Q(\gamma)]m(\gamma)\) as in C231 v1, (17)–(19).
This gives a positive lower-degree competitor even in the equality case, contradicting strict decrease.
The scalar conclusion on such records is therefore justified.
The precise minimum for the remaining cofactor cases stays undetermined.

### Input evidence and limits

I checked the selected decisions for C1014 v1, C933 v35, C231 v1 and C904 v271 against the interfaces above.
After my initial assessment I compared the [grid argument](Yin_R_G3084_v1.md#the-grids-and-the-prime-factors), [specialization](Yin_R_G3084_v1.md#length-over-the-splitting-field), [record reduction](Yin_R_G1890_v1.md#records-and-the-variable-rank), [norm descent](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) and [reflection](Yin_R_G2177_v1.md#finding) with the earlier checks.
The frequency range, mask estimates, product law and transport in v2 were checked here independently.
I found the local source evidence sufficient for the cited statements and their applications, including the centered formula in Hay59 despite the display issue documented there.
I accept those inputs at the stated scope on the retained edition and passage evidence.
I did not re-audit the original source proofs or the numerical work in the external estimates.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1014 v2 · origin](../../claims/Yin_C_G1014_v2.md#origin) | I checked the single prime benchmark as motivation for averaging. |
| [Finding](#finding) | [C1014 v2 · statement](../../claims/Yin_C_G1014_v2.md#statement) | I checked the quantifiers, both inequalities, the scalar scope and the positive first restriction index. |
| [Finding](#finding) | [C1014 v2 · energy](../../claims/Yin_C_G1014_v2.md#energy) | I checked the prime range, height cutoff, discriminant, radial comparison and both moment bounds. |
| [Finding](#finding) | [C1014 v2 · weights](../../claims/Yin_C_G1014_v2.md#weights) | I checked kernel positivity, the uniform mask bound and the integral for varying radial weights. |
| [Finding](#finding) | [C1014 v2 · sample](../../claims/Yin_C_G1014_v2.md#sample) | I checked the exponents on both sides of the circle, the diagonal lower bound and the complex coefficient estimate. |
| [Finding](#finding) | [C1014 v2 · product](../../claims/Yin_C_G1014_v2.md#product) | I checked the conditional square means, coefficient slices and full iteration for arbitrary numbers of variables. |
| [Finding](#finding) | [C1014 v2 · choices](../../claims/Yin_C_G1014_v2.md#choices) | I checked extension multiplicities, orbit separation, the deletion count at each prefix and the conditional radial cost. |
| [Finding](#finding) | [C1014 v2 · lower](../../claims/Yin_C_G1014_v2.md#lower) | I checked repeated prime divisibility, the common norm, transported probabilities and the final constant. |
| [Finding](#finding) | [C1014 v2 · limits](../../claims/Yin_C_G1014_v2.md#limits) | I checked the specialization, uniform size conditions, diverging ratio and stated limits. |
| [Finding](#finding) | [C1014 v1 · statement](../../claims/Yin_C_G1014_v1.md#statement) | I used expansion (1), the first nonzero restriction and the definition of the scalar minimum. |
| [Finding](#finding) | [C1014 v1 · division](../../claims/Yin_C_G1014_v1.md#division) | I checked disjoint power orbits and the separate degree condition needed for interpolation. |
| [Finding](#finding) | [C1014 v1 · primes](../../claims/Yin_C_G1014_v1.md#primes) | I checked the integer norm of the quotient and the individual prime cost. |
| [Finding](#finding) | [C1014 v1 · cost](../../claims/Yin_C_G1014_v1.md#cost) | I used (5) for the nonzero specialized polynomial over the splitting field. |
| [Finding](#finding) | [C1014 v1 · limits](../../claims/Yin_C_G1014_v1.md#limits) | I checked the optimization over single prime choices, including mixtures in different coordinates. |
| [Finding](#finding) | [C904 v271 · phases](../../claims/Yin_C_G0904_v271.md#phases) | I compared the reflection and logarithm identities with the locally derived frequency estimates. |
| [Finding](#finding) | [C933 v35 · records](../../claims/Yin_C_G0933_v35.md#records) | I checked attainment and the power and reciprocity hypotheses for shrinking strict records. |
| [Finding](#finding) | [C231 v1 · all-positive-power-existence-descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17)–(19) at the relative norm step used for strict records. |
| [Finding](#finding) | [Den09 · mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm conventions of §1. |
| [Finding](#finding) | [Den09 · root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum with its leading coefficient. |
| [Finding](#finding) | [Hay59 · hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) at radius one with integrable boundary zeros. |
| [Finding](#finding) | [Smy08 · smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial and the factor of the degree in the height. |
| [Finding](#finding) | [JY22 · error](../literature/JY22/readme.md#error) | I checked Theorem 1.1 and removal of higher prime powers on the dyadic interval. |
| [Finding](#finding) | [Vou96 · height](../literature/Vou96/Yin_U001.md#height) | I used Corollary 2 for the nontorsion unit and the uniform diagonal estimate. |
| [Finding](#finding) | [Mil22 · finite-splitting-field](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, conjugate orbits, fixed fields and equal embedding counts. |
| [Finding](#finding) | [Smy71 · smy71-statement-and-conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold in the conditional record application. |
| [Finding](#finding) | [Smy71 · smy71-u001](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the edition and inspection scope for the record reduction. |
