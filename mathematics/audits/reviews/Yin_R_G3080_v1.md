---
author: Yin
---

# Small products, logarithmic sums and the first transverse coefficient

## Finding

At 2026-12-31T08:24 UTC I independently reviewed the entire working version of [C1013 v4](../../claims/Yin_C_G1013_v4.md#statement) for Sheng Yin.
Its SHA-256 was `21CEA061C866DCB71918CDD2F8854DE9E1A376591784991B6F1D72843962EC81`.
I found no gap in (1), (2), the selection in (10) or the stated interpretation of the logarithmic series.
The analytic comparison with the multiplicities of image points remains open in this argument.
This finding concerns the intermediate claim only.

I worked as a separate agent in a fresh context and took no part in developing the proof.
The assignment supplied the scope, the candidate digest and adoption identifiers for earlier inputs.
I formed my initial findings from the candidate and the relevant mathematical sections of the cited claims with assessment histories withheld.
I then checked the selected decisions [for v1](../../claims/Yin_C_G1013_v1.md#decision-modular-products), [for v2](../../claims/Yin_C_G1013_v2.md#decision-radial-projections) and [for v3](../../claims/Yin_C_G1013_v3.md#decision-sparse-direction), the relevant source evidence and the corresponding passages of R3071 through R3076.
I checked the estimates below directly.

### Dilation costs and the length of the interval

The difference injection recovers the chosen pair from the sum of its two outputs and then recovers the middle element.
With middle set \(tX\) for \(t\ne0\), cancellation of \(N\) gives the product inequality in (3).
Scaling and negating give the reciprocal identity, and \(D(0)=1\le D(u)\) handles the zero factor.
For the minimizing \(Y\), every previously covered position of \(b+Y\) stays covered after adding \(-X\).
The old positions therefore account for at least \(K_0|Y_b|\) elements of \(b+Y-X\), also when \(Y_b\) is empty.
Iteration with successive sums of \(-X\) gives the powers \(K^3,K^2\) on the two sides of the triangle through \(Y\).
Dividing by \(|Y|\) leaves \(K^5|Y|\le K^5N\).
Disjoint translates of \(-X\) inside \(tX-X\) number at most \(D(t)\).
Maximality covers \(tX\) by that many translates of \(X-X\).
For either sign the two covers place the difference set in translates of \(X+(X-X)+(X-X)\), giving \(K^5D(t)D(u)\).

Write \(U=\max_{t\in E}D(t/t_0)\).
The density in (5) gives \(b\gg TQ^{-O(1)}\) eventually and \(b\le T/3\).
For \(1\le h\le b\), the number of possible integer sums is at most \(|E|^2/3+T<|E|^2\).
A collision of different pairs has distinct second coordinates, whose difference stays nonzero modulo \(p\).
After division by \(t_0\), each difference costs at most \(K^5U^2\), so the ratio costs at most \(K^{10}U^4\).
This controls the base itself and every nonzero digit.
By (3) the update from \(s\) to \(bs+r\) costs at most \(K^{25}U^8\) times \(D(s)\), including a zero digit or zero intermediate residue.
There are at most \(1+\log(N^4+1)/\log b\) digits, each adding \(O(\log Q)\) to the logarithmic bound starting at \(\log D(0)=0\).
Dividing by \(\log N\) gives \(O(\log Q/\log N+\log Q/\log b)=o(1)\) by (4) and (5).
This proves (6) uniformly through \(N^4+1\).

If \(N^4+1<p\), some \(h\) among the first \(N^4+1\) positive integers avoids all ratios of differences with nonzero denominator and makes the map \((x,y)\mapsto x-hy\) injective.
If \(N^4+1\ge p\), the interval covers the field, including zero.
The mean collision count is \(N^2+(N^4-N^3)/p\), since a pair with different second coordinates determines one scalar.
As \(N^2\le p\), Cauchy–Schwarz gives \(D(h)\ge N/2\) for some represented scalar.
Either case contradicts (6).

### Uniformity and both extractions

Zero counted pairs are immediate.
For positive density \(\epsilon\), an unbounded ratio \(\log(1/\delta)/\log Q\) would give a sequence along which it diverges.
If both sides exceed \(\sqrt p\), keeping the \(\lfloor\sqrt p\rfloor\) highest degrees on one side preserves at least the mean density and leaves product at least \(p/2\).
Thus the new \(Q\) is at most twice the old one.
Otherwise the smaller side already suffices.
A counted product is nonzero, so its centered distance is at least one and \(\delta p\ge1\).
Each vertex has at most \(2\delta p\) neighbors, so each side has size at least \(\epsilon V/(2\delta p)\ge1/(Q\delta)\).
Consequently \(T<p\), and \(T\) and both sizes eventually exceed every fixed power of \(Q\).
This argument includes \(V\asymp p\) with arbitrarily unequal sides.
An absolute upper bound \(C_1>0\) on the original ratio yields \(\epsilon\le100\max(1,p/V)\delta^{1/C_1}\), hence (1).

For (7), the phase bound is \(4\pi T\delta\le\pi/4\).
Removing the constant term at \(1/T\le\tau/4\) leaves \(\sum_{1\le t<T}|S(tu)|\ge\tau T|B|/8\).
Squaring by Cauchy–Schwarz gives the factor \(1/64\), and the bound \(|S|\le|B|\) forces at least \(\tau T/16\) terms at the stated threshold.
For each \(1\le t<T\), multiplication by \(t\) permutes the field.
Summing the second moment over all \(u\), including zero, gives the bound \(64p/(\tau^2|B|)\) on qualifying differences.
Both choices of \(\tau\) are admissible eventually since \(\epsilon\ge100/Q\).

The degree cutoff keeps at least \(\epsilon|A|/2\) vertices.
The expected value of \(|Y|^2-100P_Y\) is at least \((1/4-1/1000)\epsilon^2|A_0|^2\).
The selected \(Y\) thus has size \(\gg\epsilon^2|A|\) and at most \(|Y|^2/100\) poor ordered pairs.
Deleting vertices with more than \(|Y|/5\) poor partners loses at most \(|Y|/20\).
For each surviving pair at least \(3|Y|/5\) intermediates in the original \(Y\) give two nonpoor pairs.
Their differences belong to \(D_0\) by the centered triangle inequality, and varying the intermediate changes the first summand.
Since \(p/|B|=(p/V)|A|\) and \(N\gg\epsilon^2|A|\), this gives
\[
 |D_0|\le Q^{O(1)}N,\qquad
 |X-X|\le 5|D_0|^2/(3|Y|)\le Q^{O(1)}N .
\]
In particular \(N\le\sqrt p\) and \(\log N/\log Q\to\infty\).

Every survivor retains its degree into \(B\).
Taking \(\tau=\epsilon/2\) gives at least \(\epsilon TN/32\) incidences with \(\Lambda\) because each dilation is injective.
Orthogonality gives \(|\Lambda|\le1024p/(\epsilon^2|B|)\).
The sum of pairwise intersections dominates the squared incidence count divided by \(|\Lambda|\), hence is at least \(\eta T^2N\) for some \(\eta\ge Q^{-O(1)}\).
A row of mean at least \(\eta N\) contains at least \(\eta T/2\) entries of size at least \(\eta N/2\).
Using each such intersection as middle set costs at most \(2K^2N/\eta\) for \(|t_0X-tX|\).
The same nonzero \(t_0\) works throughout that row, which supplies (5) and completes the contradiction.

### Waiting indices and logarithms

Among nonzero vectors the complement of a largest line class has size \(m\).
Taking that class if large enough, or accumulating whole smaller classes to a size in \([m/3,2m/3)\), gives two groups of size at least \(m/3\).
For \(a\in\mathcal A_H\) the labels with \(d(as)\le H/2\) can meet at most one group.
With \(b=\lfloor H/2\rfloor+1\), the normalized interval difference count vanishes outside this cutoff and has nonnegative Fourier weights of total mass one.
Subtracting \(b|B|/p\) removes the constant term.
Each remaining character sum over distinct representatives has counting norm \(\sqrt{p|B|}\) in \(a\).
The triangle inequality gives this same upper bound for the weighted sum.
Each avoiding residue contributes \((b|B|/p)^2\) to its squared norm.
Taking the union for the two groups proves (8), including \(H=1\).
The powers of two through \(p\) cover \(1\le j_a\le n\) since \(2n<p\).

The two distinct progressions start at \(r,p-r\ge r\), and their later terms have spacing \(p/H\ge1\) in the exponential argument.
The first terms cost \(O(1+\log(H/r))\) for \(r\le H\), and for \(r>H\) the entire sum costs \(O(e^{-r/H})\).
Increasing \(j_a\) to \(H\) increases the majorant.
For nonempty support \(S\) and a nonempty block, (8) and \(|S|\le m\) give \(\max(p,|\mathcal A_H||S|)\ll p^3/H^2\).
Using positive representatives counts each pair once in (1).
After extracting \(p^3(H/p)^c/H^2\), the two sums in (9) are bounded by absolute multiples of
\[
 \sum_{\ell\ge0}(1+\ell)^2 2^{-\ell c}
 \quad\text{and}\quad
 \sum_{\ell\ge0}e^{-2^{\ell+1}}2^{(\ell+1)c}.
\]
The trivial count suffices when \(2^{\ell+1}H>p\).
Both sums converge, and Cauchy–Schwarz against the complex array costs \(\|x\|_2^2\) in the squared estimate.
The weight \(j_a^2\le H^2\) cancels the denominator and \(\sum_H(H/p)^c\le(1-2^{-c})^{-1}\).
This proves (2) also for empty blocks or zero input.

### Orders and the chosen circle

Multiplication by \(k\) pairs the labels without fixed points.
The two disjoint copies in \(E\) give \(\|Ex\|_2^2=2\|x\|_2^2\), and subtracting a permutation from four times the identity in \(J\) gives the factors three and five by the two triangle inequalities.
Hence the columns made from \(JE u,JE v\) span the plane.
A nonzero integral column of a largest direction class gives a primitive perpendicular row after division by the coordinate gcd.
Bézout's identity completes that row to a unimodular matrix.
Its first combination \(x\) is nonzero and \(JE x\) has support exactly \(m\).
Whenever \(S_a(x)\ne0\), the original order vector defines a line.
The same matrix acts on this vector and every column, so each determinant changes only by the common sign of the matrix determinant.
The first nonzero index is preserved.

I checked v1 (9) for the full input \(x\), including the coordinate at \(1\) when present.
The second difference of the centered distance is \(2\) at zero and \(-1\) at \(\pm n\), so the nonconstant Fourier coefficients are negative with absolute sum \(\widehat d(0)=n(n+1)/p\).
The two equal modes at \(\pm1\) in v1 (8) leave a lower multiplier \(4|\widehat d(1)|-\widehat d(0)\ge(4/\pi^2-1/4)p\) after subtraction of all other modes.
The transform of the signed even extension has norm \(2\sqrt p\,\|x\|_2\), while \(-2S_a(x)\) over the field has norm \(4\|Mx\|_2\) by evenness and \(S_{ka}=-S_a\).
Changing an orbit representative exchanges signs in the corresponding row and column, preserving the estimate for arbitrary \(T\).
Thus
\[
 \sum_{a\in\mathcal A}|S_a(x)|^2=2\|Mx\|_2^2\gg p^3\|x\|_2^2>0,
 \qquad \|JE x\|_2^2\le50\|x\|_2^2 .
\]
Applying (2) on precisely this nonzero set gives a label with the required ratio by comparison of the two squared sums.
Negating the first row if needed preserves the index and absolute values and gives (10).
Integrality gives divisibility by the gcd even if the second order vanishes.

In the coordinate \(t=\exp(2\pi i\tau/p)\) the initial monomial includes its sign and has exponent \(S_a(x)\).
For \(u=d(as)\), both \(u\) and \(2u\) lie strictly between zero and \(p\).
The theta factors therefore enumerate each positive exponent in their respective signed classes once.
Combining the fourth power in the denominator with the doubled labels in the numerator gives the normalized logarithm
\[
 \sum_{d\ge1,\ p\nmid d}(JE x)_{d/a}\sum_{\ell\ge1}t^{d\ell}/\ell .
\]
Its absolute majorant on \(|t|=\exp(-1/j_a)\) is \(Z_a(JE x)\).
In the transverse combination of logarithms, all proper divisors of \(j_a\) contribute zero by minimality, leaving precisely the nonzero determinant at \(j_a\).
Convergence holds throughout \(|t|<1\).
The bound \(j_a\le n\) alone permits \(j_a\ge p/(2\pi)\), where the radius reaches or exceeds \(\exp(-2\pi/p)\).
The disjointness argument in v3 therefore gives no general repetition estimate on the whole selected disk.

### Source checks

I compared the cited local source notes with Tao08, arXiv v3, Definition 3.1 and Lemmas 3.2 and 3.6, and Pet12, arXiv v3, Proposition 2.1, including their indicated proofs.
Counting measure on the additive group gives the two Ruzsa inequalities, with covering sets \(-X,tX\).
The Petridis sets in source order \(X,B,C\) are \(Y,-X,B\) in v4, and every nonempty subset of \(Y\) satisfies the required minimal growth comparison.
BKT04, arXiv v3, Lemma 3.2 and Proposition 3.3 describe closure with varying constants.
I checked that comparison on pages 6–7.
The explicit losses and both extractions are proved locally.
For the interpretation of the products I checked the marked point, period and divisor conventions against the cited Str23 and Mil97 records at statement and applicability depth.
The row \((a,0)\) has translation period \(p\) modulo sign, and the elliptic theta quotient in v1 has the same triple pole and three simple zeros as the derivative, so the common factor cancels.
I found no unresolved source issue at these interfaces.
The original modular theory and the earlier measure estimates lie outside this review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1013 v4 motivation](../../claims/Yin_C_G1013_v4.md#origin) | I distinguished the earlier support hypothesis from the present selection question. |
| [Finding](#finding) | [C1013 v4 statement](../../claims/Yin_C_G1013_v4.md#statement) | I checked all quantifiers of (1) and (2), allowing unequal sizes, zero vectors and arbitrary lines. |
| [Finding](#finding) | [Dilation arithmetic](../../claims/Yin_C_G1013_v4.md#sums) | I verified the scalar identities, minimal growth iteration and the cost of the two covers in (3). |
| [Finding](#finding) | [Integer interval](../../claims/Yin_C_G1013_v4.md#digits) | I checked the collision, digit costs and the two terminal alternatives in (4) through (6). |
| [Finding](#finding) | [Spectrum](../../claims/Yin_C_G1013_v4.md#spectrum) | I checked the reduction of sizes and both moment bounds in (7). |
| [Finding](#finding) | [Common neighbors and dilates](../../claims/Yin_C_G1013_v4.md#neighbors) | I checked both extractions on the same set and the single denominator in (5). |
| [Finding](#finding) | [First index](../../claims/Yin_C_G1013_v4.md#waiting) | I checked the direction partition and Fourier bound (8) at every scale. |
| [Finding](#finding) | [Logarithms](../../claims/Yin_C_G1013_v4.md#logs) | I verified the two tails, (9) and the uniform summation giving (2). |
| [Finding](#finding) | [Order selection](../../claims/Yin_C_G1013_v4.md#selection) | I checked the row change, order comparison, sign and divisibility in (10). |
| [Finding](#finding) | [Analytic scope](../../claims/Yin_C_G1013_v4.md#scope) | I checked the logarithm on the chosen circle and the limitation concerning repeated image points. |
| [Finding](#finding) | [C1013 v3 statement](../../claims/Yin_C_G1013_v3.md#statement) | I checked the earlier bounded support condition solely for context. |
| [Finding](#finding) | [C1013 v3 coordinates](../../claims/Yin_C_G1013_v3.md#cylinders) | I checked the definitions of the orders, their symmetry and the radius of disjointness. |
| [Finding](#finding) | [C1013 v3 arrays](../../claims/Yin_C_G1013_v3.md#arrays) | I checked the unscaled maps and the norms used for arbitrary integral pairs. |
| [Finding](#finding) | [C1013 v1 orders](../../claims/Yin_C_G1013_v1.md#statement) | I checked (1) and the full domain of the order matrix. |
| [Finding](#finding) | [C1013 v1 matrix](../../claims/Yin_C_G1013_v1.md#matrix) | I verified (8) and (9) and the conversion from orbit representatives to all labels. |
| [Finding](#finding) | [C1013 v1 cusps](../../claims/Yin_C_G1013_v1.md#charts) | I checked the marking and translation period for the cusps of width \(p\). |
| [Finding](#finding) | [C1013 v1 products](../../claims/Yin_C_G1013_v1.md#products) | I checked the signed initial term and the theta quotient in (7). |
| [Finding](#finding) | [C1013 v2 logarithm](../../claims/Yin_C_G1013_v2.md#statement) | I checked (1) and (2) for the sign of the series and the scaling of the radial variable. |
| [Finding](#finding) | [C1013 v2 products](../../claims/Yin_C_G1013_v2.md#products) | I checked the two progressions and the doubling permutation independently of the hypotheses on the annuli. |
| [Finding](#finding) | [Tao08 triangle inequality](../literature/Tao08/readme.md#triangle) | I checked the finite counting inequality with each of the middle sets used here. |
| [Finding](#finding) | [Tao08 covering lemma](../literature/Tao08/readme.md#covering) | I checked the orientation for translates of the negative set. |
| [Finding](#finding) | [Tao08 page 5](../../literature/pdf/Tao08--arxiv-v3.pdf#page=5) | I compared the counting specialization with Definition 3.1 and Lemma 3.2. |
| [Finding](#finding) | [Tao08 page 7](../../literature/pdf/Tao08--arxiv-v3.pdf#page=7) | I checked the maximal disjoint family in Lemma 3.6. |
| [Finding](#finding) | [Pet12 growth condition](../literature/Pet12/readme.md#edition) | I checked the edition and the minimality required for every nonempty subset. |
| [Finding](#finding) | [Pet12 pages 5–6](../../literature/pdf/Pet12--arxiv-v3.pdf#page=5) | I checked Proposition 2.1 and its proof with the external multiplier on the left. |
| [Finding](#finding) | [BKT04 page 6](../../literature/pdf/BKT04.pdf#page=6) | I checked the polynomial dependence in Lemma 3.1 and the covering statement in Lemma 3.2. |
| [Finding](#finding) | [BKT04 page 7](../../literature/pdf/BKT04.pdf#page=7) | I checked Proposition 3.3 as a comparison for the operations in (3). |
| [Finding](#finding) | [Str23 marking](../literature/Str23/readme.md#marked) | I checked the record for the marked point and central sign in the cusp interpretation. |
| [Finding](#finding) | [Mil97 cusp coordinate](../literature/Mil97/Yin_U001.md#cusps) | I checked the effective translation convention for the local parameter. |
| [Finding](#finding) | [Mil97 derivative](../literature/Mil97/Yin_U001.md#derivative) | I checked the divisor comparison used in the signed product formula. |
| [Finding](#finding) | [Mil97 constancy](../literature/Mil97/Yin_U001.md#surface) | I checked the use of holomorphic constancy on a compact torus. |
