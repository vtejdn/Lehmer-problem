---
author: Yin
---

# Integral trace multipliers from the volume of the coefficient lattice

<a id="origin"></a>
## Comparing the minimum with a capacity

I developed the construction for Sheng Yin on 29 December 2026 UTC in [S53](../strategies/Yin_S_G0053.md#remainder), under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [winding estimate](Yin_C_G0966_v3.md#statement) suggests a cost on the scale of the degree times the sum of squared exterior depths for separated roots.
I proposed choosing the multiplier in the norm weighted by the absolute value of the product of the power polynomials.
A research delegate obtained [an estimate for adding the Taylor coefficients to this norm](Yin_C_G0966_v5.md#padding) using the same two-sheeted disk as for the individual lower bound.
This allows the multiplier to depend on the input.
I give a bound for the initial determinant and use it to obtain an integral multiplier and estimates on the whole sequence of successive minima.

<a id="statement"></a>
## The minimum over all nonzero integral multipliers

Use [the trace construction](Yin_C_G0966_v1.md#statement) with \(P\) monic irreducible reciprocal integral of degree \(2g\), \(0<\mu=m(P)\le1\), and every positive power of a root retaining the degree.
Here \(m\) denotes total logarithmic Mahler measure, \(d\omega\) is probability arclength and logarithms are natural.
Write
\[
  S=P_2P_4=(Q_2Q_4)^\sharp,\qquad
  G^\sharp(z)=z^{\deg G}G(z+z^{-1}),\qquad \rho(G)=m(G^\sharp)-\log|\operatorname{lc}G| .
\]
Thus \(S\) is monic squarefree integral of degree \(4g\) with \(S(0)=1\) and \(m(S)=6\mu\).

Let \(F\) be its exterior root set and write \(L=L(F)\) for the [minimum logarithmic capacity cost](Yin_C_G0966_v5.md#statement).
This is the infimum of \(\log\operatorname{cap}K\) over compact \(K\) containing the closed unit disk such that the unbounded component of the complement avoids \(F\), and every closed piecewise smooth curve there has even sum of winding numbers about the points of \(F\) after subtracting the winding at zero from each summand.

For nonzero \(U\in\mathbb Z[X]\) put
\[
  A=[U\sqrt{Q_2Q_4}]_{\infty,+},\qquad B=(A^2-Q_2Q_4U^2)/4,\qquad
  \mathcal C(U)=\rho(B)+m(U^\sharp).
\]
Here \(A\) is the polynomial part with the monic choice of square root, \(B\) is integral and nonzero, and \(\deg B<g+\deg U\).
The [minimum cost](Yin_C_G0966_v4.md#statement) over the indicated \(U\) satisfies
\[
 \boxed{\quad
 \frac{g+1}2 L-O(1)
      \ \le\ \mathcal C_*
      \ \le\ \min_{\substack{0\ne U\in\mathbb Z[X]\\\deg U\le g}}\mathcal C(U)
      \ \le\ 3g L+O(\log(2g)).
 \quad}                                                          \tag{1}
\]
The constants are absolute.
In particular, writing \(E_2(P)=\sum_{P(\alpha)=0,\ |\alpha|>1}\log^2|\alpha|\), there is an integral multiplier of degree at most \(g\) with
\[
                         \mathcal C(U)\le15g E_2(P)+O(\log(2g)).
\]
There is no monicity or cyclotomic condition on the multiplier giving these upper bounds.

Use the norm on real polynomials given by
\[
  \mathcal N(U)^2=\int\left(|A^\sharp|^2+|S||U^\sharp|^2\right)\,d\omega
      \qquad(U\ne0),\qquad \mathcal N(0)=0 .
\]
On each space of degree at most \(n\), the [common padding by monomials](Yin_C_G0966_v5.md#padding) makes both entries linear in the coefficients, so the norm is Euclidean and the restrictions are consistent.
For \(j\ge1\) let \(\lambda_j\) be the smallest radius containing \(j\) real-linearly independent integral polynomials of arbitrary degree in this norm.
These radii exist and
\[
 \boxed{\quad
 0\le \log\lambda_j-\frac{g+j}2 L
    \ll gL+\sqrt{jL\log(2+g+j)}+\log(2+g+j) .
 \quad}                                                          \tag{2}
\]
In particular \(\lim_{j\to\infty} j^{-1}\log\lambda_j=L/2\) for each fixed input.
The same asymptotic equivalence \(\log\lambda_j\sim jL/2\) holds along varying inputs with \(g=o(j)\) and \(\log(2+j)=o(jL)\).

<a id="gram"></a>
## The volume before taking the polynomial part

Fix \(n\ge0\), put \(q=2n+1\) and \(d=4g\), and use
\(M_U(z)=z^n U(z+z^{-1})\) for \(\deg U\le n\).
Let \(H\) be the matrix of the form \(\int |M_U|^2 |S|\,d\omega\) in the basis \(1,X,\ldots,X^n\).
I claim
\[
                     \tfrac12\log\det H
                             \ll (g+n)\log(2+g+n) .                 \tag{3}
\]

For a weight \(V=1,|S|,|S|^2\), denote by \(D_q(V)\) the Gram determinant of \(1,z,\ldots,z^{q-1}\) on the circle with that weight.
Writing \(\Delta\) for the Vandermonde product, we have
\[
  D_q(V)=\frac{1}{q!}\int|\Delta(z_1,\ldots,z_q)|^2
                     \prod_{i=1}^{q} V(z_i)\,d\omega(z_i) .
\]
This follows by expanding the two determinants and permuting the variables so that the first permutation is the identity.
Since \(D_q(1)=1\), Cauchy–Schwarz gives \(D_q(|S|)^2\le D_q(|S|^2)\).
For the roots \(\alpha_1,\ldots,\alpha_d\) of \(S\), monicity gives
\[
  |\Delta(z_1,\ldots,z_q)|^2\prod_i|S(z_i)|^2
  =\frac{|\Delta(z_1,\ldots,z_q,\alpha_1,\ldots,\alpha_d)|^2}
         {|\operatorname{disc}S|}.
\]
The denominator is at least one, since the discriminant of a monic squarefree integral polynomial is a nonzero integer.
Each row of the larger Vandermonde matrix belonging to a point \(u\) has norm at most
\(\sqrt{d+q}\max(1,|u|)^{d+q-1}\).
The product of squared row norms therefore gives
\[
            D_q(|S|^2)\le
      \frac{(d+q)^{d+q}\exp(2(d+q-1)m(S))}
           {q!\,|\operatorname{disc}S|}.                            \tag{4}
\]

Coefficient reversal in the full space of dimension \(q\) preserves the weighted inner product for \(|S|\) since \(S\) has real coefficients.
Use the orthogonal splitting into its two eigenspaces, taking the bases
\[
 \left(z^n,\ z^{n-j}+z^{n+j}\ (1\le j\le n)\right),\qquad
 \left(z^{n-j}-z^{n+j}\ (1\le j\le n)\right).
\]
The combined basis has determinant of absolute value \(2^n\) in monomial coordinates.
The positive space also has the basis \(M_{X^j}\), \(0\le j\le n\), obtained by a triangular change with diagonal one, since the two extreme terms agree for \(j>0\).
Its Gram determinant is \(\det H\).
The Gram determinant on the negative space is at least one.
Indeed each Gram–Schmidt remainder there has leading coefficient \(-1\), by the strictly increasing degrees.
Its squared norm is at least the geometric mean of the product of its squared modulus and \(|S|\), hence at least \(e^{m(S)}\ge1\) by [the circle formula](../audits/literature/Den09/Yin_U001.md#mahler-measure).
For \(n=0\) the empty determinant is one.
Thus \(\det H\le4^n D_q(|S|)\), and (4) proves (3) since \(m(S)\le6\).

<a id="volume"></a>
## Adding the polynomial part

Let \(V_n\) be the covolume of \(\mathbb Z[X]_{\le n}\) in its real span in the norm \(\mathcal N\).
By (3) and [the Taylor volume bound of C966 v5, (4)](Yin_C_G0966_v5.md#padding),
\[
 \log V_n
   \le \frac{(g+n)(g+n+1)}4 L+O\big((g+n)\log(2+g+n)\big).           \tag{5}
\]

Indeed the covolume is the square root of the determinant of the enlarged form in the same basis.
Its extra term uses only the first \(g+n+1\) Taylor coefficients of \(M_U\sqrt S\), reflected about the last coefficient.
The effect of the branch points on these coefficients is included in (5).

For any nonzero real \(U\) of actual degree \(s\) put
\[
           h(U)=\int\log\max(|A^\sharp|^2,|S||U^\sharp|^2)\,d\omega .
\]
Then
\[
   2\log \mathcal N(U)\ge h(U)
        \ge2\log|\operatorname{lc}U|+(g+s+1)L .                     \tag{6}
\]
The first inequality is the arithmetic-geometric mean inequality for the sum in the norm.
The second is [C966 v5, (2)](Yin_C_G0966_v5.md#height) for \(a=A^\sharp\) and \(M=U^\sharp\), whose common constant term is \(\operatorname{lc}U\).
The [order of agreement](Yin_C_G0966_v1.md#trace) is \(2(g+s)-\deg B\ge g+s+1\) also for real coefficients.

Orthogonalizing the basis \(1,X,\ldots,X^n\) gives monic remainders of successive degrees, so (6) also proves
\[
                  \log V_n\ge \frac{(n+1)(2g+n+2)}4 L .             \tag{7}
\]
In particular \(\lim_{n\to\infty} n^{-2}\log V_n=L/4\) for fixed input.

<a id="successive"></a>
## Independent integral vectors

We have \(L>0\) by [the single root bound in C966 v5, (6)](Yin_C_G0966_v5.md#odd), since there is an interior root and the roots are simple.
For integral \(U\), (6) bounds the degree in terms of the norm at fixed input.
Each ball consequently contains only finitely many integral vectors.
This proves existence of \(\lambda_j\), and every \(j\) independent polynomials include one of degree at least \(j-1\).
Thus the lower bound in (2) follows from (6).

Apply [Minkowski's second theorem on the Euclidean ball](../audits/literature/Hen02/Yin_U001.md#minima) in the space of degree at most \(n\), of real dimension \(n+1\).
Each successive minimum there is at least the corresponding unrestricted one.
It follows from (5) that
\[
 \sum_{i=1}^{n+1}\log\lambda_i
 \le \log V_n+\frac{n+1}{2}\log(n+1)
 \le \frac{(g+n)(g+n+1)}4 L+O\big((g+n)\log(2+g+n)\big).             \tag{8}
\]
The same upper bound applies to the sum with the degree restriction retained.
The sum of the lower bounds from (2) is the right side of (7).
Hence the sum of nonnegative excesses over these lower bounds is at most
\[
             \frac{g^2}{4}L+O\big((g+n)\log(2+g+n)\big),
\]
since \((g+n)(g+n+1)-(n+1)(2g+n+2)=g^2-g-2n-2\).

Take \(n=j+k-2\), \(k\ge1\).
Over \(j\le i\le n+1\), use monotonicity of the minima to obtain
\[
  \log\lambda_j-\frac{g+j}2 L
    \le \frac{k-1}{4} L+\frac{g^2}{4k}L
           +O\left(\frac{g+j+k}{k}\log(2+g+j+k)\right).
\]
Set \(T=\log(2+g+j)\) and take
\(k=g+\min(j,\lceil\sqrt{jT/L}\rceil)\).
Then the first two terms are \(O(gL+\sqrt{jLT})\), the logarithm is \(O(T)\), and \(jT/k\le T+\sqrt{jLT}\).
This proves (2) and the stated limits.

<a id="cost"></a>
## Passing to the cost

For \(n=g\) the least length in that finite space is at most the geometric mean of its successive minima.
Thus (8) with the degree restriction retained gives some nonzero integral \(U\) of degree at most \(g\) with
\[
               \log\mathcal N(U)
          \le\frac{(2g)(2g+1)}{4(g+1)}L+O(\log(2g))
          \le gL+O(\log(2g)).
\]
For every nonzero integral \(U\), [the elementary bounds in C966 v1](Yin_C_G0966_v1.md#limits) give
\[
 \rho(B)+\log(2|\operatorname{lc}B|)\le h(U),\qquad
                   2m(U^\sharp)\le h(U).
\]
Since \(|\operatorname{lc}B|\ge1\), we have \(\mathcal C(U)\le3h(U)/2\le3\log\mathcal N(U)\).
This proves the upper bound in (1).

The [individual lower bound of C966 v5](Yin_C_G0966_v5.md#statement) gives the other side since \(m(U^\sharp)\ge\rho(U)\) for integral \(U\).
The [radial cut bound there](Yin_C_G0966_v5.md#odd) gives
\[
           L\le\tfrac14\sum_{\xi\in F}\log^2|\xi|
             =\tfrac14(2^2+4^2)E_2(P)=5 E_2(P) .
\]
This proves the exterior square sum estimate.

For a hypothetical shrinking sequence of [strict records](Yin_C_G0933_v35.md#records) of Salem type the same comparison gives
\[
              \log(1+3\mu^2)\le L\le5\mu^2,\qquad
                        \mathcal C_*\asymp g\mu^2 .
\]
Indeed [the degree estimate used for the winding bound](Yin_C_G0966_v3.md#consequences) gives \(\log(4g)+2\mu\gg\mu^{-1/3}\), so \(\log(2g)=o(g\mu^2)\).
In general (1) determines the order of the cost when \(gL\) dominates \(\log(2g)\).
It leaves an additive logarithmic loss for smaller capacities.
The upper bound does not give a contradiction to the [necessary logarithmic cost](Yin_C_G0966_v1.md#statement) on unrestricted shrinking records.

## Assessment history

### Decision volume

| Field | Value |
| --- | --- |
| date | 2026-12-29T06:28 |
| status | proved |
| reason | I accept the upper construction and the estimates on the successive minima. The discriminant controls the full Gram matrix and reversal gives the trace lattice with the correct dimension. The same capacity governs the lower bound. The additive logarithmic loss remains relevant for small capacity. |

| Relation | Target | Scope |
| --- | --- | --- |
| support | [Origin](#origin) | Attribution, choice of weight and motivational comparison with winding. |
| statement | [Statement](#statement) | Input hypotheses, absolute bounds, multiplier ranges, Euclidean norm and both regimes for the minima. |
| argument | [Initial Gram matrix](#gram) | All nonnegative degree bounds, weight comparison, discriminant, reversal, empty block and (3)–(4). |
| argument | [Volume](#volume) | Real span, shorter degrees, leading coefficient, (5)–(7) and the volume limit. |
| argument | [Independent vectors](#successive) | Attainment, restricted and unrestricted (8), excesses, rounding, uniform (2) and limits. |
| argument | [Cost](#cost) | Degree at most \(g\), conversion to the two costs, (1), exterior square sum, Salem rate and limits of the method. |
| dependency | [Trace data](Yin_C_G0966_v1.md#statement) | Full powers, distinct reciprocal factors, degree, integrality and necessary logarithmic cost. |
| dependency | [Trace identity](Yin_C_G0966_v1.md#trace) | Truncation, integral remainder, nonsquareness and order of contact for real coefficients. |
| dependency | [Height bounds](Yin_C_G0966_v1.md#limits) | Both lower estimates including the leading coefficient and scope of the record comparison. |
| support | [Winding](Yin_C_G0966_v3.md#statement) | Single-root maximum and real alternating sum as motivation only. |
| dependency | [Degree estimate](Yin_C_G0966_v3.md#consequences) | Lower bound for the logarithm of the degree on shrinking Salem records. |
| dependency | [Least cost](Yin_C_G0966_v4.md#statement) | Unrestricted integral search, fixed-input finiteness and attainment. |
| support | [Taylor estimate attribution](Yin_C_G0966_v5.md#origin) | Division of the determinant calculation and the integral vector question. |
| dependency | [Capacity and cost](Yin_C_G0966_v5.md#statement) | Winding condition, complex multiplier range and first inequality of (1). |
| dependency | [Contact estimate](Yin_C_G0966_v5.md#height) | Equation (2) for the actual unpadded leading coefficient and nonzero error. |
| dependency | [Taylor section](Yin_C_G0966_v5.md#padding) | Equation (4), common padding, monomial basis, reflection and real determinant ratio. |
| dependency | [Capacity comparisons](Yin_C_G0966_v5.md#odd) | Singleton positivity, separated lists, radial upper bound and Salem lower bound. |
| dependency | [Strict records](Yin_C_G0933_v35.md#records) | Strict degree decreases, eventual reciprocity and degree preservation for every positive power. |
| dependency | [Circle formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability integral, natural logarithm, integrability and Jensen formula with unit circle zeros. |
| dependency | [Euclidean minima](../audits/literature/Hen02/Yin_U001.md#minima) | Preprint pages 1–2, full rank in the real span, ball volume and the upper bound for the product. |
| review | [R2598](../audits/reviews/Yin_R_G2598_v1.md#finding) | Independent review of the entire argument, including the volume estimate, successive minima, conversion of the norm to cost and conditional Salem comparison. |

## Current assessment

[Selected decision](#decision-volume)
