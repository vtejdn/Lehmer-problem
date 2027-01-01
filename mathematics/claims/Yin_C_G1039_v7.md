---
author: Yin
---

# Positive weights at the first nonzero power sum

<a id="origin"></a>
## From a full moment sequence to one coefficient

I developed these estimates on 1 January 2027 UTC for Sheng Yin in [S104](../strategies/Yin_S_G0104.md#moments) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [rank-one phase determinant](Yin_C_G0904_v288.md#unrestricted) already obstructs full integrality for a mixed list of conjugates and roots of unity.
A strategy delegate asked whether the first nonzero power sum alone could be integral for weights varying between blocks.
Here I control that coefficient even when the weights depend on the embedding and the first nonzero index can be much larger than one block.
The estimates also allow arbitrary exceptional weights at a specified number of entries.
No integral moments are assumed in proving the analytic bounds.

<a id="statement"></a>
## Removing the effect of the radii

Use natural logarithms and probability arclength on the unit circle.
Take a list of nonzero complex numbers \(x_i\) and nonnegative real weights \(p_i\) on a finite index set, with \(\sum_i p_i=1\).
Write
\[
  \Delta=\sum_i|\log|x_i||\le1,\qquad
  u_i=\frac{x_i}{\max(1,|x_i|)^2},\qquad
  a_j=\sum_i p_i x_i^j,\quad v_j=\sum_i p_i u_i^j .
\]
For \(a_j\) allow all integer indices and for \(v_j\) nonnegative ones.
Let \(N\ge1\) satisfy
\[
                         a_1=\cdots=a_{N-1}=0 .
\]
This imposes no conditions at negative indices.
Then with absolute constants
\[
 \boxed{\quad
       \sum_i (p_i-1/N)_+\ll\sqrt{\Delta},
       \qquad |a_N-v_N|\ll\Delta^{1/4} .
       \quad}                                                        \tag{1}
\]
Here \(t_+=\max(0,t)\).
The estimates include \(N=1\) and do not require \(a_N\ne0\).

Now let \(P\) be a monic integer polynomial of degree \(d\) with unit constant term, simple roots \(\Omega\), and no quotient of distinct roots a root of unity.
Write
\[
             \mu=m(P)=\sum_{x\in\Omega}\log^+|x|\le1/2
\]
for the [total one-variable logarithmic measure](Yin_C_G1036_v9.md#statement), including multiplicities and the leading coefficient in the general convention.
Then \(\sum_{x\in\Omega}|\log|x||=2\mu\) by the constant term.
Partition \(\Omega\) into \(m\) groups of the same size \(b\), so \(mb=d\).
Besides these \(d\) labels allow any finite list of roots of unity.

Take nonnegative weights of sum one at every embedding of a common number field containing the nodes.
Weights may depend on the embedding, and vary arbitrarily on the additional list.
Group the original roots at each embedding by the images of the given groups.
Suppose that, apart from at most \(R\) exceptional labels in total, the original weights are constant within each group.
Both the exceptions and the group constants may depend on the embedding.
Suppose \(a_1,\ldots,a_{N-1}\) vanish at each embedding, with the same \(N\).
Write \(\vartheta\) for the mean total weight of the additional list and use the uniform average over embeddings, counting both members of each complex pair.
We have
\[
 \boxed{\quad
          \mathbb E |a_N|
             \le\vartheta+\frac{2R}{N}
                 +O\left(\mu^{1/4}
                       +\frac{\sqrt{d\log(2b)}}{b}\right).
          \quad}                                                     \tag{2}
\]
All constants are absolute and there is no restriction on the number, orders or weights of the additional labels beyond the stated hypotheses.

For (3) and its arithmetic consequences, take one labelled tuple of algebraic weights in the common field and apply the same embedding to the weights and their respective nodes.
The \(a_N\) are then the images of one element.
If it is nonzero its finite denominator height \(h_f(a_N)\) satisfies
\[
                            e^{-h_f(a_N)}\le\mathbb E|a_N| .         \tag{3}
\]
In particular, on a sequence of [shrinking strict records](Yin_C_G0933_v35.md#records) use the [canonical half blocks](Yin_C_G0995_v1.md#actions), choosing one representative from each inverse pair and the inverse set in each block, with the canonical selection in the oriented case.
Here \(b\ge d^{2/3}\) eventually.
If \(R/N\to0\) and \(\vartheta\to0\), the finite denominator height at the first nonzero sum tends to infinity.
If that sum is integral and \(R/N\to0\), then the mean mass on the original roots tends to zero.
Both statements concern this one coefficient with no other prescription after it.

<a id="mass"></a>
## A determinant with one triangular side

On the first \(N\) rows indexed by \(0\le j<N\) introduce matrices with columns indexed by the list,
\[
                 A_{ji}=\sqrt{p_i}\,x_i^j,\qquad
                 B_{ji}=\sqrt{p_i}\,x_i^{-j}.
\]
The product \(AB^{\mathsf T}\), with ordinary transpose, has entries \(a_{j-k}\) in row \(j\), column \(k\).
It is upper triangular with diagonal one, so
\[
                         \det(AB^{\mathsf T})=1 .                    \tag{4}
\]
In particular there are at least \(N\) positive weights.
Put \(J=\{i:p_i>1/N\}\) and \(p=\sum_{i\in J}p_i\).
For \(t\ge0\), scale the \(i\)-th columns of \(A,B\) by
\[
        \max(1,|x_i|)^{-N}e^{-t\mathbf1_J(i)},\qquad
        \max(1,|x_i|^{-1})^{-N}
\]
respectively and denote the results by \(A',B'\).
Each term of the expansion over \(N\) columns in (4) differs from its scaled counterpart by a positive factor at most \(\exp(N\Delta+t|J|)\).
By [Cauchy–Binet](../audits/literature/Kni14/readme.md#edition) and Cauchy–Schwarz,
\[
  1\le e^{N\Delta+t|J|}
            \det(A'(A')^*)^{1/2}\det(B'(B')^*)^{1/2}
    \le e^{N\Delta+t|J|}\left(1-p(1-e^{-2t})\right)^{N/2}.          \tag{5}
\]
Indeed the two sums of squared minor moduli are the Gram determinants by the same expansion with the conjugate transpose.
Each is bounded by the product of squared row norms, by orthogonalizing the rows, with determinant zero in case of dependence.
Those squared norms are at most \(1-p(1-e^{-2t})\) and one respectively.
No cancellation of differently scaled terms has been used.

Taking logarithms, using \(\log(1-h)\le-h\) and \(1-e^{-2t}\ge2t-2t^2\), gives
\[
          t\sum_i(p_i-1/N)_+
                     =t(p-|J|/N)\le\Delta+t^2 .
\]
Choose \(t=\sqrt\Delta\) for \(\Delta>0\), or let \(t\downarrow0\) after division for \(\Delta=0\).
This gives the first estimate in (1), with constant two.

<a id="weights"></a>
## Derivatives of products on subsets

Assume \(\Delta>0\), as otherwise the second estimate of (1) is immediate.
Work with the germs at zero
\[
 T(z)=\sum_{j\ge1}a_j z^j,\qquad U(z)=\sum_{j\ge1}v_j z^j,
                    \qquad W(z)=\frac{U(z)}{1+U(z)} .
\]
The function \(1+2U\) is the weighted mean of \((1+u_i z)/(1-u_i z)\), which have positive real part in the open disk.
Thus \(W\) is holomorphic there, \(W(0)=0\), and \(|W|\le1\).
It is rational and bounded in the open disk, so any boundary singularities are removable.
These are the conventions of the [unweighted comparison in C904 v329](Yin_C_G0904_v329.md#transfer).

Let \(\mathcal J=\{i:|x_i|>1\}\).
For \(i\in\mathcal J\) and \(S\subseteq\mathcal J\) put
\[
           F_i(z)=\frac{1-x_i z}{1-u_i z},\qquad
           F_S(z)=\prod_{i\in S} F_i(z),\qquad F=F_{\mathcal J}.
\]
The products have constant coefficient one and constant circle modulus at most \(e^\Delta\), since \(|F_i|=|x_i|\) on the circle.
Each is analytic on a neighborhood of the closed disk.
Consequently
\[
           \|F_S-1\|_2^2\le e^{2\Delta}-1\ll\Delta
\]
by integrating and using the constant coefficient.
The logarithmic derivative identity is
\[
             T-U=-\sum_{i\in\mathcal J} p_i\frac{zF_i'}{F_i},
          \qquad W=F(1-W)T+E,
          \quad E=(1-F)W+(1-W)\sum_{i\in\mathcal J}p_i F\frac{zF_i'}{F_i}.
                                                                         \tag{6}
\]
For the second identity use \(W=(1-W)U\).
All terms after clearing the exterior poles by \(F\) have Taylor coefficients at zero.
We use the boundary values of \(E\), in which the only denominators \(F_i\) are already canceled by \(F\).

For every analytic polynomial \(B\) of degree at most \(N\) and circle supremum at most one we claim
\[
                    \left|\int E\overline B\right|\ll\sqrt\Delta .   \tag{7}
\]
For \((1-F)W\) use the \(L^2\) bound above.
Split the other weights as \(p_i=\min(p_i,1/N)+(p_i-1/N)_+\).
On the boundary,
\[
                 \frac{zF_i'(z)}{F_i(z)}
                    =\frac{1-|x_i|^{-2}}{|z-1/x_i|^2}
\]
by direct substitution.
This is a nonnegative Poisson kernel of integral one, by the [geometric series calculation](Yin_C_G0917_v224.md#kernel).
The terms with excess weight in (7) are therefore \(O(\sqrt\Delta)\) by (5), using \(|1-W|\le2\) and \(|F|\le e^\Delta\).

For the capped weights use
\[
  \min(p_i,1/N)=\int_0^{1/N}\mathbf1_{\{p_i\ge y\}}\,dy,
       \qquad S_y=\{i\in\mathcal J:p_i\ge y\}.
\]
Inside this integral the unweighted sum in (6) is
\[
                      (1-W)F_{\mathcal J\setminus S_y}\,z F_{S_y}' .
\]
Through degree \(N\), the coefficient two-norm of \(z F_{S_y}'\) is at most \(N\|F_{S_y}-1\|_2\ll N\sqrt\Delta\).
Indeed the coefficient at index \(j\) is multiplied by \(j\), and the sum of squares is bounded by the integrated square using orthogonality.
Multiplication by the first two factors increases this truncated norm by at most \(2 e^\Delta\).
Truncate the differentiated factor first, multiply, use the boundary norm and then retain the required coefficients.
The discarded terms cannot contribute at those indices.
Pairing with \(B\) still gives \(O(N\sqrt\Delta)\) by Cauchy–Schwarz.
Integration over length \(1/N\) proves (7).

<a id="transfer"></a>
## Comparing the first available coefficients

Write \(W_j=[z^j]W\).
By (6) the coefficients below \(N\) in \(W\) are those of \(E\), and \(W_N=a_N+[z^N]E\).
Take first \(B=z^N\) in (7) to obtain \(|W_N-a_N|\ll\sqrt\Delta\).
Now take
\[
                        B(z)=\sum_{j=0}^{N-1}(1-j/N)W_j z^j .
\]
This test has circle supremum at most one by convolution of \(W\) with the nonnegative [Fejér kernel](../audits/literature/Tao09/readme.md#fejer) of integral one.
Its coefficients follow by expanding \(N^{-1}|1+z+\cdots+z^{N-1}|^2\) on the circle.
Equation (7) yields
\[
              \sum_{j<N}(1-j/N)|W_j|^2\ll\sqrt\Delta .
\]
On a circle of radius \(0<r<1\), put \(\epsilon=r^N\).
By convexity \(r^{2j}\le 1-j/N+\epsilon^2\) for \(j<N\), and \(r^{2j}\le\epsilon^2\) otherwise.
The whole sum \(\sum_{j\ge0}|W_j|^2\) is at most one by integration.
Consequently
\[
                 \int_{|z|=1}|W(rz)|^2\,d\nu(z)
                        \ll\sqrt\Delta+\epsilon^2                  \tag{8}
\]
for probability arclength \(\nu\).

Use [the real-part comparison of C904 v329](Yin_C_G0904_v329.md#transfer) on \(A=U-W=W^2/(1-W)\).
We have \(\Re A\ge-6|W|^2\), using \(|A|\le2|W|^2\) for \(|W|\le1/2\), and \(\Re U>-1/2,\ |W|\le1\) otherwise.
The mean of \(\Re A\) is zero on each smaller circle since \(A(0)=0\).
Its mean absolute value is therefore at most twelve times the integral in (8).
Its Fourier coefficient at positive index \(N\) is \(r^N(v_N-W_N)/2\), by taking the real part of the analytic series.
Thus
\[
                     |v_N-W_N|\ll\sqrt\Delta/\epsilon+\epsilon .
\]
Set \(\epsilon=\Delta^{1/4}/2\) to prove the second bound of (1).
In particular no comparison with a uniformly bounded unreflected power \(x_i^N\) has been needed.

<a id="groups"></a>
## Summing the reflected estimates with variable weights

For one group \(B\subset\Omega\) put
\[
  V_B(\sigma)=\frac1b\sum_{x\in B}
           \left(\frac{\sigma x}{\max(1,|\sigma x|)^2}\right)^N,
            \quad M_B(\sigma)=\sum_{x\in B}\log^+|\sigma x|.
\]
We need the sum over groups in the [reflected discriminant estimate of C904 v329](Yin_C_G0904_v329.md#reflection).
Keeping each \(M_B\) rather than bounding it by \(\mu\) separately gives
\[
               \sum_B\mathbb E_\sigma |V_B(\sigma)|^2
                         \ll \frac{m\log(2b)}b+\frac{N\mu}b .        \tag{9}
\]
For clarity, let \(r=e^{-1/b}\) and write \(u_x=\sigma x/\max(1,|\sigma x|)^2\).
By the logarithmic series
\[
 \sum_{l\ge1}\frac{r^{2l}}l\left|\sum_{x\in B}u_x^{Nl}\right|^2
              =-\sum_{x,y\in B}\log|1-r^2 u_x^N\bar u_y^N|.
\]
The diagonal contributes at most \(b\log(1/(1-r^2))\).
For \(x\ne y\) the modulus on the right is at least
\[
             \frac{r|(\sigma x)^N-(\sigma y)^N|}
                  {\max(1,|\sigma x|)^N\max(1,|\sigma y|)^N},
\]
by the reflection inequality in the same argument.
The product of the numerator differences over ordered distinct pairs before applying \(\sigma\) is a nonzero algebraic integer by the power hypothesis.
Its mean log modulus is nonnegative.
Keeping the first term on the left gives
\[
         r^2 b^2 \mathbb E|V_B|^2
            \le b\log(1/(1-r^2))+(b-1)+2N(b-1)\mathbb E M_B .
\]
Now sum and use \(\sum_B M_B(\sigma)=\mu\) for each embedding, proving (9).

At one embedding cap each weight on the original labels at \(1/N\).
This changes their contribution to \(v_N\) by \(O(\sqrt\mu)\) by (1).
If \(R\ge N\), (1) and \(|v_N|\le1\) give (2) directly.
Otherwise replace each capped exceptional entry by the capped common value in its group, using zero if that entire group consists of exceptions.
This changes the sum by at most \(2R/N\), and the resulting total mass on the groups is at most \(1+R/N\le2\).
Write \(c_B\) for the new total in each group.
Thus \(c_B\le\min(2,b/N)\) and the remaining contribution is \(\sum_B c_B V_B\).
By Cauchy–Schwarz at each embedding and then across embeddings, its mean modulus is at most
\[
        \left(2\min(2,b/N)\sum_B\mathbb E|V_B|^2\right)^{1/2}
                        \ll \frac{\sqrt{d\log(2b)}}b+\sqrt\mu .
\]
It is important that the cap is applied before the embedding-dependent choice of coefficients is estimated.
The additional labels cost at most their original total mass in the reflected sum.
This proves (2) by (1).

<a id="denominator"></a>
## The arithmetic comparison

Use the [product formula and local degrees](Yin_C_G1036_v7.md#places).
For a nonzero number \(a\) in the common field \(K\), set
\[
 h_f(a)=\frac1{[K:\mathbb Q]}
     \sum_{\mathfrak p}\max(0,-\operatorname{ord}_{\mathfrak p}a)
                                       \log\mathrm N\mathfrak p .
\]
The mean of \(\log|\sigma a|\) is at least \(-h_f(a)\), giving (3) by the arithmetic-geometric mean inequality.
This height is unchanged on extending \(K\).
Apply (2) with the block sizes and degree preservation in the statement to obtain the strict-record assertions.
For such records, [C904 v288](Yin_C_G0904_v288.md#unrestricted) also handles arbitrary additional roots of unity for a rank-one phase determinant if one controls the whole polynomial at finite places.
Here the group structure of the weights matters and (2) includes a loss for exceptional entries, while the arithmetic lower bound in (3) only uses the first nonzero coefficient.
Neither condition is imposed by the definition of a strict record.

## Assessment history

### Decision control-at-the-first-nonzero-moment

| Field | Value |
| --- | --- |
| date | 2027-01-01T21:41 |
| status | proved |
| reason | I accept (1) through (3) and the strict record conclusions after R3464 and R3465. The ordinary transpose gives a triangular determinant using only the vanishing positive moments. Rescaling the columns limits the total excess above the uniform cap. Integrating over level sets of the capped weights permits a common derivative estimate, and the sum over groups is taken before the weighted comparison. For (3) both reviews use a single labelled tuple with the same embedding on weights and nodes. I made this explicit before adoption. R3465 explains why independent permutations would not suffice. The reviewed body has SHA-256 `4D850B65B647FC48E6CB195670EE0D0C9E150D753A387F8D56FE66CC2CF2491B` and the clarified body has SHA-256 `2200CA3D3A62CC34C5687DE078EA18EF7108C49648E37C54B526FCB5F44272D4`. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1039 v7](#statement) | Weight concentration and transfer to the reflected moment at the end of a zero prefix, with group estimates and a finite height consequence at common embeddings. |
| argument | [Weight cap](#mass) | Triangular determinant and rescaling. |
| argument | [Weighted derivatives](#weights) | Integration over subsets of exterior roots. |
| argument | [First coefficient](#transfer) | Comparison with the reflected sum. |
| argument | [Group averages](#groups) | Uniform estimates after capping exceptional entries. |
| argument | [Finite height](#denominator) | Product formula at the selected index. |
| dependency | [C1036 v9](Yin_C_G1036_v9.md#statement) | Logarithmic normalization. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict records and powers. |
| dependency | [C995 v1](Yin_C_G0995_v1.md#actions) | Partition and size of the groups. |
| dependency | [Kni14](../audits/literature/Kni14/readme.md#edition) | Expansion over minors and the transpose convention. |
| dependency | [C904 v329](Yin_C_G0904_v329.md#transfer) | Reflected moments and the real-part estimate. |
| dependency | [C917 v224](Yin_C_G0917_v224.md#kernel) | Poisson normalization. |
| dependency | [Tao09](../audits/literature/Tao09/readme.md#fejer) | Qualitative Fejér convolution. |
| dependency | [C904 v329](Yin_C_G0904_v329.md#reflection) | Damped logarithmic expansion. |
| dependency | [C1036 v7](Yin_C_G1036_v7.md#places) | Finite norms and embeddings. |
| support | [C904 v288](Yin_C_G0904_v288.md#unrestricted) | Earlier all-moment obstruction. |
| review | [R3464](../audits/reviews/Yin_R_G3464_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3465](../audits/reviews/Yin_R_G3465_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-control-at-the-first-nonzero-moment)
