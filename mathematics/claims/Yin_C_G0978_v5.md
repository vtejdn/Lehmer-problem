---
author: Yin
---

# Pointwise logarithm estimates for three small directions

<a id="statement"></a>
## One algebraic integer controls the exceptional embeddings

On 29 December 2026 UTC I investigated [the rotation test over growing fields](../strategies/Yin_S_G0057.md#cyclotomic) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [averaged comparison](Yin_C_G0972_v2.md#statement) bounds the mean of the three negative logarithms that arise at the first discrepancy.
To pass to an individual limiting series we will need pointwise control.
The product of the three leading coefficients has bounded house because a negative logarithm contributes exponential decay to that product.

Use [logarithmic Mahler measure and radial log maximum](Yin_C_G0917_v20.md#determinant) \(m,h_s\) with probability arclength and radius \(e^{-s}\) for the latter.
Use \(h_s\) also for a row of any finite length and write \(\log^\pm t=\max(0,\pm\log t)\).
At index \(i\) use algebraic integer coefficients and all embeddings \(\sigma\) of a number field containing the data at that index.
Write \(\mathbb E\) for the uniform mean over those embeddings and \(H(x)=\max_\sigma|\sigma x|\).
There is no degree bound on the field.

Suppose \(X_i,Y_i\) are polynomials with these coefficients and constant terms one, with
\[
 b_i=\operatorname{ord}_0(X_i-Y_i)\in[1,\infty),\qquad
 \max_\sigma\big(m(X_i^\sigma)+m(Y_i^\sigma)\big)\to0 .
\]
Let \(Z_i\) be nonzero algebraic integers with \(H(Z_i)\le e^A\) for a fixed \(A\ge1\).
Assume for each integer \(L\ge2\) and all sufficiently late \(i\) depending on \(L\) that
\[
  h_{1/(Lb_i)}(X_i^\sigma,Y_i^\sigma)
           \le A\big(\log(2L)+\log^-|\sigma Z_i|\big)
                              \qquad\text{for all }\sigma .           \tag{1}
\]
Put \(\ell_{n,i}=[z^n]\log(X_i/Y_i)\), with constant zero.
Then for each such \(L\), eventually
\[
 \begin{split}
 \#\{n\le Lb_i:\ell_{n,i}\ne0\}&\le B_L,\\
 \sum_{n\le Lb_i}|\sigma\ell_{n,i}|&\le B_L(1+\log^-|\sigma Z_i|)
                                   \qquad\text{for all }\sigma,\\
 B_L&=\exp(C_A\log^3(2L)).
 \end{split}                                                         \tag{2}
\]
The integer \(\operatorname{lcm}(1,\ldots,L)\) clears every denominator in this range, giving algebraic integers.
Here \(C_A\) depends only on \(A\).
We also have, without assuming (1) or introducing \(Z_i\), the absolute estimate for all sufficiently late \(i\)
\[
                 |\sigma\ell_{b_i,i}|
                        \ll 1+h_{1/(2b_i)}(X_i^\sigma,Y_i^\sigma).
                                                                        \tag{3}
\]

<a id="triples"></a>
## Applications to the three directions

Use at each index, suppressing \(i\), a row \(x=(A,B,C)\) of polynomials with algebraic integer coefficients and a relation with nonzero algebraic scalars
\[
 aA=bB+cC,\qquad A(0)=C(0)=1,\qquad B=z^r+O(z^{r+1}),\quad r\ge0,
 \qquad \max_\sigma\sum_{j=1}^3m(x_j^\sigma)\longrightarrow0.
\]
The polynomial \(A\) and scalar \(b\) are independent of the constant \(A\) in (1) and the index \(b_i\) there.
For all sufficiently late indices the following conclusions hold with absolute constants.

1. For \(r>0\) put \(Z=\kappa=b/a\).
   This is a nonzero algebraic integer of bounded house.
   We have \(A-C=\kappa B\) and
   \[
    h_s(A^\sigma,C^\sigma)\ll1+\log^+(1/(rs)),\qquad
    h_s(x^\sigma)\ll 1+\log^-|\sigma Z|+\log^+(1/(rs))
                       \quad(s>0).                                    \tag{4}
   \]
   In (2) we can use \(X=C,\ Y=A,\ b_i=r\) with controlling integer one.
2. Take polynomials \(Q,P,T\) with the same normalization as \(A,B,C\), respectively, with algebraic integer coefficients and \(aQ=bP+cT\).
   Require each of their logarithmic measures at every embedding to be zero.
   Put \(y=(1,P/Q,T/Q)\) and suppose
   \(2r<J=\operatorname{ord}_0(B/A-P/Q)<\infty\).
   Write
   \[
          d_{jk}=[z^J](x_jy_k-x_ky_j)\quad (j<k),
                    \qquad Z=\prod_{j<k}d_{jk}.
   \]
   This \(Z\) is a nonzero algebraic integer of bounded house, and
   \[
   \begin{split}
        \max_{j<k}|\sigma d_{jk}|+\sum_{j<k}\log^-|\sigma d_{jk}|
                          &\ll 1+\log^-|\sigma Z|,\\
        h_s(x^\sigma)+h_s(y^\sigma)&
                  \ll1+\log^-|\sigma Z|+\log^+(1/(Js))\quad(s>0).
   \end{split}                                                        \tag{5}
   \]
   In (2) we can use this \(Z\) and either of the pairs
   \[
            (X,Y)=(z^{-r}BQ,z^{-r}AP),\qquad (CQ,AT)
   \]
   with \(b_i=J-r,J\), respectively.
   This includes \(r=0,\ P=Q=T=1\).

<a id="ordered"></a>
## The coefficient estimates

Use [the ordered inequality of C972 v1](Yin_C_G0972_v1.md#ordered) before averaging.
For fixed \(L\) let \(n_1<\cdots<n_H\) be the occupied indices through \(Lb_i\).
At a single embedding the reflected logarithm argument there gives, for \(1\le h\le H\),
\[
 \sum_{j\le h}\frac{|\sigma\ell_{n_j,i}|}{j+1}
 \ll (1+h_{1/(Lb_i)}(X_i^\sigma,Y_i^\sigma))\log(2L)
                       +\epsilon_i\sum_{j\le h}|\sigma\ell_{n_j,i}|,
                           \qquad\epsilon_i\to0 .                     \tag{6}
\]
Indeed the \(L^1\) norm of the log modulus ratio on that circle is at most twice the pair height by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) and the two unit constants.
The sum of the two log means is bounded by the maximum measure sum in our hypothesis.
That maximum replaces the product of the degree and the averaged sum in the reflection error there, uniformly over embeddings.
The cutoff and ordered coefficient steps are pointwise.
Taking \(L=2,\ h=1\) and absorbing the last term proves (3).

Under (1), the mean of \(\log^-|\sigma Z_i|\) is at most \(A\) by the norm and the house bound.
Consequently averaging (6) gives (3) of the cited ordered estimate with a constant depending only on \(A\).
The [earlier divisor argument](Yin_C_G0972_v1.md#divisors) gives the claimed denominators and a mean modulus at least one at every occupied index with no occupied proper divisor.
Thus the [doubling argument](Yin_C_G0972_v1.md#doubling) applies unchanged and gives the count in (2).
For each fixed \(L\) we can therefore absorb the error in (6) also at \(h=H\) and at every embedding, since the smallest weight on the left is at least \(1/(B_L+1)\).
This proves (2) after increasing \(C_A\) to absorb the logarithmic factors.

<a id="control"></a>
## The product of the discrepancies

The [positive order argument in C972 v2](Yin_C_G0972_v2.md#delay) applies at a single embedding with \(r>0\).
The zeroth and \(r\)-th coefficients give the asserted relation and integrality of \(\kappa\).
The three zero counts cost at most the measure sum at this embedding, bounded by one eventually.
This gives the first bound of (4), and Jensen on \(A-C\) at depth \(1/r\) bounds \(\log|\sigma\kappa|\) above by an absolute constant.
Using \(B=(A-C)/\kappa\) gives the other bound of (4).
The first bound implies (1) with controlling integer one.

In the second case the common linear relation and the nonzero minor of order \(J\) give the same order for each of the three minors by [the cross product calculation](Yin_C_G0972_v2.md#cross).
Each \(d_{jk}\) is integral by division at \(Q(0)=1\).
Jensen and measure zero give the required omissions for \(P/Q,T/Q\) and radial log mean zero for \(Q\).
Write
\[
          L_\sigma=\sum_{j<k}\log^-|\sigma d_{jk}|.
\]
For \(r_1=r_3=0,\ r_2=r\) put \(X_{jk}=z^{-r_j-r_k}x_jy_k\), \(Y_{jk}=z^{-r_j-r_k}x_ky_j\).
Use \(W_\sigma(s)\) for the sum of their three pair heights at this embedding.

The radial estimate (4) of the cited calculation holds at this one embedding before averaging, with the measure sum bounded by one.
In its next Jensen step, replace the use of the norm by keeping the three leading logarithms.
The distinct zero sum of a minor at depth \(u+s/2\) away from zero is then at most
\[
     W_\sigma(u+s/2)/3+\log2+J(u+s/2)+L_\sigma/3 .
\]
Indeed the three zero sets coincide, and each individual upper bound has the extra term \(-\log|\sigma d_{jk}|\).
Thus the same strict contraction and summation for \(0<u\le1/(2J),\ 0<s\le1/J\), followed by monotonicity, give for every \(t>0\)
\[
      W_\sigma(t)\ll1+L_\sigma+\log^+(1/(Jt)).
\]
In the [row recovery](Yin_C_G0972_v2.md#rows), the least leading logarithm is at least \(-L_\sigma\).
Hence the sum of the two row heights has this same upper bound.

Apply (3) to \(QX_{jk},QY_{jk}\).
These polynomials have constant one and measure sum tending uniformly to zero since multiplication by entries of \(Qy\) costs zero.
Their difference has order \(b_i=J-r_j-r_k\) between \(J/2\) and \(J\), with coefficient \(d_{jk}\), also the initial coefficient of their log ratio.
At \(1/(2b_i)\) the pair height is bounded by the sum \(W_\sigma(1/(2b_i))\) since all pair heights are nonnegative and \(Q\) has radial mean logarithm zero.
Therefore
\[
  |\sigma d_{jk}|\le C_0(1+L_\sigma),\qquad
  |\sigma Z|\le e^{-L_\sigma} C_0^3(1+L_\sigma)^3
\]
with absolute \(C_0\ge1\).
In particular \(H(Z)\) is bounded absolutely.
Taking logarithms and using \(3\log(1+t)\le t/2+O(1)\) gives \(L_\sigma\ll 1+\log^-|\sigma Z|\).
This proves (5).
The two pairs in the statement are two of these cleared pairs up to order, so the estimate on \(W_\sigma\) gives (1) at \(1/(Lb_i)\).
This proves the last application of (2).

## Assessment history

### Decision estimates

| Field | Value |
| --- | --- |
| date | 2026-12-29T12:55 |
| status | proved |
| reason | I accept the pointwise estimates under uniform convergence of the measure sums over the embeddings. R2666 checks the count before the final pointwise absorption and the common leading product needed to control the negative logarithms. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | Both coefficient and triple estimates, quantifiers, normalizations, (1)–(3), denominators and dependence on the height bound. |
| argument | [Three directions](#triples) | Both row hypotheses, (4)–(5), all depths, house bounds and the two uses of (2). |
| argument | [Ordered estimate](#ordered) | Pointwise reflection error, (6), first rank, averaging, counting and final absorption. |
| argument | [Product control](#control) | Positive order, all three discrepancies, contraction, row recovery, polynomial pairs and product estimate. |
| support | [Earlier count](Yin_C_G0972_v1.md#statement) | Original degree restriction and distinction between the count and finiteness. |
| dependency | [Divisors](Yin_C_G0972_v1.md#divisors) | Integral recursion, norm lower bound and denominator clearing. |
| dependency | [Ordered coefficients](Yin_C_G0972_v1.md#ordered) | Single-embedding construction through prefix correction and the rank estimate. |
| dependency | [Doubling](Yin_C_G0972_v1.md#doubling) | Exceptional positions, absorption, growth, rounding and order of choices. |
| dependency | [Averaged comparison](Yin_C_G0972_v2.md#statement) | Comparison with the three averaged logarithm bounds and row hypotheses. |
| dependency | [Cross products](Yin_C_G0972_v2.md#cross) | Common zeros, normalized orders, (4) before averaging, Jensen and iteration. |
| dependency | [Row recovery](Yin_C_G0972_v2.md#rows) | Embedding-dependent minimum, both cases of (6), integration and all depths. |
| dependency | [Positive order](Yin_C_G0972_v2.md#delay) | Single pair, preimages of three values and the leading coefficient before averaging. |
| dependency | [Radial means](Yin_C_G0917_v20.md#determinant) | Pair means, order correction and both zero counts in (4). |
| dependency | [Centered formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen with initial monomials, multiplicity and circle roots. |
| review | [R2666](../audits/reviews/Yin_R_G2666_v1.md#finding) | Independent review of both applications and the bounds with no degree limit. |

## Current assessment

[Selected decision](#decision-estimates)
