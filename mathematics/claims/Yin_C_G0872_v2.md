---
author: Yin
---

# A sharp linear lower bound and the shapes of binomial polynomials of subexponential measure

The [small-measure classification in v1](Yin_C_G0872_v1.md#statement) uses integral coefficients after division by the corresponding binomial coefficients.
Here we do not require monicity.
In high degree the first multiplicative Mahler measure beyond the two elementary families is exactly half the degree rounded up.
The equality cases come from one linear factor times a high power.
More generally, at subexponential measure the nonzero coefficients must lie near the ends or a single linear factor must account for almost the entire degree.
We quantify the loss in degree and apply the result to rational coefficient multipliers.

<a id="statement"></a>
## The exact minimum

Let \(d\ge1\) and
\[
           W(X)=\sum_{i=0}^d\binom di b_i X^{d-i}\ne0,\qquad
           b_i\in\mathbb Z,\qquad H=M(W).                             \tag{1}
\]
Use [multiplicative Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization), including the absolute leading coefficient, and natural logarithms.
The grade \(d\) allows initial and final zero entries.
The elementary families are
\[
                 aX^d+b,\qquad a(X+\epsilon)^d,
       \qquad a,b\in\mathbb Z,\quad\epsilon\in\{1,-1\}.
\]
Only nonzero polynomials are considered.

**Theorem 1.**
For \(d\ge64\) and \(W\) outside the elementary families,
\[
                           H\ge\lceil d/2\rceil .                      \tag{2}
\]
All equality cases, up to \(W(X)\mapsto\pm W(\pm X)\), are
\[
              (X+1)^{d-1}\big(aX+a-d\big),\qquad
                  a\in\{\lfloor d/2\rfloor,\lceil d/2\rceil\}.         \tag{3}
\]
The grade threshold is sufficient and is not asserted minimal.

<a id="asymptotic"></a>
## The two shapes at subexponential measure

**Theorem 2.**
Along any sequence as in (1) with \(d\to\infty\) and \(\log H=o(d)\), for every sufficiently large index one of the following holds, with \(r=o(d)\).

1. All \(b_i\) with \(r<i<d-r\) vanish.
   Here \(r=\max_{b_i\ne0}\min(i,d-i)\).
2. For some \(\epsilon=\pm1\), \((X+\epsilon)^{d-r}\) divides \(W\) and the quotient has degree at most \(r\).
   Here \(r\) is the degree of the polynomial in \(i\) interpolating \(\epsilon^i b_i\) at \(0,\ldots,d\).

The alternative can depend on the index.
For \(r>0\) in either case,
\[
                   r\log(d/r)\le\log H+O(r),                            \tag{4}
\]
with an absolute constant.
In particular \(H=O(d^A)\) for fixed \(A\ge0\) forces \(r\le\lfloor A\rfloor\) eventually.
The leading constant in (4) is attained asymptotically in both cases.
In the second case the interpolation degree gives the exact multiplicity \(d-r\) at \(-\epsilon\).

<a id="windows"></a>
## Contiguous windows and a factorization

For a window \(b_j,\ldots,b_{j+l}\), the grade-\(l\) polynomial formed as in (1) has measure at most \(H\), assigning measure zero to the zero polynomial.
This is [the window argument of v1](Yin_C_G0872_v1.md#windows).
At grade \(D\) normalized differentiation by \(D\) deletes the last entry.
The actual degree is at most \(D\), so the [normalized derivative inequality](../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) applies also when the leading entry vanishes, with the derivative of a constant treated separately.
Reversal at the stated grade preserves measure and interchanges the ends.
In particular \(|b_i|\le H\), and the first or last nonzero coefficient in a window, **including** its binomial factor, has modulus at most \(H\).

To keep track of the leading coefficient and every exterior root, write
\[
             W(X)=\eta H\prod_{\nu=1}^d(u_\nu X+v_\nu),\qquad
      \eta=\pm1,\quad 0\le u_\nu\le1,\quad |v_\nu|\le1.                \tag{5}
\]
For a root \(z\) take \((u,v)=(1,-z)/\max(1,|z|)\), and for each missing degree take \((0,1)\).
Use the sign of the leading coefficient for \(\eta\).
The list is closed under conjugation with multiplicity.
Choose \(\epsilon\in\{1,-1\}\) so that \(\epsilon\sum_\nu u_\nu v_\nu\ge0\), and set
\[
    S=\sum_\nu|\epsilon v_\nu-u_\nu|^2,\qquad
    c_i=\epsilon^i b_i,\qquad \Delta c_i=c_{i+1}-c_i .
\]
Thus \(c_i\) is the array for \(\epsilon^d W(\epsilon X)\).

<a id="concentration"></a>
## A nonzero coefficient away from the ends

For every \(0<j<d\) with \(b_j\ne0\) and \(\rho=j/(d-j)\), we claim
\[
 \frac{\binom dj \rho^j}{(1+\rho)^d}
      \le H\left(1-\frac{\rho}{(1+\rho)^2}\frac Sd\right)^{d/2}.        \tag{6}
\]
Extract the \(j\)-th coefficient of \(\eta H\prod_\nu(u_\nu+v_\nu Z)\) by integration on \(|Z|=\rho\).
Its modulus is at least \(\binom dj\) by integrality.
At each such \(Z\), the choice of sign gives
\[
 \begin{split}
 \sum_\nu|u_\nu+v_\nu Z|^2
 &\le \sum_\nu(u_\nu^2+\rho^2|v_\nu|^2)+2\rho\epsilon\sum_\nu u_\nu v_\nu\\
 &= (1+\rho)\sum_\nu (u_\nu^2+\rho |v_\nu|^2)-\rho S
 \ \le\ d(1+\rho)^2-\rho S .
 \end{split}
\]
The arithmetic-geometric mean inequality for these squares proves (6).
The same proof works for every \(\rho>0\).
For \(\rho=j/(d-j)\) the left side is at least \(1/(d+1)\), since the ratio of successive binomial terms shows that the term at \(j\) is maximal.
Consequently
\[
            \frac Sd\le \frac{2(1+\rho)^2}{\rho d}\log((d+1)H)         \tag{7}
\]
by \(1-x\le e^{-x}\).

<a id="differences"></a>
## Integral differences at all positions

For \(1\le k\le d\) and \(0\le i\le d-k\),
\[
                       |\Delta^k c_i|\le H(S/d)^{k/2}.                \tag{8}
\]
To prove this, permute the \(d\) indexed pairs in (5) uniformly.
Write \(u'_a,v'_a\) for the permuted entries.
For \(c_i/(\eta H)\) take the mean of the product with the first \(i\) entries \(\epsilon v'_a\) and the others \(u'_a\).
Indeed each size-\(i\) subset occurs equally often.
For \(\Delta^k c_i/(\eta H)\) use the first \(i\) entries \(\epsilon v'_a\), the next \(k\) entries \(\epsilon v'_a-u'_a\) and the rest \(u'_a\).
Expansion gives the finite difference by the same uniformity for each choice of slots.
All factors outside the middle block have modulus at most one.
Cauchy–Schwarz bounds the square of the mean in modulus by the mean of products of \(k\) distinct entries selected uniformly from the list \((|\epsilon v_\nu-u_\nu|^2)_\nu\).

For completeness, this last mean is at most \((S/d)^k\), the elementary symmetric mean inequality of Maclaurin.
See [Tao, A Maclaurin type inequality, arXiv:2310.05328v1, abstract](https://arxiv.org/abs/2310.05328v1), with the lower index one and the upper index \(k\), for its standard statement on nonnegative lists.
Among nonnegative lists of sum \(S\) maximizing the mean, minimize the sum of squares, possible by compactness.
Replacing two unequal entries by their average preserves the part linear in their sum and can only increase the part containing their product.
This would still maximize the mean and strictly decrease the sum of squares.
Thus all entries are equal.
This proves (8).

When the right side of (8) is less than one, the differences vanish by integrality.
The unique interpolating polynomial \(p\) of the \(c_i\) then has degree \(r<k\).
Indeed the forward difference lowers the degree of a nonconstant polynomial by one, and \(\Delta^k p\) of degree at most \(d-k\) vanishes at \(d-k+1\) points.
For \(r\ge1\), let \(h=\lfloor d/r\rfloor\) and \(\Delta_h p(x)=p(x+h)-p(x)\).
Both differences of order \(r\) are the leading coefficient times \(r!\) and the \(r\)-th power of the step.
Since \(\Delta^r p(0)\) is a nonzero integer, we have
\[
       h^r\le |\Delta_h^r p(0)|\le 2^r H,\qquad
                     H\ge\left(\frac{\lfloor d/r\rfloor}{2}\right)^r . \tag{9}
\]
The upper bound uses only \(0\le ih\le d\) for \(0\le i\le r\).

The degree \(r\) gives the claimed multiplicity.
Expand \(p(i)=\sum_{l=0}^r p_l\binom il\).
Then
\[
          \epsilon^d W(\epsilon X)
           =\sum_{l=0}^r p_l\binom dl(X+1)^{d-l}.                     \tag{10}
\]
This follows from \(\binom di\binom il=\binom dl\binom{d-l}{i-l}\).
The last summand has \(p_r\ne0\), proving exactness.

<a id="linear"></a>
## Proof of Theorem 1

Assume \(d\ge64\) and \(H\le\lceil d/2\rceil\).
Set \(j=\lfloor d/2\rfloor-1\).
If \(b_j=0\), the window from \(j\) to \(d\) has length in steps \(d-j>\lceil d/2\rceil\).
Any first nonzero entry strictly between its ends would have binomial factor at least \(d-j>H\), impossible by the window bound.
Thus \(b_{d-1}=0\).
The window from zero to \(d-1\) now excludes every nonzero entry strictly between those ends by its last nonzero coefficient.
This leaves the first elementary family.

Suppose \(b_j\ne0\).
We need the explicit estimate
\[
             \frac{2^d}{\binom dj}\le
                 \sqrt{2(d+1)}\,\frac{d+3}{d-1}.                     \tag{11}
\]
For \(d=2n\), \(\binom{2n}n/4^n\ge1/(2\sqrt n)\).
It holds at \(n=1\), and the ratio \((2n+1)/(2n+2)\) is at least \(\sqrt{n/(n+1)}\) by squaring.
For odd \(d\), the central coefficient divided by \(2^d\) is the corresponding ratio for \(d+1\).
Moving one slot to the left of \(\lfloor d/2\rfloor\) costs a factor \((d+2)/d\) in the reciprocal ratio for even \(d\) and \((d+3)/(d-1)\) for odd \(d\).
This gives (11).

Apply (6) at radius one and (11).
Using \(H\le(d+1)/2\) gives
\[
 \frac Sd\le4(1-e^{-g(d)}),\qquad
 g(x)=\frac{L(x)}x,\qquad
 L(x)=\log\left(\frac{(x+1)^3}{2}\left(\frac{x+3}{x-1}\right)^2\right).
\]
We verify for all real \(x\ge64\) that
\[
                \frac{x+1}2\left[4(1-e^{-g(x)})\right]^{10}<1.         \tag{12}
\]
Indeed \(L(x)>9\) since \((x+1)^3/2>3^9>e^9\), and \(xL'(x)\le3\).
Thus \(xg'(x)/g(x)\le-2/3\).
Also \(L(64)<12\) since \((65^3/2)(67/63)^2<(271/100)^{12}\) and \(e>271/100\) by its series.
Hence \(0<g(x)<3/16\).
The logarithmic derivative of the left side in (12), multiplied by \(x\), is
\[
        \frac{x}{x+1}+10\frac{xg'(x)}{g(x)}
                          \frac{g(x)}{e^{g(x)}-1}<0 ,
\]
using \(y/(e^y-1)\ge1-y\) for \(0<y<1\) by the geometric series.
At \(64\), \(4(1-e^{-3/16})<69/100\) by the alternating series through the cubic term, and \((65/2)(69/100)^{10}<1\).
This proves (12).

By (8) with \(k=20\), all differences of that order vanish.
The degree \(r\) is at most 19.
If \(2\le r\le19\), (9) gives
\[
                      H\ge (3d/(8r))^r>(d+1)/2 .
\]
For the first inequality use \(\lfloor y\rfloor\ge3y/4\) for \(y\ge3\).
For the strict comparison, the logarithm \(r\log(3d/(8r))\) is concave in \(r\), so its minimum on this interval is at an endpoint.
At \(d=64\) both \(12^2\) and \((24/19)^{19}\) exceed \(65/2\).
The ratio to \((d+1)/2\) increases with \(d\) at either endpoint.
This contradiction gives \(r\le1\).

A constant array \(c_i\) gives the second elementary family.
Otherwise \(c_i=a+li\) with \(a,l\in\mathbb Z\), \(l\ne0\), so (10) gives
\[
              \epsilon^d W(\epsilon X)=(X+1)^{d-1}(aX+a+ld).
\]
Its measure is \(\max(|a|,|a+ld|)\), at least \(\lceil d|l|/2\rceil\).
Under the assumed bound this forces \(|l|=1\) and after a sign change \(l=-1\).
Then \(a\) has precisely the two indicated choices, coinciding in even degree.
Conversely (3) has entries \(a-i\) and exactly the required measure.
It is outside the elementary families, proving (2) with the full equality statement.

<a id="shapes"></a>
## Proof of Theorem 2

If some \(b_j\ne0\) for \(d/3\le j\le2d/3\), then \(1/2\le\rho\le2\) in (7).
Thus \(S/d=o(1)\).
For all sufficiently large \(d\) here the integer
\[
                  k=\left\lceil\frac{2\log(2H)}{\log 2}\right\rceil
\]
is at most \(d\) and \(S/d\le1/2\).
By (8) all differences of that order vanish.
The resulting degree \(r<k\) is \(o(d)\), and (9) gives (4) for \(r>0\) since \(\lfloor d/r\rfloor\ge d/(2r)\).
Equation (10) proves the second shape.

Otherwise the full interval from \(\lceil d/3\rceil\) through \(\lfloor 2d/3\rfloor\) has zero entries.
The last nonzero entry \(b_j\) on the left, if present, is last in the window from zero to \(l=\lfloor2d/3\rfloor\).
Hence \(H\ge\binom lj\).
By reversal the same bound holds at the first nonzero entry on the right, with \(j\) measured from the right.
For the largest resulting distance \(r>0\), this gives
\[
        H\ge\binom lr=\prod_{i=0}^{r-1}\frac{l-i}{r-i}\ge(l/r)^r .
\]
Since \(r<d/3\), \(l/r\) is bounded away from one at large \(d\).
Thus \(r=o(d)\) and the displayed inequality gives (4).
The case \(r=0\) already has the desired form.

If \(H=O(d^A)\), either estimate gives \(\log H\ge r\log(d/(4r))\) for positive \(r\) at sufficiently large indices.
For \(r=o(d)\) this bound excludes \(r\ge\lfloor A\rfloor+1\) eventually, since the right side is increasing in \(r\) up to \(d/(4e)\) and its value at that fixed integer exceeds \(A\log d+O(1)\) eventually.

<a id="sharp"></a>
### Examples for the loss in degree

For any positive integers \(r=o(d)\), put \(K=\binom dr\).
The polynomial \(KX^d+KX^{d-r}\) has \(b_0=K,\ b_r=1\), all other entries zero, and measure \(K\).
The second example
\[
                        K(X+1)^{d-r}(X-1)^r
\]
has measure \(K\) and entries \(\sum_l(-1)^l\binom il\binom{d-i}{r-l}\), summing over \(0\le l\le r\) with out-of-range coefficients zero.
Indeed \(K\binom rl\binom{d-r}{i-l}=\binom di\binom il\binom{d-i}{r-l}\) by factorials.
These entries are the binary Krawchouk values in [Kirshner and Samorodnitsky, Section 1.1.2, p. 8](../literature/pdf/KS21--arxiv-v1.pdf#page=8).
The index exchange is their [reciprocity identity, Section 2.2, item 3, p. 19](../literature/pdf/KS21--arxiv-v1.pdf#page=19).
Its multiplicity at \(-1\) is exactly \(d-r\), so its interpolation degree in (10) with \(\epsilon=1\) is \(r\).
Finally \((d/r)^r\le K\le(ed/r)^r\), with the upper bound obtained by keeping the term of order \(r\) in \((1+r/d)^d\le e^r\).
Thus \(\log K=r\log(d/r)+O(r)\), as claimed.

<a id="multipliers"></a>
## Denominators of rational coefficient multipliers

For rational \(\lambda_i\) with \(\lambda_0=1\) use the diagonal map
\[
          T\left(\sum_{i=0}^d p_i X^{d-i}\right)
              =\sum_{i=0}^d\lambda_i p_i X^{d-i}.
\]
Let \(K\ge1\) be the least common denominator of all the \(\lambda_i\).
It is also the least positive integer clearing every output on monic integer inputs of degree \(d\), as seen by testing \(X^d+X^{d-i}\) for each \(1\le i\le d\).
The optimal bound \(M(TP)\le C M(P)\) on these inputs is
\[
              C=M\!\left(T((X+1)^d)\right).
\]
The lower bound follows from this one test.
The upper bound is the [de Bruijn–Springer inequality with the normalization in L461](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels), also used in [C917 v193](Yin_C_G0917_v193.md#transfer).
In particular \(C\ge1\).

Apply Theorem 1 to \(W=K T((X+1)^d)\).
Unless \(T\) keeps only the two endpoints with an arbitrary rational multiplier on the constant term, or \(\lambda_i=\epsilon^i\) throughout, one has
\[
                          KC\ge\lceil d/2\rceil\qquad(d\ge64).          \tag{13}
\]
This bound is attained with \(C=1\).
Take \(a=\lceil d/2\rceil\) in (3) and \(\lambda_i=1-i/a\).
Then \(K=a\) by the first difference and \(C=1\) by the exact linear factor.
For \(C=1\) the endpoint exceptions necessarily satisfy \(|\lambda_d|\le1\).
If \(KC=O(d^A)\), Theorem 2 shows that at large \(d\) only the first and last \(\lfloor A\rfloor+1\) positions survive, or \(\epsilon^i\lambda_i\) agrees throughout with a polynomial in \(i\) of degree at most \(\lfloor A\rfloor\).
In the latter case the action is a sign substitution and a polynomial in \(d-X\partial_X\), since that operator acts on \(X^{d-i}\) by \(i\).
Compare the [specific differential multiplier in C917 v208](Yin_C_G0917_v208.md#operator).

These are restrictions on the common denominator for all inputs.
For one given \(P\), integrality of \(LT(P)\) with a smaller positive integer \(L<K\) can arise from its coefficients.
For instance \(\lambda_i=1-i/d\) gives \(T(P)=XP'/d\).
Although the common denominator is \(d\), this output is integral on \((X+1)^d\).
The [single-factor cost in C934 v13](Yin_C_G0934_v13.md#transfer) is a further distinct quantity.
No lower bound for either of these input-dependent costs follows merely by replacing the common denominator in (13).

<a id="origin"></a>
## Origin and scope

This is a deduction by the coordinating researcher for Sheng Yin begun at 2026-12-15T19:20 UTC under [G0001](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), its [joint contract](../tasks/Yin_T_G0002_v1.md#contract) and the [leading coefficient question in S1](../strategies/Yin_S_G0001.md#adaptive-allocation).
The [earlier classification](Yin_C_G0872_v1.md#decision-binomial-gaps-and-multipliers) and [its review](../audits/reviews/Yin_R_G1100_v1.md#binomial-gaps-and-multipliers) concern their own bounded-measure hypotheses.
For normalized differentiation and composition we use the statement inspection of [Pritsker, Pri08, (1.1), Theorem 1.1 and Corollary 1.2, printed pp. 255–256](../audits/literature/Pri08/readme.md) at the [scope in L461, “Sources and scope”, lines 14–21](../ledger/Yin_L_G0461_v1.md).
The argument uses every entry of the integral binomial array and at (8) the integrality of its differences.
It is not a deduction from a proper rational projection on the space of [free reciprocal coefficients](Yin_C_G0910_v16.md#observations).
The bound concerns a restricted class and the operators in (13).
No universal multiplier of this kind or binomial divisibility is forced on the original degree records, and neither alternative of the unrestricted problem follows.

## Assessment history

### Decision binomial-threshold

| Field | Value |
| --- | --- |
| date | 2026-12-15T19:34 |
| status | proved |
| reason | Simultaneous finite differences and the window bound yield the sharp minimum in every grade at least 64 and the two shapes at subexponential measure. The denominator estimate applies to a single diagonal operator on the full input class. Clearing a specific output can cost less. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C872 v2 statement](#statement) | The exact bound (2) and equality cases, [subexponential classification](#asymptotic), sharp asymptotic loss and [universal multiplier consequence](#multipliers). |
| argument | [Asymptotic statement](#asymptotic) | Both shapes, index-dependent choice, exact multiplicity, absolute error in (4), polynomial range and sharpness. |
| argument | [Windows and factors](#windows) | Zero and lower-degree windows, endpoint bounds, factorization (5), sign and reversal. |
| argument | [Concentration](#concentration) | Coefficient extraction, the common sign, arbitrary radius, maximal term and (6)–(7). |
| argument | [Differences](#differences) | Permutation averages, symmetric means, simultaneous integrality, interpolation, (8)–(10) and exact root order. |
| argument | [Linear bound](#linear) | Both central cases, parity, (11)–(12), endpoint arithmetic, degree exclusions, affine classification and converse. |
| argument | [Shape proof](#shapes) | Middle third and empty middle, both limits, one-sided support, zero loss and fixed polynomial growth. |
| argument | [Sharpness](#sharp) | Both examples for every positive sublinear loss, integral coefficients, actual loss, exact measures and limiting constant. |
| argument | [Multiplier statement and proof](#multipliers) | Universal minimal denominator, optimal constant, exceptions, sharpness of (13), polynomial growth, sign action and individual costs. |
| argument | [Scope](#origin) | Source roles, full arithmetic observation and limits on implications for records. |
| dependency | [Smy08 normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | U001, root formula, multiplicities, leading coefficient, constants, scaling and multiplicativity only. |
| dependency | [Pri08](../audits/literature/Pri08/readme.md) | Chapter and page identification, (1.1), Theorem 1.1 and Corollary 1.2 on pp. 255–256, with the direct comparison to Corollary 1.4 on p. 257 above. |
| dependency | [L461 source account](../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, Pri08 edition, attribution and statement-level acceptance of both inequalities. |
| dependency | [Derivative](../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Complex derivative bound at actual degree and rescaling to the window grade. |
| dependency | [Composition](../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | General unsigned Szegő inequality before any signed conversion or measure-one restriction. |
| dependency | [Window argument](Yin_C_G0872_v1.md#windows) | Both deletions at a fixed grade, including endpoint zeros and zero windows. |
| support | [Source registrations](../literature/references.bib) | Smy08, Pri08, KS21 and [Tao23, v1 abstract](https://arxiv.org/abs/2310.05328v1) for the normalized Maclaurin inequality. |
| support | [KS21 formula](../literature/pdf/KS21--arxiv-v1.pdf#page=8) | Section 1.1.2, binary Krawchouk normalization and degree, attribution only. |
| support | [KS21 reciprocity](../literature/pdf/KS21--arxiv-v1.pdf#page=19) | Section 2.2, item 3, exact index exchange for the second example, attribution only. |
| support | [C872 v1](Yin_C_G0872_v1.md#statement) | Prior monic hypotheses and scope of the historical comparison. |
| support | [Prior selection](Yin_C_G0872_v1.md#decision-binomial-gaps-and-multipliers) | Selection of the window argument and its v1 review. |
| support | [R1100](../audits/reviews/Yin_R_G1100_v1.md#binomial-gaps-and-multipliers) | Independent v1 coverage of grade reversal and deletion, compared after first findings. |
| support | [C917 v193](Yin_C_G0917_v193.md#transfer) | Earlier unsigned kernel normalization only. |
| support | [C917 v208](Yin_C_G0917_v208.md#operator) | Comparison with a polynomial in the ascending Euler operator only. |
| support | [C934 v13 transfer](Yin_C_G0934_v13.md#transfer) | Individual factor costs and the quantifiers in (19) and its negation, comparison only. |
| support | [C910 v16](Yin_C_G0910_v16.md#observations) | Rational affine rank convention for the observation comparison. |
| support | [Individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research objective only. |
| support | [Joint contract](../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, as scope comparison only. |
| support | [Allocation](../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC arithmetic observation and single-factor questions, for context only. |
| review | [R1956](../audits/reviews/Yin_R_G1956_v1.md#finding) | Independent whole-proof review of all constants, grade conventions, classifications, sharp examples and the multiplier bound. The two sentences citing the Krawchouk formula and reciprocity were added after that source check. |

## Current assessment

[Selected decision](#decision-binomial-threshold)
