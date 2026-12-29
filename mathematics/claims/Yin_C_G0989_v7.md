---
author: Yin
---

# Linear cyclotomic multiplicity on folded signed paths and the cost of the other roots

<a id="origin"></a>
## Can a short list of block lengths give a highly repeated cyclotomic factor?

On 29 December 2026 UTC I investigated [the mixed lengths of S65](../strategies/Yin_S_G0065.md#mixtures) as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher asked whether the [large multiplicity required in v5](Yin_C_G0989_v5.md#statement) can actually occur over the integers with bounded block lengths, and how much the remaining roots then contribute.
I obtain linear multiplicity for two fixed cyclotomic factors using only lengths two and three and positive joins.
The construction first squares a determinant with two extra coordinates and then uses a block of length three to transfer a large power to an actual path.
The remaining roots force linear growth of the total logarithmic measure in this example.
We also bound their cost for general starting paths.

The [decoding of the binary word in v5](Yin_C_G0989_v5.md#words) uses the complete word, including the positions and lengths of the zero runs.
In particular a maximal run of \(a\) zeros specifies a block of length \(a+2\) by adjoining one neighboring one at each end.
The lengths of the runs of ones alone would omit this information.
The present construction works over the integers throughout the folding step.

<a id="construction"></a>
## Paths and folds

Use the [signed paths of C989 v2](Yin_C_G0989_v2.md#statement).
Each block has length at least two and alternating diagonal signs, with diagonal magnitudes one at the ends and two inside.
The superdiagonal is one and the subdiagonal is minus one inside blocks and an arbitrary sign at each join.
For a path \(U\), let \(Q_U(t)=\det(tI-J_U)\) and let \(b(U)\) be the product of **all** subdiagonal entries.
Write \(U^\leftarrow\) for the path with diagonal and subdiagonal lists each reversed, retaining superdiagonal one.
For any monic trace polynomial \(Q\) write
\[
  P_Q(z)=z^{\deg Q}Q(z+z^{-1}),\qquad \mu(Q)=m(P_Q)
\]
with [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) and natural logarithms.
Use probability arclength \(\nu\) on the unit circle.

All new joins in a concatenation below are positive.
Let \(C_a\) be the block of length two with diagonal \(a,-a\), \(a=\pm1\), and let \(B\) be the block of length three with diagonal \(1,-2,1\).
Define the two folds
\[
         \mathcal D_\epsilon(U)=U\, C_{\epsilon b(U)}\, U^\leftarrow,
                  \qquad \epsilon=\pm1.
\]
Start with any nonempty path \(U_0\) of the stated form.
For \(i=1,\ldots,k\) choose arbitrary \(\epsilon_i=\pm1\) and set \(U_i=\mathcal D_{\epsilon_i}(U_{i-1})\).
The full path is
\[
             W_k=\mathcal D_+(U_k)\, B\, \mathcal D_-(U_k).
\]
Use two auxiliary polynomials \(R_i,F_i\) for \(U_i\).
The first is the characteristic polynomial after adjoining one vertex of diagonal zero on the right, and the second after adjoining such a vertex on both sides.
The auxiliary vertices have coupling one in both directions and are absent from \(W_k\).

Put \(F=F_0,\ f=\deg F=|U_0|+2,\ N=2^k\), where \(|U|\) counts vertices.
Write \(r_0\) for the number of blocks of \(U_0\), and put
\[
            \Delta=4r_0-2\sum_{\text{joins of }U_0} b_j
                                     \ \ge\ 2r_0+2
\]
using just the signs \(b_j\) at the joins in this sum.

<a id="statement"></a>
## The exact power and the other roots

The full length is \(4Nf-1\).
For \(k\ge2\) we have
\[
           Q_{W_k}=F^{N/2} V_k,\qquad
           \gcd(F,V_k)=1,\qquad
           |\operatorname{Res}(F,V_k)|=4^f.                        \tag{1}
\]
Thus every root of \(F\) occurs with its multiplicity multiplied by exactly \(N/2\).
Every root of \(V_k\) has multiplicity at most \(4f\).

In particular for \(U_0=C_+\) we have \(F=(t^2-1)^2\).
Only blocks of lengths two and three occur, all joins are positive, and
\[
         |W_k|=16N-1,\qquad
         \Phi_3^N\Phi_6^N\mid P_{Q_{W_k}}
\]
with exact multiplicity \(N\) for each of the two indicated factors.
Here \(\Phi_j\) denotes the cyclotomic polynomial of order \(j\).

For every starting path and \(k\ge3\), \(V_k\) has at least \((N/4-1)f\) distinct pairs of nonreal conjugate roots and \(\mu(Q_{W_k})>0\).
For every \(k\ge2\) its remaining factor satisfies
\[
         \mu(V_k)\ \ge\
           \frac{N\Delta^2}{16\mathrm e^4 f}
                       -2f\log(4\mathrm e N).                       \tag{2}
\]
In particular as \(k\to\infty\), even allowing the starting paths and signs to vary, a fixed upper bound on the mean block length of \(U_0\) gives \(\liminf\mu(V_k)/|W_k|>0\).
It suffices for \(\mu(V_k)\gg N\Delta^2/f\) that
\((f/\Delta)^2\log N=o(N)\).

<a id="limit"></a>
### Exact growth for a fixed starting path

For each fixed \(U_0\) we have uniformly over the folding signs
\[
    \lim_{k\to\infty}\frac{\mu(Q_{W_k})}{N}
        =\frac12\mu(F)+\frac72
              \int \log^+|F(z+z^{-1})|\,d\nu(z).                    \tag{3}
\]
Here \(\log^+x=\max(0,\log x)\) with value zero at zero.
The integral is strictly positive.
Multiplying it by \(7/2\) gives the limit of \(\mu(V_k)/N\).

<a id="matrix"></a>
## How the virtual endpoints give a square

For a path with diagonal \(a_i\) and subdiagonal \(b_i\) let \(M_U\) be the product with the last vertex on the left and the first on the right of
\[
                \begin{pmatrix}t-a_i&-b_{i-1}\\1&0\end{pmatrix},
                       \qquad b_0=1 .
\]
This choice of the first factor on the right makes concatenation at a positive join ordinary multiplication in reverse order.
For length at least two, the [three-term recurrence](Yin_C_G0989_v1.md#statement) gives
\[
       M_U=\begin{pmatrix}A&-L\\D&-E\end{pmatrix},
                   \qquad \det M_U=b(U)
\]
where \(A=Q_U\) and \(L,D,E\) are the characteristic polynomials after deleting the left, right or both endpoints, respectively, with value one on the empty path.
Reversal preserves these determinants after exchanging left and right.
Indeed in the determinant expansion the only permitted nontrivial cycles are transpositions of neighbors, using just the product of the two edge entries.
Hence \(M_{U^\leftarrow}=S M_U^{\mathsf T} S\) for \(S=\operatorname{diag}(1,-1)\).

Put \(w=(t,-1)^{\mathsf T}\), and denote the auxiliary polynomials for \(U\) by \(R_U,F_U\).
Then
\[
      R_U=tA-D,\qquad F_U=t^2A-t(L+D)+E,\qquad
                 M_U^{\mathsf T}w=(R_U,F_U-tR_U)^{\mathsf T}.
\]
The two-vertex matrix satisfies
\[
          S M_{C_a}=w w^{\mathsf T}
                      +a\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
Multiplication of the alternating form on the left by \(M_U^{\mathsf T}\) and on the right by \(M_U\) scales it by \(b(U)\), as follows by expanding the two columns.
With \(R=R_U,\ T=F_U-tR_U\), it follows that
\[
   M_{\mathcal D_\epsilon(U)}
        =\begin{pmatrix}
              R^2& R T-\epsilon\\
              -R T-\epsilon&-T^2
          \end{pmatrix}.                                           \tag{4}
\]
Inserting these entries in the endpoint formulas gives
\[
       F_i=F_{i-1}^2=F^{2^i},\qquad
       R_i=F_{i-1} R_{i-1}+\epsilon_i .
                                                                    \tag{5}
\]
In particular \(F_k\) has degree \(Nf\) and \(U_k\) has \(Nf-2\) vertices.
The length of \(W_k\) follows by adding the two final folds and the middle block.

<a id="factors"></a>
## The middle block and the exact multiplicities

For the block of length three the matrix is
\[
       M_B=\begin{pmatrix}
             t^3-t&-t^2-t+1\\
             t^2+t-1&-t-2
            \end{pmatrix}.
\]
Use \(R=R_k,\ T=F_k-tR_k\) in (4).
Taking the upper left entry of the full product gives
\[
 \begin{aligned}
      Q_{W_k}
        &= (R^2,RT+1) M_B (R^2,-RT-1)^{\mathsf T}=H_k I_k ,\\
      H_i&=R_i^2-1-F_i R_i,\qquad
      I_i=t H_i-2F_i R_i-2=(t+2)H_i-2R_i^2 .
 \end{aligned}                                                       \tag{6}
\]
Indeed the quadratic form on \(x=R^2,\ y=RT+1\) factors as
\(((1-t)x-y)((-t^2-t)x-(t+2)y)\).
The two factors in (6) have leading coefficient minus one and degrees \(2Nf-1,2Nf\) for \(i=k\).

Write \(A_*=F_{k-1}=F^{N/2}\).
Expanding (5) gives
\[
       H_k=A_*\big(2\epsilon_k R_{k-1}
                           +A_*(R_{k-1}^2-R_k)\big).
\]
For \(k\ge2\), at every zero of \(F\) we have \(R_{k-1}=\epsilon_{k-1}\).
Hence \(V_k=(H_k/A_*) I_k\) takes the same value \(-4\epsilon_k\epsilon_{k-1}\) at every such zero, including any repeated roots.
The [resultant product formula](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) gives (1).
For \(U_0=C_+\) we have \(A=t^2,\ L=t+1,\ D=t-1,\ E=1\), so \(F=(t^2-1)^2\).
As \(z^2((z+z^{-1})^2-1)=\Phi_3(z)\Phi_6(z)\), the exact multiplicities follow.

<a id="nonreal"></a>
## Many distinct nonreal traces outside the repeated factor

Let \(k\ge3\) and put \(a=N/4-1\).
We have \(I_k\equiv-2\pmod{F^{N/2}}\).
Consequently \(I_k'/I_k\) has zeros of order at least \((N/2-1)m_\gamma\) at each zero \(\gamma\) of \(F\) of multiplicity \(m_\gamma\).
Indeed the derivative has order at least \((N/2)m_\gamma-1\), and the denominator is nonzero there.
If \(s\) is the number of distinct roots of \(I_k\), the logarithmic derivative has simple poles at these roots and numerator degree \(s-1\) in lowest terms, by its expansion as a sum of simple fractions with positive integer residues.
Thus \(s\ge(N/2-1)f+1\).

Write \(\beta\) for the roots of \(I_k\), counted with multiplicity.
Expanding the same fractions at \(\gamma\) gives
\[
           \sum_\beta(\beta-\gamma)^{-j}=0\qquad
                  (1\le j\le (N/2-1)m_\gamma).
\]
For every real polynomial \(p\) of degree less than \(af\), the proper rational function \(p^2/F^{2a}\) has poles only at these \(\gamma\)'s with orders at most \(2a m_\gamma\).
Partial fractions therefore give
\[
                   \sum_\beta \left(\frac{p(\beta)}{F(\beta)^a}\right)^2=0.
\]
If there were fewer than \(af\) distinct nonreal conjugate pairs, setting the imaginary part of \(p(\beta)/F(\beta)^a\) to zero at one root of each pair would leave a nonzero such \(p\), by real linear algebra.
All the squares would be nonnegative and would thus vanish individually.
This would give \(s>af\) distinct zeros of \(p\), a contradiction.
Each nonreal trace has a reciprocal pair of lifts off the unit circle, one of modulus greater than one.

<a id="residual"></a>
## Multiplicity in the remaining factor

Reduce coefficients modulo two, denoting reduction by a bar.
From (5) and (6),
\[
 \bar H_i=\bar F_i\bar H_{i-1}\quad(i\ge1),\qquad
 \bar I_k=t\bar H_k,\qquad
 \bar V_k=t\,\bar F^{\,4N-4-N/2}\bar H_0^2.                         \tag{7}
\]
For the first equality use \(\bar R_i=\bar F_{i-1}\bar R_{i-1}+1\) and \(\bar F_i=\bar F_{i-1}^2\).
The last equality sums \(2^i\) for \(1\le i\le k\) in the two copies of \(\bar H_k\) and removes the power in (1).

Let \(G\) be a monic irreducible factor of \(V_k\) of multiplicity \(m\) over the rationals.
It is integral by [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products).
If \(\bar G,\bar F\) are coprime, then \(\bar G^m\) divides \(t\bar H_0^2\), of degree \(4f-1\).
If they have a common factor, the nonzero integer \(\operatorname{Res}(F,G)\) is even.
Indeed it is the determinant of multiplication by \(G\) on the power basis modulo the monic \(F\), which becomes singular modulo two in this case.
The determinant equals the product of \(G\) over the roots of \(F\) with multiplicity, since multiplication by \(t\) has companion matrix with characteristic polynomial \(F\) and can be triangularized over \(\mathbb C\).
By multiplicativity \(2^m\) then divides \(4^f\) by (1), so \(m\le2f\).
This proves the claimed bound on all complex multiplicities in \(V_k\).

<a id="cost"></a>
## A uniform estimate for changing starting paths

For a monic trace polynomial \(Q\), write \(\Delta(Q)=-\sum_{P_Q(z)=0}z^2\) with multiplicities.
This is additive under multiplication and on the path equals \(2|U|-\operatorname{tr}J_U^2\), as in [v5, (4)](Yin_C_G0989_v5.md#trace).
In particular \(\Delta(Q_{U_0})=\Delta\).
Adding either auxiliary zero vertex with positive coupling increases the trace of the square by two, hence \(\Delta(F)=\Delta\).
A new isolated block contributes four, and each new positive join subtracts two.
Thus each fold doubles the deficit, as does each pair of identical deficits connected by an extra block with two positive joins.
It follows that
\[
         \Delta(Q_{W_k})=4N\Delta,\qquad
            \Delta(V_k)=\tfrac72N\Delta,\qquad
            d_*=\deg V_k=\tfrac72 N f-1 .                          \tag{8}
\]

Put \(u=7N\Delta/4\).
The [squarefree factor estimate in the proof of v5, (1)](Yin_C_G0989_v5.md#trace) applies to \(P_{V_k}\) with \(L=4f\le d_*\).
It uses the absolute value of the sum of the second powers on the left before applying the path deficit bound.
Indeed \(V_k\) is monic integral, the multiplicity bound holds by (7), and all its traces have modulus less than two by [v2](Yin_C_G0989_v2.md#maximum) on \(W_k\).
We obtain
\[
         2u\le24\mu(V_k)+2\mathrm e^2
               \sqrt{d_*\big(4f\log(\mathrm e d_*/f)+2\mu(V_k)\big)} .
\]
If \(24\mu(V_k)<u\), squaring the resulting lower bound on the second term gives
\[
             \mu(V_k)\ge\frac{u^2}{8\mathrm e^4 d_*}
                                    -2f\log(\mathrm e d_*/f).
\]
Otherwise this lower bound still holds because \(u\le2d_*\), using \(\Delta\le6r_0-2\le3(f-2)\).
Now \(d_*<7Nf/2\) gives (2).
A fixed upper bound on \((f-2)/r_0\) bounds \(f/\Delta\), so the asymptotic statements after (2) follow.

<a id="pointwise"></a>
## Pointwise growth for a fixed starting path

Fix the starting path.
To prove uniformity in (3), take any sequence of folding sign choices along \(k\to\infty\).
By successive subsequences and diagonal selection we may suppose that for each fixed \(i\) the sign \(\epsilon_i\) is eventually equal to a fixed \(s_i\).
It suffices to get the same integral limit on each such subsequence, since otherwise we could start with a sequence staying away from that limit.

For \(|F(t)|>1\), (5) gives
\[
             \frac{R_k(t)}{F_k(t)}
           = \frac{R_0(t)}{F(t)}
                   +\sum_{i=1}^k\frac{\epsilon_i}{F(t)^{2^i}}
          \longrightarrow
           g(t)=\frac{R_0(t)}{F(t)}
                   +\sum_{i=1}^\infty\frac{s_i}{F(t)^{2^i}}.
\]
The series is a power series in \(1/F(t)\) converging locally uniformly in this region.
The region is connected.
It contains the exterior of a large disk, and a bounded component would give an interior maximum of \(|F|>1\) with boundary values one, impossible by the first nonconstant Taylor term at a maximum.
Here \(g(t)=t^{-1}+O(t^{-2})\) at infinity.
Consequently none of \(g,\ g-1,\ tg-(t+2)\) vanishes identically.
Their zeros in the region are isolated by the power series identity theorem.
Away from these zeros, \(H_k/F_k^2\to g^2-g\) and \(I_k/F_k^2\to tg^2-(t+2)g\), both nonzero.
Thus
\[
             N^{-1}\log|Q_{W_k}(t)|\longrightarrow4\log|F(t)|
                          \qquad(|F(t)|>1)                          \tag{9}
\]
outside that discrete exceptional set.

For \(0<|F(t)|<1\), (5) gives \(R_i(t)-\epsilon_i\to0\) uniformly in the sign choices as \(i\to\infty\).
Indeed \(|R_i(t)|\le |R_0(t)|+i\) and \(|F(t)|^{2^{i-1}}(|R_0(t)|+i)\to0\).
The formula for \(H_k/A_*\) then gives \(|H_k(t)/A_*(t)|\to2\) and \(I_k(t)\to-2\).
Hence
\[
             N^{-1}\log|Q_{W_k}(t)|\longrightarrow\tfrac12\log|F(t)|
                        \qquad(0<|F(t)|<1).                         \tag{10}
\]
On \(t=z+z^{-1}\) with \(|z|=1\), the equations \(F(t)=0,1,-1\) exclude only finitely many points.
Thus (9)–(10) give the almost everywhere limit.

<a id="integration"></a>
## Controlling the logarithmic singularities

The functions \(\log|z-\beta|\) on the unit circle have uniformly bounded \(L^2(\nu)\) norm for \(|\beta|\le1+\sqrt2\).
The positive part is bounded and for \(|\beta|\le1/2\) so is the negative part.
Otherwise rotate \(\beta\) to the positive real axis and use
\[
      |e^{i\theta}-|\beta||^2=(1-|\beta|)^2+4|\beta|\sin^2(\theta/2)
                                      \ge 2\sin^2(\theta/2).
\]
The logarithm of \(|\sin(\theta/2)|\) is square integrable by its logarithmic singularity.
All roots of \(P_{Q_{W_k}}\) satisfy this modulus bound by [v2](Yin_C_G0989_v2.md#maximum), and its degree is \(8Nf-2\).
Factoring it on the circle and dividing the logarithm by \(N\) thus gives a uniform \(L^2\) bound for fixed \(f\).
Truncation at absolute value \(T>0\) incurs an integral error at most this squared norm divided by \(T\).
The limit in (9)–(10) is integrable by the [circle mean formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) for \(P_F\) with its integrable boundary zeros.
Bounded convergence after truncation and then \(T\to\infty\) give (3) by the same circle mean formula for the full lifts.

If the integral of the positive part in (3) were zero, the mean \(\mu(F)\ge0\) would force \(|F(t)|=1\) almost everywhere on the trace interval.
Continuity would give that equality on all of \([-2,2]\), impossible for a nonconstant real polynomial.
Thus every fixed seed has positive limiting cost from the other roots, even if its entire repeated factor is cyclotomic.
The uniform bound (2) leaves open varying seeds outside its growth condition and paths with arbitrary patterns of joins.

## Assessment history

### Decision folds

| Field | Value |
| --- | --- |
| date | 2026-12-29T23:14 |
| status | proved |
| reason | I accept the exact seed power and coprimality from the two complementary factors. The rational moments force distinct nonreal pairs, while the resultant and reduction modulo two bound residual multiplicities for the second moment estimate. The logarithm bound used in the exact limit is uniform in the folding signs for a fixed seed. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Question](#origin) | Large multiplicity with bounded lengths, cost of the cofactor and the full binary word comparison. |
| argument | [Construction](#construction) | All nonempty seeds, arbitrary initial and join signs, reversal, auxiliary endpoints, fold signs, dimensions and deficit. |
| statement | [Exact power and cost](#statement) | Length, exact orders and resultant in (1), special seed, residual multiplicity, pair count from \(k=3\), (2) from \(k=2\) both varying-seed consequences and the fixed-seed limits (3). |
| argument | [Exact limit](#limit) | Both limits in (3), strict positivity and uniformity for each fixed seed. |
| argument | [Virtual endpoints](#matrix) | Order of factors, determinant sign, deleted minors, (4)–(5) and length. |
| argument | [Middle block](#factors) | Both factors of (6), leading terms, evaluation with repeated seed zeros, resultant and exact cyclotomic powers. |
| argument | [Nonreal roots](#nonreal) | Orders, distinct poles, inverse moments, partial fractions, real dimension count and exterior lifts. |
| argument | [Residual roots](#residual) | Reduction (7), integral factors, both gcd cases, determinant divisibility and separability. |
| argument | [Uniform lower bound](#cost) | Deficit (8), applicability to a cofactor, constants, both size cases and growth regime. |
| argument | [Pointwise limits](#pointwise) | Sign subsequences, connectedness, analytic exceptions and the interior estimate in (9)–(10). |
| argument | [Integration](#integration) | Root bounds, uniform \(L^2\) bound, clipping, convergence of means and positivity. |
| dependency | [Path recurrence](Yin_C_G0989_v1.md#statement) | Signed three-term determinant recurrence and reciprocal lift with multiplicity. |
| dependency | [Block conventions](Yin_C_G0989_v2.md#statement) | Complex spectral bound with unchanged endpoints and arbitrary join signs. |
| dependency | [Endpoint minors](Yin_C_G0989_v2.md#endpoints) | Restored diagonal, determinant and endpoint inverse entries including length two. |
| dependency | [Maximum argument](Yin_C_G0989_v2.md#maximum) | Strict endpoint propagation for modulus at least two, including a single block. |
| support | [Multiplicity requirement](Yin_C_G0989_v5.md#statement) | Comparison with the bounded mean length and sublinear measure hypothesis only. |
| support | [Complete words](Yin_C_G0989_v5.md#words) | Decoding maximal zero runs and pairing the unused ones, including all ones. |
| dependency | [Squarefree layers](Yin_C_G0989_v5.md#trace) | Equation (4), absolute second moment estimate before path specialization, reflection, multiplicities and constants. |
| dependency | [Squarefree product](Yin_C_G0147_v259.md#product) | Equation (12) for the distinct integral factors of each layer with parameter \(1/n\). |
| dependency | [Discriminant bound](Yin_C_G0147_v225.md#discriminant) | Pairwise proof of (21), second frequency, radius \(\exp(-2/n)\) and degree one. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, p. 322, natural logarithms, all roots counted with multiplicity and additivity. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Preprint v1, Section 2 convention for the product over roots of a monic first polynomial. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, primitive products over the integers and monic rational divisors. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I, Section 1.2, centered (1.2) with integrable boundary zeros for both lifts. |
| dependency | [Tao11](../audits/literature/Tao11/Yin_U001.md#bounded-convergence) | Preliminary edition, Theorem 1.4.49 and Remark 1.4.50, clipped measurable logarithms on probability arclength. |
| review | [R2783](../audits/reviews/Yin_R_G2783_v1.md#finding) | Independent review of the construction, residual roots, quantitative bounds, limits and their input scopes. |

## Current assessment

[Selected decision](#decision-folds)
