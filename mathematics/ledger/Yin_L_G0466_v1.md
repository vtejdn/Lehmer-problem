---
author: Yin
---

# Two tests for joint colorings after reduction at a period

<a id="question"></a>
## What information survives the color equations?

For the [individual Lehmer Task](../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace), a research delegate for Sheng Yin proposed the following tests on 16 December 2026 UTC.
The coordinating researcher retains the argument and its unresolved steps here.
The [cell theorem of C933 v88](../claims/Yin_C_G0933_v88.md#color) and the [product sums in v89](../claims/Yin_C_G0933_v89.md#products) concern ordinary polynomial equations in the selected values.
A relative norm involves a field automorphism, and divisibility at a period introduces an additional quotient.
These proposals have not been independently reviewed or used as established probability bounds.

<a id="residual"></a>
## The quotient of a difference of two norms

Consider any hypothetical sequence of [strict records](../claims/Yin_C_G0933_v35.md#records) of degree \(d\to\infty\) with \(\mu=m(P)\to0^+\).
Use \(n=d^2,\ a=n\mu,\ O=\mathbb Z[\alpha],\ K=\mathbb Q(\alpha)\) for a root of the reciprocal minimum \(P\).
Here \(d\) is even and \(\iota\) sends \(\alpha\) to \(\alpha^{-1}\).
Put \(F=K^\iota,\ O^+=O\cap F,\ Q(x)=x\iota(x)\).
Take four binary colorings of one signed word, with the [law conditioned on their returns](../claims/Yin_C_G0933_v88.md#color) denoted by conditioning on \(\mathcal E\).
Write \(Y=y_{\{1,2\}}\), \(Z=y_{\{3,4\}}\) using [v89 (5)](../claims/Yin_C_G0933_v89.md#products).
Set
\[
 s=(\alpha^{n/2}-\alpha^{-n/2})(\alpha-\alpha^{-1})\in O^+,\qquad
 C=\{Q(Y)-Q(Z)\in sO^+\},\qquad R=(Q(Y)-Q(Z))/s .
\]
The two sign changes under \(\iota\) give the membership of \(s\) in \(O^+\).
The suggested estimates are
\[
    \Pr(C\mid\mathcal E)=\exp(-a/2+o(a)),\qquad
    \max_r\Pr(R=r\mid C,\mathcal E)\le\exp(-a/2+o(a)).
\]
For \(0<\eta<1\) fixed, a stronger test uses a rational vector space in \(F[T]\) chosen from the labels alone, of dimension at most \((1-\eta)d/2\) and degree bound \(b\) with \(\log b=o(a/d)\).
The target for the probability that a nonzero member vanishes at \(R\), conditional on \(C,\mathcal E\), is \(\exp(-\eta a/2+o(a))\).

The suggested lower estimate uses that the two pairs are independent with the same law given the word and the successes.
For a distribution on \(O^+/sO^+\), two independent draws agree with probability at least the reciprocal cardinality.
The anticipated logarithmic index is \(a/2+o(a)\), using the passage from \(K\) to \(F\) and the [periodic size in v81](../claims/Yin_C_G0933_v81.md#periods).
That estimate has a [relative Jacobian input](../audits/literature/Ope26u/Yin_U001.md#jacobian) at its recorded scope.
The integral order and the additional factor \(\alpha-\alpha^{-1}\) must be accounted for in the index calculation.

For the other direction, use the cell with exactly the first two signs negative as a free entry and the cells with zero or one negative sign as pivots.
In the linear algebra of the color equations, adding \(v\) in that free entry, subtracting \(v\) in each of the two corresponding singletons and adding \(v\) in the all-positive cell changes \(Y\) by \(4v\) and leaves \(Z\) unchanged.
A fixed residual would prescribe \(Q(Y)\).
The proposed count would require only \(\exp(o(a))\) elements of a relative norm fiber in the [embedding box of v88](../claims/Yin_C_G0933_v88.md#interpolation), including the possible unit multiples.
The [logarithmic bins in v67](../claims/Yin_C_G0933_v67.md#bins) suggest a comparison after fixing ideals.
The individual fiber estimate and the logarithmic volume \(a/2+o(a)\) proposed for the box after division by \(s\) must both be verified before applying [the elimination count](../claims/Yin_C_G0933_v88.md#elimination) over \(F\).
In particular, bounds on a total norm do not individually control small archimedean denominators.
If both proposed probability estimates hold, the apparent saving from the congruence would still leave an exponential range of residuals.
A contradiction would need an extra restriction on the actual residuals.

<a id="autocorrelation"></a>
## Testing ordinary coefficients before taking a residue

In the [finite experiment of v88](../claims/Yin_C_G0933_v88.md#statement) use \(Q_0\) labels, the same \(n,a\) and the regime of [v88, Theorem 2](../claims/Yin_C_G0933_v88.md#scale).
Write \(Z_j(X)=\sum_{\lambda_i=j}W_iX^i\).
For a nonzero rational matrix \(B\) of size \(Q_0\), consider
\[
           H_B(X)=\sum_{j,k}B_{jk}Z_j(X)Z_k(X^{-1}).
\]
The [binary complementary pair convention of Borwein and Ferguson](../audits/literature/BF04/readme.md#edition) motivates the ordinary positive lags.
The matrix and the conditional ternary experiment are different here.

For \(1\le L\le n/2\), ask whether vanishing of the coefficients at lags \(n-L,\ldots,n-1\) for **some** such \(B\), selected after seeing the word, has conditional probability at most
\[
             \exp(-c L/Q_0+2a+o(a)+Q_0^2\log 2)
\]
for an absolute \(c>0\).
The proposed method clears denominators to a primitive integral matrix and takes a nonzero entry modulo two.
This accounts for at most \(2^{Q_0^2}\) matrix choices.
Expose all but the digits of its two labels in separated endpoint blocks.
Taking a difference in each block removes terms depending on only one block.
The remaining polynomial is an ordinary product modulo two, with one block reversed and the relevant monomial shift removed.
A proof still needs the block lengths ensuring that the chosen lags contain the entire product, the cost of the two differences and control of the remaining conditioning.
The suggested last step discards at most two pivot constraints and uses [v69 (12)](../claims/Yin_C_G0933_v69.md#colors) on the other colors.
There is no established bound here for cyclic lags, where terms can coincide after reduction.
For \(L\) comparable to \(n\), the proposed ordinary coefficient estimate would make this event expensive on the \(a\) scale.
A relation only modulo \(P\) could avoid those coefficient constraints.
