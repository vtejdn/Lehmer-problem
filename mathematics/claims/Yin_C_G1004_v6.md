---
author: Yin
---

# Distinct zeros after a reciprocal differentiation

<a id="origin"></a>
## Can the middle term have few distinct zeros?

I developed this test on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The [differential equation route](../strategies/Yin_S_G0071.md#mechanism) suggests dividing by a rational function \(U\) and applying an operator killing two monomials, one for each end of the polynomial.
If the resulting function has few distinct zeros, reciprocity places its first term near the middle.
Its coefficient at that term supplies the normalization needed to compare two boundary logarithms.

<a id="statement"></a>
## A lower bound for the number of zeros

Use the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with multiplicities and natural logarithms and the [circle integral](../audits/literature/Hay59/Yin_U001.md#hay59-u001), with \(\nu\) probability arclength.
Write \(\theta=z\,d/dz\) and \(\|F\|_\infty=\max_{|z|=1}|F(z)|\) for a polynomial.
Fix \(A\ge1\) and an integer \(L\ge1\).
Let \(P\in\mathbb Z[z]\) have degree \(N\ge3\), \(P(0)=1\) and \(P(z)=\epsilon z^N P(1/z)\) with \(\epsilon=1\) or \(-1\).
Take
\[
  U=\prod_{b\mid L}(1-z^b)^{e_b},\quad e_b\in\mathbb Z,\qquad
  \log\|P\|_\infty\le A\sqrt N\log N,\qquad
  \sum_{b\mid L} b |e_b|\le A\sqrt N\log N .                           \tag{1}
\]
Put
\[
    w=\sum_{b\mid L}b e_b,\qquad M=N-w,\qquad H=P/U,\qquad
                       G=\theta(\theta-M)H .
\]
There is a \(\delta(A,L)>0\) such that, if \(0<m(P)<\delta(A,L)\), then \(G\ne0\) and
\[
                  \boxed{\quad \#\{z\ne0:G(z)=0\}>
                              \frac{\sqrt N}{2(\log N)^9} .\quad}     \tag{2}
\]
The count uses distinct finite zeros of the rational function after common division.
One may take \(U=1\).
No initial agreement with \(U\) is assumed beyond the constant term.

<a id="degree"></a>
## A degree bound from the angular support of a polynomial

First we prove that for any nonzero integer polynomial \(W\) with \(B\) distinct nonzero roots,
\[
                 \deg W-\operatorname{ord}_0 W
                             \ll B\log\|W\|_\infty                     \tag{3}
\]
with an absolute constant.
Remove the power of \(z\) at zero, preserving \(\|W\|_\infty\), and let \(n\) be the remaining degree.
We may suppose \(n>0\).
The leading and constant coefficients of the remaining polynomial have modulus at least one.
Consequently
\[
          \sum_{W(x)=0,\ x\ne0}\big|\log |x|\big|\le 2m(W),\qquad
     \|\log|W|\|_1\le 2\log\|W\|_\infty ,
\]
where the sum counts multiplicity and \(\|\cdot\|_1\) is taken with respect to \(\nu\).
For the first inequality compare the roots with their inverses using the reversed polynomial, and for the second use the nonnegative mean.

Let \(\sigma\) put unit mass at the phase of each nonzero root with repetitions and let \(\tau\) replace each of these masses by the Poisson probability at its phase with radius \(\exp(-|\log|x||)\), retaining a point mass for radius one.
For the Fejér kernel \(F_k\) and the multiplier \(\mathcal D\) of [C1004 v4 (5)](Yin_C_G1004_v4.md#kernels),
\[
 \|F_k*\tau-n\|_1=2\|(\mathcal D F_k)*\log|W|\|_1
                                      \ll k\log\|W\|_\infty .
\]
Indeed the Fourier coefficients of the centered factor logarithm are those of its Poisson probability multiplied by \(-1/(2|j|)\) at nonzero index \(j\), as in [C904 v334](Yin_C_G0904_v334.md#smoothing).
Replacing the Poisson probability of radius \(e^{-s}\) at phase one by a point mass at one changes the smoothed function by \(O(ks)\) in \(L^1\).
The derivative in \(s\) of the smoothed function is minus the convolution of \(\mathcal D F_k\) with that probability, by the finite Fourier sum.
Integrate its norm from zero to \(s\) and rotate to the desired phase.
The radial bound above now gives
\[
                         \|F_k*\sigma-n\|_1\ll k\log\|W\|_\infty .
\]
By the tail estimate in (5) there, the integral of \(F_k\) outside an arc of radius \(D/k\) at one is at most \(1/4\) for a sufficiently large absolute \(D\).
Choose \(k=\lceil 10D B\rceil\).
The arcs about all phases have normalized length at most \(1/4\), and outside them the integral of \(F_k*\sigma\) is at most \(n/4\).
The last norm is therefore at least \(n/2\), proving (3).

<a id="center"></a>
## Locating the first nonzero term

Suppose along a sequence that \(m(P)\to0^+\) and the conclusion fails.
Bounded degree is impossible by finiteness of the integral coefficient lists in (1), so \(N\to\infty\).
Now \(M=N+O_A(\sqrt N\log N)>0\).
As \(H\) is regular at zero with constant one, \(G=0\) would give \(H=1+c z^M\) by the Taylor coefficients.
In fact
\[
                  H(z)=\eta z^M H(1/z),\qquad
                      \eta=\epsilon(-1)^{\sum_{b\mid L} e_b},
\]
so the coefficient \(c\) would be \(\eta\).
Every zero or pole of \(U(1+\eta z^M)\) would lie on the circle, contradicting positive measure.
We may thus assume \(G\ne0\) with at most the right hand side of (2) distinct nonzero zeros.

Write \(E=1-z^L\), \(R=\theta U/U\), and
\[
 \begin{split}
 W&=E^2 U G\\
  &=E^2\big(\theta^2 P-(2R+M)\theta P+
                                 (R^2-\theta R+MR)P\big).             \tag{4}
 \end{split}
\]
This follows twice from \(\theta(F/U)=(\theta F-RF)/U\).
The polynomial
\[
   ER=-\sum_{b\mid L} b e_b z^b(1+z^b+\cdots+z^{L-b})
\]
is integral of degree at most \(L\), and \(E^2\theta R=E\theta(ER)-(ER)\theta E\) is integral of degree at most \(2L\).
Thus \(W\) is a nonzero integer polynomial of degree at most \(N+2L\).
Differentiation of each coefficient and (1) show
\[
                       \log\|W\|_\infty\ll_{A,L}\sqrt N\log N.         \tag{5}
\]
Indeed each coefficient of \(P\) has modulus at most \(\|P\|_\infty\) by Fourier integration, each Euler derivative multiplies it by at most \(N\), and the coefficients after clearing \(R,\theta R\) in (4) are bounded by \(O_{A,L}(N^2)\).

The change \(F(z)\mapsto z^M F(1/z)\) exchanges \(\theta\) with \(M-\theta\), fixing the product \(\theta(\theta-M)\) under this exchange.
Thus \(G(z)=\eta z^M G(1/z)\).
Using the reversal of \(U\) and \(E^2\) gives \(W(z)=\epsilon z^{N+2L}W(1/z)\).
The number of distinct nonzero roots of \(W\) is at most the corresponding number for \(G\) plus \(L\).
Since \(E(0)=U(0)=1\), putting \(a=\operatorname{ord}_0G=\operatorname{ord}_0W\) in (3) and (5) yields
\[
             N+2L-2a=\deg W-a
                        \ll_{A,L} \frac{N}{(\log N)^8}.
\]
It follows that \(a/N\to1/2\) and \(a<M\).
Write \(H=\sum_{j\ge0} h_j z^j\) at zero.
All \(h_j\) are integers by (1), and the coefficient of \(G\) at \(j\) is \(j(j-M)h_j\).
Hence
\[
          H=1+h_a z^a+O(z^{a+1}),\qquad
          |[z^a]G|=a(M-a)|h_a|\ge N^2/8                              \tag{6}
\]
eventually.

<a id="comparison"></a>
## Comparing the two boundary logarithms

We use the integrated positive logarithm
\(I(f)=\int\log^+|f|\,d\nu\).
We claim
\[
                           I(G/(N^2 H))\ll_{A,L}1.                    \tag{7}
\]
In fact by [the half moment estimate](Yin_C_G0904_v337.md#derivative), for every complex polynomial \(Q\) of degree \(n\ge1\),
\[
                  \int\left|\frac{\theta Q}{nQ}\right|^{1/2}
                                                     d\nu\le4 .
\]
The proof there sums over all linear factors and permits repeated roots.
The estimate gives \(I(\theta Q/(NQ))\ll1\) if \(n\le N\), for example using \(\log^+t\le2\sqrt t\).
Apply it to \(P\) and to \(\theta P\), both of degree \(N\).
Their two quotients multiply to \(\theta^2P/(N^2P)\).
For \(R/N\) and \(\theta R/N^2\), the numerator bounds after clearing by \(E\) and \(E^2\) give the same conclusion directly because \(I(1/E)\) is finite for fixed \(L\).
Now divide (4) by \(N^2 E^2P\).
The result is \(G/(N^2H)\), and \(M/N\) is bounded.
Add the bounds for products and for a fixed sum, using \(\log^+|\sum_{i=1}^b v_i|\le\log b+\sum_{i=1}^b\log^+|v_i|\), proving (7).

Put \(f=\log|H|\) and \(f_1=\log|G/N^2|\).
Their means are \(m(P)\) and \(m(W)-2\log N\), respectively, since \(U,E\) have mean logarithm zero.
The latter mean is at least \(-\log8\) by (6) and Jensen's formula for \(W/z^a\), which has constant coefficient \([z^a]G\).
As \(\int (f_1-f)_+\,d\nu\) is bounded by (7), we obtain
\[
               \|f_1-f\|_1\ll_{A,L}1,\qquad
                             m(W)\le 2\log N+O_{A,L}(1).             \tag{8}
\]

Write \(U=U_+/U_-\) by separating the positive and negative exponents.
Apply [C1004 v4 (1)–(4)](Yin_C_G1004_v4.md#statement) with the same \(P,U,H,L\) and with comparison function
\[
                    \frac G{N^2}=\frac{W U_-}{N^2 E^2 U_+}.
\]
The integer numerator \(W U_-\) has measure \(m(W)\).
Its distinct nonzero zeros lie among those of \(G\) and the \(L\)-th roots of unity.
Their number is at most \(\sqrt N/(\log N)^9\) eventually.
The denominator after moving the constant outside has only the allowed zeros.
The order in (6) exceeds \(N/3\), and (8) supplies the remaining hypotheses after increasing the fixed constant in that result.
It gives a positive lower bound for \(m(P)\) on the proposed sequence, a contradiction.

Thus (2) holds for a suitable \(\delta(A,L)>0\).
The count is a restriction on the differentiated quotient.
It does not assert a bound for the number of roots of \(P\) off the circle.

## Assessment history

### Decision zeros-after-differentiation

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:01 |
| status | proved |
| reason | I adopt (1)–(8) after R2975. I checked the passage from Poisson probabilities to angular point masses, the span after removing the initial power, both normalizations of the differentiated quotient and the count after clearing the fixed poles. The bound concerns distinct finite nonzero zeros of the new function. It uses no initial agreement assumption beyond the constant term. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1004 v6](#statement) | A growing lower bound on the number of distinct zeros of the displayed rational function when total measure is sufficiently small and positive. |
| argument | [Angular support](#degree) | Span from the number of distinct nonzero roots and the circle maximum. |
| argument | [First term](#center) | Reversal, clearing and the coefficient at the first discrepancy. |
| argument | [Logarithmic comparison](#comparison) | Integrated derivative estimate and application with the same rational function. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including boundary roots. |
| dependency | [C1004 v4](Yin_C_G1004_v4.md#kernels) | Norm and tail bounds on the circle. |
| dependency | [C904 v334](Yin_C_G0904_v334.md#smoothing) | Poisson probabilities of reflected linear factors. |
| dependency | [C904 v337](Yin_C_G0904_v337.md#derivative) | Half moment of the normalized logarithmic derivative. |
| dependency | [C1004 v4](Yin_C_G1004_v4.md#statement) | Gap from the boundary approximation. |
| review | [R2975](../audits/reviews/Yin_R_G2975_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-zeros-after-differentiation)
